"""Cama de ambiente por escena (sintetizada, sin derechos de terceros) + golpe de entrada para el gancho.
Uso: ambiente36.py <carpeta>. Lee escenas.json[*].amb (cuarto | colegio | noche | lluvia | tormenta | viento | ciudad | silencio)
y timeline.json. Escribe <carpeta>/amb.wav (estéreo 44.1 kHz). Fundidos de 0,6 s entre escenas.
Si escenas.json[0].gancho es true, agrega un golpe grave (boom) en 0,0 s y un 'riser' corto que termina en el corte a la escena 1."""
import json, os, sys, wave
import numpy as np

SR = 44100
rng = np.random.default_rng(11)


def pink(n):
    w = rng.standard_normal(n); f = np.fft.rfft(w); k = np.arange(len(f)); k[0] = 1
    return np.fft.irfft(f / np.sqrt(k), n)


def lp(x, a):  # paso bajo de un polo (a cerca de 1 = más grave)
    y = np.empty_like(x); acc = 0.0
    for i in range(0, len(x), 4096):
        seg = x[i:i + 4096]; out = np.empty_like(seg)
        for j, v in enumerate(seg):
            acc = a * acc + (1 - a) * v; out[j] = acc
        y[i:i + 4096] = out
    return y


def lpf(x, fc):  # paso bajo por FFT (rápido)
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); f[fr > fc] *= np.exp(-((fr[fr > fc] - fc) / (fc * 0.5)) ** 2)
    return np.fft.irfft(f, len(x))


def bpf(x, lo, hi):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); f[(fr < lo) | (fr > hi)] = 0
    return np.fft.irfft(f, len(x))


def norm(x, peak):
    m = np.abs(x).max() or 1; return x / m * peak


def cama(kind, d):
    n = int(SR * d); t = np.arange(n) / SR
    if kind == 'silencio' or n == 0:
        return np.zeros(n)
    if kind == 'cuarto':  # tono de habitación: zumbido grave muy suave
        return norm(lpf(pink(n), 220), 0.05)
    if kind == 'colegio':  # sala grande: aire + murmullo lejano
        mur = bpf(pink(n), 250, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.13 * t) ** 2)
        return norm(lpf(pink(n), 300), 0.04) + norm(mur, 0.035)
    if kind == 'noche':  # grillos + aire frío
        base = norm(lpf(pink(n), 260), 0.035)
        cr = np.zeros(n)
        for c0 in range(6):
            f0 = 4200 + 300 * c0; per = 0.55 + 0.17 * c0; ph = rng.uniform(0, per)
            gate = ((t + ph) % per) < 0.12
            trem = (np.sin(2 * np.pi * 38 * t) > 0)
            cr += np.sin(2 * np.pi * f0 * t) * gate * trem * (0.3 + 0.7 * rng.uniform())
        return base + norm(cr, 0.02)
    if kind in ('lluvia', 'tormenta'):
        r = norm(bpf(pink(n), 800, 9000), 0.09) + norm(lpf(pink(n), 400), 0.05)
        drops = np.zeros(n)
        for p in rng.integers(0, max(1, n - 400), int(d * 25)):
            drops[p:p + 300] += np.exp(-np.arange(300) / 40) * rng.uniform(0.2, 1)
        r += norm(bpf(drops, 1500, 7000), 0.04)
        if kind == 'tormenta':
            for at in np.arange(rng.uniform(2, 5), d - 2, rng.uniform(7, 11)):
                p = int(at * SR); m = min(n - p, int(SR * 2.5)); env = np.exp(-np.arange(m) / (SR * 0.7))
                r[p:p + m] += norm(lpf(pink(m), 120), 0.22) * env
        return r
    if kind == 'viento':
        v = bpf(pink(n), 200, 1400) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.09 * t + 1) ** 2)
        return norm(v, 0.07)
    if kind == 'ciudad':
        c = norm(lpf(pink(n), 500), 0.05)
        for at in np.arange(rng.uniform(1, 4), d - 1.5, rng.uniform(5, 9)):  # autos que pasan
            p = int(at * SR); m = min(n - p, int(SR * 2.4)); e = np.sin(np.linspace(0, np.pi, m)) ** 2
            c[p:p + m] += norm(bpf(pink(m), 120, 900), 0.06) * e
        return c
    return norm(lpf(pink(n), 250), 0.04)


def boom():
    m = int(SR * 1.6); t = np.arange(m) / SR
    sub = np.sin(2 * np.pi * (55 * np.exp(-t * 2.2) + 32) * t) * np.exp(-t * 2.6)
    hit = lpf(rng.standard_normal(m), 1800) * np.exp(-t * 18)
    return norm(sub, 0.75) + norm(hit, 0.35)


def riser(d=1.3):
    m = int(SR * d); t = np.arange(m) / SR; u = t / d
    x = bpf(pink(m), 600, 9000) * u ** 2.2
    tone = np.sin(2 * np.pi * (200 + 900 * u ** 2) * t) * u ** 3
    return norm(x, 0.22) + norm(tone, 0.06)


def main():
    folder = sys.argv[1]
    esc = json.load(open(os.path.join(folder, 'escenas.json'))); tl = json.load(open(os.path.join(folder, 'timeline.json')))
    total = tl['total']; out = np.zeros(int(SR * (total + 2)))
    for sc, s in zip(esc, tl['scenes']):
        a, d = s['start'], s['dur']; x = cama(sc.get('amb', 'cuarto'), d + 0.6)
        f = int(SR * 0.6); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
        p = int(SR * a); out[p:p + len(x)] += x[:len(out) - p]
    if esc and esc[0].get('gancho'):
        b = boom(); out[:len(b)] += b
        if len(tl['scenes']) > 1:
            r = riser(); end = int(SR * tl['scenes'][1]['start']); st = max(0, end - len(r)); out[st:end] += r[:end - st]
    out = out[:int(round(SR * total))]; out = np.clip(out, -1, 1)
    st = (np.stack([out, out], 1) * 32767).astype(np.int16)
    with wave.open(os.path.join(folder, 'amb.wav'), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
    print(f'ambiente ok {total:.1f} s')


if __name__ == '__main__':
    main()
