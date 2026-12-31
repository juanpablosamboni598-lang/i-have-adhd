"""Canicas, frascos y los decorados del Short 002: fachadas, colección de Xeno, cocina de la abuela y recuerdos."""
from lugares import *
from muneco import _malla
COL = dict(roja='#F0373C', verde='#35C24E', azul='#2F7BF5', morada='#9A4FE8', naranja='#FF8A24', celeste='#4FD0F0', rosa='#FF6FAE', oro='#FFBC16')
def mat_can(c, luz=.12):
    m = mat(COL.get(c, c), (.12), 0, .18 if c == 'oro' and luz == .12 else luz); return m
def mat_vidrio(col, borde=.55, e=1.):
    """Vidrio barato: transparente al centro, color en el borde."""
    m = bpy.data.materials.new('vidrio'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; [N.remove(n) for n in list(N) if n.type == 'BSDF_PRINCIPLED']
    t = N.new('ShaderNodeBsdfTransparent'); k = N.new('ShaderNodeEmission'); k.inputs[0].default_value = rgb(col); k.inputs[1].default_value = e; w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = borde; r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .12; r.inputs['To Min'].default_value = .05; r.inputs['To Max'].default_value = .95; x = N.new('ShaderNodeMixShader')
    L.new(w.outputs['Facing'], r.inputs['Value']); L.new(r.outputs[0], x.inputs[0]); L.new(t.outputs[0], x.inputs[1]); L.new(k.outputs[0], x.inputs[2]); L.new(x.outputs[0], N['Material Output'].inputs[0]); return m
def esferita(r, N=14, K=8): return [(r*cos(pi*i/K - pi/2)*cos(2*pi*j/N), r*cos(pi*i/K - pi/2)*sin(2*pi*j/N), r*sin(pi*i/K - pi/2)) for i in range(K+1) for j in range(N)], [(i*N+j, i*N+(j+1) % N, (i+1)*N+(j+1) % N, (i+1)*N+j) for i in range(K) for j in range(N)]
class Canicas:
    """Muchas canicas en una malla. pon([(x, y, z, r), ...]); el color va por turno."""
    def __init__(s, n, N, cols):
        import numpy as np; s.np = np; s.N = N; v, f = esferita(1.); s.b = np.array(v, np.float32); M = len(v); F = [tuple(q + i*M for q in c) for i in range(N) for c in f]; s.o = _malla(n, [(0, 0, 0)]*(M*N), F, mat_can(cols[0])); [s.o.data.materials.append(mat_can(c)) for c in cols[1:]]; s.o.visible_shadow = N > 100; s.o.data.polygons.foreach_set('material_index', [i % len(cols) for i in range(N) for _ in f])
    def pon(s, P, ox=0):
        a = s.np.zeros((s.N, 4), s.np.float32); a[:, 1] = 300
        if len(P): a[:len(P)] = P[:s.N]
        a[:, 0] += ox; s.o.data.vertices.foreach_set('co', (s.b[None]*a[:, None, 3:] + a[:, None, :3]).ravel()); s.o.data.update()
    def fuera(s): s.pon([])
def canica(c):
    """Canica grande con remolino, radio 1."""
    v, f = esferita(1., 40, 24); o = _malla('c', v, f, mat_can(c)); L = [o]
    for k in range(3): L.append(tubo('r', [(.955*cos(.9*sin(u*2 + k*2.1))*cos(u + k*2.1), .955*cos(.9*sin(u*2 + k*2.1))*sin(u + k*2.1), .955*sin(.9*sin(u*2 + k*2.1))) for u in [2.6*i/22 for i in range(23)]], .082, mat("#B45E00" if c == "oro" else "#FFF6DC", .15, 0, .25)))
    return grupo(L, n='canica_' + c)
_VF = {}
def vf(col='#DDF1FF'): _VF.setdefault(col, mat_vidrio(col, .5, .85)); return _VF[col]
def frasco_p(x, y, z, k, cols, lleno=1., nombre=None, tinta='#C8262E', tapa='#C98F5A'):
    """Piezas de un frasco: vidrio, tapa, canicas y etiqueta."""
    L = [tubo('v', [(x, y, z + .02*k), (x, y, z + .5*k), (x, y, z + 1.*k)], .42*k, vf()), superelipse('t', (x, y, z + 1.07*k), (.80*k, .80*k, .20*k), mat(tapa, .6, .1), .3, 1, N=28, K=10)]; L[0].visible_shadow = False
    r = .115*k; n = 0
    for q in range(int(7*lleno)):
        for i in range(9 if q % 2 else 8):
            a = 2*pi*i/(8 if i < 8 else 1) + q*.4; d = .285*k if i < 8 else 0; v, f = esferita(r, 12, 7); o = _malla('c', v, f, mat_can(cols[(n*5 + q) % len(cols)])); o.location = (x + d*cos(a), y + d*sin(a), z + .13*k + q*.135*k); L.append(o); n += 1
    if nombre: b = bloque('e', (x, y - .425*k, z + .46*k), (.80*k, .03, .30*k), mat('#FFF8E8', .9), .01); L += [b, pega('p', D.cartel(f'{TMP}/et_{nombre}.png', nombre, 900, 330, '#FFF8E8', tinta, 118 if len(nombre) > 8 else 165), b, (x, y - .44*k, z + .46*k), .78*k, .28*k, N=2)]
    return L
def frasco(cols, lleno=1., nombre=None, tinta='#C8262E'): return grupo(frasco_p(0, 0, 0, 1, cols, lleno, nombre, tinta), n='frasco')
def cuadro_xeno(L, x, y, z, w, **k):
    b = L.b((x, y, z), (w, .1, w*1.1), '#A9683A', .03); L.b((x, y - .04, z), (w*.82, .08, w*.92), '#BFE3F5', .01); L.e((x, y - .10, z + w*.02), (w*.62, .06, w*.60), '#F7EFEA', .5, .8); r = f'{TMP}/cuadro_{abs(int(x*10))}{int(z*10)}.png'; D.cara_xeno(r, **k); c = L.b((x, y - .125, z + w*.0), (w*.56, .012, w*.45), '#F7EFEA', .004); L.o.append(pega('p', r, c, (x + L.ox, y - .14, z), w*.52, w*.416, N=8)); L.e((x, y - .13, z + w*.27), (w*.70, .08, w*.30), '#1D1A25', .6, .8, -.1); L.b((x, y - .16, z + w*.23), (w*.5, .04, w*.06), '#FFC21A', .01)
def flores(L, x, y, z, k, c, n=6):
    L.b((x, y, z + .2*k), (.5*k, .5*k, .4*k), c[0], .04, con=(.8, .8)); L.e((x, y, z + .55*k), (.72*k, .7*k, .5*k), '#3F9E50', .95, 1); [L.e((x + .27*k*cos(i*1.05), y - .16*k + .24*k*sin(i*1.05), z + (.74 + .05*(i % 2))*k), (.22*k,)*3, c[1 + i % (len(c)-1)], .9, 1) for i in range(n)]
def fachadas(ox):
    """Casa de Xeno en x=0 y casa de la abuela en x=14. Las puertas son utilería: giran."""
    L = Lugar('fachadas', ox); losas(L, -9, 23, -13, 2, '#DCCDB6', '#A89A85')
    for x, c, z, m in ((0, '#F6B27A', '#C9693A', '#FFF4E2'), (14, '#F7D9DF', '#C0647E', '#FFFFFF')):
        for a, w, h, z0 in ((-3.35, 5.1, 7, 3.5), (3.35, 5.1, 7, 3.5), (0, 1.62, 3.4, 5.30)): L.b((x + a, 3.6, z0), (w, .5, h), c, .03, .9, .07)
        for a in (-3.35, 3.35): L.b((x + a, 3.3, .45), (5.1, .2, .9), z, .04); ventana(L, x + a*.86, 3.3, 2.75, 1.5, 1.6, '#7CC3EE'); L.b((x + a*.86, 3.15, 1.72), (1.9, .5, .3), z, .04); [L.e((x + a*.86 - .7 + i*.35, 3.02, 2.02 + .06*(i % 2)), (.38, .38, .36), ('#FF7D8A', '#FFFFFF', '#FFD34E')[i % 3] if x else ('#FFD34E', '#FF9A5A')[i % 2], .9, 1) for i in range(5)]
        for a in (-.93, .93): L.b((x + a, 3.28, 1.85), (.24, .3, 3.7), m, .04)
        L.b((x, 3.28, 3.72), (2.1, .3, .26), m, .04); L.b((x, 5.3, 1.8), (3.6, .3, 4), '#A8705A', .02); L.b((x, 4.6, 3.75), (3, 2.0, .3), '#6B463E', .02); L.b((x + .35, 5.1, 2.6), (.8, .08, 1.0), '#F7D98A', .02); [L.b((x + a, 4.5, 1.8), (.3, 1.4, 4), '#6B463E', .02) for a in (-1.3, 1.3)]; L.b((x, 4.4, .1), (2.6, 1.8, .22), '#A9683A', .02); L.b((x, 2.75, .10), (2.6, 1.3, .22), '#EFE6D6', .04); L.b((x, 2.55, .22), (1.5, .75, .05), z, .02)
        for i in range(9): L.b((x - 2.0 + i*.5, 2.75, 4.35), (.5, 1.5, .12), (z if i % 2 else '#FFFAF0'), .03, rot=(18, 0, 0))
        L.b((x, 3.6, 7.2), (12, 1.2, .4), m, .06)
    flores(L, -1.75, 2.5, 0, 1.2, ['#C7693C', '#FFD34E', '#FF7D8A']); flores(L, 1.75, 2.5, 0, 1.2, ['#C7693C', '#FFFFFF', '#FF7D8A'])
    for x, k in ((12.1, 1.3), (12.9, .85), (15.9, 1.3), (15.1, .85), (11.3, 1.)): flores(L, x, 2.4 - .2*k, 0, k, ['#4FA3C7', '#C78BF0', '#FFFFFF', '#FFD34E'])
    arbol(L, 7, 3.6, 1.15); arbol(L, -8, 3.6, 1.1, ('#F2A24B', '#F6B95E', '#E48A3C')); farol(L, 7.0, 1.4); return L.fin()
def puerta(c, c2):
    """Bisagra en el origen; mide 1,62 x 3,55 hacia +x."""
    return grupo([bloque('p', (.81, 0, 1.80), (1.60, .14, 3.55), mat(c, .6, .1), .03)] + [bloque('t', (.81, -.08, z), (1.15, .05, h), mat(c2, .6, .1), .02) for z, h in ((1.0, 1.3), (2.6, 1.3))] + [superelipse('m', (1.42, -.14, 1.75), (.17, .17, .17), mat('#F2C230', .3), 1, 1, N=16, K=10)])
def coleccion(ox):
    L = Lugar('coleccion', ox); W = '#6C7FD0'
    for i in range(18): L.b((-8.5 + i, 0, -.05), (.97, 14, .1), ['#B97F4E', '#C48A58', '#AE7445'][i % 3], .015, .6, .16)
    L.b((0, 4.6, 4.5), (18, .3, 9.2), W, .02, .9, .05); L.b((-8.2, 0, 3), (.3, 10, 6.2), '#5F72C2', .02); L.b((8.2, 0, 3), (.3, 10, 6.2), '#5F72C2', .02); L.b((0, 4.4, .25), (16.4, .14, .5), '#EEF1FF', .03)
    T = [['roja'], ['verde'], ['azul'], ['morada'], ['naranja'], ['celeste'], ['verde'], ['rosa']]; k = 0
    for z in (1.25, 2.75, 4.25):
        L.b((0, 4.0, z - .08), (12.4, .95, .14), '#8A5A34', .03)
        for i in range(10):
            x = -5.4 + i*1.2; c = T[(k*3 + i) % 8]; k += (i == 9); e = (z == 2.75 and {4: 'CUMPLEAÑOS', 5: 'TAREAS'}.get(i)) or None; c = ['roja'] if e == 'CUMPLEAÑOS' else ['verde'] if e else c
            L.o += frasco_p(x + ox, 3.95, z, 1.12, c, .55 + .45*rn(i + z), e, '#C8262E' if e != 'TAREAS' else '#1E7A35')
    for x in (-6.15, 0, 6.15): L.b((x, 4.35, 2.8), (.14, .3, 5.4), '#8A5A34', .02)
    L.b((0, 1.0, 1.02), (4.6, 1.5, .14), '#D9A066', .05, .5); [L.b((a*2.1, 1.0 + b*.55, .48), (.18, .18, .95), '#A9683A', .04) for a in (-1, 1) for b in (-1, 1)]
    L.e((0, -1.2, .02), (6.5, 4, .06), '#F2C44E', .4, 1); L.e((0, -1.2, .035), (5.6, 3.3, .06), '#FFF3D2', .4, 1); L.e((0, -1.2, .05), (4.6, 2.6, .06), '#3FA59B', .4, 1); return L.fin()
def sala(ox):
    L = Lugar('sala', ox)
    for i in range(16):
        for j in range(12): L.b((-7.5 + i, -7.5 + j, -.05), (.98, .98, .1), '#F6E7CF' if (i + j) % 2 else '#D98C78', .015, .5, .08)
    L.b((0, 4.6, 4.5), (17, .3, 9.2), '#BFE3D3', .02, .9, .05); L.b((-8.2, 0, 3), (.3, 10, 6.2), '#B2D8C7', .02); L.b((8.2, 0, 3), (.3, 10, 6.2), '#B2D8C7', .02); L.b((0, 4.4, .3), (16.4, .14, .6), '#FFF7EA', .03)
    for i in range(20): L.b((-7.6 + i*.8, 4.44, 5.2), (.3, .02, 6.4), '#CDEBDD', .005)
    # cocina a la izquierda
    L.b((-4.6, 3.6, .65), (5.4, 1.4, 1.3), '#F2917F', .05); L.b((-4.6, 3.55, 1.34), (5.6, 1.55, .12), '#FFF7EA', .03); [L.b((-6.4 + i*1.25, 2.88, .66), (1.05, .06, .95), '#E57F6D', .03) for i in range(4)]; [L.e((-6.0 + i*1.25, 2.80, .95), (.1, .1, .1), '#FFF7EA') for i in range(4)]
    L.e((-3.4, 3.5, 1.62), (.95, .95, .5), '#3AA3D9', .4, 1); L.e((-3.4, 3.5, 1.92), (.98, .98, .16), '#2C86B5', .6, 1); L.e((-3.4, 3.5, 2.03), (.16, .16, .14), '#222222'); L.e((-5.0, 3.5, 1.66), (.6, .6, .55), '#F7C93C', .6, 1); L.b((-4.6, 4.1, 3.9), (4.6, .7, .1), '#A9683A', .03)
    for i in range(6): L.e((-6.4 + i*.72, 4.05, 4.2), (.42, .42, .5), ['#FFFFFF', '#F7C93C', '#E5686D', '#FFFFFF', '#5FA9E0', '#F7C93C'][i], .5, 1)
    ventana(L, .3, 4.4, 3.5, 1.9, 1.8, '#8ECBF5'); [L.b((.3 + q*1.3, 4.2, 3.5), (.5, .12, 2.5), '#FFF7EA', .05) for q in (-1, 1)]; L.b((.3, 4.15, 4.9), (3.3, .1, .1), '#8A5A34', .03); flores(L, .3, 4.0, 2.35, .6, ['#4FA3C7', '#C78BF0', '#FFFFFF', '#FFD34E'])
    for x, z, w, k in ((3.0, 4.1, 1.15, dict(boca='risa', ojos='feliz')), (4.5, 3.4, 1.3, dict(boca='sonrisa')), (3.05, 2.65, .95, dict(boca='o', ojos='grande')), (5.95, 4.2, 1.0, dict(boca='lado', ojos='medio'))): cuadro_xeno(L, x, 4.4, z, w, **k)
    # sillón y lámpara
    L.b((5.0, 2.7, .6), (2.1, 1.6, .7), '#7C6BC4', .12); L.b((5.0, 3.4, 1.4), (2.1, .5, 1.9), '#7C6BC4', .14); [L.b((5.0 + q*1.05, 2.6, .95), (.4, 1.6, .9), '#6B5AB2', .12) for q in (-1, 1)]; L.b((5.0, 2.5, 1.0), (1.6, 1.3, .2), '#FFD98A', .08)
    # mesa con mantel
    L.b((0, .9, 1.02), (3.4, 1.7, .12), '#FFF7EA', .04); L.b((0, .04, .86), (3.4, .05, .34), '#E5686D', .02); [L.b((-1.5 + i*.5, .01, .84), (.24, .04, .30), '#FFF7EA', .01) for i in range(7)]; [L.b((a*1.45, .9 + b*.65, .48), (.18, .18, .95), '#A9683A', .04) for a in (-1, 1) for b in (-1, 1)]
    L.e((0, -1.8, .02), (6, 3.4, .06), '#7C6BC4', .4, 1); L.e((0, -1.8, .035), (5.2, 2.8, .06), '#FFE7B8', .4, 1); return L.fin()
def recuerdo(ox):
    """Piso redondo dentro de una canica: el fondo es luz dorada."""
    L = Lugar('recuerdo', ox); L.e((0, 0, -.12), (6.0, 6.0, .28), '#C98F5A', .3, 1); L.e((0, 0, .02), (5.0, 5.0, .06), '#F2917F', .4, 1); L.e((0, 0, .035), (4.2, 4.2, .06), '#FFE7B8', .4, 1); return L.fin()
def esfera_vidrio(r=3.5, col='#FFB41E'):
    v, f = esferita(r, 72, 44); o = _malla('gran', v, f, mat_vidrio(col, .42, 1.15)); o.visible_shadow = False; w = vacio('gran', (0, 0, 0)); V = [tubo('veta', [(r*.985*cos(.95*sin(u*1.5 + q))*cos(u + q), r*.985*abs(cos(.95*sin(u*1.5 + q))*sin(u + q)), r*.985*sin(.95*sin(u*1.5 + q))) for u in [pi*i/30 for i in range(31)]], .075, mat('#E8961A', .2, 0, .5)) for q in (0.05, 1.9)]; [setattr(x, 'visible_shadow', False) for x in V]; cuelga([o] + V, w); return w
def lampara(): return grupo([superelipse('b', (0, 0, .08), (.8, .8, .16), mat('#8A5230', .5), .5, 1), bloque('p', (0, 0, 1.2), (.1, .1, 2.2), mat('#8A5230', .5), .03), superelipse('l', (0, 0, 2.45), (1.1, 1.1, 1.0), mat('#FFE7A8', .7, 0, 1.3), .35, 1, -.9)])
def retrato(): L = Lugar('retrato', 0); cuadro_xeno(L, 0, 0, 0, 1.05, boca='risa', ojos='feliz'); return grupo(L.o, n='retrato')
def taza(): return grupo([superelipse('t', (0, 0, .2), (.44, .44, .44), mat('#FFFFFF', .4), .25, 1), superelipse('c', (0, 0, .405), (.37, .37, .05), mat('#4A2414', .3), .4, 1), tubo('a', [(.2, 0, .32), (.38, 0, .30), (.36, 0, .12), (.19, 0, .10)], .035, mat('#FFFFFF', .4)), superelipse('p', (0, 0, .0), (.8, .8, .06), mat('#5FA9E0', .4), .4, 1), bloque('r', (0, -.215, .2), (.2, .03, .12), mat('#E5484D', .5), .01)])
def salero():
    from PIL import Image; q = D.cartel(f'{TMP}/sal{os.getpid()}.png', 'SAL', 600, 390, '#5FA9E0', '#FFFFFF', 260); Image.open(q).rotate(180).save(q); b = bloque('e', (0, -.20, .26), (.34, .03, .22), mat('#5FA9E0', .7), .008); return grupo([superelipse('s', (0, 0, .28), (.38, .38, .56), mat('#FFFFFF', .4), .3, 1), superelipse('t', (0, 0, .60), (.36, .36, .18), mat('#9AA3B2', .3), .6, 1), b, pega('p', q, b, (0, -.22, .26), .32, .20, N=2)])
def zapato(): return grupo([bloque('s', (0, 0, 0), (.30, .78, .08), mat('#4A2A1A', .6), .03), bloque('z', (0, .2, .16), (.28, .36, .28), mat('#C0392B', .5), .07), bloque('p', (0, -.16, .11), (.29, .42, .18), mat('#C0392B', .5), .08)])
def llaves(): return grupo([tubo('a', [(.16*cos(a), 0, .16*sin(a)) for a in [2*pi*i/16 for i in range(17)]], .03, mat('#C9CED8', .25, 0, 0, .4))] + [o for q in (-1, 0, 1) for o in (bloque('l', (q*.17, 0, -.42), (.07, .05, .52), mat(('#F2C230', '#E5484D', '#C9CED8')[q+1], .3), .015), superelipse('c', (q*.13, 0, -.2), (.2, .07, .2), mat(('#F2C230', '#E5484D', '#C9CED8')[q+1], .3), .9, 1), bloque('d', (q*.17 + .06, 0, -.6), (.09, .05, .05), mat(('#F2C230', '#E5484D', '#C9CED8')[q+1], .3), .01))])
def torta(): return grupo([superelipse('t', (0, 0, .18), (1.0, 1.0, .40), mat('#FF9FC0', .6), .25, 1), superelipse('t', (0, 0, .48), (.72, .72, .30), mat('#FFF6E6', .6), .25, 1), superelipse('p', (0, 0, -.03), (1.25, 1.25, .06), mat('#5FA9E0', .5), .4, 1)] + [superelipse('g', (.45*cos(a), .45*sin(a), .36), (.16, .16, .12), mat('#E5484D', .5), 1, 1, N=12, K=8) for a in [2*pi*i/9 for i in range(9)]] + [o for q in (-1, 0, 1) for o in (bloque('v', (q*.2, 0, .76), (.06, .06, .28), mat(('#5FA9E0', '#FFD34E', '#6CCB62')[q+1], .6), .015), superelipse('f', (q*.2, 0, .97), (.08, .08, .15), mat('#FFB52E', .5, 0, 3.), 1, 1, N=10, K=8))])
def gorrito(s):
    """Gorro de fiesta colgado de la cabeza de un muñeco."""
    m = mat('#E5484D', .6); v = [(.27*(1-u)*cos(a), .02 + .27*(1-u)*sin(a), ZT + .345 + .36 + .62*u) for u in (0, 1) for a in [2*pi*i/20 for i in range(20)]]; c = _malla('g', v, [(i, (i+1) % 20, 20 + (i+1) % 20, 20 + i) for i in range(20)], m, True)
    L = [c, superelipse('p', (0, .02, ZT + 1.34), (.2, .2, .2), mat('#FFD34E', .8), 1, 1, N=14, K=8)] + [superelipse('l', (.27*(1-u)*cos(a), .02 + .27*(1-u)*sin(a), ZT + .705 + .62*u), (.09, .09, .09), mat('#FFFFFF', .7), 1, 1, N=10, K=6) for u, a in ((.2, -1.3), (.45, -1.9), (.2, -2.3), (.65, -1.4), (.2, -.5), (.45, -.9))]; o = hornea(L, 'gorrito'); cuelga([o], s.J['cabeza']); return o
def cama(): return grupo([bloque('b', (0, 0, .35), (3.0, 1.5, .4), mat('#8A5A34', .7, .1), .05), bloque('c', (0, 0, .64), (2.9, 1.4, .24), mat('#FFFFFF', .9, .05), .08), bloque('r', (-1.5, 0, .8), (.16, 1.6, 1.4), mat('#A9683A', .7, .1), .05), bloque('a', (-1.05, 0, .82), (.55, 1.0, .2), mat('#CFE4FF', .9, .05), .08)])
def pano(): return grupo([bloque('p', (0, 0, 0), (.34, .30, .07), mat('#FFFFFF', .95, .05), .03)])
def ramo(): return grupo([tubo('t', [(0, 0, 0), (0, 0, .3), (0, 0, .6)], .05, mat('#3F9E50', .8)), superelipse('h', (0, 0, .62), (.6, .5, .4), mat('#4FB65A', .9), .9, 1, N=20, K=12)] + [superelipse('f', (.2*cos(i*1.05), -.12 + .16*sin(i*1.05), .82 + .05*(i % 2)), (.2, .2, .2), mat(('#FFD34E', '#FF7D8A', '#FFFFFF')[i % 3], .8), .9, 1, N=14, K=8) for i in range(6)])
def bota(h, t, g=11., e=.42):
    """Altura de algo que cae desde h y rebota."""
    t1 = (2*h/g)**.5
    if t < t1: return h - g*t*t/2
    t -= t1; v = e*(2*g*h)**.5
    for _ in range(5):
        if t < 2*v/g: return v*t - g*t*t/2
        t -= 2*v/g; v *= e
    return 0.
