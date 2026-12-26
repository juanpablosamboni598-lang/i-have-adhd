import sys,glob,os,json,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
for f in sorted(glob.glob(sys.argv[1]+'/*.wav')):
    a,sr=sf.read(f,dtype='float32'); i=np.where(np.abs(a)>.02)[0]; a=a[max(0,i[0]-600):i[-1]+1500] if len(i) else a
    b=np.interp(np.arange(0,len(a),sr/16000),np.arange(len(a)),a).astype(np.float32)
    s,_=m.transcribe(b,language='es'); print(os.path.basename(f)[:-4],round(len(a)/sr,2),' '.join(x.text for x in s),flush=True)
