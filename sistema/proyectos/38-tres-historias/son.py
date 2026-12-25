"""son.py: instrumentos (piano Salamander, chelo, orquesta FluidR3, sintetizador), reverberación y mezcla en numpy."""
import numpy as np,subprocess,struct,glob,os,re,functools
from scipy.signal import fftconvolve,butter,sosfilt
SR=44100;NM='/home/user/tiktok-marcas/motorweb/node_modules/';R=np.random.default_rng(7)
def lee(p,ch=2,sr=SR): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch).astype(np.float32)
def guarda(x,p): 
    x=np.clip(x,-1,1);subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s24le',p],input=x.astype(np.float32).tobytes(),check=True)
N={'C':0,'Cs':1,'D':2,'Ds':3,'E':4,'F':5,'Fs':6,'G':7,'Gs':8,'A':9,'As':10,'B':11}
def nm(s): m=re.match(r'([A-G])(#|s)?(-?\d)',s);return N[m[1]+('s' if m[2] else '')]+12*(int(m[3])+1)
def hz(m): return 440*2**((m-69)/12)
def filt(x,f,t='low',o=2): return sosfilt(butter(o,np.clip(np.array(f)/(SR/2),1e-4,.99),t,output='sos'),x,axis=0).astype(np.float32)
class Mu:
    def __init__(s,D,ext,quita=''): s.S={nm(os.path.basename(f).replace(quita,'')):f for f in glob.glob(NM+D+'/*'+ext) if 'v2' not in f}; s.K={}
    def nota(s,m,d,v,rel=.35,at=0,ini=0):
        b=min(s.S,key=lambda k:abs(k-m))
        if b not in s.K: 
            y=lee(s.S[b]);y=y/np.abs(y).max();i=np.argmax(np.abs(y).max(1)>.02);s.K[b]=y[max(0,i-100):]
        y=s.K[b][int(ini*SR):];r=2**((m-b)/12);n=min(int((d+rel)*SR),int(len(y)/r)-2);p=np.arange(n)*r;i=p.astype(int);f=(p-i)[:,None].astype(np.float32);z=y[i]*(1-f)+y[i+1]*f
        e=np.ones(n,np.float32);k=int(rel*SR);k=min(k,n);e[-k:]*=np.linspace(1,0,k)**1.6
        if at: a=min(int(at*SR),n);e[:a]*=np.linspace(0,1,a)**1.3
        return z*e[:,None]*v
PI=Mu('@audio-samples/piano-velocity8/audio','.ogg','v8');CE=Mu('tonejs-instrument-cello-mp3','.mp3');VI=Mu('tonejs-instrument-violin-mp3','.mp3')
class Pista:
    def __init__(s,dur): s.x=np.zeros((int(dur*SR)+SR*6,2),np.float32)
    def pon(s,y,t,g=1,pan=0):
        if y.ndim==1: y=np.repeat(y[:,None],2,1)
        i=int(t*SR); 
        if i<0: y=y[-i:];i=0
        y=y[:max(0,len(s.x)-i)];s.x[i:i+len(y)]+=y*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)],np.float32)*1.414*g;return s
def piano(P,t,ms,d,v=.6,pan=None,suave=0):
    for k,m in enumerate(ms if hasattr(ms,'__iter__') else [ms]):
        y=PI.nota(m,d,v*(.94+.1*R.random()),rel=.6);  y=filt(y,min(16000,900+9000*v**1.3+m*18)) if not suave else filt(y,suave); P.pon(y,t+R.random()*.008+k*.006,1,(m-62)/45 if pan is None else pan)
def chelo(P,t,m,d,v=.5,at=.25,pan=-.15):
    """Sección: varias tomas del mismo sonido, desafinadas y descolocadas."""
    I=CE if m<72 else VI; x=0
    while x<d-.05:                                   # encadena arcos si la nota es larga
        dd=min(d-x,2.4)
        for k,(c,p,g) in enumerate(((0,pan,1),(.07,pan-.35,.6),(-.06,pan+.4,.6))): P.pon(I.nota(m+c,dd+.25,v*g,rel=.7,at=at if x==0 else .5),t+x+k*.018,1,p)
        x+=dd-.1 if dd==2.4 else dd
