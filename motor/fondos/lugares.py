# Los cinco decorados del museo en metros. Cada función devuelve (Escena, {luz: ...}). Las cámaras van en camaras.py
import numpy as np
from pintor import *
def pared(E, u0, u1, v0, v1, mat, huecos=(), g=.3, canto=None, obj=None, atras=True):
    """Pared en el plano local z=0 mirando a −z, con huecos (a, b, c, d) o (a, b, c, d, arco)"""
    o = obj or E._obj(); c = E._cara(); us = sorted({u0, u1, *[q for h in huecos for q in h[:2]]}); vs = sorted({v0, v1, *[q for h in huecos for q in h[2:4]]})
    for a, b in zip(us[:-1], us[1:]):
        for d, e in zip(vs[:-1], vs[1:]):
            m, n = (a + b) / 2, (d + e) / 2
            if any(h[0] < m < h[1] and h[2] < n < h[3] for h in huecos): continue
            for z in ((0, g) if atras else (0,)): E._add([[(a, d, z), (b, d, z), (b, e, z)], [(a, d, z), (b, e, z), (a, e, z)]], [[(a, d), (b, d), (b, e)], [(a, d), (b, e), (a, e)]], mat, c, o)
    k = canto or mat
    for h in huecos:
        a, b, d, e = h[:4]; r = (b - a) / 2
        if len(h) > 4:      # arco: enjutas dentro del rectángulo
            m = (a + b) / 2; alto = h[4]; t = np.linspace(0, np.pi / 2, 9)
            for s in (-1, 1):
                L = [(m + s * r * np.cos(q), e - alto + alto * np.sin(q)) for q in t]
                for z in (0, g):
                    for p, q in zip(L[:-1], L[1:]): E._add([[(m + s * r, e, z), (*p, z), (*q, z)]], [[(m + s * r, e), p, q]], mat, c, o)
                E.malla([[(x, y, 0) for x, y in L], [(x, y, g) for x, y in L]], k, obj=o)
            e = e - alto
        else: E.quad((a, e, 0), (b, e, 0), (b, e, g), (a, e, g), k, o)
        E.quad((a, d, 0), (a, d, g), (a, e, g), (a, e, 0), k, o); E.quad((b, d, 0), (b, d, g), (b, e, g), (b, e, 0), k, o)
        if d > v0 + .01: E.quad((a, d, 0), (b, d, 0), (b, d, g), (a, d, g), k, o)
    return o
CORNISA = [(0, 0), (.03, 0), (.04, .06), (.11, .12), (.13, .19), (.2, .21), (.2, .28), (0, .28)]; ZOCALO = [(.035, 0), (.035, .17), (.018, .2), (0, .2)]; LISTON = [(0, 0), (.045, .015), (.05, .06), (0, .075)]
def zocalo(E, u0, u1, alto, mat, mat2, paso=1.0, z=0, salta=()):    # friso de madera con cuarterones, en el plano local
    def tramo(a, b):
        E.quad((a, 0, z - .03), (b, 0, z - .03), (b, alto, z - .03), (a, alto, z - .03), mat, None, (a, 0)); n = max(1, round((b - a) / paso)); w = (b - a) / n
        with E.uno():
            for i in range(n): x = a + i * w; E.marco(x + .12, x + w - .12, .32, alto - .13, z - .03, [(0, -.005), (.018, .014), (.035, .0)], mat2)
        E.moldura((a, 0, z - .03), (b, 0, z - .03), ZOCALO, mat2, (0, -1)); E.moldura((a, alto - .02, z - .03), (b, alto - .02, z - .03), LISTON, mat2, (0, -1))
    x = u0
    for a, b in sorted(salta): (tramo(x, a) if a - x > .08 else None); x = b
    if u1 - x > .08: tramo(x, u1)
def cuadro(E, x, y, w, h, mat, dorado, z=0, a=.09, gx=0, sale=.05):  # cuadro colgado: marco con moldura y lienzo
    with E.en(x, y, z, gx=gx):
        with E.uno(): E.marco(-w / 2, w / 2, -h / 2, h / 2, 0, [(0, .012), (.012, .03), (a * .45, .034), (a * .62, sale + .015), (a * .9, sale), (a, .0)], dorado)
        E.quad((-w / 2, -h / 2, -.012), (w / 2, -h / 2, -.012), (w / 2, h / 2, -.012), (-w / 2, h / 2, -.012), mat); return [E.pto(p) for p in ((-w / 2, -h / 2, -.014), (w / 2, -h / 2, -.014), (w / 2, h / 2, -.014), (-w / 2, h / 2, -.014))]
