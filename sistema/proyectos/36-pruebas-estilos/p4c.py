"""Video 4 completo (horizontal) con el piano del usuario. 0-13.2 s = prueba aprobada: cortes y frases sobre los acordes. Prueba 4 = estilo del video 4 (foto de grupo en cuadrícula, gris, negro y B/N selectivo). Tramo del original: 0-10 s."""
from est import *
D = Doc(1920, 1080, 60, 24); F = 'semi'
P = lambda *w: [(t, a, F, BL) for t, a in w]
A = rec('foto/4703925.jpg', 16 / 9, .5, .55, 1.0, 1080, f=orilla); B = rec('foto/1000618.jpg', 16 / 9, .5, .5, 1.0, 1080, f=orilla)
A2 = rec('foto/4703925.jpg', 16 / 9, .53, .42, .62, 1080, f=orilla)
X, Y = [0, 1 / 3, 2 / 3, 1], [0, .32, .66, 1]
def celda(src, i, j, quem=0):
    """Recorte de la celda (columna i, fila j); quem=1 → sobreexpuesta con franjas de color."""
    out = f'{TMP}/cel_{hashlib.md5(src.encode()).hexdigest()[:6]}_{i}{j}{quem}.png'
    if not os.path.exists(out):
        m = Image.open(src).convert('RGB'); W, H = m.size; m = m.crop((round(X[i] * W), round(Y[j] * H), round(X[i + 1] * W), round(Y[j + 1] * H)))
        if quem:
            a = np.asarray(m, float); g = a.mean(2, keepdims=True); a = 255 * ((g + (a - g) * 2.6) / 255 * 3.4) ** 1.0 + 25; a = np.stack([np.roll(a[..., 0], 8, 1), a[..., 1], np.roll(a[..., 2], -8, 1)], -1); m = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        m.save(out)
    return {'tipo': 'imagen', 'src': out, 'ancho': X[i + 1] - X[i], 'alto': Y[j + 1] - Y[j], 'x': (X[i] + X[i + 1]) / 2, 'y': (Y[j] + Y[j + 1]) / 2}
LIN = [{'tipo': 'color', 'rgb': [10, 10, 14], 'w': .0012, 'h': 1, 'x': x, 'y': .5, 'opacidad': .6} for x in X[1:3]] + [{'tipo': 'color', 'rgb': [10, 10, 14], 'w': 1, 'h': .0021, 'x': .5, 'y': y, 'opacidad': .45} for y in Y[1:3]]
c = lambda s, i, j, d0, d1, q=0: {**celda(s, i, j, q), 'd0': d0, 'd1': d1}
DE = {'tipo': 'destello', 't': 0, 'n': 6}

