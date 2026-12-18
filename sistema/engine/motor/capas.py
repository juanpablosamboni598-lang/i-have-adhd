"""Fuentes de capa. Cada fuente entrega, para un instante t, una imagen PIL 'RGBa'
(premultiplicada) y su resolución r = píxeles de raster por píxel lógico.

Tipos: color, imagen, video, texto, grupo.
Tamaño lógico (lw, lh) = tamaño en píxeles del lienzo padre con escala 1.
"""
import os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import kf

HERE = os.path.dirname(os.path.abspath(__file__))
FUENTES = {
    'bold': '/usr/share/fonts/opentype/inter/Inter-Bold.otf',
    'black': '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',
    'medium': '/usr/share/fonts/opentype/inter/Inter-Medium.otf',
    'serif': os.path.join(HERE, '..', '..', 'fonts', 'InstrumentSerif-Italic.ttf'),
    'serif_r': os.path.join(HERE, '..', '..', 'fonts', 'InstrumentSerif-Regular.ttf'),
    'pop': os.path.join(HERE, '..', '..', 'fonts', 'Poppins-Bold.ttf'),
    'pop_xb': os.path.join(HERE, '..', '..', 'fonts', 'Poppins-ExtraBold.ttf'),
    'pop_r': os.path.join(HERE, '..', '..', 'fonts', 'Poppins-Regular.ttf'),
}
MAX_RASTER = 4096


def resolucion(c):
    """Escala máxima que alcanzará la capa → raster suficiente para no perder nitidez."""
    dur = c['t1'] - c['t0']
    _, smax = kf.rango(c.get('escala', 1.0), t0=0, t1=dur)
    return max(1.0, float(smax))


def redondear(img, radio, borde=0, color_borde=(255, 255, 255)):
    """Esquinas redondeadas y marco (para tarjetas y fotos de collage). img RGBA."""
    if borde:
        w, h = img.size; b = int(borde)
        fondo = Image.new('RGBA', (w + 2 * b, h + 2 * b), color_borde + (255,)); fondo.paste(img, (b, b), img); img = fondo
    if radio:
        m = Image.new('L', img.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, img.size[0] - 1, img.size[1] - 1], int(radio), fill=255)
        a = np.minimum(np.asarray(img.getchannel('A')), np.asarray(m)); img.putalpha(Image.fromarray(a))
    return img


def tam_logico(iw, ih, c, CW, CH):
    aj = c.get('ajuste', 'ancho')
    if aj == 'cubrir': return float(CW), float(CH)
    if aj == 'contener':
        s = min(CW / iw, CH / ih); return iw * s, ih * s
    lw = c.get('ancho', 1.0) * CW
    if 'alto' in c: return lw, c['alto'] * CH                    # caja fija → recorte tipo cubrir
    return lw, lw * ih / iw


def ajustar(img, tw, th):
    """Escala img para cubrir (tw, th) y recorta al centro."""
    iw, ih = img.size; s = max(tw / iw, th / ih)
    img = img.resize((max(1, round(iw * s)), max(1, round(ih * s))), Image.LANCZOS)
    x0 = (img.size[0] - tw) // 2; y0 = (img.size[1] - th) // 2
    return img.crop((x0, y0, x0 + tw, y0 + th))


class Fuente:
    estatica = True
    def __init__(self, c, CW, CH, K):
        self.c, self.CW, self.CH, self.K = c, CW, CH, K
    def cerrar(self): pass


class Color(Fuente):
    def __init__(self, c, CW, CH, K):
        super().__init__(c, CW, CH, K)
        self.lw, self.lh = c.get('w', 1.0) * CW, c.get('h', 1.0) * CH; self.r = 1.0
        im = Image.new('RGBA', (max(1, round(self.lw)), max(1, round(self.lh))), tuple(c.get('rgb', [0, 0, 0])) + (255,))
        im = redondear(im, c.get('radio', 0) * K)
        self.img = im.convert('RGBa')
    def imagen(self, t): return self.img, self.r


class Imagen(Fuente):
    def __init__(self, c, CW, CH, K):
        super().__init__(c, CW, CH, K)
        src = Image.open(c['src']).convert('RGBA')
        self.r = resolucion(c)
        if c.get('mascara'):                                     # imagen dentro de las letras
            mc = dict(c['mascara']); mc.setdefault('fuente', 'black')
            m, self.lw, self.lh = render_texto(mc, K, self.r)
            im = ajustar(src, m.size[0], m.size[1]); im = filtros(im, c, K, self.r)
            im.putalpha(m.getchannel('A')); self.img = im.convert('RGBa'); return
        self.lw, self.lh = tam_logico(*src.size, c, CW, CH)
        self.r = min(self.r, MAX_RASTER / max(self.lw, self.lh))
        im = ajustar(src, max(1, round(self.lw * self.r)), max(1, round(self.lh * self.r)))
        im = filtros(im, c, K, self.r)
        b = c.get('borde', 0) * K * self.r
        im = redondear(im, c.get('radio', 0) * K * self.r, b, tuple(c.get('color_borde', [255, 255, 255])))
        if b: self.lw += 2 * b / self.r; self.lh += 2 * b / self.r
        self.img = im.convert('RGBa')
    def imagen(self, t): return self.img, self.r


