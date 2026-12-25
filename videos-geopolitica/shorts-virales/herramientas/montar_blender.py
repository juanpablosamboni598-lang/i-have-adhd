"""Une cuadros de Blender + voces + efectos en un Short 1080x1920 a 30 fps.
Uso: python montar_blender.py <m02|r02> <carpeta cuadros> <carpeta voces> <salida.mp4>"""
import sys, os, json, subprocess, glob; from PIL import Image, ImageDraw
V, C, VO, O = sys.argv[1:5]; AQ = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(f'{AQ}/../../blender/juegos/{V}_tiempos.json')); fps = 30
ini, t = {}, 0
for n, d in T['planos']: ini[n] = round(t, 4); t += round(d * fps) / fps
P = dict(planos=ini, dur=round(t, 4)); tj = f'{C}/tiempos.json'; json.dump(P, open(tj, 'w'))
S = json.load(open(f'{AQ}/../{V}/sonidos.json')); S['voces'] = [[p, s, i, g] for p, s, i, g, *_ in T['voces']]; os.makedirs(f'{C}/mezcla', exist_ok=True); json.dump(S, open(f'{C}/mezcla/sonidos.json', 'w'))
subprocess.run([sys.executable, f'{AQ}/audio_juegos.py', f'{C}/mezcla', tj, VO, f'{C}/mezcla.wav'], check=True)
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(fps), '-i', '-', '-i', f'{C}/mezcla.wav', '-map', '0:v', '-map', '1:a', '-vf', ('eq=contrast=1.10:brightness=-0.02:saturation=1.12,' if V[0] == 'm' else '') + 'unsharp=5:5:0.5', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', O], stdin=subprocess.PIPE)
def cuadro(n, i): return Image.open(f'{C}/{n}/{i:04d}.jpg')
for n, d in T['planos']:
    for i in range(round(d * fps)):
        if os.path.isdir(f'{C}/{n}'): im = cuadro(n, i).resize((1080, 1920), Image.LANCZOS)
        else:   # pantalla dividida: 3 arriba, 1 abajo; entran de golpe, una por una
            im = Image.new('RGB', (1080, 1920), 'white'); im.paste(cuadro(n + '4', i).resize((1080, 1152), Image.LANCZOS), (0, 768))
            for k in (1, 2, 3): im.paste(cuadro(f'{n}{k}', i).resize((356, 760), Image.LANCZOS), ((k - 1) * 362, 0))
        ff.stdin.write(im.tobytes())
ff.stdin.close(); ff.wait(); print(O, P['dur'], 's')
