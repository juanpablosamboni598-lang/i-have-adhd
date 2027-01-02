"""Escenarios y utilería propios. Cada lugar se construye en su propio origen (ox) y se hornea en una malla."""
from muneco import *
class Lugar:
    def __init__(s, n, ox): s.n, s.ox, s.o = n, ox, []
    def b(s, c, t, col, r=.04, rug=.85, tela=.1, con=(1, 1), rot=None, **k):
        o = bloque('b', (c[0] + s.ox, c[1], c[2]), t, mat(col, rug, tela, **k), r, con, 3)
        if rot: o.rotation_euler = [math.radians(q) for q in rot]
        s.o.append(o); return o
    def e(s, c, t, col, e1=.9, e2=.9, desde=-1., rug=.9, tela=.1, **k): o = superelipse('e', (c[0] + s.ox, c[1], c[2]), t, mat(col, rug, tela, **k), e1, e2, desde, 28, 16); s.o.append(o); return o
    def pega(s, ruta, o, c, w, h, d=(0, 1, 0), N=2): x = pega('p', ruta, o, (c[0] + s.ox, c[1], c[2]), w, h, d, N=N); s.o.append(x); return x
    def fin(s): s.m = hornea(s.o, s.n); s.o = []; return s
def losas(L, x0, x1, y0, y1, col='#D9CDB8', j='#A89A85', w=1.25):
    L.b(((x0+x1)/2, (y0+y1)/2, -.11), (x1-x0+30, y1-y0+30, .12), j, .01); ny = int((y1-y0)/w); nx = int((x1-x0)/w)
    for i in range(nx):
        for k in range(ny): L.b((x0 + (i + .5*(k % 2))*w, y0 + k*w, -.05), (w-.06, w-.06, .1), col, .03, .9, .14)
def ventana(L, x, y, z, w=1.0, h=1.1, vidrio='#5FA9E0'):
    L.b((x, y, z), (w+.25, .16, h+.25), '#FBF4E6', .04); L.b((x, y-.06, z), (w, .12, h), vidrio, .02, .25, 0); L.b((x, y-.13, z), (.07, .05, h), '#FBF4E6', .01); L.b((x, y-.13, z), (w, .05, .07), '#FBF4E6', .01)
def casa(L, x, y, c, c2, techo, w=5, h=5.2):
    L.b((x, y, h/2), (w, 4, h), c, .08, .9, .07); L.b((x, y, .3), (w+.16, 4.16, .6), c2, .05); L.b((x, y, h), (w+.5, 4.5, .28), '#FBF4E6', .07); L.b((x, y, h+.75), (w+.3, 4.3, 1.3), techo, .1)
    for q in (-1, 1):
        for z in (1.8, 3.9): ventana(L, x + q*w*.3, y - 2.02, z)
    L.b((x, y-2.05, 1.05), (1.05, .18, 2.1), c2, .05); L.e((x+.36, y-2.2, 1.0), (.13, .13, .13), '#F2C230', rug=.3)
def arbol(L, x, y, k=1., c=('#4FB65A', '#6CCB62', '#3B9C52')):
    L.b((x, y, .9*k), (.36*k, .36*k, 1.8*k), '#8A5A34', .06)
    for i, (a, b, z, r) in enumerate([(0, 0, 2.6, 1.9), (-.6, .1, 2.2, 1.3), (.65, -.1, 2.3, 1.35), (.1, -.3, 3.3, 1.3)]): L.e((x+a*k, y+b*k, z*k), (r*k, r*k, r*.92*k), c[i % 3], .95, .95)
def farol(L, x, y):
    L.b((x, y, .15), (.5, .5, .3), '#3B4A63', .05); L.b((x, y, 1.7), (.14, .14, 3.0), '#3B4A63', .03); L.b((x, y, 3.25), (.5, .5, .1), '#3B4A63', .03); L.e((x, y, 3.55), (.42, .42, .52), '#FFF0B8', .5, 1, emite=.5, tela=0); L.b((x, y, 3.88), (.56, .56, .12), '#3B4A63', .04, con=(1, 1))