# --- música: tramo del piano que empieza en el acorde de 15.37 s; b[k] = acordes en tiempo del video
INI = 15.33; N = [(t - INI, f) for t, f in json.load(open(f'{AQ}/piano_notas.json')) if INI <= t < INI + 62]
b = [round(t * 24) / 24 for t, f in N if f > .74 or t > 41 or (t > 13 and f > .47)]; print('acordes', [round(x, 2) for x in b])
nota = lambda t, w=.2: min((x for x, _ in N), key=lambda x: abs(x - t)) if min(abs(x - t) for x, _ in N) < w else t
# --- voz: cada frase se coloca donde pide el acorde
W0 = json.load(open(f'{AQ}/words10.json')); INIF = [0, 1.5, 3.42, 4.22, 5.67, 6.59, 7.66, 8.8]; FIN = [1.42, 3.34, 4.12, 5.57, 6.49, 7.58, 8.72, 9.75]
PON = [.03, b[3] - .86, b[4], b[5], b[7], b[8], b[9], b[11] - .42]
def T(t): k = max(j for j in range(8) if INIF[j] <= t + .02); return t - INIF[k] + PON[k]
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{AQ}/voz10.wav', '-ac', '1', '-ar', '44100', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); y = np.zeros(int(13.2 * 44100), np.float32)
for a, z, q in zip(INIF, FIN, PON):
    a0 = max(0, a - .06); s = v[int(a0 * 44100):int(z * 44100)].copy(); n = 700; s[:n] *= np.linspace(0, 1, n); s[-n:] *= np.linspace(1, 0, n); o = int(max(0, q - (a - a0)) * 44100); y[o:o + len(s)] += s
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', '44100', '-i', '-', f'{AQ}/voz4b.wav'], input=y.tobytes(), check=True)
c1, c2, c3, c4, c5, c6, c7, c8 = b[2], b[3], b[4], b[5], b[7], b[8], b[9], b[11]
# 1. cuadrícula: las celdas se queman con las notas sueltas
fl = [nota(t) for t in (.42, .75, 1.13, 1.5, 1.85)]; ce = [(0, 1), (2, 2), (2, 0), (1, 0), (0, 2)]
D.plano(0, c1, [im(A, **zoom(c1, 1.0, 1.04)), *[c(A, i, j, t, t + .11, 1) for (i, j), t in zip(ce, fl)], *[dict(l) for l in LIN]], fx=[DE])
for t, a, x in (('Nadie', 0, .17), ('va a venir', T(.36), .5), ('a salvarte', T(.74), .83)): D.linea([(t, F, BL)], 34, a, c1, x, .5, sombra=.6)
# 2. tarjeta sobre gris
D.plano(c1, c2, [im(gris()), {'tipo': 'imagen', 'src': A, 'ancho': .44, 'borde': 9, 'x': .5, 'y': .5, 'escala': [[0, 1.12, 'out'], [.25, 1.0, 'lin'], [1.2, .92]], 'sombra': {'blur': 10, 'opacidad': .4, 'dy': 3, 'dx': 2}, 'fx': [DE]}])
D.linea([('Y si yo', F, NG)], 34, T(1.5), c2, .15, .5); D.linea([('tuviera que', F, NG)], 34, T(2.0), c2, .86, .5)
# 3. negro
D.plano(c2, c3, [])
for t, a, x in (('empezar', c2, .19), ('de cero', T(2.6), .5), ('hoy', T(2.96), .81)): D.linea([(t, F, BL)], 31, a, c3, x, .5)
# 4. foto más cerca
D.plano(c3, c4, [im(A2, x=[[0, .507, 'lin'], [1.1, .493]], opacidad=[[0, .15, 'lin'], [.15, 1]], **zoom(1.1, 1.03, 1.07))]); D.crece(P(('haría', T(3.44)), ('esto.', T(3.66))), c4, 34)
# 5. cambia de grupo celda a celda; la del centro cae en el acorde 6
m = b[6] - c4; or_ = [(2, 0, .22), (2, 1, .33), (2, 2, .44), (1, 2, .55), (0, 2, .66), (0, 1, .77), (0, 0, .87), (1, 0, .95), (1, 1, m)]; cs = []
for i, j, d in or_: cs += [c(B, i, j, d, c5 - c4 + .1)] + ([c(B, i, j, d, d + .1, 1)] if (i, j) in ((2, 1), (0, 2), (0, 1), (1, 1)) else [])
D.plano(c4, b[6], [im(A), *cs, *[dict(l) for l in LIN]]); D.plano(b[6], c5, [im(B, **zoom(c5 - b[6], 1.03, 1.1)), *[dict(l) for l in LIN]], fx=[{'tipo': 'golpe', 't': 0, 'n': 5, 'fuerza': .12}]); D.crece(P(('La mayoría', T(4.22)), ('hace', T(4.66)), ('lo mismo.', T(5.08))), c5, 34)
# 6. destello, media pantalla que entra, negativo justo antes del acorde
B2 = rec('foto/1000618.jpg', 16 / 9, .5, .45, .62, 1080, f=orilla); d6 = c6 - c5
D.plano(c5, c6, [im(B2, **zoom(d6, 1.0, 1.06)), {'tipo': 'imagen', 'src': rec('foto/4703925.jpg', 8 / 9, .72, .45, .75, 1080, f=orilla), 'ancho': .5, 'alto': 1.0, 'y': .5, 'x': [[0, -.25, 'out'], [.22, .25]], 'd0': d6 * .55, 'fx': [{'tipo': 'barrido', 't': 0, 'n': 5, 'px': 160}]}], fx=[DE, {'tipo': 'negativo', 't': d6 - .1, 'n': 2}])
D.crece(P(('Espera', T(5.67)), ('el lunes.', T(6.03))), c6, 34)
# 7. gris con texto
D.plano(c6, c7, [im(gris(), **zoom(1.0, 1.0, 1.06))]); D.crece([('Espera', T(6.59), F, NG), ('las ganas.', T(6.93), F, NG)], c7, 32, sombra=None)
# 8. B/N con una persona a color, la cámara se desliza; palabra gigante detrás
sil = silueta('foto/1000618.jpg', 'obr'); s2 = f'{TMP}/s_obr2.png'
if not os.path.exists(s2):
    a = np.asarray(Image.open(sil)).copy(); w = a.shape[1]; a[:, :int(w * .3), 3] = 0; a[:int(a.shape[0] * .47), :int(w * .36), 3] = 0; Image.fromarray(a).save(s2)
