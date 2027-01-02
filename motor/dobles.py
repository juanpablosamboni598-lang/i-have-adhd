"""Dobles de Xeno y utilería del 003: accesorios que cuelgan de la cabeza o la espalda, Xeno viejo, Nico, pan, pato y canasto."""
from canicas import *
ZF = ZT + .345   # centro de la cabeza
def pon(s, objs, donde='cabeza', n='extra'):
    """Cuelga piezas medidas a escala 1, aunque el muñeco ya esté encogido."""
    o = hornea(objs, n); k = s.J['raiz'].scale.copy(); s.J['raiz'].scale = (1, 1, 1); cuelga([o], s.J[donde]); s.J['raiz'].scale = k; return o
def rodillas(s, col):
    """Tapas del color del pantalón para cuando se sienta con las piernas colgando. Escondidas el resto del tiempo."""
    s.rod = [pon(s, [bloque('r', (.325*q, 0, .60), (.63, .605, .07), mat(col, .82, .17), .03)], 'pierna' + l, 'rodilla') for q, l in ((-1, 'I'), (1, 'D'))]
    for o in s.rod: o.hide_render = True
    return s
def _gira(o, *r): o.rotation_euler = [math.radians(q) for q in r]; return o
def xeno_curita():
    s = xeno('curita'); _t = lambda c, t, m: _gira(bloque('c', c, t, m, .02), 0, -22, 0)
    pon(s, [_t((0, -.372, ZF - .085), (.30, .05, .10), mat('#E39A62', .7, .05)), _t((0, -.386, ZF - .085), (.11, .05, .105), mat('#FFE6CC', .8))]); return s
def xeno_quemado():
    s = xeno('quemado', verde='#1B7F3D', negro='#2A2422', ama='#8A5A1E'); h = mat('#15110F', .95)
    pon(s, [superelipse('q', c, t, h, .9, 1, N=14, K=8) for c, t in (((-.30, -.24, ZF + .42), (.26, .22, .16)), ((.26, -.20, ZF + .50), (.30, .26, .16)), ((.02, .18, ZF + .545), (.34, .30, .10)))] + [_gira(bloque('t', c, (.11, .03, .05), mat('#6B5F5C', .95), .012), 0, g, 0) for c, g in (((-.25, -.362, ZF - .16), 20), ((.22, -.366, ZF - .20), -15), ((.05, -.374, ZF - .09), 35))])
    for i, (x, l) in enumerate(((-.22, .30), (.08, .36), (.28, .26))): pon(s, [_gira(tubo('p', [(0, 0, 0), (.02, 0, l*.5), (-.03, 0, l)], .03, h), 0, x*80, 0)], n='p').location = (x, .02, ZF + .52)
    return s
def pato_p():
    """Pato sentado: cuerpo aparte de la cabeza para que pueda girarla."""
    B, N_ = mat('#FFFFFF', .8, .08), mat('#FF9A2E', .6)
    c = grupo([superelipse('c', (0, .04, .22), (.56, .72, .42), B, .8, 1), _gira(superelipse('q', (0, .42, .34), (.26, .26, .16), B, .8, 1), 30, 0, 0)] + [superelipse('a', (q*.28, .06, .25), (.12, .46, .28), mat('#E8EEF5', .85, .08), .8, 1) for q in (-1, 1)], n='pato')
    k = grupo([superelipse('k', (0, 0, .10), (.30, .30, .46), B, .7, 1), superelipse('h', (0, -.02, .38), (.38, .38, .36), B, .9, 1), superelipse('b', (0, -.25, .34), (.22, .24, .07), N_, .6, .9)] + [superelipse('o', (q*.155, -.12, .43), (.06, .06, .09), mat('#14121A', .2), 1, 1, N=12, K=8) for q in (-1, 1)], (0, -.20, .36), 'pato_k'); k.location = (0, -.20, .36)
    cuelga([k], c); return c, k
def xeno_pato():
    s = xeno('patito'); c, k = pato_p(); c.location = (0, .0, ZF + .50); cuelga([c], s.J['cabeza']); s.pato_k = k
    return s
def xeno_cama():
    """Lleva la cama de pie en la espalda, como caparazón."""
    s = xeno('encamado'); m, a, c = mat('#8A5A34', .7, .1), mat('#CFE4FF', .9, .05), mat('#3FA65F', .95, .15); y = .62
    pon(s, [bloque('b', (0, y + .30, 1.75), (1.9, .22, 2.9), m, .05), bloque('c', (0, y + .08, 1.75), (1.78, .26, 2.78), mat('#FFFFFF', .9, .05), .08), bloque('m', (0, y - .0, 1.15), (1.86, .30, 1.55), c, .07), bloque('a', (0, y - .08, 2.82), (1.1, .22, .46), a, .08), bloque('r', (0, y + .12, 3.28), (2.0, .62, .18), mat('#A9683A', .7, .1), .05)] + [bloque('p', (q*.80, y - .02, .36), (.16, .5, .16), m, .03) for q in (-1, 1)] + [bloque('co', (q*.50, -.02, 1.72), (.13, .74, .92), mat('#FFF6E0', .9), .03) for q in (-1, 1)], 'torso', 'cama'); return s
