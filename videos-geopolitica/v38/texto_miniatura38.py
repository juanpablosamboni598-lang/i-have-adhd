"""Pone "SE CUMPLE TODO" y la flecha "TÚ" sobre la miniatura IA del v38. Uso: texto_miniatura38.py <entrada> <salida.jpg>"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB').resize((1920, 1080), Image.LANCZOS)
B = '/usr/share/fonts/opentype/inter/Inter-Black.otf'

def sombra(im, dibujar, blur=14, a=0.7):
    m = Image.new('L', im.size, 0); dibujar(ImageDraw.Draw(m))
    return Image.composite(Image.new('RGB', im.size, 'black'), im, m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * a)))

# banda inferior oscura (tapa la franja borrosa de la imagen IA)
g = Image.new('L', im.size, 0); gd = ImageDraw.Draw(g)
for y in range(800, 1080): gd.line([(0, y), (1920, y)], fill=min(235, int(235 * (y - 800) / 90)))
im = Image.composite(Image.new('RGB', im.size, '#0A0618'), im, g.filter(ImageFilter.GaussianBlur(10)))

# titular
f = ImageFont.truetype(B, 178); x, y = 960, 965; T = 'SE CUMPLE TODO'
im = sombra(im, lambda d: d.text((x + 8, y + 12), T, font=f, anchor='mm', stroke_width=26, fill=255))
d = ImageDraw.Draw(im)
d.text((x, y), T, font=f, anchor='mm', fill='#FFD23F', stroke_width=24, stroke_fill='#120A1E')

# flecha "TÚ" (la etiqueta tapa el rectángulo borroso de arriba al centro)
lx, ly = 1010, 95; fa, fb = (935, 150), (815, 285)
def flecha(d, w, c):
    d.line([(lx - 40, ly + 45), fa, fb], fill=c, width=w, joint='curve')
    import math
    ang = math.atan2(fb[1] - fa[1], fb[0] - fa[0]); L = 62 + w / 2
    for s in (2.6, -2.6):
        d.line([fb, (fb[0] - L * math.cos(ang + s * 0.2), fb[1] - L * math.sin(ang + s * 0.2))], fill=c, width=w)
    pts = [fb] + [(fb[0] - L * math.cos(ang + s), fb[1] - L * math.sin(ang + s)) for s in (0.45, -0.45)]
    d.polygon(pts, fill=c)
im = sombra(im, lambda d: flecha(d, 34, 255), blur=10, a=0.6)
d = ImageDraw.Draw(im); flecha(d, 34, '#120A1E'); flecha(d, 18, '#FF2E63')
f = ImageFont.truetype(B, 120)
im = sombra(im, lambda d: d.text((lx + 6, ly + 8), 'TÚ', font=f, anchor='mm', stroke_width=20, fill=255))
d = ImageDraw.Draw(im)
d.text((lx, ly), 'TÚ', font=f, anchor='mm', fill='white', stroke_width=16, stroke_fill='#FF2E63')
im.save(out, quality=92)
