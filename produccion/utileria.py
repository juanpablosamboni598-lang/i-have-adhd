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
