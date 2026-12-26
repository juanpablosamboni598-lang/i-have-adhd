"""v56 · corta las voces grabadas por los amigos del dueño y las deja en v56/audio/lNNN.wav (24 kHz mono).
Los audios NO van al repo (es público): se pasan como carpeta. Cada archivo se reconoce por su duración (±0,1 s).
cortes.json: línea del guion -> [personaje, inicio, fin] en segundos. Uso: python3 recorta_amigos.py CARPETA
"""
import sys, os, json, glob, subprocess
import numpy as np, wave
here = os.path.dirname(os.path.abspath(__file__)); SR = 24000
DUR = {'S': 91.56, 'X': 116.77, 'K': 66.12, 'MT': 63.16, 'MA': 50.76, 'N': 77.12}
C = json.load(open(os.path.join(here, 'cortes.json'))); out = os.path.join(here, 'audio'); os.makedirs(out, exist_ok=True)
fu = {}
for f in glob.glob(os.path.join(sys.argv[1], '*')):
    p = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
    try: d = float(p)
    except ValueError: continue
    for w, x in DUR.items():
        if abs(d - x) < 0.1: fu[w] = f
falta = [w for w in DUR if w not in fu]
if falta: sys.exit(f'faltan los audios de: {falta}')
def lee(f):   # limpieza suave: graves fuera, ruido de fondo -8 dB, eses controladas
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-af', 'highpass=f=75,afftdn=nr=8:nf=-45:tn=1,deesser=i=0.25', '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.float32).copy()
A = {w: lee(f) for w, f in fu.items()}
def env(a): return np.sqrt(np.convolve(a ** 2, np.ones(480) / 480, 'same'))
for i, (w, a, b) in C.items():
    x = A[w][int(a * SR):int(b * SR)]; e = env(x); um = max(e.max() * 0.03, 0.004); on = np.where(e > um)[0]
    x = x[max(0, on[0] - int(0.05 * SR)):on[-1] + int(0.12 * SR)]; e = env(x)
    # pausas internas de más de 0,5 s quedan en 0,34 s
    q = e < um; tr = []; k = 0; ini = 0
    while k < len(x):
        if q[k]:
            j = k
            while j < len(x) and q[j]: j += 1
            if j - k > 0.5 * SR and k > 0 and j < len(x): tr.append(x[ini:k + int(0.2 * SR)]); ini = j - int(0.14 * SR)
            k = j
        else: k += 1
    tr.append(x[ini:]); x = tr[0]; n = int(0.01 * SR)
    for y in tr[1:]:
        r = np.linspace(0, 1, n); x = np.concatenate([x[:-n], x[-n:] * (1 - r) + y[:n] * r, y[n:]])
    e = env(x); g = 0.11 / np.sqrt((x[e > e.max() * 0.15] ** 2).mean()); x = x * g      # todas al mismo nivel
    x = np.tanh(x * 1.0 / 0.95) * 0.95; f = int(0.012 * SR); x[:f] *= np.linspace(0, 1, f); x[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))
    h = wave.open(os.path.join(out, f'l{int(i):03d}.wav'), 'wb'); h.setnchannels(1); h.setsampwidth(2); h.setframerate(SR); h.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes()); h.close()
print('listas', len(C), 'frases')
D = {}
for i in C:
    h = wave.open(os.path.join(out, f'l{int(i):03d}.wav')); D[int(i)] = round(h.getnframes() / SR, 3); h.close()
json.dump(D, open(os.path.join(out, 'duraciones.json'), 'w'))
