"""Banda sonora de los Shorts de Roblox y Minecraft: música propia por tramos + efectos CC0 (assets/sfx) + voces. Todo local y gratis.
Uso: python3 audio_juegos.py <carpeta_short> <tiempos.json> <carpeta_voces> <salida.wav>
Lee <carpeta_short>/sonidos.json:
  musica: [[plano, estilo, dB], ...]          estilos: dulce fiesta sigilo prisa triste tension cuna furia nada
  efectos: [[plano, segundos, archivo, dB, duración máx., velocidad], ...]   (plano = número desde 1 o nombre; archivo sin ruta de assets/sfx)
  voces:  [[plano, segundos, toma, dB, duración máx.], ...]     (Roblox; Minecraft usa voz_<short>.wav si existe)"""
import sys, os, json, subprocess, numpy as np, soundfile as sf
F, TJ, V, O = sys.argv[1:5]; SR = 44100; AQ = os.path.dirname(os.path.abspath(__file__)); SFX = os.path.join(AQ, '../../../assets/sfx')
T = json.load(open(TJ)); S = json.load(open(f'{F}/sonidos.json')); P = T['planos']; DUR = T['dur']; N = int(DUR * SR)
ini = lambda p: P[p] if isinstance(P, dict) else P[p - 1]
rng = np.random.default_rng(7); f = lambda m: 440 * 2 ** ((m - 69) / 12)
def lee(p, vel=1.0):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', f'asetrate={int(SR * vel)},aresample={SR}' if vel != 1 else 'anull', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True) if vel == 1 else subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', f'aresample={SR},asetrate={int(SR * vel)},aresample={SR}', '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()
db = lambda d: 10 ** (d / 20)
def pon(b, t, x, g=1.0):
    i = int(t * SR); 
    if i < 0: x = x[-i:]; i = 0
    x = x[:max(0, len(b) - i)]; b[i:i + len(x)] += x * g
def nota(m, d, tipo):
    n = int(d * SR); t = np.arange(n) / SR; w = 2 * np.pi * f(m) * t
    if tipo == 'pizz': x = (np.sin(w) + .5 * np.sin(2 * w) + .25 * np.sin(3 * w)) * np.exp(-t * 13)
    elif tipo == 'marimba': x = (np.sin(w) + .35 * np.sin(4 * w) * np.exp(-t * 22)) * np.exp(-t * 6.5)
    elif tipo == 'piano': x = sum(a * np.sin(k * w * (1 + .0004 * k * k)) * np.exp(-t * (1.7 + k * .9)) for k, a in ((1, 1), (2, .5), (3, .28), (4, .14), (5, .07)))
    elif tipo == 'caja': x = (np.sin(w) + .3 * np.sin(3.01 * w) * np.exp(-t * 9)) * np.exp(-t * 3.2)
    elif tipo == 'bajo': x = np.tanh(1.8 * np.sin(w)) * np.exp(-t * 5)
    elif tipo == 'cuerda': v = w + .25 * np.sin(2 * np.pi * 5.6 * t); x = sum(np.sin(k * v) / k for k in range(1, 7)) * np.minimum(1, t * 7) * np.minimum(1, (d - t) * 9)
    a = min(n, 90); x[:a] *= np.linspace(0, 1, a); x[-a:] *= np.linspace(1, 0, a); return x.astype(np.float32)
