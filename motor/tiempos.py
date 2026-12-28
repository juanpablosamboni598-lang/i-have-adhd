"""Limpia las voces, las acelera un poco, las pone en fila y saca el segundo de cada palabra.
Uso: python tiempos.py <guion.json> <ajustes.json> <salida wav> <tiempos.json>   ajustes: {"id": {"wav": ruta, "vel": 1.1, "antes": 0.1}}"""
import sys, json, subprocess, numpy as np, soundfile as sf, librosa, re, unicodedata
from faster_whisper import WhisperModel
G, A, O, T = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3], sys.argv[4]; m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4); t = 0.; R = {}
import os; os.makedirs(O, exist_ok=True); n = lambda s: re.sub(r'[^a-z0-9ñ]', '', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn'))
for l in G:
    a = A[l['id']]; f = f"{O}/{l['id']}.wav"; y, sr = sf.read(a['wav']); y = y if y.ndim == 1 else y.mean(1); e = np.abs(y) > .018; i = np.where(e)[0]; y = y[max(0, i[0]-int(.03*sr)):i[-1]+int(.07*sr)]; k = int(.012*sr); y[:k] *= np.linspace(0, 1, k); y[-k*3:] *= np.linspace(1, 0, k*3); sf.write(f+'.t.wav', y, sr)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f+'.t.wav', '-af', f"highpass=f=70,silenceremove=stop_periods=-1:stop_duration=0.22:stop_threshold=-40dB,atempo={a.get('vel', 1)},loudnorm=I=-18:TP=-3:LRA=7", '-ar', '48000', '-ac', '1', f], check=True); os.remove(f+'.t.wav')
    y, _ = librosa.load(f, sr=16000); d = len(y)/16000; s, _ = m.transcribe(y, language='es', word_timestamps=True, initial_prompt='Xeno, Nina, Toño, alcalde.'); W = [(w.start, w.end, w.word.strip()) for g in s for w in g.words]; P = l['texto'].split()
    if len(W) == len(P): ps = [[x[0], x[1], p] for x, p in zip(W, P)]
    else: # reparte según las letras cuando el oído cuenta otras palabras
        c = np.cumsum([0] + [len(n(p)) + 1.5 for p in P]); c = c/c[-1]*d; ps = [[c[i], c[i+1], p] for i, p in enumerate(P)]
    ps[0][0] = 0; t += a.get('antes', .09); R[l['id']] = dict(quien=l['quien'], ini=round(t, 3), fin=round(t+d, 3), palabras=[[round(t+x, 3), round(t+min(y, d), 3), p] for x, y, p in ps]); t += d
    ig = [n(w[2]) for w in W] == [n(p) for p in P]; print(l['id'], round(d, 2), '' if ig else '  OJO: ' + ' '.join(w[2] for w in W), flush=True)
json.dump(dict(dur=round(t + A.get('cola', 1.9), 3), lineas=R), open(T, 'w'), ensure_ascii=False); print('total', round(t + A.get('cola', 1.9), 2), 's ·', round(sum(len(l['texto'].split()) for l in G)/t*60), 'palabras/min')
