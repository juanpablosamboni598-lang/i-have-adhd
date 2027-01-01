"""Objetos sueltos y repeticiones comunes: jugo, pizza, gotas, cordon, flecha de tiza."""
from base import *; import random
from fondos import Cajas
def rot(x=0, y=0, z=0): return euler(x, y, z)
class Objeto:
    """malla rigida que se coloca en cada cuadro con pon(posicion, giro, escala)"""
    def __init__(s, V, F, mats, idm=None, contorno=1.6, grueso=1.4, liso=False, nombre='objeto'): s.V0 = np.asarray(V, float); s.m = Malla(nombre, s.V0, np.asarray(F), mats, idm=idm, contorno=contorno, grueso=grueso, liso=liso)
    def pon(s, p, R=None, k=1.): s.m.pon((s.V0 * k) @ (np.eye(3) if R is None else R).T + np.asarray(p, float)); return s
    def fuera(s): return s.pon((0, -60, 0))
def jugo():
    c = Cajas(); c.caja(-.045, .045, -.03, .03, -.07, .07, toon('#F2933B', '#B0564A')); c.caja(-.0455, .0455, -.0305, .0305, -.025, .03, toon('#FFF3D8', '#C4AFC0')); c.caja(-.0458, .0458, -.0308, .0308, -.012, .016, toon('#4FA35F', '#2B6650')); c.caja(.012, .020, -.004, .004, .07, .15, toon('#FFFFFF', '#B9AEC6')); return Objeto(c.V, c.F, c.mats, np.array(c.M), nombre='jugo')
def pizza():
    P = [(-.085, .07)] + [(-.085 + .17 * t, .07 + .02 * math.sin(math.pi * t)) for t in (.25, .5, .75)] + [(.085, .07), (0, -.12)]; n = len(P); V = [(x, y, z) for y in (-.008, .008) for x, z in P]; F = [(i, i + 1, n - 1, -1) for i in range(n - 2)] + [(n + n - 1, n + i + 1, n + i, -1) for i in range(n - 2)] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]; o = Objeto(V, F, [toon('#F7C948', '#B97A3A')], nombre='pizza')
    c = Cajas(); c.caja(-.095, .095, -.016, .016, .062, .098, toon('#C9702E', '#7E4030')); 
    for x, z in ((-.03, .03), (.032, .035), (0, -.03)): c.caja(x - .014, x + .014, -.012, .012, z - .014, z + .014, toon('#C4392F', '#7E2433'))
    q = Objeto(c.V, c.F, c.mats, np.array(c.M), nombre='pizza borde'); f = o.pon
    def pon(p, R=None, k=1.): f(p, R, k); q.pon(p, R, k); return o
    o.pon = pon; return o
def bola(n=10, m=7):
    V = [(math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a)) for a in np.linspace(0, math.pi, m) for b in np.linspace(0, 2 * math.pi, n, endpoint=False)]; F = tubo_caras(m, n); V = np.array(V); return V, F if (normales(V, F) * V).sum() > 0 else F[:, ::-1]
class Gotas:
    """salpicadura: n gotas que salen de un punto y caen; las `pegadas` quedan en la cara de alguien"""
    def __init__(s, n=16, color=('#F2A33B', '#C06A3E'), semilla=2):
        V, F = bola(); s.r = random.Random(semilla); s.g = [(Objeto(V, F, [toon(*color)], contorno=1.2, grueso=1., liso=True, nombre='gota'), s.r.uniform(.010, .030), np.array([s.r.uniform(-1, 1), s.r.uniform(-1.1, .3), s.r.uniform(.1, 1.5)])) for _ in range(n)]
    def pon(s, p, t, fuerza=1.5):
        for o, r, v in s.g:
            if t <= 0: o.fuera(); continue
            q = np.asarray(p, float) + v * fuerza * t + np.array([0, 0, -4.9 * t * t]); q[2] = max(q[2], .012); R = np.diag([1, 1, 1 + 1.2 * max(0, 1 - 4 * t)]) if q[2] > .02 else np.diag([1.5, 1.5, .35]); o.pon(q, R, r)
    def fuera(s): [o.fuera() for o, *_ in s.g]
