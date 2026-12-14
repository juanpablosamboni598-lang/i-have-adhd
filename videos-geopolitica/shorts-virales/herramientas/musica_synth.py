"""Música propia, sin licencias de terceros: synthwave de suspenso tipo arcade (132 BPM, La menor), bajo arpegiado en semicorcheas,
bombo en negras, hi-hats, pad de tensión. Uso: python3 musica_synth.py DUR OUT [t_drop] [t_break] [t_final]"""
import sys, numpy as np, soundfile as sf
DUR = float(sys.argv[1]); OUT = sys.argv[2]
T_DROP = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0; T_BRK = float(sys.argv[4]) if len(sys.argv) > 4 else DUR * 0.75; T_FIN = float(sys.argv[5]) if len(sys.argv) > 5 else DUR - 6
SR, BPM = 44100, 132; B = 60 / BPM; N = int((DUR + 1) * SR); out = np.zeros((N, 2), np.float32)
rng = np.random.default_rng(7)
def lp(x, a):  # paso bajo de un polo
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x): acc += a * (v - acc); y[i] = acc
    return y
def env(n, at, rel):
    e = np.ones(n); a = max(1, int(at * SR)); e[:a] = np.linspace(0, 1, a); r = np.exp(-np.arange(n) / (rel * SR)); return e * r
def add(sig, t, pan=0.0, g=1.0):
    i = int(t * SR); j = min(N, i + len(sig)); s = sig[: j - i] * g
    out[i:j, 0] += s * (1 - max(0, pan)); out[i:j, 1] += s * (1 + min(0, pan))
f = lambda m: 440 * 2 ** ((m - 69) / 12)
prog = [(45, [57, 60, 64]), (41, [57, 60, 65]), (43, [55, 59, 62]), (40, [56, 59, 64])]  # Am F G E
def nivel(t):  # energía por secciones
    if t < T_DROP: return 0.55
    if T_BRK <= t < T_FIN: return 0.6
    return 1.0
t = 0.0; paso = 0
while t < DUR:
    bar = int(t / (4 * B)) % 4; root, ch = prog[bar]; lv = nivel(t)
    # bajo arpegiado (semicorcheas)
    notas = [root, root + 12, root + 7, root + 12]; m = notas[paso % 4]
    n = int(B / 4 * SR * 0.95); tt = np.arange(n) / SR; fr = f(m)
    saw = 2 * ((tt * fr) % 1) - 1; saw += 0.5 * (2 * ((tt * fr * 1.007) % 1) - 1)
    add(lp(saw * env(n, 0.003, 0.09), 0.08 + 0.06 * lv) * 0.22, t, 0.0)
    if paso % 4 == 0:  # bombo
        n = int(0.35 * SR); tt = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(50 + 110 * np.exp(-tt * 28)) / SR
        if t >= T_DROP * 0.6: add(np.sin(ph) * np.exp(-tt * 9) * 0.55 * lv, t)
    if paso % 4 == 2 and t >= T_DROP:  # hat abierto a contratiempo
        n = int(0.09 * SR); add(np.diff(rng.standard_normal(n + 1)) * np.exp(-np.arange(n) / SR * 40) * 0.05 * lv, t, 0.3)
    if paso % 2 == 1 and t >= T_DROP and lv > 0.9:  # hat cerrado
        n = int(0.03 * SR); add(np.diff(rng.standard_normal(n + 1)) * np.exp(-np.arange(n) / SR * 120) * 0.035, t, -0.3)
    if paso % 8 == 4 and t >= T_DROP and lv > 0.9:  # palmada/snare
        n = int(0.2 * SR); tt = np.arange(n) / SR; add((rng.standard_normal(n) * 0.6 + np.sin(2 * np.pi * 190 * tt) * 0.4) * np.exp(-tt * 18) * 0.12, t)
    if paso % 16 == 0:  # pad de tensión (acorde de 4 tiempos)
        n = int(4 * B * SR); tt = np.arange(n) / SR; pad = sum(np.sin(2 * np.pi * f(k - 12) * tt + np.sin(2 * np.pi * 5 * tt) * 0.4) + 0.3 * np.sin(2 * np.pi * f(k) * 1.003 * tt) for k in ch)
        e = np.minimum(1, tt / 0.6) * np.minimum(1, (4 * B - tt) / 0.5); add(pad * e * 0.045 * (0.7 + 0.3 * lv), t, 0.15 * (-1) ** bar)
    if t >= T_DROP and lv > 0.9 and paso % 2 == 0:  # arpegio agudo de suspenso
        k = ch[(paso // 2) % 3] + 12; n = int(B / 2 * SR * 0.6); tt = np.arange(n) / SR
        add(np.sign(np.sin(2 * np.pi * f(k) * tt)) * env(n, 0.002, 0.06) * 0.025, t, 0.4 * np.sin(paso))
    paso += 1; t += B / 4
# subida final (riser) y golpe al inicio
n = int(2.5 * SR); tt = np.arange(n) / SR; ris = rng.standard_normal(n) * (tt / 2.5) ** 2 * 0.08; add(lp(ris, 0.3), max(0, T_FIN - 2.5))
fade = np.ones(N); fo = int(1.2 * SR); fade[int(DUR * SR) - fo:int(DUR * SR)] = np.linspace(1, 0, fo); fade[int(DUR * SR):] = 0
out *= fade[:, None]; out /= np.max(np.abs(out)) + 1e-9; out *= 0.8
sf.write(OUT, out[: int(DUR * SR)], SR); print('ok', OUT)
