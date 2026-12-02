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
force = os.environ.get('FORCE') == '1'

if modo == 'narr':
    import torch, soundfile as sf
    from qwen_tts import Qwen3TTSModel
    sys.path.insert(0, here)
    torch.set_num_threads(int(os.environ.get('THREADS', '4')))
    src = open(os.path.join(here, 'mivoz.py')).read()
    VOCES = {}; exec(src[src.index('VOCES = {'):src.index('VOZ = os.environ')], {'os': os, 'here': here}, ns := {}); VOCES = ns['VOCES']
    m = Qwen3TTSModel.from_pretrained(f"Qwen/Qwen3-TTS-12Hz-{os.environ.get('MODEL', '1.7B')}-Base", device_map='cpu', dtype=torch.float32, attn_implementation='eager')
    for i, sc in enumerate(esc):
        REF, REFTXT = VOCES[f"marco3_{sc.get('voz', 'narr')}"]
        for k, (q, txt) in enumerate(grupos(sc)):
            f = ruta(i, k)
            if q or (os.path.exists(f) and not force): continue
            t0 = time.time()
            w, sr = m.generate_voice_clone(text=txt, language='Spanish', ref_audio=REF, ref_text=REFTXT, x_vector_only_mode=False)
            sf.write(f, w[0], sr); print(i, k, 'narr', round(len(w[0]) / sr, 1), 's en', round(time.time() - t0), 's', flush=True)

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
