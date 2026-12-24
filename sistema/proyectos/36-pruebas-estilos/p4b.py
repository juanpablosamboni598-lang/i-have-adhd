"""Prueba 4 con el piano del usuario: cortes y frases sobre los acordes. Prueba 4 = estilo del video 4 (foto de grupo en cuadrícula, gris, negro y B/N selectivo). Tramo del original: 0-10 s."""
from est import *
D = Doc(1920, 1080, 13.2, 24); F = 'semi'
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
INI = 15.33; N = [(t - INI, f) for t, f in json.load(open(f'{AQ}/piano_notas.json')) if INI <= t < INI + 13.2]
b = [round(t * 24) / 24 for t, f in N if f > .74]; print('acordes', [round(x, 2) for x in b])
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
L8 = 13.2 - c7; n1, n2 = T(8.92) - c7, c8 - c7
cam = {'x': [[0, .44, 'out'], [.5, .495, 'lin'], [L8, .505]], 'escala': [[0, 1.16, 'out'], [.5, 1.1, 'lin'], [n2, 1.12, 'out'], [n2 + .22, 1.17, 'lin'], [L8, 1.2]]}
def giga(t, x, d0):
    g, gw, gh = png([(t, 'bold', BL)], 124, -.045)
    return {'tipo': 'imagen', 'src': g, 'ancho': gw / 1080, 'x': [[0, x - .006, 'lin'], [2, x]], 'y': .4, 'd0': d0, 'opacidad': [[0, 0, 'lin'], [.12, 1]], 'fx': [{'tipo': 'barrido', 't': 0, 'n': 6, 'px': 200, 'margen': True}]}
D.plano(c7, 13.2, [im(fb, **cam), giga('NUNCA', .235, n1), giga('LLEGA', .765, n2), im(fs, **cam), {'tipo': 'color', 'rgb': [0, 0, 0], 'd0': L8 - .5, 'opacidad': [[0, 0, 'lin'], [.42, 1]]}])
D.crece(P(('Espera', T(7.66)), ('la', T(7.94)), ('motivación.', T(8.04))), T(8.8) - .08, 34, y=.62); D.linea([('Y', F, BL)], 34, T(8.8), 12.7, .5, .11, sombra=.6)
D.marca([(0, c1, 0), (c1, c2, 1), (c2, c6, 0), (c6, c7, 1), (c7, 12.7, 0)], .03)
# efectos: pocos y bajos, el piano manda
D.sfx = [('golpe', 0, .3), *[('roce', t, .1) for t in fl], ('golpe', c2, .28), ('golpe', c5, .32), ('aire', c5 + d6 * .5, .18), ('aire', c7 - .1, .16), ('golpe', c8, .5)]
D.guardar('p4b', {'voz': {'file': f'{AQ}/voz4b.wav'}, 'musica': {'file': f'{AQ}/piano_usuario.wav', 'vol': 1.25, 'duck': .42, 'fade': .02, 'segs': [[0, 13.2, INI]], 'sube': [[1.35, 2.5, 1.2], [11.75, 13.2, 1.3]]}})
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{AQ}/p4b.wav', '-af', 'afade=t=out:st=12.5:d=0.7', f'{AQ}/q.wav'], check=True); os.replace(f'{AQ}/q.wav', f'{AQ}/p4b.wav')
print('cortes', [round(x, 2) for x in (c1, c2, c3, c4, c5, c6, c7, c8)], 'voz', [round(x, 2) for x in PON])
