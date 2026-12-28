"""PRUEBA 1 «Tres segundos» (guion propio). Xeno ve 3 s del futuro: esquiva la zancadilla de Bruno, pero detras viene Sofia.
Tiempos en segundos; cambiarlos aqui si cambian las voces."""
from base import *; from fondos import pasillo; from hoja import piso_de
from xeno import Xeno; from sofia import Sofia; from bruno import Bruno
import movimiento as m, acabado as A
C = [0, 1.50, 2.60, 4.85, 6.05, 7.05, 9.55]; DUR = C[-1]      # cortes: general | sonrisa de Bruno | ojos | pies | Bruno | Sofia
LEJOS = (0, -40, 0); FRENA = 9.10                      # al final el mundo se congela
def prepara(muestras):
    escena(muestras=muestras); fondo = pasillo(); sol((.62, .85, -.70)); E = dict(fondo=fondo); Malla.e = 1.0
    for n, K in (('X', Xeno), ('S', Sofia), ('B', Bruno)): E[n] = K(); E[n + 'z'] = -piso_de(E[n])
    return E
def fuera(p): P = p.natural(LEJOS); p.posar(P, {}, LEJOS)
def bruno(E, t, r, pie=1., x=None, cabeza=0, tenso=0):
    """recostado en los casilleros, brazos en jarra, pie derecho atravesado"""
    B = E['B']; r = (r[0], r[1], E['Bz']); z = m.respira(t, 2.); P = {'spine03': (-3 + z * .6, 6, 0), 'spine01': (-4, 3, 0), 'neck01': (3, 0, 0), 'head': (2 - 6 * tenso, 5, cabeza)}
    B.pierna(P, 'L', (.02, .04, 0), 20, r); B.pierna(P, 'R', (.44 * pie, .16 * pie, .035 * pie), 30, r)
    B.brazo(P, 'L', (.20, .10, -.62), (1, -.35, .1), (-.30, .80, -.50), (-1, -.35, .05), 'cadera', r); B.brazo(P, 'R', m.lerp((.02, .60, -.30), (.16, .52, -.10), tenso), (.9, -.2, -.6), (-.35, .30, .88), (-.75, -.45, -.1), 'pulgar' if tenso < .5 else 'abierta', r)
    B.posar(P, x or {}, r)
