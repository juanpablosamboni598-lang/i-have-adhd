"""SHORT 1 «Tres segundos» completo. Los tiempos salen de shorts/tres_segundos/tiempos.json (inicio y fin real de cada voz)."""
import json, os
from base import *; import base
from fondos import pasillo, cafeteria; from hoja import piso_de
from xeno import Xeno; from sofia import Sofia; from bruno import Bruno; from mateo import Mateo
import movimiento as m, acabado as A, utileria as U
_r = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shorts', 'tres_segundos', 'tiempos.json'); V = json.load(open(_r)); i_ = lambda k: V[k][0]; f_ = lambda k: V[k][1]
LEJOS = (0, -40, 0); PASILLO, CAFE = 'pasillo', 'cafe'; clip = lambda k: min(1, max(0, k))
def prepara(muestras):
    escena(muestras=muestras); E = dict(sets={PASILLO: pasillo(), CAFE: cafeteria()}); E['fondo'] = E['sets'][PASILLO] + E['sets'][CAFE]; E['sol'] = sol((.62, .85, -.70)); Malla.e = 1.0
    for n, K in (('X', Xeno), ('S', Sofia), ('B', Bruno), ('M', Mateo)): E[n] = K(); E[n + 'z'] = -piso_de(E[n])
    E['jugo'], E['pizza'], E['gotas'], E['cordon'] = U.jugo(), U.pizza(), U.Gotas(18), U.Cordon(E['B']); M = E['M']; E['manchas'] = U.Manchas(M, [(-.054, -.092, .015), (.034, .02, .013), (.056, -.090, .016), (-.026, .025, .011), (.050, -.125, .010), (-.046, -.128, .009)]); E['ultimo'] = None
    return E
def luz(E, d):
    o = E['sol']; o.rotation_quaternion = Vector(d).to_track_quat('-Z', 'Y')
    for q, v in zip(base._grupo_luz().nodes['L'].inputs, -unit(d)): q.default_value = v
def fuera(E, *N):
    for n in N: p = E[n]; p.posar(p.natural(LEJOS), {}, LEJOS)
def rz(E, n, x, y, z=0): return (x, y, E[n + 'z'] + z)
def bruno(E, t, x, y, pie=1., expr=None, cabeza=0, tenso=0, cordon=True):
    B = E['B']; r = rz(E, 'B', x, y); z = m.respira(t, 2.); P = {'spine03': (-3 + z * .6, 6, 0), 'spine01': (-4, 3, 0), 'neck01': (3, 0, 0), 'head': (2 - 6 * tenso, 5, cabeza)}
    B.pierna(P, 'L', (.02, .04, 0), 20, r); B.pierna(P, 'R', (.44 * pie, .16 * pie, .035 * pie), 30, r)
    B.brazo(P, 'L', (.20, .10, -.62), (1, -.35, .1), (-.30, .80, -.50), (-1, -.35, .05), 'cadera', r); B.brazo(P, 'R', m.lerp((.02, .60, -.30), (.16, .52, -.10), tenso), (.9, -.2, -.6), (-.35, .30, .88), (-.75, -.45, -.1), 'pulgar' if tenso < .5 else 'abierta', r)
    B.posar(P, expr or {}, r); E['cordon'].pon(t) if cordon else E['cordon'].fuera()
def xeno(E, r, expr, cab=(0, 0, 0), esp=(3, 0, 0), brazos=None, t=0):
    X = E['X']; P = X.natural(r); P['head'] = cab; P['spine03'] = (esp[0] + .5 * m.respira(t), *esp[1:])
    for l, a in (brazos or {}).items(): X.brazo(P, l, *a, r)
    X.posar(P, expr, r)
def cara(E, n, dz=0): p = E[n]; return p.raiz[2] + p.crc[2] + dz
MALO = dict(mira=(-.8, 0), media=1.0, ab=(.62, .62)); PASMO = dict(ab=(1.25, 1.25), abajo=(1.1, 1.1), tam_iris=.72, ceja_y=(1.2, 1.2), ceja_giro=(-.3, -.3), media=0, mandibula=13, u={'mouth-pursing': .5})
# ---------------------------------------------------------------- planos: f(E, u, t, d) con u = segundo dentro del plano y d = duracion
def camina_x(E, u, x, y0, v=.62, ve=9., tarde=0):
    X = E['X']; r = list(rz(E, 'X', x, y0 - v * u)); P = {'spine03': (5, 0, 3 * math.sin(2 * math.pi * u / .56)), 'neck01': (3, 0, 0), 'head': (-3 + 6 * tarde, 2, 6 * m.suave(u, .1, .6) - 3)}; Q = dict(P); r[2] += m.camina(X, Q, u, tuple(r), paso=.40); r = tuple(r); m.camina(X, P, u, r, paso=.40)
    X.posar(P, dict(mira=(.8, -.4), ceja=(.5, .5), ceja_giro=(-.4, -.4), boca='nervioso') if u > ve else dict(ab=((.8 if tarde else 1) * m.parpadeo(u, 3),) * 2, boca='raya' if tarde else 'sonrisa', ceja=(.2, .2), ceja_giro=(-.5 * tarde,) * 2), r)
