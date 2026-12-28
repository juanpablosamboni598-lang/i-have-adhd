"""Voces inventadas desde una descripción (Qwen3-TTS VoiceDesign, local y gratis; no clona a nadie).
Uso: python voz_disenada.py <voces.json> <lineas.json> <carpeta_salida> [semillas=2] [ids separados por coma]
Escribe <salida>/<id>_<semilla>.wav. Reanuda: no repite los que ya existen."""
import sys, os, json, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
V, L, O = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))['lineas'], sys.argv[3]
N = int(sys.argv[4]) if len(sys.argv) > 4 else 2; ids = set(sys.argv[5].split(',')) if len(sys.argv) > 5 else None
os.makedirs(O, exist_ok=True); torch.set_num_threads(int(os.environ.get('HILOS', '4')))
import glob                                                    # si el modelo ya se bajo, se usa la copia local y no se pide nada a internet
K = sorted(glob.glob(os.path.expanduser('~/.cache/huggingface/hub/models--Qwen--Qwen3-TTS-12Hz-1.7B-VoiceDesign/snapshots/*/model.safetensors')))
m = Qwen3TTSModel.from_pretrained(os.path.dirname(K[-1]) if K else 'Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign', device_map='cpu', dtype=torch.float32, attn_implementation='eager')
for s in range(N):
    for l in L:
        if ids and l['id'] not in ids: continue
        out = f"{O}/{l['id']}_{s}.wav"
        if os.path.exists(out): continue
        torch.manual_seed(100 + s); t = time.time()
        w, sr = m.generate_voice_design(text=l['t'], language='Spanish', instruct=V[l['q']] + ' ' + l.get('e', ''), max_new_tokens=90)
        sf.write(out, w[0], sr); print(out, round(len(w[0]) / sr, 2), 's en', round(time.time() - t), flush=True)