def mata(L, x, y, c, k=1.):
    L.b((x, y, .24*k), (.72*k, .72*k, .48*k), '#C7693C', .05, con=(.8, .8)); L.e((x, y, .62*k), (.86*k, .86*k, .6*k), '#3F9E50', .95, 1)
    for i in range(7): a = i*.9; L.e((x + .30*k*cos(a)*(i > 0), y - .1 + .30*k*sin(a)*(i > 0), (.86 + .05*(i % 2))*k), (.24*k, .24*k, .18*k), c[i % len(c)], .9, 1)
def banca(L, x, y):
    for z, yy in ((.55, 0), (.55, -.26), (.95, .28), (1.2, .3)): L.b((x, y + yy, z), (1.9, .2 if z < .6 else .08, .08 if z < .6 else .2), '#A9683A', .02)
    for q in (-1, 1): L.b((x + q*.75, y - .05, .28), (.1, .6, .55), '#3B4A63', .02); L.b((x + q*.75, y + .33, .85), (.1, .08, .9), '#3B4A63', .02)
def nubes(L, P):
    for x, y, z, k in P:
        for a, b, r in [(0, 0, 2.4), (-1.6, -.3, 1.7), (1.7, -.25, 1.8), (.6, .6, 1.7), (-.7, .5, 1.5)]: L.e((x+a*k*.8, y, z+b*k*.8), (r*k, r*k*.7, r*k*.62), '#FFFFFF', .9, .95, emite=.3, tela=0)
def calle(ox):
    L = Lugar('calle', ox); losas(L, -11, 11, -14, 14); casa(L, -4.3, 8.5, '#F2A7B0', '#B8475A', '#8E3B46'); casa(L, 4.6, 9.5, '#8FD3C1', '#1F7F78', '#2C5F8A', 5.4, 6.2); casa(L, 11, 9, '#F5D68A', '#C98A2B', '#A5552D'); casa(L, -10.6, 9.5, '#B7A6E8', '#6B52B5', '#4B3A8A', 5.4, 6)
    arbol(L, -1.0, 6.6, .95); arbol(L, 7.4, 5.8, 1.1); arbol(L, -6.6, 5.2, 1.1, ('#F2A24B', '#F6B95E', '#E48A3C')); nubes(L, [(-5, 30, 13.5, 2.2), (6, 34, 16.5, 2.8), (-1, 40, 20, 2.6)])
    farol(L, 2.6, 4.6); farol(L, -7.4, 2.4); mata(L, 1.5, 6.6, ['#FF7D8A', '#FFFFFF', '#FFD34E']); mata(L, 5.9, 6.3, ['#C78BF0', '#FFFFFF']); mata(L, -.6, 4.9, ['#FFD34E', '#FF9A5A'], .8); banca(L, 4.6, 5.6)
    # panadería: mostrador con toldo
    L.b((-3.2, 2.2, .55), (3.2, 1.0, 1.1), '#C98A5E', .05); L.b((-3.2, 2.15, 1.13), (3.4, 1.15, .1), '#FBF4E6', .04)
    for i in range(7): L.b((-4.64 + i*.48, 2.1, 3.85), (.48, 1.9, .12), '#E5484D' if i % 2 else '#FBF4E6', .03, rot=(16, 0, 0))
    for q in (-1, 1): L.b((-3.2 + q*1.55, 2.6, 2.0), (.12, .12, 3.8), '#FBF4E6', .03)
    c = L.b((-3.2, 1.68, .56), (2.3, .06, .55), '#7A3F22', .02); L.pega(D.cartel(TMP + '/pan.png', 'PAN DE HOY', 1000, 240, '#7A3F22', '#FFE3A8', 135), c, (-3.2, 1.6, .56), 2.2, .5)
    for i, (x, y) in enumerate([(-4.3, 2.0), (-3.75, 2.2), (-3.2, 2.0), (-2.65, 2.2), (-2.1, 2.0)]): L.e((x, y, 1.30), (.52, .36, .30), '#D98B3A' if i % 2 else '#E5A24E', .8, .9, rug=.6); [L.b((x + k*.12, y - .05, 1.435), (.03, .22, .02), '#F7D9A0', .008, rot=(0, 0, 25)) for k in (-1, 0, 1)]
    return L.fin()
