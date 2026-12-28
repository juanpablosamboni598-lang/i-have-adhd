"""Pone la prueba y la referencia lado a lado en los mismos segundos.  Uso: python herramientas/comparar.py PRUEBA.mp4 REFERENCIA.mp4 SALIDA.jpg 0:0.5 1.2:3.4 ...
Cada par es segundo_prueba:segundo_referencia. La salida lleva fotogramas ajenos: guardarla en la carpeta temporal, NUNCA en el repo."""
import sys, subprocess, tempfile, os
from PIL import Image, ImageDraw
a, b, sal, *P = sys.argv[1:]; H = 640; T = tempfile.mkdtemp(); R = []
def q(v, s, n): f = f'{T}/{n}.png'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', s, '-i', v, '-frames:v', '1', '-vf', f'scale=-2:{H}', f], check=True); return Image.open(f).convert('RGB')
for i, p in enumerate(P):
    s, r = p.split(':'); x, y = q(a, s, f'a{i}'), q(b, r, f'b{i}'); o = Image.new('RGB', (x.width + y.width + 24, H + 34), '#F7F1E5'); o.paste(x, (8, 30)); o.paste(y, (x.width + 16, 30)); d = ImageDraw.Draw(o); d.text((10, 8), f'PRUEBA {s}s', fill='#1C142E'); d.text((x.width + 18, 8), f'REFERENCIA {r}s', fill='#1C142E'); R.append(o)
W = max(i.width for i in R); o = Image.new('RGB', (W, sum(i.height for i in R)), '#F7F1E5'); y = 0
for i in R: o.paste(i, (0, y)); y += i.height
o.save(sal); print(sal, o.size)
