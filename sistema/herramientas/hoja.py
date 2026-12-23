"""Hoja de fotogramas con el segundo escrito encima.
Uso: python3 hoja.py video.mp4 t0 t1 paso columnas ancho_celda salida.jpg
Ejemplo (cortes a 0.2 s): python3 hoja.py ref.mp4 10 26 0.2 12 158 hoja.jpg
"""
import subprocess, sys, tempfile, glob
from PIL import Image, ImageDraw
v, t0, t1, paso, cols, w, out = sys.argv[1], *map(float, sys.argv[2:5]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
with tempfile.TemporaryDirectory() as d:
    subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', v,
                    '-vf', f'fps={1/paso},scale={w}:-2', '-q:v', '3', f'{d}/%05d.jpg'], check=True)
    fs = sorted(glob.glob(f'{d}/*.jpg'))
    h = Image.open(fs[0]).height
    hoja = Image.new('RGB', (cols * (w + 4), -(-len(fs) // cols) * (h + 4)), (200, 0, 80))
    dr = ImageDraw.Draw(hoja)
    for k, f in enumerate(fs):
        x, y = k % cols * (w + 4), k // cols * (h + 4)
        hoja.paste(Image.open(f), (x, y))
        dr.rectangle((x, y, x + 38, y + 11), fill=(0, 0, 0))
        dr.text((x + 2, y), f'{t0 + k * paso:.1f}', fill=(255, 255, 0))
    hoja.save(out, quality=88)
