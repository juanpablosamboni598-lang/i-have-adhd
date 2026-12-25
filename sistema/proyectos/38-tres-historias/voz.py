"""voz.py <historia>: recorta pausas, deja los silencios de L, sube el tempo y guarda voz.wav + words.json."""
import json,subprocess,sys,numpy as np
h=sys.argv[1];SR=44100
C={'petrov':dict(TE=1.17,MAX=.20,FIN=1.6,L={3.8:.42,4.2:.3,6.3:.55,8.6:.28,14.0:.3,16.5:.32,18.5:.45,21.9:.35,23.2:.3,24.4:.3,25.7:.4,27.1:.55,32.4:.4,34.5:.4,36.2:.8,38.4:.3,40.6:.3,42.4:.45,46.4:.3,48.2:.4,50.4:.4,52.3:.5,57.2:.3,58.2:.3,60.0:.7,61.5:.6,63.0:.9,64.8:.75,66.6:.7,69.1:.5,70.3:.3,72.2:.55,75.0:.35,76.7:.6,79.2:.45,82.0:.6},
  F=[(16,'1983.'),(27,'Petrov.'),(47,'otro.'),(49,'otro.'),(102,'dice:'),(123,'minuto.'),(136,'sol.'),(155,'durmiendo...'),(81,'nuclear...'),(134,'satélite?')]),
 'alvarenga':dict(TE=1.18,MAX=.20,FIN=1.6,L={2.3:.45,4.7:.6,7.9:.6,10.1:.25,11.9:.3,16.8:.5,19.7:.3,21.8:.4,23.6:.45,27.0:.45,30.4:.35,32.8:.35,34.9:.3,36.9:.3,38.6:.6,39.3:.3,40.4:.9,42.2:.45,45.0:.3,46.3:.4,48.0:.55,50.4:.35,52.4:.5,55.6:.45,56.5:.4,58.0:.4,59.4:.4,60.7:.5,63.7:.5,65.0:.55,66.8:.25,68.2:.45,71.3:.3,73.5:.5,75.9:.4,78.3:.45,81.0:.35,83.7:.7,86.0:.4,88.6:.6},
  F=[(5,'días.'),(6,'Volvió'),(15,'después.'),(16,'Noviembre'),(18,'2012.'),(19,'Costa'),(21,'México.'),(40,'tormenta.'),(41,'Y'),(46,'calma...'),(53,'Solo'),(75,'crudas.'),(76,'Pasan'),(78,'meses.'),(81,'enferma.'),(82,'Pierde'),(84,'esperanza.'),(85,'Y'),(89,'solo.'),(90,'Y'),(91,'entonces,'),(94,'horizonte,'),(99,'salvado.'),(100,'Pero'),(109,'también.'),(110,'Para'),(118,'1'),(119,'5'),(120,'10'),(121,'15'),(122,'Hasta'),(132,'Tierra.'),(133,'Se'),(144,'Pacífico.'),(145,'Unos'),(152,'mentía.'),(153,'Pero'),(179,'días.'),(180,'Y')]),
 'lustig':dict(TE=1.17,MAX=.20,FIN=1.7,Z=[(7.4,8.75)],L={4.8:.45,8.0:.6,11.2:.35,15.2:.25,17.6:.35,19.7:.4,21.8:.45,24.0:.2,26.9:.4,28.2:.25,29.4:.3,31.3:.3,33.7:.4,35.2:.5,37.3:.35,39.4:.25,41.4:.35,43.1:.5,45.4:.45,48.2:.45,49.8:.6,51.9:.35,54.2:.5,56.0:.6,57.3:.45,59.5:.55,61.0:.25,63.0:.4,64.3:.6,67.0:.45,68.9:.6,70.6:.3,71.9:.25,73.7:.4,75.1:.55,77.4:.35,79.8:.65,81.8:.4,83.7:.7},
  F=[(19,'Victor'),(92,'Poisson.'),(94,'Poisson'),(108,'Poisson'),(135,'Poisson'),(111,'Porque'),(112,''),(119,'real.'),(144,'¿Y')])}[h]
TE,MAX,L=C['TE'],C['MAX'],C['L'];W=json.load(open(f'{h}/wo.json'))
for i,w in C['F']: W[i][0]=w
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{h}/voz_orig.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
x=x.copy()
for a,b in C.get('Z',[]): x[int(a*SR):int(b*SR)]=0
r=20*np.log10(np.sqrt((x[:len(x)//441*441].reshape(-1,441)**2).mean(1))+1e-6);q=r<-36;S=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=20: S.append((i/100,j/100))
        i=j
    else: i+=1
out=[];M=[];p=0.;n=0.;us=set()
for a,b in S+[(len(x)/SR,len(x)/SR)]:
    d=MAX
    for k,v in L.items():
        if a-.12<=k<=b+.12: d=v;us.add(k)
    d*=TE;e=a+min(d,b-a)/2;M.append((p,e,n));s=x[int(p*SR):int(e*SR)].copy();f=220
    if len(s)>2*f: s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
    out.append(s);n+=len(s)/SR;ex=max(0,d-(b-a));out.append(np.zeros(int(ex*SR),np.float32));n+=int(ex*SR)/SR;p=b-min(d,b-a)/2
print('sin usar',sorted(set(L)-us))
def T(t):
    for a,e,m in M:
        if t<=e: return round((m+max(0,t-a))/TE,3)
    return round(n/TE,3)
R=[]
for w,s,e in W:
    m=[b for a,b in S if a-.02<=s<=b]; s=m[0] if m else s; R.append([w,T(s),T(max(e,s+.08))])
json.dump(R,open(f'{h}/words.json','w'),ensure_ascii=False)
out.append(np.zeros(int(C['FIN']*TE*SR),np.float32))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',f'atempo={TE},highpass=f=70,equalizer=f=220:t=q:w=1.1:g=1.5,equalizer=f=3600:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-2:LRA=8','-ar',str(SR),f'{h}/voz.wav'],input=np.concatenate(out).astype(np.float32).tobytes(),check=True)
print(h,'dur',round(n/TE,2),'+fin');print(' '.join(f'{i}:{w}@{a:.2f}' for i,(w,a,b) in enumerate(R)))
