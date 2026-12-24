"""Prueba 4 = estilo del video 4 (foto de grupo en cuadrícula, gris, negro y B/N selectivo). Tramo del original: 0-10 s."""
from est import *
D = Doc(1920, 1080, 10.0, 24); F = 'semi'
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
# 1. foto en cuadrícula, celdas que se queman, tres palabras repartidas
D.plano(0, 1.42, [im(A), c(A, 0, 1, .38, .5, 1), c(A, 2, 2, .6, .72, 1), c(A, 2, 0, .8, .92, 1), c(A, 1, 0, 1.05, 1.15, 1), *[dict(l) for l in LIN]], fx=[DE])
for t, a, x in (('Nadie', 0, .17), ('va a venir', .36, .5), ('a salvarte', .74, .83)): D.linea([(t, F, BL)], 34, a, 1.42, x, .5, sombra=.6)
# 2. tarjeta con marco sobre gris, palabras a los lados
D.plano(1.42, 2.38, [im(gris()), {'tipo': 'imagen', 'src': A, 'ancho': .44, 'borde': 9, 'x': .5, 'y': .5, 'escala': [[0, 1.12, 'out'], [.25, 1.0, 'lin'], [1, .93]], 'sombra': {'blur': 10, 'opacidad': .4, 'dy': 3, 'dx': 2}, 'fx': [DE]}])
D.linea([('Y si yo', F, NG)], 34, 1.5, 2.38, .15, .5); D.linea([('tuviera que', F, NG)], 34, 2.0, 2.38, .86, .5)
# 3. negro, tres palabras repartidas
D.plano(2.38, 3.4, [])
for t, a, x in (('empezar', 2.38, .19), ('de cero', 2.6, .5), ('hoy', 2.96, .81)): D.linea([(t, F, BL)], 31, a, 3.4, x, .5)
# 4. vuelve del negro, más cerca
D.plano(3.4, 4.2, [im(A2, x=[[0, .505, 'lin'], [.8, .495]], opacidad=[[0, 0, 'lin'], [.2, 1]], **zoom(.8, 1.03, 1.05))])
D.crece(P(('haría', 3.44), ('esto.', 3.66)), 4.2, 34)
# 5. la segunda foto entra celda a celda
or_ = [(2, 0, .30), (2, 1, .45), (2, 2, .52), (1, 2, .62), (0, 2, .72), (0, 1, .82), (0, 0, .92), (1, 0, .98), (1, 1, 1.12)]
cs = []
for i, j, d in or_: cs += [c(B, i, j, d, 1.5)] + ([c(B, i, j, d, d + .09, 1)] if (i, j) in ((2, 1), (0, 2), (0, 1), (1, 1)) else [])
D.plano(4.2, 5.64, [im(A), *cs, *[dict(l) for l in LIN]])
D.crece(P(('La mayoría', 4.22), ('hace', 4.66), ('lo mismo.', 5.08)), 5.64, 34)
# 6. destello y zoom; barrido de media pantalla; negativo
B2 = rec('foto/1000618.jpg', 16 / 9, .5, .45, .62, 1080, f=orilla)
D.plano(5.64, 6.54, [im(B2, **zoom(.9, 1.0, 1.05)), {'tipo': 'imagen', 'src': rec('foto/4703925.jpg', 8 / 9, .72, .45, .75, 1080, f=orilla), 'ancho': .5, 'alto': 1.0, 'y': .5, 'x': [[0, -.25, 'out'], [.22, .25]], 'd0': .5,
      'fx': [{'tipo': 'barrido', 't': 0, 'n': 5, 'px': 160}]}], fx=[DE, {'tipo': 'negativo', 't': .82, 'n': 2}])
D.crece(P(('Espera', 5.67), ('el lunes.', 6.03)), 6.54, 34)
# 7. gris con texto solo
D.plano(6.54, 7.62, [im(gris(), **zoom(1.1, 1.0, 1.06))]); D.crece([('Espera', 6.59, F, NG), ('las ganas.', 6.93, F, NG)], 7.62, 32, sombra=None)
# 8. B/N con una persona a color, la cámara se desliza; palabra gigante detrás
sil = silueta('foto/1000618.jpg', 'obr'); s2 = f'{TMP}/s_obr2.png'
if not os.path.exists(s2):
    a = np.asarray(Image.open(sil)).copy(); w = a.shape[1]; a[:, :int(w * .3), 3] = 0; a[:int(a.shape[0] * .47), :int(w * .36), 3] = 0; Image.fromarray(a).save(s2)
def bn(m): 
    from PIL import ImageOps, ImageEnhance; return orilla(ImageEnhance.Brightness(ImageOps.grayscale(m).convert('RGB')).enhance(1.12))
def vivo(m):
    from PIL import ImageEnhance; al = m.getchannel('A'); q = ImageEnhance.Brightness(ImageEnhance.Color(m.convert('RGB')).enhance(1.35)).enhance(1.35); q.putalpha(al); return q
fb = rec('foto/1000618.jpg', 16 / 9, .5, .28, .75, 1080, f=bn); fs = rec(s2, 16 / 9, .5, .28, .75, 1080, 'png', f=vivo)
cam = {'x': [[0, .44, 'out'], [.5, .495, 'lin'], [2.4, .505]], 'escala': [[0, 1.16, 'out'], [.5, 1.1, 'lin'], [2.4, 1.13]]}
def giga(t, x, d0):
    g, gw, gh = png([(t, 'bold', BL)], 124, -.045)
    return {'tipo': 'imagen', 'src': g, 'ancho': gw / 1080, 'x': [[0, x - .008, 'lin'], [1, x]], 'y': .4, 'd0': d0, 'opacidad': [[0, 0, 'lin'], [.12, 1]], 'fx': [{'tipo': 'barrido', 't': 0, 'n': 6, 'px': 200, 'margen': True}]}
D.plano(7.62, 10, [im(fb, **cam), giga('NUNCA', .235, 1.28), giga('LLEGA', .765, 1.6), im(fs, **cam)])
D.crece(P(('Espera', 7.66), ('la', 7.94), ('motivación.', 8.04)), 8.76, 34, y=.62); D.linea([('Y', F, BL)], 34, 8.8, 10, .5, .11, sombra=.6)
D.marca([(0, 1.42, 0), (1.42, 2.38, 1), (2.38, 6.54, 0), (6.54, 7.62, 1), (7.62, 10, 0)], .03)
D.sfx = [('golpe', 0, .55), ('brillo', .02, .3), *[('roce', t, .3) for t in (.38, .6, .8, 1.05)], ('aire', 1.32, .5), ('golpe', 2.38, .5), ('aire', 3.3, .35), *[('roce', 4.2 + d, .3) for _, _, d in or_[::2]], ('golpe', 5.64, .55), ('brillo', 5.64, .3), ('aire', 6.05, .5),
         ('roce', 6.46, .4), ('golpe', 6.54, .4), ('aire', 7.52, .5), ('golpe', 8.9, .5), ('golpe', 9.22, .65)]
D.guardar('p4', {'voz': {'file': f'{AQ}/voz10.wav'}, 'musica': {'file': f'{AQ}/musica/whisper.mp3', 'vol': .26, 'duck': .45, 'fade': .03, 'segs': [[0, 10, 11.7]]}})