def cuadro(E, t):
    X, S = E['X'], E['S']; c = next(i for i in range(6) if t < C[i + 1] - 1e-6 or i == 5); u = t - C[c]; dur = C[c + 1] - C[c]
    if c == 0:                                                                     # Xeno camina hacia la trampa
        y = 1.55 - .62 * t; r = [-.26, y, E['Xz']]; P = {'spine03': (5, 0, 3 * math.sin(2 * math.pi * t / .56)), 'neck01': (3, 0, 0), 'head': (-3, 2, 6 * m.suave(t, .1, .6) - 3)}
        r[2] += m.camina(X, P, t, tuple(r), paso=.40); r = tuple(r); P2 = dict(P); m.camina(X, P2, t, r, paso=.40); ve = t > 1.0
        X.posar(P2, dict(mira=(.8, -.4), ceja=(.5, .5), ceja_giro=(-.4, -.4), boca='nervioso') if ve else dict(ab=(m.parpadeo(t, 3),) * 2, boca='sonrisa', ceja=(.2, .2)), r)
        bruno(E, t, (.60, .40), pie=m.gesto(t, .35, 8 / 30), cabeza=-28 * m.suave(t, 0, .4), x=dict(mira=(-.8, 0), media=1.0, ab=(.62, .62))); fuera(S); camara((.13, .2, 1.02), 5.5 * m.empuje(t, 0, dur, .09), -3, -5, 60)
    elif c == 1:                                                                   # Bruno lo espera, y mueve una ceja
        k = m.suave(u, .45, .62); bruno(E, t, (.60, .40), cabeza=-26, x=dict(mira=(-.85, -.1), media=1.0, ab=(.58, .58), ceja_y=(.55 + .9 * k, 0), u={'mouth-corner-puller': .25 + .35 * k})); y = 1.55 - .62 * t; r = (-.26, y, E['Xz']); P = {}; m.camina(X, P, t, r, paso=.40); X.posar(P, dict(boca='nervioso'), r); fuera(S); B = E['B']; camara((.63, .33, E['Bz'] + B.crc[2] - .10), 2.25 * m.empuje(u, 0, dur, .09), 12, -3, 85)
    elif c == 2:                                                                   # el mundo se congela en su cara
        r = (-.12, .35, E['Xz']); P = X.natural(r); P['head'] = (1, 3, 8 - 10 * m.suave(u, .2, 1.4)); P['spine03'] = (3 + .5 * m.respira(t), 0, 0); X.posar(P, dict(mira=(m.lerp(.7, -.2, m.suave(u, .45, .6)), -.1), ab=(1.12 * m.parpadeo(u, 11, (9, 9)),) * 2 if u > .12 else (.5, .5), ceja=(.25, .25), ceja_giro=(.35 + .3 * sum(u > q for q in (.25, .95, 1.6)),) * 2, boca='raya'), r)
        fuera(S); bruno(E, C[2], (.95, 1.7), cabeza=-28, x=dict(mira=(-.8, 0), media=1.0)); camara((-.12, .3, r[2] + X.crc[2] + .10), 2.72 * m.empuje(u, 0, dur, .09), -12 + 8 * m.suave(u, 0, dur), -3, 85)
    elif c == 3:                                                                   # el tenis pasa por encima de la bota
        r = (-.05, .30, E['Xz']); k = m.suave(u, .12, .78); P = {'spine03': (2, 0, 0)}; X.pierna(P, 'R', (0, -.10, 0), 6, r)
        al = .36 * max(0, math.sin(math.pi * k)) ** .8; X.pierna(P, 'L', (.02 - .02 * k, -.42 + .92 * k, al), 6, r); X.brazo(P, 'L', (.12, -.2, -.9), (.4, -.9, 0)); X.brazo(P, 'R', (.12, .3, -.9), (.4, -.9, 0)); X.posar(P, {}, r)
        bruno(E, t, (.66, .16), cabeza=-20); fuera(S); camara((.06, .05, .27 + .04 * m.suave(u, 0, .5)), 1.75 * m.empuje(u, 0, dur, .06), 14, 6, 60)
    elif c == 4:                                                                   # Bruno: sonrisa que se borra
        s = u > .42; k = m.gesto(u, .42, 5 / 30); bruno(E, t, (.62, .5), cabeza=m.lerp(-24, 10, m.suave(u, .36, .62)), tenso=min(1, max(0, k)), x=dict(ab=(1.25, 1.25), abajo=(1.1, 1.1), tam_iris=.72, mira=(-.1, -.1), ceja_y=(1.2, 1.2), ceja_giro=(-.3, -.3), media=0, mandibula=13, u={'mouth-pursing': .5}) if s else dict(mira=(-.8, -.3), media=1.0, ab=(.6, .6)))
        fuera(S); fuera(X); B = E['B']; camara((.60, .45, E['Bz'] + B.crc[2] - .07), 2.5 * m.empuje(u, 0, dur, .08), -14, -2, 85)
    else:                                                                          # Sofia tropieza; Xeno se gira tarde
        q = min(t, FRENA) - C[5]; k = m.suave(q, .35, 1.95) ** 1.2; r = (.36 - .16 * k, 1.35 - .75 * k, E['Sz'] - .30 * k ** 1.5); gz = -30 * k; P = {'root': euler(0, 0, gz) @ euler(66 * k, 0, 0), 'spine03': (-8 * k, 0, 0), 'neck01': (-18 * k, 0, 0), 'head': (-26 * k, 0, 0)}
        S.pierna(P, 'R', (-.05 - .28 * k, -.10 - .50 * k, .06 + .30 * k), 8, r); S.pierna(P, 'L', (.02 + .22 * k, .10 - .78 * k, .04 + .52 * k), 8, r)
        a = m.suave(q, .35, .75); S.brazo(P, 'L', m.lerp((.14, .2, -.9), (.10, .86, .20), a), (.8, -.2, -.6), (-.1, .9, .45), (0, .45, -.9), 'abierta', r); S.brazo(P, 'R', m.lerp((.14, .2, -.9), (.52, .72, -.04), a), (.8, -.2, -.6), (.3, .9, .35), (0, .45, -.9), 'abierta', r)
        me = m.arrastre(lambda v: (.36 - .16 * m.suave(v, .35, 1.95) ** 1.2, 1.35 - .75 * m.suave(v, .35, 1.95) ** 1.2), q, fuerza=.12)
        S.posar(P, dict(ojo='susto', boca='abierta', tam_boca=1.1, ceja=(.4, .4), melena=(me[0], me[1] + .12 * k)) if q > .38 else dict(boca='sonrisa', ab=(.9, .9)), r)
        rx = (-.43, .35, E['Xz']); g = m.suave(q, .85, 1.15); b = m.gesto(q, 1.15, 7 / 30); Q = X.natural(rx); Q['spine03'] = (3, 0, 26 * g); Q['head'] = (16 * g, 4, 34 * g - 4); X.brazo(Q, 'L', m.lerp((.10, .10, -.96), (.30, -.62, -.02), min(1, max(0, b))), (.4, -.2, -1), m.lerp((.05, .2, -1), (.5, -.8, .2), min(1, max(0, b))), (0, 0, -1), 'abierta' if b > .4 else 'relajada', rx)
        X.posar(Q, dict(ojo='susto', boca='o', gota=1, mira=(.5, -.9)) if q > 1.02 else dict(boca='sonrisa', ab=(.8, .8)), rx); bruno(E, t, (.74, 1.45), cabeza=-30, tenso=1, x=dict(ab=(1.2, 1.2), tam_iris=.75, ceja_y=(1, 1), media=0, mandibula=10, mira=(-.6, 0))); camara((-.09, .5, 1.02 - .08 * k), 5.0 * m.empuje(q, 0, dur, .10), 5, -2, 62)
