#!/usr/bin/env python3
"""Off-White / Virgil Abloh en formato A (documental rápido). Guía: sistema/referencias/GUIA_DOCUMENTAL.md.
  python3 build.py && python3 $MOTOR/mezcla.py audio.json audio.wav && python3 $MOTOR/render.py timeline.json -o out.mp4
"""
from doc import *
WO = json.load(open(f'{HERE}/words.json')); T = lambda i: WO[i][1] if i else 0.0
DUR = 71.6; M = Montaje(); GR = (225, 222, 226)
DEST = lambda t=0: {'tipo': 'destello', 't': t}
NEG = lambda t=0: {'tipo': 'negativo', 't': t}
GOL = lambda t=0: {'tipo': 'golpe', 't': t}
BAR = lambda t=0, **k: {'tipo': 'barrido', 't': t, 'n': 5, 'px': 420, **k}
c30 = lambda t: round(t * 30) / 30                               # cortes en cuadro exacto
_cola = []
def p(t, f, **k): _cola.append((c30(t), f, k))                   # f(d) → capas; dura hasta el plano siguiente
def cerrar():
    for (t, f, k), sig in zip(_cola, [c[0] for c in _cola[1:]] + [DUR]): M.plano(t, sig, f(sig - t), **k)

def camisa(d, d_pyrex=None, d_23=None, m='in', dest=False):
    """Recreación propia: tela a cuadros con la estampación encima (no es foto de la prenda original)."""
    c = [foto('tela', d, m, 0.5, 0.5, 0.75, brillo=0.8)]
    if d_pyrex is not None: c += letras('PYREX', 200, d_pyrex, 0.05, CX, 0.40, [250, 250, 248])
    if d_23 is not None: c += [texto('23', 560, y=0.555, rgb=[250, 250, 248], fuente='black', d0=d_23, escala=[[0, 1.25, 'out'], [0.16, 1.0]])]
    return c

# ================= GANCHO =================
p(0, lambda d: [foto('cuadros', d, 'in+', 0.5, 0.62, 0.72)])
p(T(3), lambda d: [foto('billetes', d, 'der')], fx=[DEST()])
p(T(4) + .12, lambda d: [foto('etiqueta', d, 'in', 0.35, 0.5, 0.9)])
p(T(5), lambda d: [foto('va1', d, 'in+', 0.49, 0.27, 0.42)])
p(T(7), lambda d: camisa(d, 0.05, None))
p(T(9), lambda d: camisa(d, -1, 0.0, 'in+'))
p(T(11) - .2, lambda d: [video('perchas2', d)])
p(T(13), lambda d: [video('dolar2', d, 'in+')], fx=[DEST(T(14) - c30(T(13)))])
p(T(14) + .75, lambda d: [video('dolar', d, 'out')])
p(T(15), lambda d: [color((0, 0, 0))])
p(T(18), lambda d: [foto('va2', d, 'in', 0.50, 0.30, 0.62)], fx=[GOL(0.35)])
p(T(20), lambda d: [video('perchas', d, 'der', brillo=0.68)])
p(T(22), lambda d: [foto('pasarela2', d, 'in')])
p(T(24), lambda d: [foto('lv1', d, 'in+')], fx=[DEST()])
# ================= INICIO =================
p(T(26) - .1, lambda d: [fondo_gris(d)], claro=True)
p(T(29), lambda d: [video('chicago', d, 'in')])
p(T(30), lambda d: bn_selectivo('va3', d, 'in', 0.47, 0.58, 0.50,
    medio=[texto('VIRGIL', 210, y=0.185, fuente='black', d0=0.0), texto('ABLOH', 210, y=0.285, fuente='black', d0=0.25)]))
