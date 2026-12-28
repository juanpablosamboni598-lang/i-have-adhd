"""Recorta y aprieta tomas de voz. Uso: python limpia_voces.py <salida> '{"id": ["ruta.wav", velocidad]}'  → <salida>/<id>.wav (24 kHz, pausas internas de más de 0,2 s bajan a 0,12)."""
import sys, os, json, subprocess, numpy as np, soundfile as sf
O, D = sys.argv[1], json.loads(sys.argv[2]); os.makedirs(O, exist_ok=True)
for k, (p, v) in D.items():
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1); h = int(.01 * sr); e = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x) - h, h)]); on = e > .035 * e.max(); q = np.where(on)[0]; on[:q[0]] = False
    a, b = max(0, q[0] - 1), q[-1] + 5; out, run = [], 0
    for i in range(a, min(b, len(e))):
        run = 0 if on[i] else run + 1
        if run <= 12 or i >= q[-1]: out.append(x[i * h:(i + 1) * h])
    y = np.concatenate(out); n = min(len(y), int(.03 * sr)); y[-n:] *= np.linspace(1, 0, n); y = y / np.abs(y).max() * .9; f = f'{O}/{k}.wav'; sf.write(f + '.t.wav', y, sr, subtype='PCM_16')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f + '.t.wav', '-af', f'atempo={v}', '-ar', '24000', '-c:a', 'pcm_s16le', f], check=True); os.remove(f + '.t.wav'); print(k, round(sf.info(f).duration, 2), end=' · ')
print()
