"""Motor de los videos largos (16:9). Una escena es una lista de planos: P(frase, corrimiento, decorado, actores, camara, **opciones).
actores: [('X', x, y, 'feliz', dict(cab=, esp=, vuelta=, br=dict(L='cadera'), camina=(vx, vy), mira=, z=))] o una funcion f(E, u, t, d). Cualquier valor puede ser funcion de (u, d).
camara: ('X', 'PP', azim, elev, dx)  o  ((x, y, z), distancia, azim, elev, lente).  Planos: PPP PP PM PA PG.
El que habla en tiempos.json mueve la boca solo."""
import json, os
from base import *; import base
import fondos as FO; from hoja import piso_de; from xeno import Xeno; from sofia import Sofia; from bruno import Bruno; from mateo import Mateo; from mama import Mama
import movimiento as m, acabado as A, utileria as U
clip = lambda k: min(1, max(0, k)); LEJOS = (0, -40, 0); W, H = 1920, 1080
QUIEN = dict(X=('xeno', Xeno), S=('sofia', Sofia), B=('bruno', Bruno), M=('mateo', Mateo), A=('mama', Mama)); LISO = 'XS'
CL = dict(feliz=dict(boca='sonrisa', ceja=(.2, .2)), risa=dict(ojo='feliz', boca='risa', ceja=(.5, .5), rubor=1), serio=dict(boca='raya', ceja_giro=(.2, .2)), firme=dict(boca='raya', ceja=(-.3, -.3), ceja_giro=(1., 1.), ab=(.85, .85)), susto=dict(ojo='susto', boca='o', ceja=(.4, .4), gota=1), triste=dict(boca='triste', ceja=(.3, .3), ceja_giro=(-1., -1.)), culpa=dict(boca='triste', ceja=(.2, .2), ceja_giro=(-.9, -.9), mira=(0, -.8), ab=(.7, .7)), picara=dict(boca='picara', ab=(.8, .8), ceja=(.5, -.1)), nervioso=dict(boca='nervioso', ceja=(.35, .35), ceja_giro=(-.8, -.8)), presumido=dict(boca='picara', ab=(.6, .6), ceja=(.6, .6)), dolor=dict(ojo='apretado', boca='triste'), dulce=dict(boca='sonrisa', ceja=(.2, .2), rubor=1), duda=dict(boca='raya', ceja=(.6, -.1), ceja_giro=(-.3, .2)), vacio=dict(boca='raya', ab=(.70, .70), ceja=(.05, .05)), llora=dict(boca='triste', ab=(.62, .62), ceja=(.35, .35), ceja_giro=(-1.2, -1.2), rubor=1), cerrado=dict(ab=(0, 0), boca='sonrisa'), grito=dict(boca='abierta', tam_boca=1.3, ceja=(.4, .4), ceja_giro=(-.7, -.7), ab=(1.2, 1.2), gota=1))
_u = lambda **k: {'mouth-' + a.replace('_', '-'): b for a, b in k.items()}
CD = dict(feliz=dict(u=_u(corner_puller=1.)), risa=dict(ab=(0, 0), arco=1, mandibula=17, ceja_y=(.8, .8), u=_u(corner_puller=1.1, open=.3)), serio=dict(u={}), malo=dict(media=1., ab=(.62, .62), ceja_y=(.5, 0), u=_u(corner_puller=.3)), pasmo=dict(ab=(1.25, 1.25), abajo=(1.1, 1.1), tam_iris=.72, ceja_y=(1.2, 1.2), ceja_giro=(-.3, -.3), media=0, mandibula=13, u=_u(pursing=.5)), triste=dict(ab=(.9, .9), ceja_in=(1.2, 1.2), ceja_y=(.3, .3), ceja_giro=(-.4, -.4), media=0, u=_u(depression=.7)), culpa=dict(ab=(.6, .6), mira=(0, -.8), ceja_in=(1., 1.), media=0, u=_u(depression=.6)), llora=dict(ab=(0, 0), arco=-1, ceja_in=(1.3, 1.3), ceja_y=(.6, .6), mandibula=10, u=_u(depression=.6)), furia=dict(ab=(.72, .72), abajo=(.8, .8), ceja_y=(-.5, -.5), ceja_giro=(1.2, 1.2), media=0, u=_u(pursing=.3, depression=.4)), duda=dict(ab=(.8, 1.), ceja_y=(-.2, 1.), media=0, u=_u(pursing=.3)), amor=dict(ab=(.75, .75), ceja_in=(.8, .8), ceja_y=(.6, .6), u=_u(corner_puller=1.1)), cerrado=dict(ab=(0, 0), u=_u(corner_puller=1.)))
BR = dict(cadera=((.20, .10, -.62), (1, -.35, .1), (-.30, .80, -.50), (-1, -.35, .05), 'cadera'), agarra=((.12, .54, -.50), (.9, -.2, -.6), (-.35, .6, .5), (-.2, -.9, .4), 'agarra'), pecho=((-.06, .46, -.42), (.9, -.3, -.5), (-.9, .2, .3), (0, -1, 0), 'relajada'), tiende=((.0, .90, -.30), (.8, -.2, -.6), (-.1, 1, .05), (-1, 0, .1), 'abierta'), arriba=((.30, .12, .86), (1, -.2, .2), (0, .15, 1), (0, 1, 0), 'abierta'), alza=((.36, .20, .74), (1, -.2, .1), (0, .3, .9), (-1, 0, 0), 'agarra'), cabeza=((.10, .34, .66), (1, -.2, .0), (-.6, .1, .8), (-.2, -1, 0), 'abierta'), nuca=((.26, -.16, .58), (1, .1, .2), (-.9, -.2, .2), (0, -1, 0), 'relajada'), senala=((.10, .96, -.02), (.8, -.2, -.6), (0, 1, 0), (0, 0, -1), 'senala'), senala_abajo=((.12, .62, -.70), (.8, -.2, -.6), (0, .6, -.8), (0, 0, -1), 'senala'), puno=((.16, .16, -.93), (.4, -.9, 0), None, None, 'puno'), manos=((-.02, .58, -.34), (.9, -.2, -.6), (-.35, .5, .75), (0, -.7, .7), 'abierta'), saluda=((.42, .30, .62), (1, -.2, -.2), (.05, .1, 1), (0, 1, 0), 'abierta'), tapa=((-.05, .40, .40), (.9, -.2, -.6), (-.5, .1, .9), (0, -1, 0), 'abierta'), atras=((.10, -.25, -.90), (.4, -.9, 0), None, None, 'relajada'), dedo=((.10, .40, .30), (.9, -.2, -.6), (0, .1, 1), (-1, 0, 0), 'senala'))
ALTO = dict(PPP=.46, PP=.74, PM=1.12, PA=1.65, PG=2.35)
def prende(guion, tiempos):
    """tiempos reales si existen; si no, estimados del guion"""
    G = json.load(open(guion))['lineas']; global V, Qn; V = json.load(open(tiempos)) if os.path.exists(tiempos) else {l['id']: [l['seg'], l['seg'] + max(.45, len(l['t'].split()) / 3.1)] for l in G}; Qn = {l['id']: l['q'] for l in G}
