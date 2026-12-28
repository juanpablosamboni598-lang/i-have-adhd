"""Narrador por frase con la muestra autorizada del dueño (refs.json, fuera del repo): primero todas las tomas 'xv' y luego las 'icl'.
Uso: voz3.py <carpeta> [xv,icl] [ids]  -> /<carpeta>/voz/cand/<id>_{xv,icl}.wav. Reanuda."""
import sys,os,json,time,torch,numpy as np,soundfile as sf
from qwen_tts import Qwen3TTSModel
F=sys.argv[1];T=(sys.argv[2] if len(sys.argv)>2 else 'xv,icl').split(',');ids=set(sys.argv[3].split(',')) if len(sys.argv)>3 else None
G=json.load(open(F+'/guion.json'));VD='/home/user/voz';R=json.load(open(VD+'/refs.json'));C=F+'/voz/cand';os.makedirs(C,exist_ok=True);torch.set_num_threads(int(os.environ.get('HILOS','4')))
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base",device_map='cpu',dtype=torch.float32,attn_implementation='eager')
def rec(a,sr,thr=.012):
    i=np.where(np.abs(a)>thr)[0];return a[max(0,i[0]-int(.03*sr)):i[-1]+int(.08*sr)] if len(i) else a
for nom in T:
    for l in G['lineas']:
        if l['q']!='n' or (ids and l['id'] not in ids):continue
        out=f"{C}/{l['id']}_{nom}.wav"
        if os.path.exists(out):continue
        wav,txt=R['narr' if nom=='xv' else ('intriga' if l['emo']=='narr' else l['emo'])];esp=len(l['t'].split())/2.5+1;t0=time.time()
        for k in range(3):
            torch.manual_seed((1234 if nom=='xv' else 77)+k)
            w,sr=m.generate_voice_clone(text=l['t'],language='Spanish',ref_audio=f'{VD}/{wav}',ref_text='' if nom=='xv' else txt,x_vector_only_mode=nom=='xv',max_new_tokens=int(esp*26)+24)
            a=rec(np.asarray(w[0],dtype=np.float32),sr)
            if esp*.4<=len(a)/sr<=esp*1.8:break
        sf.write(out,a,sr);print(l['id'],nom,round(len(a)/sr,2),'s',round(time.time()-t0),flush=True)
