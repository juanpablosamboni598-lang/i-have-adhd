"""Música, efectos y mezcla del Short x01 "En mi pueblo, cuando te ríes, flotas". Todo es síntesis propia (numpy/scipy).
Uso: python3 sonido_x01.py <tiempos.json> <planos.json> <voz.wav | -> <salida.wav>      (48 kHz, estéreo, 24 bits)
  Con voz "-" salen solo música y efectos, al mismo nivel que tendrían bajo la voz (no se sube a -14 LUFS).
  SONIDO_PISTAS=<carpeta> guarda además voz.wav, musica.wav, efectos.wav, ambiente.wav y eventos.json para medir.
Todo instante sale de los dos JSON: aquí solo se escribe `s`, los segundos desde el inicio de cada plano, copiados de
`mueve` en x01.js (cae(s, t0, y0, y1, dur) toca el suelo en t0 + dur). Si cambia un `mueve`, cambia aquí su `s`."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_v, '1')
import sys, json, re, subprocess, unicodedata, zlib
import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly, lfilter
from scipy.ndimage import minimum_filter1d, uniform_filter1d, maximum_filter1d

if len(sys.argv) < 5: sys.exit(__doc__)
TIEMPOS, PLANOS, VOZ, SALIDA = sys.argv[1:5]
SR = 48000; D = json.load(open(TIEMPOS)); DUR = float(D['dur']); N = int(round(DUR * SR))
PL = {p[0]: (float(p[1]), float(p[2])) for p in json.load(open(PLANOS))}; avisos = []
db = lambda x: 10 ** (x / 20); hz = lambda m: 440 * 2 ** ((m - 69) / 12); TAU = 2 * np.pi
LUFS, TECHO = -14.0, -2.6          # objetivo final; el techo deja margen sobre los -1,5 dBTP pedidos
rng = np.random.default_rng(7)

# ---------------------------------------------------------------- tiempos
nor = lambda w: re.sub(r'[^a-z0-9ñ]', '', unicodedata.normalize('NFD', w.lower().replace('ñ', '\0')).encode('ascii', 'ignore').decode().replace('\0', 'ñ'))
PAL = [dict(p, n=nor(p['w']), l=i) for i, l in enumerate(D['lineas']) for p in l['palabras']]
def plano(i):
    if i not in PL and i not in avisos: avisos.append(i); print('AVISO: no existe el plano', i)
    return PL.get(i)
def palabra(ini, plano_id=None):   # primera palabra que empieza así, desde el inicio del plano
    t = PL[plano_id][0] - 0.05 if plano_id in PL else 0
    return next((p for p in PAL if p['n'].startswith(ini) and p['ini'] >= t), None)

# ---------------------------------------------------------------- piezas básicas
T_ = lambda d: np.arange(max(1, int(d * SR))) / SR
ruido = lambda n: rng.standard_normal(n)
def filtra(x, lo=None, hi=None, o=2):
    if lo and hi: s = butter(o, [lo, hi], 'bandpass', fs=SR, output='sos')
    elif lo: s = butter(o, lo, 'highpass', fs=SR, output='sos')
    else: s = butter(o, hi, 'lowpass', fs=SR, output='sos')
    return sosfilt(s, x)
def borde(x, a=0.004, b=0.03):     # entrada y salida suaves, sin clics
    a, b = min(len(x) // 2, int(a * SR)), min(len(x) // 2, int(b * SR)); x = x.copy()
    if a: x[:a] *= 0.5 - 0.5 * np.cos(np.pi * np.arange(a) / a)
    if b: x[-b:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(b) / b)
    return x
def modos(d, fs, amps, decs, a=0.0015):
    t = T_(d); return borde(sum(A * np.sin(TAU * f * t + i) * np.exp(-t * k) for i, (f, A, k) in enumerate(zip(fs, amps, decs))), a, 0.02)
def suma(d, partes):
    y = np.zeros(int(d * SR))
    for t0, x in partes:
        i = int(t0 * SR)
        if 0 <= i < len(y): x = x[:len(y) - i]; y[i:i + len(x)] += x
    return y

# ---------------------------------------------------------------- el sonido de la regla: siempre el mismo silbidito
F_BAJA, F_ALTA = 494.0, 1175.0
def silbido(d, sube=True):
    """Deslizador de aire: fundamental, dos armónicos y soplo. Sube al flotar; la caída es el mismo gesto al revés."""
    d = max(0.2, d); t = T_(d); k = t / d; c = k ** 1.25 * (1.9 - 0.9 * k)
    if not sube: c = 1 - k ** 1.35
    vib = 0.010 * np.sin(TAU * 5.6 * t) * np.clip(t / 0.25, 0, 1); f = F_BAJA * (F_ALTA / F_BAJA) ** np.clip(c, 0, 1.03) * (1 + vib)
    fase = TAU * np.cumsum(f) / SR; soplo = filtra(ruido(len(t)), hi=90) * 9
    y = np.sin(fase) + 0.20 * np.sin(2 * fase + 0.4) + 0.07 * np.sin(3 * fase) + 0.10 * soplo * np.sin(fase + 1)
    y += 0.05 * filtra(ruido(len(t)), 900, 3200); env = (0.55 + 0.45 * np.sin(np.pi * np.clip(k, 0, 1) ** 0.8)) * (1 + 0.06 * np.sin(TAU * 5.6 * t + 1))
    return borde(y * env, min(0.09, d * 0.25), min(0.22, d * 0.35) if sube else 0.05)
def golpe_blando(p=1.0):           # cojín: grave corto, cuerpo que se oye en un teléfono y tela
    t = T_(0.42); f = 62 + 95 * np.exp(-t * 32); y = np.sin(TAU * np.cumsum(f) / SR) * np.exp(-t * (13 / p))
    y += 0.55 * np.sin(TAU * np.cumsum(150 + 170 * np.exp(-t * 40)) / SR) * np.exp(-t * 24)
    return borde(y + 0.5 * filtra(ruido(len(t)), 180, 1100) * np.exp(-t * 34), 0.002, 0.08)

# ---------------------------------------------------------------- efectos
def techo():
    y = modos(0.4, [196, 331, 547, 910], [1, .8, .5, .2], [17, 24, 34, 60]); y += golpe_blando()[:len(y)] * 0.8
    return suma(0.6, [(0, y)] + [(0.09 + 0.055 * i, 0.10 * modos(0.12, [1450 + 260 * i, 3100], [1, .4], [45, 70])) for i in range(4)])
def palomitas(d, dens=13):
    P, t = [], 0.02
    while t < d - 0.04:
        a = rng.uniform(0.35, 1); e = T_(0.05); f = rng.uniform(420, 760)
        P.append((t, a * borde(np.sin(TAU * np.cumsum(f * (1 + 1.2 * np.minimum(1, e / 0.018))) / SR) * np.exp(-e * 95) + 0.5 * filtra(ruido(len(e)), 900, 3800) * np.exp(-e * 170), 0.0008, 0.01)))
        t += rng.exponential(1 / dens) + 0.018
    return suma(d + 0.1, P)
def pastelazo():
    t = T_(0.55); n = ruido(len(t)); am = 0.6 + 0.4 * np.sin(TAU * np.cumsum(38 - 40 * t) / SR)
    y = filtra(n, 280, 1500) * np.exp(-t * 13) * am + 0.45 * filtra(n, 1500, 4200) * np.exp(-t * 30)
    P = [(0, y / np.abs(y).max()), (0, 0.8 * golpe_blando())] + [(0.16 + 0.07 * i + rng.uniform(0, .03), 0.16 * gota(rng.uniform(500, 900))) for i in range(5)]
    return suma(0.75, P)
def gota(f=700):
    t = T_(0.08); return borde(np.sin(TAU * np.cumsum(f * (1 + 0.9 * (t / 0.08) ** 1.5)) / SR) * np.exp(-t * 42), 0.003, 0.02)
def pop(f=330):
    t = T_(0.13); g = f * (1 + 1.5 * (1 - np.exp(-t * 55))); q = TAU * np.cumsum(g) / SR
    return borde((np.sin(q) + 0.25 * np.sin(2 * q)) * np.exp(-t * 34) + 0.12 * filtra(ruido(len(t)), 700, 2500) * np.exp(-t * 120), 0.003, 0.02)
def hormigas(d, paso=0.075):
    P = []
    for i, t in enumerate(np.arange(0.03, max(0.05, d - 0.03), paso)):
        P.append((t + rng.uniform(-.008, .008), rng.uniform(.5, 1) * modos(0.03, [1500 + 240 * (i % 3), 2650], [1, .4], [190, 260], 0.0008)))
    return suma(d + 0.05, P)
def tilin(f=1568):
    a = modos(1.1, [f, f * 2.005, f * 2.76, f * 5.1], [1, .3, .32, .08], [4.5, 7, 11, 24]); return suma(1.35, [(0, 0.75 * a), (0.10, modos(1.1, [f * 1.335, f * 3.69, f * 6.8], [1, .28, .06], [4.8, 11, 24]))])
def papel(d=0.34):
    t = T_(d); g = np.interp(t, np.linspace(0, d, 22), rng.uniform(0.15, 1, 22) * np.sin(np.pi * np.linspace(0.04, 0.97, 22)) ** .7)
    return borde((filtra(ruido(len(t)), 1300, 5200) + 0.5 * filtra(ruido(len(t)), 500, 1300)) * g, 0.01, 0.06)
def garganta(f, formas, ancho=0.22):   # voz de juguete: armónicos pesados por dos formantes que se mueven
    q = TAU * np.cumsum(f) / SR; y = np.zeros(len(f))
    for k in range(1, 15):
        w = sum(g * np.exp(-((np.log((k * f) / F)) / ancho) ** 2) for F, g in formas); y += np.where(k * f < 9000, w + 0.10 / k, 0) * np.sin(k * q)
    return y
def cloqueo():
    def silaba(d, f0, f1, F):
        t = T_(d); f = np.interp(t, [0, d * .35, d], [f0 * .85, f1, f0 * .7]); return borde(garganta(f, [(F, 1), (F * 2.1, .4)]), 0.012, d * .45)
    return suma(0.62, [(0, .6 * silaba(.075, 330, 380, 800)), (.115, .65 * silaba(.075, 330, 390, 800)), (.235, silaba(.27, 420, 720, 1150))])
def maullido():
    d = 0.44; t = T_(d); f = np.interp(t, [0, .12, .24, d], [470, 640, 610, 430]) * (1 + .012 * np.sin(TAU * 7 * t)); F = np.interp(t, [0, .2, d], [750, 1500, 850])
    return borde(garganta(f, [(F, 1), (F * 1.9, .35)]), 0.06, 0.18)
def grillo(veces=2):
    P = []
    for v in range(veces):
        for j in range(4): t = T_(0.034); P.append((v * .33 + j * .043, (1 - .1 * j) * np.sin(np.pi * t / .034) ** 2 * (np.sin(TAU * 3650 * t) + .3 * np.sin(TAU * 3820 * t))))
    return suma(.33 * veces, P)
tictac = lambda n=2, paso=0.42: suma(n * paso, [(i * paso + .005, modos(0.09, [1180, 1870, 2900] if i % 2 == 0 else [930, 1510, 2400], [1, .6, .2], [75, 95, 150])) for i in range(n)])
def viento(d, lo=170, hi=750):
    n = int(d * SR); x = np.linspace(0, d, max(4, int(d / .55) + 3)); g = np.interp(np.arange(n) / SR, x, rng.uniform(.35, 1, len(x)))
    y = filtra(ruido(n), lo, hi) * g + 0.35 * filtra(ruido(n), hi * .75, hi * 1.25, 1) * np.roll(g, n // 5) ** 2; return borde(y, min(.35, d / 3), min(.45, d / 3))
def cuerda(d=0.45):                # roce de cordel: fibras que saltan más rápido al tensar
    P, t = [], 0.0
    while t < d: P.append((t, (.4 + .6 * np.sin(np.pi * t / d)) * modos(.02, [rng.uniform(420, 620), rng.uniform(1100, 1700)], [1, .5], [220, 300], .001))); t += 1 / np.interp(t, [0, d], [38, 85]) * rng.uniform(.8, 1.2)
    y = suma(d + .06, P); return y + .25 * borde(filtra(ruido(len(y)), 700, 2600), .1, .2) * np.abs(y).max() / 3
def loza(f=2050): return modos(0.4, [f, f * 1.61, f * 2.43, 520], [1, .5, .2, .5], [17, 26, 42, 60])
def desgarro(d=0.42):
    t = T_(d); g = np.zeros(len(t)); x = 0.0
    while x < d: i = int(x * SR); m = min(len(g) - i, int(.012 * SR)); g[i:i + m] += rng.uniform(.4, 1) * np.exp(-np.arange(m) / SR * 330); x += 1 / np.interp(x, [0, d], [45, 130]) * rng.uniform(.7, 1.3)
    y = (filtra(ruido(len(t)), 700, 4800) + .5 * filtra(ruido(len(t)), 250, 800)) * (g + .12) * np.interp(t, [0, .06, d * .8, d], [.3, .9, 1, .2]); return borde(y, .005, .08)
def roca(i=0, p=1.0):
    k = 1 + .09 * ((i * 3) % 5 - 2); y = modos(.24, [610 * k, 1040 * k, 1690 * k], [1, .6, .25], [48, 70, 110]); b = golpe_blando(.7)
    return suma(.42, [(0, .55 * y), (0, p * b), (0, .3 * borde(filtra(ruido(int(.03 * SR)), 900, 4000), .0008, .02)), (.085, .16 * y)])
clic_piedra = lambda i=0: modos(.09, [880 * (1 + .06 * (i % 4)), 1530, 2300], [1, .5, .2], [85, 110, 160])
def ding():
    f = 1318.5; return modos(1.3, [f, f * 1.003, f * 2.01, f * 2.98, f * 5.2], [1, .5, .38, .22, .07], [4.2, 3.6, 7, 11, 26])
def resorte(f=230, d=.75):           # muelle de dibujo animado: tono que tiembla y se apaga
    t = T_(d); fi = 2 * np.pi * np.cumsum(f * (1 + .55 * (1 - np.exp(-t * 5))) * (1 + .16 * np.exp(-t * 3) * np.sin(2 * np.pi * (15 - 6 * t) * t))) / SR
    return borde((np.sin(fi) + .5 * np.sin(2 * fi) + .28 * np.sin(3 * fi) + .12 * np.sin(5 * fi)) * np.exp(-t * 4.6))
def pasito(i=0, p=1.0):
    t = T_(.12); return borde(p * np.sin(TAU * np.cumsum(92 + 14 * (i % 2) + 100 * np.exp(-t * 55)) / SR) * np.exp(-t * 38) + .35 * filtra(ruido(len(t)), 350, 1900) * np.exp(-t * 55), .002, .03)
def pasos(d, cada, p=1.0): return suma(d + .12, [(t, pasito(i, p)) for i, t in enumerate(np.arange(.02, max(.03, d), cada))])
def agarron():
    t = T_(.3); y = filtra(ruido(len(t)), 300, 2200) * np.exp(-t * 26); q = np.interp(t, [0, .1, .3], [310, 520, 470])
    return suma(.42, [(0, y / np.abs(y).max()), (0, .7 * golpe_blando(.7)), (.03, .22 * borde(garganta(q, [(900, 1), (1900, .3)]), .03, .14))])
def zapatazo():
    y = modos(.2, [240, 415, 700, 1230], [1, .8, .5, .25], [30, 38, 52, 80]); return suma(.45, [(0, y), (0, .7 * golpe_blando()), (0, .3 * borde(filtra(ruido(int(.05 * SR)), 600, 3000), .001, .03))])
def arbusto():
    d = .85; t = T_(d); g = np.zeros(len(t))
    for x in rng.exponential(.17, 75):
        i = int(min(x, d - .03) * SR); m = min(len(g) - i, int(.03 * SR)); g[i:i + m] += rng.uniform(.3, 1) * np.exp(-np.arange(m) / SR * 140) * np.exp(-x * 2)
    h = filtra(ruido(len(t)), 900, 4600) * (g + .5 * np.exp(-t * 7)); return suma(.95, [(0, .75 * borde(h / np.abs(h).max(), .003, .2)), (0, golpe_blando(1.35)), (.05, .25 * modos(.06, [780, 1400], [1, .5], [90, 120])), (.17, .18 * modos(.06, [990, 1700], [1, .5], [90, 120]))])
def soplido(d=.5): t = T_(d); return borde((filtra(ruido(len(t)), 500, 1700) + .4 * filtra(ruido(len(t)), 1700, 3600)) * np.interp(t, [0, d * .75, d], [.2, 1, 0]), .08, .1)
def bufido():                      # risa aguantada: dos escapes de aire por la nariz
    a = lambda d: borde(filtra(ruido(int(d * SR)), 600, 2400), .012, d * .6); return suma(.4, [(0, .7 * a(.09)), (.13, a(.17))])
def ronquido(d=.6):
    t = T_(d); am = np.clip(np.sin(TAU * np.cumsum(np.interp(t, [0, d], [25, 31])) / SR), 0, 1) ** 1.5; y = filtra(ruido(len(t)), 140, 620) * (.15 + am) + .4 * filtra(ruido(len(t)), 700, 1500) * am
    return borde(y * np.interp(t, [0, d * .7, d], [.25, 1, .3]), .1, .16)
def risita(n=3):                   # "je-je-je" grave, casi aire
    P = []
    for i in range(n): t = T_(.085); f = np.interp(t, [0, .085], [172 - 9 * i, 140 - 8 * i]); P.append((i * .125, (1 - .2 * i) * borde(garganta(f, [(520, 1), (1350, .35)], .3) / 3 + .25 * filtra(ruido(len(t)), 500, 1700), .015, .05)))
    return suma(.125 * n + .05, P)
burbujas = lambda d: suma(d, [(t, rng.uniform(.4, 1) * gota(rng.uniform(260, 460))) for t in np.sort(rng.uniform(0, max(.1, d - .1), int(d * 9)))])
def pajaro():
    P, t0 = [], 0
    for j in range(int(rng.integers(2, 5))):
        d = rng.uniform(.05, .1); t = T_(d); f = rng.uniform(2300, 3100); P.append((t0, np.sin(np.pi * t / d) ** 2 * np.sin(TAU * np.cumsum(f + rng.choice([-1, 1]) * 700 * t / d) / SR))); t0 += d + rng.uniform(.03, .07)
    return suma(t0 + .1, P)
campana_lejos = lambda: filtra(modos(2.6, [392, 784, 932, 1176, 1570], [.7, 1, .5, .35, .2], [1.4, 1.9, 2.4, 3.2, 4.5], .01), hi=1500)

# ---------------------------------------------------------------- lista de efectos: (plano, s, sonido, dB bajo el pico de la voz, pan, remate)
EV = []
def ev(pid, s, nombre, x, nivel, pan=0.0, remate=False, regla=False):
    p = plano(pid)
    if not p: return
    t = p[0] + s
    if s > p[1] - p[0] + 0.02: print(f'AVISO: {nombre} cae fuera de {pid} (s={s:.2f}, el plano dura {p[1] - p[0]:.2f}); se omite'); return
    EV.append(dict(plano=pid, s=round(s, 3), t=round(max(0, t), 3), n=nombre, x=x, db=nivel, pan=pan, remate=remate, regla=regla))
def dura(pid): p = PL.get(pid, (0, 1)); return p[1] - p[0]
def sube(pid, s, d, nivel=14, pan=0.0): ev(pid, s, 'regla: silbido que sube', silbido(min(d, dura(pid) - s + .12)), nivel, pan, regla=True)
def baja(pid, s, hasta, nivel=13, pan=0.0): ev(pid, s, 'regla: silbido que baja', silbido(hasta - s, False), nivel, pan, regla=True)

# gancho y ejemplos
sube('g1', 0.0, 2.0, 12); ev('g1', 0.55, 'zapato que se suelta', pop(250), 17, .1)
sube('g2', 0.03, 1.1, 14, .1)
sube('pa1', 0.0, 0.97, 13); ev('pa2', 0.0, 'golpe en el techo', techo(), 9, 0)
ev('ci1', 0.0, 'palomitas', palomitas(dura('ci1')), 16, -.15)
baja('ma1', 0.52, 0.98); ev('ma1', 0.98, 'golpe de caída', golpe_blando(), 9, -.2); ev('ma1', 1.05, 'golpe de caída', golpe_blando(.9), 10, .2)
sube('bo1', 0.05, 0.75, 16); baja('bo2', 0.0, 0.24)
for s, p in ((.22, -.2), (.27, .2), (.34, 0)): ev('bo2', s, 'golpe de caída (boda)', golpe_blando(1.1), 14, p)
ev('bo2', 0.60, 'pastel que cae', pastelazo(), 13)
# colegio, piedras, familia
ev('es1', 0.15, 'campana lejana', campana_lejos(), 23, .4); ev('es2', 0.10, 'cuerda', cuerda(.5), 20, -.1)
ev('pi1', 0.0, 'hormigas', hormigas(dura('pi1')), 19, -.1)
sube('pi3', 0.0, 0.5, 15)
ev('ra2', 0.63, 'Ramona da un saltito', clic_piedra(1), 18)
ev('ni1', 0.0, 'pasos con peso', pasos(dura('ni1') - .1, np.pi / 7, 1.2), 18)
for i in range(7): ev('ni2', .04 + i * .07, 'piedra en la mochila', clic_piedra(i), 18, .1)
ev('ni4', 0.0, 'viento de noche', viento(dura('ni4') + .2), 22, .2)
ev('se1', .12, 'tictac', tictac(max(2, int((dura('se1') - .1) / .42)), .42), 17, .15)
# medalla y multa
ev('al1', 0.90, 'medalla', tilin(), 14, .15); ev('al4', 0.0, 'papel de la multa', papel(), 14, .15)
# intentos
for s in (.06, np.pi / 8 + .06): ev('in2', s, 'cloqueo', cloqueo(), 16, -.15) if s < dura('in2') - .3 else None
ev('in3', 0.42, 'maullido', maullido(), 18, .1); ev('in4', 0.42, 'pastelazo', pastelazo(), 9)
for i, c in enumerate(('ch1', 'ch2', 'ch3')): ev(c, 0.02, 'pop de bocadillo', pop(300 + 45 * i), 13, -.1)
nada = palabra('nada', 'ch4')
if nada: ev('ch4', max(0.05, nada['ini'] - PL['ch4'][0] + min(.16, max(.05, dura('ch4') - .3))), 'grillo', grillo(2), 17, .3)
# rarezas
ev('ra3', 0.0, 'viento de noche', viento(dura('ra3') + .3), 24, .2); ev('ve1', 0.0, 'viento de noche', viento(dura('ve1') + .3), 18, .25)
for k in range(3): ev('hi2', .10 + k * np.pi / 8, 'cuerda', cuerda(.27), 16, .1) if .1 + k * np.pi / 8 < dura('hi2') - .1 else None
ev('hi2', 0.02, 'nudo que tensa', cuerda(.16), 17, .1)
ev('ce1', 0.74, 'plato en la mesa', loza(), 14); ev('ce1', 0.0, 'cuchara', loza(2900), 21, -.25) ; ev('ce5', 0.0, 'sopa que hierve', burbujas(dura('ce5')), 21); ev('ce6', 0.15, 'cucharón', loza(1500), 17, .15)
# el accidente
ev('ac1', 0.0, 'viento frío', viento(dura('ac1') + dura('ac2') + .3, 220, 900), 24); ev('ac2', 0.10, 'desgarro', desgarro(), 10)
ev('pd1', .26, 'cae 1 piedra', roca(0), 9)
for i in range(2): ev('pd2', .26 + .14 * i, 'caen 2 piedras', roca(i + 1), 9.5, (-.2, .2)[i])
for i in range(7): ev('pd3', .26 + .09 * i, 'caen 7 piedras', roca(i, 1.1), 9.5 + (i % 2), (i - 3) * .11)
ev('cc2', 0.28, '¡ding! del cactus', ding(), 6.5, 0, True); ev('cc2', 0.28, 'pinchazo', pop(420), 7, 0, True); ev('cc2', 0.34, 'resorte', resorte(), 6, 0, True)
ev('rr1', 0.42, 'risa aguantada', bufido(), 16); sube('su1', 0.0, 1.1, 12)
ev('co1', 0.0, 'pasos corriendo', pasos(dura('co1'), np.pi / 17), 13); ev('co2', 0.0, 'salto', pasito(0, 1.4), 13); ev('co3', 0.0, 'agarrón', agarron(), 9)
ev('ba1', 0.36, 'pies en el suelo', pasito(1), 17, .15)
# el giro y los recuerdos
sube('fl2', 0.0, 1.15, 15); sube('fl5', 0.0, 1.4, 14); ev('fl5', .95, 'piedra que se suelta', clic_piedra(0), 17, .1); ev('fl6', 0.0, 'viento de altura', viento(dura('fl6') + .2, 300, 1100), 21)
ev('re2b', 0.0, 'viento de noche', viento(dura('re2b') + .2), 20, .25); ev('re3', 0.05, 'cuerda', cuerda(.2), 21, .1); ev('re4', 0.05, 'plato', loza(), 23)
# el tejado
ev('pl2', 0.0, 'pasos en el tejado', pasos(min(.75, dura('pl2')), np.pi / 12, .8), 16, -.1); ev('pl3', 0.03, 'aire hondo', soplido(min(.65, dura('pl3'))), 17)
ev('ab2', 0.0, 'viento de altura', viento(dura('ab2') + .1, 260, 950), 22)
baja('za1', 0.15, 0.57, 14); ev('za1', 0.57, 'zapato', zapatazo(), 6, 0, True)
for s, g in ((.812, 15), (1.053, 20)): ev('za1', s, 'zapato, rebote', zapatazo(), g) if s < dura('za1') else None
baja('za2', 0.0, 0.54, 11); ev('za2', 0.54, 'papá en el arbusto', arbusto(), 5.5, 0, True); ev('za2', 0.55, 'cuerpo que cae', golpe_blando(.7), 6, 0, True); ev('za2', 0.68, 'resorte', resorte(150, .8), 9, 0, True)
# epílogo
sube('ep1', 0.0, 1.15, 14, .1)
for i in range(7): ev('ep2', .05 + .09 * i, 'piedra cosida', clic_piedra(i), 19, (-.2, .2)[i % 2]) if .05 + .09 * i < dura('ep2') else None
for k in (1, 2): ev('ep3', k * np.pi / 6, 'saltito de papá', pasito(k), 18) if k * np.pi / 6 < dura('ep3') else None
if 'fi1' in PL:
    a, b = PL['fi1']; fv = max([p['fin'] for p in PAL if p['ini'] < b] or [a]) - a; ev('fi1', 0.0, 'viento muy suave', viento(b - a, 150, 520), 27)
    ev('fi1', .06, 'ronquido', ronquido(min(.6, max(.35, b - a - .5))), 22); cola = b - a - fv
    ev('fi1', max(.4, min(fv + .03, b - a - .32)), 'risita dormida', risita(2 if cola < .5 else 3), 20)

# ---------------------------------------------------------------- casi silencios: solo queda la voz
MUDO = []
if nada: MUDO.append(('antes de "nada"', nada['ini'] - .5, nada['ini']))
if 'gi1' in PL: MUDO.append(('antes del giro', PL['gi1'][0] - .5, PL['gi1'][0] + .25))
pz = palabra('pues', 'zu1')
if pz: MUDO.append(('antes de "¡Pues zumba!"', pz['ini'] - .5, pz['ini'])); z = palabra('zumba', 'zu1'); MUDO.append(('de "zumba" al zapato', pz['ini'], PL['za1'][0] + .13))
def puerta(n):
    g = np.ones(n); f = int(.07 * SR)
    for _, a, b in MUDO: i, j = max(0, int((a - .07) * SR)), min(n, int(b * SR)); g[i:j] = 0
    k = np.hanning(2 * (f // 2) + 1); return .03 + .97 * np.clip(fftconvolve(g, k / k.sum(), 'same'), 0, 1) ** 1.5

# ---------------------------------------------------------------- instrumentos
CACHE = {}
def nota(ins, m, d):
    c = (ins, m, round(d, 2))
    if c in CACHE: return CACHE[c]
    f = hz(m)
    if ins == 'pizz':              # cuerda pulsada: muchos armónicos que se apagan pronto
        t = T_(.75); y = sum(np.sin(np.pi * k * .22) / k ** 1.15 * np.sin(TAU * f * k * (1 + .00018 * k * k) * t) * np.exp(-t * (6.5 + 2.7 * k)) for k in range(1, 13) if f * k < 9000)
        y = y + .05 * filtra(ruido(len(t)), 250, 1400) * np.exp(-t * 90); y = borde(y, .002, .1)
    elif ins == 'marimba': y = modos(.85, [f, f * 3.93, f * 9.4, f * 1.002], [1, .2, .035, .4], [6.5, 17, 45, 5.5], .003)
    elif ins == 'tecla':           # piano de fieltro
        t = T_(d + .9); y = sum(1 / k ** 1.75 * np.sin(TAU * f * k * (1 + .0003 * k * k) * t + k) * np.exp(-t * (1.5 + .75 * k)) for k in range(1, 9) if f * k < 8000) * np.where(t < d, 1, np.exp(-(t - d) * 5)); y = borde(y, .007, .2)
    elif ins == 'celesta': y = modos(1.3, [f, f * 2.0, f * 4.02], [1, .16, .10], [3.8, 6, 12], .003)
    elif ins == 'pad':
        t = T_(d + .5); y = sum(np.sin(TAU * f * dt * k * t + 7 * dt * k) / k ** 2.1 for dt in (.9972, 1, 1.0028) for k in range(1, 6)) / 3; y = borde(y * (1 + .1 * np.sin(TAU * .4 * t)), min(.5, d / 3), min(.6, d / 2))
    elif ins == 'bajo': t = T_(.6); y = borde((np.sin(TAU * f * t) + .45 * np.sin(TAU * 2 * f * t) + .15 * np.sin(TAU * 3 * f * t)) * np.exp(-t * 6), .004, .1)
    elif ins == 'huevo': t = T_(.07); y = borde(filtra(ruido(len(t)), 3500, 8000) * np.exp(-t * 65), .006, .02) * .35
    elif ins == 'caja': y = modos(.12, [880, 1320, 2210], [1, .5, .15], [55, 75, 120], .001)
    CACHE[c] = y; return y
AC = {'G': (43, [59, 62, 67]), 'Em': (40, [59, 64, 67]), 'C': (48, [60, 64, 67]), 'D': (50, [57, 62, 66]), 'Am': (45, [60, 64, 69]), 'Bm': (47, [59, 62, 66]), 'Gb': (47, [59, 62, 67]), 'Cm': (48, [60, 63, 67]), 'Dsus': (50, [57, 62, 67])}
# melodía propia en sol: (tiempo, nota, duración) por compás de 4
TEMA_A = [('G', [(0, 74, .5), (1, 71, .5), (1.5, 72, .5), (2, 74, .5), (3, 79, 1)]), ('Em', [(0, 76, .5), (1, 74, .5), (1.5, 71, .5), (2, 67, 1)]), ('C', [(0, 72, .5), (.5, 76, .5), (1, 79, .5), (2, 76, .5), (3, 72, .5)]), ('D', [(0, 74, 1), (1.5, 69, .5), (2, 72, .5), (2.5, 71, .5), (3, 69, .5)]),
          ('G', [(0, 74, .5), (1, 71, .5), (1.5, 72, .5), (2, 74, .5), (3, 83, 1)]), ('Am', [(0, 81, .5), (1, 79, .5), (1.5, 76, .5), (2, 72, 1)]), ('D', [(0, 74, .5), (.5, 78, .5), (1, 81, .5), (2, 78, .5), (2.5, 76, .5), (3, 74, .5)]), ('G', [(0, 79, 1), (1.5, 74, .5), (2, 67, 1)])]
TEMA_B = [('C', [(0, 76, .5), (.5, 79, .5), (1.5, 76, .5), (2, 72, 1)]), ('G', [(0, 74, .5), (.5, 79, .5), (1.5, 74, .5), (2, 71, 1)]), ('Am', [(0, 72, .5), (.5, 76, .5), (1.5, 72, .5), (2, 69, .5), (3, 71, .5)]), ('D', [(0, 74, .5), (1, 78, .5), (2, 81, 1)])]
def mus(buf, ins, m, t0, d, g, pan=0.0):
    y = nota(ins, m, d) * g; i = int(t0 * SR)
    if i < 0 or i >= buf.shape[1]: return
    y = y[:buf.shape[1] - i]; a = (pan + 1) * np.pi / 4; buf[0, i:i + len(y)] += y * np.cos(a) * 1.41; buf[1, i:i + len(y)] += y * np.sin(a) * 1.41
def compases(t0, t1, bpm):         # ajusta el tempo para que la sección cierre en tiempo entero
    n = max(1, round((t1 - t0) * bpm / 60)); return n, (t1 - t0) / n
def toca(modo, t0, t1):
    b = np.zeros((2, N + 3 * SR)); L = t1 - t0
    if modo in ('juguetón', 'alegre'):
        nb, q = compases(t0, t1, 105); forma = (TEMA_A + TEMA_B + TEMA_A) if modo == 'juguetón' else TEMA_A[4:] + TEMA_A
        for c in range(int(np.ceil(nb / 4))):
            ac, mel = forma[c % len(forma)]; ult = 4 * c + 4 >= nb and modo == 'alegre'
            if ult: ac, mel = 'G', [(0, 79, 1)]
            r, vs = AC[ac]; swing = lambda x: x + (.09 if x % 1 else 0); humano = lambda: rng.uniform(-.006, .006)
            for x, m, d in mel:
                if 4 * c + x < nb - .2: tt = t0 + (4 * c + swing(x)) * q + humano(); mus(b, 'marimba' if (c // 4) % 2 == 0 else 'pizz', m, tt, d * q, rng.uniform(.8, 1) * .62, .18); mus(b, 'celesta', m + 12, tt, d * q, .10 if modo == 'juguetón' else .18, .3)
            for k in range(4 if not ult else 1):
                if 4 * c + k >= nb: break
                tt = t0 + (4 * c + k) * q + humano()
                if k % 2 == 0: mus(b, 'bajo', r - (12 if r > 47 else 0) + (7 if k == 2 and r < 45 else 0), tt, q, .55); mus(b, 'pizz', r + 12, tt, q, .35, -.25)
                else: [mus(b, 'pizz', v, tt + .008 * j, q, .27, -.3 + .1 * j) for j, v in enumerate(vs)]; mus(b, 'caja', 60, tt, q, .05, .35)
                mus(b, 'huevo', 60, tt + (.5 + .09) * q, q, .22, .4)
            mus(b, 'pad', vs[0], t0 + 4 * c * q, min(4 * q, t1 - t0 - 4 * c * q), .10, -.2); mus(b, 'pad', vs[2], t0 + 4 * c * q, min(4 * q, t1 - t0 - 4 * c * q), .08, .2)
    elif modo == 'curioso':        # misma casa, con menos notas: algo no encaja
        nb, q = compases(t0, t1, 100); pat = [0, 2, 1, 2]
        for c in range(int(np.ceil(nb / 4))):
            r, vs = AC[['Em', 'C', 'Am', 'D'][c % 4]]
            for k in range(8):
                if 4 * c + k / 2 < nb: mus(b, 'marimba', vs[pat[k % 4]] - (0 if k % 4 else 12), t0 + (4 * c + k / 2) * q, q, .30 if k % 2 else .42, -.2 + .1 * (k % 4))
            mus(b, 'bajo', r - (12 if r > 47 else 0), t0 + 4 * c * q, q, .5)
            for x, m, d in ([(0, 79, 1), (2.5, 78, .5)], [(1, 76, 1), (3, 74, .5)], [(0, 72, 1), (2.5, 76, .5)], [(1, 78, 1), (3, 81, .5)])[c % 4]:
                if 4 * c + x < nb: mus(b, 'celesta', m, t0 + (4 * c + x) * q, q, .34, .25)
            mus(b, 'pad', vs[1], t0 + 4 * c * q, min(4 * q, t1 - t0 - 4 * c * q), .16)
    elif modo == 'frío':           # casi nada: una quinta hueca y una gota de celesta
        x = 0
        while x < L - .3: d = min(5.0, L - x); mus(b, 'pad', 52, t0 + x, d, .5, -.2); mus(b, 'pad', 59, t0 + x, d, .35, .2); mus(b, 'celesta', (76, 79, 78)[int(x / 5) % 3], t0 + x + 1.2, 1, .12, .2) if d > 2 else None; x += 5.0
    elif modo == 'recuerdo':       # el tema de siempre, lento y al piano
        nb, q = compases(t0, t1, 84); forma = [('C', 76, 79, 72), ('Gb', 74, 79, 71), ('Am', 72, 76, 69), ('D', 74, 78, 69), ('Em', 79, 76, 71), ('C', 76, 72, 67), ('Cm', 75, 72, 67), ('G', 74, 71, 67)]
        for c in range(int(np.ceil(nb / 4))):
            ac, *m = forma[c % 8]; r, vs = AC[ac]; tt = t0 + 4 * c * q
            for k, v in enumerate([r, vs[0], vs[1], vs[2], vs[1], vs[2], vs[0] + 12, vs[2]]):
                if 4 * c + k / 2 < nb: mus(b, 'tecla', v, tt + k * q / 2, q, .30 if k else .42, -.25 + .05 * k)
            for x, v in zip((0, 1.5, 2.5), m):
                if 4 * c + x < nb: mus(b, 'tecla', v, tt + x * q, 1.2 * q, .5, .15); mus(b, 'celesta', v + 12, tt + x * q, q, .10, .3)
            for j, v in enumerate(vs[:2]): mus(b, 'pad', v, tt, min(4 * q, t1 - tt), .16, (-.3, .3)[j])
    elif modo == 'expectante':     # ostinato que crece y se queda sin resolver
        nb, q = compases(t0, t1, 104)
        for k in range(nb * 2):
            u = k / (nb * 2); ac = 'Dsus' if (k // 8) % 2 == 0 else 'D'; r, vs = AC[ac]; g = .22 + .38 * u
            mus(b, 'pizz', (vs + [vs[1]])[k % 4] + (12 if u > .6 and k % 4 == 2 else 0), t0 + k * q / 2, q, g, (-.25, .1, .25, 0)[k % 4])
            if k % 4 == 0: mus(b, 'bajo', 38, t0 + k * q / 2, q, .35 + .3 * u); mus(b, 'marimba', 74 + (k // 4) % 3 * (2 if u < .7 else 4), t0 + k * q / 2, q, .2 + .3 * u, .2)
        for x in np.arange(0, L, 4 * q): d = min(4 * q, L - x); mus(b, 'pad', 57, t0 + x, d, .14, -.2); mus(b, 'pad', 62, t0 + x, d, .14, .2)
    i, j = int(t0 * SR), int(t1 * SR); g = np.zeros(b.shape[1]); g[max(0, i):j] = 1; f = int(.18 * SR); g[j:j + f] = np.linspace(1, 0, f)[:max(0, len(g) - j)] ** 2; return (b * g)[:, :N]

# ---------------------------------------------------------------- medida de sonoridad (BS.1770) y limitador de pico real
def pondera(x):
    x = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x); return lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], x)
def lufs(x, trozos=None):
    e = pondera(x) ** 2; e = e.sum(0) if e.ndim > 1 else 2 * e; c = np.concatenate([[0], np.cumsum(e)]); w, h = int(.4 * SR), int(.1 * SR)
    a = np.arange(0, max(1, len(e) - w), h); z = (c[np.minimum(a + w, len(e))] - c[a]) / w
    if trozos is not None: z = z[[trozos[min(len(trozos) - 1, k + w // 2)] for k in a]]
    z = z[z > 1e-7]
    if not len(z): return -120.0
    r = z[z > z.mean() * .1]; return -.691 + 10 * np.log10(r.mean())
def pico4(x): return np.max([np.abs(resample_poly(c, 4, 1))[:4 * x.shape[1]].reshape(-1, 4).max(1) for c in x], 0)
def limita(x, techo_db, pico=None):
    t = db(techo_db) if np.isscalar(techo_db) else db(techo_db); p = pico4(x) if pico is None else pico; g = np.minimum(1, t / np.maximum(p, 1e-9)); w = int(.004 * SR) | 1
    g = minimum_filter1d(g, 2 * w + 1); s = uniform_filter1d(g, w); rel = int(.05 * SR); s = np.minimum(s, uniform_filter1d(minimum_filter1d(s, rel), rel)); return x * s

# ---------------------------------------------------------------- música: una sección por tramo de la historia
ini = lambda i, d=None: PL[i][0] if i in PL else d
SEC = [('juguetón', 0.0, (nada['ini'] - .45) if nada else ini('no1', DUR)), ('curioso', ini('ra3'), ini('ac1')), ('frío', ini('ac1'), ini('fl2')), ('recuerdo', ini('fl2'), ini('pl2')),
       ('expectante', ini('pl2'), pz['ini'] - .42 if pz else ini('zu1')), ('alegre', ini('za2') + .54 if 'za2' in PL else None, ini('fi1'))]
NIVEL = {'juguetón': 0, 'curioso': -1, 'frío': -11, 'recuerdo': -1.5, 'expectante': -.5, 'alegre': 1}
M = np.zeros((2, N))
for modo, a, b in SEC:
    if a is None or b is None or b - a < .5: print('AVISO: sección sin sitio', modo); continue
    x = toca(modo, a, b); i, j = int(a * SR), int(b * SR); M += x * db(-29.6 + NIVEL[modo] - lufs(x[:, i:j]))
def sala(d, corte, seed):          # reverberación corta: ruido que se apaga, distinto en cada lado
    r = np.random.default_rng(seed); t = T_(d); y = np.stack([filtra(r.standard_normal(len(t)), 220, corte, 1) * np.exp(-t * 6.9 / d) for _ in 'LR']); y[:, :int(.011 * SR)] = 0; return y / np.sqrt((y ** 2).sum(1, keepdims=True))
moja = lambda x, ir, g: x + g * np.stack([fftconvolve(x[c], ir[c])[:x.shape[1]] for c in (0, 1)])
M = np.stack([filtra(c, 48) for c in moja(M, sala(1.1, 3800, 1), .22)])   # sin retumbo por debajo del bajo

# ---------------------------------------------------------------- voz
VP = db(TECHO - .3)                # pico de referencia de la voz
hay = VOZ != '-'
if hay:
    crudo = subprocess.run(['ffmpeg', '-v', 'error', '-i', VOZ, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], stdout=subprocess.PIPE, check=True).stdout; v = np.frombuffer(crudo, np.float32).reshape(-1, 2).T.astype(float)
    if abs(v.shape[1] / SR - DUR) > .15: print(f'AVISO: la voz dura {v.shape[1] / SR:.2f} s y los tiempos dicen {DUR:.2f} s')
    V = np.zeros((2, N)); n = min(N, v.shape[1]); V[:, :n] = v[:, :n]
    for _ in range(3): V *= db(LUFS - .15 - lufs(V)); V = limita(V, TECHO - .3)
    VP = np.abs(V).max(); e = np.sqrt(np.maximum(0, uniform_filter1d((V ** 2).mean(0), int(.03 * SR)))); habla = np.clip(e / (VP * .10), 0, 1)
else:
    V = np.zeros((2, N)); habla = np.zeros(N)
    for p in PAL: habla[int(p['ini'] * SR):int(p['fin'] * SR)] = 1
habla = maximum_filter1d(habla, int(.22 * SR)); habla = np.clip(uniform_filter1d(uniform_filter1d(habla, int(.12 * SR)), int(.12 * SR)), 0, 1)

# ---------------------------------------------------------------- efectos y ambiente de pueblo
FX = np.zeros((2, N)); AMB = np.zeros((2, N)); TOPE = np.full(N, 8.6)
def pon(buf, x, t, g, pan):
    i = int(t * SR); x = x[:max(0, buf.shape[1] - i)]; buf[0, i:i + len(x)] += x * g * (1 - .75 * max(0, pan)); buf[1, i:i + len(x)] += x * g * (1 - .75 * max(0, -pan))
EV.sort(key=lambda e: e['t'])
for e in EV:
    x = e.pop('x'); x = x / (np.abs(x).max() + 1e-12); i = int(e['t'] * SR); pon(FX, x, e['t'], VP * db(-e['db']), e['pan'])
    if e['remate']: TOPE[max(0, i - 200):i + int(.35 * SR)] = 5.4
FX = moja(FX, sala(.55, 5200, 2), .16)
DIA = 'g1 g2 ma1 xe1 xe2 bo1 bo2 es1 es2 pi1 pi2 pi3 ni1 ni2 ni3 se1 al1 al2 al3 al4 hi1 hi2 ci3 ci4 re3 re3b pl1 pl2 pl3 pl4 ab1 ab2 za1 za2 bi1 pp1 ep1'.split(); mapa = np.zeros(N)
for p in DIA:
    if p in PL: mapa[int(PL[p][0] * SR):int(PL[p][1] * SR)] = 1
mapa = uniform_filter1d(mapa, int(.12 * SR)); br = np.stack([filtra(ruido(N), 250, 1300, 1), filtra(ruido(N), 250, 1300, 1)]); AMB += br / np.abs(br).max() * VP * db(-31)
t = 1.3
while t < DUR - 1: x = pajaro(); pon(AMB, x / np.abs(x).max(), t, VP * db(-rng.uniform(25, 29)), rng.uniform(-.7, .7)); t += rng.uniform(1.6, 3.6)
AMB = moja(AMB * mapa, sala(.9, 3000, 3), .3)

# ---------------------------------------------------------------- mezcla
G = puerta(N); M *= G * db(-3.5 * habla); AMB *= G * db(-3 * habla)
if 'fi1' in PL: M *= np.interp(np.arange(N) / SR, [PL['fi1'][0], PL['fi1'][0] + .12], [1, 0])   # la música se corta en el último plano
fuerte = np.zeros(N)
for e in EV:
    if e['remate']: fuerte[int(e['t'] * SR):int((e['t'] + .4) * SR)] = 1
FX *= G * db(-2.5 * habla * (1 - uniform_filter1d(fuerte, 960))); FX = limita(FX, 20 * np.log10(VP) - minimum_filter1d(TOPE, 480))
FONDO = M + FX + AMB; f = int(.35 * SR); FONDO[:, -f:] *= np.linspace(1, 0, f)
Y = V + FONDO
if hay:
    for _ in range(4): Y *= db(LUFS - lufs(Y)); Y = limita(Y, TECHO)
else: Y = limita(Y, TECHO)
def guarda(ruta, x): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', ruta], input=x.T.astype(np.float32).tobytes(), check=True)
guarda(SALIDA, Y)
P = os.environ.get('SONIDO_PISTAS')
if P:
    os.makedirs(P, exist_ok=True)
    for n, x in (('voz', V), ('musica', M), ('efectos', FX), ('ambiente', AMB), ('fondo', FONDO)): guarda(f'{P}/{n}.wav', x)
    json.dump(dict(eventos=EV, mudos=MUDO, secciones=SEC), open(f'{P}/eventos.json', 'w'), ensure_ascii=False, indent=0)
for e in EV: print(f"{e['t']:7.2f}  {e['plano']:5} s={e['s']:<5.2f} {e['n']}")
print('secciones:', '; '.join(f'{m} {a:.2f}-{b:.2f}' for m, a, b in SEC if a is not None and b is not None)); print('casi silencio:', '; '.join(f'{n} {a:.2f}-{b:.2f}' for n, a, b in MUDO))
print(f'{SALIDA}: {DUR:.2f} s, {lufs(Y):.1f} LUFS, pico real {20 * np.log10(pico4(Y).max()):.2f} dBTP, {len(EV)} efectos')