def habla(n): return [V[k] for k in V if Qn.get(k) == QUIEN[n][0]]
def prepara(muestras, mapa):
    escena(muestras=muestras); E = dict(sets={k: f() for k, f in mapa.items()}, sol=sol((.62, .85, -.70)), ultimo=None); E['fondo'] = [x for L in E['sets'].values() for x in L]; Malla.e = 1.
    for n, (q, K) in QUIEN.items():
        p = E[n] = K(); E[n + 'z'] = -piso_de(p); p.c.vuelta = 0; f = p.c.matrices; g = p.posar
        def posar(P=None, ex=None, raiz=(0, 0, 0), vuelta=0, p=p, f=f, g=g):
            def mat(pose, r=(0, 0, 0)):
                M = f(pose, r)
                if vuelta: R = euler(0, 0, vuelta); o = np.array([r[0], r[1], 0]); M[:, :3, :3] = R @ M[:, :3, :3]; M[:, :3, 3] = (M[:, :3, 3] - o) @ R.T + o
                return M
            p.c.matrices = mat
            try: return g(P, ex, raiz)
            finally: p.c.matrices = f
        p.posar = posar
    return E
def fuera(E, *N):
    for n in N: p = E[n]; p.posar(p.natural(LEJOS), {}, LEJOS)