def p_general(E, u, t, d): camina_x(E, u, -.26, 1.55, ve=1.0); bruno(E, t, .60, .40, pie=m.gesto(u, .35, 8 / 30), cabeza=-28 * m.suave(u, 0, .4), expr=MALO); camara((.13, .2, 1.02), 5.5 * m.empuje(u, 0, d, .09), -3, -5, 60)
def p_sonrisa(E, u, t, d):
    k = m.suave(u, .45, .62); bruno(E, t, .60, .40, cabeza=-26, expr=dict(mira=(-.85, -.1), media=1.0, ab=(.58, .58), ceja_y=(.55 + .9 * k, 0), u={'mouth-corner-puller': .25 + .35 * k})); camina_x(E, u + 1.5, -.26, 1.55, ve=1.); camara((.63, .33, cara(E, 'B', -.10)), 2.25 * m.empuje(u, 0, d, .09), 12, -3, 85)
def p_ojos(E, u, t, d, cafe=False, calma=0):
    g = .35 + .3 * sum(u > q for q in (.25, .25 + (d - .25) / 3, .25 + (d - .25) * 2 / 3)); r = rz(E, 'X', -.12, .35)
    xeno(E, r, dict(mira=(m.lerp(.7, -.2, m.suave(u, .45, .6)) * (1 - calma), -.1), ab=(1.12 * m.parpadeo(u, 11, (9, 9)),) * 2 if u > .12 else (.5, .5), ceja=(.25, .25), ceja_giro=(g * (1 - calma) - .25 * calma,) * 2, boca='raya' if not calma or u < d * .55 else 'picara'), cab=(1, 3, (8 - 10 * m.suave(u, .2, 1.4)) * (1 - calma)), t=t)
    if not cafe: bruno(E, 0, .95, 1.7, cabeza=-28, expr=MALO, cordon=False)
    camara((-.12, .3, cara(E, 'X', .10)), 2.72 * m.empuje(u, 0, d, .09), (-12 + 8 * m.suave(u, 0, d)) * (1 - calma), -3, 85)
def p_pies(E, u, t, d):
    X = E['X']; r = rz(E, 'X', -.05, .30); k = m.suave(u, .12, .78); P = {'spine03': (2, 0, 0)}; X.pierna(P, 'R', (0, -.10, 0), 6, r); al = .36 * max(0, math.sin(math.pi * k)) ** .8; X.pierna(P, 'L', (.02 - .02 * k, -.42 + .92 * k, al), 6, r); X.brazo(P, 'L', (.12, -.2, -.9), (.4, -.9, 0)); X.brazo(P, 'R', (.12, .3, -.9), (.4, -.9, 0)); X.posar(P, {}, r)
    bruno(E, t, .66, .16, cabeza=-20); camara((.06, .05, .27 + .04 * m.suave(u, 0, .5)), 1.75 * m.empuje(u, 0, d, .06), 14, 6, 60)
def p_pasmo(E, u, t, d):
    s = u > .32; k = m.gesto(u, .32, 5 / 30); bruno(E, t, .62, .5, cabeza=m.lerp(-24, 10, m.suave(u, .26, .52)), tenso=clip(k), expr=dict(PASMO, mira=(-.1, -.1)) if s else dict(mira=(-.8, -.3), media=1.0, ab=(.6, .6)), cordon=False); camara((.60, .45, cara(E, 'B', -.07)), 2.5 * m.empuje(u, 0, d, .08), -14, -2, 85)
