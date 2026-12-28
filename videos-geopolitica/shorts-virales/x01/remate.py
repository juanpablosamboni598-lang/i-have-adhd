import json,torch,numpy as np,soundfile as sf
from qwen_tts import Qwen3TTSModel
VD='/home/user/voz';R=json.load(open(VD+'/refs.json'));torch.set_num_threads(4)
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base",device_map='cpu',dtype=torch.float32,attn_implementation='eager')
for e in ('emo','burla'):
    for j,t in enumerate(('¡Pues zumba!','¡Pues... zuuumba!')):
        for s in (5,9):
            torch.manual_seed(s);w,sr=m.generate_voice_clone(text=t,language='Spanish',ref_audio=f'{VD}/{R[e][0]}',ref_text=R[e][1],x_vector_only_mode=False,max_new_tokens=50)
            a=np.asarray(w[0],np.float32);i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-600):i[-1]+1500];sf.write(f'x01/voz/cand/tf52c0a_{e}{j}{s}.wav',a,sr);print(e,j,s,len(a)/sr,flush=True)