def osc(m,d,f='saw',det=0,ph=None):
    n=int(d*SR);t=np.arange(n)/SR;p=(hz(m)*2**(det/1200)*t+(R.random() if ph is None else ph))%1
    if f=='sen': return np.sin(2*np.pi*p).astype(np.float32)
    dt=hz(m)/SR; y=2*p-1; y-=np.where(p<dt,(p/dt)*2-(p/dt)**2-1,0)+np.where(p>1-dt,((p-1)/dt)**2+2*(p-1)/dt+1,0)
    if f=='saw': return y.astype(np.float32)
    q=(p+.5)%1;y2=2*q-1;y2-=np.where(q<dt,(q/dt)*2-(q/dt)**2-1,0)+np.where(q>1-dt,((q-1)/dt)**2+2*(q-1)/dt+1,0);return ((y-y2)*.8).astype(np.float32)
def env(n,a,d,s,r,dur):
    t=np.arange(n)/SR;e=np.where(t<a,t/max(a,1e-4),s+(1-s)*np.exp(-(t-a)/max(d,1e-3)));return (e*np.clip((dur+r-t)/r,0,1)**1.5).astype(np.float32)
def pluck(m,d=.22,v=.5,cut=2200,q=1):
    """Nota de arpegio analógico: dos sierras y filtro que se cierra."""
    n=int((d+.25)*SR);y=osc(m,n/SR+.01,'saw',-6)[:n]+osc(m,n/SR+.01,'pul',7)[:n]*.7;a=filt(y,cut);b=filt(y,cut*.28);w=np.exp(-np.arange(n)/SR/.07)[:,None] if a.ndim>1 else np.exp(-np.arange(n)/SR/.07);return (a*w+b*(1-w))*env(n,.003,.12,.35,.2,d)*v*.5
def pad(ms,d,v=.3,cut=900,a=.8,r=1.2,abre=0):
    n=int((d+r)*SR);L=np.zeros((n,2),np.float32)
    for m in ms:
        for k,(c,p) in enumerate(((-11,-.8),(-4,-.3),(5,.4),(12,.8))): y=osc(m,n/SR+.01,'saw',c)[:n];L+=np.stack([y*(1-p)/2,y*(1+p)/2],1)
    y=filt(filt(L,cut),cut*1.2)
    if abre: z=filt(L,abre);w=np.linspace(0,1,n)[:,None]**2;y=y*(1-w)+z*w
    return y*env(n,a,9,1,r,d)[:,None]*v/len(ms)**.6*.5
def sub(m,d,v=.6,a=.01,r=.2): n=int((d+r)*SR);y=osc(m,n/SR+.01,'sen',ph=0)[:n];return np.tanh(y*1.6)*env(n,a,9,1,r,d)*v*.7
def bajo(m,d,v=.6,cut=420): n=int((d+.08)*SR);y=osc(m,n/SR+.01,'saw',-5)[:n]+osc(m,n/SR+.01,'saw',6)[:n];return (filt(np.tanh(y),cut)*.8+osc(m-12 if m>40 else m,n/SR+.01,'sen',ph=0)[:n]*.6)*env(n,.004,.14,.55,.07,d)*v*.7
def bombo(v=1,f0=150,f1=44,d=.5): t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*(f1*t+(f0-f1)*.032*(1-np.exp(-t/.032))))*np.exp(-t/(d*.28))*v).astype(np.float32)
def latido(v=1): a=np.zeros(int(.62*SR),np.float32);x=filt(bombo(1,85,42,.34),260);a[:len(x)]+=x;i=int(.21*SR);a[i:i+len(x)]+=x*.62;return a*v*1.2
def platillo(d=.06,v=.3,f=7500): n=int(d*4*SR);return filt(R.normal(0,1,n),f,'high')*np.exp(-np.arange(n)/SR/d).astype(np.float32)*v*.4
def tic(v=.4,f=2600): n=int(.05*SR);t=np.arange(n)/SR;return ((np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.52*t))*np.exp(-t/.006)+filt(R.normal(0,.6,n),3500,'high')*np.exp(-t/.003)).astype(np.float32)*v
def sube(d,v=.4,f0=300,f1=9000):
    """Subida de ruido con filtro que se abre."""
    n=int(d*SR);x=R.normal(0,1,(n,2)).astype(np.float32);o=np.zeros_like(x);K=10
    for k in range(K): f=f0*(f1/f0)**(k/(K-1));w=np.exp(-((np.linspace(0,K-1,n)-k)**2)/1.1)[:,None];o+=filt(x,[f*.7,min(f*1.5,20000)],'band')*w
    return o*(np.linspace(0,1,n)**2.2)[:,None]*v