def bn(m): 
    from PIL import ImageOps, ImageEnhance; return orilla(ImageEnhance.Brightness(ImageOps.grayscale(m).convert('RGB')).enhance(1.12))
def vivo(m):
    from PIL import ImageEnhance; al = m.getchannel('A'); q = ImageEnhance.Brightness(ImageEnhance.Color(m.convert('RGB')).enhance(1.35)).enhance(1.35); q.putalpha(al); return q
fb = rec('foto/1000618.jpg', 16 / 9, .5, .28, .75, 1080, f=bn); fs = rec(s2, 16 / 9, .5, .28, .75, 1080, 'png', f=vivo)
FIN1 = b[13]; L8 = FIN1 - c7; n1, n2 = T(8.92) - c7, c8 - c7
cam = {'x': [[0, .44, 'out'], [.5, .495, 'lin'], [L8, .505]], 'escala': [[0, 1.16, 'out'], [.5, 1.1, 'lin'], [n2, 1.12, 'out'], [n2 + .22, 1.17, 'lin'], [L8, 1.2]]}
def giga(t, x, d0):
    g, gw, gh = png([(t, 'bold', BL)], 124, -.045)
    return {'tipo': 'imagen', 'src': g, 'ancho': gw / 1080, 'x': [[0, x - .006, 'lin'], [2, x]], 'y': .4, 'd0': d0, 'opacidad': [[0, 0, 'lin'], [.12, 1]], 'fx': [{'tipo': 'barrido', 't': 0, 'n': 6, 'px': 200, 'margen': True}]}
D.plano(c7, FIN1, [im(fb, **cam), giga('NUNCA', .235, n1), giga('LLEGA', .765, n2), im(fs, **cam)])
D.crece(P(('Espera', T(7.66)), ('la', T(7.94)), ('motivación.', T(8.04))), T(8.8) - .08, 34, y=.62); D.linea([('Y', F, BL)], 34, T(8.8), FIN1, .5, .11, sombra=.6)

# ================= RESTO DEL GUION =================
VO = '/home/user/i-have-adhd/sistema/proyectos/34-salvarte-estrategia/'
U = [(13.41, 15.04), (15.57, 17.09), (17.82, 18.47), (19.18, 20.41), (20.7, 22.12), (22.49, 22.98), (23.58, 23.95), (24.72, 25.2), (25.51, 27.12), (27.76, 28.43), (28.68, 29.45), (30.22, 30.97), (31.69, 33.94), (34.54, 36.29), (37.05, 38.25),
     (38.82, 39.73), (40.05, 42.06), (42.81, 45.31), (45.92, 47.54), (47.94, 50.06), (51.04, 52.0), (52.68, 53.78)]
AIRE = {1: .15, 2: .3, 5: .1, 6: .3, 7: .45, 11: .4, 14: .4, 20: .5, 21: .45}     # respiro antes de cada frase (s)
raw = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', VO + 'voz_will.mp3', '-ac', '1', '-ar', '44100', '-af', 'loudnorm=I=-16:TP=-2', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
Q = []; t = FIN1
for k, (a, z) in enumerate(U):
    if k: t = next(x for x in b if x >= t + AIRE.get(k, .06))                    # la frase entra en el primer acorde libre
    Q.append(t); t += z - a
