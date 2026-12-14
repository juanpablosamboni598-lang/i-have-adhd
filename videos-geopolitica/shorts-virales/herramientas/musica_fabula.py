"""Música propia (sin derechos) tipo fantasía orquestal / suspenso medieval, como pide la referencia a01:
cuerdas en staccato, timbal suave y flauta, ~112 BPM. Tensa y contenida al principio, sube en la explicación y resuelve
triunfal al final. Uso: python3 musica_fabula.py DUR SALIDA.wav T_SUBE T_TRIUNFO"""
import sys, numpy as np, soundfile as sf
SR = 44100
dur, out, t_sube, t_triunfo = float(sys.argv[1]), sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
N = int(SR * dur); mix = np.zeros((N, 2))
bpm = 112; beat = 60 / bpm; sem = beat / 2
rng = np.random.default_rng(7)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def env(n, a=0.005, r=0.12):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / r)
def saw(f, n):
    t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 9))
    return s * 0.5
def add(sig, t0, pan=0.0, g=1.0):
    i = int(t0 * SR)
    if i >= N: return
    sig = sig[: N - i] * g
    mix[i:i + len(sig), 0] += sig * (1 - pan) / 2 * 2 ** 0.5
    mix[i:i + len(sig), 1] += sig * (1 + pan) / 2 * 2 ** 0.5
def intensidad(t):
    if t >= t_triunfo: return 1.0
    if t >= t_sube: return 0.75
    return 0.5
# progresión menor: Dm - Bb - C - A (A = dominante con sensible)
prog_m = [[50, 57, 62, 65], [46, 53, 58, 62], [48, 55, 60, 64], [45, 52, 57, 61]]
prog_M = [[50, 57, 62, 66], [55, 59, 62, 67], [57, 61, 64, 69], [50, 57, 62, 66]]   # D - G - A - D (triunfo)
t = 0.0; k = 0
while t < dur:
    bar = int(t // (beat * 4)); acorde = (prog_M if t >= t_triunfo else prog_m)[bar % 4]
    I = intensidad(t)
    # cuerdas staccato en semicorcheas (ostinato)
    nota = acorde[[0, 2, 1, 2, 3, 2, 1, 2][k % 8]] + 12
    n = int(SR * sem * 0.9)
    add(saw(hz(nota), n) * env(n, 0.003, 0.07), t, pan=-0.3, g=0.10 * I)
    # contrabajo en cada negra
    if k % 2 == 0:
        n = int(SR * beat)
        add(saw(hz(acorde[0] - 12), n) * env(n, 0.01, 0.25), t, g=0.13 * I)
    # timbal: tiempo 1 y 3 (más fuerte cuando sube)
    if k % 4 == 0:
        n = int(SR * 0.6); tt = np.arange(n) / SR
        tim = np.sin(2 * np.pi * (hz(acorde[0] - 12) * (1 + 0.3 * np.exp(-tt * 30))) * tt) * np.exp(-tt * 6)
        tim += rng.normal(0, 1, n) * np.exp(-tt * 60) * 0.3
        add(tim, t, g=(0.10 if t < t_sube else 0.22) * (1 if k % 8 == 0 else 0.6))
    # flauta: frase lenta cada 2 compases
    if k % 16 == 0 and t >= 4:
        for j, nn in enumerate([acorde[3] + 12, acorde[2] + 12, acorde[3] + 12 + (2 if t >= t_triunfo else 0)]):
            n = int(SR * beat * 1.8); tt = np.arange(n) / SR
            fl = np.sin(2 * np.pi * hz(nn) * tt * (1 + 0.004 * np.sin(2 * np.pi * 5 * tt))) * np.minimum(1, tt / 0.08) * np.exp(-tt / 0.9)
            add(fl, t + j * beat * 1.3, pan=0.35, g=0.06 * I)
    # acorde de cuerdas largas en el triunfo
    if t >= t_triunfo and k % 8 == 0:
        n = int(SR * beat * 4)
        for nn in acorde:
            add(saw(hz(nn + 12), n) * np.minimum(1, np.arange(n) / SR / 0.15) * np.exp(-np.arange(n) / SR / 1.6), t, g=0.05)
    t += sem; k += 1
# fade out y normalizar
fo = int(SR * 1.2); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix /= np.max(np.abs(mix)) + 1e-9; mix *= 0.85
sf.write(out, mix.astype(np.float32), SR)
print('musica', dur, 's')
