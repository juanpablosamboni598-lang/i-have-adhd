"""Varias voces por escena (desde v39). Un plano con 'dice' lo dice ese personaje; el resto es el narrador.
Paso 1 (qwen-venv):  multivoz.py narr <carpeta>   -> narrador (Marco, voz marco3 con permiso) en audio2/seg/aNN_KK.wav
Paso 2 (tts-venv):   multivoz.py pers <carpeta>   -> personajes con voces sintéticas de stock de edge-tts (NO son clones)
Paso 3 (cualquiera): multivoz.py unir <carpeta>   -> iguala volumen (-20 LUFS) y une cada escena en audio2/aNN.wav
FORCE=1 rehace."""
import sys, os, json, subprocess, time
modo, folder = sys.argv[1], sys.argv[2]
esc = json.load(open(os.path.join(folder, 'escenas.json')))
seg_dir = os.path.join(folder, 'audio2', 'seg'); os.makedirs(seg_dir, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))

# voces de personaje: edge-tts (voz, tono, velocidad). La voz sale del CUERPO que habla.
PERS = {
    'X':  ('es-CO-GonzaloNeural', '+14Hz', '+4%'),   # Xeno: chico, colombiano
    'S':  ('es-CO-SalomeNeural', '+12Hz', '+6%'),    # Sofía: chica, colombiana
    'MT': ('es-MX-JorgeNeural', '+18Hz', '+12%'),    # Mateo: rápido, energético
    'M':  ('es-US-PalomaNeural', '-2Hz', '+0%'),     # mamá de Xeno
    'SM': ('es-AR-ElenaNeural', '-4Hz', '+0%'),      # mamá de Sofía
    'T':  ('es-ES-AlvaroNeural', '-10Hz', '-4%'),    # profesor
    'K':  ('es-VE-SebastianNeural', '+6Hz', '+6%'),  # Bruno (v41): rival creído
    'H':  ('es-US-AlonsoNeural', '+4Hz', '+2%'),     # Leo (Shorts s01): serio
}

def grupos(sc):
    """[(quien, texto)]: planos seguidos del mismo hablante se juntan; quien=None es el narrador."""
    out = []
    for p in sc['planos']:
        q = p.get('dice')
        if out and out[-1][0] == q: out[-1] = (q, out[-1][1] + ' ' + p['f'])
        else: out.append((q, p['f']))
    return out

def ruta(i, k): return os.path.join(seg_dir, f'a{i:02d}_{k:02d}.wav')

# ---- tono por frase (desde v40): la voz de Marco cambia según lo que pasa, con sus propias muestras de cada tono ----
import re
MUS_TONO = {'susp': 'susp', 'tension': 'tension', 'triste': 'tierno', 'suave': 'tierno', 'romance': 'tierno', 'epico': 'emo'}
P_SUSP = re.compile(r'…|\bnadie\b|secreto|silencio|oscur|de repente|\bentonces\b|sin saber|no sabías|misterio|sospech', re.I)
P_TENS = re.compile(r'\bdeuda\b|\bdebe\b|cerrar|\bcorre|rápido|cuidado|problema|peligro|última vez|se acaba|ahora o nunca', re.I)
P_TIER = re.compile(r'abuela|sonri|gustabas|te gusta|\bfoto\b|coraz|despacio|en voz baja|abraz|sencill', re.I)
P_DATO = re.compile(r'\b(19|20)\d\d\b|estudio|psicólog|investiga|por ciento|%|científic', re.I)
GANANCIA = {'emo': 1.12, 'tension': 1.08, 'susp': 0.9, 'tierno': 0.9}

P_EMO = re.compile(r'rarísim|increíble|de pronto|millones|gratis|\bnunca\b|cuarenta|todo el colegio|en serio|imposible|exactamente', re.I)

def tono_frase(fr, sc, n=0):
    """n = posición de la frase en la escena: las frases sin pista alternan el tono de la escena con el narrador normal."""
    t = _tono(fr, sc, n)
    return 'susp' if t == 'tierno' and sc.get('voz') == 'susp' else t   # el gancho nunca va en tono tierno