def numero(im, u, n, xy=(540, 420), alto=360):
    k = min(1, u / (3 / 30)); return A.tiza(im, str(n), xy, alto, giro=-7 + 5 * (n % 2), escala=1.35 - .35 * m.suave(u, 0, .12), rayas=7 if u < .30 else 0, alfa=max(.35, k), semilla=n)
def acabado(gente, fondo, t):
    c = next(i for i in range(6) if t < C[i + 1] - 1e-6 or i == 5); u = t - C[c]; q = [2, 9, 11, 7, 10, 3][c]; gris = {2: .92 * m.suave(u, .02, .16), 5: .92 * m.suave(t, FRENA, FRENA + .1)}.get(c, 0)
    fondo = A.calido(A.pincel(fondo), .55 * (1 - gris)); im = A.junta(gente, fondo, enfoque=q, gris=gris, oscurece=.92 if c in (1, 2, 4) else 1); im = A.haz(im, .17 * (1 - gris), x=.05 if c != 3 else .3); im = A.motas(im, t if not gris > .5 else 0, semilla=3 + c)
    if c == 0 and 1.0 < t < 1.17: im = A.lineas(im, (.36, .40), alfa=.55, semilla=int(t * 15))
    if c == 2:
        for n, a, b in ((3, .25, .95), (2, .95, 1.6), (1, 1.6, 9)):
            if a <= u < b: im = numero(im, u - a, n, (540, 400), 360)
    if c == 4 and .42 < u < .56: im = A.lineas(im, (.5, .45), alfa=.8, semilla=int(u * 15))
    if t >= FRENA + .08: im = A.tiza(im, '0', (720, 420), 380, giro=5, escala=1.3 - .3 * m.suave(t, FRENA + .08, FRENA + .2), rayas=8, semilla=9)
    im = A.vineta(im, .22); f = {2: 1 - u / .10, 5: (1 - (t - FRENA) / .12) if t >= FRENA else 0}.get(c, 0); return A.destello(im, .85 * max(0, f))
