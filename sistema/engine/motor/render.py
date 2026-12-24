#!/usr/bin/env python3
"""Render de un timeline de capas a mp4.

  python3 render.py timeline.json [-o salida.mp4] [--preview 0.33] [--cuadros 0.5,1,2 --hoja hoja.png]

timeline: {"ancho":1080,"alto":1920,"fps":30,"dur":5,"fondo":[r,g,b],"capas":[...], "audio": "opcional.mp3"}
--preview escala todo (posiciones son fracciones, tamaños se multiplican por K) → render rápido.
"""
import json, sys, time, argparse, subprocess, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compositor import Compositor


def construir(tl, escala=1.0):
    W = round(tl.get('ancho', 1080) * escala) // 2 * 2; H = round(tl.get('alto', 1920) * escala) // 2 * 2
    return Compositor(W, H, tl['capas'], fps=tl.get('fps', 30), K=W / 1080, fondo=tl.get('fondo', [0, 0, 0])), W, H


def render(tl, out, escala=1.0, crf=18):
    comp, W, H = construir(tl, escala); fps = tl.get('fps', 30); n = int(round(tl['dur'] * fps))
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-']
    if tl.get('audio'): cmd += ['-i', tl['audio'], '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-shortest']
    cmd += ['-c:v', 'libx264', '-crf', str(crf), '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE); t0 = time.time()
    for i in range(n):
        ff.stdin.write(comp.render(i / fps).tobytes())
    ff.stdin.close(); ff.wait(); comp.cerrar()
    dt = time.time() - t0
    print(f'OK {out}  {n} cuadros {W}x{H} en {dt:.1f}s  ({n / dt:.2f} cuadros/s)')
    return n / dt


def _tramo(a):
    tl, out, escala, i0, i1 = a; fps = tl.get('fps', 30); t0, t1 = i0 / fps, i1 / fps
    sub = {**tl, 'capas': [c for c in tl['capas'] if c['t0'] < t1 and c['t1'] > t0]}   # solo lo que se ve en el tramo
    comp, W, H = construir(sub, escala)
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                           '-c:v', 'libx264', '-crf', '12', '-preset', 'ultrafast', '-threads', '1', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(i0, i1): ff.stdin.write(comp.render(i / fps).tobytes())
    ff.stdin.close(); ff.wait(); comp.cerrar(); return out


def render_paralelo(tl, out, escala=1.0, crf=18, partes=4, extra=()):
    """Igual que render(), repartido en procesos por tramos que empiezan en un corte (los videos se leen desde su t0)."""
    from multiprocessing import get_context
    fps = tl.get('fps', 30); n = int(round(tl['dur'] * fps)); t0 = time.time(); k = partes * 3
    cortes = sorted({round(c['t0'] * fps) for c in tl['capas'] if c['tipo'] == 'grupo'} | {0})
    ini = sorted({min(cortes, key=lambda c: abs(c - n * j / k)) for j in range(k)}); fin = ini[1:] + [n]
    tr = [(tl, f'{out}.{j:02d}.mkv', escala, a, b) for j, (a, b) in enumerate(zip(ini, fin))]
    with get_context('spawn').Pool(partes) as p: fs = p.map(_tramo, tr, chunksize=1)
    open(out + '.txt', 'w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in fs))
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', out + '.txt']
    if tl.get('audio') and os.path.exists(tl['audio']): cmd += ['-i', tl['audio'], '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-shortest']
    subprocess.run(cmd + ['-c:v', 'libx264', '-crf', str(crf), '-preset', 'medium', *extra, '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
    for f in fs + [out + '.txt']: os.remove(f)
    print(f'OK {out}  {n} cuadros en {time.time() - t0:.1f}s')


def hoja(tl, tiempos, out, escala=0.5):
    from PIL import Image, ImageDraw
    comp, W, H = construir(tl, escala)
    tw = 216; th = round(tw * H / W); cols = min(len(tiempos), 6); rows = (len(tiempos) + cols - 1) // cols
    im = Image.new('RGB', (cols * (tw + 8) + 8, rows * (th + 26) + 8), (30, 30, 32)); d = ImageDraw.Draw(im)
    for k, t in enumerate(tiempos):          # tiempos en orden: los videos se leen hacia adelante
        f = Image.fromarray(comp.render(t)).resize((tw, th), Image.LANCZOS)
        x = 8 + (k % cols) * (tw + 8); y = 8 + (k // cols) * (th + 26)
        im.paste(f, (x, y)); d.text((x, y + th + 6), f'{t:.2f}s', fill=(230, 230, 230))
    comp.cerrar(); im.save(out)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('timeline'); ap.add_argument('-o', default='salida.mp4')
    ap.add_argument('--preview', type=float, default=1.0); ap.add_argument('--partes', type=int, default=1); ap.add_argument('--final', action='store_true', help='crf 23, maxrate 4M')
    ap.add_argument('--cuadros'); ap.add_argument('--hoja')
    a = ap.parse_args(); tl = json.load(open(a.timeline))
    if a.cuadros: hoja(tl, sorted(float(x) for x in a.cuadros.split(',')), a.hoja or 'hoja.png')
    elif a.partes > 1: render_paralelo(tl, a.o, a.preview, 23 if a.final else 18, a.partes, ['-maxrate', '4M', '-bufsize', '8M'] if a.final else [])
    else: render(tl, a.o, a.preview)