FINV = t; VZ = np.zeros(int(66 * 44100), np.float32); VZ[:len(y)] = y
for (a, z), q in zip(U, Q):
    s = raw[int((a - .05) * 44100):int((z + .08) * 44100)].copy(); n = 900; s[:n] *= np.linspace(0, 1, n); s[-n:] *= np.linspace(1, 0, n); o = int((q - .05) * 44100); VZ[o:o + len(s)] += s
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', '44100', '-i', '-', f'{AQ}/voz4c.wav'], input=VZ.tobytes(), check=True)
WW = [w for w in json.load(open(VO + 'words.json')) if w[2] > 13.4]; PU = []
for k, (a, z) in enumerate(U):
    PU.append([(w, round((Q[k] + max(s, a) - a) * 24) / 24) for w, s, e in WW if a - .02 < e - .03 <= (U[k + 1][0] if k + 1 < len(U) else 99)])
def pal(k, *g):
    """Agrupa las palabras de la frase k: pal(k, 2, 2) → dos grupos de 2 palabras: [(texto, t), ...]"""
    o = []; i = 0
    for n in g: o.append((' '.join(w for w, _ in PU[k][i:i + n]), PU[k][i][1])); i += n
    assert i == len(PU[k]), (k, i, PU[k]); return o
E = lambda k: Q[k + 1] if k + 1 < len(Q) else FINV                              # fin visual de la frase k = entrada de la siguiente
MASK = f'{TMP}/masc.png'
if not os.path.exists(MASK):
    yy, xx = np.mgrid[0:1080, 0:1920]; r = np.hypot((xx - 960) / 960, (yy - 540) / 540); Image.fromarray((np.clip((r - .7) / .45, 0, 1) * 255).astype(np.uint8)).save(MASK)
JOBS = []
def seg(c, ini, dur, x=.5, y=.5, h=1.0, g=''):
    """Trozo del clip ya encuadrado, con color unificado y orilla desenfocada (como el original)."""
    out = f'{TMP}/g_{hashlib.md5(json.dumps([c, ini, round(dur, 2), x, y, h, g]).encode()).hexdigest()[:12]}.mp4'
    if not os.path.exists(out):
        JOBS.append(['ffmpeg', '-v', 'error', '-y', '-ss', str(ini), '-t', f'{dur + .3:.2f}', '-i', f'{AQ}/clip/{c}.mp4', '-loop', '1', '-i', MASK, '-filter_complex',
          f"[0:v]fps=24,crop='min(iw,ih*16/9)*{h}':'min(ih,iw*9/16)*{h}':(iw-ow)*{x}:(ih-oh)*{y},scale=1920:1080,setsar=1,eq=saturation=.88:contrast=1.06:brightness=-.045{',' + g if g else ''},format=gbrp,split[a][q];[q]gblur=11,colorchannelmixer=rr=.74:gg=.74:bb=.74[d];[1:v]format=gbrp[m];[a][d][m]maskedmerge,format=yuv420p", '-an', '-t', f'{dur + .25:.2f}', '-crf', '14', '-preset', 'veryfast', '-threads', '1', out])
    return out
def toma(t0, t1, c, ini, x=.5, y=.5, h=1.0, z=(1.0, 1.05), fx=(), g='', extra=()):
    D.plano(t0, t1, [vid(seg(c, ini, t1 - t0, x, y, h, g), 0, **zoom(t1 - t0, *z)), *extra], fx=fx)
FL = {'tipo': 'destello', 't': 0, 'n': 5}; NEG = {'tipo': 'negativo', 't': 0, 'n': 1}; BA = {'tipo': 'barrido', 't': 0, 'n': 5, 'px': 230}; GO = {'tipo': 'golpe', 't': 0, 'n': 5, 'fuerza': .16}
def dice(g, t1, tam=34, rgb=BL, **k): D.crece([(w, t, F, rgb) for w, t in g], t1, tam, sombra=.6 if rgb == BL else None, **k)
def desenf(m):
    from PIL import ImageOps; return ImageOps.grayscale(m).convert('RGB').filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * .72))