class Video(Fuente):
    estatica = False
    def __init__(self, c, CW, CH, K, fps):
        super().__init__(c, CW, CH, K); self.fps = fps
        w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                        '-of', 'csv=p=0', c['src']], capture_output=True, text=True, check=True).stdout.strip().split(','))
        self.lw, self.lh = tam_logico(w, h, c, CW, CH)
        self.r = min(resolucion(c), MAX_RASTER / max(self.lw, self.lh))
        if c.get('blur'): self.r = 0.3                           # fondo desenfocado: se decodifica chico y se agranda
        self.rw, self.rh = max(2, round(self.lw * self.r)) // 2 * 2, max(2, round(self.lh * self.r)) // 2 * 2
        self.p = None; self.idx = -1; self.cur = None
    def _abrir(self):
        c = self.c; vel = c.get('velocidad', 1.0)
        vf = (f"setpts=PTS/{vel},fps={self.fps},scale={self.rw}:{self.rh}:force_original_aspect_ratio=increase,"
              f"crop={self.rw}:{self.rh}")
        if c.get('bn'): vf += ',hue=s=0'
        if 'brillo' in c: b = c['brillo']; vf += f',colorchannelmixer=rr={b}:gg={b}:bb={b}'
        if c.get('blur'): vf += f",gblur=sigma={max(0.5, c['blur'] * self.K * self.r):.2f}"
        dur = (c['t1'] - c['t0']) * vel + 0.5
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(c.get('desde', 0)), '-t', str(dur), '-i', c['src'],
                                   '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE)
        self.fs = self.rw * self.rh * 4
    def imagen(self, t):
        if self.p is None: self._abrir()
        want = int((t - self.c['t0']) * self.fps + 1e-6)
        while self.idx < want:
            b = self.p.stdout.read(self.fs)
            if len(b) < self.fs: break                           # fin del clip: congela el último cuadro
            self.cur = b; self.idx += 1
        if self.cur is None: self.cur = bytes(self.fs)
        im = Image.frombytes('RGBA', (self.rw, self.rh), self.cur)
        rad = self.c.get('radio', 0); bor = self.c.get('borde', 0)
        if rad or bor: im = redondear(im, rad * self.K * self.r, bor * self.K * self.r)
        return im.convert('RGBa'), self.r
    def cerrar(self):
        if self.p: self.p.kill(); self.p.wait(); self.p.stdout.close(); self.p = None


def render_texto(c, K, r):
    """Imagen RGBA del texto c (a resolución r). Devuelve (img, ancho_lógico, alto_lógico)."""
    f = ImageFont.truetype(FUENTES.get(c.get('fuente', 'black'), c.get('fuente')), max(4, round(c.get('tam', 90) * K * r)))
    txt = c['texto']; d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    esp = round(c.get('interlineado', 0.12) * f.size); al = c.get('alinear', 'center')
    bb = [round(v) for v in d0.multiline_textbbox((0, 0), txt, font=f, spacing=esp, align=al)]
    pad = round(f.size * 0.15)
    w, h = bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).multiline_text((pad - bb[0], pad - bb[1]), txt, font=f, spacing=esp, align=al,
                                      fill=tuple(c.get('rgb', [255, 255, 255])) + (255,),
                                      stroke_width=round(c.get('contorno', 0) * K * r), stroke_fill=tuple(c.get('rgb_contorno', [0, 0, 0])))
    return im, w / r, h / r


def filtros(im, c, K, r):
    """bn, brillo, contraste, tinte [r,g,b,fuerza], blur (px lógicos) sobre una imagen RGBA."""
    from PIL import ImageEnhance, ImageFilter, ImageOps
    if not any(k in c for k in ('bn', 'brillo', 'contraste', 'tinte', 'blur')): return im
    a = im.getchannel('A'); rgb = im.convert('RGB')
    if c.get('bn'): rgb = ImageOps.grayscale(rgb).convert('RGB')
    if 'contraste' in c: rgb = ImageEnhance.Contrast(rgb).enhance(c['contraste'])
    if 'brillo' in c: rgb = ImageEnhance.Brightness(rgb).enhance(c['brillo'])
    if 'tinte' in c:
        t = c['tinte']; rgb = Image.blend(rgb, Image.new('RGB', rgb.size, tuple(t[:3])), t[3] if len(t) > 3 else 0.3)
    if c.get('blur'): rgb = rgb.filter(ImageFilter.GaussianBlur(c['blur'] * K * r))
    rgb.putalpha(a); return rgb


class Texto(Fuente):
    def __init__(self, c, CW, CH, K):
        super().__init__(c, CW, CH, K)
        self.r = resolucion(c)
        im, self.lw, self.lh = render_texto(c, K, self.r)
        self.img = im.convert('RGBa')
    def imagen(self, t): return self.img, self.r


class Grupo(Fuente):
    estatica = False
    def __init__(self, c, CW, CH, K, fps):
        super().__init__(c, CW, CH, K)
        from compositor import Compositor
        self.lw, self.lh = c.get('w', 1.0) * CW, c.get('h', 1.0) * CH
        self.r = min(resolucion(c), c.get('r_max', 1.5))          # cámara: tope de raster para no disparar memoria
        self.sub = Compositor(round(self.lw * self.r), round(self.lh * self.r), c.get('capas', []), fps=fps,
                              K=K * self.r, fondo=c.get('fondo'))
    def imagen(self, t):
        return self.sub.render_img(t).convert('RGBa'), self.r
    def cerrar(self): self.sub.cerrar()


def crear(c, CW, CH, K, fps):
    t = c['tipo']
    if t == 'color': return Color(c, CW, CH, K)
    if t == 'imagen': return Imagen(c, CW, CH, K)
    if t == 'video': return Video(c, CW, CH, K, fps)
    if t == 'texto': return Texto(c, CW, CH, K)
    if t == 'grupo': return Grupo(c, CW, CH, K, fps)
    raise ValueError(f'tipo de capa desconocido: {t}')
