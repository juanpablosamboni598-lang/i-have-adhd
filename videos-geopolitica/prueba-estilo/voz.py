"""Voces de la prueba (quedan en $PRUEBA_TMP/voz, nunca en el repo).
qwen-venv:  HF_HUB_OFFLINE=1 QWEN_PATH=... python voz.py narr   -> narrador: voz del dueño (clon autorizado por él para este canal), local
tts-venv:   python voz.py ramiro                                -> Don Ramiro: voz de stock de edge-tts (la misma de siempre, personaje G)
Mismos parámetros que tts/multivoz.py con VOZPRE=dueno. MIVOZ = carpeta con sr_*.wav."""
import os, sys
D = os.path.join(os.environ['PRUEBA_TMP'], 'voz'); os.makedirs(D, exist_ok=True)
GUION = 'No parpadees. Ese maniquí se mueve. Estaba a diez metros. Parpadeaste dos veces. Está a uno.' + (' Y te arden los ojos.' if os.environ.get('ARDEN') == '1' else '')
if sys.argv[1] == 'narr':
    import torch, soundfile as sf, numpy as np
    from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(4)
    m = Qwen3TTSModel.from_pretrained(os.environ['QWEN_PATH'], device_map='cpu', dtype=torch.float32, attn_implementation='eager')
    ref, sem = os.environ.get('REF', 'susp'), int(os.environ.get('SEMILLA', '1234')); torch.manual_seed(sem)
    w, sr = m.generate_voice_clone(text=GUION, language='Spanish', ref_audio=os.path.join(os.environ['MIVOZ'], f'sr_{ref}.wav'), ref_text='', x_vector_only_mode=True, max_new_tokens=230)
    sf.write(os.path.join(D, 'narrador.wav'), np.asarray(w[0], dtype=np.float32), sr)
else:
    import asyncio, edge_tts
    asyncio.run(edge_tts.Communicate('¿Otra vez jugando con Manolo?', 'es-MX-JorgeNeural', pitch='-11Hz', rate='-6%', proxy=os.environ.get('HTTPS_PROXY')).save(os.path.join(D, 'ramiro.mp3')))
