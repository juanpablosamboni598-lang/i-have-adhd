"""Fondos propios en 3D con el mismo sombreado de los personajes. Metros; el piso esta en z=0 y el pasillo se aleja hacia +Y."""
from base import *
LINEA = '#3A2A4E'
class Cajas:
    """junta muchas cajas en una sola malla (rapido)"""
    def __init__(s): s.V, s.F, s.M, s.mats = [], [], [], []
    def mat(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def caja(s, x0, x1, y0, y1, z0, z1, m):
        k = len(s.V); s.V += [(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
        s.F += [tuple(k + i for i in q) for q in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]; s.M += [s.mat(m)] * 6
    def cara(s, P, m): k = len(s.V); s.V += list(P); s.F.append(tuple(range(k, k + 4))); s.M.append(s.mat(m))
    def cierra(s, nombre, linea=0., sombra=False): return Malla(nombre, np.array(s.V, float), np.array(s.F), s.mats, idm=np.array(s.M), contorno=linea, grueso=0, sombra=sombra, liso=False, color=LINEA)
def pasillo(largo=13., ancho=1.55, alto=3.1, desde=-4.):
    """pasillo de colegio: casilleros, baldosas, luz de ventana en el piso, lamparas y puerta al fondo"""
    n0 = len(Malla.todas); W = ancho; pi = Cajas(); a, b = toon('#C3BCD2', '#81789F'), toon('#ADA4C2', '#6F668F'); luz = toon('#F3E3C6', '#A48FAE'); d = .62
    for i in range(int((largo - desde) / d) + 1):
        for j in range(-3, 3): x, y = j * d, desde + i * d; pi.cara([(x, y, 0), (x + d, y, 0), (x + d, y + d, 0), (x, y + d, 0)], a if (i + j) % 2 else b)
    for y in (-.9, 1.6, 4.1, 6.6, 9.1): pi.cara([(-.95, y, .002), (.75, y + .75, .002), (.75, y + 1.75, .002), (-.95, y + 1.0, .002)], luz)
    ju = toon('#8F86AB', '#5F5682')                                       # juntas de las baldosas
    for i in range(int((largo - desde) / d) + 1): y = desde + i * d; pi.cara([(-W, y - .005, .003), (W, y - .005, .003), (W, y + .005, .003), (-W, y + .005, .003)], ju)
    for j in range(-2, 3): pi.cara([(j * d - .004, desde, .003), (j * d + .004, desde, .003), (j * d + .004, largo, .003), (j * d - .004, largo, .003)], ju)
    pi.cierra('piso')
    pa = Cajas(); mu = toon('#CFC7DA', '#A59BBC'); fr = toon('#6A5C92', '#54487A'); te = toon('#A29AB8', '#7F779A')
    pa.cara([(-W, desde, 0), (-W, largo, 0), (-W, largo, alto), (-W, desde, alto)], mu); pa.cara([(W, largo, 0), (W, desde, 0), (W, desde, alto), (W, largo, alto)], mu); pa.cara([(-W, desde, alto), (-W, largo, alto), (W, largo, alto), (W, desde, alto)], te)
    for sg in (-1, 1): x = sg * W; pa.caja(min(x, x - sg * .02), max(x, x - sg * .02), desde, largo, 2.32, 2.42, fr)
    pa.cierra('paredes')
    # casilleros
    ca = Cajas(); c1, c2, os_, me, bo = toon('#7388BE', '#50619A'), toon('#677BB1', '#48588E'), plano('#2C2650'), toon('#E6D9C4', '#9A8CA6'), toon('#5A6AA0', '#3E4A7C'); w = .44; det = Cajas()
    for sg in (-1, 1):
        for i in range(int((largo - desde) / w) - 2):
            y = desde + i * w
            if sg < 0 and 2.2 < y < 3.4: continue                       # hueco de una puerta de aula
            x0, x1 = sorted((sg * W, sg * (W - .16))); ca.caja(x0, x1, y + .008, y + w - .008, .10, 2.06, c1 if (i * 7 + (sg > 0)) % 3 else c2); xf = sg * (W - .163); f = lambda y0, y1, z0, z1, m: det.cara([(xf, y0, z0), (xf, y1, z0), (xf, y1, z1), (xf, y0, z1)][::-sg], m)
            for z in (1.86, 1.82, 1.78, .36, .32): f(y + .12, y + w - .12, z, z + .014, os_)
            f(y + w - .10, y + w - .065, 1.02, 1.17, me); f(y + .15, y + .29, 1.56, 1.62, me)
        x0, x1 = sorted((sg * W, sg * (W - .13))); ca.caja(x0, x1, desde, largo, 0, .10, bo)
    so = toon('#B9A6C4', '#7C6A9C'); xl = W - .1645                        # sol de la ventana sobre los casilleros de la derecha
    for y in (-.2, 2.3, 4.8, 7.3): det.cara([(xl, y + .95, .35), (xl, y, .35), (xl, y + .35, 1.75), (xl, y + 1.30, 1.75)], so)
    ca.cierra('casilleros', 2.2); det.cierra('detalles')
    # puerta de aula, carteles, lamparas, fondo
    ob = Cajas(); na, vi, bl = toon('#D98F55', '#A25E4E'), plano('#FFE7B8'), toon('#F7F1E5', '#B9AEC6'); ob.caja(-W - .02, -W + .05, 2.28, 3.36, 0, 2.2, na); ob.caja(-W, -W + .06, 2.55, 3.1, 1.25, 1.95, vi)
    for sg, y, z, c in ((1, .55, 2.58, '#E2A33C'), (1, 2.9, 2.56, '#C95F5A'), (-1, 1.0, 2.57, '#5FA58C'), (-1, 5.2, 2.56, '#E2A33C')): xa = sg * (W - .012); P = lambda h, e, m: ob.cara([(xa - sg * e, y - h * .8, z - h), (xa - sg * e, y + h * .8, z - h), (xa - sg * e, y + h * .8, z + h), (xa - sg * e, y - h * .8, z + h)][::-sg], m); P(.17, 0, bl); P(.11, .004, toon(c, '#8A5A78'))
    ob.caja(-W + .16, -W + .44, 1.15, 1.45, 0, .40, toon('#D9A23C', '#94603F')); ob.caja(-W + .42, -W + .50, 1.19, 1.41, .04, .22, toon('#C28A2E', '#7E4E38'))      # mochila en el piso
    ob.caja(W - .02, W, 1.55, 2.45, 2.44, 2.96, toon('#8C5A62', '#6A4258'))                                 # cartelera
    for k, (y, z, c) in enumerate(((1.62, 2.52, '#F7F1E5'), (1.92, 2.60, '#8FC1A9'), (2.18, 2.50, '#F2C879'))): ob.cara([(W - .024, y + .22, z), (W - .024, y, z), (W - .024, y, z + .28), (W - .024, y + .22, z + .28)], toon(c, '#A08AA8'))
    for y in np.arange(desde + 1, largo, 2.4): ob.caja(-.28, .28, y, y + 1.1, alto - .06, alto - .01, plano('#FFF6DF'))
    ob.caja(.98, 1.36, 3.3, 3.68, 0, .72, toon('#C95F5A', '#8A3F58'))                                  # cesto
    ob.cierra('objetos', 2.2, sombra=False); fo = Cajas(); L = largo - .02; fo.cara([(-W, L, 0), (W, L, 0), (W, L, alto), (-W, L, alto)], toon('#D8CEDF', '#D8CEDF')); fo.caja(-.95, .95, L - .06, L - .02, .05, 2.5, plano('#FFEFC4'))
    for x in (-.97, -.03, .91): fo.caja(x, x + .06, L - .10, L - .05, 0, 2.55, toon('#8C5A62', '#6A4258'))
    for z in (1.0, 2.5): fo.caja(-.97, .97, L - .10, L - .05, z, z + .06, toon('#8C5A62', '#6A4258'))
    fo.cierra('final', 1.5); return Malla.todas[n0:]