def rz(E, n, x, y, z=0): return (x, y, E[n + 'z'] + z)
def mezcla(a, b, k):
    if k <= 0 or b is None: return a
    if a is None or k >= 1: return b
    o = {**a, **b}
    for q in o:
        u, v = a.get(q), b.get(q)
        if isinstance(u, (int, float)) and isinstance(v, (int, float)): o[q] = u + (v - u) * k
        elif isinstance(u, tuple) and isinstance(v, tuple): o[q] = m.lerp(u, v, k)
        elif k < .5 and u is not None: o[q] = u
    return o
SUELTO = {'L': ((.10, .10, -.965), (.35, -.9, 0)), 'R': ((.12, .04, -.975), (.35, -.9, 0))}
def actua(E, n, x, y, ex='serio', t=0, u=0, d=1, z=0, cab=(0, 0, 0), esp=(2, 0, 0), vuelta=0, br={}, camina=None, mira=None, pier={}, raiz=None, extra={}, quieto=False, tarda=.0, paso=.36, cada=.6, cara2=None, cambia=None, **_):
    """br: {'L': 'cadera'}; el brazo llega con un gesto en `tarda`. cambia=(segundo, 'expresion') cambia de cara a mitad del plano"""
    p = E[n]; Q = CL if n in LISO else CD; se = ord(n)
    e = dict(Q[ex])
    if cambia: k = clip((u - cambia[0]) / .12); e = mezcla(e, dict(Q[cambia[1]]), k)
    e.update(extra)
    if mira is not None: e['mira'] = mira
    q = 1. if quieto else m.parpadeo(u + se * .13, se + int(t), (1.8, 3.6))
    if q < 1 and e.get('ojo', 'normal') == 'normal': e['ab'] = tuple(v * q for v in e.get('ab', (1, 1)))
    T = habla(n)
    if n in LISO: e['boca'] = m.boca(t, T, callada=e.get('boca', 'raya'))
    elif any(a <= t < b for a, b in T): e['mandibula'] = m.habla(t, T, (3, 9, 15, 6, 12))
    ha = any(a <= t < b for a, b in T); vx, vy = camina or (0, 0); r = list(rz(E, n, x + vx * u, y + vy * u, z)); r2 = tuple(r); P = p.natural(r2); res = 0 if quieto else m.respira(t, se)
    P['spine03'] = (esp[0] + .6 * res, *esp[1:]); P['head'] = (cab[0] + (2.2 * math.sin(t * 9) if ha else 0), cab[1] + (1.5 * math.sin(t * 5.3) if ha else 0), cab[2])
    if raiz: P['root'] = raiz
    if camina:
        P['spine03'] = (5, 0, 3 * math.sin(2 * math.pi * u / cada)); P0 = dict(P); r[2] += m.camina(p, P0, t, r2, paso=paso, cada=cada); r2 = tuple(r); m.camina(p, P, t, r2, paso=paso, cada=cada)
    for l, v in pier.items(): p.pierna(P, l, *(v if isinstance(v[0], tuple) else (v, 10)), r2)
    for l, v in br.items():
        a = BR[v] if isinstance(v, str) else v; k = clip(m.gesto(u, tarda, 10 / 30)) if tarda > 0 else 1
        if k < 1: s = SUELTO[l]; a = (m.lerp(s[0], a[0], k), m.lerp(s[1], a[1], k), a[2] and m.lerp((.05, .18, -1), a[2], k), a[3] and m.lerp((-1, -.15, 0), a[3], k), a[4] if k > .5 else 'relajada')
        p.brazo(P, l, *a, r2)
    p.posar(P, e, r2, vuelta); return p