def cae(E, n, q, x0, y0, dx, dy, lado=1, dur=1.6, ini=.35, baja=.30, expr=None, antes=None):
    """tropieza y cae hacia la camara; lado=1 cae hacia -X"""
    p = E[n]; F = lambda v: m.suave(v, ini, ini + dur) ** 1.2; k = F(q); r = rz(E, n, x0 + dx * k, y0 + dy * k, -baja * k ** 1.5); P = {'root': euler(0, 0, -30 * k * lado) @ euler(66 * k, 0, 0), 'spine03': (-8 * k, 0, 0), 'neck01': (-18 * k, 0, 0), 'head': (-26 * k, 0, 0)}; a, b = ('R', 'L') if lado > 0 else ('L', 'R')
    p.pierna(P, a, (-.05 - .28 * k, -.10 - .50 * k, .06 + .30 * k), 8, r); p.pierna(P, b, (.02 + .22 * k, .10 - .78 * k, .04 + .52 * k), 8, r); g = m.suave(q, ini, ini + .4)
    p.brazo(P, b, m.lerp((.14, .2, -.9), (.10, .86, .20), g), (.8, -.2, -.6), (-.1, .9, .45), (0, .45, -.9), 'abierta', r); p.brazo(P, a, m.lerp((.14, .2, -.9), (.52, .72, -.04), g), (.8, -.2, -.6), (.3, .9, .35), (0, .45, -.9), 'abierta', r)
    x = dict(expr if q > ini + .03 else antes)
    if n == 'S': me = m.arrastre(lambda v: (x0 + dx * F(v), y0 + dy * F(v)), q, fuerza=.12); x['melena'] = (me[0], me[1] + .12 * k)
    p.posar(P, x, r); return k
def p_sofia_cae(E, u, t, d):
    q = min(u, d - .45); k = cae(E, 'S', q, .36, 1.35, -.16, -.75, dur=min(1.6, d - 1.0), expr=dict(ojo='susto', boca='abierta', tam_boca=1.1, ceja=(.4, .4)), antes=dict(boca='sonrisa', ab=(.9, .9))); g = m.suave(q, .85, 1.15); b = clip(m.gesto(q, 1.15, 7 / 30))
    xeno(E, rz(E, 'X', -.43, .35), dict(ojo='susto', boca='o', gota=1, mira=(.5, -.9)) if q > 1.02 else dict(boca='sonrisa', ab=(.8, .8)), cab=(16 * g, 4, 34 * g - 4), esp=(3, 0, 26 * g), brazos={'L': (m.lerp((.10, .10, -.96), (.30, -.62, -.02), b), (.4, -.2, -1), m.lerp((.05, .2, -1), (.5, -.8, .2), b), (0, 0, -1), 'abierta' if b > .4 else 'relajada')})
    bruno(E, t, .66, 1.55, cabeza=-30, tenso=1, expr=dict(PASMO, mira=(-.6, 0))); camara((-.02, .5, 1.04 - .08 * k), 5.4 * m.empuje(q, 0, d, .10), 5, -2, 62)
def p_ficha(E, u, t, d):                                    # tiza: el golpe salta de uno a otro
    k = clip(m.gesto(u, .5, 6 / 30)); s = u > d * .52
    xeno(E, rz(E, 'X', -.36, .3), dict(boca='raya', mira=(.8, 0), ceja=(.3, .3)) if s else dict(ojo='apretado', boca='triste'), cab=(0, 0, 12 if s else 0), esp=(2, 0, 0), t=t)
    S = E['S']; r = rz(E, 'S', .36, .3); P = S.natural(r); P['head'] = (0, 0, -12); S.posar(P, dict(ojo='susto', boca='o', ceja=(.3, .3)) if s else dict(boca='sonrisa', ab=(m.parpadeo(u, 5),) * 2), r); camara((0, .3, 1.40), 5.5 * m.empuje(u, 0, d, .05), 0, -1, 70)
JV = lambda u, a, b: m.lerp((.30, 3.0, 1.45), (-.05, .15, 1.62), (u - a) / (b - a))
def p_cafe(E, u, t, d):                                     # Bruno lanza el jugo desde el fondo
    k = m.gesto(u, .35, 5 / 30, carga=6 / 30); B = E['B']; r = rz(E, 'B', .10, 3.1); P = B.natural(r); P['spine03'] = (4 * k, 0, 24 - 50 * clip(k)); P['head'] = (0, 0, -20); B.brazo(P, 'R', m.lerp((.45, -.45, .45), (.10, .95, .05), clip(k)), (.8, -.5, .2), None, None, 'agarra' if k < .8 else 'abierta', r); B.posar(P, dict(MALO, media=1.), r); E['cordon'].fuera()
    xeno(E, rz(E, 'X', -.36, .35), dict(boca='sonrisa', ab=(m.parpadeo(u, 8),) * 2, mira=(.4, 0)), cab=(2, 0, 10), t=t); mateo(E, t, .46, .75, dict(u={'mouth-corner-puller': 1.0}, mira=(-.3, -.5)))
    s = .35 + 11 / 30; M_ = aplica(B.M, 'finger3-1.R', B.c.H[HUESO['finger3-1.R']]); E['jugo'].pon(M_ + [0, -.05, .03] if u < s else m.lerp(tuple(M_), (.02, 1.0, 1.72), clip((u - s) / .5)), U.rot(0, 0, 0) if u < s else U.rot(500 * (u - s), 90 * (u - s), 40)); camara((.05, .5, 1.12), 5.0 * m.empuje(u, 0, d, .09), 3, 0, 60)
