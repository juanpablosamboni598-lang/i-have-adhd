"""Miniatura v40: Xeno (t=6.0 s) y Sofía (t=14.5 s) del render propio, con "2.000 MILLONES", flecha "TÚ" y "¿SE LO DIGO?".
Uso: texto_miniatura40.py <frame_xeno.png> <frame_sofia.png> <salida.jpg>"""
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
fx, fs, out = sys.argv[1:4]
im = Image.new('RGB', (1920, 1080))
im.paste(Image.open(fx).convert('RGB').crop((480, 0, 1440, 1080)), (0, 0))
im.paste(Image.open(fs).convert('RGB').crop((480, 0, 1440, 1080)), (960, 0))
im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.15)).enhance(1.06)
B = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
OSC = '#120A1E'

def sombra(im, dibujar, blur=14, a=0.7):
    m = Image.new('L', im.size, 0); dibujar(ImageDraw.Draw(m))
    return Image.composite(Image.new('RGB', im.size, 'black'), im, m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * a)))

# franja inferior que tapa los subtítulos
d = ImageDraw.Draw(im)
d.rectangle([0, 860, 1920, 1080], fill=OSC)
d.line([(960, 0), (960, 860)], fill=OSC, width=10)
f = ImageFont.truetype(B, 170)
d.text((960, 968), '¿SE LO DIGO?', font=f, anchor='mm', fill='white', stroke_width=8, stroke_fill='#FF2E63')

# "2.000 MILLONES" arriba a la izquierda, amarillo
f = ImageFont.truetype(B, 132); x, y = 480, 110
for i, T in enumerate(['2.000', 'MILLONES']):
    yy = y + i * 140
    im = sombra(im, lambda d: d.text((x + 8, yy + 12), T, font=f, anchor='mm', stroke_width=24, fill=255))
    d = ImageDraw.Draw(im)
    d.text((x, yy), T, font=f, anchor='mm', fill='#FFD23F', stroke_width=20, stroke_fill=OSC)

# flecha "TÚ" hacia la cara de Xeno
lx, ly = 150, 470; fa, fb = (190, 560), (300, 620)
def flecha(d, w, c):
    d.line([(lx, ly + 55), fa, fb], fill=c, width=w, joint='curve')
    ang = math.atan2(fb[1] - fa[1], fb[0] - fa[0]); L = 58 + w / 2
    pts = [fb] + [(fb[0] - L * math.cos(ang + s), fb[1] - L * math.sin(ang + s)) for s in (0.45, -0.45)]
    d.polygon(pts, fill=c)
im = sombra(im, lambda d: flecha(d, 32, 255), blur=10, a=0.6)
d = ImageDraw.Draw(im); flecha(d, 32, OSC); flecha(d, 16, '#FF2E63')
f = ImageFont.truetype(B, 110)
im = sombra(im, lambda d: d.text((lx + 6, ly + 8), 'TÚ', font=f, anchor='mm', stroke_width=18, fill=255))
d = ImageDraw.Draw(im)
d.text((lx, ly), 'TÚ', font=f, anchor='mm', fill='white', stroke_width=14, stroke_fill='#FF2E63')
im.save(out, quality=92)