class Manchas:
    """manchas de jugo pegadas a la cabeza de un personaje"""
    def __init__(s, p, sitios, color=('#F2A33B', '#C06A3E')):
        V, F = bola(14, 9); s.p = p; s.g = []
        for x, z, r in sitios:
            h = p.cara.proyecta([(p.crc[0] + x, -1, p.crc[2] + z)], (0, 1, 0), 0.); q = (p.cara.R[h[0][0]] * h[1][0][:, None]).sum(0); s.g.append((Objeto(V * [1, .22, 1.25], F, [toon(*color, tercero='#FFD27A', corte3=.93)], contorno=1., grueso=0, liso=True, nombre='mancha'), q, r))
    def pon(s, si=True, cae=0.):
        M = s.p.M[HUESO['head']]
        for i, (o, q, r) in enumerate(s.g): o.pon(M[:, :3] @ (q + [0, -.002, -cae * .007 * (1 + i % 3)]) + M[:, 3], M[:, :3] @ np.diag([1, 1, 1 + cae * .35 * (1 + i % 2)]), r) if si else o.fuera()
class Cordon:
    """cordon suelto de la bota derecha: cuelga del empeine y se arrastra por el piso"""
    def __init__(s, p, r=.0046):
        s.p, s.r = p, r; h = p.c.H[HUESO['foot.R']]; s.a = np.array([h[0] - .012, h[1] - .085, h[2] + .035]); s.m = [Malla('cordon suelto', tubo(np.linspace((0, -60, 0), (0, -60, 1), 26), np.full(26, r), 8), tubo_caras(26, 8), [toon('#FBF7F2', '#B9AECB')], contorno=1.4, grueso=1.2) for _ in range(2)]
    def pon(s, t=0., alza=0., piso=0.):
        A = aplica(s.p.M, 'foot.R', s.a); d = aplica(s.p.M, 'foot.R', s.a + [0, -.1, 0]) - A; d = unit([d[0], d[1], 0]); l = np.array([-d[1], d[0], 0])
        for m, sg, L in zip(s.m, (1, -1), (.20, .13)):
            w = .012 * math.sin(t * 6 + sg); h = max(.02, A[2] - piso); e = lambda x, y, z: [*(A + l * sg * x + d * y)[:2], z]; P = [A, A + l * sg * .025 + [0, 0, .016], A + l * sg * .052 + d * .008 + [0, 0, -.004], e(.066, .018, piso + h * .55), e(.074, .030, piso + h * .22), e(.090, .044, piso + .016 + alza), e(.10 + L * .30, .052 + w, piso + .008 + alza), e(.10 + L * .62, .020 + w, piso + .008), e(.10 + L, .075 - w, piso + .008)]
            P = remuestrea(np.array(P), 26); V = tubo(P, np.r_[np.full(23, s.r), s.r * 1.25, s.r * 1.25, s.r * .9], 8); m.pon(V)
    def fuera(s): [m.pon(m.V * 0 + [0, -60, 0]) for m in s.m]
def _cosa(c, nombre, **k): return Objeto(c.V, c.F, c.mats, np.array(c.M), nombre=nombre, **k)
def tablero():
    """marcador gigante del gimnasio, 3,2 x 1,5 m; el origen es el centro de abajo"""
    c = Cajas(); a, b, l, r = toon('#3A3F6E', '#24274C'), toon('#C9554E', '#84384F'), plano('#FFD873'), plano('#FF6B5A'); c.caja(-1.6, 1.6, -.22, .22, 0, 1.5, a); c.caja(-1.66, 1.66, -.26, .26, 1.42, 1.56, b); c.caja(-1.66, 1.66, -.26, .26, -.04, .08, b); c.caja(-.06, .06, -.05, .05, 1.5, 1.75, a)
    S = ('abcdef', 'bc', 'abged', 'abgcd')
    def dig(x, n):
        w, h, e = .22, .27, .05; Q = dict(a=(0, w, 2 * h - e, 2 * h), g=(0, w, h - e / 2, h + e / 2), d=(0, w, 0, e), f=(0, e, h, 2 * h), b=(w - e, w, h, 2 * h), e=(0, e, 0, h), c=(w - e, w, 0, h))
        for q in S[n]: x0, x1, z0, z1 = Q[q]; c.caja(x + x0, x + x1, -.24, -.22, .45 + z0, .45 + z1, l)
    dig(-1.25, 0); dig(-.88, 3); dig(.62, 0); dig(1.0, 3); [c.caja(-.05, .05, -.24, -.22, z, z + .1, r) for z in (.55, .82)]
    for x in (-1.25, .62): c.caja(x, x + .6, -.24, -.22, 1.14, 1.2, r)
    return _cosa(c, 'tablero', contorno=2.4, grueso=2.)
