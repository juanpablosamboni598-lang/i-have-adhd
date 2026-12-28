"""Voces de secundarios inventadas desde una descripción (Qwen3-TTS VoiceDesign, local y gratis; no imitan a nadie).
Uso: python voz_inventada.py <guion.json> <voces.json> <salida> [semillas]"""
import sys, os, json, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
G, V, O = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]; SE = [int(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '1').split(',')]; os.makedirs(O, exist_ok=True); torch.set_num_threads(4)
m = Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign', device_map='cpu', dtype=torch.float32, attn_implementation='eager')
for s in SE:
    for l in G:
        f = f"{O}/{l['id']}_{s}.wav"
        if l['quien'] not in V or os.path.exists(f): continue
        torch.manual_seed(s); w, sr = m.generate_voice_design(text=l['texto'], language='Spanish', instruct=f"{V[l['quien']]} Dicho en tono: {l['emocion']}.", max_new_tokens=90); sf.write(f, w[0], sr); print(l['id'], s, round(len(w[0])/sr, 2), flush=True)