def mateo(E, t, x, y, expr, cab=(2, 0, -6), brazo=None, pizza=True, manchas=False, cae=0.):
    M = E['M']; r = rz(E, 'M', x, y); P = M.natural(r); P['head'] = cab; P['spine03'] = (1 + .8 * m.respira(t, .7), 0, 0); M.brazo(P, 'R', *(brazo or ((.12, .54, -.50), (.9, -.2, -.6), (-.35, .6, .5), (-.2, -.9, .4), 'agarra')), r); M.posar(P, expr, r)
    if pizza: h = aplica(M.M, 'finger3-1.R', M.c.H[HUESO['finger3-1.R']]); E['pizza'].pon(h + [.02, -.06, .055], U.rot(-22, 0, 12), .95)
    else: E['pizza'].fuera()
    E['manchas'].pon(manchas, cae)
def p_congela(E, u, t, d):                                  # el jugo quieto en el aire; Xeno lo mira
    xeno(E, rz(E, 'X', -.20, .35), dict(mira=(.9, .25), ab=(1.1, 1.1), ceja=(.3, .3), ceja_giro=(.6, .6), boca='raya'), cab=(-2, 0, 24), t=0); mateo(E, 0, .85, 1.5, dict(u={'mouth-corner-puller': 1.0})); E['jugo'].pon(m.lerp((.20, .45, 1.80), (.16, .30, 1.77), u / d), U.rot(35, 20, 25), 1.15); camara((-.09, .35, 1.60), 3.35 * m.empuje(u, 0, d, .10), -6, -3, 80)
def p_agacha(E, u, t, d):                                   # se agacha, el jugo pasa y le da a Mateo
    k = clip(m.gesto(u, .06, 5 / 30, carga=2 / 30)); X = E['X']; r = rz(E, 'X', -.30, .35, -.42 * k); P = {'spine03': (30 * k, 0, 0), 'spine01': (14 * k, 0, 0), 'neck01': (10 * k, 0, 0), 'head': (-16 * k, 0, 8)}
    for l in 'LR': X.pierna(P, l, (.05 * k, .04 if l == 'L' else -.10, .42 * k), 10, r); X.brazo(P, l, m.lerp((.10, .10, -.96), (.02, .55, .55), k), (.9, -.2, .2), m.lerp((.05, .2, -1), (-.6, -.2, .8), k), m.lerp((-1, -.1, 0), (0, -1, 0), k), 'relajada', r)
    X.posar(P, dict(ojo='apretado', boca='raya') if u > .10 else dict(boca='raya', ceja_giro=(.6, .6)), r); h = .42; g = u > h
    E['jugo'].pon(m.lerp((-.55, -.9, 1.70), (.36, .60, 1.50), clip(u / h)) if not g else m.lerp((.36, .50, 1.50), (.10, .10, .06), clip((u - h) / .5) ** 1.6), U.rot(400 * u, 0, 40)); E['gotas'].pon((.36, .52, 1.48), u - h)
    b = clip(m.gesto(u, h, 5 / 30)); mateo(E, t, .38, .75, dict(ab=(0, 0), arco=-1, mandibula=14, ceja_y=(.8, .8), ceja_giro=(.8, .8)) if g else dict(u={'mouth-corner-puller': 1.0}, mira=(-.3, -.5)), cab=(2 - 16 * b, 0, -6 - 6 * b), manchas=g, cae=clip((u - h) / 1.)); fuera(E, 'B'); E['cordon'].fuera(); camara((.03, .5, 1.12), 4.5 * m.empuje(u, 0, d, .08), 2, 0, 62)
def p_mateo(E, u, t, d):
    T = [(i_('mateo1') - t + u, f_('mateo1') - t + u)]; k = clip(m.gesto(u, .30, 9 / 30)); mateo(E, t, .02, .45, dict(ab=(1.15, 1.15) if u > .22 else (0, 0), arco=-1, tam_iris=.85, ceja_in=(1.2, 1.2), ceja_y=(.5, .5), mandibula=m.habla(u, T, (4, 10, 17, 8, 14)), u={'mouth-depression': .5}, mira=(-.2, -.6 if u > .9 else 0)), cab=(4 + 6 * m.suave(u, .8, 1.1), 3 * math.sin(u * 5), -6), brazo=(m.lerp((.10, .54, -.50), (.06, .62, -.36), k), (.9, -.2, -.6), (-.35, .4, .8), (-.2, -.9, .4), 'agarra'), manchas=True, cae=.4 + .6 * clip(u / d)); E['gotas'].fuera(); E['jugo'].fuera()
    camara((-.05, .35, cara(E, 'M', -.12)), 2.35 * m.empuje(u, 0, d, .09), -10, -2, 85)
