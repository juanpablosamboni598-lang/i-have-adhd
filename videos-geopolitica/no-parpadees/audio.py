"""Tiempos y mezcla de "No parpadees" (stt-venv: faster-whisper + numpy).  python audio.py tiempos | mezcla
Entrada: $PRUEBA_TMP/voz/final/01.wav … 13.wav y $PRUEBA_TMP/voz/ramiro.mp3.
tiempos: coloca las frases enteras con sus pausas, mide las palabras y escribe src/tiempos.json; de ahí salen todos los cortes y gestos.
mezcla:  música propia y efectos (guia_audio.md §5 y 6); deja $PRUEBA_TMP/mezcla.wav."""
import os, sys, json, subprocess, unicodedata, re
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); TMP = os.environ['PRUEBA_TMP']; SFX = os.path.join(AQUI, '../../assets/sfx'); SR, FPS = 48000, 30
db = lambda x: 10 ** (x / 20); c = lambda s: int(round(s * FPS)); s = lambda f: f / FPS
def lee(f, af=None):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f] + (['-af', af] if af else []) + ['-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)
def guarda(f, a):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', str(a.shape[1] if a.ndim > 1 else 1), '-i', '-', '-c:a', 'pcm_f32le', f], input=a.astype(np.float32).tobytes(), check=True)
def rms(a, v=0.01):
    n = int(v * SR); k = len(a) // n; return np.sqrt(np.mean(a[:k * n].reshape(k, n) ** 2, 1) + 1e-12)
def bordes(a, m=0.008):
    n = int(m * SR); a = a.copy(); a[:n] *= np.linspace(0, 1, n); a[-n:] *= np.linspace(1, 0, n); return a
def mudos(a, um=0.012, v=0.01):   # tramos callados de 0,1 s o más
    q = rms(a, v) > um; out = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        if not q[i] and (j - i) * v >= 0.1: out.append((i * v, j * v))
        i = j
    return out
EQ = 'highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2'
# (frase, pausa antes, aire que se añade en su silencio interior). R1 y R2 son las dos frases de Don Ramiro. Las frases no se recortan: el aire solo alarga un hueco que ya existe.
ORDEN = [('01', 0.07, 0), ('02', 0.32, 0), ('03', 0.40, 0), ('04', 0.42, 0), ('05', 0.42, 0), ('06', 0.55, 0.32), ('07', 0.62, 0), ('08', 0.46, 0), ('09', 0.42, 0), ('10', None, 0), ('11', 0.50, 0.60), ('R1', 1.72, 0), ('R2', 0.36, 0), ('12', 0.90, 0), ('13', 0.45, 0)]

if sys.argv[1] == 'tiempos':
    from faster_whisper import WhisperModel
    norm = lambda t: re.sub('[^a-z0-9]', '', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode()); m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4)
    def oye(x):
        y = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ar', '16000', '-f', 'f32le', '-'], input=np.concatenate([np.zeros(SR // 4), x, np.zeros(SR // 2)]).astype(np.float32).tobytes(), capture_output=True).stdout
        return [(norm(p.word), p.start - 0.25) for g in m.transcribe(np.frombuffer(y, np.float32), language='es', word_timestamps=True)[0] for p in g.words]
    r = lee(os.path.join(TMP, 'voz/ramiro.mp3'), f'rubberband=tempo=1.08:formant=preserved,{EQ}'); r = r * (db(-19) / np.sqrt(np.mean(r[np.abs(r) > 0.01] ** 2))); a, b = max(mudos(r)[1:-1], key=lambda z: z[1] - z[0]); k = int((a + b) / 2 * SR)
    A = {f'{i:02d}': lee(os.path.join(TMP, f'voz/final/{i:02d}.wav')) for i in range(1, 14)}; A['R1'], A['R2'] = bordes(r[:k]), bordes(r[k:])
    t, V, F, PAL = 0.0, [], {}, {}
    for id, pausa, aire in ORDEN:
        x = A[id]; M = mudos(x); d = len(x) / SR; on = M[0][1] if M and M[0][0] < 0.03 else 0.0; off = M[-1][0] if M and M[-1][1] > d - 0.04 else d; dentro = [z for z in M if z[0] > on and z[1] < off]
        if pausa is None:   # antes de "Está a un metro": se cierran los ojos, coge aire, quietud y estornudo
            cierra = c(t) - 3; quieto = c(t) + 7; golpe = quieto + 11 + 28; t = s(golpe + 28) + 0.28; pausa = 0
        t += pausa; base = t - on; corte = None
        if aire: z = dentro[-1]; corte = (z[0] + z[1]) / 2   # el último silencio interior
        if corte: i = int(corte * SR); V += [(base, x[:i]), (base + corte + aire, x[i:])]
        else: V.append((base, x))
        W = []
        for p, u in oye(x):
            u = max(u, on)
            for z in M:
                if z[0] - 0.02 <= u < z[1]: u = z[1]
            W.append((p, base + u + (aire if corte and u > corte else 0)))
        PAL[id] = W; F[id] = [round(t, 3), round(base + off + aire, 3)]; t = base + off + aire
    def pal(id, ini, n=0): return c([u for p, u in PAL[id] if p.startswith(ini)][n])
    I = lambda id: c(F[id][0]); E = lambda id: c(F[id][1]); w = {'mueve': pal('02', 'mueve'), 'mira': pal('02', 'mira'), 'encerrado': pal('03', 'encerr'), 'con': pal('03', 'con'), 'hasta': pal('03', 'hasta'), 'abran': pal('03', 'abran'), 'diez': pal('04', ('diez', '10')), 'parpadeas': pal('05', 'parpad'), 'quince': pal('05', ('quince', '15')), 'saca': pal('05', 'saca'), 'ocurre': pal('06', 'ocurr'), 'algo': pal('06', 'algo'), 'cerrar': pal('06', 'cerrar'), 'ojo': pal('06', 'ojo'), 'despues': pal('06', 'desp'), 'otro': pal('06', 'otro'),
        'funciona': I('07'), 'pica': pal('08', 'pica'), 'nariz': pal('08', 'nariz'), 'cerrados': pal('09', 'cerrad'), 'uno': pal('10', ('un', '1')), 'levanta': I('11'), 'mano': pal('11', 'mano'), 'te': pal('11', 'te'), 'panuelo': pal('11', 'panuelo'), 'otra': I('R1'), 'manolo': pal('R1', 'manol'), 'muneco': pal('R2', 'mune'), 'toc1': E('R2') + 4, 'toc2': E('R2') + 12, 'quien': pal('12', 'quien'), 'no': pal('13', 'no'), 'cierra': cierra, 'quieto': quieto + 11, 'golpe': golpe}
    par = E('13') + 6; w['parpadea'] = par; vuelve = par + 27; fin = vuelve + 7 + 5; w['luz'] = vuelve
    C = {'1': 0, '2a': I('02') - 1, '2b': pal('02', 'cuando') - 1, '3a': I('03') - 2, '3b': w['hasta'] - 1, '4': I('04') - 3, '5a': I('05') - 2, '5b': w['saca'] - 2, '6a': I('06') - 2, '6b': w['cerrar'] - 3, '6bc': w['ojo'] + 6, '6c': w['despues'] - 4, '6cc': w['otro'] + 6, '7': I('07') - 2, '8': I('08') - 2, '9': I('09') - 2, '10': quieto - 8, '10b': quieto, '11': golpe, '12': golpe + 28, '13a': I('11') - 3, '13b': w['panuelo'] - 1, '13c': w['panuelo'] + 40, '14': I('R1') - 6, '15': I('R2') - 5, '16': I('12') - 3, '17a': I('13') - 4, '17b': w['no'] - 2, 'V': fin - 7}
    v = np.zeros(int((fin / FPS + 1) * SR))
    for u, x in V: i = max(0, int(u * SR)); v[i:i + len(x)] += x
    guarda(os.path.join(TMP, 'voz_montada.wav'), v)
    e = rms(v, 1 / FPS); boca = {k: [round(float(min(1, z)), 2) for z in e[C[k]:C[q]] / np.percentile(e[I(j):E(j)], 90)] for k, q, j in (('14', '15', 'R1'), ('15', '16', 'R2'))}
    json.dump({'frases': F, 'cortes': C, 'w': w, 'fin': fin, 'boca': boca}, open(os.path.join(AQUI, 'src/tiempos.json'), 'w'), indent=1)
    K = list(C.values()); D = np.diff(K) / FPS; print({k: round(float(d), 2) for k, d in zip(C, D)}, '\nmediana', round(float(np.median(D[:-1])), 2), 'máximo', round(float(D.max()), 2), 'total', round(fin / FPS, 2)); print(F, w)