def plaza(ox):
    L = Lugar('plaza', ox); losas(L, -11, 11, -14, 14, '#E0CFC0', '#B09A8A'); H = '#F7E3B0'; W = '#FFFaf0'
    L.b((0, 9, 3.4), (10, 4, 6.8), H, .08, .9, .06); L.b((0, 9, 7.0), (10.6, 4.6, .4), W, .08); L.b((0, 9, 7.9), (6, 4, 1.6), H, .08); L.b((0, 9, 8.8), (6.6, 4.4, .35), W, .08); L.b((0, 8.9, .3), (10.3, 4.6, .6), '#C9A878', .05)
    L.e((0, 6.92, 7.9), (1.35, .2, 1.35), W, .4, 1); L.e((0, 6.86, 7.9), (1.12, .2, 1.12), '#FFFFFF', .4, 1); L.b((0, 6.72, 8.05), (.07, .05, .42), '#222', .01) if False else None
    for x in (-3.9, -1.35, 1.35, 3.9): L.b((x, 6.7, 3.3), (.55, .55, 5.6), W, .1); L.b((x, 6.7, 6.2), (.8, .8, .3), W, .05); L.b((x, 6.7, .7), (.8, .8, .3), W, .05)
    L.b((0, 6.95, 1.75), (1.7, .2, 3.1), '#8A4B2A', .05); L.e((.5, 6.8, 1.6), (.16, .16, .16), '#F2C230', rug=.3); c = L.b((0, 6.2, 5.35), (4.3, .14, .95), '#27406E', .03); L.pega(D.cartel(TMP + '/alc.png', 'ALCALDÍA', 1000, 200, '#27406E', '#FFE08A', 140), c, (0, 6.1, 5.35), 4.0, .8)
    for x in (-2.62, 2.62): ventana(L, x, 6.98, 2.6, 1.5, 1.9)
    farol(L, -4.9, 4.4); farol(L, 4.9, 4.4); mata(L, -1.15, 6.1, ['#FF7D8A', '#FFFFFF'], .9); mata(L, 1.15, 6.1, ['#FF7D8A', '#FFFFFF'], .9); mata(L, -4.0, 5.9, ['#FFD34E', '#FFFFFF']); mata(L, 4.0, 5.9, ['#FFD34E', '#FFFFFF']); banca(L, 6.0, 3.4); banca(L, -6.0, 3.4)
    arbol(L, -6.8, 5.6, 1.15); arbol(L, 6.8, 5.6, 1.15); casa(L, -12, 10, '#8FD3C1', '#1F7F78', '#2C5F8A', 5, 5.6); casa(L, 12, 10, '#F2A7B0', '#B8475A', '#8E3B46', 5, 5.6); nubes(L, [(-7, 32, 15, 2.4), (6, 36, 19, 2.6)])
    for i in range(15): L.b((-6.6 + i*.94, 5.3, 7.0 - .5*sin(pi*i/14)), (.42, .03, .46), ['#E5484D', '#F7C93C', '#3AA3D9', '#4FB65A'][i % 4], .01, con=(.15, 1))
    return L.fin()
def rotura(ox):
    L = Lugar('rotura', ox)
    # ventana rota: hueco en estrella
    v, f = [], []; cx, cz = -2.62, 2.75; n = 11
    for i in range(2*n): a = pi*i/n; r = (.55 + .1*rn(i)) if i % 2 else (.24 + .1*rn(i+3)); v.append((cx + ox + r*cos(a), 6.76, cz + r*1.15*sin(a)))
    v.append((cx + ox, 6.76, cz)); f = [(i, (i+1) % (2*n), 2*n) for i in range(2*n)]; L.o.append(_m('hueco', v, f, mat('#0E1430', .9)))
    for i in range(9): a = 2*pi*i/9 + .3; L.b((cx + (.62 + .1*rn(i))*cos(a), 6.75, cz + (.72 + .1*rn(i))*sin(a)), (.32, .012, .015), '#EAF7FF', .004, rot=(0, -math.degrees(a), 0))
    for i in range(12): L.b((cx + (rn(i) - .5)*1.6, 6.1 - rn(i+9)*.7, .64 if i < 5 else .02), (.16, .12, .02), '#BFE6FA', .005, .2, 0, rot=(0, 0, 360*rn(i+4)))
    return L.fin()