def xeno_viejo():
    s = xeno('viejo', verde='#7FAE8E', verde2='#5B8A6C', azul='#5B6690', negro='#4A4754', ama='#E3C777', cpelo='#C3CCDA', cara=dict(ceja='#A9B4C6', arrugas=True)); b = mat('#C3CCDA', .85, .14)
    pon(s, [superelipse('barba', (0, -.25, ZF - .42), (.64, .32, .30), b, .7, .9), superelipse('punta', (0, -.27, ZF - .60), (.42, .26, .34), b, .8, .9)]); return s
def gorro_lana(s, col='#7B4BB3', pom='#FF9A2E'):
    """Gorro morado con pompón: la pista que une a Nico niño con Nico viejo."""
    L = [superelipse('g', (0, .03, ZF + .17), (.90, .86, .80), mat(col, .9, .2), .8, .92, 0.), superelipse('b', (0, .02, ZF + .20), (.95, .91, .20), mat('#5F3592', .95, .2), .5, .92), superelipse('p', (0, .03, ZF + .64), (.30, .30, .28), mat(pom, .95, .25), 1, 1)]
    return pon(s, L, n='gorro')
def nico(): s = vecino('nico', '#C98F66', '#E3A32B', '#3F6FB5', '#6B3E22', '#2B1A14', 'saco', '#F7E9C8', '#FFFFFF', dict(rubor='#E8795E', cejas='#2B1A14'), 'liso', alto=.84); s.alto = .84; gorro_lana(s); return s
def nico_viejo():
    s = vecino('nicov', '#C98F66', '#E3A32B', '#3F6FB5', '#6B3E22', '#F1EEEA', 'saco', '#F7E9C8', '#FFFFFF', dict(rubor='#E8795E', cejas='#F1EEEA', arrugas=True), 'lados', alto=.97); s.alto = .97; gorro_lana(s); b = mat('#F6F3EF', .85, .12)
    pon(s, [superelipse('barba', (0, -.28, ZF - .37), (.52, .26, .24), b, .8, .9)] + [superelipse('pb', (q*.27, -.22, ZF - .24), (.16, .24, .26), b, .8, .9) for q in (-1, 1)]); return s
_MIGA, _COR = '#FFE9BE', '#D98A3C'
def pan(): return grupo([superelipse('p', (0, 0, 0), (.95, .42, .36), mat(_COR, .7, .1), .8, .9)] + [_gira(superelipse('c', (x, -.02, .165), (.07, .30, .05), mat(_MIGA, .8), .8, 1, N=12, K=8), 0, 0, 28) for x in (-.24, 0, .24)])
def medio_pan(q=1): return grupo([superelipse('p', (q*.02, 0, 0), (.52, .42, .36), mat(_COR, .7, .1), .8, .9), superelipse('m', (-q*.235, 0, 0), (.08, .36, .30), mat(_MIGA, .9, .1), .9, .9), _gira(superelipse('c', (q*.06, -.02, .165), (.07, .30, .05), mat(_MIGA, .8), .8, 1, N=12, K=8), 0, 0, 28)])
def canasto():
    L = [superelipse('c', (0, 0, .26), (.86, .70, .52), mat('#C28A4E', .9, .2), .35, .9), superelipse('b', (0, 0, .50), (.94, .78, .10), mat('#9A6632', .9, .2), .5, .9), tubo('a', [(.42*cos(u), 0, .50 + .46*sin(u)) for u in [pi*i/14 for i in range(15)]], .035, mat('#9A6632', .9, .2))]
    return grupo(L + [superelipse('n', (.20*cos(a), .16*sin(a), .56), (.28, .28, .26), mat(c, .6), 1, 1, N=16, K=10) for a, c in ((0, '#FF9A2E'), (1.6, '#E5484D'), (3.1, '#FF9A2E'), (4.6, '#6CCB62'))])
def fruta(c): return grupo([superelipse('n', (0, 0, 0), (.28, .28, .26), mat(c, .6), 1, 1, N=18, K=12)])
def curita(): m = mat('#E9A877', .7, .05); return grupo([bloque('c', (0, 0, 0), (.34, .115, .04), m, .02), bloque('g', (0, 0, .01), (.13, .12, .04), mat('#F7D9BC', .8), .015)])
def farolito():
    L = Lugar('farolito', 0); farol(L, 0, 0); return grupo(L.o, n='farolito')