sub_ = lambda k: [x[1] for x in PU[k]]
# 9 «Yo aplicaría una regla que llamaría»
g = pal(0, 2, 2, 2); toma(Q[0], g[1][1], '215751', 1, .4, .3, .8, fx=[FL]); toma(g[1][1], g[2][1], '126557', 4, .5, .3, .75); toma(g[2][1], E(0), '126558', 5, .4, .3, .62)
dice(g, E(0))
# 10 «la regla de / UNA SOLA COSA» sobre gris, grande como la firma del original
g = pal(1, 3, 3); D.plano(Q[1], E(1), [im(gris(), **zoom(1.8, 1.0, 1.06))])
D.linea([(g[0][0], F, NG)], 34, g[0][1], E(1), .5, .43); q_, w_, h_ = png([('UNA SOLA COSA', 'bold', NG)], 84, -.035)
D.C.append({'tipo': 'imagen', 'src': q_, 'ancho': w_ / 1080, 'x': .5, 'y': .535, 't0': g[1][1], 't1': E(1), 'z': 500, 'opacidad': [[0, 0, 'lin'], [.1, 1]], 'escala': [[0, .94, 'out'], [.25, 1, 'lin'], [2, 1.09]]})
# 11 «Funciona así» tarjeta con marco sobre la misma foto en gris y desenfocada
D.plano(Q[2], E(2), [im(rec('foto/1000618.jpg', 16 / 9, .5, .5, 1.0, 1080, f=desenf), **zoom(1.2, 1.12, 1.05)), {'tipo': 'imagen', 'src': rec(cuadro('131990', 2.5), 1.5, .5, .5, 1.0, 800), 'ancho': .46, 'borde': 7, 'x': .5, 'y': .56, 'escala': [[0, 1.1, 'out'], [.25, 1.0, 'lin'], [1.2, 1.05]], 'sombra': {'blur': 24, 'opacidad': .5, 'dy': 8}}], fx=[FL])
dice(pal(2, 1, 1), E(2), y=.13)
# 12-13 «Esta noche en un papel / escribes una sola tarea»
g = pal(3, 2, 3); toma(Q[3], g[1][1], '130513', 3, .4, .4, .9); toma(g[1][1], E(3), '131993', 1, .5, .5, 1.0, fx=[BA]); dice(g, E(3))
g = pal(4, 1, 3); toma(Q[4], g[1][1], '8256', 4, .5, .5, .9, g='eq=brightness=-.16'); toma(g[1][1], E(4), '131990', 3, .7, .8, .62); dice(g, E(4))
# 14 «no diez» collage que gira sobre negro
fo = [('5522892', .33, .36), ('272675', .62, .30), ('3511342', .25, .62), ('1246277', .73, .60), ('513529', .44, .70), ('5011953', .57, .52), ('4158123', .40, .47), ('10084531', .68, .74), ('7017231', .30, .80), ('4133121', .53, .22)]
D.plano(Q[5], E(5), [{'tipo': 'grupo', 'w': 1, 'h': 1, 'x': .5, 'y': .5, 'rot': [[0, -7, 'out'], [.5, 0, 'lin'], [1.5, 2.5]], 'escala': [[0, 1.35, 'out'], [.45, 1.0, 'lin'], [1.5, .95]], 'r_max': 1.0, 'capas': [
    {'tipo': 'imagen', 'src': rec(f'foto/{n}.jpg', 1.15, .5, .4, .85, 500), 'ancho': .175, 'x': [[0, .5 + (x - .5) * 2.1, 'out'], [.4, x]], 'y': [[0, .5 + (yy_ - .5) * 2.1, 'out'], [.4, yy_]], 't0': Q[5] - .01, 't1': E(5) + .1, 'z': i, 'brillo': .72} for i, (n, x, yy_) in enumerate(fo)]}], fx=[BA])