def _losa(P, y0, y1): n = len(P); V = [(x, y0, z) for x, z in P] + [(x, y1, z) for x, z in P] + [(0, y0, 0), (0, y1, 0)]; return V, [(2 * n, (i + 1) % n, i, -1) for i in range(n)] + [(2 * n + 1, n + i, n + (i + 1) % n, -1) for i in range(n)] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
def chancla():
    """sandalia: suela en forma de pie y dos tiras en V"""
    q = np.linspace(0, 2 * math.pi, 26, endpoint=False); P = [((.047 + .012 * math.sin(a) - .010 * math.exp(-((math.sin(a) + .25) / .3) ** 2)) * math.cos(a), .135 * math.sin(a)) for a in q]; V, F = _losa(P, -.010, .014); o = Objeto(V, F, [toon('#E0527A', '#8E3462')], nombre='chancla')
    V2, F2 = _losa([(x * .86, z * .92) for x, z in P], -.0135, -.009); o2 = Objeto(V2, F2, [toon('#F7A9BE', '#A8627E')], contorno=.8, grueso=0, nombre='plantilla'); t = [Objeto(tubo(remuestrea(np.array([(0, -.012, .075), (s * .022, -.040, .045), (s * .046, -.034, .0), (s * .050, -.006, -.035)]), 12), np.full(12, .0085), 6), tubo_caras(12, 6), [toon('#F7C948', '#B97A3A')], contorno=1., grueso=.8, nombre='tira') for s in (-1, 1)]; f = o.pon
    def pon(p, R=None, k=1.): f(p, R, k); [x.pon(p, R, k) for x in (o2, *t)]; return o
    o.pon = pon; return o
class Curita:
    """curita en la rodilla izquierda de Sofia, por encima del pantalon"""
    def __init__(s, p):
        c = Cajas(); c.caja(-.050, .050, -.004, .004, -.017, .017, toon('#F2B98A', '#B07A72')); c.caja(-.017, .017, -.006, .004, -.015, .015, toon('#FBE3CC', '#C49E98')); s.o = _cosa(c, 'curita', contorno=1.1); s.p = p; s.h = p.c.H[HUESO['lowerleg01.L']] + np.array([.0, -.078, -.02])
    def __call__(s, E, no): M = s.p.M[HUESO['lowerleg01.L']]; s.o.fuera() if no else s.o.pon(M[:, :3] @ s.h + M[:, 3], M[:, :3] @ rot(0, 28, 0), 1.25)
def florero():
    A_ = np.linspace(0, 2 * math.pi, 12, endpoint=False); R = [(.045, 0), (.075, .05), (.085, .11), (.06, .18), (.038, .22), (.055, .25)]; V = [(r * math.cos(a), r * math.sin(a), z) for r, z in R for a in A_]; F = np.array([(i * 12 + j, i * 12 + (j + 1) % 12, (i + 1) * 12 + (j + 1) % 12, (i + 1) * 12 + j) for i in range(5) for j in range(12)])
    o = Objeto(V, F, [toon('#5E8FD0', '#3C5796'), toon('#F7F1E5', '#B9AEC6')], idm=np.array([1 if i == 2 else 0 for i in range(5) for _ in range(12)]), nombre='florero', liso=True); c = Cajas()
    for x, y, h, k in ((-.05, 0, .42, '#E0527A'), (.05, .02, .46, '#F7C948'), (0, -.03, .52, '#FFFFFF')): c.caja(x * .4 - .004, x * .4 + .004, y - .004, y + .004, .2, h, toon('#5E9A56', '#3C6A5C')); c.caja(x - .035, x + .035, y - .02, y + .02, h - .03, h + .035, toon(k, '#A05A7E')); c.caja(x - .014, x + .014, y - .026, y - .02, h - .01, h + .014, toon('#F2933B', '#B0564A'))
    q = _cosa(c, 'flores'); f = o.pon
    def pon(p, R=None, k=1.): f(p, R, k); q.pon(p, R, k); return o
    o.pon = pon; return o
