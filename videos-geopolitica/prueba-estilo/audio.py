"""Montaje de sonido y tiempos (stt-venv: faster-whisper + numpy).  python audio.py tiempos | mezcla
tiempos: parte la voz por sus silencios, la coloca, mide las palabras y escribe src/tiempos.json (cortes, golpe, boca de Ramiro).
mezcla:  música y efectos según analisis/guia_audio.md §5 y deja $PRUEBA_TMP/mezcla.wav."""
import os, sys, json, subprocess, unicodedata, re
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); TMP = os.environ['PRUEBA_TMP']; SFX = os.path.join(AQUI, '../../assets/sfx'); SR, FPS = 48000, 30
TEMPO, TEMPO_G = float(os.environ.get('TEMPO', '1.06')), 1.08
db = lambda x: 10 ** (x / 20)
def lee(f, af=None):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f] + (['-af', af] if af else []) + ['-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)
def guarda(f, a):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', str(a.shape[1] if a.ndim > 1 else 1), '-i', '-', '-c:a', 'pcm_f32le', f], input=a.astype(np.float32).tobytes(), check=True)
def rms(a, v=0.01):
    n = int(v * SR); k = len(a) // n; return np.sqrt(np.mean(a[:k * n].reshape(k, n) ** 2, 1) + 1e-12)
def trozos(a, um=0.012, hueco=0.28, v=0.01):
    q = rms(a, v) > um; out = []; ini = ult = None
    for i, on in enumerate(q):
        if on:
            if ini is None: ini = i
            elif (i - ult) * v > hueco: out.append((ini, ult)); ini = i
            ult = i
    if ini is not None: out.append((ini, ult))
    return [a[max(0, int((i * v - 0.025) * SR)): int((j * v + 0.07) * SR)] for i, j in out if (j - i) * v > 0.15]
def bordes(a, m=0.008):
    n = int(m * SR); a = a.copy(); a[:n] *= np.linspace(0, 1, n); a[-n:] *= np.linspace(1, 0, n); return a
EQ = 'highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2'
def pista(partes, total):
    v = np.zeros(int(total * SR))
    for t, a in partes: i = int(t * SR); a = a[:len(v) - i]; v[i:i + len(a)] += a
    return v

if sys.argv[1] == 'tiempos':
    from faster_whisper import WhisperModel
    F = trozos(lee(os.path.join(TMP, 'voz/narrador.wav'), f'rubberband=tempo={TEMPO}:formant=preserved,{EQ}'))
    assert len(F) == 6, f'esperaba 6 frases y hay {len(F)}: {[round(len(x) / SR, 2) for x in F]}'
    g = trozos(lee(os.path.join(TMP, 'voz/ramiro.mp3'), f'rubberband=tempo={TEMPO_G}:formant=preserved,{EQ}'), hueco=0.6)[0]
    niv = lambda a: bordes(a * (db(-19) / np.sqrt(np.mean(a[np.abs(a) > 0.01] ** 2))))
    F = [niv(x) for x in F]; g = niv(g)
    fin7 = 212 / FPS; dur = sum(len(x) for x in F) / SR   # la voz acaba 0,14 s antes del silencio (cuadro 212); golpe en el 239
    hueco = (fin7 - 0.14 - 0.04 - dur) / 5; print('voz', round(dur, 2), 's; hueco entre frases', round(hueco, 3)); assert hueco > 0.02
    t, partes = 0.04, []
    for x in F: partes.append((t, x)); t += len(x) / SR + hueco
    golpe = 239; tg = golpe / FPS + 0.2; partes.append((tg, g)); total = 12
    v = pista(partes, total); guarda(os.path.join(TMP, 'voz_montada.wav'), v)
    m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4)
    norm = lambda s: re.sub('[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
    pal = []
    for t0, x in partes:   # cada frase por separado: los tiempos de palabra salen más firmes
        y = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ar', '16000', '-f', 'f32le', '-'], input=np.concatenate([np.zeros(SR // 4), x, np.zeros(SR // 2)]).astype(np.float32).tobytes(), capture_output=True).stdout
        for s in m.transcribe(np.frombuffer(y, np.float32), language='es', word_timestamps=True)[0]:
            pal += [(norm(p.word), t0 + p.start - 0.25, t0 + p.end - 0.25) for p in s.words]
    print(' '.join(f'{a}[{b:.2f}-{c:.2f}]' for a, b, c in pal))
    c = lambda s: int(round(s * FPS)); de = lambda *n: next(c(b) for a, b, _ in pal if a in n)
    W = {'mueve': de('mueve'), 'diez': de('diez', '10', '10m'), 'parpadeaste': c(partes[3][0]), 'veces': de('veces'), 'uno': de('uno', '1'), 'manolo': de('manolo')}
    C = {f'P{k + 1}': (0 if k == 0 else c(partes[k][0] - 0.03)) for k in range(6)}; C['P7'] = 212; C['P8'] = golpe
    asoma = W['manolo'] + 3
    e = rms(g, 1 / FPS); e = e / np.percentile(e, 90); boca = [0.0] * c(0.2) + [round(float(min(1, x)), 2) for x in e] + [0.0]
    fin = min(330, asoma + 34)
    json.dump({'cortes': C, 'w': W, 'golpe': golpe, 'asoma': asoma, 'fin': fin, 'boca': boca}, open(os.path.join(AQUI, 'src/tiempos.json'), 'w'), indent=1)
    print(C, W, 'asoma', asoma, 'fin', fin, fin / FPS, 's')

else:
    T = json.load(open(os.path.join(AQUI, 'src/tiempos.json'))); C, W = T['cortes'], T['w']; s = lambda f: f / FPS
    N = int(round(T['fin'] / FPS * SR)); tt = np.arange(N) / SR; rng = np.random.default_rng(7)
    voz = lee(os.path.join(TMP, 'voz_montada.wav'))[:N]; voz = np.pad(voz, (0, N - len(voz)))
    f_cong, f_calla, f_golpe = s(W['mueve']), s(C['P7']) - 0.02, s(T['golpe'])
    def pb(a, fc, orden=2):   # paso bajo por FFT, sin desfase
        X = np.fft.rfft(a); fr = np.fft.rfftfreq(len(a), 1 / SR); return np.fft.irfft(X / np.sqrt(1 + (fr / fc) ** (2 * orden)), len(a))
    def nota(m, d, tipo):
        f = 440 * 2 ** ((m - 69) / 12); x = np.arange(int(d * SR)) / SR
        if tipo == 'pizz': return (np.sin(2 * np.pi * f * x) + 0.45 * np.sin(4 * np.pi * f * x) * np.exp(-x * 14) + 0.2 * np.sin(6 * np.pi * f * x) * np.exp(-x * 22)) * np.exp(-x * 8) * np.minimum(1, x / 0.003)
        if tipo == 'bajo': return (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 4.2) * np.minimum(1, x / 0.006)
        if tipo == 'cel': return (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(2 * np.pi * f * 4.01 * x) * np.exp(-x * 9)) * np.exp(-x * 3.2) * np.minimum(1, x / 0.004)
    def pon(p, t, a, g=1.0):
        i = int(t * SR)
        if 0 <= i < len(p): a = a[:len(p) - i]; p[i:i + len(a)] += a * g
    # --- música propia: pulso de misterio en re menor a 116; tras el golpe, el mismo motivo suelto y cómico, que enlaza con el segundo 0
    neg = 60 / 116; mus = np.zeros(N)
    BAJO, MOT = [38, 38, 41, 37], [62, 65, 69, 68, 65, 62, 61, 65]
    for i in range(int(f_calla / (neg / 2)) + 1):
        t = i * neg / 2
        if i % 2 == 0: pon(mus, t, nota(BAJO[(i // 4) % 4], 0.6, 'bajo'), 0.55)
        pon(mus, t, nota(MOT[i % 8], 0.4, 'pizz'), 0.20 if i % 2 else 0.27)
        if i % 8 == 6: pon(mus, t, nota(MOT[(i * 3) % 8] + 24, 1.2, 'cel'), 0.09)
        x = rng.normal(size=int(0.035 * SR)) * np.exp(-np.arange(int(0.035 * SR)) / (0.007 * SR)); pon(mus, t, x - pb(x, 5000), 0.05)
    osc = pb(mus, 600, 3) * db(-4); k = np.clip((tt - f_cong) / 0.15, 0, 1); mus = mus * (1 - k) + osc * k; mus *= np.clip((f_calla + 0.06 - tt) / 0.06, 0, 1)
    com = np.zeros(N)   # vuelve abierta en el mismo cuadro del golpe
    for i, (b, m) in enumerate([(38, None), (None, 65), (45, 69), (None, 68), (38, 65), (None, 62), (45, 61), (None, 65), (38, 62), (None, None)]):
        t = f_golpe + i * neg / 2
        if b: pon(com, t, nota(b, 0.6, 'bajo'), 0.55)
        if m: pon(com, t, nota(m, 0.4, 'pizz'), 0.27)
    mus = mus + com * np.clip((tt[-1] - tt) / 0.03, 0, 1)
    # --- efectos (pico propio; el grupo entero va a x0,425). Los de archivo son CC0 de assets/sfx/MANIFEST.csv
    efe = np.zeros(N)
    def arch(f, t, g, ini=0, dur=None, af=None, inv=False):
        a = lee(os.path.join(SFX, f), af)[int(ini * SR):]; a = a[:int(dur * SR)] if dur else a; a = bordes(a / np.max(np.abs(a)), 0.004); pon(efe, t, a, g)
    def zumbido(t, d, g):   # la lámpara que falla: 100 Hz con chasquido
        x = np.arange(int(d * SR)) / SR; a = np.sign(np.sin(2 * np.pi * 100 * x)) * (rng.random(len(x)) > 0.3) * (np.sin(2 * np.pi * 17 * x) > -0.2); a = pb(a, 2600) ; pon(efe, t, bordes(a / np.max(np.abs(a))), g)
    def parpado(t, d, g):   # roce blando y golpecito al juntarse
        n = int(d * SR); a = pb(rng.normal(size=n), 900) * np.sin(np.pi * np.arange(n) / n) ** 2; pon(efe, t, a / np.max(np.abs(a)), g * 0.7)
        x = np.arange(int(0.12 * SR)) / SR; pon(efe, t + d * 0.75, np.sin(2 * np.pi * (70 + 60 * np.exp(-x * 60)) * x) * np.exp(-x * 34) * np.minimum(1, x / 0.003), g)
    for f, d in ((7, 0.17), (17, 0.2)): zumbido(s(f), d, 0.25)
    arch('mecanicos/air-hiss-01.mp3', f_cong, 0.30, ini=0.1, dur=0.45, af='lowpass=f=2500,afade=t=in:d=0.05,afade=t=out:st=0.2:d=0.33')
    for j in range(8): arch('ui-pops-clicks/ready-pop-01.mp3', s(W['diez']) - 0.5 + 0.5 * (1 - (1 - j / 7) ** 1.7), 0.16 + 0.12 * (j == 7))   # contador: acaba al decir "diez"
    b2 = max(W['veces'], C['P5'] - 11); parpado(s(W['parpadeaste'] + 6), 0.13, 0.30); parpado(s(b2), 0.2, 0.33)
    x = np.arange(int(0.9 * SR)) / SR; pon(efe, s(C['P5']), np.sin(2 * np.pi * (44 + 22 * np.exp(-x * 7)) * x) * np.exp(-x * 4) * np.minimum(1, x / 0.004) * 1.0, 0.42)   # Manolo a un metro
    arch('puertas/door-creak-01.mp3', s(C['P6']) + 0.75, 0.22, dur=0.5)
    arch('cartoon-comedia/cartoon-splat-01.mp3', s(C['P7'] - 3), 0.28, dur=0.1)
    arch('transiciones-whoosh/short-video-impact-01.mp3', f_golpe, 0.45); arch('mecanicos/growth-ebc3167dc5a581b1bc4f9861-part-1-v1.mp3', f_golpe + 0.07, 0.25)
    arch('transiciones-whoosh/short-video-whoosh-01.mp3', s(T['asoma']) - 0.12, 0.30); arch('oficina-tech/backlog-adapt-editorial-tap.mp3', s(T['asoma'] + 4), 0.35, dur=0.2)
    pp = nota(50, 0.35, 'pizz'); pon(efe, s(T['asoma'] + 15), pp / np.max(np.abs(pp)), 0.25)   # Nico lo mira, tarde
    efe *= 0.425
    # --- ambiente: zumbido de tienda 23 dB bajo la voz; callado en el silencio
    amb = pb(rng.normal(size=N), 380) ; amb = amb / np.sqrt(np.mean(amb ** 2)) + 0.5 * np.sin(2 * np.pi * 100 * tt)
    # --- niveles frente a la voz y bajada automática
    v0 = np.sqrt(np.mean(voz[np.abs(voz) > 0.01] ** 2)); act = lambda a: np.sqrt(np.mean(a[np.abs(a) > 1e-3] ** 2))
    env = np.convolve(np.abs(voz), np.ones(int(0.05 * SR)) / int(0.05 * SR), 'same'); env = np.convolve(env, np.ones(int(0.12 * SR)) / int(0.12 * SR), 'same'); on = np.clip(env / (v0 * 0.35), 0, 1)
    ref = act(mus[:int(f_cong * SR)]); mus *= v0 * db(-11.5) / ref * db(-2.5 * 1) ** on
    efe *= db(-4) ** on
    calla = np.ones(N); calla[(tt > f_calla) & (tt < f_golpe)] = 0; calla = np.convolve(calla, np.ones(int(0.02 * SR)) / int(0.02 * SR), 'same'); calla[int(f_golpe * SR):] = 1
    amb = amb / np.sqrt(np.mean(amb ** 2)) * v0 * db(-24)
    k = tt < f_golpe; efe[k] *= calla[k]   # nada suena en el hueco
    mix = voz + mus + efe + amb * calla
    pan = np.stack([mix, mix], 1); guarda(os.path.join(TMP, 'crudo.wav'), pan)
    for n, a in (('voz', voz), ('mus', mus), ('efe', efe)): guarda(os.path.join(TMP, f'p_{n}.wav'), a)
    # sonoridad: ganancia fija + limitador (sin loudnorm dinámico, para que el silencio siga callado)
    def mide(f):
        e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; e = e[e.rindex('Summary'):]
        return float(re.search(r'I:\s+(-?[\d.]+)', e)[1]), float(re.search(r'Peak:\s+(-?[\d.]+)', e)[1])
    sal = os.path.join(TMP, 'mezcla.wav'); g = -15 - mide(os.path.join(TMP, 'crudo.wav'))[0]
    for _ in range(4):
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(TMP, 'crudo.wav'), '-af', f'volume={g:.2f}dB,aresample=192000,alimiter=limit={db(-1.8):.4f}:attack=2:release=60:level=0,aresample=48000', '-c:a', 'pcm_s16le', sal], check=True)
        I, P = mide(sal); g += -15 - I
    print('ganancia', round(g, 1), 'LUFS', I, 'pico', P)
    sil = pan[int((f_calla + 0.12) * SR):int((f_golpe - 0.02) * SR), 0]; print('silencio de P7, pico dBFS', round(20 * np.log10(np.max(np.abs(sil)) + 1e-9), 1))
    for n, a in (('música', mus), ('efectos', efe)): print(n, 'dB bajo la voz (rms activo)', round(20 * np.log10(act(a) / v0), 1), 'pico', round(20 * np.log10(np.max(np.abs(a))) + g, 1))