rn = lambda i: (math.sin(i*127.1 + 3.7)*43758.5453) % 1
_m = lambda n, v, f, m: _malla(n, v, f, m, False)
from muneco import _malla
def cuarto(ox, vidrio='#8ECBF5'):
    """Casa de Xeno y Nina: mesa a la izquierda (x=-3), camas a la derecha (x=3)."""
    L = Lugar('cuarto', ox)
    for i in range(16): L.b((-7.5 + i, 0, -.05), (.97, 13, .1), ['#C98F5A', '#D29A64', '#BF8450'][i % 3], .015, .6, .16)
    L.b((0, 4.6, 4.5), (17, .3, 9.2), '#F6D9B8', .02, .9, .05); L.b((-8.2, 0, 3), (.3, 10, 6.2), '#F1CFA9', .02); L.b((8.2, 0, 3), (.3, 10, 6.2), '#F1CFA9', .02); L.b((0, 4.4, .3), (16.4, .14, .6), '#FFF7EA', .03); L.b((0, 4.4, 1.7), (16.4, .1, .1), '#E9B98C', .02)
    for i in range(27): L.b((-7.8 + i*.6, 4.43, 5.2), (.06, .03, 6.9), '#EFC79D', .005)
    for x in (-3.0, 3.0): ventana(L, x, 4.4, 3.5, 1.8, 1.7, vidrio); [L.b((x + q*1.25, 4.2, 3.5), (.55, .12, 2.5), '#E5686D', .05) for q in (-1, 1)]; L.b((x, 4.15, 4.85), (3.2, .1, .1), '#8A5A34', .03)
    L.b((0, 4.38, 1.6), (1.5, .16, 3.2), '#8A5A34', .05); L.e((.5, 4.2, 1.6), (.15, .15, .15), '#F2C230', rug=.3)
    # mesa
    L.b((-3, .9, 1.0), (3.0, 1.5, .14), '#A9683A', .05, .5); [L.b((-3 + a*1.3, .9 + b*.55, .48), (.16, .16, .95), '#8A5230', .04) for a in (-1, 1) for b in (-1, 1)]; L.e((-4.15, 1.1, 1.4), (.32, .32, .5), '#3AA3D9', .5, 1); [L.e((-4.15 + .14*cos(i*1.6), 1.1 + .14*sin(i*1.6), 1.78 + .06*(i % 2)), (.22, .22, .2), ['#FFD34E', '#FF7D8A', '#FFFFFF', '#C78BF0'][i]) for i in range(4)]
    L.e((0, -.4, .02), (4.6, 3.4, .06), '#4C8DD0', .4, 1); L.e((0, -.4, .035), (3.9, 2.8, .06), '#F6E3B4', .4, 1); L.e((0, -.4, .05), (3.1, 2.2, .06), '#E5686D', .4, 1)
    # camas
    for x, c in ((2.0, '#3FA65F'), (5.2, '#F2917F')): L.b((x, 2.6, .45), (2.1, 3.4, .5), '#8A5A34', .06); L.b((x, 2.55, .82), (1.95, 3.25, .36), '#FFFFFF', .1); L.b((x, 4.15, 1.2), (2.2, .2, 1.9), '#A9683A', .08); L.b((x, 3.65, 1.12), (1.3, .75, .28), '#EAF3FF', .12); (L.b((x, 1.9, 1.02), (2.08, 2.1, .16), c, .07) if x > 3 else None)
    L.b((3.6, 3.7, .6), (.8, .8, 1.2), '#C98F5A', .05); L.e((3.6, 3.7, 1.75), (.62, .62, .5), '#FFE7A8', .4, 1, emite=1.4, tela=0); L.b((3.6, 3.7, 1.35), (.12, .12, .3), '#8A5230', .03)
    L.b((-6.3, 3.9, 1.5), (2.2, .9, 3), '#9ED0C0', .06); [L.b((-6.3, 3.42, .55 + i*.95), (1.9, .08, .8), '#7DBBA8', .03) for i in range(3)]
    return L.fin()
