import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8',cpu_threads=2)
for h in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{h}/audio.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);print(h,':',' '.join(s.text.strip() for s in m.transcribe(x,language='es')[0]))
