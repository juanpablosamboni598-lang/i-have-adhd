"""Graba un guion entero con voces INVENTADAS y deja voces.json listo para motor/video/tiempos.mjs. Local y gratis; se puede cortar y volver a lanzar: salta lo hecho.
La referencia de cada personaje es una toma de voz_disenada.py, nunca una persona. Los audios y config.json van FUERA del repo (es publico).

  PY_VOZ=<python con qwen_tts y librosa> PY_OIDO=<python con faster_whisper> \\
  python grabar.py todo <guion.json> <config.json> <salida> [--escenas 1,2,3] [--ids a,b] [--tomas 2] [--rondas 3]
Pasos sueltos: graba y mide (PY_VOZ), oye (PY_OIDO), elige (cualquiera de los dos; pide ffmpeg).

config.json: {"modelo": carpeta de Qwen3-TTS-12Hz-1.7B-Base, "voces": {personaje: {"ref": wav, "rt": su texto, "muestras": [wavs aprobados]}, otra: {"muestras": [...]}},
              "fija": {id: toma}}      "fija" obliga una toma; las voces sin "ref" solo sirven para comparar timbres.
Salida: tomas/<id>_<n>.wav, <id>.wav (48 kHz mono), voces.json, montaje.wav y .mp3, pendientes.json (sin ninguna toma valida)."""
import argparse, difflib, glob, json, os, re, subprocess, sys, time, unicodedata
import numpy as np, soundfile as sf

A = argparse.ArgumentParser(); A.add_argument('paso', choices='todo graba mide oye elige'.split()); A.add_argument('guion'); A.add_argument('config'); A.add_argument('salida')
A.add_argument('--escenas', default=''); A.add_argument('--ids', default=''); A.add_argument('--tomas', type=int, default=2); A.add_argument('--rondas', type=int, default=3); A.add_argument('--repite', action='store_true')
a = A.parse_args(); C = json.load(open(a.config)); O = a.salida; TOM = O + '/tomas'; os.makedirs(TOM, exist_ok=True); HILOS = int(os.environ.get('HILOS', '4'))
TODAS = json.load(open(a.guion))['lineas']; E, I = set(filter(None, a.escenas.split(','))), set(filter(None, a.ids.split(',')))
L = [l for l in TODAS if (not E or str(l['escena']) in E) and (not I or l['id'] in I)]
lee = lambda f, d: json.load(open(f)) if os.path.exists(f) else d
def guarda(x, f, **k):
    with open(f + '.tmp', 'w') as h: json.dump(x, h, ensure_ascii=False, **k)
    os.replace(f + '.tmp', f)
nombre = lambda f: os.path.basename(f)[:-4]
tomas = lambda i: sorted((nombre(f) for f in glob.glob(f'{TOM}/{i}_*.wav')), key=lambda k: int(k.rsplit('_', 1)[1]))

