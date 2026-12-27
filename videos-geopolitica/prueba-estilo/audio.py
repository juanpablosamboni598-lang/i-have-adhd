"""Montaje de sonido y tiempos (stt-venv: faster-whisper + numpy).  python audio.py provisional | tiempos | mezcla
provisional: sin narrador. Estima cada frase a PPM palabras por minuto (140-165, pausas incluidas) y solo suena Don Ramiro.
tiempos:     con la voz real ($PRUEBA_TMP/voz/narrador.wav): la parte por sus silencios, la coloca y mide las palabras.
mezcla:      música y efectos según analisis/guia_audio.md §5 y 6; deja $PRUEBA_TMP/mezcla.wav.
Los dos primeros escriben src/tiempos.json, del que salen todos los cortes.
ARDEN=1 usa la frase "Y te arden los ojos"; ARDEN=0 (por defecto) deja ese plano mudo. TEMPO fija la velocidad de la voz real."""
import os, sys, json, subprocess, unicodedata, re
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); TMP = os.environ['PRUEBA_TMP']; SFX = os.path.join(AQUI, '../../assets/sfx'); SR, FPS = 48000, 30
TEMPO, TEMPO_G = float(os.environ.get('TEMPO', '0')), 1.08   # 0 = la mínima que haga falta para caber, entre 1,00 y 1,12
ARDEN, PPM = os.environ.get('ARDEN', '0') == '1', float(os.environ.get('PPM', '163'))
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

FRASES = [('No parpadees', 4), ('Ese maniquí se mueve', 8), ('Estaba a diez metros', 8), ('Parpadeaste dos veces', 8), ('Está a uno', 4), ('Y te arden los ojos', 7)]   # texto y sílabas
if not ARDEN: FRASES = FRASES[:5]
NP = sum(len(t.split()) for t, _ in FRASES)
INI, PAUSA, JUNTA, COLA, TOPE, PISO = 0.07, 0.30, 0.10, 0.14, 9.9, 9.3   # COLA: del golpe a la voz de Ramiro
huecos = lambda: [JUNTA, JUNTA, PAUSA, PAUSA] + ([PAUSA] if ARDEN else [])   # antes de "Parpadeaste" y de "Está a uno" (y de "Y te arden"); la última va antes del silencio

