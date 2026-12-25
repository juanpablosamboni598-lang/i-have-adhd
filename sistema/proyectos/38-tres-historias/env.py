import sys,json,numpy as np,wave
for h in sys.argv[1:]:
    w=wave.open(f'{h}/voz.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768;x=x.reshape(-1,w.getnchannels()).mean(1);n=w.getframerate()//120
    e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1));json.dump([round(float(v),3) for v in e/np.percentile(e,99)],open(f'{h}/env.json','w'))