def p_pregunta(E, u, t, d):                                 # Sofia, dolida
    S = E['S']; T = [(i_('sofia1') - t + u, f_('sofia1') - t + u)]; r = rz(E, 'S', .10, .45); P = S.natural(r); P['head'] = (3 - 4 * m.suave(u, 0, .4), 6, -14); S.brazo(P, 'R', (.05, .62, -.45), (.9, -.2, -.6), (-.8, .2, .3), (-.2, -.9, .2), 'relajada', r); S.posar(P, dict(boca=m.boca(u, T, callada='triste'), ceja=(.35, .35), ceja_giro=(-1., -1.), mira=(-.6, 0), ab=(m.parpadeo(u, 21, (1.6, 2.4)),) * 2, melena=(.012 * math.sin(u * 2), 0)), r)
    camara((.08, .4, cara(E, 'S', -.10)), 2.35 * m.empuje(u, 0, d, .07), 10, -1, 85)
def p_callar(E, u, t, d):                                   # Xeno baja la mirada
    k = m.suave(u, .35, .95); xeno(E, rz(E, 'X', -.05, .4), dict(mira=(.3 - .5 * k, -.9 * k), ab=((1 - .25 * k) * m.parpadeo(u, 5, (1.2, 2.2)),) * 2, ceja=(.2, .2), ceja_giro=(-.9, -.9), boca='triste' if u > .3 else 'raya'), cab=(4 + 14 * k, 0, 10 - 16 * k), esp=(4 + 5 * k, 0, 0), t=t); camara((-.05, .35, cara(E, 'X', .0)), 2.7 * m.empuje(u, 0, d, .06), -8, -3, 85)
def p_tarde(E, u, t, d): camina_x(E, u, -.26, 1.75, v=.50, tarde=1); bruno(E, t, .60, .40, pie=m.gesto(u, .75, 8 / 30), cabeza=-28, expr=MALO); camara((.13, .2, 1.02), 5.5 * m.empuje(u, 0, d, .08), -3, -5, 60)
def p_bota(E, u, t, d): bruno(E, t, .66, .16, pie=clip(m.gesto(u, -.2, 8 / 30)), cabeza=-20); fuera(E, 'X'); camara((.10, .0, .16), 1.25 * m.empuje(u, 0, d, .10), 16, 9, 60)
def p_sofia_viene(E, u, t, d):
    S = E['S']; r = list(rz(E, 'S', .12, 1.9 - .55 * u)); P = {'spine03': (3, 0, 2 * math.sin(2 * math.pi * u / .6)), 'head': (6, 2, 5)}; Q = dict(P); r[2] += m.camina(S, Q, u, tuple(r), paso=.36, cada=.6); r = tuple(r); m.camina(S, P, u, r, paso=.36, cada=.6); S.posar(P, dict(boca='raya', mira=(.2, -.6), ab=(.8 * m.parpadeo(u, 6),) * 2, melena=(.02 * math.sin(2 * math.pi * u / .6 - 1), .03)), r)
    X = E['X']; r = list(rz(E, 'X', -.42, .75 - .55 * u)); P = {'spine03': (5, 0, 0), 'head': (2, 0, 14 * m.suave(u, .5, .9))}; Q = dict(P); r[2] += m.camina(X, Q, u, tuple(r), paso=.36, cada=.6, fase=1); r = tuple(r); m.camina(X, P, u, r, paso=.36, cada=.6, fase=1); X.posar(P, dict(mira=(.9, 0), ceja=(.4, .4), ceja_giro=(-.6, -.6), boca='nervioso') if u > .6 else dict(boca='raya'), r); fuera(E, 'B'); E['cordon'].fuera(); camara((-.17, .8, 1.12), 5.2 * m.empuje(u, 0, d, .08), -6, -1, 60)
