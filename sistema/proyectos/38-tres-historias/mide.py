import sys,glob,os,numpy as np;sys.path.insert(0,'.');from son import lee,SR
for f in sorted(glob.glob('sfx/*.wav')):
    x=np.abs(lee(f)).max(1);p=x.max();h=441;e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));i=np.argmax(x>.1*p)/SR;print(f"{os.path.basename(f)[:-4]:12s} dur {len(x)/SR:5.2f} pico {p:.2f} ini {i:4.2f} max {np.argmax(e)/100:5.2f} rms {20*np.log10(e.max()+1e-6):5.1f} |",end='\n' if hash(f)%1 else ' ')
