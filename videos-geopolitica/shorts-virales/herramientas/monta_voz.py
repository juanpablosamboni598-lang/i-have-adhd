"""Elige tomas y arma la voz del Short. Uso: monta_voz.py <carpeta> [--rapido] [id=toma ...]
Transcribe cada toma (guarda voz/oido.json para no repetir), escoge la que dice el texto completo, recorta silencios,
lleva el ritmo a ~248 palabras/min y escribe voz/voz.wav + voz/palabras.json (tiempos reales de cada palabra).
--rapido: solo transcribe lo nuevo y muestra el informe. id=toma fuerza una toma (ej. t95d023=icl)."""
import sys, os, json, glob, re, subprocess, unicodedata, difflib, numpy as np, soundfile as sf
F = sys.argv[1]; FZ = dict(a.split('=') for a in sys.argv[2:] if '=' in a); V = F + '/voz'; SR = 48000; WPM = float(os.environ.get('WPM', 248))
G = json.load(open(F + '/guion.json'))['lineas']; OF = V + '/oido.json'; O = json.load(open(OF)) if os.path.exists(OF) else {}
nor = lambda s: [w for w in (''.join(c for c in unicodedata.normalize('NFD', x.lower()) if c.isalnum()) for x in s.split()) if w]
def tomas(l): return {os.path.basename(p)[len(l['id']) + 1:-4]: p for p in sorted(glob.glob(f"{V}/{'cand' if l['q'] == 'n' else 'pers'}/{l['id']}_*.wav"))}
falta = [(l, n, p) for l in G for n, p in tomas(l).items() if f"{l['id']}_{n}" not in O]
if falta:
    from faster_whisper import WhisperModel
    m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=int(os.environ.get('HILOS', 3)))
    for l, n, p in falta:
        x16 = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); s, _ = m.transcribe(x16, language='es', word_timestamps=True, beam_size=3, condition_on_previous_text=False); ws = [(w.word.strip(), round(w.start, 3), round(w.end, 3), round(w.probability, 2)) for q in s for w in q.words]
        a, b = ' '.join(nor(l['t'])), ' '.join(nor(' '.join(w[0] for w in ws))); O[f"{l['id']}_{n}"] = dict(ws=ws, sim=round(difflib.SequenceMatcher(None, a.replace(' ', ''), b.replace(' ', '')).ratio(), 3), dur=round(sf.info(p).duration, 2)); json.dump(O, open(OF, 'w'), ensure_ascii=False)
def nota(l, n): o = O[f"{l['id']}_{n}"]; r = len(l['t'].split()) / o['dur'] * 60; return o['sim'] * 10 + np.mean([w[3] for w in o['ws']] or [0]) - max(0, 170 - r) / 60 - max(0, r - 290) / 60 + (0.12 if n == 'icl' else 0)
EL = {}
for l in G:
    T = tomas(l)
    if not T: print('FALTA', l['id'], l['q'], l['t']); continue
    n = FZ.get(l['id']) or max(T, key=lambda k: nota(l, k)); EL[l['id']] = n; o = O[f"{l['id']}_{n}"]
    if o['sim'] < 0.97 or '--rapido' in sys.argv: print(l['id'], l['q'], n, o['sim'], f"{len(l['t'].split()) / o['dur'] * 60:.0f}ppm", '|', l['t'], '|', ' '.join(w[0] for w in o['ws']) if o['sim'] < 0.97 else 'ok')
if '--rapido' in sys.argv or len(EL) < len(G): sys.exit()
def lee(p, extra=''):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', 'highpass=f=70' + extra, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(r, np.float32).copy()
def limpia(a):  # bordes fuera y silencios internos a 0,20 s
    h = SR // 100; e = np.sqrt(np.convolve(a ** 2, np.ones(h) / h, 'same')); u = max(0.006, 0.035 * np.percentile(e, 95)); on = np.where(e > u)[0]; a0, a1 = max(0, on[0] - int(.02 * SR)), min(len(a), on[-1] + int(.07 * SR)); on = e[a0:a1] > u; a = a[a0:a1]; out = []; i = 0; quita = []
    while i < len(a):
        j = i
        while j < len(a) and on[j] == on[i]: j += 1
        if not on[i] and j - i > 0.24 * SR: k = i + int(.12 * SR); q = j - int(.08 * SR); x = a[i:k].copy(); x[-240:] *= np.linspace(1, 0, 240); y = a[q:j].copy(); y[:240] *= np.linspace(0, 1, 240); out += [x, y]; quita.append((k, q))
        else: out.append(a[i:j])
        i = j
    a = np.concatenate(out); a[:240] *= np.linspace(0, 1, 240); a[-960:] *= np.linspace(1, 0, 960); return a, a0, quita
