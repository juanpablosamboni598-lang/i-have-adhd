"""Música propia para a07 (como la referencia: comedia acústica de pizzicato de cuerdas y marimba, ~124 BPM, baja).
Todo sintetizado aquí: pizzicato con Karplus-Strong, marimba con parciales 1 y 4, bloque de madera y shaker.
Secciones por línea: 'base' (alegre en Fa mayor), 'tension' (re menor, staccato y escaso), 'vacio' (solo tic-tac de bloque),
'giro' (vuelve con todo tras un silencio corto), 'final'.
Uso: python3 musica_bloques.py <dataA07.json> <salida.wav> '[[0,"base"],[3,"tension"],[8,"vacio"],[9,"giro"],[14,"final"]]'"""
import sys, json, numpy as np, soundfile as sf
D = json.load(open(sys.argv[1])); L = D['lineas']; SEC = json.loads(sys.argv[3])
SR = 44100; DUR = D['dur']; N = int(SR * DUR); mix = np.zeros((N, 2)); rng = np.random.default_rng(7)
BPM = 124; B = 60 / BPM
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
tt = lambda d: np.arange(int(d * SR)) / SR
def add(sig, t0, pan=0.0, g=1.0):
    i = int(t0 * SR)
    if i >= N or i < 0: return
    sig = sig[: N - i] * g
    mix[i:i + len(sig), 0] += sig * np.sqrt((1 - pan) / 2); mix[i:i + len(sig), 1] += sig * np.sqrt((1 + pan) / 2)
_PC = {}
def pizz(f, d=0.45, bright=0.5):
    key = (round(f, 2), d, bright)
    if key in _PC: return _PC[key]
    n = int(d * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p) * 0.8
    out = np.zeros(n); k = 0.996 - 0.004 * (1 - bright)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = k * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    t = np.arange(n) / SR; _PC[key] = out * np.exp(-t * 6) * np.minimum(1, t / 0.002); return _PC[key]
def marimba(f, d=0.5):
    t = tt(d); s = np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + 0.35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 26) + 0.1 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t * 60)
    return s * np.minimum(1, t / 0.001)
def bloque(f=1700):
    t = tt(0.07); return np.sin(2 * np.pi * f * t) * np.exp(-t * 90) + 0.4 * np.sin(2 * np.pi * f * 2.6 * t) * np.exp(-t * 140)
def shaker():
    t = tt(0.08); n = rng.standard_normal(len(t)); h = n - np.convolve(n, np.ones(6) / 6, 'same'); return h * np.exp(-((t - 0.02) / 0.018) ** 2) * 0.5
def bombo():
    t = tt(0.25); return np.sin(2 * np.pi * np.cumsum(55 + 70 * np.exp(-t * 35)) / SR) * np.exp(-t * 14)
MAJ = [[53, 57, 60], [58, 62, 65], [60, 64, 67], [53, 57, 60]]   # F  Bb  C  F
MIN = [[50, 53, 57], [46, 50, 53], [52, 55, 58], [50, 53, 57]]   # Dm Bb Edim Dm
MEL = [72, 74, 76, 77, 76, 74, 72, 69, 70, 72, 74, 72, 69, 67, 65, 67]
MELm = [69, None, 70, None, 69, 65, None, 64]
A = lambda i: L[i]['ini']
secs = [(0 if k == 0 else A(li) - 0.1, m) for k, (li, m) in enumerate(SEC)] + [(DUR, 'fin')]
for (t0, modo), (t1, _) in zip(secs[:-1], secs[1:]):
    if modo == 'giro': t0 += 0.45
    nb = int((t1 - t0) / B)
    for b in range(nb):
        t = t0 + b * B
        if modo == 'vacio':
            add(bloque(1300 if b % 2 else 1700), t, 0.2, 0.18); continue
        if modo == 'tension':
            ch = MIN[(b // 4) % 4]
            add(pizz(hz(ch[0] - 12), 0.35, 0.3), t, -0.15, 0.45 if b % 2 == 0 else 0.25)
            if b % 2 == 1: [add(pizz(hz(m), 0.2, 0.6), t + 0.006 * j, 0.25, 0.14) for j, m in enumerate(ch)]
            m = MELm[b % 8]
            if m: add(marimba(hz(m)), t + B / 2, 0.3, 0.12)
            add(bloque(), t, -0.3, 0.07); continue
        if modo == 'tierno':   # arpegio lento y cálido, para el golpe emotivo
            ch = [[53, 57, 60], [48, 52, 55], [50, 53, 57], [46, 50, 53]][(b // 4) % 4]
            if b % 4 == 0: add(pizz(hz(ch[0] - 12), 0.9, 0.2), t, -0.1, 0.45)
            add(marimba(hz(ch[[0, 1, 2, 1][b % 4]] + 12), 0.9), t, 0.2, 0.2)
            if b % 4 == 2: add(marimba(hz([72, 67, 69, 65][(b // 4) % 4] + 12), 1.1), t + B / 2, 0.35, 0.1)
            continue
        ch = MAJ[(b // 4) % 4]
        add(pizz(hz(ch[0] - 12), 0.4, 0.4), t, -0.15, 0.5)                  # bajo pizz en cada tiempo
        add(pizz(hz(ch[2] - 12), 0.3, 0.4), t + B / 2, -0.1, 0.22)
        for j, m in enumerate(ch): add(pizz(hz(m), 0.25, 0.7), t + B / 2 + 0.005 * j, 0.25, 0.12)  # acorde a contratiempo
        add(marimba(hz(MEL[(b * 2) % 16])), t, 0.3, 0.15); add(marimba(hz(MEL[(b * 2 + 1) % 16])), t + B / 2, 0.3, 0.11)
        add(shaker(), t + B / 2, 0.4, 0.12); add(shaker(), t + B / 4, 0.4, 0.05); add(shaker(), t + 3 * B / 4, 0.4, 0.05)
        if b % 4 == 0: add(bombo(), t, 0, 0.35)
        if b % 2 == 1: add(bloque(), t, -0.35, 0.1)
# final: arpegio que sube y acorde
for j, m in enumerate([65, 69, 72, 77]): add(marimba(hz(m), 1.2), DUR - 1.6 + j * 0.09, 0.2, 0.22)
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.7
sf.write(sys.argv[2], mix.astype(np.float32), SR); print('ok', round(DUR, 1), 's')
