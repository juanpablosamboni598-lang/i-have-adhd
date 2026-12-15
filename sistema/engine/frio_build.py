#!/usr/bin/env python3
"""Motor ESTILO FRÍO: arma un video frío (planos lentos + gradación azul + texto sobrio + SFX).
Uso: python3 frio_build.py plan.json   (se corre dentro de la carpeta del video)
plan.json: {dur, voice, music:{file,vol,start}, shots:[[t0,t1,clip|"black",offset]],
            phrases:[[t0,t1,"texto",clave|null]], hook_size, booms:[t], riser:t}
"""
import json, subprocess, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SR = 1080, 1920, 30, 44100
FONT = '/usr/share/fonts/opentype/inter/Inter-Light.otf'
FONTK = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
ACC = (111, 168, 255)
P = json.load(open(sys.argv[1]))
os.makedirs('shots', exist_ok=True); os.makedirs('txt', exist_ok=True)
run = lambda a: subprocess.run(a, check=True)

# ---------- planos ----------
GRADE = ("eq=saturation=0.2:contrast=1.28:brightness=-0.06:gamma=0.92,"
         "colorbalance=rs=-0.08:gs=-0.02:bs=0.13:rm=-0.05:bm=0.07:rh=-0.03:bh=0.04,"
         "vignette=angle=PI/3.3")
parts = []
for i, (t0, t1, clip, off) in enumerate(P['shots']):
    d = round(t1 - t0, 3); out = f'shots/s{i:02d}.mp4'; parts.append(out)
    if os.path.exists(out) and '--reshots' not in sys.argv: continue
    if clip == 'black':
        run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f'color=black:s={W}x{H}:r={FPS}:d={d}',
             '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out]); continue
    n = int(round(d * FPS)); z0 = 1.0; z1 = 1.055
    vf = (f"fps={FPS},scale={2*W}:{2*H}:force_original_aspect_ratio=increase,crop={2*W}:{2*H},"
          f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS},"
          f"{GRADE},setsar=1")
    run(['ffmpeg', '-y', '-v', 'error', '-ss', str(off), '-i', f'clips_raw/{clip}.mp4', '-t', str(d),
         '-vf', vf, '-an', '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out])
open('shots/list.txt', 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'shots/list.txt', '-c', 'copy', 'base.mp4'])

# ---------- textos ----------
def wrap(words, fonts, maxw, draw):
    lines, cur = [], []
    for w in words:
        test = cur + [w]
        wid = sum(draw.textlength(x + ' ', font=fonts[k]) for x, k in test)
        if wid > maxw and cur: lines.append(cur); cur = [w]
        else: cur = test
    lines.append(cur); return lines

def text_png(i, txt, key, size):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(img)
    f = {0: ImageFont.truetype(FONT, size), 1: ImageFont.truetype(FONTK, int(size * 1.12))}
    words = [(w, 1 if key and key.lower() in w.lower().strip('.,¿?¡!…') else 0) for w in txt.split()]
    lines = wrap(words, f, int(W * 0.72), dr)
    lh = int(size * 1.32); y = H * 0.47 - lh * len(lines) / 2
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    for ln in lines:
        wid = sum(dr.textlength(x, font=f[k]) for x, k in ln) + dr.textlength(' ', font=f[0]) * (len(ln) - 1)
        x = (W - wid) / 2
        for w, k in ln:
            col = ACC if k else (238, 241, 246)
            ld.text((x, y + (0 if k else size * 0.06)), w, font=f[k], fill=col + (255,))
            x += dr.textlength(w, font=f[k]) + dr.textlength(' ', font=f[0])
        y += lh
    a = layer.split()[3]
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.8)))
    img = Image.alpha_composite(img, sh); img = Image.alpha_composite(img, layer)
    bb = img.getbbox()
    assert bb[0] >= W * 0.08 and bb[2] <= W * 0.92 and bb[1] >= H * 0.12 and bb[3] <= H * 0.76, (txt, bb)
    img.save(f'txt/p{i:02d}.png')