def mano(E, n, l='R', d=(0, 0, 0)): return aplica(E[n].M, f'finger3-1.{l}', E[n].c.H[HUESO[f'finger3-1.{l}']]) + d
def cabeza(E, n): return aplica(E[n].M, 'head', E[n].crc)
def cam(E, c, u, d, por_seg, sigue=0):
    k = m.empuje(u, 0, d, por_seg)
    if isinstance(c[0], str):
        n, pl, az, el, dx, *dz = (*c, *(0, 0, 0)[len(c) - 2:]) if len(c) < 5 else c; h = ALTO[pl]; q = cabeza(E, n) if len(n) == 1 else np.mean([cabeza(E, i) for i in n], 0); le = 85 if pl in ('PPP', 'PP', 'PM') else 60; baja = dict(PPP=.0, PP=.07, PM=.24, PA=.50, PG=.72)[pl]
        q0 = E.setdefault('camq', {}); key = E['ultimo']; q = q0.setdefault(key, q) if not sigue else q
        camara((q[0] + dx, q[1], q[2] - baja + (dz[0] if dz else 0)), h * le / 36 * k, az, el, le, W, H)
    else: mi, di, az, el, le = c; camara(mi, di * k, az, el, le, W, H)
PL = []
def P_(linea, corre, dec, act, camara_, **o): PL.append(dict(l=linea, c=corre, dec=dec, act=act, cam=camara_, **o))
def cierra():
    """pone los tiempos: cada plano empieza en su frase + corrimiento y dura hasta el siguiente"""
    global DUR; DUR = max(b for a, b in V.values()) + 1.4
    for p in PL: p['t'] = max(0, (V[p['l']][1] if p.get('fin') else V[p['l']][0]) + p['c'])
    PL.sort(key=lambda p: p['t']); PL[0]['t'] = 0
    for a, b in zip(PL, PL[1:]): a['d'] = b['t'] - a['t']
    PL[-1]['d'] = DUR - PL[-1]['t']; malos = [(p['l'], round(p['d'], 2)) for p in PL if p['d'] < .35]; print(len(PL), 'planos, media', round(DUR / len(PL), 2), 'dur', round(DUR, 1), 'cortos', malos); return DUR
def donde(t):
    c = max((k for k, p in enumerate(PL) if p['t'] <= t + 1e-6), default=0); return c, PL[c], t - PL[c]['t'], PL[c]['d']
SOL = dict(pasillo=(.62, .85, -.70), cafe=(.70, .62, -.62), patio=(.70, .55, -.75), casa=(-.55, .75, -.60), gim=(.45, .75, -.85))
LETRAS = []
def letrero(txt, p, alto, giro=0, color='#F7F1E5', borde='#1C142E', alfa=1., sube=0.):
    """texto pegado a un punto p del mundo (numero en la palma, letras del balon); alto en metros. Se dibuja en el acabado"""
    LETRAS.append((txt, tuple(map(float, p)), alto, giro, color, borde, alfa, sube))
def en_pantalla(p):
    """punto del mundo -> (x, y en 0..1, pantalla por metro a esa distancia en altos de cuadro)"""
    c = bpy.context.scene.camera; R = np.array(c.rotation_quaternion.to_matrix()); q = R.T @ (np.asarray(p, float) - np.array(c.location)); z = max(1e-3, -q[2]); f = c.data.lens / 36; return .5 + q[0] / z * f * H / W, .5 - q[1] / z * f, f / z
def pinta_letras(im):
    w, h = im.size; k = min(w, h) / 1080
    for txt, p, al, gi, co, bo, alfa, su in LETRAS:
        if alfa > .01: x, y, e = en_pantalla(p); im = A.tiza(im, txt, (x * w / k, (y * h - su * h) / k), al * e * 1080, giro=gi, color=co, borde=bo, alfa=alfa)
    return im
