"""Mide el audio de un video o mezcla: volumen, palabras por minuto, pausas y tono de la voz.
Uso: python analisis/medidores/medir_audio.py ARCHIVO [idioma=es] [desde=0] [dura=60]     Requiere librosa, faster-whisper y ffmpeg.
Mide la mezcla entera: con musica fuerte, el tono y las pausas son aproximados. Para las guias se separo antes la voz con el modelo Kim_Vocal_2 (onnx)."""
import sys, re, subprocess, numpy as np, librosa
from faster_whisper import WhisperModel
A = sys.argv[1:] + [None, 'es', '0', '60'][len(sys.argv) - 1:]; f, lang, a, d = A[:4]; C = ['ffmpeg', '-hide_banner', '-ss', a, '-t', d, '-i', f]
e = subprocess.run(C + ['-af', 'ebur128=peak=true', '-vn', '-f', 'null', '-'], capture_output=True, text=True).stderr; print('LUFS', re.findall(r'I:\s+(-?[\d.]+)', e)[-1], '| pico', re.findall(r'Peak:\s+(-?[\d.]+)', e)[-1], 'dB')
y = np.frombuffer(subprocess.run(C + ['-v', 'error', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); D = len(y) / 16000
s, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(y, language=lang, word_timestamps=True, vad_filter=True, condition_on_previous_text=False); W = [w for g in s for w in g.words]
g = np.array([q.start - p.end for p, q in zip(W, W[1:])]); G = g[g >= .15]; ha = sum(w.end - w.start for w in W) + g[(g > 0) & (g < .15)].sum()
print(f'{len(W)} palabras en {D:.0f} s | {len(W) / D * 60:.0f} por minuto con pausas, {len(W) / ha * 60:.0f} sin ellas | habla {ha / D * 100:.0f} %')
if len(G): print(f'pausas: mediana {np.median(G):.2f} s, mayor {G.max():.2f} s')
f0 = librosa.pyin(y, fmin=65, fmax=500, sr=16000, frame_length=1024, hop_length=320)[0]; f0 = f0[~np.isnan(f0)]; print(f'tono: mediana {np.median(f0):.0f} Hz (p10 {np.percentile(f0, 10):.0f}, p90 {np.percentile(f0, 90):.0f})')
