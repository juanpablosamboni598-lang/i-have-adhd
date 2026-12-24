"""Efectos de sonido sintetizados (propios, sin licencia de terceros)."""
import numpy as np, os
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR=44100; R=np.random.default_rng(7); D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'sfx'); os.makedirs(D,exist_ok=True)
t=lambda d: np.arange(int(d*SR))/SR
bp=lambda x,a,b: sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def g(n,x): x=x/np.abs(x).max()*0.9; x[-400:]*=np.linspace(1,0,400); wavfile.write(f'{D}/{n}.wav',SR,(np.stack([x,x],1)*32767).astype(np.int16))
a=t(.28); g('golpe',np.sin(2*np.pi*(60*a+18*(1-np.exp(-a*30))))*np.exp(-a*16)+.35*bp(R.standard_normal(a.size),900,5000)*np.exp(-a*60))
a=t(.7); g('brillo',sum(np.sin(2*np.pi*f*a+i) for i,f in enumerate((3136,4186,5274,7040)))*np.exp(-a*7)*np.minimum(a/.01,1)+.8*bp(R.standard_normal(a.size),5000,12000)*np.exp(-a*14))
a=t(.32); g('aire',bp(R.standard_normal(a.size),400,3500)*np.sin(np.pi*a/.32)**2)
a=t(.09); g('papel',bp(R.standard_normal(a.size),1500,8000)*np.exp(-a*55))
a=t(.45); g('roce',bp(R.standard_normal(a.size),1800,6000)*np.sin(np.pi*a/.45)*(1+.4*np.sin(2*np.pi*23*a)))
x=np.zeros(int(.4*SR))
for i in range(5):
    b=t(.04); k=int(i*.05*SR); x[k:k+b.size]+=bp(R.standard_normal(b.size),1200,6000)*np.exp(-b*130)
g('tecla',x)
a=t(1.1); g('timbre',(np.sin(2*np.pi*1480*a)+.7*np.sin(2*np.pi*1870*a)+.3*np.sin(2*np.pi*3010*a))*(.55+.45*np.sign(np.sin(2*np.pi*21*a)))*np.minimum((1.1-a)/.25,1)*np.minimum(a/.01,1))
