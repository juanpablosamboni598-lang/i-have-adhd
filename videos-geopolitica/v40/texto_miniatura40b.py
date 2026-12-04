"""Miniatura v40 (versión 2): imagen generada por el dueño + textos "2.000 MILLONES" y "¿SE LO DIGO?".
Uso: texto_miniatura40b.py <imagen.png> <salida.jpg>"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
src, out = sys.argv[1:3]
im = Image.open(src).convert('RGB').resize((1920, 1080), Image.LANCZOS)
im = ImageEnhance.Contrast(im).enhance(1.04)
B = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
OSC = '#120A1E'

def sombra(im, dibujar, blur=14, a=0.7):
    m = Image.new('L', im.size, 0); dibujar(ImageDraw.Draw(m))
    return Image.composite(Image.new('RGB', im.size, 'black'), im, m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * a)))

# "2.000 MILLONES" arriba, entre los dos personajes (sobre el tablero)
f = ImageFont.truetype(B, 100); x = 1030
for i, T in enumerate(['2.000', 'MILLONES']):
    yy = 80 + i * 108
    im = sombra(im, lambda d: d.text((x + 8, yy + 12), T, font=f, anchor='mm', stroke_width=22, fill=255))
    d = ImageDraw.Draw(im)
    d.text((x, yy), T, font=f, anchor='mm', fill='#FFD23F', stroke_width=18, stroke_fill=OSC)

# "¿SE LO DIGO?" en la franja oscura de abajo
d = ImageDraw.Draw(im)
d.rectangle([0, 925, 1920, 1080], fill=OSC)
f = ImageFont.truetype(B, 132)
im = sombra(im, lambda d: d.text((966, 1006), '¿SE LO DIGO?', font=f, anchor='mm', stroke_width=12, fill=255), blur=10, a=0.6)
d = ImageDraw.Draw(im)
d.text((960, 1000), '¿SE LO DIGO?', font=f, anchor='mm', fill='white', stroke_width=8, stroke_fill='#FF2E63')
im.save(out, quality=92)