class Trozos:
    """pedazos que saltan desde un punto (florero, astillas)"""
    def __init__(s, n=16, colores=(('#5E8FD0', '#3C5796'), ('#F7F1E5', '#B9AEC6')), k=.05, semilla=4):
        r = s.r = random.Random(semilla); s.g = []
        for i in range(n): a = [r.uniform(.5, 1.) * k for _ in range(3)]; V = [(-a[0], 0, -a[2]), (a[0], .006, -a[2] * .6), (a[1] * .3, 0, a[2]), (-a[0], .012, -a[2]), (a[0], .018, -a[2] * .6), (a[1] * .3, .012, a[2])]; s.g.append((Objeto(V, [(0, 1, 2, -1), (5, 4, 3, -1), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], [toon(*colores[i % len(colores)])], contorno=1.2, grueso=.8, nombre='trozo'), np.array([r.uniform(-1, 1), r.uniform(-1, .5), r.uniform(.3, 1.6)]), r.uniform(200, 700)))
    def pon(s, p, t, fuerza=1.2, piso=0.):
        for o, v, g in s.g:
            if t <= 0: o.fuera(); continue
            tc = (v[2] * fuerza + math.sqrt((v[2] * fuerza) ** 2 + 19.6 * max(0, p[2] - piso))) / 9.8; q = min(t, tc); x = np.asarray(p, float) + v * fuerza * q + [0, 0, -4.9 * q * q]; x[2] = max(x[2], piso + .012); o.pon(x, rot(90 if t >= tc else g * q, g * .7 * q, g * .3 * tc))
    def fuera(s): [o.fuera() for o, *_ in s.g]
def balon():
    V, F = bola(16, 12); n = np.arange(len(F)); return Objeto(V * .11, F, [toon('#F7F1E5', '#A99CBC'), toon('#C9554E', '#84384F')], idm=((n // 16 // 3 + (n % 16) // 4) % 2).astype(int), liso=True, nombre='balon')
def cable():
    """cable recto entre dos puntos: pon2(a, b)"""
    m_ = Malla('cable', tubo(np.linspace((0, -60, 0), (0, -60, 1), 8), np.full(8, .012), 6), tubo_caras(8, 6), [toon('#2F3358', '#1E2142')], contorno=1., grueso=.8)
    class C: pon2 = staticmethod(lambda a, b: m_.pon(tubo(remuestrea(np.array([a, b], float), 8), np.full(8, .012), 6))); fuera = staticmethod(lambda: C.pon2((0, -60, 0), (0, -60, 1)))
    return C
def balon_roto():
    """el mismo balon, desinflado: aplastado por arriba y con un hundido"""
    V, F = bola(20, 14); n = np.arange(len(F)); h = np.exp(-((V[:, 0] - .15) ** 2 + (V[:, 1] + .1) ** 2) / .28) * (V[:, 2] > 0); q = V * [1.12, 1.05, .74]; q[:, 2] -= .62 * h; q[:, 0] += .05 * np.sin(5 * V[:, 2]); return Objeto(q * .125, F, [toon('#F7F1E5', '#A99CBC'), toon('#C9554E', '#84384F')], idm=((np.abs(V[F].mean(1)[:, 0]) > .78) | (V[F].mean(1)[:, 2] < -.55)).astype(int), liso=True, nombre='balon roto')
class Lagrimas:
    """dos lagrimas que bajan por las mejillas de un personaje de cabeza lisa"""
    def __init__(s, p):
        V, F = bola(12, 9); V = V * np.c_[np.ones(len(V)), np.full(len(V), .45), 1 + .55 * (V[:, 2] > 0)]; s.p = p; s.g = [(Objeto(V, F, [toon('#8FD3F2', '#5E9CD0', tercero='#FFFFFF', corte3=.9)], contorno=.9, grueso=.7, liso=True, nombre='lagrima'), sg, f) for sg in (-1, 1) for f in (0., .5)]
    def pon(s, t):
        M = s.p.M[HUESO['head']]
        for o, sg, f in s.g:
            k = (t * .55 + f + .13 * sg) % 1; q = s.p.punto(sg * (19 + 3 * k), -12 - 30 * k, .004); o.pon(M[:, :3] @ q + M[:, 3], M[:, :3], .0135 * min(1, 5 * k, 6 * (1 - k)) + 1e-5)
    def fuera(s): [o.fuera() for o, *_ in s.g]