def _tono(fr, sc, n):
    base = MUS_TONO.get((sc.get('p') or {}).get('mus'), sc.get('voz', 'narr') if sc.get('voz') in ('susp', 'dato') else 'narr')
    if P_DATO.search(fr): return 'dato'
    if '¡' in fr or fr.rstrip().endswith('!'): return 'tension' if base == 'tension' or P_TENS.search(fr) else 'emo'
    if P_TENS.search(fr): return 'tension'
    if P_EMO.search(fr): return 'emo'
    if '¿' in fr or P_SUSP.search(fr): return 'susp'
    if P_TIER.search(fr): return 'tierno'
    return base if n % 2 == 0 else ('narr' if base != 'narr' else 'narr')

def frases(txt, sc):
    """Parte el texto en frases y le da un tono a cada una. Frases muy cortas se juntan con la anterior si tienen el mismo tono."""
    out = []
    for n, fr in enumerate([x.strip() for x in re.split(r'(?<=[.!?…])\s+', txt) if x.strip()]):
        t = tono_frase(fr, sc, n)
        if out and (out[-1][1] == t and len((out[-1][0] + ' ' + fr).split()) <= 28 or len(fr.split()) <= 2):
            out[-1] = (out[-1][0] + ' ' + fr, out[-1][1])
        else:
            out.append((fr, t))
    return out

