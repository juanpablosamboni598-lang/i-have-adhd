"""mezcla.py <historia>: voz + música propia + efectos (biblioteca vidIQ, propios y sintetizados) → audio.wav a −14 LUFS. Con la imagen, final.mp4."""
import sys,json,re,importlib;from son import *
h=sys.argv[1];D=json.load(open(f'{h}/config.json'))['dur'];n=int(D*SR);A37='../37-shackleton/sfx/';K={}
def ruidos(d,a,b,s=1): return filt(R.normal(0,1,(int(d*SR),2)),[a,b],'band')*s
def sirena(d): t=np.arange(int(d*SR))/SR;f=np.where((t%.74)<.37,622,466).astype(float);f=np.convolve(f,np.ones(300)/300,'same');p=2*np.pi*np.cumsum(f)/SR;y=np.tanh(2.2*(np.sin(p)+.45*np.sin(2*p)+.3*np.sin(3*p)));return filt(np.repeat(filt(y,2600)[:,None],2,1),260,'high')
def cohete(d): t=np.arange(int(d*SR))/SR;y=ruidos(d,35,900,2.2)*(1+.35*np.sin(2*np.pi*11*t+np.sin(23*t)))[:,None]+ruidos(d,1500,6000,.22);return np.tanh(y)*np.minimum(1,t/.12)[:,None]
def lluvia(d): return ruidos(d,900,9000,.8)*(1+.12*np.sin(np.arange(int(d*SR))/SR*2.1))[:,None]+ruidos(d,120,500,.3)
def motor(d): t=np.arange(int(d*SR))/SR;f=46+2*np.sin(t*2.3);p=2*np.pi*np.cumsum(f)/SR;y=np.tanh(3*(np.sin(p)+.7*np.sin(2*p+.4)+.5*np.sin(3.02*p)))*(1+.3*np.sin(p/2));return np.repeat(filt(y,900)[:,None],2,1)+ruidos(d,200,1600,.15)
def tvoff(d=.6): t=np.arange(int(d*SR))/SR;return np.repeat((np.sin(2*np.pi*(9000*np.exp(-t*9)+60)*t)*np.exp(-t*7)*.5+filt(R.normal(0,1,len(t)),3000,'high')*np.exp(-t*30))[:,None],2,1)
def linea(d): t=np.arange(int(d*SR))/SR;return np.repeat(np.sin(2*np.pi*1000*t)[:,None],2,1)
SY=dict(sirena=sirena,cohete=cohete,lluvia=lluvia,motor=motor,tvoff=tvoff,linea=linea)
def son_(f):
    if f not in K: y=lee(A37+f[3:]+'.wav') if f.startswith('37/') else lee(f'sfx/{f}.wav');K[f]=y/np.abs(y).max()
    return K[f]
def capa(L):
    """L = [archivo, t, ganancia, {al:'ini'|'max', de: s desde, d: duración, ent, sal: fundidos, pan, lp, hp, r: velocidad, inv}]"""
    X=Pista(D)
    for f,t,g,*o in L:
        o=o[0] if o else {}
        y=SY[f](o['d']).astype(np.float32) if f in SY else son_(f)
        if f in SY: y=y/np.abs(y).max()
        if o.get('r'): m=np.arange(int(len(y)/o['r']))*o['r'];i=np.minimum(m.astype(int),len(y)-2);z=(m-i)[:,None];y=y[i]*(1-z)+y[i+1]*z
        if o.get('inv'): y=y[::-1]
        y=y[int(o.get('de',0)*SR):]
        if 'd' in o and f not in SY:
            q=int(o['d']*SR);q=min(q,len(y)) if len(y)<1.2*SR else q          # los cortos no se repiten
            while len(y)<q: c=int(.5*SR);w=np.linspace(0,1,c)[:,None];y=np.concatenate([y[:-c],y[-c:]*(1-w)+y[:c]*w,y[c:]])
            y=y[:q]
        y=y.copy();a=int(o.get('ent',.004)*SR);b=min(int(o.get('sal',.06)*SR),len(y)-1);y[:a]*=np.linspace(0,1,a)[:,None];y[-b:]*=np.linspace(1,0,b)[:,None]
        if 'lp' in o: y=filt(y,o['lp'])
        if 'hp' in o: y=filt(y,o['hp'],'high')
        if o.get('al')=='max': e=np.abs(y).mean(1);hh=441;e=e[:len(e)//hh*hh].reshape(-1,hh).mean(1);t-=np.argmax(e)*hh/SR
        X.pon(y,t,g,o.get('pan',0))
    return X.x[:n]
def lufs(x): 
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode();s=r[r.rindex('Summary'):];return [float(re.search(k+r':\s+(-?[\d.]+)',s)[1]) for k in ('I','LRA','Peak')]
if __name__=='__main__':
    m=importlib.import_module('sfx_'+h);v=lee(f'{h}/voz.wav')[:n];v=np.concatenate([v,np.zeros((n-len(v),2),np.float32)]);mu=lee(f'{h}/musica.wav')[:n];mu=np.concatenate([mu,np.zeros((n-len(mu),2),np.float32)])
    e=np.abs(v).mean(1);k=441;e=np.sqrt((e[:n//k*k].reshape(-1,k)**2).mean(1));e=np.clip(e/np.percentile(e,90),0,1);a=0;E=[]
    for q in e: a=(.72 if q>a else .965)*a+(1-(.72 if q>a else .965))*q;E.append(a)
    E=np.interp(np.arange(n),np.arange(len(E))*k,np.clip(np.array(E)*1.25,0,1)).astype(np.float32)[:,None]
    s=capa(m.S);s=s+sala(s,1.4,.10,seco=0);G=curva(m.MU,n);mu=mu-filt(mu,[1100,3600],'band')*.45*E                # hueco para la voz
    x=v*1.0+mu*G*(1-.56*E)+s*m.SFX*(1-.32*E);x=x*10**(curva(m.DIN,n)/20);i,_,_=lufs(x);x*=10**((-14-i)/20)
    for _ in range(2): p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.70:attack=3:release=60:level=false','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout;y=np.frombuffer(p,np.float32).reshape(-1,2);i,l,pk=lufs(y);x=x*10**((-14-i)/20)
    guarda(y,f'{h}/audio.wav');b=lambda z:round(lufs(z)[0],1);print(h,'LUFS',i,'LRA',l,'pico',pk,'| voz',b(v),'música',b(mu*G*(1-.56*E)),'sfx',b(s*m.SFX))
