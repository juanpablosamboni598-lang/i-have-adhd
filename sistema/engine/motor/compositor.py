"""Compositor: dibuja una pila de capas independientes en un instante t.

Cada capa: tipo, t0, t1, z, x, y (fracción del lienzo), escala, rot (grados, horario),
opacidad, ancla [ax, ay], mezcla (normal|suma|pantalla|multiplicar), sombra {blur, opacidad, dx, dy}.
x, y, escala, rot, opacidad y ancla aceptan keyframes (tiempo local a la capa, ver kf.py).
"""
import math
import numpy as np
from PIL import Image, ImageFilter, ImageChops
import kf, capas, efectos

PAD = 2


class Capa:
    def __init__(self, c, CW, CH, K, fps, orden):
        self.c = c; self.z = c.get('z', 0); self.orden = orden
        self.t0, self.t1 = c['t0'], c['t1']
        self.f = capas.crear(c, CW, CH, K, fps); self.abierta = True
        self._red = {}

    def p(self, k, defecto, tl):
        return kf.val(self.c.get(k, defecto), tl)

    def reducir(self, img, r, factor, cache=True):
        """Raster reducido por un entero (evita aliasing al achicar) y con margen transparente de PAD px
        para que el bilineal suavice los bordes en movimientos sub-píxel. Cacheado si la fuente es estática."""
        key = (factor, id(img))
        if cache and self.f.estatica and key in self._red: return self._red[key], r / max(factor, 1)
        im = img.reduce(factor) if factor > 1 else img
        out = Image.new('RGBa', (im.size[0] + 2 * PAD, im.size[1] + 2 * PAD), (0, 0, 0, 0)); out.paste(im, (PAD, PAD))
        if cache and self.f.estatica: self._red[key] = out
        return out, r / max(factor, 1)