p(T(32) + .1, lambda d: [foto('plano', d, 'izq')])
p(T(33), lambda d: [foto('acero', d, 'in+')])
p(T(34), lambda d: [video('obra', d)])
p(T(35) + .1, lambda d: [foto('compas', d, 'in')])
p(T(37), lambda d: [foto('iit2', d, 'der', 0.45)])
p(T(37) + .55, lambda d: [foto('iit1', d, 'in', brillo=0.8)])
p(T(38) - .08, lambda d: [color((0, 0, 0))])
p(T(41), lambda d: [video('cose2', d)])
p(T(44), lambda d: [video('fabrica', d)])
p(T(46), lambda d: [video('cose', d, 'in+')])
p(T(49), lambda d: [tarjeta('costura', d, ancho=0.6, alto=0.3)], claro=False)
p(T(53), lambda d: [video('roma', d, 'in')], fx=[DEST()])
p(T(54), lambda d: [video('copia', d, 'in')])
p(T(56), lambda d: [foto('cafe', d, 'in+')])
p(T(58), lambda d: [fondo_gris(d)], claro=True)
p(T(59), lambda d: [video('roma2', d, 'der')])
p(T(61), lambda d: [foto('va2', d, 'in', 0.52, 0.40, 0.75)])
p(T(63), lambda d: [foto('kw1', d, bn=True, brillo=0.35, blur=26), tarjeta('kw1', d, ancho=0.62, alto=0.44, fy=0.35, h=0.7)], fx=[GOL()])
# ================= PYREX =================
p(T(65), lambda d: [color((0, 0, 0))])
p(T(68), lambda d: [video('dolar3', d)])
p(T(69), lambda d: [foto('camisas', d, 'izq')])
p(T(71), lambda d: [foto('cuadros3', d, 'in', 0.52, 0.80, 0.40, bn=True, brillo=0.85)])
p(T(73), lambda d: [video('almacen', d, 'in')])
p(T(75), lambda d: [video('perchas', d, 'izq', desde=2.0, brillo=0.68)])
p(T(77), lambda d: [foto('tela2', d, 'in+', brillo=0.75)])
p(T(78), lambda d: [foto('rodillo', d, 'in')])
p(T(80), lambda d: camisa(d, 0.0), fx=[DEST()])
p(T(82), lambda d: camisa(d, -1, 0.08, 'in+'))
p(T(84), lambda d: [foto('aro', d, 'in')])
p(T(85), lambda d: [foto('aro', d, 'in+', 0.45, 0.4, 0.55, bn=True, brillo=0.7)], fx=[NEG()])
p(T(87), lambda d: [foto('periodico', d, 'der')])
p(T(88), lambda d: [video('imprenta', d)])
p(T(90) - .05, lambda d: [color((255, 255, 255)),
    marcador(0.10, 0.4755, 660, 74, T(92) - T(90), 0.45),
    texto('“an astonishing', 78, x=CX, y=0.432, rgb=TINTA, fuente='serif_r'), texto('markup of about', 78, x=CX, y=0.475, rgb=TINTA, fuente='serif_r'),
    texto('700%”', 78, x=CX, y=0.516, rgb=TINTA, fuente='serif_r'), texto('Jian Deleon, 2013', 30, x=CX, y=0.562, rgb=[110, 110, 110], fuente='medium')], claro=True)
def barras(d):
    b = T(95) - c30(T(94)); base = 0.70
    return [color((6, 7, 10)), color([90, 94, 104], w=0.17, h=0.0306, x=0.30, y=base, ancla=[0.5, 1]),
            color(AZUL, w=0.17, h=0.42, x=0.62, y=base, ancla=[0.5, 1], ey=[[0, 0.073, 'out'], [0.45, 1.0]], d0=b),
            texto('$40', 54, x=0.30, y=base + 0.028), texto('$550', 54, x=0.62, y=base + 0.028, d0=b)]