# --- utilería que se mueve
def grupo(objs, p=(0, 0, 0), n='util'): v = vacio(n, p); o = hornea(objs, n); o.location = Vector(o.location); cuelga([o], v); return v
def pelota(): return grupo([superelipse('p', (0, 0, 0), (.5, .5, .5), mat('#FFFFFF', .5), 1, 1, N=32, K=20)] + [superelipse('m', (.225*sin(a)*cos(b), .225*sin(a)*sin(b), .225*cos(a)), (.17, .17, .17), mat('#E5484D', .5), 1, 1, N=16, K=10) for a, b in [(0, 0), (1.1, 0), (1.1, 1.26), (1.1, 2.5), (1.1, 3.77), (1.1, 5.03), (2.04, .63), (2.04, 1.9), (2.04, 3.14), (2.04, 4.4), (2.04, 5.6), (3.14, 0)]])
def paraguas(col='#7A3FB0'):
    o = [superelipse('d', (0, 0, 0), (2.5, 2.5, 1.0), mat(col, .7, .1), .9, 1, 0., 32, 10), tubo('palo', [(0, 0, .5), (0, 0, -.5), (0, 0, -1.75)], .035, mat('#5A3A22', .6)), superelipse('p', (0, 0, .53), (.1, .1, .16), mat('#F2C230', .4), .9, 1, N=16, K=8)]
    for i in range(8): a = pi*i/4; o.append(tubo('v', [(1.255*cos(u)**.9*cos(a), 1.255*cos(u)**.9*sin(a), .505*sin(u)**.9) for u in [pi/2*k/8*.98 + .001 for k in range(9)]], .014, mat('#4A2370', .7)))
    return grupo(o)
def maleta(): return grupo([bloque('m', (0, 0, .42), (1.1, .42, .8), mat('#C7743C', .6, .12), .07), bloque('a', (0, 0, .9), (.4, .1, .06), mat('#5A2F18', .6), .02), bloque('a', (-.18, 0, .85), (.06, .1, .12), mat('#5A2F18', .6), .02), bloque('a', (.18, 0, .85), (.06, .1, .12), mat('#5A2F18', .6), .02)] + [bloque('c', (q*.3, -.005, .42), (.1, .44, .82), mat('#7A4320', .6), .03) for q in (-1, 1)])
def sanduche(): return grupo([bloque('p', (0, 0, 0), (.62, .5, .13), mat('#E5A24E', .7, .1), .05), bloque('l', (0, 0, .085), (.68, .55, .05), mat('#6CCB62', .8), .02), bloque('t', (0, 0, .13), (.6, .5, .05), mat('#E5484D', .6), .02), bloque('q', (0, 0, .175), (.66, .54, .04), mat('#FFD34E', .6), .015), bloque('p', (0, 0, .26), (.62, .5, .14), mat('#E5A24E', .7, .1), .06)])
def cobija(col='#F2917F'): return grupo([bloque('c', (0, 0, 0), (1.25, .7, .22), mat(col, .95, .15), .09), bloque('c', (0, 0, .2), (1.2, .66, .2), mat(col, .95, .15), .09)] + [bloque('r', (q*.35, -.005, .1), (.12, .73, .46), mat('#FFF4E6', .95), .05) for q in (-1, 1)])
def manta(col='#F2917F'): return grupo([bloque('m', (0, 0, 0), (1.95, 2.15, .52), mat(col, .95, .15), .16)] + [bloque('r', (0, y, .015), (1.97, .16, .53), mat('#FFF4E6', .95), .15) for y in (-.7, 0, .7)] + [bloque('d', (0, 1.02, .02), (1.99, .3, .56), mat('#FFF4E6', .95), .13)])
def caja(): return grupo([bloque('c', (0, 0, .3), (1.7, 1.5, .6), mat('#C98F5A', .8, .15), .04)] + [bloque('t', (0, -.76, .12 + i*.36), (1.74, .05, .16), mat('#A9683A', .8, .1), .02) for i in range(2)])
def calendario():
    b = grupo([bloque('c', (0, 0, 0), (1.5, .1, 1.7), mat('#FFFFFF', .8), .03)] + [bloque('a', (q*.45, -.03, .88), (.08, .12, .16), mat('#777E8A', .4), .02) for q in (-1, 1)]); ca = {}
    for d, x in (('LUNES', 225), ('MARTES', 200), ('MIÉRCOLES', 136), ('JUEVES', 215), ('VIERNES', 200)):
        t = _malla('hoja', [(-.72, -.056, -.8), (.72, -.056, -.8), (.72, -.056, .8), (-.72, -.056, .8)], [(0, 1, 2, 3)], mat_dibujo(D.cartel(f'{TMP}/dia_{d[:3]}.png', d, 1000, 1110, '#FFFFFF', '#27324E', x, '#E5484D')), False); u = t.data.uv_layers.new()
        for i, q in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): u.data[i].uv = q
        cuelga([t], b); ca[d[:3]] = t
    b['hojas'] = 1; return b, ca
