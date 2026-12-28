"""Efectos hechos con codigo (sin licencias). Uso: python sonido/efectos.py CARPETA  escribe los 7 sonidos de base.
Cambiar tono +-5 % y semilla en cada uso. Colocar el pico en el cuadro del contacto."""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR=48000; R=np.random.default_rng(7)
t=lambda d:np.arange(int(d*SR))/SR
def filt(x,a,b=None):
    s=butter(2,[a,b],"band",fs=SR,output="sos") if b else butter(2,a,"low",fs=SR,output="sos")
    return sosfilt(s,x)
def cola(x,d=.5,mix=.2):                      # sala corta
    n=t(d); ir=R.standard_normal(len(n))*np.exp(-n*7/d); w=np.convolve(x,ir)[:len(x)+len(n)]
    y=np.pad(x,(0,len(w)-len(x))); return y+mix*w*np.abs(x).max()/np.abs(w).max()
def golpe(f=95,d=.22,brillo=900):             # cerrojo, choque, mazo
    n=t(d); return np.sin(2*np.pi*(f*n+f*.06*(1-np.exp(-n*30))))*np.exp(-n*18)+.5*filt(R.standard_normal(len(n)),brillo)*np.exp(-n*35)
def clic(d=.06): n=t(d); return filt(R.standard_normal(len(n)),1800,6000)*np.exp(-n*90)
def whoosh(d=.35,a=300,b=4000):               # sube y baja en bloques de 10 ms
    n=t(d); x=R.standard_normal(len(n)); y=np.zeros(len(n)); h=480
    for i in range(0,len(n),h):
        f=a+(b-a)*np.sin(np.pi*i/len(n)); y[i:i+h]=filt(x[max(0,i-960):i+h],f*.6,min(f*1.5,20000))[-len(x[i:i+h]):]
    return y*np.sin(np.pi*n/d)**2
def nota(f,d=1.2):                            # caja de musica
    n=t(d); return sum(a*np.sin(2*np.pi*f*k*n)*np.exp(-n*q) for k,a,q in((1,1,3),(2,.35,5),(4.1,.12,12)))*np.minimum(n/.004,1)
def dron(f=73.4,d=10):                        # tension: re + la, sin tercera
    n=t(d); x=sum(a*np.sin(2*np.pi*f*k*n+p) for k,a,p in((1,1,0),(1.004,.6,1),(1.5,.45,2),(2,.35,3)))
    return x*np.minimum(n/.6,1)*np.minimum((d-n)/.05,1)
def cristal(d=.8):
    n=t(d); return sum(np.sin(2*np.pi*f*n)*np.exp(-n*R.uniform(8,30)) for f in R.uniform(2200,9000,14))/6+filt(R.standard_normal(len(n)),3000,12000)*np.exp(-n*14)
def subida(d=1.2): n=t(d); return filt(R.standard_normal(len(n)),300,5000)*(n/d)**3
def a_nivel(x,voz_rms_db=-17,rel=-12):        # pico RMS de 40 ms, relativo a la voz
    e=np.sqrt(np.convolve(x**2,np.ones(1920)/1920,"same").max()); return x*10**((voz_rms_db+rel)/20)/e
if __name__=="__main__":
    import sys,os; O=sys.argv[1] if len(sys.argv)>1 else "."; os.makedirs(O,exist_ok=True)
    for n,x in dict(golpe=cola(golpe()),clic=clic(),whoosh=whoosh(),nota=nota(587.3),dron=dron(),cristal=cola(cristal()),subida=subida()).items():
        y=a_nivel(x); assert np.isfinite(y).all(); sf.write(f"{O}/{n}.wav",y,SR); print(n,round(len(y)/SR,2),"pico",round(20*np.log10(abs(y).max()),1))
