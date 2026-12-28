"""Narración con la voz de Marco (Qwen3-TTS Base, local y gratis). Permiso grabado para jxseng y Quatoom.
Uso: python voz_marco.py <guion.json> <muestra.wav> "<texto de la muestra>" <salida> [ids] [semillas]"""
import sys, os, json, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
G, REF, TXT, O = json.load(open(sys.argv[1])), *sys.argv[2:5]; ids = set(sys.argv[5].split(',')) if len(sys.argv) > 5 and sys.argv[5] else None; SE = [int(x) for x in (sys.argv[6].split(',') if len(sys.argv) > 6 else ['1'])]
os.makedirs(O, exist_ok=True); torch.set_num_threads(4); m = Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-Base', device_map='cpu', dtype=torch.float32, attn_implementation='eager'); p = m.create_voice_clone_prompt(ref_audio=REF, ref_text=TXT)
for l in G:
    if l['quien'] != 'xeno' or (ids and l['id'] not in ids): continue
    for s in SE:
        f = f"{O}/{l['id']}_{s}.wav"
        if os.path.exists(f): continue
        torch.manual_seed(s); t = time.time(); w, sr = m.generate_voice_clone(text=l['texto'], language='Spanish', voice_clone_prompt=p, max_new_tokens=130); sf.write(f, w[0], sr); print(l['id'], s, round(len(w[0])/sr, 2), 's en', round(time.time()-t), flush=True)
