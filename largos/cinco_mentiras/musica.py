"""Musica y efectos propios de «Cinco mentiras», hechos con codigo (sin licencias). Uso: python largos/cinco_mentiras/musica.py CARPETA   escribe ef/*.wav"""
import sys, os, numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sonido')); from efectos import *; from efectos import filt, t as tt; from scipy.signal import fftconvolve
O = sys.argv[1] + '/ef'; os.makedirs(O, exist_ok=True); Hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def cola(x, d=.5, mix=.2):                         # la sala de efectos.py, con FFT (la otra tarda minutos en pistas largas)
    n = tt(d); w = fftconvolve(x, R.standard_normal(len(n)) * np.exp(-n * 7 / d)); return np.pad(x, (0, len(w) - len(x))) + mix * w * np.abs(x).max() / np.abs(w).max()
def cuerda(f, d, b=.996, br=3500):                # cuerda pulsada (Karplus-Strong), por bloques
    P = int(SR / f); n = int(d * SR); x = np.zeros(n + P); x[:P] = filt(R.uniform(-1, 1, P), br)
    for i in range(P, n, P): a = x[i - P:i]; x[i:i + P] = b * .5 * (a + np.roll(a, 1))[:len(x[i:i + P])]
    return x[:n] * np.minimum(1, (n - np.arange(n)) / 2000)
def piano(f, d=2.6): n = tt(d); return sum(a * np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * n) * np.exp(-n * q) for k, a, q in ((1, 1, 1.6), (2, .45, 2.4), (3, .22, 3.5), (4, .10, 5), (5, .05, 7))) * np.minimum(n / .006, 1)
def colchon(ms, d, br=900, at=1.2):                # cuerdas suaves
    n = tt(d); x = sum(np.sin(2 * np.pi * Hz(m) * k * (1 + e) * n + R.uniform(0, 6)) / k ** 1.5 for m in ms for k in (1, 2, 3) for e in (-.0018, 0, .0021)); return filt(x, br) * np.minimum(1, n / at) * np.minimum(1, (d - n) / at) * (1 + .12 * np.sin(2 * np.pi * .3 * n))
def suma(d, L):
    y = np.zeros(int(d * SR))
    for s, v, x in L: i = int(s * SR); k = min(len(x), len(y) - i); y[i:i + k] += v * x[:k] if k > 0 else 0
    return y
def bombo(f=48): n = tt(.45); return np.sin(2 * np.pi * (f * n + 3 * (1 - np.exp(-n * 28)))) * np.exp(-n * 9)
def sala(x, mix=.28): return cola(x, 1.6, mix)[:len(x)]
B = 60 / 96; C = 4 * B; AC = [(50, 57, 62, 65), (46, 53, 58, 62), (43, 50, 58, 62), (45, 52, 57, 61)]      # Re menor: i VI iv V
M = {}
M['tension'] = sala(suma(4 * C, [(i * C + j * B / 2, .55 if j % 4 else .9, cuerda(Hz(a[0] - 12 + (12 if j % 4 == 3 else 0)), .5, .985, 900)) for i, a in enumerate(AC) for j in range(8)] + [(i * C, .11, colchon(a[1:], C + .4, 700, .5)) for i, a in enumerate(AC)] + [(i * C + k * B, .5, bombo()) for i in range(4) for k in (0, 2)]))
M['misterio'] = sala(suma(4 * C, [(i * C + j * B, .5 if j else .7, nota(Hz(a[(1, 3, 2, 3)[j]] + 12), 1.6)) for i, a in enumerate(AC) for j in range(4)] + [(i * C, .14, colchon(a[:3], C + .5, 500, .8)) for i, a in enumerate(AC)]), .4)
M['vacio'] = sala(suma(4 * C, [(i * C, .8, piano(Hz(a[3]), 2.6)) for i, a in enumerate(AC)] + [(0, .10, colchon((38, 45, 50), 4 * C, 380, 2.))]), .6)
CA_ = [(53, 57, 60, 65), (48, 55, 60, 64), (50, 57, 62, 65), (46, 53, 58, 62)]; M['calido'] = sala(suma(4 * C, [(i * C + j * B / 2, .8 if j == 0 else .5, cuerda(Hz(a[(0, 2, 3, 2, 1, 2, 3, 2)[j]] + (0 if j == 0 else 0)), 1.5, .997, 3000)) for i, a in enumerate(CA_) for j in range(8)] + [(i * C, .16, colchon(a[1:], C + .5, 900, .6)) for i, a in enumerate(CA_)] + [(i * C + B * k, .25, piano(Hz(m + 12), 1.8)) for i, (k, m) in enumerate(((0, 60), (2, 67), (0, 65), (2, 65)))]), .35)
M['gracioso'] = sala(suma(4 * C, [(i * C + j * B, .8, cuerda(Hz(a[0 if j % 2 == 0 else 1] - 12 * (j % 2 == 0)), .28, .98, 1600)) for i, a in enumerate(CA_) for j in range(4)] + [(i * C + j * B + B / 2, .5, cuerda(Hz(a[2 + j % 2] + 12), .2, .98, 3500)) for i, a in enumerate(CA_) for j in range(4)]), .2)
M['climax'] = sala(suma(4 * C, [(i * C + j * B / 4, .75 if j % 4 == 0 else .4, cuerda(Hz(a[0] - 12), .2, .98, 1200)) for i, a in enumerate(AC) for j in range(16)] + [(i * C + k * B, .8, bombo()) for i in range(4) for k in range(4)] + [(i * C, .16, colchon(a, C + .3, 1100, .3)) for i, a in enumerate(AC)]))
E = dict(golpe=cola(golpe()), golpe2=cola(golpe(70, .35, 600), .8, .3), bajo=cola(golpe(44, .9, 250), 1.2, .35), clic=clic(), clic2=clic(.04), whoosh=whoosh(), whoosh2=whoosh(.5, 200, 2200), subida=subida(1.1), hueco=whoosh(1.6, 900, 120), raya=filt(R.standard_normal(int(.25 * SR)), 2500, 7000) * np.sin(np.pi * np.arange(int(.25 * SR)) / (.25 * SR)) ** .5, rasga=filt(R.standard_normal(int(.45 * SR)), 1200, 7000) * (np.sin(2 * np.pi * 46 * tt(.45)) > -.3) * np.exp(-tt(.45) * 4), aire=filt(R.standard_normal(int(1.1 * SR)), 2200, 8000) * np.exp(-tt(1.1) * 3.2), mancha=cola(golpe(150, .12, 400), .3, .2))
for n, m in {5: 74, 4: 70, 3: 69, 2: 65, 1: 62, 0: 50}.items(): E[f'n{n}'] = cola(nota(Hz(m), 1.6) + .5 * nota(Hz(m + 7 if n else m - 11), 1.6), .9, .3)
for D in (M, E):
    for k, x in D.items(): y = a_nivel(x); y = y / max(1, abs(y).max() * 1.05); assert np.isfinite(y).all(); sf.write(f'{O}/{k}.wav', y, SR)
print(len(M), 'musicas', len(E), 'efectos')