class Nube:
    """Nube personal con lluvia. pon(x, y, z, k, t, lluvia): k = tamaño, lluvia 0-1."""
    NG = 110
    def __init__(s, n):
        c = mat('#97A5BF', .95, .06); s.v = grupo([superelipse('n', (a, b, z), (r, r*.85, r*.72), c, .92, .95, N=28, K=16) for a, b, z, r in [(0, 0, 0, 1.05), (-.55, .03, -.08, .8), (.56, .0, -.07, .84), (-.25, -.12, .25, .75), (.28, -.05, .27, .72), (0, .2, .1, .9)]], n=n)
        g = mat('#4FB4F5', .15, 0, .55); V, F = [], []
        for i in range(s.NG): k = len(V); V += [(0, 0, 0)]*6; F += [(k, k+1, k+2), (k+1, k, k+3), (k, k+2, k+3), (k+2, k+1, k+3)] ; V = V[:k+4]
        s.g = _malla('gotas', V, F, g, False); s.c = _malla('charco', [(cos(a)*r, sin(a)*r*.8, 0) for r in (1,) for a in [2*pi*i/40 for i in range(40)]], [tuple(range(40))], mat('#3F9FE8', .08), False)
    def pon(s, x, y, z, k, t, ll=1., piso=.02, charco=0., sobre=None):
        s.v.location = (x, y, z + .05*sin(t*3)); s.v.scale = (max(k, .001)*1.0,)*3; co = []; h = z - .25*k - piso
        for i in range(s.NG):
            u = (t*2.6 + rn(i)) % 1; n = int(t*2.6 + rn(i)); a = rn(i*5.3 + n*7.1 + 31)*2*pi; r = .78*k*rn(i*3.7 + n*2.9 + 11)**.5; X, Y, Z = x + r*cos(a), y + r*.8*sin(a), z - .25*k - h*u; on = rn(i + 90) < ll and k > .3; w, L = (.0115, .30) if on else (0, 0)
            if sobre and r < .5*max(k, .8) and Z < sobre: Z, L = sobre, .07 if Z > sobre - .22 else 0; w = w*1.6 if L else 0
            co += [(X-w, Y-w, Z), (X+w, Y-w, Z), (X, Y+w, Z), (X, Y, Z+L)]
        s.g.data.vertices.foreach_set('co', [q for p in co for q in p]); s.g.data.update(); s.c.location = (x, y, piso + .012); s.c.scale = (max(charco, .001),)*2 + (1,)
    def fuera(s): s.pon(0, 300, 0, .001, 0, 0)
