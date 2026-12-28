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
        for j in range(-int(W / d) - 1, int(W / d) + 1): x, y = j * d, desde + i * d; pi.cara([(x, y, 0), (x + d, y, 0), (x + d, y + d, 0), (x, y + d, 0)], a if (i + j) % 2 else b)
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
def _suelo(pi, W, y0, y1, d, a, b, ju=None):
    for i in range(int((y1 - y0) / d) + 1):
        for j in range(-int(W / d) - 1, int(W / d) + 1): x, y = j * d, y0 + i * d; pi.cara([(x, y, 0), (x + d, y, 0), (x + d, y + d, 0), (x, y + d, 0)], a if (i + j) % 2 else b)
def _fondo(c, x0, x1, y, z0, z1, m): c.cara([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], m)
def patio():
    """patio del colegio: cancha con lineas, edificio con ventanas, reja, arboles, banca y arco"""
    n0 = len(Malla.todas); pi = Cajas(); _suelo(pi, 26, -9, 13, 2., toon('#D98C5F', '#9A5A66'), toon('#D58659', '#955662')); li = toon('#F7E9D2', '#B79AA6')
    for y in (-2.2, 5.5): pi.caja(-14, 14, y, y + .09, 0, .004, li)
    for x in (-5.2, 5.2): pi.caja(x, x + .09, -9, 13, 0, .004, li)
    P = [(1.6 * math.cos(q), 3 + 1.6 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 41)]
    for (x0, y0), (x1, y1) in zip(P, P[1:]): k = .95; pi.cara([(x0 * k, 3 + (y0 - 3) * k, .005), (x0, y0, .005), (x1, y1, .005), (x1 * k, 3 + (y1 - 3) * k, .005)], li)
    pi.caja(-60, 60, 9.4, 33, 0, .06, toon('#8FB56A', '#557A62')); pi.cierra('piso')
    ci = Cajas(); _fondo(ci, -40, 40, 34, -2, 26, plano('#9FD3EE')); _fondo(ci, -40, 40, 33.8, -2, 7, plano('#CDE9F0'))
    for x, z, w in ((-12, 11, 5), (3, 13.5, 6.5), (14, 10, 4)):
        for dx, dz, r in ((0, 0, 1.), (.3, .10, .6), (-.32, .06, .5)): ci.caja(x + (dx - r / 2) * w, x + (dx + r / 2) * w, 33.4, 33.5, z + dz * w - r * .5, z + dz * w + r * .7, plano('#F6FBFA'))
    ci.cierra('cielo'); ed = Cajas(); mu, fr, vi, ma = toon('#F0CFA0', '#C09A92'), toon('#C9655A', '#8E4558'), toon('#7FB6CF', '#5B86A8'), toon('#F7F1E5', '#B9AEC6'); ed.caja(-9, 9.6, 12, 16, 0, 5.6, mu); ed.caja(-9.2, 9.8, 11.9, 16, 5.6, 5.95, fr); ed.caja(-9, 9.6, 11.94, 12, 2.75, 2.95, fr)
    for i in range(9):
        for z in (.95, 3.45):
            x = -8.3 + i * 2.0
            if i == 4 and z < 1: ed.caja(x - .15, x + 1.35, 11.9, 12, 0, 2.3, fr); ed.caja(x + .05, x + .55, 11.88, 12, .3, 2.0, vi); ed.caja(x + .65, x + 1.15, 11.88, 12, .3, 2.0, vi); continue
            ed.caja(x, x + 1.25, 11.92, 12, z, z + 1.35, ma); ed.caja(x + .09, x + .58, 11.88, 12, z + .09, z + 1.26, vi); ed.caja(x + .67, x + 1.16, 11.88, 12, z + .09, z + 1.26, vi)
    ed.cierra('edificio', 1.6); ob = Cajas(); tr, v1, v2, me, bl = toon('#8A5A48', '#5C3D4E'), toon('#7FB35E', '#4B7A5C'), toon('#94C46A', '#5C8C62'), toon('#8E9BB8', '#5F6990'), toon('#F7F1E5', '#B9AEC6')
    for x in np.arange(-14, 14.1, 2): ob.caja(x - .04, x + .04, 9.3, 9.38, 0, 1.5, me)
    for z in (.35, .9, 1.45): ob.caja(-14, 14, 9.32, 9.36, z, z + .05, me)
    for x in (-1.5, 1.5): ob.caja(x - .05, x + .05, 8.4, 8.5, 0, 2.1, bl)
    ob.caja(-1.55, 1.55, 8.4, 8.5, 2.05, 2.15, bl)
    for x, y in ((-4.6, 4.8), (4.7, 6.2)): ob.caja(x - .85, x + .85, y - .2, y + .2, .42, .48, toon('#C98A54', '#8E5850')); ob.caja(x - .85, x + .85, y + .16, y + .2, .6, .88, toon('#C98A54', '#8E5850')); [ob.caja(x + s * .65 - .04, x + s * .65 + .04, y - .16, y + .2, 0, .6, me) for s in (-1, 1)]
    for x, y in ((-7.2, 10.4), (6.6, 10.2), (11, 9.9), (-11.5, 10)): ob.caja(x - .16, x + .16, y - .16, y + .16, 0, 2.2, tr)
    ob.cierra('objetos', 1.8); V, F = _bola(16, 10)
    for x, y in ((-7.2, 10.4), (6.6, 10.2), (11, 9.9), (-11.5, 10)):
        for (dx, dy, dz, r), c in zip(((0, 0, 3.1, 1.25), (-.8, -.2, 2.6, .85), (.85, -.1, 2.7, .9)), (v1, v2, v1)): Malla('copa', V * r * [1, 1, .85] + [x + dx, y + dy, dz], F, [c], contorno=1.8, grueso=0, sombra=False, liso=True, color=LINEA)
    return Malla.todas[n0:]