def p_quieto(E, u, t, d):                                   # se arrima a Bruno y espera
    k = m.suave(u, 0, .70); X = E['X']; r = rz(E, 'X', -.42 + .42 * k, .95 - .33 * k); P = {'spine03': (5 - 7 * k, 0, 0), 'head': (-2, 0, 16 * k)}; X.pierna(P, 'L', (0, .16 * (1 - k), .06 * math.sin(math.pi * k)), 8, r); X.pierna(P, 'R', (0, -.12 * (1 - k), 0), 8, r)
    for l in 'LR': X.brazo(P, l, m.lerp((.12, .3 if l == 'R' else -.2, -.9), (.16, .16, -.93), k), (.4, -.9, 0), None, None, 'puno' if u > .5 else 'relajada', r)
    X.posar(P, dict(mira=(.7, -.1), ceja=(.1, .1), ceja_giro=(.8, .8), boca='raya', ab=(.92, .92)), r); bruno(E, t, .60, .40, cabeza=-28, expr=dict(MALO, ceja_y=(.9 * m.suave(u, .8, 1.), 0))); fuera(E, 'S'); camara((.27, .3, 1.10), 4.8 * m.empuje(u, 0, d, .10), -3, -3, 60)
def p_busca(E, u, t, d):                                    # congelado: la flecha de tiza elige a Bruno
    s = u > d * .55; X = E['X']; xeno(E, rz(E, 'X', .0, .62), dict(mira=(.7, 0), ceja_giro=(.3, .3), boca='raya' if not s else 'picara', ab=(.9, .9)), cab=(-2, 0, 16), t=0); bruno(E, 0, .56, .40, cabeza=-28 if not s else -12, expr=MALO if not s else dict(PASMO, mandibula=4, mira=(-.2, .6))); camara((.24, .3, 1.24), 4.6 * m.empuje(u, 0, d, .05), -3, -3, 60)
def p_cordon(E, u, t, d): bruno(E, t * (u > d - .25), .66, .16, cabeza=-10); fuera(E, 'X', 'S'); camara((.03, -.03, .11), 1.02 * m.empuje(u, 0, d, .14), 16, 10, 60)
def p_pisa(E, u, t, d):                                     # retira el pie, se pisa el cordon, bracea
    B = E['B']; r = rz(E, 'B', .30, .55); a = m.suave(u, .30, .60); b = m.suave(u, .75, 1.0); w = m.suave(u, 1.0, 1.25); o = math.sin(u * 17) * w; P = {'spine03': (-3 + 8 * w, 6 * o, 0), 'root': (4 * w, 5 * o, 0), 'head': (4 - 8 * w, 5 - 8 * o, m.lerp(-28, 0, a))}
    B.pierna(P, 'R', (.44 * (1 - a), .16 * (1 - a) + .05 * a, .035 * (1 - a) + .10 * math.sin(math.pi * a)), 24, r); B.pierna(P, 'L', (.02 - .16 * b, .04 + .12 * b, .11 * math.sin(math.pi * b)), 14, r)
    for l, s in (('L', 1), ('R', -1)): B.brazo(P, l, m.lerp((.20, .10, -.62) if l == 'L' else (.02, .60, -.30), (.72, .22 + .30 * s * o, .30 + .45 * math.cos(u * 17) * s), w), (.8, -.3, -.3), None, None, 'abierta' if w > .3 else ('cadera' if l == 'L' else 'relajada'), r)
    B.posar(P, dict(PASMO, mira=(0, -.9), mandibula=10 + 6 * w) if u > .9 else dict(MALO, mira=(-.6, 0), ceja_y=(.2, .2)), r); E['cordon'].pon(t); s = m.suave(u, .22, .56); xeno(E, rz(E, 'X', m.lerp(-.12, -.40, s), m.lerp(.66, .95, s), .20 * math.sin(math.pi * s)), dict(mira=(.7, 0), boca='picara' if u > .5 else 'raya', ab=(.9, .9), ceja=(.4, .1)), cab=(0, 0, 18), esp=(3 + 10 * math.sin(math.pi * s), 0, 0), t=t); fuera(E, 'S'); camara((.02, .5, 1.12), 5.1 * m.empuje(u, 0, d, .09), 2, -1, 60)
def p_bruno_cae(E, u, t, d):
    q = min(u, d - .40); T = [(i_('bruno1') - t + u, f_('bruno1') - t + u)]; k = cae(E, 'B', q, .10, 1.25, -.12, -.80, lado=-1, dur=min(1.5, d - .7), ini=.12, baja=.34, expr=dict(PASMO, mira=(0, -.5), mandibula=max(8, m.habla(q, T, (8, 16, 20, 11))), u={}), antes=dict(PASMO)); E['cordon'].pon(t, alza=.05 * k)
    xeno(E, rz(E, 'X', -.50, 1.0), dict(mira=(.8, -.7), boca='o' if q < .8 else 'sonrisa', ceja=(.5, .5), ab=(1.05, 1.05)), cab=(12 * m.suave(q, .3, .8), 0, 26), t=t); camara((.0, .5, 1.02 - .06 * k), 5.4 * m.empuje(q, 0, d, .10), -4, -2, 62)
