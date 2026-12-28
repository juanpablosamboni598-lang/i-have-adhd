"""Frases con la voz copiada de alguien que dio permiso ESCRITO O GRABADO para copiarla (Qwen3-TTS Base, local y gratis). Nunca de terceros.
Marco: su permiso cubre solo los canales jxseng y Quatoom. La muestra NO va al repo.
Uso: python voz_copiada.py muestra.wav "texto exacto de la muestra" guion.json SALIDA [tomas=3] [personaje=narrador] [ids por comas]
La muestra: 10-20 s limpios y con la emocion buscada (el modo con texto copia tambien la intencion)."""
import sys, os, json, glob, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
R, RT, G, O = sys.argv[1:5]; N = int((sys.argv + ['3'])[5]) if len(sys.argv) > 5 else 3; Q = sys.argv[6] if len(sys.argv) > 6 else 'narrador'; ids = set(sys.argv[7].split(',')) if len(sys.argv) > 7 else None
os.makedirs(O, exist_ok=True); torch.set_num_threads(int(os.environ.get('HILOS', '4'))); M = 'Qwen/Qwen3-TTS-12Hz-1.7B-Base'
K = sorted(glob.glob(os.path.expanduser('~/.cache/huggingface/hub/models--' + M.replace('/', '--') + '/snapshots/*/model.safetensors')))
m = Qwen3TTSModel.from_pretrained(os.path.dirname(K[-1]) if K else M, device_map='cpu', dtype=torch.float32, attn_implementation='eager')
P = m.create_voice_clone_prompt(ref_audio=R, ref_text=RT, x_vector_only_mode=os.environ.get('SOLO_TIMBRE') == '1')
for s in range(N):
    for l in json.load(open(G))['lineas']:
        f = f"{O}/{l['id']}_{s}.wav"
        if l['q'] != Q or (ids and l['id'] not in ids) or os.path.exists(f): continue
        torch.manual_seed(100 + s); w, sr = m.generate_voice_clone(text=l['t'], language='Spanish', voice_clone_prompt=P, max_new_tokens=110); sf.write(f, w[0], sr); print(f, round(len(w[0]) / sr, 2), flush=True)
