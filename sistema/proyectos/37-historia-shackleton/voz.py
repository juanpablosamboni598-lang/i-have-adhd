"""Voz: pausas cortas, silencios donde pide la historia, tempo 1.2; tiempos de palabra corregidos con el guion."""
import json,subprocess,re,numpy as np
SR=44100;TE=1.2;MAX=.22
GUION=json.load(open('guion.json')) ; W=json.load(open('wo.json')); assert len(GUION)==len(W),(len(GUION),len(W))
L={55.5:.95,107.8:.75,63.6:.35,93.9:.4,96.1:.4,105.5:.42,106.5:.5,109.4:.5,113.9:.45,20.7:.25,3.6:.3,22.6:.45}    # pausa del original que contiene ese segundo → pausa final (s)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voz_orig.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
h=441;r=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-6);q=r<-35;S=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=24: S.append((i/100,j/100))
        i=j
    else: i+=1
out=[];mapa=[];p=0.;n=0.;us=set()
for a,b in S+[(len(x)/SR,len(x)/SR)]:
    d=MAX
    for k,v in L.items():
        if a-.05<=k<=b+.05: d=v; us.add(k)
    d*=TE; e=a+min(d,b-a)/2; mapa.append((p,e,n)); s=x[int(p*SR):int(e*SR)].copy(); f=200; s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); out.append(s); n+=len(s)/SR
    ex=max(0,d-(b-a)); out.append(np.zeros(int(ex*SR),np.float32)); n+=int(ex*SR)/SR; p=b-min(d,b-a)/2
print('sin usar',set(L)-us)
def T(t):
    for a,e,n in mapa:
        if t<=e: return round((n+max(0,t-a))/TE,3)
    return round(n/TE,3)
ini=[b for a,b in S]
R=[]
for g,(w,s,e) in zip(GUION,W):
    m=[(a,b) for a,b in S if a-.02<=s<=b]                       # whisper adelanta el inicio dentro del silencio
    if m: s=m[0][1]
    R.append([g,T(s),T(max(e,s+.08))])
json.dump(R,open('words.json','w'),ensure_ascii=False)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',f'atempo={TE},loudnorm=I=-16:TP=-2:LRA=9','-ar',str(SR),'voz.wav'],input=np.concatenate(out).tobytes(),check=True)
print('dur',n/TE);print(' '.join(f'{i}:{w}@{a}' for i,(w,a,b) in enumerate(R)))
