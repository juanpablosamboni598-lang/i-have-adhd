"""Música propia (sin derechos) para cuentos animados tipo cutout: caja de música + pizzicato + pad, con secciones
que siguen la historia (calma, viento/tensión, aventura, asombro, clímax, regreso, mañana, final).
Uso: python3 musica_cuento.py <dataXX.json> <salida.wav> '<json secciones>'
secciones: lista [[línea_inicio, 'modo'], ...] con modo en calma|tension|aventura|asombro|climax|regreso|manana|final."""
import sys, json, numpy as np, soundfile as sf
D = json.load(open(sys.argv[1])); L = D['lineas']; OUT = sys.argv[2]; SEC = json.loads(sys.argv[3])
SR = 44100; DUR = D['dur']; N = int(SR * DUR); mix = np.zeros((N, 2)); rng = np.random.default_rng(11)
BPM = 96; BEAT = 60 / BPM; BAR = 4 * BEAT
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(sig, t0, pan=0.0, g=1.0):
    i = int(t0 * SR)
    if i >= N or i < 0: return
    sig = sig[: N - i] * g
    mix[i:i + len(sig), 0] += sig * np.sqrt((1 - pan) / 2); mix[i:i + len(sig), 1] += sig * np.sqrt((1 + pan) / 2)
def campana(f, d=1.6):
    t = np.arange(int(d * SR)) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 3) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 7) + 0.15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 12)) * np.minimum(1, t / 0.002)
def pizz(f, d=0.7):   # Karplus-Strong
    n = int(d * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return out * np.minimum(1, np.arange(n) / 40)
def pad(notas, d):
    t = np.arange(int(d * SR)) / SR; s = np.zeros(len(t))
    for m in notas:
        for det in (-0.08, 0.08):
            f = hz(m) * 2 ** (det / 12); s += sum(np.sin(2 * np.pi * f * k * t) / k ** 1.6 for k in range(1, 5))
    y = np.zeros_like(s); a = 0.06; acc = 0
    for i in range(len(s)): acc += a * (s[i] - acc); y[i] = acc
    env = np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.6)
    return y * env / len(notas)
def bombo(g=1.0):
    t = np.arange(int(0.35 * SR)) / SR
    return np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-t * 30)) / SR) * np.exp(-t * 9) * g
def tom(f=110):
    t = np.arange(int(0.4 * SR)) / SR
    return np.sin(2 * np.pi * np.cumsum(f + f * np.exp(-t * 20)) / SR) * np.exp(-t * 8)
def shaker():
    t = np.arange(int(0.08 * SR)) / SR; n = rng.standard_normal(len(t)); n = np.diff(n, prepend=0)
    return n * np.exp(-t * 60) * 0.3
# acordes (MIDI, tónica en octava 3)
CH = {'C': [48, 52, 55], 'Am': [45, 48, 52], 'F': [41, 45, 48], 'G': [43, 47, 50], 'E': [40, 44, 47], 'Dm': [50, 53, 57], 'Em': [40, 43, 47]}
PROG = {'calma': ['C', 'Am', 'F', 'G'], 'tension': ['Am', 'E', 'Am', 'Dm'], 'aventura': ['Am', 'F', 'C', 'G'], 'asombro': ['F', 'G', 'Em', 'Am'],
        'climax': ['Am', 'F', 'G', 'E'], 'regreso': ['F', 'G', 'C', 'Am'], 'manana': ['C', 'F', 'G', 'C'], 'final': ['F', 'G', 'C', 'C']}
SECS = [(L[i]['ini'] - (0.25 if i == 0 else 0.0), m) for i, m in SEC] + [(DUR, None)]
SECS[0] = (0.0, SECS[0][1])
for (t0, modo), (t1, _) in zip(SECS[:-1], SECS[1:]):
    bar = 0; t = t0
    while t < t1 - 0.05:
        nombre = PROG[modo][bar % 4]; ch = CH[nombre]; dbar = min(BAR, t1 - t)
        add(pad([m + 12 for m in ch], dbar + 0.5), t, 0, 0.08 if modo != 'tension' else 0.11)
        # bajo pizzicato
        if modo in ('calma', 'regreso', 'final', 'manana', 'asombro'):
            for b in (0, 2):
                if b * BEAT < dbar: add(pizz(hz(ch[0] - 12)), t + b * BEAT, -0.2, 0.35)
        else:
            for b in range(8):
                if b * BEAT / 2 < dbar: add(pizz(hz(ch[0] - 12 + (7 if b % 4 == 2 else 0))), t + b * BEAT / 2, -0.2, 0.3 if modo == 'aventura' else 0.26)
        # caja de música / campanas: arpegio
        if modo in ('calma', 'asombro', 'regreso', 'manana', 'final'):
            pat = [0, 1, 2, 1, 2, 3, 2, 1] if modo != 'final' else [0, 2, 3, 2]
            paso = BEAT / 2 if modo != 'final' else BEAT
            for k, idx in enumerate(pat):
                tt = k * paso
                if tt < dbar:
                    m = (ch + [ch[0] + 12])[idx] + 24
                    add(campana(hz(m), 1.4), t + tt, 0.3 if k % 2 else -0.3, (0.16 if modo != 'asombro' else 0.2) * (1.0 if k % 4 == 0 else 0.75))
        if modo == 'tension':
            for k in range(16):   # trémolo bajo y nervioso
                if k * BEAT / 4 < dbar: add(campana(hz(ch[1] + 12), 0.25), t + k * BEAT / 4, 0.4, 0.05)
        if modo in ('aventura', 'climax'):
            for b in range(4):
                if b * BEAT < dbar: add(bombo(0.5 if modo == 'aventura' else 0.7), t + b * BEAT, 0, 1)
            for b in range(8):
                if b * BEAT / 2 < dbar: add(shaker(), t + b * BEAT / 2 + 0.01, 0.5, 0.6)
            if modo == 'climax':
                for k, f in enumerate([140, 120, 100, 85]):
                    add(tom(f), t + 3 * BEAT + k * BEAT / 4, -0.3 + 0.2 * k, 0.4)
            # melodía de aventura con campana
            mel = [ch[2] + 24, ch[1] + 24, ch[2] + 24, ch[0] + 36]
            for k, m in enumerate(mel):
                if k * BEAT < dbar: add(campana(hz(m), 0.8), t + k * BEAT, 0.2, 0.1)
        t += BAR; bar += 1
# reverb simple (eco multi-tap) y fade final
rev = np.zeros_like(mix)
for d, g in [(0.083, 0.25), (0.131, 0.2), (0.197, 0.16), (0.283, 0.12), (0.41, 0.08)]:
    s = int(d * SR); rev[s:, 0] += mix[:-s, 1] * g; rev[s:, 1] += mix[:-s, 0] * g
mix = mix + rev
f = int(2.5 * SR); mix[-f:] *= np.linspace(1, 0, f)[:, None]
mix /= np.max(np.abs(mix)) + 1e-9; mix *= 0.8
sf.write(OUT, mix.astype(np.float32), SR); print('ok', OUT, round(DUR, 1), 's')