dice(pal(5, 2), E(5), 44)
# 15 «Una.» negro y silencio visual
D.plano(Q[6], E(6), []); dice(pal(6, 1), E(6), 78)
# 16-17 «Mañana / la haces antes de tocar el teléfono»
toma(Q[7], E(7), '729', 7.6, .5, .5, .9, (1.0, 1.08)); dice(pal(7, 1), E(7), 78, y=.76)
g = pal(8, 2, 3, 2); toma(Q[8], g[1][1], '143158', 5, .7, .6, .75); toma(g[1][1], g[2][1], '34091', 3, .5, .5, .9, fx=[BA]); toma(g[2][1], E(8), '202987', 3, .5, .5, .85, fx=[NEG]); dice(g[:2], g[2][1]); dice(g[2:], E(8), 78)
# 18-19 «Sin ganas, sin pensarlo»
toma(Q[9], E(9), '40205', 2, .5, .4, .8); dice(pal(9, 2), E(9)); m = (Q[10] + E(10)) / 2; m = min(b, key=lambda x: abs(x - m)); m = m if Q[10] + .3 < m < E(10) - .25 else round((Q[10] + E(10)) * 12) / 24
toma(Q[10], m, '8294', 4, .4, .5, .9); toma(m, E(10), '27539', 2.2, .5, .5, .8, fx=[GO]); dice(pal(10, 2), E(10))
# 20 «¿Por qué funciona?» gris
D.plano(Q[11], E(11), [im(gris(), **zoom(1.4, 1.0, 1.06))]); dice(pal(11, 2, 1), E(11), 32, NG)
# 21 «Porque tu cerebro / no necesita motivación / para actuar»
g = pal(12, 1, 2, 2, 1, 2); toma(Q[12], g[1][1], '15522', .3, .5, .5, .9, g='eq=brightness=-.16'); toma(g[1][1], g[2][1], '15522', 2.2, .5, .5, .9, fx=[FL], g='eq=brightness=-.16'); toma(g[2][1], g[3][1], '66986', .5, .5, .3, .8); toma(g[3][1], g[4][1], '66986', 4, .5, .2, .55); toma(g[4][1], E(12), '65656', 2.6, .5, .5, .85, fx=[NEG, GO], g='eq=brightness=-.14')
dice(g[:2], g[2][1]); dice(g[2:4], g[4][1]); dice(g[4:], E(12), 78)
# 22 «La motivación / llega / después» repartido sobre negro; «de actuar»
g = pal(13, 2, 1, 1, 2); D.plano(Q[13], g[3][1], [])
for (w, t_), x in zip(g[:3], (.2, .5, .8)): D.linea([(w, F, BL)], 31, t_, g[3][1], x, .5)
toma(g[3][1], E(13), '39475', 2.5, .5, .5, .9, fx=[GO]); dice(g[3:], E(13), 78)
# 23 «Y aquí pasa algo más» plano que se vuelve tarjeta sobre gris
g = pal(14, 2, 1, 2); toma(Q[14], g[1][1], '126557', 6, .6, .4, .7, fx=[FL])
D.plano(g[1][1], E(14), [im(gris()), {'tipo': 'video', 'src': seg('126557', 6.6, 2, .6, .4, .7), 'ancho': .6, 'alto': .6, 'x': .5, 'y': .5, 'escala': [[0, 1.05, 'out'], [.25, .95, 'lin'], [1.4, .87]], 'sombra': {'blur': 22, 'opacidad': .4, 'dy': 8}}]); dice(g, E(14))
# 24-25 «Cuando cumples una, / al día siguiente confías un poco más en ti»
g = pal(15, 1, 1, 1); toma(Q[15], g[1][1], '197976', 1.8, .5, .5, .95, g='eq=brightness=-.16'); toma(g[1][1], E(15), '197976', 3.5, .3, .6, .6, fx=[FL], g='eq=brightness=-.16'); dice(g, E(15))
g = pal(16, 3, 1, 2, 1, 2); toma(Q[16], g[1][1], '202743', 3.5, .8, .5, .9, fx=[BA]); toma(g[1][1], g[3][1], '135159', 3, .05, .75, .6, g='eq=brightness=.05:contrast=1.1'); toma(g[3][1], E(16), '66986', 7.8, .5, .2, .8, fx=[FL]); dice(g[:1], g[1][1]); dice(g[1:3], g[3][1]); dice(g[3:], E(16), 60, y=.62)
# 26 «Y esa confianza / es lo único que / nadie te puede dar»
g = pal(17, 3, 4, 2, 2); toma(Q[17], g[1][1], '389836', .8, .6, .5, .9)
cu = [('52101', 1.0), ('200657r', 2), ('27539', 2.2), ('152648', 1.5)]; mt = (g[1][1] + g[2][1]) / 2
D.plano(g[1][1], g[2][1], [{'tipo': 'video', 'src': seg(c_, i_, 2.0), 'ancho': .4985, 'alto': .4975, 'x': .25 + .5 * (n % 2), 'y': .25 + .5 * (n // 2), 'd0': n * .07} for n, (c_, i_) in enumerate(cu)], fx=[{'tipo': 'negativo', 't': 0, 'n': 1}])
fa = rec('foto/4703925.jpg', 16 / 9, .5, .55, 1.0, 1080, f=bn); d_ = E(17) - g[2][1]
D.plano(g[2][1], E(17), [im(fa, brillo=.66, **zoom(d_, 1.0, 1.05)), c(A, 0, 1, .12, .24, 1), c(A, 2, 0, .3, .42, 1), c(A, 1, 2, .5, .62, 1), *[dict(l) for l in LIN]], fx=[FL]); dice(g[:1], g[1][1]); dice(g[1:2], g[2][1], 44); dice(g[2:], E(17))
# 27 «No estás esperando / a que alguien / te salve»
g = pal(18, 3, 3, 2); toma(Q[18], g[1][1], '10874', 9, .5, .5, .95); D.plano(g[1][1], g[2][1], [im(rec('foto/2588620.jpg', 16 / 9, .4, .5, .8, 1080, f=orilla), brillo=.7, **zoom(.6, 1.0, 1.05))]); toma(g[2][1], E(18), '10874', 2.6, .5, .5, .95, fx=[BA]); dice(g, E(18))
# 28 barrido continuo por tres láminas: «Te estás convirtiendo / en la persona / que se salva sola»
g = pal(19, 3, 3, 2, 2); d_ = E(19) - Q[19]; p1, p2 = g[1][1] - Q[19], g[2][1] - Q[19]
xs = [[0, .5, 'hold'], [max(.05, p1 - .1), .5, 'ease'], [p1 + .16, -.5, 'hold'], [p2 - .1, -.5, 'ease'], [p2 + .16, -1.5]]
of = lambda o: [[q[0], q[1] + o, *q[2:]] for q in xs]
D.plano(Q[19], E(19), [vid(seg(c_, i_, d_, .5, .5, h_, 'eq=brightness=-.14' if n == 2 else ''), 0, x=of(n)) for n, (c_, i_, h_) in enumerate((('3171', 2.0, .95), ('152648', .5, .9), ('109277', 2.2, .95)))], fx=[FL])
dice(g[:1], g[1][1]); dice(g[1:2], g[2][1]); dice(g[2:], E(19), 44)
# 29 «Nadie va a venir» negro
D.plano(Q[20], E(20), []); g = pal(20, 1, 2, 1)
for (w, t_), x in zip(g, (.26, .5, .74)): D.linea([(w, F, BL)], 34, t_, E(20), x, .5)
# 30 «Por eso tienes que ir TÚ» persona a color, TÚ gigante detrás
g = pal(21, 2, 2, 1, 1); tu = g[3][1]; nx = [x for x in b if x > tu + .9]; FT = nx[0]; L9 = FT - Q[21]; n9 = tu - Q[21]
cam = {'x': [[0, .56, 'out'], [.45, .505, 'lin'], [L9, .495]], 'escala': [[0, 1.2, 'out'], [.45, 1.12, 'lin'], [n9, 1.14, 'out'], [n9 + .2, 1.22, 'lin'], [L9, 1.25]]}
def letra(ch, x):
    q_, w_, h_ = png([(ch, 'bold', BL)], 330, 0); return {'tipo': 'imagen', 'src': q_, 'ancho': w_ / 1080, 'x': x, 'y': .47, 'd0': n9, 'opacidad': [[0, 0, 'lin'], [.08, 1]], 'fx': [{'tipo': 'barrido', 't': 0, 'n': 5, 'px': 220, 'margen': True}]}
D.plano(Q[21], FT, [im(fb, **cam), letra('T', .245), letra('Ú', .77), im(fs, **cam)], fx=[FL]); dice(g[:3], tu, y=.64)
# cierre sobre gris: la frase crece hasta el final
FINAL = FT + 3.2; D.dur = round(FINAL * 24) / 24; D.plano(FT, D.dur, [im(gris(), **zoom(3.2, 1.0, 1.05))], fx=[FL])
t2 = min((x for x in b if x > FT + .7), default=FT + 1); cre = lambda d, a, z: {'escala': [[0, a, 'lin'], [d, z]]}
D.linea([('Nadie va a venir a salvarte.', F, NG)], 36, FT, t2, .5, .5, **cre(1.2, 1.0, 1.06)); D.linea([('Tienes que ir tú.', 'bold', NG)], 54, t2, D.dur, .5, .5, **cre(2.6, .96, 1.16))
# firma: oscura sobre los fondos claros
cl_ = [(c1, c2), (c6, c7), (Q[1], E(1)), (Q[11], E(11)), (pal(14, 2, 1, 2)[1][1], E(14)), (FT, D.dur)]; pr = 0; mk = []
for a, z in cl_: mk += [(pr, a, 0), (a, z, 1)]; pr = z
D.marca([x for x in mk if x[1] > x[0]], .03)
from concurrent.futures import ThreadPoolExecutor
def _r(j): 
    e = subprocess.run(j, capture_output=True, text=True); assert e.returncode == 0, e.stderr[-600:]
list(ThreadPoolExecutor(4).map(_r, {j[-1]: j for j in JOBS}.values()))
# ---------- audio
D.sfx = [('golpe', 0, .3), *[('roce', t, .1) for t in fl], ('golpe', c2, .28), ('golpe', c5, .32), ('aire', c5 + d6 * .5, .18), ('aire', c7 - .1, .16), ('golpe', c8, .5), ('golpe', Q[1] + .35, .3), ('aire', Q[5] - .1, .22), ('golpe', Q[6], .5), ('golpe', Q[7], .3),
         ('aire', m - .1, .16), ('golpe', pal(12, 1, 2, 2, 1, 2)[4][1], .4), ('golpe', pal(13, 2, 1, 1, 2)[3][1], .35), ('aire', Q[16] - .1, .16), ('golpe', Q[17], .3), ('aire', Q[19] + p1 - .1, .2), ('aire', Q[19] + p2 - .1, .2), ('golpe', Q[20], .5), ('golpe', tu, .65), ('golpe', FT, .3)]
pn = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(INI), '-t', str(D.dur + .1), '-i', f'{AQ}/piano_usuario.wav', '-ac', '2', '-ar', '44100', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
tt = np.arange(len(pn)) / 44100; pn *= np.interp(tt, [0, 36, 44, D.dur - 2.2, D.dur - .1], [1, 1, .66, .66, 0])[:, None]      # el piano se dispara al final: se contiene para que se entienda la voz
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', '44100', '-i', '-', f'{AQ}/piano4c.wav'], input=pn.tobytes(), check=True)
hue = [[1.35, 2.5, 1.2]] + [[Q[k] + U[k][1] - U[k][0], Q[k + 1], 1.2] for k in range(len(Q) - 1) if Q[k + 1] - Q[k] - U[k][1] + U[k][0] > .45] + [[FINV, D.dur, 1.35]]
D.guardar('p4c', {'voz': {'file': f'{AQ}/voz4c.wav'}, 'musica': {'file': f'{AQ}/piano4c.wav', 'vol': 1.25, 'duck': .42, 'fade': .02, 'segs': [[0, D.dur, 0]], 'sube': hue}})
print('dur', D.dur, 'frases', [round(x, 2) for x in Q]); json.dump({'frases': Q, 'acordes': b}, open(f'{AQ}/p4c_tiempos.json', 'w'))
