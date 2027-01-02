"""Música y sonidos propios (síntesis) + mezcla. Los efectos de archivo son CC0 y se anotan en licencias.csv."""
import numpy as np, soundfile as sf, librosa, subprocess, os
from scipy.signal import butter, sosfilt
SR = 48000; rng = np.random.default_rng(7)
def filtro(x, t, f): return sosfilt(butter(3, f, t, fs=SR, output='sos'), x)
def nota(f, d, tipo='marimba'):
    t = np.arange(int(d*SR))/SR; s = lambda k, a, c: a*np.sin(2*np.pi*f*k*t)*np.exp(-t*c)
    if tipo == 'marimba': y = s(1, 1, 7) + s(3.93, .28, 18) + s(9.2, .08, 40)
    elif tipo == 'pizz': y = sum(s(k, 1/k**1.3, 7 + 3*k) for k in range(1, 9))
    elif tipo == 'caja': y = s(1, 1, 3.2) + s(2.0, .25, 5) + s(5.4, .12, 14)   # cajita de música
    elif tipo == 'colchon': e = np.minimum(1, t/.5)*np.minimum(1, (d-t)/.6); y = e*sum(np.sin(2*np.pi*f*k*t*(1+q))/k**1.8 for k in (1, 2, 3) for q in (-.0016, .0019))*.5
    elif tipo == 'bajo': y = s(1, 1, 3.5) + s(2, .3, 6)
    k = min(len(y), 240); y[:k] *= np.linspace(0, 1, k); return y