def recorta(a, sr, umbral=0.012):
    """Quita silencio al inicio/final y acorta silencios internos de más de 0,35 s a 0,22 s (sin huecos incómodos)."""
    import numpy as np
    v = np.abs(a); idx = np.where(v > umbral)[0]
    if len(idx) == 0: return a
    a = a[max(0, idx[0] - int(0.02 * sr)): idx[-1] + int(0.06 * sr)]
    win = int(0.02 * sr); n = len(a) // win
    if n < 3: return a
    rms = np.sqrt(np.mean(a[:n * win].reshape(n, win) ** 2, axis=1)); quieto = rms < umbral * 0.6
    keep, j = [], 0
    while j < n:
        if quieto[j]:
            e = j
            while e < n and quieto[e]: e += 1
            largo = e - j
            mx = int(0.22 / 0.02)
            if largo * 0.02 > 0.35: keep += list(range(j, j + mx // 2)) + list(range(e - mx // 2, e))
            else: keep += list(range(j, e))
            j = e
        else:
            keep.append(j); j += 1
    out = np.concatenate([a[x * win:(x + 1) * win] for x in keep] + [a[n * win:]])
    return out
force = os.environ.get('FORCE') == '1'

if modo == 'narr':
    import torch, soundfile as sf
    from qwen_tts import Qwen3TTSModel
    sys.path.insert(0, here)
    torch.set_num_threads(int(os.environ.get('THREADS', '4')))
    src = open(os.path.join(here, 'mivoz.py')).read()
    VOCES = {}; exec(src[src.index('VOCES = {'):src.index('VOZ = os.environ')], {'os': os, 'here': here}, ns := {}); VOCES = ns['VOCES']
    m = Qwen3TTSModel.from_pretrained(f"Qwen/Qwen3-TTS-12Hz-{os.environ.get('MODEL', '1.7B')}-Base", device_map='cpu', dtype=torch.float32, attn_implementation='eager')
    import numpy as np
    for i, sc in enumerate(esc):
        for k, (q, txt) in enumerate(grupos(sc)):
            f = ruta(i, k)
            if q or (os.path.exists(f) and not force): continue
            t0 = time.time(); trozos = []
            if os.environ.get('TONOS', '1') == '1' and 'marco3_emo' in VOCES:
                partes = frases(txt, sc)   # desde v40: cada frase con el tono de Marco que le toca
            else:
                partes = [(txt, sc.get('voz', 'narr'))]
            for frase, tono in partes:
                REF, REFTXT = VOCES[f"marco3_{tono}"]
                # XVEC=1 (por defecto desde 5 dic 2026): solo la huella de la voz. El modo con texto de referencia (XVEC=0) salía en jerga
                # sin sentido con qwen-tts 0.1.1 + transformers 4.57.3 en un entorno nuevo.
                # límite de duración por frase: a veces el modelo no se detiene y genera audio sin fin (v40, 4 dic)
                esperado = len(frase.split()) / 2.4 + 1.0          # segundos aproximados a ritmo normal
                for intento in range(3):
                    torch.manual_seed(1234 + intento)
                    w, sr = m.generate_voice_clone(text=frase, language='Spanish', ref_audio=REF, ref_text=REFTXT, x_vector_only_mode=os.environ.get('XVEC', '1') == '1',
                                                   max_new_tokens=int(esperado * 2.2 * 12) + 24)
                    if len(w[0]) / sr <= esperado * 2.0: break
                    print(i, k, 'frase demasiado larga, repito', round(len(w[0]) / sr, 1), flush=True)
                a = recorta(np.asarray(w[0], dtype=np.float32), sr) * GANANCIA.get(tono, 1.0)
                # pausa corta y a propósito: más larga solo después de "…" o de una pregunta
                pausa = 0.28 if frase.rstrip().endswith(('…', '...')) else 0.18 if frase.rstrip().endswith('?') else 0.1
                trozos += [a, np.zeros(int(sr * pausa), dtype=np.float32)]
                print(i, k, tono, '|', frase[:50], flush=True)
            sf.write(f, np.concatenate(trozos[:-1]), sr); print(i, k, 'narr', round(sum(len(x) for x in trozos[:-1]) / sr, 1), 's en', round(time.time() - t0), 's', flush=True)

elif modo == 'pers':
    import asyncio, edge_tts
    proxy = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    async def uno(txt, voz, pitch, rate, mp3):
        await edge_tts.Communicate(txt, voz, pitch=pitch, rate=rate, proxy=proxy).save(mp3)
    for i, sc in enumerate(esc):
        for k, (q, txt) in enumerate(grupos(sc)):
            f = ruta(i, k)
            if not q or (os.path.exists(f) and not force): continue
            voz, pitch, rate = PERS[q]; mp3 = f[:-4] + '.mp3'
            for intento in range(5):
                try: asyncio.run(uno(txt, voz, pitch, rate, mp3)); break
                except Exception as ex: print(i, k, 'reintento', intento, type(ex).__name__, flush=True); time.sleep(3 + 3 * intento)
            else: raise SystemExit(f'edge-tts falló en {i} {k}')
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', mp3, '-ar', '24000', '-ac', '1', f], check=True); os.remove(mp3)
            print(i, k, q, voz, flush=True)

elif modo == 'unir':
    for i, sc in enumerate(esc):
        out = os.path.join(folder, 'audio2', f'a{i:02d}.wav')
        if os.path.exists(out) and not force: continue
        gs = grupos(sc); norm = []
        for k, (q, _) in enumerate(gs):
            f = ruta(i, k); n = f[:-4] + '_n.wav'
            if not os.path.exists(f): raise SystemExit(f'falta {f}')
            # recorta silencios, iguala volumen y deja un respiro: más largo cuando cambia quien habla
            pausa = 0.12 if k + 1 == len(gs) else (0.32 if gs[k + 1][0] != q else 0.15)
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-af',
                            'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,'
                            f'loudnorm=I=-20:TP=-2:LRA=9,apad=pad_dur={pausa}', '-ar', '24000', '-ac', '1', n], check=True)
            norm.append(n)
        lst = os.path.join(seg_dir, f'l{i:02d}.txt'); open(lst, 'w').write(''.join(f"file '{os.path.basename(n)}'\n" for n in norm))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c:a', 'pcm_s16le', out], check=True)
        print(i, len(gs), 'tramos ->', out, flush=True)
        if os.path.exists(out + '.trim'): os.remove(out + '.trim')
