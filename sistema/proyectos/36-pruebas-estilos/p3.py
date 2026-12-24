"""Prueba 3 = estilo del video 3 (ráfaga de cine). Tramo del original: 22.4-32.4 s."""
from est import *
D = Doc(1920, 1080, 10.0, 24); F = 'semi'
P = lambda *w: [(t, a, F, BL) for t, a in w]
A, B = '126557', '126558'
OSC = {'126557': .66, '126558': .8, '65656': .68, '200657r': .85}
def v(c, ini, fx=.5, fy=.5, z0=1.0, z1=1.04, d=1.0, **k): return vid(c, ini, x=fx, y=fy, **{**zoom(d, z0, z1), 'brillo': OSC.get(c, .9), **k})
G = {'tipo': 'golpe', 't': 0, 'n': 5}; DE = {'tipo': 'destello', 't': 0, 'n': 5}; NE = {'tipo': 'negativo', 't': 0, 'n': 1}
# ráfaga del protagonista, 5 planos de 0.2-0.3
D.plano(0, .21, [v(A, 1, .62, .62, 1.7, 1.75, .3)], fx=[NE]); D.plano(.21, .46, [v(B, 1, .62, .56, 1.35, 1.38, .3)])
D.plano(.46, .71, [v(A, 5, .5, .5, 1.0, 1.02, .3)]); D.plano(.71, .92, [v(B, 7, .82, .72, 2.1, 2.15, .3)])
D.plano(.92, 1.46, [v(A, 7, .2, .85, 2.3, 2.38, .55)])
D.crece(P(('Nadie', 0), ('va a venir', .36), ('a salvarte.', .74)), 1.46, 30)
# plano sostenido, destello a gris
D.plano(1.46, 2.25, [v('200657r', 2, .5, .5, 1.12, 1.18, .8)], fx=[DE])
D.crece(P(('Y', 1.5), ('si yo', 1.78), ('tuviera', 2.0)), 2.25, 30)
# tarjeta sobre negro que se inclina y se va
def tarj(c, ini, k, esc=.5, bri=1.0): return {'tipo': 'video', 'src': f'{AQ}/clip/{c}.mp4', 'ancho': esc, 'alto': esc, 'desde': ini, 'brillo': bri, **k}
D.plano(2.25, 2.38, [im(gris()), tarj('200657r', 2.9, {'x': .5, 'y': .5, 'escala': 1.05, 'fx': [{'tipo': 'destello', 't': 0, 'n': 5}]})])
D.plano(2.38, 2.79, [tarj('200657r', 3, {'x': .5, 'y': [[0, .5, 'lin'], [.2, .49, 'in'], [.4, -.35]], 'rot': [[0, 0, 'in'], [.4, 9]], 'escala': [[0, 1.05, 'out'], [.3, .98]]})])
D.crece(P(('que empezar', 2.38)), 2.68, 24, y=.5)
D.plano(2.79, 3.42, [tarj('65656', 2, {'x': [[0, .72, 'out'], [.34, .5]], 'y': [[0, 1.3, 'out'], [.36, .5]], 'rot': [[0, -14, 'out'], [.45, -1.5]], 'escala': [[0, .95, 'lin'], [.6, 1.03]]}, .52, .6)])
D.crece(P(('de cero', 2.9), ('hoy,', 3.0)), 3.42, 24)
# destello a pantalla completa, palabra más grande
D.plano(3.42, 3.75, [v('65656', 2.6, .5, .5, 1.02, 1.05, .4)], fx=[DE]); D.plano(3.75, 4.08, [v('65656', 3.0, .47, .62, 1.7, 1.78, .4)])
D.crece(P(('haría', 3.42), ('esto.', 3.66)), 4.08, 38)
D.plano(4.08, 4.2, [])
D.plano(4.2, 5.06, [v('36510', 1, z1=1.05)]); D.plano(5.06, 5.62, [v('6387', 2, z0=1.2, z1=1.25, d=.6, brillo=.72)])
D.crece(P(('La mayoría', 4.22), ('hace', 4.66), ('lo mismo.', 5.06)), 5.62, 30)
# barrido de cámara a planos de detalle; palabra gigante
D.plano(5.62, 6.12, [v('224421', 1, z0=1.1, z1=1.13, d=.5)], fx=[{'tipo': 'barrido', 't': 0, 'n': 6, 'px': 260}])
D.crece(P(('Espera el', 5.67)), 6.1, 30); D.plano(6.12, 6.56, [v('224421', 2, .75, .4, 1.9, 1.98, .5)])
D.crece(P(('lunes', 6.12)), 6.56, 78, sombra=.35, entra=.13)
D.plano(6.56, 7.04, [v('202987', 1, z0=1.05, d=.5)]); D.plano(7.04, 7.62, [v('10822', 3, z0=1.1, z1=1.15, d=.6)], fx=[{'tipo': 'barrido', 't': 0, 'n': 5, 'px': 200}])
D.crece(P(('Espera', 6.59), ('las ganas.', 6.93)), 7.62, 30)
D.plano(7.62, 8.75, []); D.crece(P(('Espera', 7.66), ('la', 7.94), ('motivación.', 8.04)), 8.75, 30, sombra=None)
# blanco con foto que sube, y corte al protagonista
D.plano(8.75, 9.22, [im(gris()), tarj('126558', 4, {'x': .5, 'y': [[0, 1.3, 'out'], [.4, .56]], 'escala': 1.0, 'sombra': {'blur': 22, 'opacidad': .4, 'dy': 10}}, .3)])
D.crece([('Y nunca', 8.8, F, NG)], 9.22, 30, y=.28, sombra=None)
D.plano(9.22, 9.5, [v(B, 5, .62, .56, 1.3, 1.34, .3)], fx=[DE]); D.plano(9.5, 10, [v(A, 9, .25, .8, 2.0, 2.06, .5)])
D.crece(P(('llega.', 9.22)), 10, 78, sombra=.35, y=.72)
D.marca([(0, 2.25, 0), (2.25, 2.38, 1), (2.38, 8.75, 0), (8.75, 9.22, 1), (9.22, 10, 0)], .03)
D.sfx = [('golpe', 0, .5), *[('roce', t, .35) for t in (.21, .46, .71, .92)], ('brillo', 1.42, .3), ('aire', 2.2, .5), ('aire', 2.72, .5), ('golpe', 3.42, .55), ('roce', 3.75, .4), ('golpe', 4.2, .4), ('roce', 5.06, .35), ('aire', 5.5, .5), ('golpe', 6.12, .5),
         ('roce', 6.56, .35), ('aire', 6.95, .45), ('golpe', 7.62, .5), ('aire', 8.68, .45), ('golpe', 9.22, .6), ('roce', 9.5, .35)]
D.guardar('p3', {'voz': {'file': f'{AQ}/voz10.wav'}, 'musica': {'file': f'{AQ}/musica/spheres.mp3', 'vol': .20, 'duck': .45, 'fade': .03, 'segs': [[0, 7.62, 41.3], [8.75, 10, 50.05]]}})
