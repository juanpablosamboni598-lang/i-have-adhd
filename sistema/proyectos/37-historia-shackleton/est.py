"""Piezas comunes de las 4 pruebas (texto como PNG con tracking, planos, encuadres). Medidas de texto: px sobre 1080 de ancho."""
import os, sys, json, hashlib, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); TMP = f'{AQ}/tmp'; os.makedirs(TMP, exist_ok=True)
FU = {'bold': '/usr/share/fonts/opentype/inter/Inter-Bold.otf', 'semi': '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',
      'med': '/usr/share/fonts/opentype/inter/Inter-Medium.otf',
      'arial': '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf', 'arialb': '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',
      'times': '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf',
      'gara': f'{AQ}/fuentes/EBGaramond-Italic.ttf', 'lora': f'{AQ}/fuentes/Lora.ttf'}
BL, NG, AZ = (255, 255, 255), (17, 17, 17), (47, 125, 246)
S = 3                                                            # supermuestreo del PNG de texto

def ancho(t, fu, tam, tr=-0.02):
    f = ImageFont.truetype(FU[fu], round(tam * S)); return (f.getlength(t) + tr * tam * S * len(t)) / S

def png(segs, tam, tr=-0.02):
    """segs [(texto, fuente, rgb)] en una línea → (ruta, ancho, alto) en px de 1080. Caja de alto fijo: la línea base no salta."""
    k = hashlib.md5(json.dumps([segs, tam, tr]).encode()).hexdigest()[:14]; out = f'{TMP}/t_{k}.png'
    w = sum(ancho(t, f, tam, tr) for t, f, _ in segs); p = tam * .3; W, H = w + 2 * p, tam * 1.6
    if not os.path.exists(out):
        im = Image.new('RGBA', (round(W * S), round(H * S)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = p * S
        for t, fu, c in segs:
            f = ImageFont.truetype(FU[fu], round(tam * S))
            for i, ch in enumerate(t):
                d.text((x + f.getlength(t[:i + 1]) - f.getlength(ch) + i * tr * tam * S, 1.15 * tam * S), ch, font=f, fill=tuple(c) + (255,), anchor='ls')
            x += (f.getlength(t) + tr * tam * S * len(t))
        im.save(out)
    return out, W, H

class Doc:
    def __init__(s, W, H, dur, fps=30): s.W, s.H, s.dur, s.fps = W, H, dur, fps; s.K = W / 1080; s.h = H / s.K; s.C = []; s.sfx = []; s.txt = []
    def plano(s, t0, t1, capas, fondo=(0, 0, 0), fx=()):
        q = lambda t: round(t * s.fps) / s.fps
        t0, t1 = q(t0), q(t1)
        for c in capas: c['t0'] = round(t0 + c.pop('d0', 0) - .002, 4); c['t1'] = round(t0 + c.pop('d1', t1 - t0 + .05), 4)
        s.C.append({'tipo': 'grupo', 't0': t0, 't1': t1, 'z': len(s.C), 'capas': capas, 'fondo': list(fondo), 'r_max': 1.0, 'fx': list(fx)})
    def linea(s, segs, tam, t0, t1, x=.5, y=.5, ali=.5, tr=-.02, z=500, sombra=None, entra=.1, **k):
        p, w, h = png(segs, tam, tr); pad = tam * .3
        X = x if ali == .5 else x - pad / 1080 if ali == 0 else x
        c = {'tipo': 'imagen', 'src': p, 'ancho': w / 1080, 't0': round(t0, 4), 't1': round(t1, 4), 'x': X, 'y': y - .0 * tam / s.h, 'z': z, 'ancla': [ali, (1.15 - .36) / 1.6], **k}
        if entra and t0 > .01: c['opacidad'] = [[0, 0.2, 'lin'], [entra, 1]]
        if sombra: c['sombra'] = {'blur': tam * .22, 'opacidad': sombra, 'dy': tam * .04, 'dx': 0}
        s.C.append(c); s.txt.append((''.join(a for a, _, _ in segs), t0, t1, X, y, w)); return c
    def crece(s, pal, t1, tam, x=.5, y=.5, recentra=True, sombra=.55, tr=-.02, esp=.27, entra=.1, **k):
        """pal [(texto, t, fuente, rgb)]: entran una a una; recentra=True → la línea se vuelve a centrar con cada palabra."""
        A = [ancho(p[0], p[2], tam, tr) for p in pal]; e = esp * tam
        for i, (t, t0, fu, c) in enumerate(pal):
            ks = []
            for j in range(i if recentra else len(pal) - 1, len(pal)):
                tot = sum(A[:j + 1]) + e * j; cx = x * 1080 - tot / 2 + sum(A[:i]) + e * i + A[i] / 2
                ks.append([round(max(0, pal[j][1] - t0), 4), cx / 1080, 'hold'])
            s.linea([(t, fu, c)], tam, t0, t1, ks if len(ks) > 1 else ks[0][1], y, tr=tr, sombra=sombra, entra=entra, **k)
    def marca(s, tr, y, tam=11.5, rgb=None):
        for a, b, cl in tr: s.linea([('@juavxf', 'med', NG if cl else BL)], tam, a, b, .5, y, tr=0, z=600, entra=0, opacidad=.6)
    def guardar(s, n, audio): 
        json.dump({'ancho': s.W, 'alto': s.H, 'fps': s.fps, 'dur': s.dur, 'fondo': [0, 0, 0], 'capas': s.C, 'audio': f'{AQ}/{n}.wav'}, open(f'{AQ}/{n}.json', 'w'), ensure_ascii=False)
        sys.path.insert(0, '/home/user/i-have-adhd/sistema/engine/motor'); import mezcla
        if s.sfx: audio['sfx'] = [[f'{SX}/{a}.wav', t, g] for a, t, g in s.sfx]
        mezcla.mezclar({'dur': s.dur, **audio}, f'{AQ}/{n}.wav')
SX = '/home/user/tiktok-marcas/videos/35-offwhite/sfx'

def rec(src, asp, x=.5, y=.5, h=1.0, alto=1080, ext='jpg', f=None, tag=''):
    """Recorta src (ruta o imagen con tag) a proporción asp; h = alto del recorte en fracción. f(img) la transforma."""
    b = tag or os.path.basename(src)[:-4]; out = f'{TMP}/r_{b}_{asp:.2f}_{x:.2f}_{y:.2f}_{h:.2f}_{alto}{f.__name__ if f else ""}.{ext}'
    if not os.path.exists(out):
        im = Image.open(src).convert('RGBA' if ext == 'png' else 'RGB'); iw, ih = im.size; ch = h * ih; cw = ch * asp
        if cw > iw: cw = iw; ch = cw / asp
        x0 = min(max(x * iw - cw / 2, 0), iw - cw); y0 = min(max(y * ih - ch / 2, 0), ih - ch)
        im = im.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((round(alto * asp), alto), Image.LANCZOS)
        if f: im = f(im)
        im.save(out, **({'quality': 94} if ext == 'jpg' else {}))
    return out

def ajusta(m,w,h):
    from PIL import ImageOps; return ImageOps.fit(m,(w,h),Image.LANCZOS)

def cuadro(clip, t):
    out = f'{TMP}/c_{clip}_{t}.png'
    if not os.path.exists(out): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', f'{AQ}/clip/{clip}.mp4', '-frames:v', '1', out], check=True)
    return out

def silueta(src, n):
    out = f'{TMP}/s_{n}.png'
    if not os.path.exists(out):
        from rembg import remove, new_session
        im = remove(Image.open(src).convert('RGB'), session=new_session('isnet-general-use'))
        from scipy import ndimage                                 # solo la persona principal: la mancha más grande
        a = np.asarray(im).copy(); l, k = ndimage.label(a[..., 3] > 90)
        if k > 1: g = 1 + np.argmax(ndimage.sum(np.ones_like(l), l, range(1, k + 1))); m = ndimage.binary_dilation(l == g, iterations=3); a[..., 3] = a[..., 3] * m
        Image.fromarray(a).save(out)
    return out

def orilla(im):
    """Bordes desenfocados y algo oscuros (lente)."""
    w, h = im.size; yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2))
    m = Image.fromarray((np.clip((r - .62) / .45, 0, 1) * 255).astype(np.uint8)); q = im.filter(ImageFilter.GaussianBlur(h * .012))
    im = Image.composite(q, im, m); a = np.asarray(im, float) * (1 - .28 * np.clip((r - .5) / .9, 0, 1))[..., None]; return Image.fromarray(a.astype(np.uint8))

