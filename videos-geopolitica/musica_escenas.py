"""Música por escena (sin derechos de autor, generada con numpy). Cada escena de escenas.json puede llevar p.mus con un ambiente:
tension · comedia · magia · epico · triste · romance · fiesta · suave. Sin p.mus se usa 'suave'. Los cambios de ambiente se funden en 1,5 s.
Uso: musica_escenas.py <carpeta> <salida.wav> [transposicion]"""
import json, sys, wave
import numpy as np
SR = 44100
carpeta, out = sys.argv[1], sys.argv[2]
SHIFT = int(sys.argv[3]) if len(sys.argv) > 3 else 0
esc = json.load(open(f'{carpeta}/escenas.json')); tl = json.load(open(f'{carpeta}/timeline.json'))
total = float(tl['total']); N = int(SR * total)

def hz(m): return 440 * 2 ** ((m + SHIFT - 69) / 12)
# ambiente: bpm, acordes (notas MIDI), bajo, timbre, batería (0-3), brillo arpegio (0-1), volumen relativo
P = {
 'tension': dict(bpm=100, ch=[[57, 60, 64], [57, 60, 63], [53, 57, 60], [52, 56, 59]], tim='pad', dr=2, arp=0.3, vol=0.9),
 'comedia': dict(bpm=124, ch=[[60, 64, 67], [65, 69, 72], [62, 65, 69], [67, 71, 74]], tim='pluck', dr=2, arp=1.0, vol=0.8),
 'magia':   dict(bpm=84,  ch=[[60, 64, 67, 71], [57, 60, 64, 67], [65, 69, 72, 76], [67, 71, 74, 77]], tim='bell', dr=0, arp=1.0, vol=0.75),
 'epico':   dict(bpm=112, ch=[[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]], tim='saw', dr=3, arp=0.6, vol=1.0),
 'triste':  dict(bpm=70,  ch=[[57, 60, 64], [53, 57, 60], [50, 53, 57], [52, 55, 59]], tim='pad', dr=0, arp=0.4, vol=0.7),
 'romance': dict(bpm=78,  ch=[[60, 64, 67, 71], [57, 60, 64, 67], [62, 65, 69, 72], [55, 59, 62, 65]], tim='epiano', dr=1, arp=0.7, vol=0.75),
 'fiesta':  dict(bpm=120, ch=[[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]], tim='saw', dr=3, arp=1.0, vol=0.95),
 'suave':   dict(bpm=90,  ch=[[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]], tim='epiano', dr=1, arp=0.5, vol=0.7),
}
rng = np.random.default_rng(7)

def env(n, a, r):
    e = np.ones(n); na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e

def tono(f, d, tim):
    n = int(d * SR); t = np.arange(n) / SR
    if tim == 'pad':
        y = sum(np.sin(2 * np.pi * f * k * t + k) / k ** 1.5 for k in (1, 2, 3)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.3 * t)); return y * env(n, 0.6, 0.6)
    if tim == 'pluck':
        return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 7)
    if tim == 'bell':
        return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 3)) * np.exp(-t * 2.2)
    if tim == 'saw':
        y = sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 7)); return y * 0.5 * env(n, 0.02, 0.15)
    y = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 4)) * np.exp(-t * 1.6)  # epiano
    return y

def bombo(n):
    t = np.arange(n) / SR; return np.sin(2 * np.pi * (50 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 9)
def caja(n):
    t = np.arange(n) / SR; return rng.uniform(-1, 1, n) * np.exp(-t * 18) * 0.6
def hat(n):
    t = np.arange(n) / SR; x = rng.uniform(-1, 1, n); x = np.diff(np.concatenate([[0], x])); return x * np.exp(-t * 60) * 0.3

def add(y, s, seg):
    e = min(len(y), s + len(seg))
    if e > s: y[s:e] += seg[:e - s]

def pista(p, dur):
    n = int(dur * SR) + SR; y = np.zeros(n); beat = 60 / p['bpm']; bar = beat * 4
    nbars = int(np.ceil(dur / bar)) + 1
    for b in range(nbars):
        c = p['ch'][b % len(p['ch'])]; s0 = int(b * bar * SR)
        if s0 >= n: break
        # acorde sostenido
        for m in c:
            seg = tono(hz(m), bar, 'pad' if p['tim'] in ('pad', 'saw') else p['tim']) * (0.18 if p['tim'] != 'pad' else 0.22)
            add(y, s0, seg)
        # bajo
        seg = tono(hz(c[0] - 12), bar * 0.95, 'pad') * 0.3; add(y, s0, seg)
        # arpegio
        if p['arp'] > 0:
            paso = beat / 2 if p['bpm'] < 100 else beat / 4 * 2
            for k in range(int(bar / paso)):
                if rng.random() > p['arp']: continue
                m = c[k % len(c)] + 12; s = s0 + int(k * paso * SR); seg = tono(hz(m), paso * 1.8, 'pluck' if p['tim'] == 'saw' else p['tim']) * 0.16
                add(y, s, seg)
        # batería
        if p['dr']:
            for k in range(4):
                s = s0 + int(k * beat * SR)
                if k in (0, 2) or p['dr'] == 3: seg = bombo(int(0.3 * SR)) * 0.5; add(y, s, seg)
                if p['dr'] >= 2 and k in (1, 3): seg = caja(int(0.2 * SR)) * 0.35; add(y, s, seg)
                if p['dr'] >= 2:
                    for h in range(2):
                        sh = s + int(h * beat / 2 * SR); seg = hat(int(0.04 * SR)) * 0.4; add(y, sh, seg)
    y = y[:int(dur * SR)]; return y / (np.max(np.abs(y)) + 1e-9) * p['vol']

mix = np.zeros(N); XF = int(1.5 * SR)
escenas = tl['scenes']
for i, sc in enumerate(escenas):
    mood = (esc[i].get('p') or {}).get('mus') or 'suave'
    a = int(sc['start'] * SR); b = int((escenas[i + 1]['start'] if i + 1 < len(escenas) else total) * SR)
    a0 = max(0, a - XF // 2); b1 = min(N, b + XF // 2); seg = pista(P.get(mood, P['suave']), (b1 - a0) / SR)[:b1 - a0]
    w = np.ones(len(seg)); k = min(XF, len(seg) // 2)
    if i > 0: w[:k] = np.linspace(0, 1, k)
    if i + 1 < len(escenas): w[-k:] *= np.linspace(1, 0, k)
    mix[a0:a0 + len(seg)] += seg * w
mix = np.convolve(mix, np.ones(3) / 3, mode='same')
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.8
L = mix; R = np.roll(mix, int(0.012 * SR)) * 0.95
st = (np.stack([L, R], 1) * 32767).astype(np.int16)
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print('música por escenas:', [((e.get('p') or {}).get('mus') or 'suave') for e in esc])
