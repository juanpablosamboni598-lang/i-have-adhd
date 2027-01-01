"""Elige la mejor toma de cada frase: la transcribe, la compara con el texto y mide tono y ritmo. Uso: <python de medir> voces/elige_tomas.py guion.json TOMAS SALIDA.json
SALIDA.json: {id: [ruta, velocidad]} para limpia_voces.py. Imprime solo las frases dudosas (parecido < .9). Guarda lo ya oido en TOMAS/oido.json."""
import sys, os, json, glob, re, difflib, unicodedata, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
G, D, O = sys.argv[1:4]; L = json.load(open(G))['lineas']; C = D + '/oido.json'; M = json.load(open(C)) if os.path.exists(C) else {}; m = None
NU = dict(zip('0 1 2 3 4 5 6 9'.split(), 'cero uno dos tres cuatro cinco seis nueve'.split()))
def lim(x): x = unicodedata.normalize('NFD', x.lower()); x = re.sub(r'[^a-z0-9 ]', '', ''.join(c for c in x if not unicodedata.combining(c))); return ' '.join(NU.get(w, w) for w in x.split())
def tono(x, sr):
    import librosa; p, v, _ = librosa.pyin(x, fmin=60, fmax=450, sr=sr, frame_length=1024); p = p[v]; return float(np.median(p)) if len(p) else 0
for l in L:
    for f in sorted(glob.glob(f'{D}/{l["id"]}_[0-9].wav')):
        k = os.path.basename(f)[:-4]; h = os.path.getmtime(f)
        if k in M and M[k][4] == h: continue
        m = m or WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=int(os.environ.get('HILOS', '4'))); a, sr = sf.read(f, dtype='float32'); i = np.where(np.abs(a) > .02)[0]; a = a[max(0, i[0] - 600):i[-1] + 1500] if len(i) else a; b = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
        s, _ = m.transcribe(b, language='es', beam_size=3); M[k] = [' '.join(x.text.strip() for x in s), len(a) / sr, tono(b, 16000), 0, h]; json.dump(M, open(C, 'w'), ensure_ascii=False)
q = {}
for l in L: q.setdefault(l['q'], []).extend(M[k][2] for k in M if k.rsplit('_', 1)[0] == l['id'] and M[k][2])
R = {}
for l in L:
    c = []
    for k in M:
        if k.rsplit('_', 1)[0] != l['id']: continue
        o, d, p = M[k][:3]; a, b = lim(l['t']), lim(o); s = difflib.SequenceMatcher(None, a, b).ratio(); ritmo = len(a) / max(d, .2); pen = .15 * abs(np.log2(max(p, 50) / np.median(q[l['q']]))) + .02 * max(0, 9 - ritmo) + .02 * max(0, ritmo - 20); c.append((s - pen, s, k, o, d, p))
    if not c: print('SIN TOMAS', l['id']); continue
    b = max(c); R[l['id']] = [f'{D}/{b[2]}.wav', 1.0]
    if b[1] < .9: print('DUDA', l['id'], f'{b[1]:.2f}', '|', l['t'], '=>', b[3])
json.dump(R, open(O, 'w')); print(len(R), 'de', len(L), 'frases;', {k: round(float(np.median(v))) for k, v in q.items() if v}, 'Hz')