p(T(94), barras, fx=[DEST(T(95) - c30(T(94)))])
p(T(98) - .1, lambda d: [foto('va1', d, 'in+', 0.49, 0.235, 0.17, bn=True, brillo=0.75)])
p(T(100) + .62, lambda d: [color((0, 0, 0))])
# ================= OFF-WHITE =================
p(T(101), lambda d: [video('noche', d)])
p(T(103), lambda d: [video('tienda', d, 'izq', bn=True)])
p(T(104), lambda d: [*camisa(d, -1), color([235, 30, 30], w=0.62, h=0.012, x=0.15, y=0.40, ancla=[0, 0.5], ex=[[0, 0.001, 'out'], [0.22, 1.0]], d0=0.12)], fx=[NEG()])
p(T(107) - .1, lambda d: [fondo_gris(d)], claro=True)
def rayas(d, rgb=(12, 12, 12), txt=()):
    c = [color((244, 243, 240))]
    for i in range(-3, 9): c.append(color(rgb, w=2.6, h=0.055, x=[[0, 0.42, 'lin'], [d, 0.58]], y=-0.1 + i * 0.16, rot=-38))
    return c + list(txt)
p(T(110) - .03, lambda d: [foto('cebra2', d, 'in+', brillo=0.62), *letras('OFF-WHITE', 132, 0.0, 0.035, CX, 0.50, BL, sombra=SOMBRA)], fx=[DEST()])
G0 = T(111) + .75                                                # hueco sin voz: la música sube
for k, (dt, f, fx) in enumerate([
        (0.00, lambda d: [foto('cebra', d, 'in+')], [BAR()]), (0.36, lambda d: [foto('cinta', d, 'izq', 0.5)], []),
        (0.66, lambda d: rayas(d), []), (0.94, lambda d: [foto('pasarela4', d, 'in', 0.47)], [BAR()]),
        (1.24, lambda d: [foto('va1', d, 'in+', 0.47, 0.60, 0.40)], []), (1.52, lambda d: [video('cruce', d, 'in+')], []),
        (1.80, lambda d: [foto('va3', d, 'in', 0.49, 0.68, 0.30)], [BAR()]), (2.08, lambda d: [foto('pasarela3', d, 'in')], [])]):
    p(G0 + dt, f, fx=fx)
p(T(112), lambda d: [color((250, 250, 250)), texto('“', 440, x=0.23, y=0.40, rgb=TINTA, fuente='black', escala=[[0, 0.7, 'out'], [0.2, 1.0]]),
    texto('”', 440, x=0.70, y=0.62, rgb=TINTA, fuente='black', d0=0.12, escala=[[0, 0.7, 'out'], [0.2, 1.0]])], claro=True)
p(T(113), lambda d: rayas(d, txt=[color((0, 0, 0), opacidad=0.5)]))
p(T(114), lambda d: [foto('cebra2', d, 'in+', brillo=0.62)])
p(T(114) + .5, lambda d: [foto('paso', d, 'izq', brillo=0.75)])
p(T(115), lambda d: [foto('cinta', d, 'in+', 0.4, 0.6, 0.8)])
p(T(117), lambda d: [foto('obrero', d, 'in', 0.45)])
p(T(118), lambda d: [video('calle', d, brillo=0.72)])
p(T(121), lambda d: [video('calle2', d, 'in+', brillo=0.75)])
p(T(123) + .25, lambda d: [video('pies', d, brillo=0.75)])
p(T(124), lambda d: [foto('escenario', d, 'in')])
p(T(126), lambda d: [foto('pasarela', d, 'der', 0.35, brillo=0.75)])
p(T(127) + .2, lambda d: [foto('pasarela2', d, 'in+', 0.5, 0.4, 0.7)])
p(T(129), lambda d: [video('paris2', d, 'in')], fx=[DEST()])
# ================= NIKE =================
p(T(130), lambda d: [fondo_gris(d)], claro=True)
p(T(131) + .05, lambda d: [foto('nike', d, 'in+', 0.62)])
def pila(d):
    a = T(134) - c30(T(133)); c = [fondo_gris(d)]
    for i, (n, x, y, fx_, fy, h) in enumerate([('nike', .32, .27, .62, .6, .8), ('zapato', .62, .34, 0, 0, 0), ('va3', .33, .66, .49, .70, .24), ('nike', .62, .72, .7, .5, .5)]):
        if n == 'zapato': c.append(L('video', 0, 1, src=f'{CL}/zapato.mp4', ancho=0.40, alto=0.17, borde=5, x=x, y=y, d0=i * 0.12, escala=[[0, 0.85, 'out'], [0.2, 1], [1, 1.03]], sombra={'blur': 22, 'opacidad': .4, 'dy': 10}))
        else: c.append(tarjeta(n, d, x, y, 0.40, 0.17, fx_, fy, h, d0=i * 0.12))
    return c
