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
def cafeteria(ancho=3.4, prof=6.5, alto=3.2):
    """cafeteria: mesas con bancos, ventanal calido a la izquierda, barra con vitrina al fondo, lamparas, bandejas"""
    n0 = len(Malla.todas); W = ancho; pi = Cajas(); a, b, luz = toon('#D9C2A6', '#A38488'), toon('#CDB295', '#96777F'), toon('#FFE9C0', '#B7979A'); d = .7
    for i in range(-6, int(prof / d) + 1):
        for j in range(-5, 5): x, y = j * d, i * d; pi.cara([(x, y, 0), (x + d, y, 0), (x + d, y + d, 0), (x, y + d, 0)], a if (i + j) % 2 else b)
    for y in (-1.6, .6, 2.8): pi.cara([(-2.6, y, .002), (.5, y + 1.1, .002), (.5, y + 2.2, .002), (-2.6, y + 1.3, .002)], luz)
    ju = toon('#A98C82', '#7C6068')
    for i in range(-6, int(prof / d) + 1): pi.cara([(-W, i * d - .005, .003), (W, i * d - .005, .003), (W, i * d + .005, .003), (-W, i * d + .005, .003)], ju)
    pi.cierra('piso'); pa = Cajas(); mu, zo = toon('#EBD3B4', '#C19C94'), toon('#7FA59A', '#577680'); pa.cara([(-W, prof, 0), (W, prof, 0), (W, prof, alto), (-W, prof, alto)], toon('#EBD3B4', '#EBD3B4')); pa.cara([(-W, -4, 0), (-W, prof, 0), (-W, prof, alto), (-W, -4, alto)], mu); pa.cara([(W, prof, 0), (W, -4, 0), (W, -4, alto), (W, prof, alto)], mu); pa.cara([(-W, -4, alto), (-W, prof, alto), (W, prof, alto), (W, -4, alto)], toon('#BFA79E', '#9E8688'))
    for x0, x1 in ((-W, -W + .02), (W - .02, W)): pa.caja(x0, x1, -4, prof, 0, 1.0, zo)
    pa.caja(-W, W, prof - .02, prof, 0, 1.0, zo); pa.cierra('paredes')
    ob = Cajas(); ma, me, tu, vi = toon('#C98A54', '#8E5850'), toon('#E8B57A', '#A87762'), toon('#6A6486', '#47406A'), plano('#FFF3D2')
    for y in (-.6, 1.5, 3.6): ob.caja(-W, -W + .05, y, y + 1.6, 1.15, 2.75, ma); ob.caja(-W, -W + .06, y + .08, y + .77, 1.23, 2.67, vi); ob.caja(-W, -W + .06, y + .83, y + 1.52, 1.23, 2.67, vi)
    def mesa(cx, cy):
        ob.caja(cx - .75, cx + .75, cy - .36, cy + .36, .72, .77, me)
        for s in (-1, 1): ob.caja(cx - .72, cx + .72, cy + s * .62 - .13, cy + s * .62 + .13, .42, .46, me); ob.caja(cx + s * .55 - .03, cx + s * .55 + .03, cy - .60, cy + .60, .40, .43, tu); ob.caja(cx + s * .55 - .03, cx + s * .55 + .03, cy - .04, cy + .04, 0, .72, tu)
        ob.caja(cx - .45, cx - .12, cy - .14, cy + .12, .77, .79, toon('#D9584F', '#93394B')); ob.caja(cx - .35, cx - .22, cy - .06, cy + .06, .79, .87, toon('#F7F1E5', '#B9AEC6')); ob.caja(cx + .20, cx + .27, cy - .03, cy + .04, .77, .93, toon('#7FB2D9', '#4F6FA0'))
    for q in ((-1.75, 2.0), (1.75, 2.0), (-1.75, 4.1), (.35, 4.1), (2.35, 4.1)): mesa(*q)
    ob.caja(-1.9, 1.9, prof - .75, prof - .1, 0, 1.05, zo); ob.caja(-1.95, 1.95, prof - .8, prof - .05, 1.05, 1.10, me); ob.caja(-1.7, 1.7, prof - .55, prof - .12, 1.12, 1.55, toon('#C7DCE0', '#94A9C0'))
    ob.caja(-1.2, 1.2, prof - .05, prof - .02, 1.95, 2.65, toon('#4A4468', '#4A4468'))
    for k, w in enumerate((.8, .55, .7, .45)): ob.caja(-1.0, -1.0 + w, prof - .06, prof - .04, 2.48 - k * .13, 2.515 - k * .13, plano('#EDE4DA')); ob.caja(.3, .3 + w * .8, prof - .06, prof - .04, 2.48 - k * .13, 2.515 - k * .13, plano('#F2C879'))
    for x in (-1.6, 0, 1.6):
        for y in (1.2, 3.6): ob.caja(x - .01, x + .01, y - .01, y + .01, 2.55, alto, tu); ob.caja(x - .2, x + .2, y - .2, y + .2, 2.42, 2.56, toon('#D9584F', '#93394B')); ob.caja(x - .15, x + .15, y - .15, y + .15, 2.40, 2.42, vi)
    ob.cierra('objetos', 2.2); return Malla.todas[n0:]
