"""Sustituto minimo (solo write) para cuando no esta instalado soundfile."""
import wave, numpy as np
def write(f, x, sr, subtype=None):
    x = np.asarray(x); x = x[:, None] if x.ndim == 1 else x
    w = wave.open(str(f), 'wb'); w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