def _v(x, u, d): return x(u, d) if callable(x) else x
def cuadro(E, t):
    LETRAS.clear()
    c, p, u, d = donde(t); u0 = u
    if p.get('para'): u = min(u, p['para'])
    act = p['act']; Qs = p.get('quien', '') if callable(act) else ''.join(a[0] for a in act)
    if E['ultimo'] != c:
        E['ultimo'] = c; fuera(E, *[n for n in QUIEN if n not in Qs]); [o.fuera() for o in E.get('cosas', {}).values()]
        for k, L in E['sets'].items(): [x.ver(k == p['dec']) for x in L]
        o = E['sol']; di = p.get('sol') or (SOL.get(p['dec'], SOL['pasillo'])); di = (.80, .55, -.42) if p.get('tarde') and not p.get('sol') else di; o.rotation_quaternion = Vector(di).to_track_quat('-Z', 'Y')
        for q, v in zip(base._grupo_luz().nodes['L'].inputs, -unit(di)): q.default_value = v
    tq = p['t'] + u if not p.get('gris') else p['t'] + u
    if callable(act): act(E, u, tq, d)
    else:
        for n, x, y, ex, *k in act: k = {a: _v(b, u, d) for a, b in (k[0] if k else {}).items()}; actua(E, n, _v(x, u, d), _v(y, u, d), _v(ex, u, d), t=tq, u=u, d=d, **k)
    if p.get('luego'): p['luego'](E, u, tq, d)
    if E.get('manchas'): E['manchas'].pon(bool(p.get('manchas')), .5)
    if E.get('curita'): E['curita'](E, p.get('sin_curita') or 'S' not in Qs)
    cam(E, _v(p['cam'], u, d), u0, d, p.get('va', .045), p.get('sigue'))
def numero(im, u, n, xy=(960, 210), alto=250): return A.tiza(im, str(n), xy, alto, giro=-7 + 5 * (n % 2), escala=1.35 - .35 * m.suave(u, 0, .12), rayas=7 if u < .30 else 0, alfa=max(.35, clip(u / .1)), semilla=n)
def acabado(gente, fondo, t):
    from PIL import Image
    c, p, u, d = donde(t); w, h = gente.size
    if p.get('dibujo'):
        im = Image.new('RGB', (w, h), '#1B2B5E'); im = A.cuadricula(A.pincel(im, .10)); im = p['dibujo'](im, u, d, int(t * 8)); return A.destello(A.vineta(im, .3), .7 * max(0, 1 - u / .10))
    gris = .92 * m.suave(u, .02, .16) if p.get('gris') == 1 else .92 * m.suave(u, p['gris'], p['gris'] + .12) if p.get('gris') else 0; ta, no, foco = p.get('tarde', 0), p.get('noche', 0), p.get('foco', 3)
    f = A.calido(A.pincel(fondo), (.55 + .5 * ta) * (1 - gris) * (1 - .7 * no), color=(255, 196, 128) if ta else (255, 214, 160)); im = A.junta(gente, f, enfoque=foco, gris=gris, oscurece=(.93 if foco >= 8 else 1) * (1 - .06 * ta) * (1 - .38 * no), **(dict(tinte=(40, 48, 120)) if no else {}))
    if p['dec'] != 'casa' and not no: im = A.haz(im, (.15 + .06 * ta) * (1 - gris), x=p.get('haz', .10), color=(255, 206, 140) if ta else (255, 236, 196))
    im = A.motas(im, t if gris < .5 else 0, semilla=3 + c)
    ap = _v(p.get('apaga', 0), u, d)
    if ap: im = A.ImageEnhance.Color(im).enhance(1 - ap)
    im = pinta_letras(im)
    if 'golpe' in p and 0 <= u - p['golpe'] < .14: im = A.lineas(im, p.get('centro', (.5, .45)), alfa=.75, r0=.30, semilla=int(t * 15))
    if 'n' in p:
        a = p.get('na', .05); N_ = p['n'] if isinstance(p['n'], tuple) else (p['n'],); L = (d - a) / len(N_); k = int(clip((u - a) / (d - a)) * len(N_) * .999)
        if u >= a: im = numero(im, u - a - k * L, N_[k], p.get('nxy', (960, 210)), p.get('nalto', 250))
    if p.get('encima'): im = p['encima'](im, u, d, int(t * 8))
    im = A.vineta(im, .20); return A.destello(im, .8 * max(0, 1 - u / .10) if p.get('destello') or p.get('gris') == 1 else 0)
