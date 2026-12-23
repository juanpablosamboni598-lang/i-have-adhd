import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
a = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout, np.float32)
m = WhisperModel('small', compute_type='int8')
segs,_ = m.transcribe(a, language='es', word_timestamps=True)
W=[[w.word.strip(), round(w.start,2), round(w.end,2)] for s in segs for w in s.words]
json.dump(W, open(sys.argv[2],'w'), ensure_ascii=False)
print(' '.join(f'{i}:{w}@{a}' for i,(w,a,b) in enumerate(W)))