def p_final(E, u, t, d):                                    # Sofia al oido
    S = E['S']; T = [(i_('sofia2') - t + u, f_('sofia2') - t + u)]; k = m.suave(u, 0, .45); r = rz(E, 'S', .24, .52); P = S.natural(r); P['spine03'] = (4, 0, -14 * k); P['head'] = (0, -8 * k, -26 * k); S.brazo(P, 'R', m.lerp((.1, .1, -.95), (.22, .52, .22), k), (.9, -.2, -.6), (-.5, .2, .85), (-.6, .5, .2), 'relajada', r); fin = u > f_('sofia2') - t + u + .12
    S.posar(P, dict(boca=m.boca(u, T, callada='picara'), ab=(.8 * m.parpadeo(u, 31, (1.9, 2.6)),) * 2, mira=(-.7 if not fin else 0, 0), ceja=(.5, .1), melena=(-.02 * k, .02)), r)
    s = u > (f_('sofia2') - t + u) - .45; xeno(E, rz(E, 'X', -.26, .42), dict(ojo='susto', boca='o', gota=1, mira=(.6, 0)) if s else dict(boca='sonrisa', mira=(.6, 0), ab=(m.parpadeo(u, 14),) * 2), cab=(-3 * s, 0, 10 if not s else 20), t=t); fuera(E, 'B'); E['cordon'].fuera(); camara((-.03, .45, 1.44), 3.65 * m.empuje(u, 0, d, .09), 0, -2, 78)
# ---------------------------------------------------------------- montaje: (inicio, plano, decorado, quien sale, desenfoque, opciones)
N = lambda k: i_(f'narrador{k}'); Z = lambda k: f_(f'narrador{k}')
TARDE = dict(sol=(.80, .55, -.42), tarde=1)
PL = [(0, p_general, PASILLO, 'XB', 2, dict(lineas=(1.0, 1.17))), (1.5, p_sonrisa, PASILLO, 'XB', 9, {}), (N(2) - .12, p_ojos, PASILLO, 'XB', 11, dict(gris=1, destello=1, cuenta=(3, 2, 1))), (N(3) - .08, p_pies, PASILLO, 'XB', 7, dict(haz=.3)), (Z(3) + .10, p_pasmo, PASILLO, 'B', 10, dict(lineas=(.32, .46))), (N(4) - .12, p_sofia_cae, PASILLO, 'XSB', 3, dict(frena=.45, cero=(720, 420))),
      (N(5) - .15, p_ficha, None, 'XS', 0, dict(ficha=1)), (N(6) - .10, p_cafe, CAFE, 'XBM', 2, {}), (N(6) + 1.42, p_congela, CAFE, 'XM', 9, dict(gris=1, destello=1, cuenta=(3, 2, 1))), (Z(6) - .55, p_agacha, CAFE, 'XM', 3, dict(golpe=.42)), (i_('mateo1') - .22, p_mateo, CAFE, 'M', 10, dict(cero=(780, 380), hasta=.9)), (i_('sofia1') - .30, p_pregunta, CAFE, 'S', 10, {}), (N(7) - .25, p_callar, CAFE, 'X', 11, {}),
      (N(8) - .25, p_tarde, PASILLO, 'XB', 2, TARDE), (N(8) + 1.55, p_bota, PASILLO, 'B', 6, TARDE), (N(9) - .10, p_sofia_viene, PASILLO, 'XS', 3, TARDE), (N(10) - .20, p_quieto, PASILLO, 'XB', 2, TARDE), (Z(10) + .10, lambda E, u, t, d: p_ojos(E, u, t, d, calma=1), PASILLO, 'XB', 11, dict(TARDE, gris=1, destello=1, cuenta=(3, 2))), (N(11) - .10, p_busca, PASILLO, 'XB', 3, dict(TARDE, gris=1, flecha=1)), (Z(11) + .10, p_cordon, PASILLO, 'B', 5, dict(TARDE, brillo=1)),
      (N(12) - .10, p_pisa, PASILLO, 'XB', 3, dict(TARDE, cuenta=(3, 2, 1), alto=250, y=330)), (Z(12) + .02, p_bruno_cae, PASILLO, 'XB', 3, dict(TARDE, frena=.40, cero=(720, 400))), (i_('sofia2') - .45, p_final, PASILLO, 'XS', 8, dict(TARDE, tres=1))]