inputs, fc, last = ['-i', 'base.mp4'], [], '0:v'
for i, (t0, t1, txt, key) in enumerate(P['phrases']):
    text_png(i, txt, key, P.get('hook_size', 84) if i == 0 else P.get('size', 62))
    d = t1 - t0
    inputs += ['-loop', '1', '-t', f'{d:.3f}', '-i', f'txt/p{i:02d}.png']
    fin = 0 if i == 0 else 0.25
    fade_in = f"fade=t=in:st=0:d={fin}:alpha=1," if fin else ""
    fc.append(f"[{i+1}:v]format=rgba,{fade_in}"
              f"fade=t=out:st={d-0.2:.3f}:d=0.2:alpha=1,setpts=PTS+{t0:.3f}/TB[t{i}]")
    fc.append(f"[{last}][t{i}]overlay=0:0:eof_action=pass[v{i}]"); last = f'v{i}'
D = P['dur']
fc.append(f"[{last}]noise=alls=13:allf=t,fade=t=out:st={D-1.3:.2f}:d=1.3,format=yuv420p[vo]")
run(['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(fc), '-map', '[vo]',
     '-t', str(D), '-r', str(FPS), '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', 'video_mudo.mp4'])

# ---------- SFX ----------
N = int(SR * D); out = np.zeros((N, 2), np.float32); rng = np.random.default_rng(7)
from scipy.signal import butter, lfilter
b, a = butter(2, [700 / (SR / 2), 7000 / (SR / 2)], 'band')
rain = lfilter(b, a, rng.standard_normal((N, 2)), axis=0)
drops = (rng.random((N, 2)) > 0.9993) * rng.standard_normal((N, 2)) * 3
rain = rain / np.abs(rain).max() * 0.05 + lfilter(b, a, drops, axis=0) * 0.04
b2, a2 = butter(2, 300 / (SR / 2), 'low'); wind = lfilter(b2, a2, rng.standard_normal((N, 2)), axis=0)
wind = wind / np.abs(wind).max() * 0.05 * (0.6 + 0.4 * np.sin(np.linspace(0, 5, N)))[:, None]
bed = (rain + wind).astype(np.float32)
for t0, t1, c, _ in P['shots']:
    if c == 'black': bed[int(t0 * SR):int(t1 * SR)] *= 0.15
out += bed
def boom(t, g):
    n = int(SR * 2.2); tt = np.arange(n) / SR
    f = 52 * np.exp(-tt * 1.2) + 38; ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-tt * 2.1) + 0.25 * rng.standard_normal(n) * np.exp(-tt * 30)
    i = int(t * SR); x = x[:N - i] * g; out[i:i + len(x)] += x[:, None]
for t in P['booms']: boom(t, 0.42)
rt = P['riser']; n = int(SR * 1.15); tt = np.arange(n) / SR
br, ar = butter(2, [400 / (SR / 2), 5000 / (SR / 2)], 'band')
rs = lfilter(br, ar, rng.standard_normal(n)) * (tt / tt[-1]) ** 2.5; rs = rs / np.abs(rs).max() * 0.22
i = int((rt - 1.15) * SR); out[i:i + n] += rs[:, None]
out.astype(np.float32).tofile('sfx.f32')

# ---------- mezcla ----------
m = P['music']
run(['ffmpeg', '-y', '-v', 'error', '-i', 'video_mudo.mp4', '-i', P['voice'], '-ss', str(m['start']), '-i', m['file'],
     '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'sfx.f32', '-filter_complex',
     f"[1:a]aresample={SR},aformat=channel_layouts=stereo,adelay={int(P.get('voice_delay',0)*1000)}:all=1,"
     f"lowshelf=f=140:g=2,loudnorm=I=-16:TP=-2,asplit[v][vk];"
     f"[2:a]aresample={SR},aformat=channel_layouts=stereo,volume={m['vol']},afade=t=in:d=1.5,"
     f"afade=t=out:st={D-2.2:.2f}:d=2.2[m];[m][vk]sidechaincompress=threshold=0.05:ratio=4:attack=30:release=400[md];"
     f"[3:a]volume=0.5[s];[v][md][s]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5[a]",
     '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', '23', '-maxrate', '4M', '-bufsize', '8M',
     '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', str(D), '-movflags', '+faststart', 'final.mp4'])
print('OK final.mp4')