class Compositor:
    def __init__(self, W, H, capas_cfg, fps=30, K=1.0, fondo=None):
        self.W, self.H, self.fps, self.K = W, H, fps, K
        self.fondo = fondo
        self.capas = [Capa(c, W, H, K, fps, i) for i, c in enumerate(capas_cfg)]
        self.capas.sort(key=lambda l: (l.z, l.orden))

    def cerrar(self):
        for l in self.capas: l.f.cerrar()

    def render_img(self, t):
        """Lienzo PIL RGBA (no premultiplicado) con todas las capas activas en t."""
        cv = Image.new('RGBA', (self.W, self.H), tuple(self.fondo) + (255,) if self.fondo is not None else (0, 0, 0, 0))
        for l in self.capas:
            if not (l.t0 <= t < l.t1):
                if t >= l.t1 and not l.f.estatica: l.f.cerrar()
                continue
            self.dibujar(cv, l, t)
        return cv

    def render_rgba(self, t):
        return np.asarray(self.render_img(t).convert('RGBa')).astype(np.float32) / 255.0

    def render(self, t):
        cv = self.render_img(t)
        if self.fondo is None: cv = Image.alpha_composite(Image.new('RGBA', cv.size, (0, 0, 0, 255)), cv)
        return np.asarray(cv.convert('RGB'))

    def dibujar(self, cv, l, t):
        tl = t - l.t0
        esc = float(l.p('escala', 1.0, tl)); op = float(l.p('opacidad', 1.0, tl))
        ex = float(l.p('ex', 1.0, tl)); ey = float(l.p('ey', 1.0, tl))           # escala independiente por eje
        if esc * min(ex, ey) <= 1e-4 or op <= 1e-3: return
        rotd = float(l.p('rot', 0.0, tl)); rot = math.radians(rotd)
        ax, ay = l.p('ancla', [0.5, 0.5], tl)
        Tx, Ty = float(l.p('x', 0.5, tl)) * self.W, float(l.p('y', 0.5, tl)) * self.H
        img0, r0 = l.f.imagen(t)
        k0 = r0 / (esc * max(ex, ey))
        fx = efectos.activos(l.c, tl, self.fps) if 'fx' in l.c else None
        if fx: img0 = efectos.aplicar(img0, fx, r0 * self.K)
        img, r = l.reducir(img0, r0, int(k0 // 2) if k0 >= 4 else 1, cache=not fx)
        kx, ky = r / (esc * ex), r / (esc * ey); rw, rh = img.size
        Ax, Ay = PAD + ax * (rw - 2 * PAD), PAD + ay * (rh - 2 * PAD)
        sh = l.c.get('sombra'); m = int(sh.get('blur', 20) * self.K * 2 + 2) if sh else 0
        ox, oy = Tx - Ax, Ty - Ay
        if abs(rotd) < 1e-6 and abs(kx - 1) < 1e-6 and abs(ky - 1) < 1e-6 and abs(ox - round(ox)) < 1e-3 and abs(oy - round(oy)) < 1e-3 and not m:
            out = img.convert('RGBA'); bx, by = round(ox), round(oy)          # atajo: sin remuestreo
        else:
            cs, sn = math.cos(rot), math.sin(rot)
            pts = [(Tx + cs * (qx - Ax) / kx - sn * (qy - Ay) / ky, Ty + sn * (qx - Ax) / kx + cs * (qy - Ay) / ky)
                   for qx, qy in ((0, 0), (rw, 0), (rw, rh), (0, rh))]
            bx = math.floor(min(p[0] for p in pts)) - m; by = math.floor(min(p[1] for p in pts)) - m
            ex = math.ceil(max(p[0] for p in pts)) + m; ey = math.ceil(max(p[1] for p in pts)) + m
            # recorta al lienzo (+ margen de sombra) antes de remuestrear
            cx0, cy0 = max(bx, -m - 64), max(by, -m - 64); cx1, cy1 = min(ex, self.W + m + 64), min(ey, self.H + m + 64)
            if cx1 <= cx0 or cy1 <= cy0: return
            bx, by = cx0, cy0
            a_, b_ = kx * cs, kx * sn; d_, e_ = -ky * sn, ky * cs
            c_ = Ax + kx * (cs * (bx - Tx) + sn * (by - Ty)); f_ = Ay + ky * (-sn * (bx - Tx) + cs * (by - Ty))
            out = img.transform((cx1 - cx0, cy1 - cy0), Image.AFFINE, (a_, b_, c_, d_, e_, f_), resample=Image.BILINEAR).convert('RGBA')
        if op < 0.999:
            out.putalpha(out.getchannel('A').point(lambda v: round(v * op)))
        if sh:
            al = out.getchannel('A').filter(ImageFilter.GaussianBlur(sh.get('blur', 20) * self.K))
            so = sh.get('opacidad', 0.6); sim = Image.new('RGBA', out.size, (0, 0, 0, 0)); sim.putalpha(al.point(lambda v: round(v * so)))
            self.pegar(cv, sim, bx + round(sh.get('dx', 0) * self.K), by + round(sh.get('dy', 12) * self.K), 'normal')
        self.pegar(cv, out, bx, by, l.c.get('mezcla', 'normal'))

    def pegar(self, cv, img, x, y, modo):
        w, h = img.size
        x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, self.W), min(y + h, self.H)
        if x1 <= x0 or y1 <= y0: return
        box = (x0 - x, y0 - y, x1 - x, y1 - y)
        if modo == 'normal':
            cv.alpha_composite(img, dest=(x0, y0), source=box); return
        src = img.crop(box); dst = cv.crop((x0, y0, x1, y1))
        op = {'suma': ImageChops.add, 'pantalla': ImageChops.screen, 'multiplicar': ImageChops.multiply}.get(modo)
        if op is None: raise ValueError(f'mezcla desconocida: {modo}')
        drgb = dst.convert('RGB'); sa = src.getchannel('A')
        mix = Image.composite(op(drgb, src.convert('RGB')), drgb, sa)          # mezcla ponderada por el alfa de la capa
        mix.putalpha(ImageChops.screen(dst.getchannel('A'), sa))              # alfa = sa + da − sa·da
        cv.paste(mix, (x0, y0))
