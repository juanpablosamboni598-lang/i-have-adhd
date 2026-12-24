"""Recorta las pausas de la voz, la acelera sin cambiar el tono y abre el hueco musical y el silencio del giro."""
import subprocess, re, os
H=os.path.dirname(os.path.abspath(__file__)); src=f'{H}/voz_will_orig.mp3'; TEMPO=1.15; MAX=0.30
HUECOS={52.3:2.9, 68.2:1.15, 45.3:0.45, 46.8:0.6}     # segundo del original (dentro de una pausa) -> pausa deseada tras acelerar
log=subprocess.run(['ffmpeg','-hide_banner','-i',src,'-af','silencedetect=-38dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
S=list(zip(map(float,re.findall(r'silence_start: ([\d.]+)',log)),map(float,re.findall(r'silence_end: ([\d.]+)',log))))
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-f','f32le','-ac','1','-ar','44100','-'],capture_output=True).stdout
import numpy as np
x=np.frombuffer(raw,np.float32); out=[]; p=0; n=0; hechos=set()
for a,b in S:
    d=MAX
    for k,v in HUECOS.items():
        if a-0.05<=k<=b+0.05: d=v*TEMPO; hechos.add(k); print('hueco',k,'en',round((n+int(a*44100)-p)/44100/TEMPO,2))
    a2=a+min(d,b-a)/2; b2=b-min(d,b-a)/2; extra=max(0,d-(b-a))
    seg=x[p:int(a2*44100)].copy(); out+= [seg,np.zeros(int(extra*44100),np.float32)]; n+=len(seg)+int(extra*44100); p=int(b2*44100)
out.append(x[p:]); assert hechos==set(HUECOS),(hechos,S)
y=np.concatenate(out)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','1','-ar','44100','-i','-','-af',f'atempo={TEMPO}','-b:a','192k',f'{H}/voz_will.mp3'],input=y.tobytes(),check=True)
print('dur',len(y)/44100/TEMPO)