p(T(133), pila, claro=True)
p(T(136), lambda d: bn_selectivo('va3', d, 'in', 0.52, 0.60, 0.62))
p(T(138) + .1, lambda d: [video('zapato', d, 'in+')])
p(T(141), lambda d: [foto('va3', d, 'in+', 0.49, 0.70, 0.26)])
# ================= GIRO =================
p(T(142), lambda d: [color((0, 0, 0))])
p(T(145), lambda d: [video('tel', d, 'in')])
p(T(147) - .05, lambda d: [foto('telefono', d, 'in+', 0.42, 0.45, 0.8)], fx=[GOL()])
p(T(147) + .42, lambda d: [color((0, 0, 0))])
p(T(148), lambda d: [foto('lv2', d, 'in+')], fx=[DEST()])
p(T(149) + .05, lambda d: [foto('lv5', d, 'in', 0.5, 0.62, 0.72)])
p(T(150) + .3, lambda d: [foto('maletas', d, 'der')])
p(T(151) - .05, lambda d: [fondo_gris(d)], claro=True)
p(T(155), lambda d: [foto('manos', d, 'in')])
p(T(156), lambda d: [color((0, 0, 0))])
p(T(158) - .1, lambda d: [foto('lv1', d, 'out', 0.5, 0.45, 0.7, bn=True)], fx=[NEG()])
p(T(162), lambda d: [video('copia', d, 'in+', desde=1.5, bn=True)])
p(T(164), lambda d: [foto('cafe', d, 'out', bn=True)])
p(T(165), lambda d: [video('roma', d, 'in+', desde=1.5, bn=True)])
p(T(167) - .05, lambda d: [foto('va2', d, 'in', 0.52, 0.33, 0.5)])
p(T(169), lambda d: bn_selectivo('va2', d, 'in', 0.52, 0.45, 0.85))
p(T(171), lambda d: [foto('va1', d, 'in+', 0.49, 0.30, 0.5)], fx=[DEST()])
p(T(173), lambda d: [foto('pasarela', d, 'izq', 0.6)])
p(T(175), lambda d: [color((0, 0, 0))])
p(T(177), lambda d: [foto('lv4', d, 'in', brillo=0.8)])
p(T(179) + .1, lambda d: [foto('lv5', d, 'in+', 0.56, 0.52, 0.75)])
# ================= FINAL =================
p(T(181) - .1, lambda d: [video('vela', d)])
p(T(184) - .15, lambda d: [foto('va1', d, 'in', 0.49, 0.33, 0.58, bn=True, brillo=0.8)])
p(T(187) - .05, lambda d: [fondo_gris(d)], claro=True)
p(T(189), lambda d: [foto('cuadros', d, 'in', 0.5, 0.62, 0.72)])
p(T(193), lambda d: camisa(d, -1, -1, 'in+'), fx=[DEST()])
p(T(196) - .1, lambda d: [fondo_gris(d)], claro=True)
cerrar()

