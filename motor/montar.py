"""Une cuadros, subtítulos y audio en 1080x1920. Uso: python montar.py <carpeta cuadros> <carpeta subs> <audio> <salida.mp4> [ini fin]"""
import sys, json, subprocess, os, glob
from PIL import Image, ImageFilter, ImageEnhance
from concurrent.futures import ThreadPoolExecutor
F, SU, AU, O = sys.argv[1:5]; B = json.load(open(f'{SU}/bloques.json')); fs = sorted(glob.glob(f'{F}/f*.jpg')); a, b = (int(x) for x in sys.argv[5:7]) if len(sys.argv) > 6 else (0, len(fs)); PN = {x['png']: Image.open(f"{SU}/{x['png']}").convert('RGBA') for x in B}
def cuadro(n):
    I = Image.open(f'{F}/f{n:05d}.jpg').convert('RGB').resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 70, 2)); I = ImageEnhance.Color(ImageEnhance.Contrast(I).enhance(1.05)).enhance(1.10); t = (n + .5)/30
    for x in B:
        if x['a'] <= t < x['b']: p = PN[x['png']]; I.paste(p, (0, x['y']), p); break
    return I.tobytes()
q = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-ss', str(a/30), '-i', AU, '-map', '0:v', '-map', '1:a', '-vf', 'scale=out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str((b-a)/30), '-movflags', '+faststart', O], stdin=subprocess.PIPE)
with ThreadPoolExecutor(4) as ex:
    for i in range(a, b, 60):
        for d in ex.map(cuadro, range(i, min(b, i+60))): q.stdin.write(d)
q.stdin.close(); q.wait(); print(O, b-a, 'cuadros')