def gris(W=1920, H=1080):
    out = f'{TMP}/gris{W}.png'
    if not os.path.exists(out):
        yy, xx = np.mgrid[0:H, 0:W]; r = np.clip(np.hypot((xx - W / 2) / (W * .62), (yy - H / 2) / (H * .72)), 0, 1)[..., None] ** 1.5
        a = np.array([238, 237, 239]) * (1 - r) + np.array([196, 194, 198]) * r + np.random.default_rng(1).uniform(-1.5, 1.5, (H, W, 1)); Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(out)
    return out

def im(src, **k): return {'tipo': 'imagen', 'src': src, 'ajuste': 'cubrir', **k}
def vid(c, desde=0, **k): return {'tipo': 'video', 'src': c if '/' in c else f'{AQ}/clip/{c}.mp4', 'ajuste': 'cubrir', 'desde': desde, **k}
def zoom(d, a=1.0, b=1.06, c='lin'): return {'escala': [[0, a, c], [d, b]]}

def voz(out=f'{AQ}/voz10.wav'):
    """Primeros 12 s de la voz de Will ya grabada, con las pausas cortas (como la locución de los originales)."""
    V = '/home/user/i-have-adhd/sistema/proyectos/34-salvarte-estrategia/voz_will.mp3'
    T = [(0, 1.42), (1.98, 3.90), (3.98, 4.78), (5.5, 6.95), (7.28, 8.2), (8.46, 9.55), (9.74, 10.88), (11.4, 12.42)]
    W = json.load(open(V.replace('voz_will.mp3', 'words.json'))); x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', V, '-ac', '1', '-ar', '44100', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    y = []; w = []; t = 0.0
    for a, b in T:
        s = x[int(a * 44100):int(b * 44100)].copy(); n = 500; s[:n] *= np.linspace(0, 1, n); s[-n:] *= np.linspace(1, 0, n); y.append(s)
        w += [(p, round(t + i - a, 3), round(t + j - a, 3)) for p, i, j in W if a - .05 <= i < b]; t += len(s) / 44100
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', '44100', '-i', '-', '-af', 'loudnorm=I=-16:TP=-2', '-ar', '44100', out], input=np.concatenate(y).tobytes(), check=True)
    json.dump(w, open(f'{AQ}/words10.json', 'w')); return t, w
if __name__ == '__main__': print(voz())