# ================= SUBTÍTULOS =================
def s(ws, fin, **k): M.subt([(w, T(t) if isinstance(t, int) else t, e) for w, t, e in ws], fin, **k)
s([('Esta', 0, ''), ('camisa', 0.0, ''), ('costaba', 2, 'i')], T(3) - .03)
s([('$40', 3, 'g')], T(5) - .1)
s([('Él', 5, ''), ('le', 6, ''), ('imprimió', 7, 'i')], T(8), y=0.72)
s([('una', 8, ''), ('palabra', 9, '')], T(10) + .1, y=0.70)
s([('y', 10, 'i'), ('la', 11, ''), ('vendió', 12, ''), ('en', 13, 'i')], T(14) - .02)
s([('$550', 14, 'ag')], T(15) - .25)
for w, i, x, e in (('Seis', 15, .20, 'a'), ('años', 16, .45, 'a'), ('después', 17, .71, '')): s([(w, i, e)], T(18), x=x)
s([('dirigía', 18, 'i'), ('la', 19, ''), ('ropa', 20, ''), ('de', 21, 'i'), ('hombre', 22, '')], T(23) + .1, y=0.62)
s([('LOUIS', 24, 'g')], T(26) - .15, y=0.46); s([('VUITTON', 25, 'g')], T(26) - .15, y=0.53)
s([('Todo', 26, ''), ('empieza', 27, ''), ('en', 28, 'i')], T(29) - .02, oscuro=True)
s([('Illinois', 29, 'g')], T(30) - .08)
s([('estudia', 32, 'i'), ('ingeniería', 33, ''), ('civil', 34, '')], T(35))
s([('y', 35, 'i'), ('luego', 36, 'i'), ('arquitectura', 37, '')], T(38) - .15)
s([('De', 38, ''), ('moda,', 39, '')], T(40) - .05); s([('nada', 40, 'g')], T(41) - .08)
s([('Lo', 41, ''), ('poco', 42, ''), ('que', 43, 'i'), ('sabe', 44, ''), ('de', 45, 'i'), ('coser', 46, '')], T(47))
s([('se', 47, 'i'), ('lo', 48, 'i'), ('enseñó', 49, ''), ('su', 50, 'i'), ('mamá', 51, '')], T(52) - .05, y=0.70)
s([('En', 52, 'i')], T(53) - .02); s([('2009', 53, 'ag')], T(54) - .05)
s([('entra', 54, ''), ('de', 55, 'i'), ('pasante', 56, ''), ('en', 57, 'i')], T(58) - .02)
s([('Fendi', 58, 'g')], T(59) - .08, oscuro=True)
s([('en', 59, 'i'), ('Roma', 60, '')], T(61) - .05)
s([('junto', 61, ''), ('a', 62, 'i'), ('Kanye', 63, ''), ('West', 64, '')], T(65) - .05, y=0.74)
s([('Tres', 65, 'a'), ('años', 66, 'a'), ('después', 67, '')], T(68) - .02)
s([('compra', 68, 'i'), ('camisas', 69, ''), ('de', 70, 'i')], T(71) - .02)
s([('Ralph', 71, ''), ('Lauren', 72, '')], T(73) - .02)
s([('que', 73, 'i'), ('nadie', 74, ''), ('se', 75, 'i'), ('había', 76, 'i'), ('llevado', 77, '')], T(78) - .1)
s([('Les', 78, 'i'), ('imprime', 79, '')], T(80) - .02)
s([('y', 81, 'i'), ('un', 82, 'i')], T(83), y=0.70)
s([('por', 84, 'i'), ('Michael', 85, ''), ('Jordan', 86, '')], T(87) - .05)
s([('La', 87, ''), ('prensa', 88, ''), ('hace', 89, 'i')], T(90) - .06)
s([('la', 90, 'i'), ('cuenta', 91, '')], T(92) - .05, y=0.68, oscuro=True)
s([('un', 92, 'i'), ('sobreprecio', 93, ''), ('del', 94, 'i')], T(94) + .02, y=0.68, oscuro=True) if False else s([('un', 92, 'i'), ('sobreprecio', 93, '')], T(94) - .02, y=0.68, oscuro=True)
s([('700 %', 95, 'ag')], T(98) - .15, y=0.20)
s([('¿Eso', 98, ''), ('es', 99, ''), ('diseñar?', 100, 'i')], T(101) - .45, y=0.29)
s([('Al', 101, 'i'), ('año', 102, ''), ('siguiente', 103, '')], T(104) - .03)
s([('cierra', 104, ''), ('la', 105, 'i'), ('marca', 106, '')], T(107) - .12, y=0.52)
s([('y', 107, 'i'), ('funda', 108, ''), ('otra', 109, 'i')], T(110) - .06, oscuro=True)
s([('comillas', 112, '')], T(113) - .03, oscuro=True, y=0.51)
s([('rayas', 113, 'g')], T(114) - .02, y=0.46); s([('diagonales', 114, 'g')], T(115) - .15, y=0.50)
s([('cinta', 115, ''), ('de', 116, 'i'), ('obra', 117, '')], T(118) - .05)
s([('Lo', 118, ''), ('que', 119, 'i'), ('veías', 120, ''), ('en', 121, 'i'), ('la', 122, 'i'), ('calle', 123, '')], T(124) - .05)
s([('ahora', 124, 'i'), ('en', 125, 'i'), ('una', 126, 'i'), ('pasarela', 127, '')], T(128))
s([('París', 129, 'g')], T(130) - .08)
s([('Luego', 130, 'i')], T(131) + .03, oscuro=True); s([('Nike', 131, 'g')], T(132) + .1)
s([('le', 132, 'i'), ('entrega', 133, '')], T(134) - .02, oscuro=False) if False else s([('le', 132, 'i')], T(133), )
s([('entrega', 133, 'i')], T(134) - .02, oscuro=True); s([('10', 134, 'ag')], T(136) - .03, oscuro=True)
s([('de', 135, 'i')], T(136) - .03, y=0.56, oscuro=True)
s([('sus', 136, 'i'), ('zapatillas', 137, '')], T(138), y=0.70)
s([('para', 138, 'i'), ('que', 139, 'i'), ('las', 140, 'i'), ('rediseñe', 141, '')], T(142) - .05, y=0.70)
s([('Y', 142, 'i'), ('en', 143, 'i')], T(144) - .02); s([('2018', 144, 'ag')], T(145) - .05)
s([('suena', 145, ''), ('el', 146, 'i'), ('teléfono', 147, '')], T(147) + .4, y=0.68)
s([('Es', 148, '')], T(149) - .02); s([('LOUIS', 149, 'g')], T(151) - .12, y=0.655); s([('VUITTON', 150, 'g')], T(151) - .12, y=0.725)
s([('¿Y', 151, ''), ('sabes', 152, ''), ('quién', 153, 'i')], T(154), oscuro=True)
s([('lo', 154, 'i')], T(155) - .02, oscuro=True); s([('contrata?', 155, '')], T(156) - .04)
s([('Michael', 156, 'g')], T(158) - .14, y=0.46); s([('Burke', 157, 'ag')], T(158) - .14, y=0.53)
s([('El', 158, ''), ('mismo', 159, ''), ('que', 160, 'i'), ('lo', 161, 'i'), ('tuvo', 162, '')], T(163))
s([('de', 163, 'i'), ('pasante', 164, ''), ('en', 165, 'i'), ('Fendi', 166, '')], T(167) - .1)
s([('Virgil', 167, ''), ('fue', 168, 'i')], T(169) - .02, y=0.66)
s([('el', 169, 'i'), ('primer', 170, ''), ('director', 171, ''), ('negro', 172, '')], T(173) - .02, y=0.66)
s([('de', 173, 'i'), ('la', 174, 'i'), ('ropa', 175, ''), ('de', 176, 'i'), ('hombre', 177, '')], T(178))
s([('de', 178, 'i'), ('esa', 179, 'i'), ('casa', 180, '')], T(181) - .12, y=0.70)
s([('Murió', 181, ''), ('en', 182, 'i'), ('2021', 183, 'a')], T(184) - .2)
s([('con', 184, 'i'), ('41', 185, 'a'), ('años', 186, '')], T(187) - .1, y=0.70)
s([('Y', 187, 'i'), ('todo', 188, ''), ('salió', 189, '')], T(189) + .0 if False else T(189) - .02, oscuro=True) if False else s([('Y', 187, 'i'), ('todo', 188, '')], T(189) - .02, oscuro=True)
s([('salió', 189, 'i'), ('de', 190, 'i'), ('una', 191, 'i'), ('camisa', 192, '')], T(193))
s([('de', 193, 'i'), ('$40', 194, 'a')], T(196) - .15, y=0.715)
s([('¿Qué', 196, 'g')], DUR, y=0.41, oscuro=True); s([('marca', 197, 'g')], DUR, y=0.47, oscuro=True)
s([('te', 198, 'g'), ('cuento', 199, 'g')], DUR, y=0.53, oscuro=True); s([('después?', 200, 'ag')], DUR, y=0.59, oscuro=True)