if sys.argv[1] in ('tiempos', 'provisional'):
    from faster_whisper import WhisperModel
    real = sys.argv[1] == 'tiempos'; c = lambda s: int(round(s * FPS))
    norm = lambda s: re.sub('[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
    niv = lambda a: bordes(a * (db(-19) / np.sqrt(np.mean(a[np.abs(a) > 0.01] ** 2))))
    m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4)
    def oye(x):   # palabras de una frase suelta: los tiempos salen más firmes
        y = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ar', '16000', '-f', 'f32le', '-'], input=np.concatenate([np.zeros(SR // 4), x, np.zeros(SR // 2)]).astype(np.float32).tobytes(), capture_output=True).stdout
        return [(norm(p.word), p.start - 0.25) for s in m.transcribe(np.frombuffer(y, np.float32), language='es', word_timestamps=True)[0] for p in s.words]
    g = niv(trozos(lee(os.path.join(TMP, 'voz/ramiro.mp3'), f'rubberband=tempo={TEMPO_G}:formant=preserved,{EQ}'), hueco=0.6)[0])
    # del golpe al final: Ramiro habla, Manolo sale al oír su nombre, Nico lo mira tarde, se va la luz y vuelve la escena del principio
    manolo = c(COLA + next((t for p, t in oye(g) if p.startswith('manol')), len(g) / SR * 0.68)); asoma = manolo + 2; vuelta = max(asoma + 28, c(COLA + len(g) / SR) + 7); cola = vuelta + 7
    if real:
        crudo = os.path.join(TMP, 'voz/narrador.wav')
        def parte(tempo):
            a = lee(crudo, f'rubberband=tempo={tempo:.3f}:formant=preserved,{EQ}')
            for h in (0.28, 0.24, 0.2, 0.17, 0.35, 0.45, 0.6):   # la separación entre frases depende de cómo se grabe
                F = trozos(a, hueco=h)
                if len(F) in (6, len(FRASES)): return F[:len(FRASES)]   # con 6 grabadas y ARDEN=0 se deja fuera la última
            sys.exit(f'No encuentro {len(FRASES)} frases en narrador.wav (salen {[round(len(x) / SR, 2) for x in trozos(a)]}). Grabar con una pausa de medio segundo entre frases.')
        F = parte(1.0); D = [len(x) / SR for x in F]
        libre = TOPE - 0.03 - cola / FPS - 0.95 - PAUSA - INI - sum(huecos()); tope = sum(D) / (NP / 165 * 60 - sum(huecos()))   # ni aun faltando sitio se pasa de 165 palabras por minuto
        tempo = TEMPO or float(np.clip(min(sum(D) / libre, tope), 1.0, 1.12))
        if tempo > 1.001: F = parte(tempo)
        F = [niv(x) for x in F]; D = [len(x) / SR for x in F]; print('velocidad aplicada a la voz: x%.3f' % tempo)
    else:
        habla = NP / PPM * 60 - sum(huecos()); k = (habla - 0.2 * len(FRASES)) / sum(n for _, n in FRASES); D = [0.2 + k * n for _, n in FRASES]; F = []
    t, P = INI, []
    for d, h in zip(D, huecos() + [0]): P.append(t); t += d + h
    acaba = t; calla = c(acaba + PAUSA); ppm = NP / (acaba - INI) * 60
    golpe = calla + c(float(np.clip(TOPE - 0.05 - (calla + cola) / FPS, 0.95, 1.12))); fin = golpe + cola
    print(f'{NP} palabras, {ppm:.0f} por minuto; frases', [round(p, 2) for p in P], 'fin de voz', round(acaba, 2))
    # palabra n-ésima de una frase: medida si hay voz; si no, por la proporción de letras que van antes
    def pal(i, *busca):
        if real:
            for p, u in oye(F[i]):
                if p.startswith(busca): return c(P[i] + max(0, u))
        T = FRASES[i][0].split(); k = next(j for j, x in enumerate(T) if norm(x).startswith(busca)); return c(P[i] + D[i] * len(''.join(T[:k])) / len(''.join(T)))
    W = {'mueve': pal(1, 'mueve'), 'diez': pal(2, 'diez', '10'), 'parpadeaste': c(P[3]), 'veces': pal(3, 'veces'), 'uno': pal(4, 'uno', '1'), 'manolo': golpe + manolo}
    C = {f'P{k + 1}': (0 if k == 0 else c(P[k] - 0.03)) for k in range(5)}
    # con frase, P6 dura lo que ella y su pausa; sin frase entra al acabar "uno" y el párpado cae ya en silencio
    C['P6'], C['P7'], C['P8'] = (c(P[5] - 0.03), calla, golpe) if ARDEN else (c(acaba) + 1, golpe - 15, golpe)
    v = pista(list(zip(P, F)) + [(golpe / FPS + COLA, g)], fin / FPS + 1); guarda(os.path.join(TMP, 'voz_montada.wav'), v)
    e = rms(g, 1 / FPS); e = e / np.percentile(e, 90); boca = [0.0] * c(COLA) + [round(float(min(1, x)), 2) for x in e] + [0.0]
    json.dump({'modo': 'final' if real else 'provisional', 'arden': ARDEN, 'frases': [[round(p, 3), round(p + d, 3)] for p, d in zip(P, D)], 'cortes': C, 'w': W, 'calla': calla, 'golpe': golpe, 'asoma': golpe + asoma, 'vuelta': golpe + vuelta, 'fin': fin, 'boca': boca}, open(os.path.join(AQUI, 'src/tiempos.json'), 'w'), indent=1)
    print(C, W, f'silencio {(golpe - calla) / FPS:.2f} s; total {fin / FPS:.2f} s')
    if not PISO <= fin / FPS <= TOPE: print(f'AVISO: {fin / FPS:.2f} s queda fuera de {PISO}-{TOPE} s' + (' (con la frase "Y te arden los ojos" no cabe)' if ARDEN else ''))
    if not 139.5 <= ppm <= 165.5: print(f'AVISO: {ppm:.0f} palabras por minuto; la guía pide 140-165')

