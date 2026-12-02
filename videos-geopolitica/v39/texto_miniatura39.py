"""Pone "ERES ELLA", la flecha "TÚ" y el aro "ESPEJO" sobre la miniatura IA del v39. Uso: texto_miniatura39.py <entrada> <salida.jpg>"""
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB').resize((1920, 1080), Image.LANCZOS)
im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.18)).enhance(1.08)
B = '/usr/share/fonts/opentype/inter/Inter-Black.otf'

def sombra(im, dibujar, blur=14, a=0.7):
    m = Image.new('L', im.size, 0); dibujar(ImageDraw.Draw(m))
    return Image.composite(Image.new('RGB', im.size, 'black'), im, m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * a)))

# titular en la franja negra
f = ImageFont.truetype(B, 190); x, y = 960, 962; T = 'ERES ELLA'
im = sombra(im, lambda d: d.text((x + 8, y + 12), T, font=f, anchor='mm', stroke_width=26, fill=255))
d = ImageDraw.Draw(im)
d.text((x, y), T, font=f, anchor='mm', fill='#FFD23F', stroke_width=22, stroke_fill='#120A1E')

# etiqueta del reflejo: "¿ESPEJO?" arriba a la izquierda, rosada
fs = ImageFont.truetype(B, 64); ex, ey = 300, 70
d.rounded_rectangle([ex - 175, ey - 48, ex + 175, ey + 48], 24, fill='#FF2E63', outline='white', width=6)
d.text((ex, ey + 2), 'REFLEJO', font=fs, anchor='mm', fill='white')

# flecha "TÚ" hacia la cara de Sofía
lx, ly = 1065, 92; fa, fb = (1100, 170), (1160, 262)
def flecha(d, w, c):
    d.line([(lx + 10, ly + 55), fa, fb], fill=c, width=w, joint='curve')
    ang = math.atan2(fb[1] - fa[1], fb[0] - fa[0]); L = 62 + w / 2
    pts = [fb] + [(fb[0] - L * math.cos(ang + s), fb[1] - L * math.sin(ang + s)) for s in (0.45, -0.45)]
    d.polygon(pts, fill=c)
im = sombra(im, lambda d: flecha(d, 34, 255), blur=10, a=0.6)
d = ImageDraw.Draw(im); flecha(d, 34, '#120A1E'); flecha(d, 18, '#FF2E63')
f = ImageFont.truetype(B, 120)
im = sombra(im, lambda d: d.text((lx + 6, ly + 8), 'TÚ', font=f, anchor='mm', stroke_width=20, fill=255))
d = ImageDraw.Draw(im)
d.text((lx, ly), 'TÚ', font=f, anchor='mm', fill='white', stroke_width=16, stroke_fill='#FF2E63')
im.save(out, quality=92)
