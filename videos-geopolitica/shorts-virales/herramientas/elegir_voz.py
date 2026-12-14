"""Elige la mejor toma de cada línea: descarta las que Whisper no entiende igual que el guion y pide a Gemini (gratis, clave local)
que escoja la más expresiva para la emoción de la escena. Uso: stt-venv/bin/python elegir_voz.py <carpeta>  -> voz/lNN.wav + voz/eleccion.json"""
import sys, os, json, re, shutil, subprocess, difflib, numpy as np, soundfile as sf
from concurrent.futures import ThreadPoolExecutor
from faster_whisper import WhisperModel
F = sys.argv[1]; G = json.load(open(os.path.join(F, 'guion.json'))); C = os.path.join(F, 'voz', 'cand')
norm = lambda s: re.sub(r'[^a-záéíóúñü ]', '', s.lower()).split()
wm = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=4)
EMO = {'narr': 'narración cálida y clara', 'susp': 'suspenso, voz contenida y tensa', 'intriga': 'intriga, misterio', 'tension': 'tensión, urgencia',
       'burla': 'burla, sarcasmo divertido', 'pregunta': 'pregunta directa al espectador, enganchadora', 'emo': 'asombro, emoción'}
def score(f, t):
    a, sr = sf.read(f, dtype='float32'); a16 = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
    segs, _ = wm.transcribe(a16, language='es'); oido = ' '.join(s.text for s in segs)
    return difflib.SequenceMatcher(None, norm(t), norm(oido)).ratio(), oido
def gemini(i, l, fa, fb):
    if os.environ.get('REGLA'):   # sin cuota de Gemini: ICL para emociones fuertes, xvec para narración
        return ('B' if l.get('emo', 'narr') in ('susp', 'tension', 'emo', 'burla') else 'A'), 'regla por emoción'
    a, sr = sf.read(fa, dtype='float32'); b, _ = sf.read(fb, dtype='float32')
    tmp = f'/tmp/elige_{os.getpid()}_{i}.wav'; sf.write(tmp, np.concatenate([a, np.zeros(int(sr * 1.5), np.float32), b]), sr)
    q = (f'Hay dos tomas de la misma frase separadas por 1,5 s de silencio: TOMA A (primera) y TOMA B (segunda). Frase: "{l["t"]}". '
         f'Emoción buscada: {EMO.get(l.get("emo", "narr"))}. ¿Cuál suena más expresiva, natural (no robótica) y adecuada a esa emoción para un Short narrado? '
         'Responde SOLO con una línea: "A" o "B", un espacio y un motivo de 8 palabras como máximo.')
    r = subprocess.run(['vk', 'gemini', tmp, q], capture_output=True, text=True, env={**os.environ, 'GEMINI_API_KEY': open(os.path.expanduser('~/.config/kit-video/gemini.key')).read().strip()})
    os.remove(tmp); txt = r.stdout.strip().splitlines()
    m = next((x for x in txt if re.match(r'^\W*[AB]\b', x.strip())), '')
    return ('B' if re.match(r'^\W*B', m.strip()) else 'A'), m.strip()[:80]
out, jobs = {}, []
for i, l in enumerate(G['lineas']):
    fa, fb = os.path.join(C, f'l{i:02d}_xv.wav'), os.path.join(C, f'l{i:02d}_icl.wav')
    sa, oa = score(fa, l['t']); sb, ob = score(fb, l['t'])
    out[i] = dict(xv=round(sa, 2), icl=round(sb, 2), oido_xv=oa, oido_icl=ob)
    jobs.append((i, l, fa, fb, sa, sb))
def decide(j):
    i, l, fa, fb, sa, sb = j
    if sa < 0.85 and sb < 0.85: return i, ('A' if sa >= sb else 'B'), 'ninguna perfecta: la más fiel'
    if sa < 0.85: return i, 'B', 'A no se entiende bien'
    if sb < 0.85: return i, 'A', 'B no se entiende bien'
    return (i, *gemini(i, l, fa, fb))
with ThreadPoolExecutor(4) as ex:
    for i, e, why in ex.map(decide, jobs):
        src = os.path.join(C, f'l{i:02d}_{"xv" if e == "A" else "icl"}.wav'); shutil.copy(src, os.path.join(F, 'voz', f'l{i:02d}.wav'))
        out[i].update(elegida='xv' if e == 'A' else 'icl', motivo=why); print(i, out[i]['elegida'], out[i]['xv'], out[i]['icl'], why, flush=True)
json.dump(out, open(os.path.join(F, 'voz', 'eleccion.json'), 'w'), ensure_ascii=False, indent=1)