def bombo(): t = np.arange(int(.2 * SR)) / SR; return (np.sin(2 * np.pi * (48 * t + 5 * (1 - np.exp(-t * 34)))) * np.exp(-t * 17)).astype(np.float32)
def plato(d=.04): n = int(d * SR); x = np.diff(rng.standard_normal(n + 1)) * np.exp(-np.arange(n) / SR * 80); return x.astype(np.float32) * .4
def palma(): n = int(.11 * SR); return (np.diff(rng.standard_normal(n + 1)) * np.exp(-np.arange(n) / SR * 34)).astype(np.float32) * .5
def tramo(e, d):
    b = np.zeros(int(d * SR) + SR, np.float32)
    def seq(bpm, ns, tipo, paso=.5, g=.3, dn=.6, oct=0):
        q = 60 / bpm * paso; k = 0
        while k * q < d: m = ns[k % len(ns)]; (m is not None) and [pon(b, k * q, nota(x + oct, dn, tipo), g) for x in (m if isinstance(m, tuple) else (m,))]; k += 1
    if e == 'dulce': seq(118, [67, 71, 74, 71, 76, 74, 71, None], 'marimba', .5, .28); seq(118, [43, None, 50, None], 'pizz', 1, .3, .4)
    if e == 'fiesta': seq(150, [72, 76, 79, 76, 81, 79, 76, 74], 'marimba', .5, .26); seq(150, [48, 48, 53, 55], 'bajo', 1, .34, .35); q = .4; [pon(b, k * q, bombo(), .7) for k in range(int(d / q) + 1)]; [pon(b, k * q + q / 2, palma(), .22) for k in range(int(d / q))]
    if e == 'sigilo': seq(112, [50, None, 53, None, 56, None, 53, 52], 'pizz', .5, .42, .35); seq(112, [None, 65, None, 68], 'pizz', 1, .18, .3)
    if e == 'prisa': seq(184, [57, 60, 64, 60, 58, 61, 65, 61], 'pizz', .5, .34, .25); seq(184, [81, 80, 81, 84, 82, 81, 80, 77], 'marimba', .5, .17, .3); q = 60 / 184; [pon(b, k * q, bombo(), .5) for k in range(int(d / q) + 1)]; [pon(b, k * q + q / 2, plato(), .5) for k in range(int(d / q))]
    if e == 'triste': seq(66, [(57, 64, 72), None, 71, 69, (53, 60, 69), None, 67, 64], 'piano', .5, .2, 2.2)
    if e == 'cuna': seq(92, [79, 76, 72, 76, 77, 74, 71, 74], 'caja', .5, .2, 1.3); seq(92, [(48, 55), None, (50, 57), None], 'caja', 1, .13, 1.6)
    if e == 'tension': t = np.arange(len(b)) / SR; b += (.13 * np.sin(2 * np.pi * 55 * t) + .1 * np.sin(2 * np.pi * 58.3 * t)).astype(np.float32); seq(80, [(45, 46)], 'cuerda', 2, .045, 1.4); seq(120, [33, None, None, 33], 'bajo', .5, .22, .3)
    if e == 'furia': seq(172, [33, 33, 34, 33, 36, 33, 34, 32], 'bajo', .5, .4, .3); seq(172, [(69, 70), None, (69, 70), None], 'cuerda', .5, .05, .16); q = 60 / 172; [pon(b, k * q, bombo(), .85) for k in range(int(d / q) + 1)]
    return b
mus, sfx, voz = (np.zeros(N, np.float32) for _ in range(3))
M = [(ini(p), e, g) for p, e, g in S['musica']]
for i, (t, e, g) in enumerate(M):
    d = (M[i + 1][0] if i + 1 < len(M) else DUR) - t
    if e == 'nada': continue
    x = tramo(e, d)[:int((d + .12) * SR)]; k = min(len(x), int(.12 * SR)); x[-k:] *= np.linspace(1, 0, k); x /= np.sqrt(np.mean(x ** 2)) + 1e-9; pon(mus, t, x, db(g))
def pico(x, d): return x / (np.max(np.abs(x)) + 1e-9) * db(d)
def corta(x, mx):
    k = np.where(np.abs(x) > .012 * np.max(np.abs(x)))[0]; x = x[k[0]:] if len(k) else x
    if mx and len(x) > mx * SR: x = x[:int(mx * SR)].copy(); r = min(len(x), int(.09 * SR)); x[-r:] *= np.linspace(1, 0, r)
    return x
for p, s, a, g, *r in S.get('efectos', []): pon(sfx, ini(p) + s, pico(corta(lee(f'{SFX}/{a}.mp3', r[1] if len(r) > 1 else 1), r[0] if r else None), g))
for p, s, a, g, *r in S.get('voces', []):   # "toma@1.8" empieza en el segundo 1.8 de la toma
    a, _, d0 = a.partition('@'); x = lee(f'{V}/{a}.wav', r[1] if len(r) > 1 else 1); pon(voz, ini(p) + s, pico(corta(x[int(float(d0 or 0) * SR):], r[0] if r else None), g))
vf = os.path.join(V, '..', f'voz_{os.path.basename(F.rstrip("/"))}.wav')
if os.path.exists(vf) and not S.get('voces'): x = lee(vf); voz[:min(N, len(x))] += x[:N]
q = int(.03 * SR); e = np.sqrt(np.convolve(voz ** 2, np.ones(q) / q, 'same')); duck = 1 - .55 * np.clip(np.convolve(e, np.ones(q * 4) / (q * 4), 'same') / .06, 0, 1)
mz = voz + sfx * (1 - (1 - duck) * .35) + mus * duck; mz = np.tanh(mz * .95)
sf.write(O + '.tmp.wav', np.stack([mz, mz], 1), SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', O + '.tmp.wav', '-af', 'apad=pad_dur=3,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100', '-t', str(DUR), O], check=True); os.remove(O + '.tmp.wav')
print('listo', O, DUR, 's ·', len(S.get('efectos', [])), 'efectos')