def golpe(v=1,d=3.2,m=26):
    n=int(d*SR);t=np.arange(n)/SR;y=np.sin(2*np.pi*(hz(m)*t+70*.05*(1-np.exp(-t/.05))))*np.exp(-t/(d*.32));z=filt(R.normal(0,1,(n,2)),[60,900],'band')*np.exp(-t/.22)[:,None]*1.1+filt(R.normal(0,1,(n,2)),3000,'high')*np.exp(-t/.05)[:,None]*.25;return (np.tanh(y*1.7)[:,None]*.8+z)*v*.8
def braam(m,d=2,v=.6):
    n=int((d+.8)*SR);y=sum(np.tanh(1.6*osc(m+o,n/SR+.01,'saw',c)[:n])*g for o,c,g in ((0,-9,1),(0,8,1),(12,4,.6),(7,-3,.4),(-12,0,.9)));a=filt(y,2200);b=filt(y,380);w=np.exp(-np.arange(n)/SR/.5);y=a*w+b*(1-w);return np.stack([y,np.roll(y,400)],1)*env(n,.02,1.1,.35,.8,d)[:,None]*v*.32
def sala(x,d=2.6,g=.3,pre=.02,osc_=5200,seco=1):
    n=int(d*SR);t=np.arange(n)/SR;ir=R.normal(0,1,(n,2))*np.exp(-t/(d/6.2))[:,None];ir=filt(filt(ir,osc_),180,'high');ir/=np.sqrt((ir**2).sum(0));y=np.stack([fftconvolve(x[:,k],ir[:,k])[:len(x)] for k in (0,1)],1);p=int(pre*SR);y=np.concatenate([np.zeros((p,2)),y])[:len(x)];return (x*seco+y*g).astype(np.float32)
def orquesta(E,dur,g=.5):
    """E = [(t, programa GM, nota, dur, vel, vol0, vol1)] con FluidR3 (MIT); crescendos por CC11."""
    P=sorted({e[1] for e in E});O=[]
    for c,p in enumerate(P):
        ch=c if c<9 else c+1;O+=[(0,-1,bytes([0xC0|ch,p])),(0,-1,bytes([0xB0|ch,7,110])),(0,-1,bytes([0xB0|ch,91,60]))]
        for t,q,m,d,v,a,b in E:
            if q!=p: continue
            O+=[(round(t*1000),1,bytes([0x90|ch,m,int(v)])),(round((t+d)*1000),0,bytes([0x80|ch,m,0]))]
            for k in range(13): O.append((round((t+d*k/12)*1000)-1,-1,bytes([0xB0|ch,11,int(a+(b-a)*k/12)])))
    O.sort(key=lambda e:(e[0],e[1]));o=b'\x00\xff\x51\x03\x0f\x42\x40';p=0
    def vl(x):
        b=[x&127];x>>=7
        while x: b.insert(0,(x&127)|128);x>>=7
        return bytes(b)
    for t,_,b in O: t=max(0,t);o+=vl(max(0,t-p))+b;p=max(p,t)
    o+=b'\x00\xff\x2f\x00';f=f'/tmp/claude-0/s/531101982630/scratchpad/o{os.getpid()}';open(f+'.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,1000)+b'MTrk'+struct.pack('>I',len(o))+o)
    subprocess.run(['fluidsynth','-ni','-g','.45','-R','1','-C','0','-r',str(SR),'-F',f+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f+'.mid','-q'],check=True,capture_output=True);y=lee(f+'.wav');os.remove(f+'.wav');os.remove(f+'.mid');n=int(dur*SR)+SR*6;z=np.zeros((n,2),np.float32);k=min(n,len(y));z[:k]=y[:k];return z*g
def curva(pts,n): t,v=zip(*pts);return np.interp(np.arange(n)/SR,t,v).astype(np.float32)[:,None]
