import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB'); sx = 1920 / im.width
im = im.resize((1920, 1080), Image.LANCZOS)
d = ImageDraw.Draw(im)
B = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
BI = '/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf'
# texto en la nube (centro de la nube en la imagen original ~ (790,140))
f = ImageFont.truetype(BI, 58); cx, cy = 790 * sx, 140 * sx
d.text((cx, cy), 'me gusta…', font=f, fill='#5B1FA8', anchor='mm')
# banda inferior oscura suave para que el titular resalte
g = Image.new('L', (1920, 1080), 0); gd = ImageDraw.Draw(g)
for y in range(760, 1080): gd.line([(0, y), (1920, y)], fill=int(170 * (y - 760) / 320))
im = Image.composite(Image.new('RGB', im.size, '#0A0618'), im, g.filter(ImageFilter.GaussianBlur(8)))
d = ImageDraw.Draw(im)
f = ImageFont.truetype(B, 168); x, y = 960, 975
sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).text((x + 8, y + 12), 'LO ESCUCHÓ TODO', font=f, anchor='mm', stroke_width=26, fill=255)
im = Image.composite(Image.new('RGB', im.size, 'black'), im, sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.7)))
d = ImageDraw.Draw(im)
d.text((x, y), 'LO ESCUCHÓ TODO', font=f, anchor='mm', fill='#FFD23F', stroke_width=24, stroke_fill='#120A1E')
im.save(out, quality=92)
