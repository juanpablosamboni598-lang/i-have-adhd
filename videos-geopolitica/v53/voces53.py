"""v53 · voces: lee v52/lineas.json (de guion.py) y escribe v52/audio/lNNN.wav (24 kHz mono) + v52/audio/duraciones.json.
Narrador (N): Qwen3-TTS 1.7B Base con la muestra marco3_narr (voz de Marco, con permiso), solo huella de voz (XVEC=1),
velocidad natural; es la configuración que aprobó el dueño el 11 dic (VOZUNICA=1 TONOS=0 PROSODIA=0).
Personajes: edge-tts con las voces de PERS en tts/multivoz.py (X Gonzalo, S Salomé, MT Jorge, K Sebastián).
Uso (qwen-venv): python voces52.py   ·   FORCE=1 rehace todo; SOLO=N|P hace solo narrador o personajes.
"""
import os, sys, json, time, subprocess, asyncio
import numpy as np, soundfile as sf
here = os.path.dirname(os.path.abspath(__file__)); raiz = os.path.dirname(here)
L = json.load(open(os.path.join(here, 'lineas.json')))
out = os.path.join(here, 'audio'); os.makedirs(out, exist_ok=True)
FORCE = os.environ.get('FORCE') == '1'; SOLO = os.environ.get('SOLO', '')
SR = 24000
PERS = {'X': ('es-CO-GonzaloNeural', '+14Hz', '+4%'), 'S': ('es-CO-SalomeNeural', '+12Hz', '+6%'),
        'MT': ('es-MX-JorgeNeural', '+18Hz', '+12%'), 'K': ('es-VE-SebastianNeural', '+6Hz', '+6%'), 'MA': ('es-US-PalomaNeural', '-2Hz', '+0%')}
REF = os.path.join(raiz, 'tts', 'amigo', 'ref3_narr.wav')
REFTXT = ('Imagina que mañana te despiertas y todo es diferente. La luz entra por la ventana, el café huele igual que siempre, '
          'pero algo no encaja. Bajas a la cocina. Tu mamá está preparando el desayuno, como cada mañana. Tu perro mueve la cola. '
          'Tu hermano te roba la última galleta. Todo parece normal. Pero no lo es.')

def ruta(i): return os.path.join(out, f'l{i:03d}.wav')
def recorta(a, umbral=0.012):
    """Quita silencio al inicio y al final (deja 50 ms y 250 ms, como LEAD/TAIL de v47)."""
    env = np.convolve(np.abs(a), np.ones(240) / 240, 'same'); idx = np.where(env > umbral)[0]
    if len(idx) == 0: return a
    return a[max(0, idx[0] - int(0.05 * SR)): min(len(a), idx[-1] + int(0.25 * SR))]

def narrador():
    import torch
    from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(int(os.environ.get('THREADS', '4')))
    m = Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-Base', device_map='cpu', dtype=torch.float32, attn_implementation='eager')
    for i, l in enumerate(L):
        if l['who'] != 'N' or (os.path.exists(ruta(i)) and not FORCE): continue
        t0 = time.time(); txt = l['txt']
        esperado = len(txt.split()) / 2.4 + 1.0
        for intento in range(3):   # límite por frase: a veces el modelo no se detiene (v40)
            torch.manual_seed(1234 + intento)
            w, sr = m.generate_voice_clone(text=txt, language='Spanish', ref_audio=REF, ref_text=REFTXT, x_vector_only_mode=True,
                                           max_new_tokens=int(esperado * 2.2 * 12) + 24)
            if len(w[0]) / sr <= esperado * 2.0: break
            print(i, 'demasiado larga, repito', flush=True)
        a = np.asarray(w[0], dtype=np.float32)
        if sr != SR:
            a = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a).astype(np.float32)
        sf.write(ruta(i), recorta(a), SR)
        print(i, 'N', round(len(a) / SR, 1), 's en', round(time.time() - t0), 's |', txt[:40], flush=True)

def personajes():
    import edge_tts
    proxy = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    async def uno(txt, voz, pitch, rate, mp3):
        await edge_tts.Communicate(txt, voz, pitch=pitch, rate=rate, proxy=proxy).save(mp3)
    for i, l in enumerate(L):
        if l['who'] == 'N' or (os.path.exists(ruta(i)) and not FORCE): continue
        voz, pitch, rate = PERS[l['who']]
        mp3 = ruta(i)[:-4] + '.mp3'
        asyncio.run(uno(l['txt'], voz, pitch, rate, mp3))
        a = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp3, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
        sf.write(ruta(i), recorta(np.frombuffer(a, np.float32)), SR); os.remove(mp3)
        print(i, l['who'], '|', l['txt'][:40], flush=True)

if SOLO != 'N': personajes()
if SOLO != 'P': narrador()
dur = {i: round(sf.info(ruta(i)).duration, 3) for i in range(len(L)) if os.path.exists(ruta(i))}
json.dump(dur, open(os.path.join(out, 'duraciones.json'), 'w'))
print('listo', len(dur), 'de', len(L), 'líneas,', round(sum(dur.values()), 1), 's de voz')
