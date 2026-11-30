"""Banner YouTube 2560x1440 con Xeno dentro de la zona segura (1546x423). Uso: banner.py <imagen_fuente> <salida>"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
src, out = sys.argv[1], sys.argv[2]
CROP = [float(v) for v in sys.argv[3].split(',')] if len(sys.argv) > 3 else [0, 0, 0.37, 0.66]
W, H, SW, SH = 2560, 1440, 1546, 423; X0, Y0 = (W - SW) // 2, (H - SH) // 2
im = Image.open(src).convert('RGB'); iw, ih = im.size
# fondo: la misma imagen ampliada, desenfocada y teñida
k = max(W / iw, H / ih); bg = im.resize((int(iw * k), int(ih * k)), Image.LANCZOS)
bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H)).filter(ImageFilter.GaussianBlur(28))
bg = ImageEnhance.Brightness(bg).enhance(0.55); tint = Image.new('RGB', (W, H), '#2A145C'); bg = Image.blend(bg, tint, 0.45)
if len(sys.argv) > 4 and sys.argv[4] == 'degradado':  # fondo liso con los colores de los bordes de la fuente
    import numpy as np
    a = np.asarray(im).astype(float); L, R = a[:, :20].mean((0, 1)), a[:, -20:].mean((0, 1))
    u = np.linspace(0, 1, W)[None, :, None]; g = (L * (1 - u) + R * u) * np.ones((H, 1, 1))
    v = np.abs(np.linspace(-1, 1, H))[:, None, None]; g = g * (1 - 0.35 * v ** 2)
    bg = Image.fromarray(g.clip(0, 255).astype('uint8'))
# franja central un poco más clara
lay = Image.new('L', (W, H), 0); ImageDraw.Draw(lay).rectangle([0, Y0 - 40, W, Y0 + SH + 40], fill=90)
bg = Image.composite(Image.new('RGB', (W, H), '#6B4FD8'), bg, lay.filter(ImageFilter.GaussianBlur(60)))
# Xeno: recorte de cabeza y gorra (proporciones relativas a la fuente)
cx0, cy0, cx1, cy1 = int(iw * CROP[0]), int(ih * CROP[1]), int(iw * CROP[2]), int(ih * CROP[3])
x = im.crop((cx0, cy0, cx1, cy1)); s = (SH + 30) / x.height; x = x.resize((int(x.width * s), int(x.height * s)), Image.LANCZOS)
m = Image.new('L', x.size, 0); md = ImageDraw.Draw(m); fe = 70
md.rounded_rectangle([fe, 22, x.width - fe, x.height - fe], radius=60, fill=255); m = m.filter(ImageFilter.GaussianBlur(fe / 2)).point(lambda v: min(255, int(v * 1.7)))
px = X0 + SW - x.width - 20; py = Y0 - 10
glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse([px - 60, py - 40, px + x.width + 60, py + x.height + 40], fill=160)
bg = Image.composite(Image.new('RGB', (W, H), '#38E8FF'), bg, glow.filter(ImageFilter.GaussianBlur(70)).point(lambda v: int(v * 0.5)))
bg.paste(x, (px, py), m)
# texto
d = ImageDraw.Draw(bg); B = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
tx = X0 + 40 + (px - X0 - 40) // 2
d.text((tx, Y0 + 165), 'XSENG', font=ImageFont.truetype(B, 210), anchor='mm', fill='#FFD23F', stroke_width=16, stroke_fill='#120A1E')
d.text((tx, Y0 + 330), '¿Qué pasaría si…?  ·  Historias animadas', font=ImageFont.truetype(B, 44), anchor='mm', fill='white', stroke_width=8, stroke_fill='#120A1E')
bg.save(out, quality=93)
bg.crop((X0, Y0, X0 + SW, Y0 + SH)).save(out.replace('.jpg', '_celular.jpg'), quality=90)