P = {}; crudo = 0; pal = 0
for l in G:
    a, a0, qs = limpia(lee(tomas(l)[EL[l['id']]])); P[l['id']] = (a, a0, qs)
    if l['q'] == 'n': crudo += len(a) / SR; pal += len(l['t'].split())
obj = pal / WPM * 60 * 0.955; g = crudo / obj; print(f'narrador {crudo:.1f}s, {pal} palabras; ritmo x{g:.2f}'); t = 0.0; tr = []; L = []
for i, l in enumerate(G):
    a, a0, qs = P[l['id']]; n = len(l['t'].split()); d = len(a) / SR; r = n / d * 60
    f = float(np.clip(g * (WPM / g / r) ** 0.45, 0.95, 1.36)) if l['q'] == 'n' else float(np.clip(210 / r, 0.95, 1.12)) if 'triste' not in l['e'].lower() else float(np.clip(170 / r, 0.9, 1.05))
    tmp = f'{V}/_t.wav'; sf.write(tmp, a, SR); b = lee(tmp, f',atempo={f:.4f}' + (',equalizer=f=260:t=q:w=1:g=-4,highshelf=f=2600:g=6' if l['q'] == 'papa' else '')); e = np.abs(b) > 0.02; b *= 10 ** (-19 / 20) / (np.sqrt(np.mean(b[e] ** 2)) + 1e-9); b = np.tanh(b * 1.15) / 1.15
    ps = O[f"{l['id']}_{EL[l['id']]}"]['ws']
    def mp(s): x = s * SR; return max(0, (x - a0 - sum(max(0, min(x - a0, q) - k) for k, q in qs))) / SR / f
    A = [''.join(nor(w)) for w in l['t'].split()]; B = [''.join(nor(w[0])) for w in ps]; W = [None] * n
    for x, y, z in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for k in range(z): W[x + k] = [mp(ps[y + k][1]), mp(ps[y + k][2])]
    D = len(b) / SR; k = 0
    while k < n:
        if W[k]: k += 1; continue
        j = k
        while j < n and not W[j]: j += 1
        u0 = W[k - 1][1] if k else 0; u1 = W[j][0] if j < n else D; c = [len(x) + 1 for x in A[k:j]]; s = sum(c); u1 = max(u1, u0 + 0.05 * (j - k)); x = u0
        for q in range(k, j): W[q] = [x, x + (u1 - u0) * c[q - k] / s]; x = W[q][1]
        k = j
    W[0][0] = 0; W[-1][1] = D; W = [[round(t + max(0, min(D, x)), 3), round(t + max(0, min(D, y)), 3)] for x, y in W]
    for k in range(1, n): W[k][0] = max(W[k][0], W[k - 1][0] + 0.03); W[k][1] = max(W[k][1], W[k][0] + 0.04)
    for pal_, seg in l.get('huecos', []):  # pausa dentro de la frase, justo antes de una palabra (remates)
        k = max(i for i, x in enumerate(A) if x == pal_); c = int(max(0, W[k][0] - t - 0.02) * SR); b = np.concatenate([b[:c], np.zeros(int(seg * SR), np.float32), b[c:]]); D += seg
        for q in range(k, n): W[q] = [round(W[q][0] + seg, 3), round(W[q][1] + seg, 3)]
    L.append(dict(id=l['id'], toma=EL[l['id']], ritmo=round(f, 2), ini=round(t, 3), fin=round(t + D, 3), palabras=W)); s = G[i + 1] if i + 1 < len(G) else None; h = 0.6 if not s else 0.07 + l['pausa'] + (0.05 if s['q'] != l['q'] else 0); tr += [b, np.zeros(int(h * SR), np.float32)]; t += D + int(h * SR) / SR
v = np.concatenate(tr); sf.write(V + '/voz.wav', v, SR); os.remove(V + '/_t.wav'); json.dump(dict(dur=round(len(v) / SR, 3), lineas=L), open(V + '/palabras.json', 'w'), ensure_ascii=False)
W = sum(len(l['t'].split()) for l in G); print(f'voz {len(v) / SR:.1f}s · {W} palabras · {W / (len(v) / SR) * 60:.0f} ppm')
