"""Acabado 2D sobre las dos capas (gente y fondo): desenfoque del fondo, luz, color, tiza, destellos. Medidas en pixeles de 1080x1920."""
import os, math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageChops
LETRA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'letras', 'CabinSketch-Bold.ttf')
def junta(gente, fondo, enfoque=0., oscurece=1., gris=0., tinte=(70, 58, 110)):
    """enfoque = sigma en px a 1080 de ancho. gris 0..1 = mundo congelado: el fondo pierde color y va al tinte"""
    k = fondo.width / 1080; f = fondo.convert('RGB')
    if enfoque: f = f.filter(ImageFilter.GaussianBlur(enfoque * k))
    if gris: g = np.asarray(f.convert('L'), float)[..., None] / 255; t = np.array(tinte, float); h = t * .55 + (np.array([226, 220, 240]) - t * .55) * g; f = Image.fromarray(np.uint8(np.asarray(f, float) * (1 - gris) + h * gris))
    if oscurece != 1: f = ImageEnhance.Brightness(f).enhance(oscurece)
    f = f.convert('RGBA'); f.alpha_composite(gente.convert('RGBA')); return f.convert('RGB')
def pincel(im, fuerza=.04, semilla=4):
    """textura de pincel seco muy suave, vetas diagonales"""
    w, h = im.size; r = np.random.default_rng(semilla).random((h // 6 + 1, w // 40 + 1)); t = np.asarray(Image.fromarray(np.uint8(r * 255)).resize((w, h), Image.BICUBIC).rotate(12, Image.BICUBIC, fillcolor=128), float) / 255 - .5
    return Image.fromarray(np.uint8(np.clip(np.asarray(im.convert('RGB'), float) * (1 + fuerza * 2 * t[..., None]), 0, 255)))
def calido(im, f=.10, color=(255, 214, 160)):
    """luz de la escena: tine los claros"""
    a = np.asarray(im, float); l = (a.mean(2, keepdims=True) / 255) ** 1.6 * f; return Image.fromarray(np.uint8(np.clip(a * (1 - l) + a * np.array(color, float) / 235 * l + 10 * l, 0, 255)))
def vineta(im, fuerza=.28):
    w, h = im.size; y, x = np.mgrid[0:h, 0:w]; r = np.hypot((x / w - .5) * 1.25, (y / h - .5) * 1.05); m = 1 - fuerza * np.clip((r - .38) / .42, 0, 1)[..., None] ** 1.5; t = np.array([.86, .80, 1.0]); return Image.fromarray(np.uint8(np.asarray(im, float) * (m + (1 - m) * t * .35)))
def haz(im, fuerza=.13, x=.18, ancho=.30, color=(255, 236, 196)):
    """rayo de luz diagonal"""
    w, h = im.size; o = Image.new('L', (w // 4, h // 4)); d = ImageDraw.Draw(o); W, H = o.size; d.polygon([(W * (x - .1), 0), (W * (x + ancho - .1), 0), (W * (x + ancho + .55), H), (W * (x + .40), H)], fill=int(255 * fuerza)); o = o.filter(ImageFilter.GaussianBlur(W * .03)).resize((w, h)); return ImageChops.screen(im, Image.composite(Image.new('RGB', im.size, color), Image.new('RGB', im.size), o))
def motas(im, t, n=26, semilla=2, color=(255, 240, 205), quietas=False):
    w, h = im.size; k = min(w, h) / 1080; r = random.Random(semilla); o = Image.new('RGBA', im.size); d = ImageDraw.Draw(o); t = 0 if quietas else t
    for _ in range(n): x0, y0, v, f, q = r.random(), r.random(), r.uniform(.01, .04), r.uniform(0, 6), r.uniform(2, 5.5); x = (x0 + .02 * math.sin(t * 1.3 + f)) % 1 * w; y = (y0 - v * t) % 1 * h; d.ellipse([x - q * k, y - q * k, x + q * k, y + q * k], fill=(*color, int(70 + 60 * math.sin(t * 2 + f))))
    im = im.convert('RGBA'); im.alpha_composite(o); return im.convert('RGB')
def tiza(im, texto, xy, alto, giro=0., color='#F7F1E5', escala=1., rayas=0, alfa=1., semilla=1, borde='#1C142E'):
    """texto de tiza centrado en xy, con borde oscuro para que se lea y rayitas de golpe opcionales"""
    k = min(im.size) / 1080; f = ImageFont.truetype(LETRA, max(4, int(alto * k * escala))); c = Image.new('RGBA', im.size); d = ImageDraw.Draw(c); x, y = xy[0] * k, xy[1] * k; d.text((x, y), texto, font=f, fill=color, anchor='mm', stroke_width=max(1, int(alto * .055 * k)), stroke_fill=borde); d.text((x, y), texto, font=f, fill=color, anchor='mm', stroke_width=max(1, int(alto * .012 * k)), stroke_fill=color)
    R = random.Random(semilla)
    for i in range(rayas): a = 2 * math.pi * (i + R.uniform(-.2, .2)) / rayas; r0, r1 = alto * .72 * k * escala, alto * R.uniform(.86, .98) * k * escala; P = [(x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * r1, y + math.sin(a) * r1)]; d.line(P, fill=borde, width=int(15 * k)); d.line(P, fill=color, width=max(1, int(8 * k)))
    c = c.rotate(giro, Image.BICUBIC, center=(x, y)); 
    if alfa < 1: c.putalpha(c.getchannel('A').point(lambda v: int(v * alfa)))
    im = im.convert('RGBA'); im.alpha_composite(c); return im.convert('RGB')
def destello(im, f, color=(255, 250, 238)): return Image.blend(im, Image.new('RGB', im.size, color), min(1, max(0, f))) if f > 0 else im
def lineas(im, centro, n=34, r0=.42, color='#1C142E', semilla=1, alfa=.8):
    """lineas de velocidad hacia el centro"""
    w, h = im.size; R = random.Random(semilla); o = Image.new('RGBA', im.size); d = ImageDraw.Draw(o); cx, cy = centro[0] * w, centro[1] * h; D = math.hypot(w, h) * .7
    for i in range(n): a = 2 * math.pi * (i + R.uniform(-.4, .4)) / n; q = r0 * h * R.uniform(.85, 1.25); e = R.uniform(.004, .013); d.polygon([(cx + math.cos(a) * q, cy + math.sin(a) * q), (cx + math.cos(a - e) * D, cy + math.sin(a - e) * D), (cx + math.cos(a + e) * D, cy + math.sin(a + e) * D)], fill=color)
    o.putalpha(o.getchannel('A').point(lambda v: int(v * alfa))); im = im.convert('RGBA'); im.alpha_composite(o); return im.convert('RGB')
def cuadricula(im, paso=90, color=(120, 146, 205), alfa=26):
    w, h = im.size; k = min(w, h) / 1080; o = Image.new('RGBA', im.size); d = ImageDraw.Draw(o)
    for x in np.arange(0, w, paso * k): d.line([(x, 0), (x, h)], fill=(*color, alfa), width=max(1, int(2 * k)))
    for y in np.arange(0, h, paso * k): d.line([(0, y), (w, y)], fill=(*color, alfa), width=max(1, int(2 * k)))
    im = im.convert('RGBA'); im.alpha_composite(o); return im.convert('RGB')
def _trazo(d, P, w, color, borde, k): d.line(P, fill=borde, width=int((w + 14) * k), joint='curve'); d.line(P, fill=color, width=max(1, int(w * k)), joint='curve')
def flecha(im, a, b, punta, semilla=1, color='#F7F1E5', borde='#1C142E', w=20):
    """flecha de tiza de a hacia punta, con temblor de dibujo a mano"""
    k = min(im.size) / 1080; R = random.Random(semilla); q = lambda p: ((p[0] + R.uniform(-4, 4)) * k, (p[1] + R.uniform(-4, 4)) * k); d = ImageDraw.Draw(im); x, y = punta; m_ = ((a[0] + x) / 2, min(a[1], y) - abs(x - a[0]) * .25 + (y - a[1]) * .3); P = [q(((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * m_[0] + t * t * x, (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * m_[1] + t * t * y)) for t in np.linspace(0, 1, 9)]; _trazo(d, P, w, color, borde, k)
    for s in (-1, 1): _trazo(d, [q((x + s * 48, y - 52)), (x * k, y * k)], w, color, borde, k)
    return im
def aro(im, c, r, alfa=1., semilla=1, color='#F7F1E5', borde='#1C142E'):
    """circulo de tiza alrededor de un detalle"""
    k = min(im.size) / 1080; R = random.Random(semilla); o = Image.new('RGBA', im.size); d = ImageDraw.Draw(o); P = [((c[0] + math.cos(t) * (r + R.uniform(-5, 5)) * 1.15) * k, (c[1] + math.sin(t) * (r + R.uniform(-5, 5)) * .8) * k) for t in np.linspace(-1.2, 5.4, 34)]; _trazo(d, P, 14, color, borde, k); o.putalpha(o.getchannel('A').point(lambda v: int(v * alfa))); im = im.convert('RGBA'); im.alpha_composite(o); return im.convert('RGB')
