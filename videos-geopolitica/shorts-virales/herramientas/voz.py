"""Narración con la voz clonada (Qwen3-TTS 1.7B Base, local y gratis). La muestra NO está en el repo: VOZREF=/home/user/voz/ref_narr.wav
Uso: qwen-venv/bin/python voz.py <carpeta>  -> <carpeta>/voz/lNN.wav (una por línea de guion.json). FORCE=1 rehace."""
import sys, os, json, time, torch, numpy as np, soundfile as sf
from qwen_tts import Qwen3TTSModel
F = sys.argv[1]; G = json.load(open(os.path.join(F, 'guion.json')))
REF = os.environ.get('VOZREF', '/home/user/voz/ref_narr.wav')
os.makedirs(os.path.join(F, 'voz'), exist_ok=True)
torch.set_num_threads(4)
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map='cpu', dtype=torch.float32, attn_implementation='eager')
def recorta(a, sr, thr=0.012):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx): return a
    return a[max(0, idx[0] - int(.03 * sr)): idx[-1] + int(.08 * sr)]
for i, l in enumerate(G['lineas']):
    out = os.path.join(F, 'voz', f'l{i:02d}.wav')
    if os.path.exists(out) and os.environ.get('FORCE') != '1': continue
    esperado = len(l['t'].split()) / 2.5 + 1.0
    t0 = time.time()
    for k in range(4):
        torch.manual_seed(1234 + k)
        w, sr = m.generate_voice_clone(text=l['t'], language='Spanish', ref_audio=REF, ref_text='', x_vector_only_mode=True,
                                       max_new_tokens=int(esperado * 2.2 * 12) + 24)
        a = recorta(np.asarray(w[0], dtype=np.float32), sr)
        if len(a) / sr <= esperado * 1.8: break
        print(i, 'muy larga, repito', round(len(a) / sr, 1), flush=True)
    sf.write(out, a, sr); print(i, round(len(a) / sr, 2), 's', round(time.time() - t0), 's |', l['t'][:40], flush=True)