DUR = round(f_('sofia2') + .62, 2)
def donde(t): c = max(k for k, p in enumerate(PL) if p[0] <= t + 1e-6 or k == 0); f = PL[c + 1][0] if c + 1 < len(PL) else DUR; return c, PL[c], t - PL[c][0], f - PL[c][0]
def cuadro(E, t):
    c, (t0, f, dec, quien, foco, o), u, d = donde(t)
    if E['ultimo'] != c:
        E['ultimo'] = c; fuera(E, *[n for n in 'XSBM' if n not in quien]); [E[k].fuera() for k in ('jugo', 'pizza', 'gotas', 'cordon')]; E['manchas'].pon(False)
        for k, L in E['sets'].items(): [x.ver(k == dec) for x in L]
        luz(E, o.get('sol', (.70, .62, -.62) if dec == CAFE else (.62, .85, -.70)))
    f(E, u, t, d)
def numero(im, u, n, xy=(540, 400), alto=360): return A.tiza(im, str(n), xy, alto, giro=-7 + 5 * (n % 2), escala=1.35 - .35 * m.suave(u, 0, .12), rayas=7 if u < .30 else 0, alfa=max(.35, clip(u / .1)), semilla=n)
def acabado(gente, fondo, t):
    from PIL import Image
    c, (t0, f, dec, quien, foco, o), u, d = donde(t); w, h = gente.size
    if o.get('ficha'):
        im = Image.new('RGB', (w, h), '#1B2B5E'); im = A.pincel(im, .10); im = A.cuadricula(im); im = im.convert('RGBA'); im.alpha_composite(gente.convert('RGBA')); im = im.convert('RGB'); s = clip((u - d * .50) / .28)
        im = A.tiza(im, 'EL GOLPE', (540, 360), 150, giro=-3, escala=1.2 - .2 * m.suave(u, .05, .2), alfa=clip((u - .05) / .1)); im = A.flecha(im, (330, 500), None, punta=(330 + 420 * s, 640 + 70 * s), semilla=int(t * 8)); im = A.vineta(im, .3); return A.destello(im, .8 * max(0, 1 - u / .10))
    fr = d - o['frena'] if 'frena' in o else 9e9; gris = .92 * m.suave(u, .02, .16) if o.get('gris') else .92 * m.suave(u, fr, fr + .1); ta = o.get('tarde', 0)
    fondo = A.calido(A.pincel(fondo), (.55 + .5 * ta) * (1 - gris), color=(255, 196, 128) if ta else (255, 214, 160)); im = A.junta(gente, fondo, enfoque=foco, gris=gris, oscurece=(.92 if foco >= 9 else 1) * (1 - .06 * ta)); im = A.haz(im, (.17 + .06 * ta) * (1 - gris), x=o.get('haz', .05), color=(255, 206, 140) if ta else (255, 236, 196)); im = A.motas(im, t if gris < .5 else 0, semilla=3 + c)
    if 'lineas' in o and o['lineas'][0] < u < o['lineas'][1]: im = A.lineas(im, (.5, .43), alfa=.65, semilla=int(t * 15))
    if 'golpe' in o and 0 <= u - o['golpe'] < .14: im = A.lineas(im, (.68, .36), alfa=.8, r0=.22, semilla=int(t * 15))
    if 'cuenta' in o:
        n = o['cuenta']; a = .22 if o.get('gris') else .10; L = (d - a) / len(n); k = int(clip((u - a) / (d - a)) * len(n) * .999)
        if u >= a: im = numero(im, u - a - k * L, n[k], (540, o.get('y', 400)), o.get('alto', 360))
    if o.get('flecha'): s = m.suave(u, d * .45, d * .60); q = 360 + 40 * math.sin(u * 9) * (1 - s) + 350 * s; im = A.flecha(im, (q, 300), (q, 430), punta=(q, 470), semilla=int(t * 8))
    if o.get('brillo') and u > .15: im = A.aro(im, (590, 1000), 330 + 14 * math.sin(u * 10), alfa=clip((u - .15) / .15), semilla=int(t * 8))
    v = u if 'hasta' in o else u - fr
    if 'cero' in o and (0 <= v - (0 if 'hasta' in o else .08)) and u < o.get('hasta', 9e9): im = A.tiza(im, '0', o['cero'], 340, giro=5, escala=1.3 - .3 * m.suave(v, .0, .14), rayas=8 if v < .5 else 0, semilla=9)
    if o.get('tres') and u > d - .62 - .45: im = numero(im, u - (d - 1.07), 3, (720, 330), 300)
    im = A.vineta(im, .22); return A.destello(im, .85 * max(0, (1 - u / .10) if o.get('destello') else 0, (1 - (u - fr) / .12) if u >= fr else 0))
