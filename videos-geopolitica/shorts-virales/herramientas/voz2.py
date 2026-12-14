"""Voz expresiva: por cada línea genera 2 tomas (xvec con la muestra neutra + ICL con la muestra de la emoción de la línea, campo 'emo').
Las muestras NO están en el repo: /home/user/voz/refs.json -> {emo: [wav, texto exacto]}.
Uso: qwen-venv/bin/python voz2.py <carpeta>  -> <carpeta>/voz/cand/lNN_{xv,icl}.wav ; luego elegir_voz.py elige."""
import sys, os, json, time, torch, numpy as np, soundfile as sf
from qwen_tts import Qwen3TTSModel
F = sys.argv[1]; G = json.load(open(os.path.join(F, 'guion.json')))
VD = os.environ.get('VOZDIR', '/home/user/voz'); R = json.load(open(os.path.join(VD, 'refs.json')))
C = os.path.join(F, 'voz', 'cand'); os.makedirs(C, exist_ok=True)
torch.set_num_threads(int(os.environ.get('HILOS', '4')))
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map='cpu', dtype=torch.float32, attn_implementation='eager')
def recorta(a, sr, thr=0.012):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx): return a
    return a[max(0, idx[0] - int(.03 * sr)): idx[-1] + int(.08 * sr)]
for i, l in enumerate(G['lineas']):
    e = l.get('emo', 'narr'); esperado = len(l['t'].split()) / 2.5 + 1.0
    tomas = [('xv', 'narr', True, 1234), ('icl', e if e != 'narr' else 'intriga', False, 77)]
    for nom, ref, xv, seed in tomas:
        out = os.path.join(C, f'l{i:02d}_{nom}.wav')
        if os.path.exists(out): continue
        wav, txt = R[ref]; t0 = time.time()
        for k in range(4):
            torch.manual_seed(seed + k)
            w, sr = m.generate_voice_clone(text=l['t'], language='Spanish', ref_audio=os.path.join(VD, wav),
                ref_text='' if xv else txt, x_vector_only_mode=xv, max_new_tokens=int(esperado * 2.2 * 12) + 24)
            a = recorta(np.asarray(w[0], dtype=np.float32), sr)
            if esperado * 0.45 <= len(a) / sr <= esperado * 1.8: break
            print(i, nom, 'duración rara, repito', round(len(a) / sr, 1), flush=True)
        sf.write(out, a, sr); print(i, nom, ref, round(len(a) / sr, 2), 's', round(time.time() - t0), 's', flush=True)