def lamina(E, x, y, w, h, tex, z=0, e=.012, canto='#4A3038', nombre=None):
    E.caja(x - w / 2, x + w / 2, y - h / 2, y + h / 2, z - e, z, canto, sin='f'); E.quad((x - w / 2, y - h / 2, z - e), (x + w / 2, y - h / 2, z - e), (x + w / 2, y + h / 2, z - e), (x - w / 2, y + h / 2, z - e), tex)
    if nombre: E.ancla(nombre, *[(x + a * w / 2, y + b * h / 2, z - e - .002) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
def columna(E, x, z, h, r, mat, mat2, n=20):
    with E.uno(): E.caja(x - r * 1.5, x + r * 1.5, 0, .34, z - r * 1.5, z + r * 1.5, mat2); E.torno([(r * 1.4, .34), (r * 1.4, .4), (r * 1.15, .46), (r, .5), (r * 1.02, h * .4), (r * .9, h - .5), (r * .95, h - .48), (r * 1.1, h - .44), (r * .95, h - .4), (r * 1.3, h - .2)], mat, x, 0, z, n); E.caja(x - r * 1.55, x + r * 1.55, h - .2, h, z - r * 1.55, z + r * 1.55, mat2)
def planta(E, x, z, e=1., s=3, maceta='#A8583E', hoja='#4F7B4C', n=15):
    r = np.random.default_rng(s)
    with E.en(x, 0, z, e=e):
        with E.uno(): E.torno([(.17, 0), (.24, .36), (.27, .38), (.27, .46), (.23, .46), (.22, .41), (0, .41)], maceta)
        for i in range(n):
            a = i * 2.4 + r.uniform(-.2, .2); L = r.uniform(.6, 1.05); alto = r.uniform(.55, 1.15) * (1.15 - .4 * i / n); w = r.uniform(.055, .085); d = np.array([np.cos(a), 0, np.sin(a)]); q = np.array([-np.sin(a), 0, np.cos(a)]); G = []
            for t in np.linspace(0, 1, 9): c = np.array([0, .42, 0]) + d * L * .62 * t ** 1.3 + np.array([0, alto * (1.7 * t - 1.05 * t * t), 0]); m = w * np.sin(np.pi * min(1, t * .93 + .07)) ** .7 + .004; G.append([c - q * m + np.array([0, m * .5, 0]), c, c + q * m + np.array([0, m * .5, 0])])
            E.malla(G, tono(hoja, r.uniform(.85, 1.15)))
tono = lambda c, k: np.clip(hx(c) * k, 0, 1)
def mezcla(a, b, t): return hx(a) * (1 - t) + hx(b) * t
def silla(E, x, z, gy=0, mat='#8A5634', asiento='#7A3440', h=.46, res=1.0):
    with E.en(x, 0, z, gy=gy), E.uno():
        for a in (-1, 1): E.tubo([(a * .2, 0, -.2), (a * .19, h, -.19)], .02, mat, 7); E.tubo([(a * .2, 0, .2), (a * .2, h, .2), (a * .2, res, .27)], .021, mat, 7)
        E.caja(-.23, .23, h - .03, h + .02, -.23, .23, mat); E.caja(-.2, .2, h + .02, h + .07, -.2, .2, asiento)
        for y in (res - .06, res - .24): E.caja(-.2, .2, y, y + .08, .235, .265, mat)
        for a in (-.1, 0, .1): E.tubo([(a, h, .22), (a, res - .2, .25)], .011, mat, 6)
def lampara_techo(E, x, y, z, techo, c, cable='#3A2A3E', r=.3):
    E.tubo([(x, y + .2, z), (x, techo, z)], .012, cable, 6)
    with E.uno(): E.torno([(r, 0), (r * .93, .05), (r * .4, .2), (.05, .24), (.04, .3)], c, x, y, z); E.bola(x, y + .03, z, .075, Liso('#FFF0C4', emis=1.), n=12)
def poste_cordon(E, x, z, h=.95, lat='#D9A441'): E.torno([(.15, 0), (.15, .03), (.05, .06), (.022, .09), (.022, h - .1), (.045, h - .09), (.045, h - .04), (.02, h - .02), (.04, h), (.035, h + .04), (0, h + .055)], Metal(lat), x, 0, z, 28)
def cordon(E, a, b, h=.86, cae=.24, c='#8E3442', r=.024): t = np.linspace(0, 1, 15); a, b = np.array(a, float), np.array(b, float); E.tubo([(*(a + (b - a) * q)[:1], h - cae * 4 * q * (1 - q), (a + (b - a) * q)[1]) for q in t], r, c, 9)
def vidrio(c='#A8C4DC', v=.16): return Liso(c, vidrio=v, amp=.0, seco=.0, brillo=.0)

# ==================== VESTÍBULO y CALLE ====================   x −5…5 · z −2,6…8 · alto 5,4 · la puerta en z = 8 · la calle, z > 8,35
def vestibulo(T):
    E = Escena(); X0, X1, Z0, Z1, AL = -5., 5., -2.6, 8., 5.4
    crema, crema2 = Sillar('#CDB08C', 1.25, .62, .035), Liso('#C79B69'); roble, roble2 = Madera('#8E5937', .2, 3., dir=1), Liso('#7A472E'); piedra = Sillar('#CDB092', .7, .42, .04); lat = Metal('#D9A441'); hierro = Liso('#4A4058'); granate = Madera('#8A3A46', .24, 5., dir=1, veta=.2); granate2 = Liso('#742E3E')
    E.capa('fondo'); PW, PH = 1.5, 3.3
    with E.en(0, 0, Z1):      # pared de la puerta
        pared(E, X0, X1, 0, AL, crema, [(-PW, PW, 0, PH)], .35, piedra, atras=False); zocalo(E, X0, -PW - .3, 1.15, roble, roble2, .95); zocalo(E, PW + .3, X1, 1.15, roble, roble2, .95)
        with E.uno():       # portada de piedra
            for s in (-1, 1): E.caja(min(s * PW, s * (PW + .3)), max(s * PW, s * (PW + .3)), 0, PH, -.1, .02, piedra); E.caja(min(s * (PW - .0), s * (PW + .36)), max(s * PW, s * (PW + .36)), 0, .36, -.14, .02, crema2)
            E.caja(-PW - .36, PW + .36, PH, PH + .24, -.14, .02, piedra); E.caja(-PW - .46, PW + .46, PH + .24, PH + .33, -.22, .02, crema2)
        E.caja(-1.18, 1.18, PH + .42, PH + 1.04, -.16, 0, Liso('#3B2A44')); E.ancla('letrero', (-1.18, PH + .42, -.162), (1.18, PH + .42, -.162), (1.18, PH + 1.04, -.162), (-1.18, PH + 1.04, -.162))
        for s in (-1, 1): E.tubo([(s * .95, PH + 1.0, -.08), (s * .95, PH + 1.35, -.02)], .02, lat, 8)
        with E.en(-3.05, 2.95, 0, gx=-90): E.torno([(.5, 0), (.5, .07), (.46, .11), (0, .11)], Liso('#7A4428'), 0, 0, 0, 40)
        r = .47; E.ancla('reloj', (-3.05 - r, 2.95 - r, -.112), (-3.05 + r, 2.95 - r, -.112), (-3.05 + r, 2.95 + r, -.112), (-3.05 - r, 2.95 + r, -.112))
        E.caja(2.42, 3.48, 2.2, 3.01, -.24, 0, Metal('#B98434')); E.tubo([(3.3, 2.2, -.12), (3.3, 1.2, -.05)], .03, lat, 9); E.ancla('contador', (2.375, 2.155, -.242), (3.525, 2.155, -.242), (3.525, 3.055, -.242), (2.375, 3.055, -.242))
        lamina(E, -2.2, 2.0, .62, .62, Foto(T['regla'], .62, .62), 0, .03, '#8A5E26', 'placa_regla')
        for i, (k, w, h, x) in enumerate((('cartel_nada', .62, .83, 4.35), )): lamina(E, x, 2.0, w, h, Foto(T[k], w, h))
        with E.uno():       # teléfono de pared
            E.caja(1.98, 2.24, 1.35, 1.75, -.11, 0, Liso('#4A3F63')); E.caja(2.02, 2.2, 1.40, 1.55, -.13, -.11, Metal('#D9A441')); 
        E.ancla('telefono_pared', (2.11, 1.78, -.13)); E.tubo([(1.98 + .26 * t, 1.78 + .03 * np.cos(t * 6.28), -.12) for t in np.linspace(0, 1, 9)], [.045, .045, .03, .025, .025, .025, .03, .045, .045], Liso('#3B3350'), 9)
        for s in (-1, 1): E.caja(s * 4.72 - .28, s * 4.72 + .28, 0, AL, -.16, 0, Sillar('#CFA878', 9, .62, .02))
        E.moldura((X0, AL - .28, 0), (X1, AL - .28, 0), CORNISA, crema2, (0, -1))
    with E.en(X0, 0, 0, gy=-90):       # pared izquierda: reja de carga
        pared(E, Z0, Z1, 0, AL, crema, [(5.2, 7.1, 0, 2.55)], .3, piedra); zocalo(E, Z0, Z1, 1.15, roble, roble2, .95, salta=[(5.02, 7.28)])
        with E.uno(): E.caja(5.0, 5.2, 0, 2.55, -.07, .02, piedra); E.caja(7.1, 7.3, 0, 2.55, -.07, .02, piedra); E.caja(4.95, 7.35, 2.55, 2.78, -.09, .02, piedra)
        lamina(E, 6.15, 3.05, 1.5, .375, Foto(T['piezas'], 1.5, .375), -.02, .04, '#7A472E', 'solo_piezas'); lamina(E, 4.0, 2.05, .66, .94, Foto(T['cartel_gladys'], .66, .94)); lamina(E, .9, 2.35, 1.5, .975, Foto(T['mapa'], 1.5, .975), 0, .03)
        for x in (4.75, 2.6, -.6): E.caja(x - .2, x + .2, 0, AL, -.12, 0, Sillar('#CFA878', 9, .62, .02))
        E.moldura((Z0, AL - .28, 0), (Z1, AL - .28, 0), CORNISA, crema2, (0, -1))
        # pasillo de carga, detrás
        cg = Liso('#8A7466'); E.quad((4.6, 0, 3.4), (7.7, 0, 3.4), (7.7, 3, 3.4), (4.6, 3, 3.4), cg); E.quad((4.6, 0, .3), (4.6, 0, 3.4), (4.6, 3, 3.4), (4.6, 3, .3), cg); E.quad((7.7, 0, .3), (7.7, 0, 3.4), (7.7, 3, 3.4), (7.7, 3, .3), cg); E.quad((4.6, 3, .3), (7.7, 3, .3), (7.7, 3, 3.4), (4.6, 3, 3.4), cg)
        caj = Madera('#A9794C', .16, 2.); E.caja(5.0, 5.9, 0, .8, 2.3, 3.1, caj); E.caja(5.1, 5.7, .8, 1.35, 2.4, 3.0, caj); E.caja(6.5, 7.4, 0, 1.2, 2.5, 3.2, caj)
    with E.en(X1, 0, 0, gy=90):        # pared derecha: ventanas altas a la calle lateral
        V = [(-6.9, -5.7, 1.9, 4.3, .6), (-4.3, -3.1, 1.9, 4.3, .6), (-1.7, -.5, 1.9, 4.3, .6)]; pared(E, -Z1, -Z0, 0, AL, crema, V, .35, piedra); zocalo(E, -Z1, -Z0, 1.15, roble, roble2, .95)
        for a, b, c, d, r in V:
            m = (a + b) / 2
            with E.uno():
                E.caja(a - .12, b + .12, c - .12, c, -.12, .1, piedra)
                for k in (-.3, 0, .3): E.caja(m + k - .015, m + k + .015, c, d - (.13 if k else 0), .1, .14, hierro)
                for y in (2.5, 3.1, 3.7): E.caja(a, b, y - .015, y + .015, .1, .14, hierro)
        for x in (-2.4, -5.0): E.caja(x - .2, x + .2, 0, AL, -.12, 0, Sillar('#CFA878', 9, .62, .02))
        E.moldura((-Z1, AL - .28, 0), (-Z0, AL - .28, 0), CORNISA, crema2, (0, -1))
    with E.en(0, 0, Z0, gy=180):       # pared del fondo (se ve desde la calle y desde el reloj)
        pared(E, -5, 5, 0, AL, crema, [(-1.5, 1.5, 0, 3.6, 1.1), (-4.2, -2.6, 1.1, 2.4), (2.75, 3.85, 1.2, 2.7, .45)], .35, piedra); zocalo(E, -5, 5, 1.05, roble, roble2, .95, salta=[(-1.7, 1.7)])
        lamina(E, 0, 4.25, 1.75, .65, Foto(T['salas'], 1.75, .65), 0, .05); lamina(E, -3.4, 2.72, 1.6, .335, Foto(T['boletos'], 1.6, .335), 0, .05)
        E.caja(-4.3, -2.5, 1.0, 1.1, -.25, .1, roble2)
        with E.uno():
            for x in np.arange(-4.1, -2.65, .16): E.tubo([(x, 1.1, .06), (x, 2.4, .06)], .012, lat, 6)
        E.quad((-4.3, 0, 1.2), (-2.4, 0, 1.2), (-2.4, 3, 1.2), (-4.3, 3, 1.2), '#7A5A4A'); E.quad((2.6, 1, .8), (4, 1, .8), (4, 3, .8), (2.6, 3, .8), '#A87A58')
        with E.uno(): E.torno([(.2, 1.2), (.2, 1.3), (.1, 1.36), (.09, 1.48), (.2, 1.6), (.23, 1.78), (.1, 1.86), (.09, 1.93)], '#E6DCCB', 3.3, 0, .42, 18, 1, .7); E.bola(3.3, 2.1, .4, .14, '#E6DCCB', .19); E.bola(3.24, 2.05, .25, .07, '#E6DCCB', .03, .03, 10); E.bola(3.36, 2.05, .25, .07, '#E6DCCB', .03, .03, 10); E.bola(3.3, 2.1, .26, .03, '#E6DCCB', .05, .05, 8)
        # galería al otro lado del arco
        g = Liso('#A8794F'); E.quad((-2.2, 0, 7), (2.2, 0, 7), (2.2, 4, 7), (-2.2, 4, 7), g); E.quad((-2.2, 0, .35), (-2.2, 0, 7), (-2.2, 4, 7), (-2.2, 4, .35), g); E.quad((2.2, 0, .35), (2.2, 0, 7), (2.2, 4, 7), (2.2, 4, .35), g); E.quad((-2.2, 4, .35), (2.2, 4, .35), (2.2, 4, 7), (-2.2, 4, 7), g)
        cuadro(E, 0, 1.95, .95, 1.23, Foto(T['r_sombrero'], .95, 1.23), Metal('#D9A441'), 7, .12)
        for s in (-1, 1): columna(E, s * 1.75, 5.2, 3.8, .16, crema2, piedra)
        E.moldura((-5, AL - .28, 0), (5, AL - .28, 0), CORNISA, crema2, (0, -1))
    # techo con vigas
    E.quad((X0, AL, Z0), (X1, AL, Z0), (X1, AL, Z1), (X0, AL, Z1), Liso('#C9A272'))
    for z in np.arange(-1.6, 8, 1.92): E.caja(X0, X1, AL - .22, AL, z - .13, z + .13, Madera('#7F4E32', 0, veta=.2))
    E.caja(-.13, .13, AL - .16, AL, Z0, Z1, Madera('#7F4E32', 0, dir=1))
    E.capa('suelo'); o = E._obj(); E.suelo.add(o); los = Losa('#D9C6A4', '#AA6E60', .72, rombo=True); E.quad((X0, 0, Z0), (X1, 0, Z0), (X1, 0, Z1 + .36), (X0, 0, Z1 + .36), los, o); E.quad((-2.2, 0, Z0 - 7), (2.2, 0, Z0 - 7), (2.2, 0, Z0), (-2.2, 0, Z0), los, o); E.quad((X0 - 3.5, 0, 4.6), (X0, 0, 4.6), (X0, 0, 7.7), (X0 - 3.5, 0, 7.7), Losa('#8E7C74', lado=.9), o)
    E.quad((X0 + .5, .002, Z0 + .5), (X1 - .5, .002, Z0 + .5), (X1 - .5, .002, Z0 + .62), (X0 + .5, .002, Z0 + .62), '#7A3440', o); 
    # felpudo largo de la puerta
    a = E._obj(); E.suelo.add(a); E.quad((-1.15, .004, 5.6), (1.15, .004, 5.6), (1.15, .004, 7.9), (-1.15, .004, 7.9), Liso('#7A3440', seco=.12), a); a = E._obj(); E.suelo.add(a); 
    for q in ((-1.05, -1.0, 5.7, 7.8), (1.0, 1.05, 5.7, 7.8), (-1.05, 1.05, 5.7, 5.75)): E.quad((q[0], .006, q[2]), (q[1], .006, q[2]), (q[1], .006, q[3]), (q[0], .006, q[3]), '#D9A441', a)
    # puerta cerrada
    E.capa('puerta'); hoja_puerta(E, granate, granate2, lat, hierro, 0, 0)
    E.ancla('hoja_izq', (-PW, .02, Z1 + .1), (0, .02, Z1 + .1), (0, PH, Z1 + .1), (-PW, PH, Z1 + .1)); E.ancla('hoja_der', (0, .02, Z1 + .1), (PW, .02, Z1 + .1), (PW, PH, Z1 + .1), (0, PH, Z1 + .1))
    # muebles contra la pared
    E.capa('muebles'); perchero(E, -3.95, 6.95); planta(E, -2.35, 7.35, .92); planta(E, 4.35, 7.1, 1.1, 5)
    with E.en(3.05, 0, 7.45), E.uno():
        E.caja(-.75, .75, .42, .5, -.24, .24, Madera('#8E5937', .12, 2)); 
        for x in (-.62, .62): E.caja(x - .05, x + .05, 0, .42, -.2, .2, roble2)
    E.capa('reja'); reja(E, 5.2, 7.1, 2.55, hierro, X0 - .06); E.ancla('reja', (X0 - .06, 0, 5.2), (X0 - .06, 0, 7.1), (X0 - .06, 2.55, 7.1), (X0 - .06, 2.55, 5.2))
    E.capa('torniquete'); molinete(E, -2.7, 2.9, 38, lat)
    E.capa('cerca'); poste_cordon(E, 1.72, 1.6); poste_cordon(E, 2.9, 1.15); cordon(E, (1.72, 1.6), (2.9, 1.15))
    # ---- calle
    calle(E, T, Z1 + .35)
    # luces
    farol = dict(t='punto', p=(2.55, 3.2, 11.3), c='#FF9A40', k=2.1, r=8.4, g=1.35)
    sol = dict(t='sol', d=(-1, -.62, -.34), c='#6E86C8', k=.75)      # luna por las ventanas de la derecha
    lampA = [dict(t='punto', p=(x, 4.0, z), c='#FFCB88', k=.98, r=7.4, g=1.3, radio=.12) for x, z in ((-2.4, 5.4), (2.4, 5.4), (0, .4))]
    gal = dict(t='punto', p=(0, 3.2, -6.5), c='#FFB060', k=1.3, r=8); let = dict(t='punto', p=(0, PH + .55, 7.0), c='#FF9440', k=1.7, r=5., g=1.5, sombra=False); con = dict(t='punto', p=(2.95, 2.7, 7.0), c='#FFC070', k=1.25, r=2.6, sombra=False)
    noche = ('#565CB4', '#383684'); L = {}
    L['vestibulo_calida'] = dict(amb=('#8E7694', '#7A5E80'), sombra='#5E4478', luces=lampA + [gal, farol, dict(sol, k=.25)], kemis=1.)
    L['vestibulo_noche'] = dict(grado=('#7C82E8', .34), amb=noche, sombra='#4A3E80', luces=[sol, let, con, dict(gal, k=.45), farol], linea='#120C28', kemis=1.)
    L['vestibulo_unica'] = dict(grado=('#7C82E8', .3), amb=('#33346A', '#231F48'), sombra='#4A3E80', luces=[dict(t='foco', p=(-1.6, 5.0, 2.5), d=(-.16, -1, .14), ang=29, borde=.86, c='#FFDCA6', k=1.7, r=12, g=.45), dict(let, k=.5), dict(con, k=.4), farol], linea='#0E0A20', aire=0)
    L['puerta_luz'] = dict(grado=('#8C86E0', .2), amb=('#565AA0', '#3C3674'), sombra='#4A3E80', luces=[dict(t='foco', p=(.35, 2.9, 12.4), d=(-.02, -.2, -1), ang=62, borde=.7, c='#FFB765', k=2.3, r=17, g=.9), dict(sol, k=.5), let, con, dict(farol, k=.8, r=6)], sin=('puerta',), clave='abierta', linea='#120C28')
    L['recuerdo'] = dict(grado=('#F2C48A', .3), amb=('#C8A280', '#A67C60'), sombra='#8A6248', luces=[dict(q, c='#FFCB84', k=.95) for q in lampA] + [gal], linea='#3A2018')
    L['calle_noche'] = dict(grado=('#8088E4', .12), amb=('#40509A', '#2C3068'), sombra='#3E3A78', luces=[farol, dict(t='punto', p=(-7.2, 3.25, 11.2), c='#FFC274', k=1.2, r=7), dict(lampA[0], k=1.35), dict(lampA[1], k=1.35), dict(lampA[2], k=1.2), dict(gal, k=1.5), dict(t='sol', d=(.5, -.8, -.5), c='#5C70B4', k=.35)], linea='#0F0B24')
    E.haces = {'vestibulo_noche': sol, 'vestibulo_unica': L['vestibulo_unica']['luces'][0], 'puerta_luz': L['puerta_luz']['luces'][0]}
    E.cielo = ('#1E2456', '#4A4A86'); E.aire = (-5, 5, -2.6, 8); return E.cierra(), L
def hoja_puerta(E, m, m2, lat, hierro, ai, ad, z=8.1):
    PW, PH = 1.5, 3.3; vid = vidrio(v=.1)
    for s, giro in ((-1, ai), (1, ad)):
        with E.en(s * PW, 0, z, gy=s * giro):
            f = lambda a, b: (min(-s * a, -s * b), max(-s * a, -s * b)); b0, b1 = .015, PW - .008
            with E.uno():
                for a, b, c, d in ((b0, .24, .02, PH), (b1 - .2, b1, .02, PH), (.24, b1 - .2, .02, 1.12), (.24, b1 - .2, 2.92, PH)): x = f(a, b); E.caja(x[0], x[1], c, d, 0, .09, m)
                x = f(.36, b1 - .32); E.marco(x[0], x[1], .3, .9, 0, [(0, -.02), (.03, .03), (.06, 0)], m2); x = f(.24, b1 - .2); E.marco(x[0], x[1], 1.12, 2.92, 0, [(0, .0), (.02, .03), (.05, .0)], m2)
                for k in (1 / 3, 2 / 3): q = .24 + (b1 - .44) * k; x = f(q - .014, q + .014); E.caja(x[0], x[1], 1.12, 2.92, .03, .06, hierro)
                for y in (1.72, 2.32): x = f(.24, b1 - .2); E.caja(x[0], x[1], y - .014, y + .014, .03, .06, hierro)
            x = f(.24, b1 - .2); E.quad((x[0], 1.12, .05), (x[1], 1.12, .05), (x[1], 2.92, .05), (x[0], 2.92, .05), vid)
            with E.uno(): q = -s * (b1 - .1); E.tubo([(q, .95, 0), (q, .95, -.07), (q, 1.0, -.09), (q, 1.5, -.09), (q, 1.55, -.07), (q, 1.55, 0)], .022, lat, 9)
            x = f(.06, b1 - .02); E.caja(x[0], x[1], .03, .2, -.008, 0, lat)
def reja(E, z0, z1, h, hierro, x):
    with E.en(x, 0, 0, gy=-90), E.uno():
        for i, u in enumerate(np.linspace(z0 + .03, z1 - .03, 15)): E.tubo([(u, 0, 0), (u, h - .02, 0)], .016 if i % 7 else .028, hierro, 7)
        for y in (.12, .95, 1.1, h - .12): E.caja(z0, z1, y - .025, y + .025, -.02, .02, hierro)
        for u in np.linspace(z0 + .16, z1 - .16, 7): E.tubo([(u + .085 * np.cos(t), 1.75 + .16 * np.sin(t), 0) for t in np.linspace(0, TAU, 14, endpoint=False)], .011, hierro, 6, cerrado=True)
        E.caja((z0 + z1) / 2 - .11, (z0 + z1) / 2 + .11, .92, 1.14, -.05, .05, Metal('#D9A441'))
def perchero(E, x, z):
    m = Liso('#6E4028', brillo=.2)
    with E.uno():
        E.torno([(.03, .1), (.035, .5), (.028, .9), (.035, 1.3), (.026, 1.85), (.045, 1.9), (0, 1.96)], m, x, 0, z, 12)
        for i in range(4): a = i * TAU / 4 + .5; c, s = np.cos(a), np.sin(a); E.tubo([(x, .22, z), (x + .14 * c, .2, z + .14 * s), (x + .27 * c, .02, z + .27 * s)], .02, m, 7); E.tubo([(x, 1.66, z), (x + .12 * c, 1.64, z + .12 * s), (x + .2 * c, 1.74, z + .2 * s), (x + .19 * c, 1.8, z + .19 * s)], .014, m, 7)
    E.ancla('perchero', (x, 0, z))
def molinete(E, x, z, gy, lat):     # poste con ranura y urna + poste central; los brazos los pone el componente
    with E.en(x, 0, z, gy=gy):
        mad = Madera('#8A3A46', .3, 3., dir=1)
        with E.uno():
            E.caja(-1.05, -.63, 0, .5, -.21, .21, mad); E.caja(-1.08, -.6, .5, .54, -.24, .24, lat); E.caja(-1.05, -.63, .92, 1.06, -.21, .21, lat); E.caja(-1.08, -.6, 1.06, 1.1, -.24, .24, Liso('#6E3040')); E.caja(-.94, -.74, 1.1, 1.135, -.045, .045, lat); E.caja(-.92, -.76, 1.135, 1.137, -.012, .012, '#241536')
            for a in (-1.04, -.66):
                for b in (-.2, .18): E.caja(a, a + .02, .54, .92, b, b + .02, lat)
        E.quad((-1.03, .54, -.2), (-.65, .54, -.2), (-.65, .92, -.2), (-1.03, .92, -.2), vidrio(v=.3)); E.quad((-.65, .54, -.2), (-.65, .54, .2), (-.65, .92, .2), (-.65, .92, -.2), vidrio(v=.3))
        r = np.random.default_rng(4)
        for i in range(16):
            with E.en(-.84 + r.uniform(-.12, .12), .548 + i * .006, r.uniform(-.12, .12), gy=r.uniform(0, 180)): E.quad((-.06, 0, -.03), (.06, 0, -.03), (.06, .004, .03), (-.06, .004, .03), '#F4C93E')
        with E.uno(): E.torno([(.17, 0), (.17, .05), (.07, .1), (.06, .8), (.1, .84), (.1, 1.02), (.06, 1.06), (.03, 1.12), (0, 1.13)], lat, 0, 0, 0, 32)
        with E.uno(): E.tubo([(.72, 0, -.35), (.72, .95, -.35), (.72, 1.0, -.3), (.72, 1.0, .3), (.72, .95, .35), (.72, 0, .35)], .028, lat, 10); E.tubo([(.72, .5, -.35), (.72, .5, .35)], .018, lat, 8)
        E.ancla('eje', (0, .93, 0)); E.ancla('eje_x', (1, .93, 0)); E.ancla('eje_z', (0, .93, 1)); E.ancla('ranura', (-.84, 1.137, 0)); E.ancla('urna', (-1.03, .54, -.202), (-.65, .54, -.202), (-.65, .92, -.202), (-1.03, .92, -.202)); E.ancla('barra_punta', (-.5, .93, 0))
def farol(E, x, z, h=3.1):
    f = Liso('#3E4468')
    with E.uno():
        E.torno([(.18, 0), (.18, .12), (.1, .2), (.08, .6), (.045, .7), (.038, h - .2), (.07, h - .16), (.03, h - .1), (.03, h)], f, x, 0, z, 12)
        for a in range(4): t = a * TAU / 4 + .78; E.tubo([(x + .09 * np.cos(t), h, z + .09 * np.sin(t)), (x + .17 * np.cos(t), h + .42, z + .17 * np.sin(t))], .012, f, 6)
        E.torno([(.1, h - .01), (.1, h + .01), (0, h + .01)], f, x, 0, z, 12); E.torno([(.25, h + .42), (.2, h + .46), (.06, h + .62), (.02, h + .74), (0, h + .76)], f, x, 0, z, 12)
    E.torno([(.075, h + .01), (.145, h + .42), (0, h + .42)], Liso('#FFDF9A', emis=1.), x, 0, z, 12)
def calle(E, T, z):       # acera, calzada, casas de enfrente; y la fachada del museo mirando a la calle
    casa = lambda c: Sillar(c, .8, .34, .03)
    E.capa('acera'); o = E._obj(); E.suelo.add(o); E.quad((-14, -.02, z), (14, -.02, z), (14, -.02, z + 3.6), (-14, -.02, z + 3.6), Losa('#7C80A2', lado=.95), o); o = E._obj(); E.suelo.add(o); E.quad((-14, -.16, z + 3.6), (14, -.16, z + 3.6), (14, -.16, z + 9), (-14, -.16, z + 9), Losa('#6E6E94', lado=.42), o); E.quad((-14, -.16, z + 3.6), (14, -.16, z + 3.6), (14, -.02, z + 3.6), (-14, -.02, z + 3.6), '#7A7898')
    E.capa('calle'); r = np.random.default_rng(6); x = -13.
    for i, (w, h, c) in enumerate(((4.2, 6.4, '#7A6F9A'), (3.6, 5.2, '#5E6E9C'), (4.4, 7., '#80709A'), (4., 5.6, '#66749E'), (4.6, 6.6, '#75688E'), (4., 5.4, '#5E6E9C'))):
        zz = z + 9; E.caja(x, x + w, -.16, h, zz, zz + 1, casa(c)); E.caja(x - .08, x + w + .08, h, h + .2, zz - .15, zz + 1, tono(c, .8))
        for u in range(3):
            for v in range(int((h - 1) // 1.7)):
                a = x + .5 + u * (w - 1.3) / 2; b = .9 + v * 1.7; on = r.random() < .3; E.quad((a, b, zz - .02), (a + .6, b, zz - .02), (a + .6, b + 1., zz - .02), (a, b + 1., zz - .02), Liso('#FFC46E', emis=1.) if on else Liso('#39406E')); E.marco(a, a + .6, b, b + 1., zz - .01, [(0, .02), (.07, .03), (.08, 0)], tono(c, 1.2)); E.caja(a + .28, a + .32, b, b + 1, zz - .04, zz - .01, tono(c, 1.2))
        x += w
    E.capa('farol'); farol(E, 2.9, z + 2.9); farol(E, -7.2, z + 2.9)
    with E.en(0, 0, z, gy=180):     # fachada
        E.capa('fachada'); pi = Sillar('#7E82A4', 1.1, .5, .05); pared(E, -9, 9, -.02, 6.6, pi, [(-1.5, 1.5, -.02, 3.3), *[(s * 3.7 - .7, s * 3.7 + .7, 1.3, 3.5, .7) for s in (-1, 1)], *[(s * 6.6 - .7, s * 6.6 + .7, 1.3, 3.5, .7) for s in (-1, 1)]], .02)
        with E.uno():
            for s in (-1, 1): E.caja(s * 1.72 - .22, s * 1.72 + .22, 0, 3.3, -.14, 0, Liso('#9298B4')); E.torno([(.24, 0), (.24, .2), (.19, .28), (.17, 3.0), (.22, 3.1), (.25, 3.3)], Liso('#9298B4'), s * 2.3, 0, -.45, 20)
            E.caja(-2.7, 2.7, 3.3, 3.75, -.75, 0, Liso('#9298B4')); E.caja(-2.85, 2.85, 3.75, 3.88, -.85, 0, Liso('#B6AEC8')); E.extruye([(-2.85, 3.88), (2.85, 3.88), (0, 4.95)], -.7, 0, Liso('#9C94B4'))
        E.quad((-1.0, 3.37, -.76), (1.0, 3.37, -.76), (1.0, 3.70, -.76), (-1.0, 3.70, -.76), Foto(T['placa_calle'][30:170], 2.0, .33)); 
        for s in (-1, 1):
            for q in (3.7, 6.6):
                E.quad((s * q - .7, 1.3, .12), (s * q + .7, 1.3, .12), (s * q + .7, 3.5, .12), (s * q - .7, 3.5, .12), Liso('#2E3260'))
                with E.uno():
                    E.caja(s * q - .85, s * q + .85, 1.14, 1.3, -.16, .05, Liso('#9298B4'))
                    for k in np.linspace(-.6, .6, 6): E.tubo([(s * q + k, 1.3, -.05), (s * q + k, 3.45, -.05)], .014, Liso('#3E4468'), 6)
                    for y in (1.7, 2.7): E.caja(s * q - .7, s * q + .7, y - .015, y + .015, -.065, -.035, Liso('#3E4468'))
        E.moldura((-9, 5.6, 0), (9, 5.6, 0), CORNISA, Liso('#9298B4'), (0, -1))
        E.capa('gradas'); g = Losa('#8A90AE', lado=1.2); E.caja(-2.9, 2.9, -.02, .0, -1.05, 0, g)
        for s in (-1, 1): planta(E, s * 3.0, -.75, .95, 8 + s, '#6A5E8A', '#3F6C62')

# ==================== SALA DE RETRATOS ====================   x −7,8…7,8 · z −4…4 · alto 4,3 · los doce en la pared z = 4
ORDEN = ['minuto', 'cunado', 'tocona', 'turista', 'poeta', 'sombrero', None, 'bano', 'duo', 'dormido', 'experto', 'perrito', 'prisa']
def retratos(T):
    E = Escena(); X, Z0, Z1, AL = 7.8, -4., 4., 4.3
    azul = Papel('#54719A', '#7E9ABB', .46, T['motivo'][..., 0:1].astype(np.float32) / 255 * .5, amp=.06); fr, fr2 = Madera('#3E4F78', .3, 3., dir=1, veta=.13), Liso('#334268'); oro = Metal('#DDA63F'); yeso = Liso('#8C9CBC'); parq = Madera('#8A6458', .15, 1.1, veta=.16, var=.1)
    E.capa('fondo'); ZC = .92
    def remate(a, b): zocalo(E, a, b, ZC, fr, fr2, 1.04); E.moldura((a, 3.32, 0), (b, 3.32, 0), LISTON, oro, (0, -1)); E.moldura((a, AL - .28, 0), (b, AL - .28, 0), CORNISA, yeso, (0, -1)); 
    ob = E._obj()
    with E.en(0, 0, Z1): pared(E, -X, X, 0, AL, azul, (), .2, obj=ob); remate(-X, X)
    with E.en(-X, 0, 0, gy=-90): pared(E, Z0, Z1, 0, AL, azul, [(.35, 2.35, 0, 3.0, .9)], .3, yeso); zocalo(E, Z0, .15, ZC, fr, fr2, 1.04); zocalo(E, 2.55, Z1, ZC, fr, fr2, .7); E.moldura((Z0, AL - .28, 0), (Z1, AL - .28, 0), CORNISA, yeso, (0, -1)); arco(E, 1.35, 1.0, 3.0, .9, yeso)
    with E.en(X, 0, 0, gy=90): pared(E, -Z1, -Z0, 0, AL, azul); remate(-Z1, -Z0)
    with E.en(0, 0, Z0, gy=180): pared(E, -X, X, 0, AL, azul, [(-1.1, 1.1, 0, 3.1, 1.)], .3, yeso); zocalo(E, -X, -1.35, ZC, fr, fr2, 1.04); zocalo(E, 1.35, X, ZC, fr, fr2, 1.04); arco(E, 0, 1.1, 3.1, 1., yeso); E.moldura((-X, AL - .28, 0), (X, AL - .28, 0), CORNISA, yeso, (0, -1)); lamina(E, 2.6, 1.9, .9, .58, Foto(T['mapa'], .9, .58)); lamina(E, -2.6, 1.9, .62, .83, Foto(T['cartel_nada'], .62, .83))
    # pasillos iluminados
    p, p2 = Liso('#D9A868'), Liso('#B98650')
    for gy, x, z, w in ((-90, -X, 0, (.0, 2.7)), (180, 0, Z0, (-1.45, 1.45))):
        with E.en(x if gy == -90 else 0, 0, z, gy=gy):
            a, b = w; F = 7.5; E.quad((a, 0, .3), (a, 0, F), (a, 3.5, F), (a, 3.5, .3), p); E.quad((b, 0, .3), (b, 0, F), (b, 3.5, F), (b, 3.5, .3), p); E.quad((a, 0, F), (b, 0, F), (b, 3.5, F), (a, 3.5, F), p); E.quad((a, 3.5, .3), (b, 3.5, .3), (b, 3.5, F), (a, 3.5, F), p2)
            for q in np.arange(1.6, F, 1.9):
                for k, s in ((a, 1), (b, -1)): E.caja(min(k, k + s * .1), max(k, k + s * .1), 0, 3.5, q, q + .22, p2)
            E.caja((a + b) / 2 - .5, (a + b) / 2 + .5, 0, 2.2, F - .06, F, Liso('#7A3440')); lampara_techo(E, (a + b) / 2, 2.7, 3.2, 3.5, Liso('#C98A3E')); lampara_techo(E, (a + b) / 2, 2.7, 5.6, 3.5, Liso('#C98A3E'))
    # techo con claraboya
    C = (-5.6, 5.6, -1.7, 1.5)
    for a, b, c, d in ((-X, X, Z0, C[2]), (-X, X, C[3], Z1), (-X, C[0], C[2], C[3]), (C[1], X, C[2], C[3])): E.quad((a, AL, c), (b, AL, c), (b, AL, d), (a, AL, d), Liso('#7788AE'))
    with E.uno():
        for x in np.linspace(C[0], C[1], 9): E.caja(x - .05, x + .05, AL, AL + .16, C[2], C[3], fr2)
        for z in (C[2], -.1, C[3]): E.caja(C[0], C[1], AL, AL + .16, z - .04, z + .04, fr2)
    E.quad((C[0], AL + .2, C[2]), (C[1], AL + .2, C[2]), (C[1], AL + .2, C[3]), (C[0], AL + .2, C[3]), Liso('#38488A', emis=1.))
    E.capa('suelo'); o = E._obj(); E.suelo.add(o); E.quad((-X, 0, Z0), (X, 0, Z0), (X, 0, Z1), (-X, 0, Z1), parq, o); E.quad((-X - 7.5, 0, 0), (-X, 0, 0), (-X, 0, 2.7), (-X - 7.5, 0, 2.7), parq, o); E.quad((-1.45, 0, Z0 - 7.5), (1.45, 0, Z0 - 7.5), (1.45, 0, Z0), (-1.45, 0, Z0), parq, o)
    a = E._obj(); E.suelo.add(a); E.quad((-X, .004, -.2), (X, .004, -.2), (X, .004, 2.3), (-X, .004, 2.3), Liso('#565A78', seco=.12), a); a = E._obj(); E.suelo.add(a)
    for z in (-.08, 2.12): E.quad((-X, .006, z), (X, .006, z), (X, .006, z + .06), (-X, .006, z + .06), '#D9A441', a)
    # los doce y sus placas
    E.capa('cuadros'); w, h = .64, .832; paso = 1.04
    with E.en(0, 0, Z1):
        for i, k in enumerate(ORDEN):
            if not k: continue
            d = i - 6; x = d * paso + (.32 if d > 0 else -.32); q = cuadro(E, x, 1.80, w, h, Foto(T['r_' + k], w, h, brillo=.0), oro, 0, .1, gx=-1.5); E.anclas['retrato_' + k] = [[round(float(v), 4) for v in p] for p in q]
            lamina(E, x, 1.16, .44, .136, Foto(T['p_' + k], .44, .136), 0, .02, '#8A5E26', 'placa_' + k)
            with E.uno(): E.tubo([(x, 2.36, 0), (x, 2.42, -.1), (x, 2.42, -.2)], .012, oro, 7); E.tubo([(x - .17, 2.41, -.21), (x + .17, 2.41, -.21)], .035, oro, 9)
    E.capa('marco')      # el marco dorado vacío: interior 0,95 × 1,60 (la altura de Nico), de pie sobre una tarima
    E.caja(-.78, .78, 0, .16, 3.42, 3.98, fr); MARCO(E, 0, .31, 3.62, oro)
    E.quad((-.6, .2, 3.72), (.6, .2, 3.72), (.6, 2.05, 3.72), (-.6, 2.05, 3.72), Liso('#33406A', amp=.1))
    E.ancla('marco', (-.475, .31, 3.6), (.475, .31, 3.6), (.475, 1.91, 3.6), (-.475, 1.91, 3.6)); E.ancla('placa_marco', (-.23, .19, 3.522), (.23, .19, 3.522), (.23, .295, 3.522), (-.23, .295, 3.522))
    E.capa('banca'); 
    with E.en(3.0, 0, .9), E.uno():
        E.caja(-.8, .8, .4, .5, -.27, .27, Liso('#6E4A7A')); E.caja(-.82, .82, .34, .4, -.29, .29, fr)
        for a in (-.7, .7): E.tubo([(a, 0, -.2), (a, .35, -.2)], .03, oro, 8); E.tubo([(a, 0, .2), (a, .35, .2)], .03, oro, 8)
    E.capa('cerca'); poste_cordon(E, -1.75, .55, .95, '#DDA63F'); poste_cordon(E, -3.0, .35, .95, '#DDA63F'); cordon(E, (-1.75, .55), (-3.0, .35), c='#3B4A7E')
    cua = lambda k: [dict(t='punto', p=(E.anclas['retrato_' + q][0][0] + .32, 2.42, 3.62), c='#FFC878', k=k, r=1.5, g=1.15, sombra=False, esc=4) for q in ORDEN if q]
    luna = dict(t='sol', d=(.28, -1, .62), c='#8FB0E6', k=.62); pas = [dict(t='punto', p=(-X - 2.2, 2.6, 1.35), c='#FFBE72', k=1.7, r=9, g=1.2), dict(t='punto', p=(0, 2.6, Z0 - 2.6), c='#FFBE72', k=1.6, r=8.5, g=1.2), dict(t='punto', p=(-X - 5.6, 2.6, 1.35), c='#FFBE72', k=1.1, r=5), dict(t='punto', p=(0, 2.6, Z0 - 5.6), c='#FFBE72', k=1.1, r=5)]
    amb = ('#56669E', '#3A3E74'); oroL = dict(t='punto', p=(0, 1.1, 3.1), c='#FFC45C', k=1.25, r=5.4, g=1.2, sombra=False); L = {}
    L['retratos_fria'] = dict(amb=('#505C98', '#38386E'), sombra='#453E80', luces=[luna, *cua(.85), *[dict(q, k=q['k'] * .55) for q in pas], dict(oroL, k=.32, r=2.4)], linea='#110D28')
    L['retratos_linterna'] = dict(amb=('#3A447E', '#26285A'), sombra='#3E3878', luces=[dict(luna, k=.22), dict(t='foco', p=(-3.4, 1.3, -1.6), d=(.62, .08, 1), ang=17, borde=.9, c='#FFE6B0', k=1.5, r=12, g=.6), *[dict(q, k=q['k'] * .3) for q in pas]], linea='#0E0A22')
    L['retratos_silueta'] = dict(amb=('#3E4680', '#2A2A5C'), sombra='#3E3878', luces=[dict(luna, k=.12), *[dict(q, k=q['k'] * 1.35, r=q['r'] * 1.25) for q in pas]], linea='#0E0A22')
    L['retratos_dorada'] = dict(amb=('#4A508A', '#3A3468'), sombra='#4A3870', luces=[oroL, *cua(.3), dict(luna, k=.18), *[dict(q, k=q['k'] * .4) for q in pas]], linea='#160E26')
    L['retratos_confesion'] = dict(amb=('#50507E', '#463C66'), sombra='#4E3A6A', luces=[*cua(.2), dict(t='punto', p=(2.4, 1.15, 1.9), c='#FFB45E', k=1.5, r=5.6, g=1.1, radio=.06), dict(luna, k=.1), *[dict(q, k=q['k'] * .3) for q in pas]], linea='#160E26')
    L['retratos_fuga'] = dict(amb=('#445092', '#2E3068'), sombra='#3E3878', luces=[*cua(.45), dict(luna, k=.3), *[dict(q, k=q['k'] * 1.25) for q in pas], dict(oroL, k=.25, r=2.2)], linea='#0E0A22')
    E.haces = {'retratos_fria': dict(luna, fuerza=.5), 'retratos_silueta': pas[1], 'retratos_fuga': pas[0], 'retratos_linterna': L['retratos_linterna']['luces'][1]}
    E.cielo = ('#1E2456', '#4A4A86'); return E.cierra(), L
def arco(E, x, r, h, alto, mat):      # rosca del arco y jambas
    with E.uno():
        n = 11; t = np.linspace(0, np.pi, n); 
        for s in (-1, 1): E.caja(min(x + s * r, x + s * (r + .22)), max(x + s * r, x + s * (r + .22)), 0, h - alto, -.07, 0, mat)
        for a, b in zip(t[:-1], t[1:]): E.extruye([(x + r * np.cos(a), h - alto + alto * np.sin(a)), (x + (r + .22) * np.cos(a), h - alto + (alto + .22) * np.sin(a)), (x + (r + .22) * np.cos(b), h - alto + (alto + .22) * np.sin(b)), (x + r * np.cos(b), h - alto + alto * np.sin(b))], -.07, 0, mat)
def MARCO(E, x, y, z, oro, w=.95, h=1.6, a=.17):
    with E.en(x, y, z), E.uno():
        E.marco(-w / 2, w / 2, 0, h, 0, [(0, -.1), (0, .03), (.03, .05), (.05, .035), (.1, .09), (.135, .1), (.15, .06), (a, .05), (a, -.1)], oro)
        for sx in (-1, 1):
            for sy in (0, 1): 
                c = np.array([sx * (w / 2 + a * .5), sy * h + (2 * sy - 1) * a * .5, -.1]); E.bola(*c, .085, oro, .085, .04, 14)
                for d in ((-sx, 0), (0, 1 - 2 * sy)): t = np.linspace(0, 1, 8); E.tubo([c + np.array([d[0] * .24 * q + (abs(d[1]) * sx * .04 * np.sin(q * 5)), d[1] * .3 * q + abs(d[0]) * (2 * sy - 1) * .04 * np.sin(q * 5), .02 * q]) for q in t], [.052, .052, .046, .037, .028, .02, .013, .004], oro, 14)
        E.tubo([(.16 * np.cos(q), h + a + .02 + .1 * np.sin(q), -.07) for q in np.linspace(0, np.pi, 9)], .03, oro, 8); E.bola(0, h + a + .06, -.08, .06, oro)

# ==================== SALA DEL DINOSAURIO ====================   x −7…7 · z −1,5…8,5 · alto 6 · Gladys en z = 5,2, mira a la izquierda
def dinosaurio(T):
    E = Escena(); X, Z0, Z1, AL = 7., -3.2, 8.5, 6.; mu = Sillar('#93A38C', 1.3, .62, .04); mu2, pi = Liso('#A9B49A'), Sillar('#B9BC9E', .8, .5, .03); fr, fr2 = Madera('#5E7568', .3, 3., dir=1, veta=.14), Liso('#4E6459'); hueso = Liso('#EFE2C2', amp=.08, seco=.1); hie = Liso('#4A5A60'); oro = Metal('#D9A441')
    E.capa('fondo'); V = [(x - .85, x + .85, 1.5, 4.9, .85) for x in (-5.2, -2.6, 0, 2.6, 5.2)]
    def vent(V, frente=.16):
        for a, b, c, d, r in V:
            m = (a + b) / 2; E.caja(a - .14, b + .14, c - .14, c, -.16, .05, pi)
            with E.uno():
                for k in (-.425, 0, .425): E.caja(m + k - .02, m + k + .02, c, d - (.12 if k else 0), frente, frente + .05, hie)
                for y in np.arange(c + .75, d - .3, .75): E.caja(a, b, y - .02, y + .02, frente, frente + .05, hie)
    with E.en(0, 0, Z1): pared(E, -X, X, 0, AL, mu, V, .4, pi); vent(V); zocalo(E, -X, X, 1.0, fr, fr2, 1.17); E.moldura((-X, AL - .28, 0), (X, AL - .28, 0), CORNISA, mu2, (0, -1))
    for x in (-3.9, -1.3, 1.3, 3.9): E.caja(x - .2, x + .2, 0, AL - .28, Z1 - .14, Z1, Sillar('#A3AF94', 9, .62, .02))
    for s in (-1, 1):
        with E.en(s * X, 0, 0, gy=s * 90):
            u0, u1 = (Z0, Z1) if s < 0 else (-Z1, -Z0); H = [(1.6, 3.4, 0, 3.1, .8)] if s < 0 else []; pared(E, u0, u1, 0, AL, mu, H, .4, pi); zocalo(E, u0, u1, 1., fr, fr2, 1.1, salta=[(1.38, 3.62)] if H else []); E.moldura((u0, AL - .28, 0), (u1, AL - .28, 0), CORNISA, mu2, (0, -1))
            if H: arco(E, 2.5, .9, 3.1, .8, pi); q = Liso('#7E8A70'); E.quad((1.2, 0, 4), (3.8, 0, 4), (3.8, 4, 4), (1.2, 4, 4), q); E.quad((1.2, 0, .4), (1.2, 0, 4), (1.2, 4, 4), (1.2, 4, .4), q); E.quad((3.8, 0, .4), (3.8, 0, 4), (3.8, 4, 4), (3.8, 4, .4), q); E.quad((1.2, 4, .4), (3.8, 4, .4), (3.8, 4, 4), (1.2, 4, 4), q)
            else: cuadro(E, -4.6, 2.5, 1.5, 1.0, Foto(T['mapa'], 1.5, 1.), Madera('#6E4A34', 0), 0, .08); lamina(E, -1.3, 2.05, .66, .94, Foto(T['cartel_gladys'], .66, .94))
            for u in ((-.2, 4.9, 7.2) if s < 0 else (-7.2, -2.6, .3)): E.caja(u - .2, u + .2, 0, AL - .28, -.14, 0, Sillar('#A3AF94', 9, .62, .02))
    with E.en(0, 0, Z0, gy=180):
        pared(E, -X, X, 0, AL, mu); zocalo(E, -X, X, 1., fr, fr2, 1.17); E.moldura((-X, AL - .28, 0), (X, AL - .28, 0), CORNISA, mu2, (0, -1)); cuadro(E, -3.0, 2.35, 1.5, 1.0, Foto(T['mapa'], 1.5, 1.), Madera('#6E4A34', 0), 0, .08); lamina(E, -.4, 2.1, .75, 1.0, Foto(T['cartel_nada'], .75, 1.)); lamina(E, 2.2, 2.2, 1.3, .62, Foto(T['no_tocar'], 1.3, .62))
        for u in (-5.2, -1.5, .9, 4.6): E.caja(u - .2, u + .2, 0, AL - .28, -.14, 0, Sillar('#A3AF94', 9, .62, .02))
    E.quad((-X, AL, Z0), (X, AL, Z0), (X, AL, Z1), (-X, AL, Z1), Liso('#8E9C88'))
    for z in np.arange(-.4, 8.4, 2.1): E.caja(-X, X, AL - .3, AL, z - .15, z + .15, Madera('#5E6A5A', 0, veta=.15))
    for x in (-3.9, 3.9): E.caja(x - .12, x + .12, AL - .2, AL, Z0, Z1, Madera('#5E6A5A', 0, dir=1))
    # cielo de afuera
    E.quad((-9, 0, Z1 + 3), (9, 0, Z1 + 3), (9, 7, Z1 + 3), (-9, 7, Z1 + 3), Liso('#5C78C0', amp=.25, seco=0, emis=1.)); 
    with E.en(3.3, 4.2, Z1 + 2.9, gx=-90): E.torno([(0, 0), (.42, 0), (.42, .01), (0, .01)], Liso('#F4F0DC', emis=1.), 0, 0, 0, 30)
    E.capa('suelo'); o = E._obj(); E.suelo.add(o); E.quad((-X, 0, Z0), (X, 0, Z0), (X, 0, Z1), (-X, 0, Z1), Losa('#C9C4A2', '#A9AC8E', .9), o); E.quad((-X - 4, 0, 1.2), (-X, 0, 1.2), (-X, 0, 3.8), (-X - 4, 0, 3.8), Losa('#C9C4A2', '#A9AC8E', .9), o)
    E.capa('vitrina_pared'); 
    for x, k in ((-6.1, 0), (6.1, 1)):
        with E.uno(): E.caja(x - .3, x + .3, 0, 1.0, 7.3, 7.9, pi); E.caja(x - .36, x + .36, 1.0, 1.08, 7.24, 7.96, mu2)
        lamina(E, x, .72, .4, .114, Foto(T[('paloma', 'piedra')[k]], .4, .114), 7.3, .015)
    with E.uno():       # paloma común
        g = Liso('#8E92A8'); E.bola(-6.1, 1.27, 7.6, .17, g, .11, .1, 16); E.bola(-6.26, 1.42, 7.6, .07, g, .075, .07, 12); E.tubo([(-6.32, 1.42, 7.6), (-6.38, 1.40, 7.6)], [.02, .004], '#D98A4A', 6); E.tubo([(-5.95, 1.27, 7.6), (-5.78, 1.2, 7.6)], [.06, .03], g, 8); E.tubo([(-6.1, 1.18, 7.6), (-6.1, 1.08, 7.6)], .012, '#D9705C', 6)
    with E.uno(): E.bola(6.1, 1.28, 7.6, .27, Liso('#6E7880', seco=.2), .21, .22, 9)
    E.capa('gladys'); Zg = 5.2
    with E.en(0, 0, Zg): 
        E.caja(-3.9, 5.2, 0, .3, -.95, .95, Madera('#9A4B40', .3, 4, veta=.15)); E.caja(-4.0, 5.3, .3, .36, -1.05, 1.05, Liso('#B4604E'))
        esqueleto(E, hueso, hie, .36)
    E.capa('atril')
    with E.en(-2.4, 0, 3.75), E.uno(): E.tubo([(0, 0, 0), (0, .95, 0)], .03, hie, 8); E.caja(-.2, .2, 0, .04, -.15, .15, hie)
    with E.en(-2.4, 1.02, 3.72, gx=28): lamina(E, 0, 0, .92, .29, Foto(T['placa_gladys'], .92, .29), 0, .025, '#8A5E26', 'placa_gladys')
    E.capa('cordones'); P = [(-4.35, 3.85), (-1.3, 3.75), (.6, 3.75), (2.5, 3.75), (4.4, 3.75), (5.9, 4.0)]
    for q in P: poste_cordon(E, *q)
    for i, (a, b) in enumerate(zip(P[:-1], P[1:])): cordon(E, a, b, c='#B4483E') if i != 0 else None
    E.capa('vitrina'); vitrina(E, 3.5, 1.6, oro)
    E.capa('banca')
    with E.en(-5.4, 0, 5.6, gy=90), E.uno(): E.caja(-.9, .9, .4, .48, -.25, .25, Madera('#7A5A44', .12)); E.caja(-.75, -.65, 0, .4, -.2, .2, fr2); E.caja(.65, .75, 0, .4, -.2, .2, fr2)
    luna = dict(t='sol', d=(-.26, -.62, -1), c='#A8C6EE', k=.95); cal = [dict(t='punto', p=(x, 4.9, z), c='#FFC67E', k=1.05, r=8.5, g=1.1, radio=.1) for x, z in ((-3.2, 3.4), (3.2, 3.4))]; vit = dict(t='punto', p=(3.5, 2.0, 1.6), c='#FFD28A', k=.7, r=2.6, sombra=False); pas = dict(t='punto', p=(-X - 1.8, 2.8, 2.5), c='#FFBE72', k=1.2, r=6.5)
    L = {}; L['dinosaurio_noche'] = dict(amb=('#5C7CA4', '#445682'), sombra='#403E7C', luces=[luna, vit, pas, dict(t='foco', p=(-3.6, 5.0, .6), d=(.32, -.42, 1), ang=36, borde=.6, c='#FFE8C0', k=.85, r=12, g=.6, radio=.08)], linea='#0E1230'); L['dinosaurio_calida'] = dict(amb=('#A49A92', '#8A7E80'), sombra='#6E5A80', luces=[*cal, vit, pas, dict(luna, k=.2)]); L['apagon'] = dict(amb=('#2E4468', '#1E2A4C'), sombra='#2E2C60', luces=[dict(luna, k=.12), dict(vit, k=1.3, r=3.2)], linea='#080A1C')
    E.haces = {'dinosaurio_noche': luna}; E.aire = (-7, 7, -3.2, 8.5); E.cielo = ('#3A4E94', '#5C78C0'); return E.cierra(), L
def vitrina(E, x, z, oro):
    ter = Tela('#A83E46', .3, .08)
    with E.en(x, 0, z, gy=0):
        with E.uno():
            for a in (-.72, .72):
                for b in (-.36, .36): E.torno([(.035, 0), (.05, .06), (.03, .12), (.045, .7), (.05, .8)], Liso('#6E4A34'), a, 0, b, 10)
            E.caja(-.8, .8, .74, .9, -.44, .44, Madera('#7A5038', .3)); E.caja(-.83, .83, .9, .93, -.47, .47, oro)
            for a in (-.8, .78):
                for b in (-.44, .42): E.caja(a, a + .02, .93, 1.62, b, b + .02, oro)
            for y in (1.6,): E.caja(-.8, .8, y, y + .025, -.44, -.42, oro); E.caja(-.8, .8, y, y + .025, .42, .44, oro); E.caja(-.8, -.78, y, y + .025, -.44, .44, oro); E.caja(.78, .8, y, y + .025, -.44, .44, oro)
        E.quad((-.76, .94, -.4), (.76, .94, -.4), (.76, 1.16, .4), (-.76, 1.16, .4), ter); E.quad((-.76, .94, .4), (.76, .94, .4), (.76, 1.16, .4), (-.76, 1.16, .4), ter)
        E.quad((-.78, .93, .43), (.78, .93, .43), (.78, 1.6, .43), (-.78, 1.6, .43), Liso('#6E3A44'))
        E.ancla('terciopelo', (-.72, .955, -.38), (.72, .955, -.38), (.72, 1.155, .36), (-.72, 1.155, .36))
        for i, (a, b) in enumerate(((-.5, 0), (-.17, 0), (.17, 0), (.5, 0))): yy = lambda q: .94 + .22 * (q + .4) / .8 + .006; E.ancla(f'cobro_{i + 1}', (a - .15, yy(-.3), -.3), (a + .15, yy(-.3), -.3), (a + .15, yy(.24), .24), (a - .15, yy(.24), .24))
        E.ancla('vitrina_vidrio', (-.78, .93, -.44), (.78, .93, -.44), (.78, 1.6, -.44), (-.78, 1.6, -.44)); E.ancla('vitrina_borde', (-.8, .74, -.442), (.8, .74, -.442), (.8, .9, -.442), (-.8, .9, -.442))
def esqueleto(E, h, hie, y0):
    """Gladys: terópodo de unos 8 m con sonrisa. Cabeza a la izquierda (−x)."""
    NV = 64; K = [(-3.75, 3.15), (-3.35, 3.35), (-2.9, 3.3), (-2.5, 3.0), (-2.1, 2.72), (-1.5, 2.58), (-.8, 2.6), (0, 2.68), (.8, 2.66), (1.6, 2.5), (2.4, 2.38), (3.2, 2.42), (4.0, 2.66), (4.7, 3.05), (5.3, 3.55)]; t = np.linspace(0, len(K) - 1, NV); X = np.interp(t, range(len(K)), [k[0] for k in K]); Y = np.interp(t, range(len(K)), [k[1] for k in K]); s = lambda v: np.convolve(np.pad(v, 3, 'edge'), np.ones(7) / 7, 'valid'); X, Y = s(X), s(Y) + y0
    with E.uno():      # espinazo: vértebras con espina
        for i in range(2, NV):
            u = i / (NV - 1); g = .14 * (1 - abs(u - .45) * 1.05) + .035; d = np.array([X[min(i + 1, NV - 1)] - X[i - 1], Y[min(i + 1, NV - 1)] - Y[i - 1]]); d /= np.linalg.norm(d); n = np.array([-d[1], d[0]]); n = n if n[1] > 0 else -n
            with E.en(X[i], Y[i], 0, gz=np.degrees(np.arctan2(d[1], d[0]))): E.bola(0, 0, 0, .066, h, g, g, 12)
            if u < .9: a = np.array([X[i], Y[i]]); b = a + n * g * (2.5 if .3 < u < .62 else 1.9) + d * .05; E.tubo([(*a, 0), (*((a + b) / 2), 0), (*b, 0)], [g * .5, g * .3, g * .22], h, 7)
    for j, i in enumerate(np.linspace(17, 35, 13).astype(int)):     # costillas
        f = 1 - abs(j - 5.5) / 9.5; al, an = 1.08 * f + .08, .62 * f + .12
        for sg in (-1, 1): q = np.linspace(0, 1, 13); E.tubo([(X[i] - .12 * np.sin(k * 3.1) + .1 * k, Y[i] - .05 - al * (k ** 1.15), sg * an * np.sin(np.pi * min(1, .12 + k * .78)) ** .8) for k in q], [.045 - .018 * k for k in q], h, 8)
    with E.uno(): q = np.linspace(0, 1, 9); E.tubo([(-1.35 + 1.6 * k, 1.72 + y0 - .17 * np.sin(k * 3) + .1 * k, 0) for k in q], [.05, .07, .08, .08, .07, .07, .06, .05, .03], h, 9)      # esternón
    for sg in (-1, 1):        # patas y manitas
        with E.uno():
            a = .4 * sg; dx = .32 * sg; P = [(1.15, 2.5, .22 * sg), (.75 + dx * .7, 1.62, a), (1.38 + dx, .78, a), (1.12 + dx, .2, a)]
            for (p, q), (r0, r1) in zip(zip(P[:-1], P[1:]), ((.15, .11), (.12, .08), (.085, .075))): p, q = np.array(p), np.array(q); k = np.linspace(0, 1, 9); w = r0 + (r1 - r0) * k; w = w * (1 + .45 * (np.abs(k - .5) * 2) ** 3); E.tubo([p + (q - p) * v + np.array([0, y0, 0]) for v in k], w, h, 11)
            for v in P[1:3]: E.bola(v[0], v[1] + y0, v[2], .135, h, n=14)
            for k in (-.45, 0, .45): b = np.array(P[3]); E.tubo([b + np.array([0, y0, 0]), b + np.array([-.22, .0 + y0 - .05, k * .4]), b + np.array([-.45, y0 - .14, k * .85])], [.065, .055, .02], h, 9)
        with E.uno(): E.tubo([(-1.75, 2.2 + y0, .3 * sg), (-1.62, 1.8 + y0, .42 * sg), (-1.98, 1.62 + y0, .44 * sg)], [.05, .04, .035], h, 8); [E.tubo([(-1.98, 1.62 + y0, .44 * sg), (-2.1, 1.55 + y0 + k * .04, .44 * sg + k * .05), (-2.14, 1.44 + y0 + k * .02, .44 * sg + k * .06)], [.022, .02, .006], h, 6) for k in (-1, 1)]
    with E.uno(): E.bola(1.05, 2.45 + y0, 0, .42, h, .24, .34, 16); E.tubo([(1.0, 2.35 + y0, .12), (.65, 1.85 + y0, .1)], [.1, .06], h, 8)      # cadera
    with E.en(-3.95, 3.02 + y0, 0, gz=-7): craneo(E, h)
    for x, y in ((-2.25, 2.7), (2.6, 2.3)): E.tubo([(x, 0, 0), (x, y + y0, 0)], .032, hie, 8)
    E.ancla('craneo', (-3.95, 3.05 + y0, 0)); E.ancla('costillas', (-.4, 1.3 + y0, 0)); 
    p = np.array([1.38 - .32, .78 + y0, -.4]); E.ancla('numero_pata', (p[0] - .2, .34 + y0, -.52), (p[0] + .05, .34 + y0, -.52), (p[0] + .11, .5 + y0, -.52), (p[0] - .14, .5 + y0, -.52))
def craneo(E, h):       # perfil dibujado, en tres espesores; la mandíbula se curva hacia arriba: sonríe
    osc = Liso('#5A4A52', lw=0)
    arr = [(.62, .16), (.5, .36), (.2, .5), (-.12, .52), (-.34, .42), (-.62, .34), (-.9, .24), (-1.02, .08), (-.98, -.05), (-.7, -.1), (-.35, -.14), (0, -.12), (.3, -.02), (.42, .02)]; aba = [(.56, .02), (.4, -.02), (.2, -.12), (-.1, -.25), (-.45, -.27), (-.75, -.2), (-.98, -.1), (-1.0, -.2), (-.78, -.36), (-.42, -.46), (0, -.44), (.36, -.28), (.6, -.1)]
    with E.uno():
        E.extruye(arr, -.17, .17, h); E.extruye([(x * .93 - .01, y * .9 + .02) for x, y in arr], -.24, .24, h); E.extruye(aba, -.13, .13, h); E.extruye([(x * .95 - .01, y * .97 - .01) for x, y in aba], -.18, .18, h)
        for s in (-1, 1):
            z = s * .246; q = np.linspace(0, TAU, 22, endpoint=False)
            for cx, cy, a, b in ((.05, .26, .145, .15), (-.42, .17, .15, .085), (-.84, .1, .05, .035)):
                P = [(cx + a * np.cos(t), cy + b * np.sin(t)) for t in q]; E.extruye(P, min(z, z + s * .004), max(z, z + s * .004), osc)
            E.tubo([(-.14, .42, s * .24), (.02, .47, s * .25), (.2, .44, s * .24), (.3, .36, s * .22)], [.02, .035, .035, .02], h, 8)
            for i in range(9): x = -.93 + i * .125; y = -.075 - .05 * np.sin(i / 8 * 3.0); E.tubo([(x, y, s * .17), (x - .01, y - .085, s * .175)], [.033, .004], '#FBF4E2', 7)
            for i in range(8): x = -.87 + i * .125; y = -.15 - .11 * np.sin(i / 7 * 2.7); E.tubo([(x, y - .02, s * .14), (x, y + .06, s * .15)], [.03, .004], '#FBF4E2', 7)
            E.tubo([(.3, -.1, s * .16), (.44, .03, s * .2), (.5, .14, s * .19)], [.03, .04, .03], h, 8)

# ==================== OFICINA ====================   x −2,9…2,9 · z −1,5…4,6 · alto 2,9 · escritorio en z = 2,3
def oficina(T):
    E = Escena(); X, Z0, Z1, AL = 2.9, -1.6, 4.6, 2.9; pa = Papel('#B98E66', '#CBA47C', .3, (np.zeros((8, 8, 1), np.float32) + np.linspace(0, 1, 8)[None, :, None].round() * .55), amp=.09); fr, fr2 = Madera('#7E4B30', .26, 3., dir=1), Liso('#6A3C2A'); mad = Madera('#9C6844', .2, 3.5, veta=.12); teal = Liso('#3F7E80', brillo=.35); lat = Metal('#D9A441')
    E.capa('fondo')
    with E.en(0, 0, Z1):
        pared(E, -X, X, 0, AL, pa); zocalo(E, -X, X, .95, fr, fr2, .96); E.moldura((-X, AL - .16, 0), (X, AL - .16, 0), [(0, 0), (.05, .02), (.09, .1), (.1, .16), (0, .16)], fr2, (0, -1)); lamina(E, -.55, 1.78, 1.2, .8, Foto(T['corcho'], 1.2, .8), 0, .03, '#6A3C2A'); lamina(E, -1.72, 1.8, .45, .6, Foto(T['calendario'], .45, .6), 0, .01); lamina(E, .72, 1.86, .8, .56, Foto(T['llaves'], .8, .56), 0, .05, '#5A3426')
    with E.en(-X, 0, 0, gy=-90):      # ventana con reja y puerta estrecha del depósito
        H = [(.55, 1.95, 1.05, 2.3), (2.85, 3.6, 0, 2.05)]; pared(E, Z0, Z1, 0, AL, pa, H, .25, fr2); zocalo(E, Z0, Z1, .95, fr, fr2, .9, salta=[(2.75, 3.7)]); E.moldura((Z0, AL - .16, 0), (Z1, AL - .16, 0), [(0, 0), (.05, .02), (.09, .1), (.1, .16), (0, .16)], fr2, (0, -1))
        with E.uno(): E.marco(.55, 1.95, 1.05, 2.3, 0, [(0, .03), (.08, .04), (.1, 0)], fr2); E.caja(1.23, 1.27, 1.05, 2.3, .03, .08, fr2); E.caja(.55, 1.95, 1.66, 1.70, .03, .08, fr2); E.caja(.45, 2.05, .98, 1.05, -.12, .05, fr2)
        with E.uno(): [E.tubo([(u, 1.05, .17), (u, 2.3, .17)], .014, '#3E3A52', 6) for u in np.linspace(.68, 1.82, 7)]; E.caja(.55, 1.95, 1.3, 1.33, .155, .185, '#3E3A52'); E.caja(.55, 1.95, 2.0, 2.03, .155, .185, '#3E3A52')
        E.ancla('ventana', (.55, 1.05, .2), (1.95, 1.05, .2), (1.95, 2.3, .2), (.55, 2.3, .2)); E.quad((-1.5, -.5, 2.6), (4.5, -.5, 2.6), (4.5, 5, 2.6), (-1.5, 5, 2.6), Liso('#4A5EA2', emis=1., amp=.3))
        with E.uno(): E.marco(2.85, 3.6, -.12, 2.05, 0, [(0, .03), (.09, .045), (.11, 0)], fr2); E.caja(2.86, 3.59, .01, 2.04, .05, .1, Madera('#4F7E7E', .19, 3, dir=1)); E.marco(2.98, 3.47, .25, .9, .05, [(0, -.01), (.03, .02), (.04, 0)], '#3E6668'); E.marco(2.98, 3.47, 1.1, 1.85, .05, [(0, -.01), (.03, .02), (.04, 0)], '#3E6668'); E.bola(2.97, 1.0, .01, .035, lat)
    E.capa('pared_der')
    with E.en(X, 0, 0, gy=90): pared(E, -Z1, -Z0, 0, AL, pa); zocalo(E, -Z1, -Z0, .95, fr, fr2, .9); lamina(E, -2.0, 1.75, 1.0, .65, Foto(T['mapa'], 1., .65)); lamina(E, -.3, 1.7, .5, .71, Foto(T['cartel_gladys'], .5, .71))
    E.capa('pared_cerca')
    with E.en(0, 0, Z0, gy=180): pared(E, -X, X, 0, AL, pa); zocalo(E, -X, X, .95, fr, fr2, .96); lamina(E, .4, 1.75, .6, .8, Foto(T['cartel_nada'], .6, .8))
    E.capa('fondo'); E.quad((-X, AL, Z0), (X, AL, Z0), (X, AL, Z1), (-X, AL, Z1), Liso('#B98A5E'))
    for x in (-1.5, .1, 1.7): E.caja(x - .08, x + .08, AL - .14, AL, Z0, Z1, Madera('#6E4430', 0, dir=1))
    E.capa('suelo'); o = E._obj(); E.suelo.add(o); E.quad((-X, 0, Z0), (X, 0, Z0), (X, 0, Z1), (-X, 0, Z1), Madera('#9A5F40', .17, 1.9), o); a = E._obj(); E.suelo.add(a); E.quad((-1.7, .004, .6), (1.7, .004, .6), (1.7, .004, 3.6), (-1.7, .004, 3.6), Liso('#8E3E3A', seco=.12), a); a = E._obj(); E.suelo.add(a)
    for q in ((-1.6, 1.6, .7, .76), (-1.6, 1.6, 3.44, 3.5), (-1.6, -1.54, .7, 3.5), (1.54, 1.6, .7, 3.5)): E.quad((q[0], .006, q[2]), (q[1], .006, q[2]), (q[1], .006, q[3]), (q[0], .006, q[3]), '#E0B34A', a)
    E.capa('estante')       # monitores y cafetera, al fondo a la derecha
    with E.uno(): E.caja(1.35, 2.85, 0, .82, 4.0, 4.55, fr); E.caja(1.3, 2.88, .82, .87, 3.95, 4.58, fr2); [E.marco(1.42 + i * .48, 1.80 + i * .48, .12, .7, 4.0, [(0, 0), (.02, .015), (.03, 0)], fr2) for i in range(3)]; [E.bola(1.61 + i * .48, .62, 3.98, .02, lat, n=8) for i in range(3)]
    for i, (x, y, w, h) in enumerate(((1.72, .87, .6, .46), (2.4, .87, .6, .46), (2.05, 1.36, .6, .46))):
        g = Liso('#8E9A98')
        with E.uno(): E.caja(x - w / 2, x + w / 2, y, y + h, 4.12, 4.5, g); E.marco(x - w / 2 + .06, x + w / 2 - .12, y + .06, y + h - .06, 4.12, [(0, -.02), (.02, .01), (.05, .005)], Liso('#5E6A6C')); E.bola(x + w / 2 - .05, y + h - .1, 4.11, .018, '#D9705C', n=8); E.bola(x + w / 2 - .05, y + h - .17, 4.11, .018, '#D9A441', n=8)
        E.quad((x - w / 2 + .06, y + .06, 4.117), (x + w / 2 - .12, y + .06, 4.117), (x + w / 2 - .12, y + h - .06, 4.117), (x - w / 2 + .06, y + h - .06, 4.117), Liso('#3F7C78', emis=.9, seco=.1)); E.ancla(f'monitor_{i + 1}', (x - w / 2 + .06, y + .06, 4.114), (x + w / 2 - .12, y + .06, 4.114), (x + w / 2 - .12, y + h - .06, 4.114), (x - w / 2 + .06, y + h - .06, 4.114))
    with E.uno(): E.torno([(.09, 0), (.1, .02), (.075, .05), (.06, .75), (.075, .76), (.05, .8), (.02, .86), (0, .86)], Liso('#C5503C', brillo=.4), 1.12, 0, 4.42, 14); E.tubo([(1.12, .84, 4.42), (1.2, .82, 4.36), (1.24, .6, 4.32)], .014, '#2F2838', 7)     # extintor
    E.ancla('extintor', (1.12, .4, 4.3))
    E.capa('sillas'); silla(E, -.55, 3.15, 0); silla(E, .55, 3.15, 0)
    E.capa('mesa')
    with E.en(0, 0, 2.35):
        with E.uno():
            E.caja(-1.05, 1.05, .72, .78, -.45, .45, mad); E.caja(-1.0, -.55, .06, .72, -.4, .4, Madera('#94583A', .3, 3)); E.caja(.55, 1.0, .06, .72, -.4, .4, Madera('#94583A', .3, 3)); E.caja(-.55, .55, .35, .72, -.36, -.33, Madera('#94583A', .3, 3))
            for x in (-.775, .775):
                for y in (.14, .33, .52): E.marco(x - .17, x + .17, y, y + .13, -.4, [(0, 0), (.015, .012), (.03, 0)], fr2); E.bola(x, y + .065, -.415, .018, lat, n=8)
        for i, (x, z, g, c) in enumerate(((.62, .12, 8, '#F2E6CC'), (.66, .08, -14, '#E6D3AE'), (.6, .1, 3, '#F6EEDC'))):
            with E.en(x, .782 + i * .012, z, gy=g): E.caja(-.15, .15, 0, .01, -.2, .2, c)
        with E.uno(): E.torno([(.045, .78), (.045, .88), (.04, .88)], '#5E8B78', .9, 0, -.2, 12); [E.tubo([(.9 + a * .5, .8, -.2 + b), (.9 + a, 1.0, -.2 + b * 1.5)], .007, c, 5) for a, b, c in ((-.02, .01, '#D9A441'), (.02, .01, '#B4483E'), (0, -.02, '#3F7480'))]
        E.ancla('mesa', (-1.05, .781, -.45), (1.05, .781, -.45), (1.05, .781, .45), (-1.05, .781, .45)); E.ancla('telefono', (-.45, .78, -.05)); E.ancla('taza_1', (.18, .78, -.12)); E.ancla('taza_2', (-.05, .78, .24)); E.ancla('marca_1', *[(.18 + a * .06, .782, -.12 + b * .06) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); E.ancla('marca_2', *[(.42 + a * .06, .782, .22 + b * .06) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    E.capa('lampara')
    with E.en(-.85, .78, 2.45), E.uno():
        E.torno([(.11, 0), (.11, .02), (.03, .05), (.016, .08), (.016, .36), (.03, .38)], lat, 0, 0, 0, 16); E.torno([(.2, .33), (.12, .55), (.1, .55)], Liso('#FFD98C', emis=.85), 0, 0, 0, 22); E.torno([(.203, .325), (.203, .345)], teal, 0, 0, 0, 22); E.torno([(.103, .54), (.123, .54), (.103, .56), (0, .56)], teal, 0, 0, 0, 22)
    E.ancla('lampara', (-.85, 1.2, 2.45))
    E.capa('cafetera')
    with E.en(-2.45, 0, 2.3, gy=-70):
        with E.uno(): E.caja(-.38, .38, 0, .84, -.24, .24, fr); E.caja(-.42, .42, .84, .88, -.27, .27, fr2)
        with E.uno(): E.caja(-.17, .17, .88, .92, -.16, .16, teal); E.caja(-.17, .17, .92, 1.32, .04, .16, teal); E.caja(-.17, .17, 1.2, 1.36, -.16, .16, teal); E.bola(.1, 1.28, -.165, .018, '#E0523E', n=8)
        E.torno([(.07, .93), (.095, .97), (.09, 1.06), (.065, 1.13), (.07, 1.15)], Liso('#6E4030', brillo=.6), -.0, 0, -.06, 16)
        E.ancla('cafetera', (0, .88, -.1))
    E.capa('cerca'); silla(E, .62, .95, 180); E.ancla('silla_frente', (.62, .5, .95)); 
    lamp = dict(t='punto', p=(-.85, 1.2, 2.45), c='#FFC384', k=1.4, r=5.0, g=1.25, radio=.05); mon = dict(t='punto', p=(1.95, 1.4, 3.6), c='#8FD0C4', k=.45, r=2.2, sombra=False); luna = dict(t='sol', d=(1, -.8, .35), c='#7088C8', k=.5); L = {}
    L['oficina_calida'] = dict(amb=('#7E6690', '#644C74'), sombra='#54396A', luces=[lamp, mon, luna], linea='#200F20', sin=('lampara',), clave='l'); L['recuerdo'] = dict(grado=('#F2C48A', .3), amb=('#D6B08C', '#B48A6C'), sombra='#9A6E52', luces=[dict(t='sol', d=(1, -.62, .3), c='#FFE0A8', k=1.0), dict(lamp, k=.7)], linea='#3A2018', sin=('lampara',), clave='l')
    E.haces = {'oficina_calida': luna, 'recuerdo': L['recuerdo']['luces'][0]}; E.cielo = ('#4A5EA2', '#4A5EA2'); return E.cierra(), L

# ==================== DEPÓSITO ====================   x −2,1…2,1 · z −.6…8,6 · alto 3,7 · los abrigos a la derecha, z 4,4…8,3
def abrigo(E, x, y, z, gy, c, largo=1.15, ancho=.46, s=0, botones=True, cuello=None, capucha=False):
    r = np.random.default_rng(s); c = hx(c); m = Tela(c, .11, .13); osc = Tela(c * .82, .11, .13)
    with E.en(x, y, z, gy=gy):
        with E.uno(): E.tubo([(0, 0, 0), (0, .06, 0), (.025, .1, 0), (0, .135, 0), (-.022, .11, 0)], .006, '#B9BFCC', 6); E.tubo([(-.2, -.06, 0), (0, .0, 0), (.2, -.06, 0)], .014, '#A8683C', 8)
        with E.uno():
            n = 34; q = np.linspace(0, TAU, n, endpoint=False); G = []; f = r.uniform(0, 6)
            for k in np.linspace(0, 1, 15): w = ancho / 2 * (.42 + .6 * min(1, k * 7) ** .7 + .22 * k); d = .085 + .035 * np.sin(min(1, k * 4) * 1.57) + .03 * k; p = .024 * k ** .8; yy = -.03 - largo * k; G.append([(w * np.cos(a) * (1 + p * 1.2 * np.sin(5 * a + f)), yy - .05 * abs(np.cos(a)) * (1 - k) * (k < .12) + .012 * np.sin(4 * a + f) * k, d * np.sin(a) * (1 + 3.2 * p * np.sin(7 * a + f))) for a in q])
            E.malla(G, m, cv=True); 
            for sg in (-1, 1):
                L = largo * .56 if largo < 1.3 else .68; t = np.linspace(0, 1, 8); E.tubo([(sg * (ancho * .47 + .075 * np.sin(k * 2.2) + .02), -.09 - L * k, .015 - .03 * k) for k in t], [.05, .064, .066, .062, .06, .058, .06, .062], m, 12); E.tubo([(sg * (ancho * .47 + .075 * np.sin(2.2 * .87) + .02), -.09 - L * .87, -.01), (sg * (ancho * .47 + .075 * np.sin(2.2) + .02), -.09 - L, -.015)], .069, osc, 12)
            z0 = -.115
            for sg in (-1, 1): E.extruye([(sg * .015, -.02), (sg * .1, .0), (sg * .125, -.1), (sg * .09, -.16), (sg * .115, -.185), (sg * .015, -.42)], z0 - .012, z0 + .02, Liso(cuello if cuello else c * .8)); E.caja(min(sg * .06, sg * .14), max(sg * .06, sg * .14), -largo * .6, -largo * .6 + .028, z0 - .026, z0 + .02, Liso(c * .78))
            E.caja(-.004, .004, -largo + .05, -.42, z0 - .04, z0, Liso(c * .6))
            if botones: [E.bola(.03, -.46 - i * .13, z0 - .034, .015, '#E0B34A' if s % 3 == 0 else '#4A3A48', .015, .008, 8) for i in range(4)]
ABRIGOS = [('#6E7FA6', 1.0, .46), ('#8A6E78', 1.2, .5), ('#5E6E94', .95, .44), ('#8C8FA8', 1.25, .48), ('#7A5E72', .9, .5), ('#5A7288', 1.15, .46), ('#9A8A92', 1.1, .44), ('#4F5E8A', 1.3, .5), ('#2FA869', 1.6, .47), ('#7E7296', 1.05, .46), ('#6A6480', 1.2, .5), ('#8396AE', .92, .44)]
def deposito(T):
    E = Escena(); X, Z0, Z1, AL = 2.1, -.7, 8.7, 3.7; mu = Sillar('#7286B0', .55, .2, .05); fr2 = Liso('#4E5C88'); est = Madera('#6E6E94', .3, 3., veta=.14); hie = Liso('#46507A')
    E.capa('fondo')
    with E.en(0, 0, Z1): pared(E, -X, X, 0, AL, mu, [(-.95, .55, 2.25, 3.15)], .3); E.caja(-1.05, .65, 2.17, 2.25, -.08, .05, fr2); [E.tubo([(u, 2.25, .12), (u, 3.15, .12)], .016, hie, 6) for u in np.linspace(-.8, .4, 6)]
    E.quad((-4, 0, Z1 + 2.2), (4, 0, Z1 + 2.2), (4, 6, Z1 + 2.2), (-4, 6, Z1 + 2.2), Liso('#7C9ADA', emis=1., amp=.2))
    with E.en(-X, 0, 0, gy=-90): pared(E, Z0, Z1, 0, AL, mu)
    with E.en(X, 0, 0, gy=90): pared(E, -Z1, -Z0, 0, AL, mu)
    E.capa('pared_cerca')
    with E.en(0, 0, Z0, gy=180):       # puerta estrecha, hacia la oficina
        pared(E, -X, X, 0, AL, mu, [(-.45, .45, 0, 2.15)], .25, fr2); E.marco(-.45, .45, -.12, 2.15, 0, [(0, .03), (.09, .045), (.11, 0)], fr2); E.quad((-1.2, 0, 1.8), (1.2, 0, 1.8), (1.2, 2.9, 1.8), (-1.2, 2.9, 1.8), Liso('#D9985A')); E.quad((-1.2, 0, .25), (-1.2, 0, 1.8), (-1.2, 2.9, 1.8), (-1.2, 2.9, .25), Liso('#C98B54')); E.quad((1.2, 0, .25), (1.2, 0, 1.8), (1.2, 2.9, 1.8), (1.2, 2.9, .25), Liso('#C98B54')); lamina(E, 1.25, 1.75, .8, .38, Foto(T['no_tocar'], .8, .38))
        with E.en(-.45, 0, .02, gy=112): E.caja(0, .88, .01, 2.13, 0, .05, Madera('#4F7E7E', .19, 3, dir=1))
    E.capa('fondo'); E.quad((-X, AL, Z0), (X, AL, Z0), (X, AL, Z1), (-X, AL, Z1), Liso('#5E6E9C'))
    for z in np.arange(.4, 8.6, 1.35): E.caja(-X, X, AL - .16, AL, z - .07, z + .07, Madera('#525C86', 0))
    E.capa('suelo'); o = E._obj(); E.suelo.add(o); E.quad((-X, 0, Z0), (X, 0, Z0), (X, 0, Z1), (-X, 0, Z1), Madera('#7A7CA2', .2, 2.2, dir=1, veta=.14), o); E.quad((-.6, 0, Z0 - 1.8), (.6, 0, Z0 - 1.8), (.6, 0, Z0), (-.6, 0, Z0), Madera('#9A5F40', .17, 1.9), o)
    E.capa('estantes'); r = np.random.default_rng(12); estanteria(E, -X, 0.0, 7.6, 1, est, hie, T, r); estanteria(E, X, 0.0, 3.6, -1, est, hie, T, r)
    E.capa('trastos')
    with E.uno():       # estatua tapada con una sábana
        q = np.linspace(0, TAU, 30, endpoint=False); E.malla([[((.12 + .3 * k ** 1.2 + (.13 * np.exp(-((k - .33) / .1) ** 2))) * np.cos(a) * (1 + .1 * k * np.sin(6 * a)) - .95, 1.95 - 1.93 * k, (.12 + .28 * k ** 1.2 + .1 * np.exp(-((k - .33) / .1) ** 2)) * np.sin(a) * (1 + .12 * k * np.sin(5 * a + 1)) + 8.0) for a in q] for k in np.linspace(0, 1, 16)], Tela('#C3CCE2', .2, .1), cv=True); E.bola(-.95, 1.9, 8.0, .15, Tela('#C3CCE2', .2, .1), .17)
    with E.en(-.1, 0, 8.25), E.uno(): E.caja(-.35, .35, 0, .5, -.25, .25, Madera('#8A6E78', .2)); E.caja(-.37, .37, .5, .6, -.27, .27, Liso('#6E5870'))
    E.capa('abrigos')
    with E.uno(): E.tubo([(1.35, 2.12, 4.15), (1.35, 2.12, 8.6)], .028, Metal('#8E9AC0'), 10); [E.tubo([(1.35, 2.12, z), (1.35, 0, z)], .026, hie, 8) for z in (4.2, 8.5)]; [E.tubo([(1.35, 2.12, z), (X, 2.12, z)], .02, hie, 8) for z in (4.2, 6.4, 8.5)]
    z = 4.42
    for i, (c, l, w) in enumerate(ABRIGOS):
        z += .17 if i in (8, 9) else 0; abrigo(E, 1.35, 1.97, z, 90 - 18 + (i * 37 % 17), c, l, w, i); E.ancla(f'abrigo_{i + 1}', (1.35, 1.97, z)); z += .345
    E.ancla('sombrero_falta', (1.35, 2.2, 7.35))
    with E.uno(): E.caja(1.22, 1.48, 2.42, 2.46, 7.35 - .13, 7.35 + .13, Liso('#A8683C')); E.tubo([(1.35, 2.12, 7.35), (1.35, 2.42, 7.35)], .012, Liso('#A8683C'), 6)     # soporte vacío del sombrero
    E.capa('lampara'); lampara_techo(E, -.1, 2.62, 3.2, AL, Liso('#4F7E7E'), r=.24)
    luna = dict(t='sol', d=(1.05, -1.05, -.98), c='#B4CCF6', k=1.05); bom = dict(t='punto', p=(-.1, 2.6, 3.2), c='#FFD694', k=1.35, r=5.2, g=1.2, radio=.05); ofi = dict(t='punto', p=(0, 1.9, Z0 - 1.0), c='#FFAE5E', k=1.3, r=5.5, g=1.1)
    L = {'deposito_azul': dict(amb=('#5870AC', '#3E4A84'), sombra='#403E84', luces=[luna, bom, ofi], linea='#0F1030')}; E.haces = {'deposito_azul': luna}; E.cielo = ('#7C9ADA', '#7C9ADA'); return E.cierra(), L
def estanteria(E, x, z0, z1, s, m, hie, T, r):
    g = lambda a: x + s * a
    with E.uno():
        for z in np.arange(z0, z1 + .1, 1.9): [E.caja(min(g(a), g(a + .05)), max(g(a), g(a + .05)), 0, 3.35, z - .025, z + .025, hie) for a in (.02, .5)]
        Y = (.12, .82, 1.45, 2.08, 2.7, 3.3)
        for y in Y: E.caja(min(g(0), g(.56)), max(g(0), g(.56)), y - .03, y, z0 - .05, z1 + .05, m)
    KS = ['c1', 'c2', 'c3', 'c4', 'c5', 'c6']; ci = [Liso(c) for c in ('#A98E86', '#8E8AA6', '#B09A92', '#7E86AC')]; tex = [Foto(T[k], .46, .33) for k in KS]
    for yi, y in enumerate(Y[:-1]):
        z = z0 + .1
        while z < z1 - .35:
            hueco = Y[yi + 1] - y - .1; k = r.random(); xc = g(.29)
            if k < .5:       # caja de cartón con rótulo
                w, h = r.uniform(.4, .52), min(hueco, r.uniform(.28, .46)); a, b = sorted((g(.05), g(.05 + r.uniform(.42, .47)))); E.caja(a, b, y, y + h, z, z + w, ci[r.integers(4)]); f = b if s > 0 else a; tt = tex[r.integers(6)]; q = [(f + s * .004, y + h * .5 - .14, z + w / 2 - .2 * 1), (f + s * .004, y + h * .5 - .14, z + w / 2 + .2), (f + s * .004, y + h * .5 + .14, z + w / 2 + .2), (f + s * .004, y + h * .5 + .14, z + w / 2 - .2)]
                if s < 0: q = [q[1], q[0], q[3], q[2]]
                E.quad(*q, Foto((tt.T[0] * 255), .4, .28)) if r.random() < .75 else None
                if r.random() < .35 and hueco - h > .16: E.caja(a + .04, b - .05, y + h, y + h + .13, z + .06, z + w - .08, ci[r.integers(4)])
                z += w + r.uniform(.03, .1)
            elif k < .72:       # frascos
                for j in range(r.integers(2, 4)): R = r.uniform(.06, .085); H = r.uniform(.17, .27); c = ['#8FB4C0', '#A9B08E', '#B79AA8'][r.integers(3)]; E.torno([(R * .9, y), (R, y + .02), (R, y + H * .8), (R * .75, y + H * .93), (R * .75, y + H)], Liso(c, brillo=.4), g(r.uniform(.3, .42)), 0, z + R, 13); z += R * 2 + .04
            elif k < .86:       # libros y carpetas
                for j in range(r.integers(4, 8)): w = r.uniform(.03, .06); h = min(hueco, r.uniform(.24, .36)); a, b = sorted((g(.1), g(.42))); E.caja(a, b, y, y + h, z, z + w, Liso(['#7E5A72', '#5A6E9A', '#8E7A6E', '#4E7480', '#8A6048'][r.integers(5)])); z += w + .004
                z += .05
            else:       # rarezas: jarrón, sombrerera, globo
                q = r.integers(3)
                if q == 0: E.torno([(.06, y), (.12, y + .12), (.13, y + .2), (.05, y + .32), (.07, y + .38)], Liso('#6E9AA6', brillo=.4), xc, 0, z + .15, 18)
                elif q == 1: E.torno([(.19, y), (.19, y + .2), (.2, y + .2), (.2, y + .27), (0, y + .27)], Liso('#A8747E'), xc, 0, z + .2, 22); z += .1
                else:
                    with E.uno(): E.torno([(.09, y), (.09, y + .02), (.015, y + .04), (.015, y + .1)], Metal('#B9904A'), xc, 0, z + .17, 12); E.bola(xc, y + .24, z + .17, .14, Liso('#5E8AA0', amp=.3))
                z += .36
LUGARES = dict(vestibulo=vestibulo, retratos=retratos, dinosaurio=dinosaurio, oficina=oficina, deposito=deposito)