# ================= AUDIO =================
SX = f'{HERE}/sfx'
sfx = []
for tipo, t in M.fx:
    if tipo == 'destello': sfx += [[f'{SX}/golpe.wav', t, 0.40]]
    elif tipo == 'negativo': sfx.append([f'{SX}/golpe.wav', t, 0.32])
    elif tipo == 'barrido': sfx.append([f'{SX}/aire.wav', t - 0.08, 0.20])
sfx += [['boom', T(14), 0.40], ['boom', T(110), 0.45], ['boom', T(148), 0.60], ['boom', T(193), 0.40], ['riser', T(110) - 1.25, 0.10],
        [f'{SX}/roce.wav', T(92), 0.25], [f'{SX}/tecla.wav', T(80), 0.25], [f'{SX}/timbre.wav', T(145) + .1, 0.16], ['boom', T(196), 0.25]]
sfx += [[f'{SX}/papel.wav', c30(T(133)) + i * 0.12, 0.25] for i in (0, 2)]
SIL = T(147) + .42                                               # silencio antes del giro
MUS = 14.35                                                      # entrada del bajo en la pista
G1 = T(112)
audio = {'dur': DUR, 'voz': {'file': f'{HERE}/voz_will.mp3'},
         'musica': {'file': f'{HERE}/trap_monopoly.mp3', 'vol': 0.13, 'duck': 0.60, 'fade': 0.05,
                    'segs': [[0, T(100) + .62, MUS], [T(101), SIL, MUS + T(101)], [T(148), DUR, MUS]],
                    'sube': [[T(110) + .3, G1 - .1, 5.2]]}, 'sfx': sfx}
if __name__ == '__main__':
    json.dump(M.json(DUR, f'{HERE}/audio.wav'), open(f'{HERE}/timeline.json', 'w'), ensure_ascii=False)
    json.dump(audio, open(f'{HERE}/audio.json', 'w'), ensure_ascii=False, indent=1)
    ds = sorted(q['t1'] - q['t0'] for q in M.planos); n = len(ds)
    vac = sum(1 for q in M.planos if q['capas'][0]['tipo'] == 'color' and len(q['capas']) == 1 or 'gris.png' in str(q['capas'][0].get('src')) and len(q['capas']) == 1)
    dn = [t for k, t in M.fx if k in ('destello', 'negativo')]
    print('cortos', [(round(q['t0'],2), round(q['t1']-q['t0'],2)) for q in M.planos if q['t1']-q['t0']<.2]); print(f'{n} planos, mediana {ds[n//2]:.2f}, min {ds[0]:.2f}, max {ds[-1]:.2f}; vacíos 1 de {n/vac:.1f}; destellos+negativos {len(dn)} = {len(dn)/DUR*60:.1f}/min; efectos de sonido {len(sfx)}')
