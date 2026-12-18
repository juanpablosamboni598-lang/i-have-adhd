"""Compositor: dibuja una pila de capas independientes en un instante t.

Cada capa: tipo, t0, t1, z, x, y (fracción del lienzo), escala, rot (grados, horario),
opacidad, ancla [ax, ay], mezcla (normal|suma|pantalla|multiplicar), sombra {blur, opacidad, dx, dy}.
x, y, escala, rot, opacidad y ancla aceptan keyframes (tiempo local a la capa, ver kf.py).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import kf, capas

PAD = 2


class Capa:
    def __init__(self, c, CW, CH, K, fps, orden):
        self.c = c; self.z = c.get('z', 0); self.orden = orden
        self.t0, self.t1 = c['t0'], c['t1']
        self.f = capas.crear(c, CW, CH, K, fps); self.abierta = True
        self._red = {}

    def p(self, k, defecto, tl):
        return kf.val(self.c.get(k, defecto), tl)

    def reducir(self, img, r, factor):
        """Raster reducido por un entero (evita aliasing al achicar) y con margen transparente de PAD px
        para que el bilineal suavice los bordes en movimientos sub-píxel. Cacheado si la fuente es estática."""
        key = (factor, id(img))
        if self.f.estatica and key in self._red: return self._red[key], r / max(factor, 1)
        im = img.reduce(factor) if factor > 1 else img
        out = Image.new('RGBa', (im.size[0] + 2 * PAD, im.size[1] + 2 * PAD), (0, 0, 0, 0)); out.paste(im, (PAD, PAD))
        if self.f.estatica: self._red[key] = out
        return out, r / max(factor, 1)


class Compositor:
    def __init__(self, W, H, capas_cfg, fps=30, K=1.0, fondo=None):
        self.W, self.H, self.fps, self.K = W, H, fps, K
        self.fondo = None if fondo is None else np.array(fondo, np.float32) / 255
        self.capas = [Capa(c, W, H, K, fps, i) for i, c in enumerate(capas_cfg)]
        self.capas.sort(key=lambda l: (l.z, l.orden))

    def cerrar(self):
        for l in self.capas: l.f.cerrar()

    def render_rgba(self, t):
        cv = np.zeros((self.H, self.W, 4), np.float32)
        if self.fondo is not None: cv[..., :3] = self.fondo; cv[..., 3] = 1
        for l in self.capas:
            if not (l.t0 <= t < l.t1):
                if t >= l.t1 and l.abierta and not l.f.estatica: l.f.cerrar()
                continue
            self.dibujar(cv, l, t)
        return cv

    def render(self, t):
        a = self.render_rgba(t)
        return np.clip(a[..., :3] * 255 + 0.5, 0, 255).astype(np.uint8)   # fondo negro implícito (premultiplicado)

    def dibujar(self, cv, l, t):
        tl = t - l.t0
        esc = float(l.p('escala', 1.0, tl)); op = float(l.p('opacidad', 1.0, tl))
        if esc <= 1e-4 or op <= 1e-4: return
        rot = math.radians(float(l.p('rot', 0.0, tl)))
        ax, ay = l.p('ancla', [0.5, 0.5], tl)
        Tx, Ty = float(l.p('x', 0.5, tl)) * self.W, float(l.p('y', 0.5, tl)) * self.H
        img0, r0 = l.f.imagen(t)
        k0 = r0 / esc                                            # píxeles de raster por píxel de lienzo
        img, r = l.reducir(img0, r0, int(k0 // 2) if k0 >= 4 else 1)
        k = r / esc; rw, rh = img.size
        Ax, Ay = PAD + ax * (rw - 2 * PAD), PAD + ay * (rh - 2 * PAD)
        cs, sn = math.cos(rot), math.sin(rot)
        # esquinas del raster en el lienzo
        pts = [(Tx + (cs * (qx - Ax) - sn * (qy - Ay)) / k, Ty + (sn * (qx - Ax) + cs * (qy - Ay)) / k)
               for qx, qy in ((0, 0), (rw, 0), (rw, rh), (0, rh))]
        sh = l.c.get('sombra'); m = 0
        if sh: m = int(sh.get('blur', 20) * self.K * 2 + 2)
        bx = math.floor(min(p[0] for p in pts)) - m; by = math.floor(min(p[1] for p in pts)) - m
        ex = math.ceil(max(p[0] for p in pts)) + m; ey = math.ceil(max(p[1] for p in pts)) + m
        if ex <= 0 or ey <= 0 or bx >= self.W or by >= self.H: return
        bw, bh = ex - bx, ey - by
        # mapa inverso lienzo → raster (coordenadas continuas)
        a_, b_ = k * cs, k * sn
        d_, e_ = -k * sn, k * cs
        c_ = Ax + k * (cs * (bx - Tx) + sn * (by - Ty))
        f_ = Ay + k * (-sn * (bx - Tx) + cs * (by - Ty))
        out = img.transform((bw, bh), Image.AFFINE, (a_, b_, c_, d_, e_, f_), resample=Image.BILINEAR)
        src = np.asarray(out).astype(np.float32) / 255.0 * op
        if sh:
            al = Image.fromarray((src[..., 3] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(sh.get('blur', 20) * self.K))
            sa = np.asarray(al).astype(np.float32) / 255.0 * sh.get('opacidad', 0.6)
            sarr = np.zeros_like(src); sarr[..., 3] = sa
            self.mezclar(cv, sarr, bx + round(sh.get('dx', 0) * self.K), by + round(sh.get('dy', 12) * self.K), 'normal')
        self.mezclar(cv, src, bx, by, l.c.get('mezcla', 'normal'))

    def mezclar(self, cv, src, x, y, modo):
        h, w = src.shape[:2]
        x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, self.W), min(y + h, self.H)
        if x1 <= x0 or y1 <= y0: return
        s = src[y0 - y:y1 - y, x0 - x:x1 - x]; d = cv[y0:y1, x0:x1]
        sa = s[..., 3:4]; da = d[..., 3:4]
        if modo == 'normal': d[..., :3] = s[..., :3] + d[..., :3] * (1 - sa)
        elif modo == 'suma': d[..., :3] = np.minimum(d[..., :3] + s[..., :3], 1)
        elif modo == 'pantalla': d[..., :3] = s[..., :3] + d[..., :3] - s[..., :3] * d[..., :3]
        elif modo == 'multiplicar': d[..., :3] = s[..., :3] * d[..., :3] + s[..., :3] * (1 - da) + d[..., :3] * (1 - sa)
        else: raise ValueError(f'mezcla desconocida: {modo}')
        d[..., 3:4] = sa + da * (1 - sa)