# ---------- texto ----------
U = 'cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete dieciocho diecinueve veinte veintiuno veintidos veintitres veinticuatro veinticinco veintiseis veintisiete veintiocho veintinueve'.split()
D = {3: 'treinta', 4: 'cuarenta', 5: 'cincuenta', 6: 'sesenta', 7: 'setenta', 8: 'ochenta', 9: 'noventa'}
num = lambda n: U[n] if n < 30 else D[n // 10] + (' y ' + U[n % 10] if n % 10 else '') if n < 100 else str(n)
def plano(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', '\x01')) if unicodedata.category(c) != 'Mn').replace('\x01', 'ñ')
def letras(s):
    s = re.sub(r'\b(\d{1,2}):00\b', r'\1', plano(s)); s = re.sub(r'\d+', lambda m: ' ' + num(int(m[0])) + ' ', s); s = re.sub(r'\bm\b', 'eme', s)
    return re.sub('[^a-zñ]', '', s)
def suena(s):                                                   # iguala lo que en español latino suena igual (b/v, s/c/z, ll/y, h muda)
    s = letras(s).replace('ch', '#').replace('h', '').replace('v', 'b').replace('ll', 'y').replace('qu', 'k')
    s = re.sub('c(?=[ei])', 's', s).replace('z', 's').replace('c', 'k').replace('x', 's'); return re.sub(r'(.)\1+', r'\1', s)

# ---------- grabar ----------
def tope(l): return 40 + 9 * len(l['t'].split())                # 12,5 por segundo de audio
def graba():
    import torch; torch.set_num_threads(HILOS); pend = set(lee(O + '/pendientes.json', [])); m = None; P = {}; reg = lee(O + '/grabado.json', {}); plan = []
    for l in L:
        hay = len(tomas(l['id'])); n = hay + a.tomas if a.repite and l['id'] in pend else a.tomas if not a.repite else 0
        plan += [(s, l) for s in range(n)]
    for s, l in sorted(plan, key=lambda x: x[0]):
        k = f"{l['id']}_{s}"; f = f'{TOM}/{k}.wav'
        if os.path.exists(f): continue
        if m is None:
            from qwen_tts import Qwen3TTSModel
            m = Qwen3TTSModel.from_pretrained(C['modelo'], device_map='cpu', dtype=torch.float32, attn_implementation='eager')
        v = C['voces'][l['q']]
        if l['q'] not in P: P[l['q']] = m.create_voice_clone_prompt(ref_audio=v['ref'], ref_text=v['rt'], x_vector_only_mode=True)
        torch.manual_seed(100 + s); t = time.time(); w, sr = m.generate_voice_clone(text=l['t'], language='Spanish', voice_clone_prompt=P[l['q']], max_new_tokens=tope(l))
        sf.write(f + '.tmp', w[0], sr, format='WAV'); os.replace(f + '.tmp', f); d = len(w[0]) / sr
        reg[k] = dict(semilla=100 + s, calculo_s=round(time.time() - t, 1), cortada=d >= (tope(l) - 2) / 12.5); guarda(reg, O + '/grabado.json'); print(k, round(d, 2), 's en', reg[k]['calculo_s'], flush=True)

# ---------- medir: tono, silencios y huella de timbre ----------
def mide():
    import torch, librosa; from qwen_tts.core.models import modeling_qwen3_tts as MM; from qwen_tts.core.models.configuration_qwen3_tts import Qwen3TTSSpeakerEncoderConfig as Cf; from safetensors import safe_open
    torch.set_num_threads(HILOS); B = C['modelo'] + '/'; J = lee(O + '/medidas.json', {}); F = {os.path.abspath(f): os.path.abspath(f) for v in C['voces'].values() for f in v['muestras']}; F.update({k: f'{TOM}/{k}.wav' for l in L for k in tomas(l['id'])})
    F = {k: f for k, f in F.items() if k not in J}
    if not F: return
    enc = MM.Qwen3TTSSpeakerEncoder(Cf(**json.load(open(B + 'config.json'))['speaker_encoder_config'])); w = safe_open(B + 'model.safetensors', 'pt'); enc.load_state_dict({k[16:]: w.get_tensor(k).float() for k in w.keys() if k.startswith('speaker_encoder.')}); enc.eval()
    for k, f in F.items():
        y, sr = librosa.load(f, sr=24000); r = librosa.feature.rms(y=y, frame_length=480, hop_length=120)[0]; on = r > max(.035 * r.max(), 1e-4); q = np.where(on)[0]
        if len(q) < 10: J[k] = dict(vacia=True); continue
        ini, fin = q[0] * .005, min(len(y) / sr, (q[-1] + 1) * .005); z = y[int(ini * sr):int(fin * sr)]; sil = []; t0 = None
        for i in range(q[0], q[-1] + 1):
            if not on[i] and t0 is None: t0 = i
            if on[i] and t0 is not None:
                if i - t0 >= 14: sil.append([round(t0 * .005, 3), round(i * .005, 3)])
                t0 = None
        f0, v, _ = librosa.pyin(z, fmin=60, fmax=420, sr=sr, frame_length=2048); f0 = f0[v]
        with torch.inference_mode(): e = enc(MM.mel_spectrogram(torch.from_numpy(z).unsqueeze(0), n_fft=1024, num_mels=128, sampling_rate=24000, hop_size=256, win_size=1024, fmin=0, fmax=12000).transpose(1, 2))[0].numpy().ravel()
        P = np.percentile(f0, [50, 10, 90]) if len(f0) > 5 else [0, 0, 0]
        J[k] = dict(ini=round(ini, 3), fin=round(fin, 3), bruto=round(len(y) / sr, 3), silencios=sil, f0=round(float(P[0]), 1), p10=round(float(P[1]), 1), p90=round(float(P[2]), 1), sonoro=round(float(np.mean(v)), 2), emb=[round(float(x), 5) for x in e / np.linalg.norm(e)])
    guarda(J, O + '/medidas.json'); print('medidas', len(J))

# ---------- transcribir ----------
def oye():
    from faster_whisper import WhisperModel
    J = lee(O + '/oido.json', {}); T = {k: l['t'] for l in L for k in tomas(l['id']) if k not in J}
    if not T: return
    m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=HILOS)
    for k, t in T.items():
        x = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{TOM}/{k}.wav', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout; x = np.concatenate([np.zeros(4800, np.float32), np.frombuffer(x, np.float32), np.zeros(8000, np.float32)])
        s = list(m.transcribe(x, language='es', word_timestamps=True, beam_size=5, condition_on_previous_text=False)[0]); o = ' '.join(g.text.strip() for g in s)
        J[k] = dict(oido=o, exacto=suena(o) == suena(t), palabras=[[w.word.strip(), round(w.start - .3, 3), round(w.end - .3, 3)] for g in s for w in g.words]); guarda(J, O + '/oido.json', indent=0)
        if not J[k]['exacto']: print('NO', k, '|', t, '|', o, flush=True)

# ---------- tiempos por palabra y bocas ----------
def palabras(t, M, H):                                          # tiempos de whisper pasados a las palabras del guion y pegados a los silencios reales; en segundos de la toma
    W = t.split(' '); G = [(c, i) for i, w in enumerate(W) for c in letras(w) or '?']; R = []
    for w, x, z in H['palabras']: s = letras(w); R += [(c, x + (z - x) * n / len(s), x + (z - x) * (n + 1) / len(s)) for n, c in enumerate(s)]
    n = len(G); x0, x1 = np.full(n, np.nan), np.full(n, np.nan)
    for i, j, k in difflib.SequenceMatcher(None, [g[0] for g in G], [r[0] for r in R], autojunk=False).get_matching_blocks():
        for d in range(k): x0[i + d], x1[i + d] = R[j + d][1:]
    ok = ~np.isnan(x0); q = np.arange(n)
    if ok.sum() < 2: x0, x1 = q / n * (M['fin'] - M['ini']) + M['ini'], (q + 1) / n * (M['fin'] - M['ini']) + M['ini']
    else: x0, x1 = np.interp(q, q[ok], x0[ok]), np.interp(q, q[ok], x1[ok])
    ix = [[j for j, g in enumerate(G) if g[1] == i] for i in range(len(W))]; P = [[x0[j[0]], x1[j[-1]]] for j in ix]; P[0][0] = M['ini']; P[-1][1] = M['fin']
    libres = list(M['silencios'])
    for i in range(len(W) - 1):                                 # cada frontera va al silencio mas cercano: primero las que llevan puntuacion
        P[i][1] = P[i + 1][0] = (P[i][1] + P[i + 1][0]) / 2
    for i in sorted(range(len(W) - 1), key=lambda i: W[i][-1] not in '.,;:?!…'):
        b = P[i][1]; lim = .45 if W[i][-1] in '.,;:?!…' else .1; c = [(max(s[0] - b, b - s[1], 0), s) for s in libres]; c = [x for x in c if x[0] < lim and (W[i][-1] in '.,;:?!…' or x[1][1] - x[1][0] >= .1)]
        if c: s = min(c, key=lambda x: (x[0] - .5 * (x[1][1] - x[1][0])))[1]; libres.remove(s); P[i][1], P[i + 1][0] = s
    peso = [len(letras(w)) + 1 for w in W]
    for i in range(len(W) - 1):                                 # whisper a veces deja una palabra en 40 ms: se reparte con la vecina segun letras
        if P[i + 1][0] == P[i][1] and min((P[i][1] - P[i][0]) / peso[i], (P[i + 1][1] - P[i + 1][0]) / peso[i + 1]) < .022: P[i][1] = P[i + 1][0] = P[i][0] + (P[i + 1][1] - P[i][0]) * peso[i] / (peso[i] + peso[i + 1])
    for i in range(len(P)):                                     # orden y minimo de 40 ms
        P[i][0] = max(P[i][0], P[i - 1][1] if i else 0); P[i][1] = max(P[i][1], P[i][0] + .04)
    return [[w, *p] for w, p in zip(W, P)]
VIS = dict(a='A', e='E', i='I', y='I', o='O', u='U', m='M', b='M', p='M', f='F', v='M', l='L', r='L', n='L', d='L', t='L', s='S', c='S', z='S', j='S', g='S', q='S', k='S', x='S', ñ='L'); PE = dict(A=1.5, E=1.35, I=1.1, O=1.45, U=1.1, M=.9, F=.9, L=.6, S=.75)
def bocas(w, x, z):                                             # igual que bocasDe en motor/video/tiempos.mjs
    s = re.sub('gu([ei])', r'g\1', letras(w).replace('qu', 'q')).replace('h', ''); Q = []
    for c in s:
        if not Q or Q[-1] != VIS[c]: Q.append(VIS[c])
    Q = Q or ['M']; S = sum(PE[v] for v in Q) / (z - x); o = []
    for v in Q: d = PE[v] / S; o.append([v, round(x, 3), round(x + d, 3)]); x += d
    return o

# ---------- elegir, recortar, nivelar y montar ----------
INT = {'rápido': (.5, 1.15), 'urgente': (1, 1.1), 'despacio': (0, .85), 'muy bajo': (-1.5, .92), 'más bajo': (-1.5, .95), 'bajo': (-1, .97), 'susurro': (-1, .95), 'asustado': (2, 1.1), 'mandón': (1.5, 1.05), 'ofendido': (1, 1), 'nervioso': (1.5, 1.05)}   # semitonos y ritmo que se buscan
def nivel(y, sr):                                               # LUFS con puerta (BS.1770); vale para frases de menos de 0,4 s
    from scipy.signal import bilinear, lfilter
    def bq(f, Q, G):
        K = np.tan(np.pi * f / sr)
        if G is None: n = 1 + K / Q + K * K; return [1, -2, 1], [1, 2 * (K * K - 1) / n, (1 - K / Q + K * K) / n]
        V = 10 ** (G / 20); Vb = V ** .4996667741545416; n = 1 + K / Q + K * K; return [(V + Vb * K / Q + K * K) / n, 2 * (K * K - V) / n, (V - Vb * K / Q + K * K) / n], [1, 2 * (K * K - 1) / n, (1 - K / Q + K * K) / n]
    z = lfilter(*bq(38.13547087602444, .5003270373238773, None), lfilter(*bq(1681.974450955533, .7071752369554196, 3.999843853973347), y)); b = int(.1 * sr); p = np.array([np.mean(z[i:i + b] ** 2) for i in range(0, max(1, len(z) - b), b // 4)]) + 1e-12
    p = p[p > p.max() * 1e-3]; return -.691 + 10 * np.log10(np.mean(p[p > p.mean() * .1]))
def elige():                                                    # --ids no recorta aqui: voces.json sale siempre completo para las escenas pedidas
    S = [l for l in TODAS if not E or str(l['escena']) in E]
    M, H, reg = lee(O + '/medidas.json', {}), lee(O + '/oido.json', {}), lee(O + '/grabado.json', {}); V = C['voces']; emb = lambda k: np.array(M[k]['emb']); cen = {q: np.mean([emb(os.path.abspath(f)) for f in v['muestras']], 0) for q, v in V.items()}; mu = np.mean(list(cen.values()), 0); un = lambda x: x / np.linalg.norm(x)
    cen = {q: un(x - mu) for q, x in cen.items()}; f0r = {q: np.median([M[os.path.abspath(f)]['f0'] for f in v['muestras']]) for q, v in V.items()}; X = {}; hable = lambda k, t: len(letras(t)) / (M[k]['fin'] - M[k]['ini'] - sum(s[1] - s[0] for s in M[k]['silencios']))
    val = {l['id']: [k for k in tomas(l['id']) if k in H and k in M and 'emb' in M[k]] for l in S}; rit = {}
    for q in V: r = [hable(k, l['t']) for l in S if l['q'] == q and len(letras(l['t'])) > 12 for k in val[l['id']] if H[k]['exacto']]; rit[q] = np.median(r) if r else 13
    sal, pend = {}, []
    for l in S:
        i, q = l['id'], l['q']; st, rr = next((v for k, v in INT.items() if l.get('e', '').startswith(k)), (0, 1)); c = []
        for k in val[i]:
            m = M[k]; e = un(emb(k) - mu); s = {g: float(e @ x) for g, x in cen.items()}; ot = max((g for g in s if g != q), key=s.get); dt = 12 * np.log2(max(m['f0'], 50) / f0r[q]); r = hable(k, l['t']); sil = max([s[1] - s[0] for s in m['silencios']] or [0]); pt = 1 + len(re.findall(r'[.,;:?!…]+ ', l['t']))
            mal = [x for x, y in (('texto', not H[k]['exacto']), ('cortada', reg.get(k, {}).get('cortada')), ('timbre', s[q] < .2 or s[ot] > s[q]), ('tono', abs(dt) > 5), ('ritmo', len(letras(l['t'])) > 12 and not .65 < r / rit[q] < 1.5), ('silencio', sil > .95 or (pt == 1 and sil > .4))) if y]
            c.append(dict(k=k, mal=mal, nota=s[q] + .4 * (s[q] - s[ot]) - .06 * abs(dt - st) - .5 * abs(np.log(r / rit[q] / rr)) - .3 * max(0, sil - .5) - (.5 if len(mal) else 0), timbre=round(s[q], 2), otro=[ot, round(s[ot], 2)], tono=round(float(dt), 1), ritmo=round(r, 1), silencio=round(sil, 2)))
        if not c: pend.append(i); continue
        fija = C.get('fija', {}).get(i); ok = [x for x in c if not x['mal']]; b = next((x for x in c if x['k'] == f'{i}_{fija}'), None) or max(ok or [x for x in c if 'texto' not in x['mal']] or c, key=lambda x: x['nota'])
        if not ok and fija is None: pend.append(i)
        k, m = b['k'], M[b['k']]; y, sr = sf.read(f'{TOM}/{k}.wav'); y = y - y.mean(); ta = max(0, m['ini'] - .025); tb = min(len(y) / sr, m['fin'] + .05); z = y[int(ta * sr):int(tb * sr)].copy(); n = int(.012 * sr); z[:n] *= np.linspace(0, 1, n); z[-3 * n:] *= np.linspace(1, 0, 3 * n)
        g = -16 - nivel(z, sr); f = f'{O}/{i}.wav'
        for _ in range(3):                                      # ganancia fija y limitador; se corrige lo que el limitador quite
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', f'aresample=96000,volume={g:.3f}dB,alimiter=limit=0.82:level=false:latency=true,aresample=48000', '-ar', '48000', '-c:a', 'pcm_s16le', f], input=z.astype(np.float32).tobytes(), check=True)
            u, su = sf.read(f); n16 = nivel(u, su)
            if abs(n16 + 16) < .3: break
            g += -16 - n16
        du = len(u) / su; P = [[w, round(min(max(x - ta, 0), du), 3), round(min(x2 - ta, du), 3)] for w, x, x2 in palabras(l['t'], m, H[k])]
        sal[i] = dict(q=q, texto=l['t'], entendido=H[k]['oido'], toma=int(k.rsplit('_', 1)[1]), semilla=100 + int(k.rsplit('_', 1)[1]), dur=round(du, 3), tono_hz=m['f0'], timbre=b['timbre'], tono_st=b['tono'], lufs=round(float(n16), 1), avisos=b['mal'], calculo_s=reg.get(k, {}).get('calculo_s'), palabras=P, bocas=[] if q == 'narrador' else [x for p in P for x in bocas(*p)], tomas={x['k']: [round(x['nota'], 2), x['timbre'], x['otro'], x['tono'], x['ritmo'], x['silencio'], ' '.join(x['mal'])] for x in c})
    guarda(dict(motor='Qwen3-TTS-12Hz-1.7B-Base, solo timbre, sobre referencia inventada', tomas_leyenda='nota, timbre propio, timbre ajeno mas cercano, semitonos frente a la muestra, letras/s, silencio mayor, avisos', lineas=sal), O + '/voces.json', indent=1); pend = [i for i in pend if not I or i in I]; guarda(pend, O + '/pendientes.json'); T = []; t = 0
    for l in S:                                                 # montaje con las pausas del guion
        if l['id'] in sal: u, su = sf.read(f"{O}/{l['id']}.wav"); T += [u, np.zeros(round(l.get('pausa_despues', 0) * su))]
        else: T += [np.zeros(int((l['seg'] + l.get('pausa_despues', 0)) * 48000))]
    if T: sf.write(O + '/montaje.wav', np.concatenate(T), 48000, subtype='PCM_16'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', O + '/montaje.wav', '-b:a', '192k', O + '/montaje.mp3'], check=True); print('montaje', round(sum(map(len, T)) / 48000, 2), 's;', len(sal), 'de', len(S), 'lineas; pendientes', pend)

if a.paso != 'todo': globals()[a.paso]()
else:
    base = [a.guion, a.config, O, '--escenas', a.escenas, '--ids', a.ids, '--tomas', str(a.tomas)]; V, S = os.environ.get('PY_VOZ', sys.executable), os.environ.get('PY_OIDO', sys.executable)
    def corre(py, p, *x):
        for n in range(4):                                      # si el sistema mata el proceso, se reanuda donde iba
            if subprocess.run([py, os.path.abspath(__file__), p, *base, *x]).returncode == 0: return
            time.sleep(20)
        sys.exit('fallo en ' + p)
    for r in range(a.rondas):
        corre(V, 'graba', *(['--repite'] if r else [])); corre(V, 'mide'); corre(S, 'oye'); corre(V, 'elige')
        if not lee(O + '/pendientes.json', []): break
