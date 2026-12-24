#!/usr/bin/env python3
"""Mezcla de audio del motor: voz + música (por tramos, con ducking) + efectos → wav a −14 LUFS.

cfg = {"dur": 60.4,
       "voz": {"file": "voz.mp3", "gain": 1.0},
       "musica": {"file": "beat.mp3", "vol": 0.2, "segs": [[t0, t1, desde_en_pista]], "fade": 0.04, "duck": 0.55,
                  "sube": [[t0, t1, veces]]},
       "sfx": [["whoosh.wav" | "boom" | "riser", t, ganancia], ...]}
"""
import json, subprocess, sys
import numpy as np

SR = 44100


def cargar(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def sintetico(nombre, dur=None):
    if nombre == 'boom':                                         # golpe grave: barrido 55→36 Hz
        n = int(SR * 1.6); t = np.arange(n) / SR; f = 19 * np.exp(-t * 2.5) + 36
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6)
    elif nombre == 'riser':                                      # subida de ruido filtrado (1.2 s) que corta seco
        n = int(SR * (dur or 1.2)); t = np.arange(n) / n
        noise = np.random.default_rng(3).standard_normal(n)
        k = np.exp(-np.linspace(4, 0.3, n))                      # filtro que se abre
        y = np.zeros(n); acc = 0.0
        for i in range(n): acc += k[i] * (noise[i] - acc); y[i] = acc
        x = y / (np.abs(y).max() + 1e-9) * t ** 2
    elif nombre == 'tick':
        n = int(SR * 0.05); t = np.arange(n) / SR; x = np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 90)
    else: raise ValueError(nombre)
    return np.stack([x, x], 1).astype(np.float32)


def envolvente(v, ataque=0.03, suelta=0.35):
    m = np.abs(v).mean(1); hop = 441; n = len(m) // hop
    r = np.sqrt((m[:n * hop].reshape(n, hop) ** 2).mean(1)); r /= (np.percentile(r, 95) + 1e-9)
    e = np.zeros(n); a = np.exp(-hop / (SR * ataque)); s = np.exp(-hop / (SR * suelta)); acc = 0
    for i in range(n): acc = (a if r[i] > acc else s) * acc + (1 - (a if r[i] > acc else s)) * r[i]; e[i] = acc
    return np.clip(np.repeat(e, hop)[:len(m)], 0, 1)


def mezclar(cfg, out):
    N = int(cfg['dur'] * SR); mix = np.zeros((N, 2), np.float32)
    v = cargar(cfg['voz']['file']) * cfg['voz'].get('gain', 1.0); v = v[:N]
    voz = np.zeros((N, 2), np.float32); voz[:len(v)] = v
    mu = cfg.get('musica')
    if mu:
        pista = cargar(mu['file']); musica = np.zeros((N, 2), np.float32); fd = int(mu.get('fade', 0.04) * SR)
        for t0, t1, desde in mu['segs']:
            a, b = int(t0 * SR), min(int(t1 * SR), N); s = int(desde * SR)
            seg = pista[s:s + (b - a)].copy()
            if len(seg) < b - a: seg = np.pad(seg, ((0, b - a - len(seg)), (0, 0)))
            ramp = np.ones(b - a, np.float32); ramp[:fd] = np.linspace(0, 1, fd); ramp[-fd:] = np.minimum(ramp[-fd:], np.linspace(1, 0, fd))
            musica[a:b] += seg * ramp[:, None]
        env = envolvente(voz); env = np.pad(env, (0, N - len(env)))            # la envolvente va por bloques: puede quedar corta
        g = mu['vol'] * (1 - mu.get('duck', 0.55) * env)
        for t0, t1, k in mu.get('sube', []):                     # huecos sin voz: la música sube k veces
            g *= 1 + (k - 1) * np.interp(np.arange(N) / SR, [t0, t0 + 0.12, t1 - 0.25, t1], [0, 1, 1, 0])
        musica *= g[:, None]
        mix += musica
    mix += voz
    cache = {}
    for nombre, t, g in cfg.get('sfx', []):
        if nombre not in cache: cache[nombre] = sintetico(nombre) if nombre in ('boom', 'riser', 'tick') else cargar(nombre)
        x = cache[nombre]; a = int(t * SR)
        if a >= N: continue
        if a < 0: x = x[-a:]; a = 0
        b = min(a + len(x), N); mix[a:b] += x[:b - a] * g
    mix.astype(np.float32).tofile(out + '.f32')
    m = subprocess.run(['ffmpeg', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', out + '.f32', '-af',
                        'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(m[m.rfind('{'):m.rfind('}') + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', out + '.f32', '-af', ln, '-ar', str(SR), out], check=True)
    import os; os.remove(out + '.f32')
    return out


if __name__ == '__main__':
    mezclar(json.load(open(sys.argv[1])), sys.argv[2]); print('OK', sys.argv[2])
