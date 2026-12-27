"""Arma la comparación: hoja vieja de Xeno (se pasa por parámetro) contra el rediseño."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
from PIL import Image, ImageDraw
from dibujos import letra
VIEJA, O, SAL = sys.argv[1:4]; W, H = 2160, 2240; I = Image.new('RGB', (W, H), (28, 32, 58)); d = ImageDraw.Draw(I)
def pon(im, x, y, w, h, t):
    k = max(w/im.width, h/im.height); im = im.resize((round(im.width*k), round(im.height*k)), Image.LANCZOS); a, b = (im.width-w)//2, (im.height-h)//2; im = im.crop((a, b, a+w, b+h)); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w-1, h-1], 34, fill=255); I.paste(im, (x, y), m)
    d.text((x+w/2, y+h+42), t, font=letra(46, 800), fill=(255, 255, 255), anchor='mm')
u = Image.open(VIEJA).convert('RGB'); v = u.crop((50, 100, 54, 990)).resize((754, 890)); v.paste(u.crop((90, 100, 570, 990)), (137, 0)); x = lambda n: Image.open(f'{O}/x_{n}.png').convert('RGB')
d.text((W/2, 70), 'XENO', font=letra(92), fill=(255, 202, 38), anchor='mm')
pon(v, 60, 150, 1000, 1180, 'ANTES'); pon(x('frente'), 1100, 150, 1000, 1180, 'DESPUÉS')
for i, (n, t) in enumerate([('tres', 'tres cuartos'), ('lado', 'de lado'), ('espalda', 'de espalda'), ('saluda', 'feliz'), ('susto', 'asustado')]): pon(x(n), 60 + i*412, 1440, 392, 700, t)
I.save(SAL, quality=92)