hz = lambda m: 440*2**((m-69)/12)
def pon(b, y, t, db=0): i = int(t*SR); n = min(len(y), len(b)-i); b[i:i+n] += y[:n]*10**(db/20) if n > 0 and i >= 0 else 0
def musica(dur, tramos):
    """tramos: [(inicio, fin, estilo)] estilo = travieso | triste | tenso | feliz"""
    b = np.zeros(int(dur*SR)+SR*4)
    for a, z, e in tramos:
        c = np.zeros_like(b); bpm = dict(travieso=126, triste=84, tenso=132, feliz=128)[e]; q = 60/bpm
        ac = dict(travieso=[(60, 64, 67), (57, 60, 64), (62, 65, 69), (55, 59, 65)], feliz=[(60, 64, 67), (65, 69, 72), (67, 71, 74), (60, 64, 67)], triste=[(57, 60, 64), (53, 57, 60), (60, 64, 67), (55, 59, 62)], tenso=[(57, 60, 63), (56, 59, 62), (57, 60, 63), (53, 56, 59)])[e]; t = a; i = 0
        while t < z - .1:
            A = ac[(i//4) % 4]; p = i % 4
            if e in ('travieso', 'feliz'):
                pon(c, nota(hz(A[0]-12 if p % 2 == 0 else A[2]-12), .5, 'pizz'), t, -4); pon(c, nota(hz(A[(i*2) % 3]+12), .4, 'marimba'), t + q/2, -9); (pon(c, nota(hz(A[i % 3]+12), .4, 'marimba'), t, -11) if e == 'feliz' or p in (1, 3) else None)
            elif e == 'triste':
                pon(c, nota(hz(A[p % 3]+12), 2.2, 'caja'), t, -8); (pon(c, sum(nota(hz(x), q*4.6, 'colchon') for x in A), t, -17) if p == 0 else None)
            else: pon(c, nota(hz(A[0]-24), .35, 'bajo'), t, -3); pon(c, nota(hz(A[p % 3]), .25, 'pizz'), t + q/2, -12)
            t += q; i += 1
        g = np.zeros_like(c); i0, i1 = int(a*SR), int(z*SR); g[i0:i1] = 1; k = int(.12*SR); g[i0:i0+k] *= np.linspace(0, 1, k); w = int(.18*SR); g[i1-w:i1] *= np.linspace(1, 0, w); b += c*g
    b = b[:int(dur*SR)]; return b/(np.abs(b).max()+1e-9)*.5
def firma(sube=False): # sonido propio de la nube: dos notas y un trueno chiquito
    b = np.zeros(int(1.3*SR)); n = (76, 69) if not sube else (69, 76); pon(b, nota(hz(n[0]), .5, 'caja'), 0, -8); pon(b, nota(hz(n[1]), .7, 'caja'), .11, -7)
    if not sube: pon(b, trueno(.9), .1, -11)
    return b
def trueno(d=1.6): n = int(d*SR); t = np.arange(n)/SR; x = filtro(rng.standard_normal(n), 'low', 170)*np.exp(-t*3.6/d)*(1 + .7*np.sin(2*np.pi*7*t + 2*np.sin(9*t))); x[:300] *= np.linspace(0, 1, 300); return x/np.abs(x).max()*.8
def lluvia(d, fuerza=1.): n = int(d*SR); x = filtro(filtro(rng.standard_normal(n), 'high', 900), 'low', 7500)*.12; g = np.zeros(n); k = rng.integers(0, n, int(d*170*fuerza)); g[k] = rng.uniform(.2, 1, len(k)); x += filtro(np.convolve(g, np.exp(-np.arange(400)/60)*np.sin(np.arange(400)*.32), 'same'), 'high', 1200)*.18; f = min(int(.09*SR), n//3); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); return x
def archivo(r, d=None, vel=1): y, _ = librosa.load(r, sr=SR); y = librosa.resample(y, orig_sr=SR*vel, target_sr=SR) if vel != 1 else y; i = np.where(np.abs(y) > .01)[0]; y = y[i[0]:] if len(i) else y; y = y[:int(d*SR)] if d else y; f = min(2400, len(y)//4); y = y.copy(); y[-f:] *= np.linspace(1, 0, f); return y/(np.abs(y).max()+1e-9)*.8
def mezcla(voz, mus, efe, salida, mus_db=-19, efe_db=-3, bajones=()):
    """La música y los efectos se agachan cuando hay voz. bajones: [(ini, fin)] silencios a propósito."""
    n = len(voz); e = np.convolve(np.abs(voz), np.ones(4800)/4800, 'same'); duck = 1 - .45*np.clip(e/.05, 0, 1); d2 = 1 - .38*np.clip(e/.05, 0, 1); g = np.ones(n)
    for a, b in bajones: i, j = int(a*SR), int(b*SR); g[i:j] *= .06; k = int(.1*SR); g[max(0, i-k):i] = np.minimum(g[max(0, i-k):i], np.linspace(1, .06, min(k, i))) if i else 1
    x = voz + mus[:n]*10**(mus_db/20)*2*duck*g + efe[:n]*10**(efe_db/20)*d2; sf.write(salida+'.t.wav', x/max(1, np.abs(x).max()), SR); q = subprocess.run(['ffmpeg', '-hide_banner', '-i', salida+'.t.wav', '-af', 'loudnorm=I=-14:TP=-2:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; import json; j = json.loads(q[q.rindex('{'):q.rindex('}')+1])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', salida+'.t.wav', '-af', f"loudnorm=I=-14:TP=-2:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,volume=1.5dB,alimiter=limit=0.70:level=false", '-ar', '48000', salida], check=True); os.remove(salida+'.t.wav')
def tic(f=2600, v=1.): # golpe de una canica contra la piedra
    t = np.arange(int(.12*SR))/SR; y = sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*c) for k, a, c in ((1, 1, 60), (1.51, .5, 85), (2.76, .3, 130))) + .25*filtro(rng.standard_normal(len(t)), 'high', 3000)*np.exp(-t*420); return y*v*.45
def canica_s(n=5, f=2600, oro=False, salto=.24): # firma del 002: rebotes que se acortan; la dorada además canta
    b = np.zeros(int(1.6*SR)); t = 0.
    for i in range(n): pon(b, tic(f*(1 + .03*rng.standard_normal()), .62**i), t); t += salto*.66**i
    if oro: [pon(b, nota(hz(m), 1.1, 'caja'), .03 + .09*i, -11) for i, m in enumerate((79, 84, 88))]
    return b
def muchas(d, por_s=70, crece=True): # avalancha de canicas
    b = np.zeros(int((d+.3)*SR)); [pon(b, tic(rng.uniform(1700, 3600), rng.uniform(.15, .6)), x) for x in d*rng.uniform(0, 1, int(d*por_s))**(.8 if crece else 1.6)]; return b/np.abs(b).max()*.6
def toc(f=165, v=1.): # nudillos en una puerta de madera: firma del 003
    t = np.arange(int(.22*SR))/SR; y = sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*c) for k, a, c in ((1, 1, 26), (2.3, .55, 42), (4.1, .30, 70))) + .5*filtro(rng.standard_normal(len(t)), 'low', 1800)*np.exp(-t*160); k = 60; y[:k] *= np.linspace(0, 1, k); return y*v*.5
def tocan(n=3, paso=.16, f=165): # tres golpes; lentos y suaves para el viejito
    b = np.zeros(int((n*paso + .4)*SR)); [pon(b, toc(f*(1 + .02*i)), paso*i) for i in range(n)]; return b
def cuac(d=.20, f=480): # pato de mentira: diente de sierra con nariz
    t = np.arange(int(d*SR))/SR; g = f*(1 - .35*t/d); p = 2*np.pi*np.cumsum(g)/SR; y = sum(np.sin(p*k)/k**.7 for k in range(1, 14))*np.sin(np.pi*np.minimum(1, t/d))**.6; return filtro(filtro(y, 'low', 2600), 'high', 500)*.28