else:
    T = json.load(open(os.path.join(AQUI, 'src/tiempos.json'))); C, W, F = T['cortes'], T['w'], T['frases']
    N = int(round(T['fin'] / FPS * SR)); tt = np.arange(N) / SR; rng = np.random.default_rng(7); voz = lee(os.path.join(TMP, 'voz_montada.wav'))[:N]
    f_cierra, f_golpe, f_luz, f_fin = s(W['cierra']), s(W['golpe']), s(W['luz']), s(T['fin'])
    def pb(a, fc, orden=2):
        X = np.fft.rfft(a, axis=0); fr = np.fft.rfftfreq(len(a), 1 / SR); H = 1 / np.sqrt(1 + (fr / fc) ** (2 * orden)); return np.fft.irfft(X * (H if a.ndim == 1 else H[:, None]), len(a), axis=0)
    def nota(m, d, tipo):
        f = 440 * 2 ** ((m - 69) / 12); x = np.arange(int(d * SR)) / SR; sen = lambda k: np.sin(2 * np.pi * f * k * x)
        if tipo == 'pizz': return (sen(1) + 0.45 * sen(2) * np.exp(-x * 14) + 0.2 * sen(3) * np.exp(-x * 22)) * np.exp(-x * 8) * np.minimum(1, x / 0.003)
        if tipo == 'bajo': return (sen(1) + 0.3 * sen(2)) * np.exp(-x * 4.2) * np.minimum(1, x / 0.006)
        if tipo == 'cel': return (sen(1) + 0.3 * sen(4.01) * np.exp(-x * 9)) * np.exp(-x * 3.2) * np.minimum(1, x / 0.004)
        if tipo == 'trem': return (sen(1) + 0.4 * sen(2) + 0.15 * sen(3)) * (0.62 + 0.38 * np.sin(2 * np.pi * 11 * x)) * np.minimum(1, x / 0.5) * np.minimum(1, (d - x) / 0.05)
        if tipo == 'clar': return (sen(1) + 0.33 * sen(3) + 0.12 * sen(5)) * np.minimum(1, x / 0.015) * np.minimum(1, (d - x) / 0.05) * 0.6
    def pon(p, t, a, g=1.0, lado=0.0):
        i = int(t * SR)
        if 0 <= i < len(p):
            a = a[:len(p) - i]
            if p.ndim == 1: p[i:i + len(a)] += a * g
            else: th = (lado + 1) * np.pi / 4; p[i:i + len(a)] += np.outer(a * g, [np.cos(th) * 2 ** 0.5, np.sin(th) * 2 ** 0.5])
    # --- música propia, en re menor a 116: A misterio · B "el plan" (6 y 7, más juguetón) · C a un metro (trémolo) · respiro tras el pañuelo · D de día, cómica · E vuelve el misterio en el 17
    cor = neg = 60 / 116; cor /= 2; mus = np.zeros((N, 2))
    def tictac(t, i, g=0.05): x = rng.normal(size=int(0.035 * SR)) * np.exp(-np.arange(int(0.035 * SR)) / (0.007 * SR)); pon(mus, t, x - pb(x, 5000), g, -0.7 if i % 2 else 0.7)
    MOT = [[62, 65, 69, 68, 65, 62, 61, 65], [62, 65, 70, 69, 65, 64, 61, 57], [58, 62, 67, 65, 62, 58, 57, 61]]; BAJO = [[38, 38, 41, 37], [38, 34, 41, 37], [43, 38, 34, 33]]
    def misterio(a, b, hueco=()):
        for i in range(int((b - a) / cor)):
            t = a + i * cor; k = (i // 8) % 3 if i < 24 else (i // 16) % 3
            if i % 2 == 0: pon(mus, t, nota(BAJO[k][(i // 2) % 4], 0.6, 'bajo'), 0.55 if i % 4 == 0 else 0.3)
            if not (i // 8 % 4 == 3 and i % 2): pon(mus, t, nota(MOT[k][i % 8], 0.4, 'pizz'), 0.20 if i % 2 else 0.27, 0.6 if i % 2 else -0.6)
            if i % 8 == 6: pon(mus, t, nota(MOT[k][(i * 3) % 8] + 24, 1.2, 'cel'), 0.09, 0.8)
            tictac(t, i)
    f_plan, f_nariz, f_metro, f_pan, f_dia, f_frio, f_17 = (s(C[k]) for k in ('6a', '8', '12', '13b', '14', '16', '17a'))
    misterio(0, f_plan - 0.05)
    for i in range(int((f_nariz - f_plan) / cor)):   # B: contratiempo ligero, mayor a medias
        t = f_plan + i * cor; pon(mus, t, nota([41, 48, 43, 48, 45, 48, 40, 45][i % 8], 0.5, 'bajo'), 0.5 if i % 2 == 0 else 0.22)
        if i % 8 in (1, 3, 4, 6, 7): pon(mus, t, nota([65, 69, 72, 70, 74, 72, 69, 67][i % 8], 0.35, 'pizz'), 0.26, 0.6 if i % 2 else -0.6)
        if i % 8 == 7: pon(mus, t, nota(84, 0.8, 'cel'), 0.08, 0.8)
        tictac(t, i, 0.04)
    misterio(f_nariz, f_cierra)
    env = np.clip((f_cierra + 0.05 - tt) / 0.05, 0, 1); env[int(f_golpe * SR):] = 1; mus *= env[:, None]
    d = f_pan - f_metro - 0.35                                                    # C: sube mientras sube la mano y se corta antes de "y te da"
    for m, l, g in ((38, 0, 0.30), (45, -0.7, 0.13), (50, 0.7, 0.10)): pon(mus, f_metro + 0.1, nota(m, d - 0.1, 'trem') * np.linspace(0.55, 1.25, int((d - 0.1) * SR)), g, l)
    for i in range(int(d / neg)): pon(mus, f_metro + 0.1 + i * neg, nota(38, 0.5, 'bajo'), 0.35)
    for t, m, l in ((0.40, 77, -0.5), (0.62, 81, 0.5), (0.95, 74, 0)): pon(mus, f_pan + t, nota(m, 1.3, 'cel'), 0.13, l)   # respiro tierno: tres notas y aire
    for i in range(int((f_frio - f_dia) / cor)):                                  # D: paso cómico
        t = f_dia + i * cor; pon(mus, t, nota([38, 45, 41, 45, 43, 38, 45, 33][(i // 2) % 8], 0.5, 'bajo'), 0.55) if i % 2 == 0 else pon(mus, t, nota([62, 65, 69, 65][(i // 2) % 4], 0.3, 'pizz'), 0.2, 0.6)
        if i % 8 in (0, 3, 5): pon(mus, t, nota({0: 65, 3: 69, 5: 62}[i % 8], 0.16, 'clar'), 0.15, -0.6)
    q = s(W['toc1']) - 0.12; hueco = 1 - 0.85 * (np.clip((tt - q) / 0.05, 0, 1) * np.clip((s(W['toc2']) + 0.25 - tt) / 0.05, 0, 1)); mus *= hueco[:, None]   # sitio para el toc-toc
    x = nota(38, f_17 - f_frio, 'trem'); pon(mus, f_frio, x, 0.16); 
    for i, m in enumerate((62, 65, 68, 61)): pon(mus, s(W['quien']) + 0.05 + i * neg, nota(m + 12, 0.9, 'cel'), 0.10, 0.6 if i % 2 else -0.6)
    misterio(f_17, f_luz + 0.05); mus *= np.clip((f_luz + 0.05 - tt) / 0.05, 0, 1)[:, None]
    # --- efectos (pico propio; el grupo entero va a x0,425). Los de archivo son CC0 de assets/sfx/MANIFEST.csv; ant = dónde cae el golpe dentro del archivo
    efe = np.zeros(N); LISTA = {}; n_sfx = 0
    def suma(nombre, t, a, g):
        global n_sfx
        n_sfx += 1; LISTA.setdefault(nombre, np.zeros(N)); pon(LISTA[nombre], t, a, g); pon(efe, t, a, g)
    def arch(nombre, f, cuadro, g, ini=0, dur=None, af=None, ant=0):
        a = lee(os.path.join(SFX, f), af)[int(ini * SR):]; a = a[:int(dur * SR)] if dur else a; suma(nombre, max(0, s(cuadro) - ant), bordes(a / np.max(np.abs(a)), 0.004), g)
    lin = lambda d: np.arange(int(d * SR)) / SR
    x = lin(0.2); a = pb(np.sign(np.sin(2 * np.pi * 100 * x)) * (rng.random(len(x)) > 0.3) * (np.sin(2 * np.pi * 17 * x) > -0.2), 2600); suma('lámpara que falla', s(6), bordes(a / np.max(np.abs(a))), 0.16)
    arch('Manolo cambia de pose', 'puertas/door-creak-01.mp3', W['mira'], 0.20, ini=0.03, dur=0.24)
    arch('reja', 'puertas/iron-gate-01.mp3', W['encerrado'] + 9, 0.34, ant=0.28, dur=0.75)
    arch('candado', 'puertas/door-lock-01.mp3', W['encerrado'] + 17, 0.24, ant=0.07, dur=0.35)
    def tiza(nombre, C0, pasos, g):   # un golpecito por trazo, contado como un solo efecto
        z = np.zeros(int((pasos[-1] / FPS + 0.15) * SR)); p = lee(os.path.join(SFX, 'ui-pops-clicks/ready-pop-01.mp3')); p = bordes(p / np.max(np.abs(p)), 0.002)
        for j, k in enumerate(pasos): pon(z, s(k), p, 1 if j == len(pasos) - 1 else 0.6)
        suma(nombre, s(C0), z, g)
    tiza('tiza 10 m', max(C['4'] + 2, W['diez'] - 14), [0, 4, 8, 12, 19], 0.16)
    n = int(0.13 * SR); a = pb(rng.normal(size=n), 900) * np.sin(np.pi * np.arange(n) / n) ** 2; b = lin(0.12); p = np.zeros(int(0.25 * SR)); p[:n] = a / np.max(np.abs(a)) * 0.7
    h = np.sin(2 * np.pi * (70 + 60 * np.exp(-b * 60)) * b) * np.exp(-b * 34) * np.minimum(1, b / 0.003); i = int(0.1 * SR); p[i:i + len(h)] += h
    suma('parpadeo 1', s(W['parpadeas'] + 3), p, 0.28); suma('parpadeo 2', s(W['quince'] + 5), p, 0.28)
    tiza('tiza de la cuenta', C['5b'] + 2, [0, 4, 8, 11, 14, 17, 20], 0.11)
    arch('idea', 'instrumentos/single-harp-pluck-01.mp3', W['algo'] - 2, 0.18, dur=0.9, af='afade=t=out:st=0.4:d=0.5')
    for nom, k in (('guiño 1', W['ojo'] + 1), ('guiño 2', W['otro'] + 1)): arch(nom, 'cartoon-comedia/cartoon-eye-blink-01.mp3', k, 0.20, ini=0.54, dur=0.25, ant=0.04)
    pp = nota(74, 0.3, 'pizz'); suma('motita', s(W['pica']), pp / np.max(np.abs(pp)), 0.13)
    arch('párpado vencido', 'impactos/growth-8a240c2d666bd9242d41a6c3-retry.mp3', W['cierra'] + 1, 0.22, dur=0.4)
    arch('coge aire', 'humanos/pre-sneeze-intake-01.mp3', C['10b'], 0.24, ini=0.77, dur=0.36, af='afade=t=out:st=1.0:d=0.13')
    # ¡achís! sin voz: "ch" de ruido agudo, soplo medio que cae y un golpe grave; encima, el impacto. Un solo golpe
    x = lin(0.62); z = rng.normal(size=len(x)); ch = pb(z, 7500) - pb(z, 2300); so = pb(rng.normal(size=len(x)), 1500) - pb(rng.normal(size=len(x)), 420); nz = lambda a: a / np.sqrt(np.mean(a ** 2))
    a = nz(ch) * np.exp(-x * 13) * np.minimum(1, x / 0.004) * 0.24 + nz(so) * (np.exp(-x * 8) * np.minimum(1, x / 0.03)) * 0.17; h = np.sin(2 * np.pi * (75 + 95 * np.exp(-x * 30)) * x) * np.exp(-x * 13) * np.minimum(1, x / 0.003); im = lee(os.path.join(SFX, 'transiciones-whoosh/short-video-impact-01.mp3')); im = im / np.max(np.abs(im)); a = a + 0.7 * h; m = min(len(im), len(a)); a[:m] += 0.75 * im[:m]
    suma('GOLPE', f_golpe, bordes(np.tanh(1.5 * a / np.max(np.abs(a))), 0.002), 0.62)
    x = lin(0.9); suma('Manolo a un metro', s(C['12'] + 3), (np.sin(2 * np.pi * (52 + 30 * np.exp(-x * 7)) * x) + 0.35 * np.sin(2 * np.pi * (104 + 60 * np.exp(-x * 7)) * x)) * np.exp(-x * 4) * np.minimum(1, x / 0.004), 0.17)
    arch('la mano sube', 'suspenso/horror-creak-17.mp3', W['levanta'], 0.32, ini=0.12, dur=0.95, af='afade=t=in:st=0.12:d=0.1,afade=t=out:st=0.8:d=0.27')
    arch('pañuelo', 'papel-tela/paper-fabric-card-flip-06.mp3', W['te'] + 2, 0.36, ant=0.12, dur=0.35)
    arch('se enciende la luz', 'mecanicos/growth-ebc3167dc5a581b1bc4f9861-part-1-v1.mp3', C['14'], 0.26)
    for k in ('toc1', 'toc2'): arch(k, 'oficina-tech/backlog-adapt-editorial-tap.mp3', W[k], 0.36, af='bass=g=4:f=300')
    tiza('tiza ?', W['quien'] + 6, [0, 14], 0.15)
    arch('aparece Manolo', 'cartoon-comedia/cartoon-pop-01.mp3', W['parpadea'] + 5, 0.20, dur=0.14, ant=0.02)
    arch('se va la luz', 'mecanicos/growth-ebc3167dc5a581b1bc4f9861-part-1-v1.mp3', W['luz'], 0.24)
    # --- ambiente: aire de tienda, 24 dB bajo la voz; callado en el silencio
    amb = pb(rng.normal(size=(N, 2)), 380); amb = amb / np.sqrt(np.mean(amb ** 2)) + 0.5 * np.sin(2 * np.pi * 100 * tt)[:, None]
    # --- niveles
    v0 = np.sqrt(np.mean(voz[np.abs(voz) > 0.01] ** 2)); act = lambda a: np.sqrt(np.mean(a[np.abs(a) > 1e-3] ** 2)); alisa = lambda a, d: np.convolve(a, np.ones(int(d * SR)) / int(d * SR), 'same')
    on = np.clip(alisa(alisa(np.abs(voz), 0.05), 0.12) / (v0 * 0.35), 0, 1)
    mus *= v0 * db(-17) / act(mus[:int(f_plan * SR)]) * db(-3 * on)[:, None]
    ini_q = f_cierra + 0.45; calla = np.where((tt > f_cierra) & (tt < f_golpe), 0.0, 1.0); calla = alisa(calla, 0.02); calla[int(f_golpe * SR):] = 1
    quieto = np.ones(N); quieto[(tt > s(W['quieto'])) & (tt < f_golpe)] = 0; quieto = alisa(quieto, 0.02); quieto[int(f_golpe * SR):] = 1   # tras coger aire no suena nada
    G = 0.425 * db(-4 * on) * quieto; efe *= G; LISTA = {k: a * G for k, a in LISTA.items()}   # grupo x0,425: el 15 % menos ya va aquí
    amb = amb / np.sqrt(np.mean(amb ** 2)) * v0 * db(-24)
    pan = (voz + efe)[:, None] + mus * calla[:, None] + amb * calla[:, None]; guarda(os.path.join(TMP, 'crudo.wav'), pan)
    def mide(f):
        e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; e = e[e.rindex('Summary'):]
        return float(re.search(r'I:\s+(-?[\d.]+)', e)[1]), float(re.search(r'Peak:\s+(-?[\d.]+)', e)[1])
    META = -14.5; sal = os.path.join(TMP, 'mezcla.wav'); g = META - mide(os.path.join(TMP, 'crudo.wav'))[0]; mejor = None
    for _ in range(14):
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(TMP, 'crudo.wav'), '-af', f'volume={g:.2f}dB,aresample=192000,alimiter=limit={db(-2.2):.4f}:attack=2:release=60:level=0,aresample=48000', '-c:a', 'pcm_s16le', sal + '.t.wav'], check=True); I, Pk = mide(sal + '.t.wav')
        if mejor is None or abs(META - I) < abs(META - mejor[1]): mejor = (g, I, Pk); os.replace(sal + '.t.wav', sal)
        if abs(META - I) < 0.1: break
        g += (META - I) * 0.7
    if os.path.exists(sal + '.t.wav'): os.remove(sal + '.t.wav')
    print('ganancia', round(mejor[0], 1), 'LUFS', mejor[1], 'pico', mejor[2], '| efectos', n_sfx)
    z = pan[int((s(W['quieto']) + 0.03) * SR):int((f_golpe - 0.02) * SR)]; print('quietud: pico dBFS', round(20 * np.log10(np.max(np.abs(z)) + 1e-9), 1), f"durante {f_golpe - s(W['quieto']):.2f} s")
    dB = lambda a: round(20 * np.log10(np.sqrt(np.mean(a ** 2)) / v0 + 1e-9), 1); print('música frente a la voz: con voz', dB(mus[on > 0.9]), '| en huecos', dB(mus[(on < 0.1) & (calla > 0.9)]), '| por plano', {k: dB(mus[int(s(C[k]) * SR):int(s(C[k] + 24) * SR)]) for k in C if k != 'V'})
    fuerte = lambda a: 20 * np.log10(np.sqrt(np.max(alisa(a ** 2, 0.05))) / v0)
    for k, a in sorted(LISTA.items(), key=lambda q: -fuerte(q[1])): print(f'  {k}: en {np.argmax(np.abs(a) > 1e-5) / SR:.2f} s (pico en {np.argmax(np.abs(a)) / SR:.2f}), {fuerte(a):.1f} dB frente a la voz (50 ms), pico {20 * np.log10(np.max(np.abs(a)) / v0):.1f}')
    assert max(LISTA, key=lambda k: fuerte(LISTA[k])) == 'GOLPE' == max(LISTA, key=lambda k: np.max(np.abs(LISTA[k]))), 'el golpe tiene que ser el efecto más fuerte'
