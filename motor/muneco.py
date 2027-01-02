"""Muñecos de bloques en Blender (bpy). Frente = -Y, arriba = Z, pies en z=0. Cada pieza cuelga de una articulación vacía."""
import bpy, math, os, sys
from math import pi, sin, cos
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dibujos as D
TMP = os.environ.get('XENO_TMP', '/tmp/xeno'); os.makedirs(TMP, exist_ok=True)
_mat = {}
def rgb(h): h = h.lstrip('#'); return tuple(((int(h[i:i+2], 16)/255 + .055)/1.055)**2.4 if int(h[i:i+2], 16) > 10 else int(h[i:i+2], 16)/255/12.92 for i in (0, 2, 4)) + (1,)
def mat(color, rug=.55, tela=0., emite=0., metal=0.):
    k = (color, rug, tela, emite, metal)
    if k in _mat: return _mat[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    b.inputs['Base Color'].default_value = rgb(color); b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal
    b.inputs['Subsurface Weight'].default_value = 0; b.inputs['Coat Weight'].default_value = .12; b.inputs['Coat Roughness'].default_value = .45
    if emite: b.inputs['Emission Color'].default_value = rgb(color); b.inputs['Emission Strength'].default_value = emite
    if tela:
        t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 7; t.inputs['Detail'].default_value = 5; c = N.new('ShaderNodeTexCoord'); L.new(c.outputs['Object'], t.inputs['Vector'])
        h = N.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value = rgb(color); r = N.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = 1 - tela; r.inputs['To Max'].default_value = 1 + tela; L.new(t.outputs[0], r.inputs['Value']); L.new(r.outputs[0], h.inputs['Value']); L.new(h.outputs[0], b.inputs['Base Color'])
        t2 = N.new('ShaderNodeTexNoise'); t2.inputs['Scale'].default_value = 90; L.new(c.outputs['Object'], t2.inputs['Vector']); u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .06; u.inputs['Distance'].default_value = .02; L.new(t2.outputs[0], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
    _mat[k] = m; return m
def mat_dibujo(ruta, rug=.6):
    m = bpy.data.materials.new(os.path.basename(ruta)); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = rug
    i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(ruta, check_existing=True); i.extension = 'CLIP'; L.new(i.outputs[0], b.inputs['Base Color']); L.new(i.outputs[1], b.inputs['Alpha']); m['img'] = i.name; return m
def _malla(n, v, f, m, suave=True):
    me = bpy.data.meshes.new(n); me.from_pydata(v, [], f); me.update(); o = bpy.data.objects.new(n, me); bpy.context.collection.objects.link(o); me.materials.append(m)
    if suave: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    return o
def bloque(n, c, t, m, r=.08, conico=(1, 1), seg=5):
    x, y, z = (q / 2 for q in t); kx, ky = conico
    v = [(-x*kx, -y*ky, -z), (x*kx, -y*ky, -z), (x*kx, y*ky, -z), (-x*kx, y*ky, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    o = _malla(n, v, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m); o.location = c
    b = o.modifiers.new('b', 'BEVEL'); b.width = min(r, min(t) * .49); b.segments = seg; b.limit_method = 'NONE'; w = o.modifiers.new('w', 'WEIGHTED_NORMAL'); w.keep_sharp = False; return o
def superelipse(n, c, t, m, e1=.5, e2=.5, desde=-1., N=64, K=32):
    """Bola cuadrada. e pequeño = más cubo. desde>-1 corta por abajo (gorras)."""
    P = lambda w, e: math.copysign(abs(w)**e, w); a, b, h = (q / 2 for q in t); v, f = [], []; u0 = math.asin(max(-1, min(1, math.copysign(abs(desde)**(1/e1), desde))))
    for i in range(K + 1):
        u = u0 + (pi/2 - u0) * i / K
        for j in range(N): w = 2*pi*j/N; v.append((a*P(cos(u), e1)*P(cos(w), e2), b*P(cos(u), e1)*P(sin(w), e2), h*P(sin(u), e1)))
    for i in range(K):
        for j in range(N): f.append((i*N+j, i*N+(j+1) % N, (i+1)*N+(j+1) % N, (i+1)*N+j))
    f.append(tuple(range(N))[::-1]); o = _malla(n, v, f, m); o.location = c; return o
def tubo(n, pts, r, m, cerrado=False):
    cu = bpy.data.curves.new(n, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 5; s = cu.splines.new('NURBS'); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_endpoint_u = not cerrado; s.use_cyclic_u = cerrado; s.order_u = 3; cu.use_fill_caps = True; o = bpy.data.objects.new(n, cu); bpy.context.collection.objects.link(o); cu.materials.append(m); return o
def bvh(o):
    dg = bpy.context.evaluated_depsgraph_get(); e = o.evaluated_get(dg); me = e.to_mesh(); t = BVHTree.FromPolygons([e.matrix_world @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons]); e.to_mesh_clear(); return t
def pega(n, ruta, o, centro, w, h, dirn=(0, 1, 0), arriba=(0, 0, 1), sep=.004, N=40):
    """Pega un dibujo sobre la superficie de un bloque, proyectado en la dirección dirn."""
    bpy.context.view_layer.update(); t = bvh(o); d = Vector(dirn).normalized(); up = Vector(arriba).normalized(); rt = d.cross(up).normalized(); C = Vector(centro) - d * 3; v, ok, uv = [], [], []
    for i in range(N + 1):
        for j in range(N + 1):
            a, b = j/N - .5, i/N - .5; p, nr, _, _ = t.ray_cast(C + rt*a*w + up*b*h, d); ok.append(p is not None and nr.dot(d) < -.12); v.append(tuple(p - d*sep) if p else (0, 0, 0)); uv.append((j/N, i/N))
    f = [q for i in range(N) for j in range(N) for q in [(i*(N+1)+j, i*(N+1)+j+1, (i+1)*(N+1)+j+1, (i+1)*(N+1)+j)] if all(ok[k] for k in q)]
    x = _malla(n, v, f, mat_dibujo(ruta)); L = x.data.uv_layers.new()
    for l in x.data.loops: L.data[l.index].uv = uv[l.vertex_index]
    x.visible_shadow = False; return x
def vacio(n, p): o = bpy.data.objects.new(n, None); bpy.context.collection.objects.link(o); o.location = p; o.empty_display_size = .1; return o
def cuelga(hijos, padre):
    bpy.context.view_layer.update()
    for h in hijos: w = h.matrix_world.copy(); h.parent = padre; h.matrix_parent_inverse = padre.matrix_world.inverted(); h.matrix_world = w

class Muneco:
    """J: articulaciones (raiz, cadera, torso, cabeza, hombroI/D, codoI/D, piernaI/D, rodillaI/D). I = izquierda en pantalla."""
    def pose(s, **k):
        for n, r in k.items():
            if n == 'pos': s.J['raiz'].location = r
            elif n == 'sube': s.J['cadera'].location.z = s.z0 + r
            else: s.J[n].rotation_euler = [math.radians(q) for q in r]
    dib, base = staticmethod(lambda *a, **k: D.cara_xeno(*a, **k)), {}
    def cara(s, **k):
        k = {**s.base, **k}; ruta = f"{TMP}/{s.n}_" + '_'.join(f'{a}-{b}' for a, b in sorted(k.items())).replace(' ', '').replace('(', '').replace(')', '').replace(',', '.').replace('#', '') + '.png'
        if not os.path.exists(ruta): q = ruta[:-4] + f'.{os.getpid()}.png'; s.dib(q, **k); os.replace(q, ruta)
        s.car.active_material.node_tree.nodes[s.car.active_material['img']].image = bpy.data.images.load(ruta, check_existing=True)
def hornea(objs, nombre):
    """Aplica modificadores y une piezas en una sola malla: el render por cuadro baja mucho."""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); L = []
    for o in objs: e = o.evaluated_get(dg); me = bpy.data.meshes.new_from_object(e, preserve_all_data_layers=True, depsgraph=dg); _ = me.uv_layers.new(name='UVMap') if not me.uv_layers else None; n = bpy.data.objects.new(nombre, me); n.matrix_world = o.matrix_world.copy(); bpy.context.collection.objects.link(n); L.append(n)
    for o in objs: bpy.data.objects.remove(o)
    if len(L) > 1:
        with bpy.context.temp_override(active_object=L[0], object=L[0], selected_objects=L, selected_editable_objects=L): bpy.ops.object.join()
    L[0].data.uv_layers[0].active_render = True; return L[0]

ZC, ZT, AN = 1.10, 2.10, 1.28   # cadera, hombros y ancho del torso: 1,85 cabezas, medido en las referencias
def cuerpo(n, piel, torso, pierna, zapato, suela, puno=None, manga=None, alto=1., linea='#0B0A10'):
    """Cuerpo de bloques común: torso ancho en dos piezas, brazos gruesos, mano del ancho del brazo, junta negra entre piezas."""
    s = Muneco(); s.n = n; J = s.J = {}; s.z0 = ZC; s.P = P = {}; neg = mat(linea, .8); s.piel = mat(piel, .72, .05); T, L = mat(torso, .82, .17), mat(pierna, .82, .17); M = mat(manga, .82, .17) if manga else T; s.T = T
    for k, p in dict(raiz=(0, 0, 0), cadera=(0, 0, ZC), torso=(0, 0, ZC), cabeza=(0, 0, ZT), hombroI=(-.80, 0, 1.96), hombroD=(.80, 0, 1.96), codoI=(-.965, 0, 1.55), codoD=(.965, 0, 1.55), piernaI=(-.325, 0, 1.08), piernaD=(.325, 0, 1.08), rodillaI=(-.325, 0, .60), rodillaD=(.325, 0, .60)).items(): J[k] = vacio(n + '_' + k, p); P[k] = []
    for l, q in (('I', -1), ('D', 1)):
        x = .325*q; s.__dict__['muslo'+l] = a = bloque('muslo', (x, 0, .853), (.625, .60, .486), L, .045, seg=4); s.__dict__['canilla'+l] = b = bloque('canilla', (x, 0, .405), (.625, .60, .39), L, .045, seg=4)
        P['pierna'+l] += [a, bloque('junta', (x, 0, .605), (.60, .57, .05), neg, .01)]; s.__dict__['zapato'+l] = t = bloque('zapato', (x, -.05, .135), (.635, .72, .16), mat(zapato, .6), .05); P['rodilla'+l] += [b, t, bloque('suela', (x, -.055, .035), (.655, .76, .07), mat(suela, .7), .02), bloque('junta', (x, 0, .205), (.605, .58, .035), neg, .01)]
        x = .965*q; w = .60; P['hombro'+l] += [bloque('brazo', (x, 0, 1.808), (w, .60, .548), M, .05, (.98, .98), 4)]
        P['codo'+l] += [bloque('antebrazo', (x, 0, 1.32), (w*.985, .59, .405), M, .045, seg=4), bloque('junta', (x, 0, 1.54), (.56, .56, .06), neg, .01), bloque('junta', (x, 0, 1.11), (.575, .565, .04), neg, .01), bloque('mano', (x, 0, .962), (.58, .57, .285), s.piel, .05, (.93, .93), 4)]
        if puno: P['codo'+l].append(bloque('puno', (x, 0, 1.165), (.615, .61, .09), mat(puno, .8, .1), .025))
    s.torso = bloque('torso', (0, 0, 1.695), (AN, .62, .83), T, .05, (.985, .985), 4); s.cintura = bloque('cintura', (0, 0, 1.177), (AN*.985, .61, .186), T, .04, seg=4); P['torso'] += [s.torso, bloque('junta', (0, 0, 1.28), (AN*.95, .585, .05), neg, .01), s.cintura]
    # cabeza: cilindro de cantos redondos, no una bola
    s.cab = superelipse('cabeza', (0, 0, ZT + .345), (.74, .72, .71), s.piel, .36, .86, K=44); P['cabeza'] += [s.cab, bloque('cuello', (0, 0, ZT + .01), (.40, .38, .10), s.piel, .04)]; return s
def arma(s):
    for k, o in s.P.items():
        o = [x for x in o if x is not s.car]
        if o: cuelga([hornea(o, s.n + '_' + k)], s.J[k])
    cuelga([s.car], s.J['cabeza'])
    if hasattr(s, 'vis'): v = hornea([s.vis, s.vis2], s.n + '_visera'); v.visible_shadow = False; cuelga([v], s.J['cabeza'])  # la visera no le apaga los ojos
    for h, p in [('cadera', 'raiz'), ('torso', 'cadera'), ('cabeza', 'torso'), ('hombroI', 'torso'), ('hombroD', 'torso'), ('codoI', 'hombroI'), ('codoD', 'hombroD'), ('piernaI', 'cadera'), ('piernaD', 'cadera'), ('rodillaI', 'piernaI'), ('rodillaD', 'piernaD')]: cuelga([s.J[h]], s.J[p])
    return s
def frente_torso(s, ruta): s.P['torso'].append(pega('ropa', ruta, s.torso, (0, 0, 1.70), AN*.985, .80, N=60))
def ponle_cara(s, ruta): s.car = pega('cara', ruta, s.cab, (0, 0, ZT + .30), .72, .5766, N=70); s.P['cabeza'].append(s.car)
def mechon(s, p, l, m, r, g=.12, an=1, punta=2.6, dobla=.2):
    """Mechón grueso de punta roma, como el pelo de una sola pieza de las referencias."""
    N, K = 20, 14; v, f = [], []
    for i in range(K + 1):
        u = i / K; w = g * max(0, 1 - u**punta)**.62 * (.86 + .3*u*(1-u))
        for j in range(N): a = 2*pi*j/N; v.append((w*cos(a) + l*dobla*u*u, w*.66*sin(a), -l*u))
    for i in range(K):
        for j in range(N): f.append((i*N+j, i*N+(j+1) % N, (i+1)*N+(j+1) % N, (i+1)*N+j)[::-1])
    o = _malla('mechon', v, f, m); o.location = p; o.rotation_euler = [math.radians(z) for z in r]; o.scale.x = an; s.P['cabeza'].append(o); return o

def xeno(n='xeno', verde='#1FA84C', verde2='#0F6E34', azul='#2A3E8C', negro='#1D1A25', ama='#FFC21A', cpelo='#221D2C', cara={}):
    """Con otro nombre y colores salen sus dobles (ver dobles.py)."""
    bl, sue = '#F3F3F5', '#1E9C49'
    s = cuerpo(n, '#F7EFEA', verde, azul, bl, sue, verde2); P = s.P; H = P['cabeza']; Z = ZT + .345; pelo = mat(cpelo, .5, .12); neg = mat('#07060A', .8)
    frente_torso(s, D.buzo_frente(f'{TMP}/buzo.png')); P['torso'].append(superelipse('cuello', (0, -.01, ZT + .0), (.62, .56, .15), mat(verde2, .82, .12), .45, .8))
    for l, q in (('I', -1), ('D', 1)):
        a, b = D.jean(f'{TMP}/jean{l}', q); P['pierna'+l].append(pega('jean', a, s.__dict__['muslo'+l], (.325*q, 0, .86), .61, .49)); P['rodilla'+l].append(pega('jean', b, s.__dict__['canilla'+l], (.325*q, 0, .40), .61, .39)); P['rodilla'+l].append(pega('cordon', D.tenis(f'{TMP}/tenis.png'), s.__dict__['zapato'+l], (.325*q, 0, .14), .42, .14))
        P['torso'] += [tubo('cordon', [(q*.13, -.285, ZT + .01), (q*.15, -.335, ZT - .05), (q*.15, -.332, ZT - .20), (q*.155, -.328, ZT - .30)], .019, mat(bl, .6)), superelipse('nudo', (q*.155, -.330, ZT - .315), (.06, .05, .08), mat(bl, .6), .6, .8)]
    P['torso'].append(pega('resorte', D.resorte(f'{TMP}/resorte.png'), s.cintura, (0, 0, 1.177), AN*.97, .18, N=50)); s.base = dict(cara); ponle_cara(s, D.cara_xeno(f'{TMP}/{n}_base.png', **cara))
    # pelo en bloque, con mechones gruesos
    H += [superelipse('nuca', (0, .075, Z + .03), (.80, .70, .66), pelo, .42, .8, -.78)]
    for q in (-1, 1): # capas pegadas a la cabeza, con punta, que se abren un poco abajo
        for p, l, r, g in [((.335, -.215, .22), .27, (3, 3, -35), .085), ((.365, -.10, .20), .33, (0, -5, -8), .10), ((.375, .04, .19), .37, (0, -9, 6), .105), ((.365, .18, .17), .40, (0, -8, 28), .11), ((.30, .30, .13), .40, (4, -6, 50), .115)]: mechon(s, (q*p[0], p[1], Z + p[2]), l, pelo, (r[0], r[1]*q, r[2]*q), g, q, 1.75, .26)
    for x in (-.18, -.02, .15): mechon(s, (x, .37, Z + .10), .42, pelo, (8, -x*22, 0), .125, 1 if x > 0 else -1, 1.9)
    for x, l, a, ry in [(-.24, .20, -1, 12), (-.09, .16, -1, 4), (.07, .15, 1, -2), (.23, .20, 1, -12)]: mechon(s, (x, -.325 + abs(x)*.12, Z + .30), l, pelo, (-3, ry, x*60), .085, a)
    # gorra: seis gajos, costura negra, visera ancha
    zg = Z + .235; A, B, HH, e1, e2 = .86, .85, .62, .62, .88; g = mat(negro, .8, .14); cap = superelipse('gorra', (0, .015, zg), (A, B, HH), g, e1, e2, 0.); H += [cap, superelipse('banda', (0, .015, zg + .015), (A*1.012, B*1.012, .085), mat('#0E0C13', .8), .35, e2)]
    Pw = lambda v, e: math.copysign(abs(v)**e, v); sup = lambda u, w: (A*.503*Pw(cos(u), e1)*Pw(cos(w), e2), .015 + B*.503*Pw(cos(u), e1)*Pw(sin(w), e2), zg + HH*.503*Pw(sin(u), e1))
    for k in range(6): w = pi/2 + k*pi/3 + pi/6; H.append(tubo('costura', [sup(u*pi/2/14*.995, w) for u in range(15)], .008, neg))
    H += [superelipse('boton', (0, .015, zg + HH*.5 + .003), (.13, .13, .065), mat(ama, .6), .7, .9), pega('signo', D.signo_gorra(f'{TMP}/signo.png'), cap, (0, 0, zg + .165), .27, .30)]
    v, f = [], []; NA, NR = 48, 10; W = NA + 1; T = (NR + 1)*W
    for lado in (0, 1):
        for i in range(NR + 1):
            for j in range(W): a = pi*(.06 + .88*j/NA); u = i/NR; bx, by = A*.495*Pw(cos(a), e2), .015 - B*.495*Pw(sin(a), e2); sa = max(0, sin(a) - .18)/.82; v.append((bx*(1 + .06*u*sa), by - .345*u*sa**.6, zg + .018 - .075*abs(cos(a))**2*(.3 + .7*u) - .045*u*u - lado*.038))
    for i in range(NR):
        for j in range(NA): k = i*W + j; f += [(k, k+W, k+W+1, k+1), (T+k, T+k+1, T+k+W+1, T+k+W)]
    for j in range(NA): k = NR*W + j; f += [(k, T+k, T+k+1, k+1), (j, j+1, T+j+1, T+j)]
    vis = _malla('visera', v, f, mat(ama, .7, .08)); b = vis.modifiers.new('b', 'BEVEL'); b.width = .012; b.segments = 3; b.limit_method = 'ANGLE'; b.angle_limit = .9; s.vis = vis
    s.vis2 = (tubo('puntada', [(v[k][0], v[k][1], v[k][2] + .002) for k in range(int(NR*.8)*W + 4, int(NR*.8)*W + W - 4)], .0045, mat('#7A4E04', .8)))
    return arma(s)

def vecino(n, piel, torso, pierna, zapato, pelo, tipo, ca, cb='#FFFFFF', cara={}, peinado='corto', manga=None, alto=1.):
    """Secundarios propios, sencillos: ojos de punto y una silueta distinta cada uno."""
    s = cuerpo(n, piel, torso, pierna, zapato, '#1A1620', manga=manga); H = s.P['cabeza']; Z = ZT + .345; m = mat(pelo, .6, .12)
    frente_torso(s, D.pecho(f'{TMP}/{n}_p.png', tipo, ca, cb)); s.dib = lambda *a, **k: D.cara_vecino(*a, **k); s.base = dict(cara); ponle_cara(s, D.cara_vecino(f'{TMP}/{n}_c.png', **cara))
    if peinado not in ('calvo', 'lados', 'panoleta'): H += [superelipse('pelo', (0, .055, Z + .06), (.83, .76, .72), m, .46, .82, -.55 if peinado in ('mono', 'corto', 'gorro') else -.8)]
    if peinado == 'lados':
        for q in (-1, 1): H.append(superelipse('lado', (q*.37, .06, Z - .02), (.16, .46, .36), m, .7, .7))
        H.append(superelipse('atras', (0, .33, Z - .02), (.70, .18, .36), m, .7, .7))
    if peinado == 'melena': # corta y redonda, con flequillo recto y un broche
        for q in (-1, 1):
            for y, l, g in ((-.20, .50, .13), (0, .56, .15), (.20, .56, .15)): mechon(s, (q*.37, y, Z + .22), l, m, (0, q*3, 0), g, q, 5, -.10)
        for x in (-.24, 0, .24): mechon(s, (x, .35, Z + .16), .55, m, (4, 0, 0), .16, 1, 5, .02)
        for x in (-.26, -.13, 0, .13, .26): mechon(s, (x, -.335 + abs(x)*.14, Z + .36), .27, m, (-5, 0, x*50), .09, 1, 5, .02)
        H.append(superelipse('broche', (.30, -.335, Z + .20), (.17, .07, .09), mat('#3AA3D9', .4), .6, .7))
    if peinado == 'afro':
        for k in range(11): a = 2*pi*k/11; H.append(superelipse('rizo', (.36*cos(a), .10 + .30*sin(a), Z + .26 + .05*(k % 2)), (.46, .46, .46), m, .95, 1))
        for x, y, z, r in ((0, .08, .52, .72), (-.22, .02, .44, .5), (.22, .02, .44, .5), (0, .3, .1, .66), (-.38, .15, .02, .34), (.38, .15, .02, .34)): H.append(superelipse('rizo', (x, y, Z + z), (r, r, r*.9), m, .95, 1))
    if peinado == 'mono':
        H += [superelipse('mono', (0, .06, Z + .50), (.40, .40, .34), m, .8, .9)]
        for q in (-1, 1): mechon(s, (q*.10, -.30, Z + .33), .34, m, (-4, -q*52, 0), .15, q, 3, .1)
    if peinado == 'coletas':
        for q in (-1, 1): H.append(superelipse('liga', (q*.42, .02, Z + .10), (.13, .15, .15), mat(ca, .6), .7, .8)); mechon(s, (q*.46, .02, Z + .16), .56, m, (0, -q*16, 0), .17, q, 4, .08)
        for x, a in ((-.17, -1), (.02, 1), (.20, 1)): mechon(s, (x, -.31, Z + .33), .23, m, (-4, -x*50, 0), .125, a, 3.4)
    if peinado == 'corto':
        for x, a in ((-.24, -1), (-.08, -1), (.09, 1), (.25, 1)): mechon(s, (x, -.29, Z + .37), .22, m, (-8, 26 - x*20, 0), .13, a, 3.4)
    if peinado == 'gorro':
        b = mat('#FAF6EC', .85, .06); H += [superelipse('banda', (0, .01, Z + .33), (.80, .78, .22), b, .3, .9)]
        for k in range(7): a = 2*pi*k/7; H.append(superelipse('copa', (.20*cos(a), .01 + .20*sin(a), Z + .56), (.46, .46, .42), b, .9, 1))
        H.append(superelipse('copa', (0, .01, Z + .63), (.52, .52, .44), b, .9, 1))
    if peinado == 'panoleta': # pañuelo atado bajo la barbilla, con flequillo blanco
        t = mat(ca, .8, .1); H += [superelipse('panuelo', (0, .06, Z + .07), (.90, .82, .80), t, .6, .86, -.86)] + [superelipse('nudo', (0, -.30, Z - .405), (.17, .13, .13), t, .7, .8)]
        for q in (-1, 1): mechon(s, (q*.05, -.33, Z - .42), .26, t, (-6, -q*30, 0), .075, q, 3, .1); H.append(tubo('atado', [(q*.40, -.16, Z - .10), (q*.33, -.25, Z - .32), (q*.05, -.30, Z - .40)], .055, t)); mechon(s, (q*.04, -.315, Z + .31), .34, m, (-6, -q*56, 0), .12, q, 3.2, .1)
        s.P['cadera'].append(superelipse('falda', (0, 0, .80), (1.42, .86, .86), mat(torso, .82, .17), .22, .5))
    s = arma(s); s.J['raiz'].scale = (alto,)*3; return s

def escena(w=1080, h=1920, muestras=48, cielo='#BFD9F2', fuerza=.9):
    bpy.ops.wm.read_factory_settings(use_empty=True); _mat.clear(); s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = muestras; c.use_denoising = True; c.max_bounces = 4; c.transparent_max_bounces = 12
    s.render.resolution_x, s.render.resolution_y = w, h; s.view_settings.view_transform = 'Standard'; s.render.film_transparent = False; W = s.world = bpy.data.worlds.new('w'); W.use_nodes = True; b = W.node_tree.nodes['Background']; b.inputs[0].default_value = rgb(cielo); b.inputs[1].default_value = fuerza; N, L = W.node_tree.nodes, W.node_tree.links; c2 = N.new('ShaderNodeBackground'); c2.inputs[0].default_value = rgb(cielo); lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixShader'); L.new(lp.outputs[0], mx.inputs[0]); L.new(b.outputs[0], mx.inputs[1]); L.new(c2.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N['World Output'].inputs[0]); return s
def luz(n, tipo, p, mira, e, col='#FFFFFF', t=2.):
    l = bpy.data.lights.new(n, tipo); l.energy = e; l.color = rgb(col)[:3]; o = bpy.data.objects.new(n, l); bpy.context.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(mira) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    if tipo == 'AREA': l.size = t
    if tipo == 'SUN': l.angle = t
    return o
def camara(p, mira, mm=60):
    c = bpy.data.cameras.new('c'); c.lens = mm; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; o = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(o); bpy.context.scene.camera = o; apunta(o, p, mira); return o
def apunta(o, p, mira): o.location = p; o.rotation_euler = (Vector(mira) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
def foto(ruta): bpy.context.scene.render.filepath = ruta; bpy.ops.render.render(write_still=True)