def _bola(n=10, m=7):
    V = [(math.sin(b) * math.cos(a), math.sin(b) * math.sin(a), math.cos(b)) for b in np.linspace(.02, math.pi - .02, m) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    return np.array(V), np.array([(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(m - 1) for j in range(n)])
def casa():
    """sala de la casa de Xeno: sofa, ventana, cuadros, lampara, mesita del florero (el florero va aparte), puerta"""
    n0 = len(Malla.todas); W, L, H = 3.6, 4.4, 2.9; pi = Cajas(); a, b = toon('#C98F62', '#8A5A60'), toon('#C1875B', '#83555C')
    for i in range(int(2 * W / .24) + 1): x = -W + i * .24; pi.cara([(x, -7, 0), (x + .24, -7, 0), (x + .24, L, 0), (x, L, 0)], a if i % 2 else b)
    pi.caja(-1.9, 1.7, .5, 2.7, 0, .012, toon('#7E8FC4', '#525E96')); pi.caja(-1.75, 1.55, .65, 2.55, .012, .016, toon('#E8D3B0', '#A88E98')); pi.cierra('piso')
    pa = Cajas(); mu, zo, te = toon('#F0D9B8', '#B99A9E'), toon('#F7F1E5', '#B9AEC6'), toon('#E3D2BE', '#A896A4'); _fondo(pa, -W, W, L, 0, H, toon('#F0D9B8', '#E3C6AE')); pa.cara([(-W, -7, 0), (-W, L, 0), (-W, L, H), (-W, -7, H)], mu); pa.cara([(W, L, 0), (W, -7, 0), (W, -7, H), (W, L, H)], mu); pa.cara([(-W, -7, H), (-W, L, H), (W, L, H), (W, -7, H)], te); pa.caja(-W, W, L - .03, L, 0, .14, zo); pa.cierra('paredes')
    ob = Cajas(); so, sc, ma, no = toon('#5FA08E', '#3B6A72'), toon('#73B4A0', '#467A80'), toon('#A8683F', '#6E4048'), plano('#2F3F78')
    ob.caja(-2.1, .5, L - 1.15, L - .15, .12, .46, so); ob.caja(-2.1, .5, L - .45, L - .12, .46, 1.0, so); [ob.caja(x, x + .28, L - 1.18, L - .12, .12, .66, so) for x in (-2.3, .42)]; [ob.caja(x, x + 1.18, L - 1.12, L - .45, .46, .58, sc) for x in (-2.0, -.78)]; ob.caja(-1.95, -1.55, L - .62, L - .42, .58, .95, toon('#F2C04E', '#B07A4C'))
    ob.caja(1.15, 1.95, L - .55, L - .1, .70, .76, ma); [ob.caja(x, x + .06, L - .5, L - .15, 0, .70, ma) for x in (1.2, 1.84)]
    ob.caja(-1.6, .2, L - .05, L - .01, 1.35, 2.5, zo); ob.caja(-1.5, -.74, L - .07, L - .01, 1.45, 2.4, no); ob.caja(-.66, .1, L - .07, L - .01, 1.45, 2.4, no); ob.caja(-.42, -.2, L - .08, L - .01, 2.02, 2.24, plano('#FFF3C8'))
    for x in (-1.85, .2): ob.caja(x, x + .28, L - .12, L - .02, 1.1, 2.62, toon('#D9705F', '#97465A'))
    for x, z, w, c in ((1.2, 1.55, .3, '#7FB2D9'), (1.62, 1.75, .34, '#F2A65E'), (-3.0, 1.6, .5, '#94C46A')): ob.caja(x, x + w, L - .05, L - .01, z, z + w * 1.15, ma); ob.caja(x + .04, x + w - .04, L - .06, L - .01, z + .04, z + w * 1.15 - .04, toon(c, '#7A6A98'))
    ob.caja(2.45, 3.35, L - .06, L, 0, 2.2, ma); ob.caja(2.53, 3.27, L - .08, L, .08, 2.12, toon('#C98A54', '#8E5850')); ob.caja(-3.1, -2.98, L - .6, L - .48, 0, 1.45, ma); ob.caja(-3.28, -2.8, L - .78, L - .3, 1.4, 1.75, plano('#FFE2A0'))
    ob.cierra('muebles', 2.); return Malla.todas[n0:]
def gimnasio():
    """gimnasio lleno: cancha de madera, gradas con siluetas, banderines, ventanas altas y focos. El tablero que cae va aparte (utileria.tablero)"""
    n0 = len(Malla.todas); W, L, H = 8.5, 10., 6.6; pi = Cajas(); a, b = toon('#D9A066', '#96656A'), toon('#D19759', '#8E5F64')
    for i in range(int(2 * W / .5) + 1): x = -W + i * .5; pi.cara([(x, -9, 0), (x + .5, -9, 0), (x + .5, L, 0), (x, L, 0)], a if i % 2 else b)
    li = toon('#F7F1E5', '#B9A6B6'); ro = toon('#C9554E', '#84384F'); pi.caja(-W, W, 4.6, 4.7, 0, .004, li); pi.caja(-W, W, -3.4, -3.3, 0, .004, li)
    P = [(1.8 * math.cos(q), .8 + 1.8 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 49)]
    for (x0, y0), (x1, y1) in zip(P, P[1:]): k = .95; pi.cara([(x0 * k, .8 + (y0 - .8) * k, .005), (x0, y0, .005), (x1, y1, .005), (x1 * k, .8 + (y1 - .8) * k, .005)], ro)
    pi.cierra('piso'); pa = Cajas(); mu = toon('#8FA6C9', '#5F6FA0'); _fondo(pa, -W, W, L, 0, H, toon('#8FA6C9', '#8497BE')); pa.cara([(-W, -9, 0), (-W, L, 0), (-W, L, H), (-W, -9, H)], mu); pa.cara([(W, L, 0), (W, -9, 0), (W, -9, H), (W, L, H)], mu); pa.cara([(-W, -9, H), (-W, L, H), (W, L, H), (W, -9, H)], toon('#6A7299', '#545A86')); pa.cierra('paredes')
    ob = Cajas(); g1, g2, vi, vg = toon('#E2B27A', '#A07270'), toon('#B9835C', '#77505C'), plano('#FFF0C4'), toon('#4A4F7C', '#363A64')
    for k in range(5): y = 5.6 + k * .8; ob.caja(-W + .3, W - .3, y, y + .8, 0, .38 * (k + 1), g1 if k % 2 else g2); ob.caja(-W + .3, W - .3, y - .02, y + .1, .38 * (k + 1) - .05, .38 * (k + 1) + .01, li)
    for x in np.arange(-7.4, 7.5, 2.1): ob.caja(x, x + 1.5, L - .05, L - .01, 4.3, 5.7, vi); ob.caja(x + .72, x + .78, L - .08, L - .01, 4.3, 5.7, vg)
    for y in np.arange(-6, L, 2.6): ob.caja(-W, W, y, y + .16, H - .35, H - .1, vg)
    for x in (-5.4, -1.8, 1.8, 5.4): ob.caja(x - .3, x + .3, 3.4, 4.0, H - .75, H - .4, plano('#FFF8DC'))
    for i in range(24): x = -W + .4 + i * .7; ob.cara([(x, L - .3, 4.0), (x + .5, L - .3, 4.0), (x + .27, L - .3, 3.5), (x + .23, L - .3, 3.5)][::-1], toon(('#E2A33C', '#C9554E', '#5FA58C')[i % 3], '#6A5A8C'))
    ob.cierra('gradas', 1.6, sombra=False); V, F = _bola(9, 6); R = np.random.default_rng(3); gv, gf, gm, n = [], [], [], 0; C = [toon(c, s) for c, s in (('#6E78A8', '#525A8A'), ('#8A6E9E', '#665282'), ('#5F8FA0', '#486C84'), ('#A87A84', '#7C586E'))]
    for k in range(5):
        for x in np.arange(-W + .7, W - .5, .62):
            if (k == 0 and abs(x) < 1.6) or R.random() < .08: continue
            q, z, y, h = x + R.uniform(-.08, .08), .38 * (k + 1), 5.95 + k * .8, R.uniform(.92, 1.1); m = int(R.integers(4))
            for e, o in (([.21, .16, .34 * h], [q, y, z + .30]), ([.135, .13, .155], [q, y - .02, z + .78 * h])): gv.append(V * e + o); gf.append(F + n); n += len(V); gm += [m] * len(F)
    Malla('publico', np.concatenate(gv), np.concatenate(gf), C, idm=np.array(gm), contorno=1.2, grueso=0, sombra=False, liso=True, color=LINEA); return Malla.todas[n0:]