else:
    T = json.load(open(os.path.join(AQUI, 'src/tiempos.json'))); C, W = T['cortes'], T['w']; s = lambda f: f / FPS
    N = int(round(T['fin'] / FPS * SR)); tt = np.arange(N) / SR; rng = np.random.default_rng(7)
    voz = lee(os.path.join(TMP, 'voz_montada.wav'))[:N]; voz = np.pad(voz, (0, N - len(voz)))
    f_cong, f_calla, f_golpe, f_luz = s(W['mueve']), s(T['calla']) - 0.02, s(T['golpe']), s(T['vuelta'] - 3)
    def pb(a, fc, orden=2):   # paso bajo por FFT, sin desfase (y sin costura: el ruido empalma en bucle)
        X = np.fft.rfft(a, axis=0); fr = np.fft.rfftfreq(len(a), 1 / SR); H = 1 / np.sqrt(1 + (fr / fc) ** (2 * orden)); return np.fft.irfft(X * (H if a.ndim == 1 else H[:, None]), len(a), axis=0)
    def nota(m, d, tipo):
        f = 440 * 2 ** ((m - 69) / 12); x = np.arange(int(d * SR)) / SR
        if tipo == 'pizz': return (np.sin(2 * np.pi * f * x) + 0.45 * np.sin(4 * np.pi * f * x) * np.exp(-x * 14) + 0.2 * np.sin(6 * np.pi * f * x) * np.exp(-x * 22)) * np.exp(-x * 8) * np.minimum(1, x / 0.003)
        if tipo == 'bajo': return (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 4.2) * np.minimum(1, x / 0.006)
        if tipo == 'cel': return (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(2 * np.pi * f * 4.01 * x) * np.exp(-x * 9)) * np.exp(-x * 3.2) * np.minimum(1, x / 0.004)
    def pon(p, t, a, g=1.0, lado=0.0):   # lado -1 izquierda … 1 derecha, por nivel: en mono no se pierde nada
        i = int(t * SR)
        if 0 <= i < len(p):
            a = a[:len(p) - i]
            if p.ndim == 1: p[i:i + len(a)] += a * g
            else: th = (lado + 1) * np.pi / 4; p[i:i + len(a)] += np.outer(a * g, [np.cos(th) * 2 ** 0.5, np.sin(th) * 2 ** 0.5])
    # --- música propia: pulso de misterio en re menor a 116; tras el golpe, el mismo motivo suelto y cómico. Bajo al centro, lo demás abierto
    neg = 60 / 116; mus = np.zeros((N, 2)); com = np.zeros((N, 2))
    BAJO, MOT = [38, 38, 41, 37], [62, 65, 69, 68, 65, 62, 61, 65]
    for i in range(int(f_calla / (neg / 2)) + 1):
        t = i * neg / 2
        if i % 2 == 0: pon(mus, t, nota(BAJO[(i // 4) % 4], 0.6, 'bajo'), 0.55)
        pon(mus, t, nota(MOT[i % 8], 0.4, 'pizz'), 0.20 if i % 2 else 0.27, 0.6 if i % 2 else -0.6)
        if i % 8 == 6: pon(mus, t, nota(MOT[(i * 3) % 8] + 24, 1.2, 'cel'), 0.09, 0.8)
        x = rng.normal(size=int(0.035 * SR)) * np.exp(-np.arange(int(0.035 * SR)) / (0.007 * SR)); pon(mus, t, x - pb(x, 5000), 0.05, -0.7 if i % 2 else 0.7)
    osc = pb(mus, 600, 3) * db(-4); k = np.clip((tt - f_cong) / 0.15, 0, 1)[:, None]; mus = mus * (1 - k) + osc * k; mus *= np.clip((f_calla + 0.06 - tt) / 0.06, 0, 1)[:, None]
    for i, (b, m) in enumerate([(38, None), (None, 65), (45, 69), (None, 68), (38, 65), (None, 62), (45, 61), (None, 65), (38, 62), (None, None)]):   # vuelve en el cuadro del golpe
        t = f_golpe + i * neg / 2
        if b: pon(com, t, nota(b, 0.6, 'bajo'), 0.55)
        if m: pon(com, t, nota(m, 0.4, 'pizz'), 0.27, 0.6 if i % 4 == 1 else -0.6)
    mus = mus + com * np.clip((f_luz + 0.05 - tt) / 0.05, 0, 1)[:, None]   # se corta con la luz; en el cuadro 0 vuelve a empezar
    # --- efectos: nueve, todos al centro (pico propio; el grupo entero va a x0,425). Los de archivo son CC0 de assets/sfx/MANIFEST.csv
    efe = np.zeros(N); LISTA = {}
    def suma(nombre, t, a, g):
        if nombre not in LISTA: LISTA[nombre] = np.zeros(N)
        pon(LISTA[nombre], t, a, g); pon(efe, t, a, g)
    def arch(nombre, f, t, g, ini=0, dur=None, af=None):
        a = lee(os.path.join(SFX, f), af)[int(ini * SR):]; a = a[:int(dur * SR)] if dur else a; suma(nombre, t, bordes(a / np.max(np.abs(a)), 0.004), g)
    x = np.arange(int(0.22 * SR)) / SR; a = pb(np.sign(np.sin(2 * np.pi * 100 * x)) * (rng.random(len(x)) > 0.3) * (np.sin(2 * np.pi * 17 * x) > -0.2), 2600)
    suma('lámpara que falla', s(6), bordes(a / np.max(np.abs(a))), 0.16)
    arch('congelado', 'mecanicos/air-hiss-01.mp3', f_cong, 0.30, ini=0.1, dur=0.45, af='lowpass=f=2500,afade=t=in:d=0.05,afade=t=out:st=0.2:d=0.33')
    # contador: cinco golpecitos sobre la misma curva del número en P3 (montaje.jsx); el último, al llegar a 10
    k0 = max(C['P3'], W['diez'] - 14)
    for j in range(5): arch('contador', 'ui-pops-clicks/ready-pop-01.mp3', s(k0) + 0.6 * (1 - (1 - (0.15, 0.4, 0.65, 0.85, 0.997)[j]) ** (1 / 3)), 0.18 if j == 4 else 0.10)
    n = int(0.13 * SR); a = pb(rng.normal(size=n), 900) * np.sin(np.pi * np.arange(n) / n) ** 2; b = np.arange(int(0.12 * SR)) / SR; p = np.zeros(int(0.25 * SR)); p[:n] = a / np.max(np.abs(a)) * 0.7
    h = np.sin(2 * np.pi * (70 + 60 * np.exp(-b * 60)) * b) * np.exp(-b * 34) * np.minimum(1, b / 0.003); i = int(0.1 * SR); p[i:i + len(h)] += h
    suma('parpadeo', s(max(C['P4'] + 3, W['parpadeaste'] + 5)), p, 0.30)
    x = np.arange(int(0.9 * SR)) / SR; suma('Manolo a un metro', s(C['P5']), np.sin(2 * np.pi * (44 + 22 * np.exp(-x * 7)) * x) * np.exp(-x * 4) * np.minimum(1, x / 0.004), 0.17)
    arch('GOLPE', 'transiciones-whoosh/short-video-impact-01.mp3', f_golpe, 0.45); arch('luces', 'mecanicos/growth-ebc3167dc5a581b1bc4f9861-part-1-v1.mp3', f_golpe + 0.07, 0.25)
    arch('Manolo asoma', 'transiciones-whoosh/short-video-whoosh-01.mp3', s(T['asoma'] - 4), 0.30)
    pp = nota(50, 0.35, 'pizz'); suma('Nico lo mira', s(T['asoma'] + 14), pp / np.max(np.abs(pp)), 0.17)
    # --- ambiente: aire de tienda distinto en cada oído, 24 dB bajo la voz; callado en el silencio
    amb = pb(rng.normal(size=(N, 2)), 380); amb = amb / np.sqrt(np.mean(amb ** 2)) + 0.5 * np.sin(2 * np.pi * 100 * tt)[:, None]
    # --- niveles frente a la voz y bajada automática
    v0 = np.sqrt(np.mean(voz[np.abs(voz) > 0.01] ** 2)); act = lambda a: np.sqrt(np.mean(a[np.abs(a) > 1e-3] ** 2))
    env = np.convolve(np.abs(voz), np.ones(int(0.05 * SR)) / int(0.05 * SR), 'same'); env = np.convolve(env, np.ones(int(0.12 * SR)) / int(0.12 * SR), 'same'); on = np.clip(env / (v0 * 0.35), 0, 1)
    if T['modo'] == 'provisional':   # el hueco del narrador ya se deja hecho: la mezcla será la misma cuando llegue su voz
        for a, b in T['frases']: on = np.maximum(on, np.clip(np.minimum(tt - a, b - tt) / 0.06 + 0.5, 0, 1))
    mus *= v0 * db(-16) / act(mus[:int(f_cong * SR)]) * db(-3 * on)[:, None]   # -17 en los huecos, -20 con voz
    calla = np.ones(N); calla[(tt > f_calla) & (tt < f_golpe)] = 0; calla = np.convolve(calla, np.ones(int(0.02 * SR)) / int(0.02 * SR), 'same'); calla[int(f_golpe * SR):] = 1
    G = 0.425 * db(-4 * on) * np.where(tt < f_golpe, calla, 1)   # grupo x0,425 (el 15 % menos ya va aquí) y nada suena en el hueco
    efe *= G; LISTA = {k: a * G for k, a in LISTA.items()}
    amb = amb / np.sqrt(np.mean(amb ** 2)) * v0 * db(-24)
    pan = (voz + efe)[:, None] + mus + amb * calla[:, None]; guarda(os.path.join(TMP, 'crudo.wav'), pan)
    # sonoridad: ganancia fija + limitador (sin loudnorm dinámico, para que el silencio siga callado)
    def mide(f):
        e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; e = e[e.rindex('Summary'):]
        return float(re.search(r'I:\s+(-?[\d.]+)', e)[1]), float(re.search(r'Peak:\s+(-?[\d.]+)', e)[1])
    META = -14.7; sal = os.path.join(TMP, 'mezcla.wav'); g = META - mide(os.path.join(TMP, 'crudo.wav'))[0]
    mejor = None
    for _ in range(14):   # el limitador y la puerta de la medida no son lineales: se busca a pasos y se deja la mejor
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(TMP, 'crudo.wav'), '-af', f'volume={g:.2f}dB,aresample=192000,alimiter=limit={db(-2):.4f}:attack=2:release=60:level=0,aresample=48000', '-c:a', 'pcm_s16le', sal + '.t.wav'], check=True)
        I, Pk = mide(sal + '.t.wav')
        if mejor is None or abs(META - I) < abs(META - mejor[1]): mejor = (g, I, Pk); os.replace(sal + '.t.wav', sal)
        if abs(META - I) < 0.1: break
        g += (META - I) * 0.7
    if os.path.exists(sal + '.t.wav'): os.remove(sal + '.t.wav')
    g, I, Pk = mejor
    print('ganancia', round(g, 1), 'LUFS', I, 'pico', Pk)
    sil = pan[int((f_calla + 0.12) * SR):int((f_golpe - 0.02) * SR)]; print('silencio, pico dBFS', round(20 * np.log10(np.max(np.abs(sil)) + 1e-9), 1), f'durante {f_golpe - f_calla:.2f} s')
    print('música: dB bajo la voz con voz', round(20 * np.log10(np.sqrt(np.mean(mus[on > 0.9] ** 2)) / v0), 1), '| en huecos', round(20 * np.log10(act(mus[:int(f_calla * SR)][on[:int(f_calla * SR)] < 0.1]) / v0), 1))
    fuerte = lambda a: 20 * np.log10(np.sqrt(np.max(np.convolve(a ** 2, np.ones(int(0.05 * SR)) / int(0.05 * SR), 'same'))) / v0)
    for k, a in sorted(LISTA.items(), key=lambda q: -fuerte(q[1])): print(f'  {k}: en {np.argmax(np.abs(a) > 1e-5) / SR:.2f} s, {fuerte(a):.1f} dB frente a la voz (50 ms), pico {20 * np.log10(np.max(np.abs(a)) / v0):.1f}')
    assert max(LISTA, key=lambda k: fuerte(LISTA[k])) == 'GOLPE' == max(LISTA, key=lambda k: np.max(np.abs(LISTA[k]))), 'el golpe tiene que ser el efecto más fuerte'
