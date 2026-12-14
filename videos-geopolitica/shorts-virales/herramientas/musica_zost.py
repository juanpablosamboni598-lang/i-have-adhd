"""Música propia para a03 (como la referencia: electrónica suave de pulso constante, muy baja), 112 BPM.
Secciones por línea: 'base' (bombo suave + hat + bajo pluck + campanita), 'sube' (añade palmas), 'vacio' (solo pad y tic: el día del silencio),
'giro' (corte seco y vuelve con todo), 'final'.
Uso: python3 musica_zost.py <dataA03.json> <salida.wav> '[[0,"base"],[7,"sube"],[12,"vacio"],[14,"giro"],[15,"final"]]'"""
import sys, json, numpy as np, soundfile as sf
D = json.load(open(sys.argv[1])); L = D['lineas']; SEC = json.loads(sys.argv[3])
SR = 44100; DUR = D['dur']; N = int(SR * DUR); mix = np.zeros((N, 2)); rng = np.random.default_rng(3)
BPM = 112; B = 60 / BPM
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(sig, t0, pan=0.0, g=1.0):
    i = int(t0 * SR)
    if i >= N or i < 0: return
    sig = sig[: N - i] * g
    mix[i:i + len(sig), 0] += sig * np.sqrt((1 - pan) / 2); mix[i:i + len(sig), 1] += sig * np.sqrt((1 + pan) / 2)
def lp(x, a):
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)): acc += a * (x[i] - acc); y[i] = acc
    return y
tt = lambda d: np.arange(int(d * SR)) / SR
def kick():
    t = tt(0.35); return np.sin(2 * np.pi * np.cumsum(50 + 110 * np.exp(-t * 30)) / SR) * np.exp(-t * 9)
def hat():
    t = tt(0.06); n = rng.standard_normal(len(t)); return (n - lp(n, 0.3)) * np.exp(-t * 70) * 0.5
def clap():
    t = tt(0.2); n = rng.standard_normal(len(t)); e = sum(np.exp(-np.maximum(0, t - d) * 60) * (t >= d) for d in (0, .012, .024)); return lp(n, 0.5) * e * 0.4
def pluck(f, d=0.28):
    t = tt(d); s = np.sign(np.sin(2 * np.pi * f * t)) * 0.5 + np.sin(2 * np.pi * f * t) * 0.5
    return lp(s, 0.08) * np.exp(-t * 9)
def bell(f, d=0.6):
    t = tt(d); return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t * 8)) * np.exp(-t * 6)
def pad(ns, d):
    t = tt(d); s = sum(np.sin(2 * np.pi * hz(m) * 2 ** (dt / 12) * t) for m in ns for dt in (-.07, .07))
    return s * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .5) / (2 * len(ns))
CH = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]  # C Am F G
MEL = [76, 79, 81, 79, 76, 72, 74, 76]
A = lambda i: L[i]['ini']
secs = [(0 if k == 0 else A(li) - 0.12, m) for k, (li, m) in enumerate(SEC)] + [(DUR, 'fin')]
for (t0, modo), (t1, _) in zip(secs[:-1], secs[1:]):
    if modo == 'giro': t0 += 0.7  # silencio antes del remate
    nb = int((t1 - t0) / B)
    for b in range(nb):
        t = t0 + b * B; ch = CH[(b // 4) % 4]
        if b % 4 == 0: add(pad([m + 12 for m in ch], 4 * B + .3), t, 0, 0.05 if modo != 'vacio' else 0.08)
        if modo == 'vacio':
            add(hat(), t, 0.3, 0.12); continue
        if b % 2 == 0: add(kick(), t, 0, 0.5)
        add(hat(), t + B / 2, 0.35, 0.22); add(hat(), t, -0.35, 0.1)
        if modo in ('sube', 'giro') and b % 2 == 1: add(clap(), t, 0, 0.35)
        add(pluck(hz(ch[0] - 24)), t, -0.1, 0.32); add(pluck(hz(ch[0] - 12)), t + B / 2, 0.1, 0.18)
        if modo in ('base', 'giro', 'final', 'sube') and b % 2 == 0: add(bell(hz(MEL[(b // 2) % 8])), t + (B / 2 if b % 4 == 2 else 0), 0.25, 0.1)
# final: acorde que se apaga
add(pad([60, 64, 67, 72], 2.2), DUR - 2.2, 0, 0.12)
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.7
sf.write(sys.argv[2], mix.astype(np.float32), SR); print('ok', round(DUR, 1), 's')
