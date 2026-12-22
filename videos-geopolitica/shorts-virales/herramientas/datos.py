"""Une las voces, saca palabras con tiempo (faster-whisper) y escribe remotion/src/data<ID>.json.
Uso: python3 datos.py <carpeta> <ID>   (ej. a01 A01). Escribe <carpeta>/voz_total.wav y la línea de tiempo."""
import sys, os, json, re, numpy as np, soundfile as sf, subprocess
from faster_whisper import WhisperModel
F, ID = sys.argv[1], sys.argv[2]
G = json.load(open(os.path.join(F, 'guion.json')))
FPS, GAP, SR = int(os.environ.get('FPS', '30')), float(os.environ.get('GAP', '0.16')), 24000
KW = set(G.get('kw', []))
m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=4)
total, t, lineas = [], 0.25, []
total.append(np.zeros(int(SR * 0.25), np.float32))
for i, l in enumerate(G['lineas']):
    src = os.path.join(F, 'voz', f'l{i:02d}.wav'); TEMPO = float(l.get('tempo', os.environ.get('TEMPO', '1.0')))
    if TEMPO != 1.0:   # acelera sin cambiar el tono (rubberband)
        dst = os.path.join(F, 'voz', f't{i:02d}.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', f'rubberband=tempo={TEMPO}:formant=preserved', '-ar', str(SR), dst], check=True); src = dst
    a, sr = sf.read(src, dtype='float32')
    assert sr == SR, sr
    d = len(a) / SR
    a16 = np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a).astype(np.float32)
    segs, _ = m.transcribe(a16, language='es', word_timestamps=True, initial_prompt=l['t'])
    pal = []
    for s in segs:
        for w in s.words:
            txt = w.word.strip()
            if not txt: continue
            limpio = re.sub(r'[^\wáéíóúñü¿?¡!]', '', txt.lower())
            pal.append(dict(w=re.sub(r'[«»"]', '', txt), ini=round(t + w.start, 3), fin=round(t + w.end, 3),
                            kw=bool(re.search(r'\d', txt)) or limpio.strip('¿?¡!') in KW))
    oido = ' '.join(p['w'] for p in pal)
    lineas.append(dict(plano=l['plano'], p=l['p'], dia=l.get('dia'), emo=l.get('emo'), ini=round(t, 3), fin=round(t + d, 3), palabras=pal,
                       trans=l.get('trans', 'barrido' if i % 3 == 0 else 'corte'), punch=l.get('punch', d > 4.2), texto=l['t'], oido=oido))
    print(i, round(d, 2), '|', l['t'][:50], '\n   ->', oido[:80], flush=True)
    gp = float(l.get('pausa', GAP)); total += [a, np.zeros(int(SR * gp), np.float32)]
    t += d + gp
total.append(np.zeros(int(SR * float(os.environ.get('TAIL', '0.9'))), np.float32))
v = np.concatenate(total); sf.write(os.path.join(F, 'voz_total.wav'), v, SR)
dur = len(v) / SR
json.dump(dict(frames=int(np.ceil(dur * FPS)), dur=dur, lineas=lineas), open(f'/home/user/vg/videos-geopolitica/remotion/src/data{ID}.json', 'w'), ensure_ascii=False, indent=1)
print('total', round(dur, 2), 's')
