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
    def cara(s, **k):
        ruta = f"{TMP}/{s.n}_" + '_'.join(f'{a}-{b}' for a, b in sorted(k.items())).replace(' ', '').replace('(', '').replace(')', '').replace(',', '.') + '.png'
        if not os.path.exists(ruta): D.cara_xeno(ruta, **k)
        s.car.active_material.node_tree.nodes[s.car.active_material['img']].image = bpy.data.images.load(ruta, check_existing=True)

def xeno():
    s = Muneco(); s.n = 'xeno'; J = s.J = {}
    piel, verde, verde2, azul, pelo, gorra, ama, bl, sue = mat('#FBF3EF', .5), mat('#22A650', .72, .10), mat('#12763A', .75, .08), mat('#2B3C7E', .8, .14), mat('#2A2436', .42), mat('#211D29', .62, .10), mat('#FFC21F', .45), mat('#F4F4F6', .5), mat('#1FA04C', .55)
    zc = 1.12; s.z0 = zc
    for n, p in dict(raiz=(0, 0, 0), cadera=(0, 0, zc), torso=(0, 0, zc), cabeza=(0, 0, 2.10), hombroI=(-.66, 0, 1.93), hombroD=(.66, 0, 1.93), codoI=(-.80, 0, 1.52), codoD=(.80, 0, 1.52), piernaI=(-.285, 0, 1.1), piernaD=(.285, 0, 1.1), rodillaI=(-.285, 0, .62), rodillaD=(.285, 0, .62)).items(): J[n] = vacio('xeno_' + n, p)
    P = {k: [] for k in J}
    # piernas y tenis
    for l, q in (('I', -1), ('D', 1)):
        x = .285 * q; a = bloque('muslo', (x, 0, .86), (.555, .56, .62), azul, .07); b = bloque('canilla', (x, 0, .41), (.55, .55, .54), azul, .07); P['pierna'+l] += [a]; P['rodilla'+l] += [b]
        r1, r2 = D.jean(f'{TMP}/jean{l}', q); P['pierna'+l].append(pega('jean', r1, a, (x, 0, .86), .53, .60)); P['rodilla'+l].append(pega('jean', r2, b, (x, 0, .42), .53, .50))
        P['rodilla'+l] += [bloque('doblez', (x, 0, .20), (.575, .575, .11), mat('#1D2A5E', .8, .1), .04), bloque('suela', (x, -.115, .05), (.60, .88, .10), sue, .045)]
        t = bloque('tenis', (x, -.11, .16), (.565, .84, .20), bl, .09); P['rodilla'+l] += [t, pega('cordon', D.tenis(f'{TMP}/tenis.png'), t, (x, -.385, .2), .40, .25, (0, 0, -1), (0, 1, 0))]
    # buzo
    t = bloque('torso', (0, 0, 1.60), (1.16, .64, 1.0), verde, .115, (1.03, 1.03)); P['torso'] += [t, pega('buzo', D.buzo_frente(f'{TMP}/buzo.png'), t, (0, 0, 1.585), 1.12, .97, N=60)]
    P['torso'] += [superelipse('cuello', (0, -.01, 2.10), (.74, .64, .24), verde2, .55, .75)]
    for q in (-1, 1): P['torso'] += [tubo('cordon', [(q*.15, -.30, 2.05), (q*.165, -.352, 1.98), (q*.16, -.350, 1.84), (q*.165, -.345, 1.73)], .017, bl), superelipse('nudo', (q*.165, -.352, 1.715), (.055, .05, .075), bl, .8, .8)]
    # brazos
    for l, q in (('I', -1), ('D', 1)):
        a = bloque('brazo', (q*.80, 0, 1.75), (.43, .47, .60), verde, .10); b = bloque('antebrazo', (q*.805, 0, 1.33), (.42, .46, .46), verde, .09); P['hombro'+l] += [a]; P['codo'+l] += [b, bloque('puno', (q*.805, 0, 1.115), (.435, .475, .10), verde2, .04), bloque('mano', (q*.805, 0, .965), (.385, .42, .27), piel, .095)]
    # cabeza: bloque muy redondeado
    cb = superelipse('cabeza', (0, 0, 2.62), (1.06, .98, .96), piel, .42, .52); P['cabeza'] += [cb]
    s.car = pega('cara', D.cara_xeno(f'{TMP}/xeno_base.png'), cb, (0, 0, 2.535), .99, .793, N=70); P['cabeza'] += [s.car]
    for q in (-1, 1): P['cabeza'] += [superelipse('oreja', (q*.525, .02, 2.52), (.10, .20, .24), piel, .7, .7)]
    # pelo: casco por detrás + mechones
    P['cabeza'] += [superelipse('nuca', (0, .085, 2.67), (1.12, .92, .94), pelo, .5, .55, -.80)]
    def mechon(p, l, an, r, g=.13):
        N = 14; v, f = [], []; 
        for i in range(9):
            u = i / 8; w = g * (1 - u**1.7) * (.8 + .5*u*(1-u)); 
            for j in range(N): a = 2*pi*j/N; v.append((w*cos(a) + l*.28*u*u, w*.62*sin(a), -l*u))
        for i in range(8):
            for j in range(N): f.append((i*N+j, i*N+(j+1)%N, (i+1)*N+(j+1)%N, (i+1)*N+j)[::-1])
        o = _malla('mechon', v, f, pelo); o.location = p; o.rotation_euler = [math.radians(z) for z in r]; o.scale.x = an; P['cabeza'].append(o)
    for q in (-1, 1): # mechones cortos que asoman por los lados
        for p, l, r, g in [((.49, -.27, 2.84), .30, (4, 2, -20), .115), ((.525, -.10, 2.80), .32, (0, -12, 0), .125), ((.545, .10, 2.74), .36, (0, -17, 10), .13), ((.535, .28, 2.66), .36, (0, -15, 30), .13), ((.45, .42, 2.60), .36, (10, -8, 55), .13)]: mechon((q*p[0], p[1], p[2]), l, q, (r[0], r[1]*q, r[2]*q), g)
    for x, l, an, ry in [(-.36, .20, -1, 14), (-.20, .17, -1, 8), (-.04, .13, 1, 0), (.13, .16, 1, -6), (.30, .20, 1, -14)]: mechon((x, -.455, 2.965), l, an, (-6, ry, 0), .105)
    for x in (-.32, -.11, .11, .32): mechon((x, .47, 2.62), .42, 1 if x > 0 else -1, (16, -x*20, 0), .16)
    # gorra
    zg = 2.93; cap = superelipse('gorra', (0, .02, zg), (1.17, 1.10, .80), gorra, .72, .66, 0.); P['cabeza'] += [cap, superelipse('banda', (0, .02, zg + .012), (1.185, 1.115, .075), mat('#17141D', .7, .05), .4, .66)]
    def sup(u, w): Pw = lambda v, e: math.copysign(abs(v)**e, v); return (.588*Pw(cos(u), .72)*Pw(cos(w), .66), .02 + .553*Pw(cos(u), .72)*Pw(sin(w), .66), zg + .402*Pw(sin(u), .72))
    for w in [pi/2 + k*pi/3 + pi/6 for k in range(6)]: P['cabeza'].append(tubo('costura', [sup(u*pi/2/14*.995, w) for u in range(15)], .0085, mat('#0B0910', .7)))
    P['cabeza'] += [superelipse('boton', (0, .02, zg + .405), (.17, .17, .085), ama, .8, .8), pega('signo', D.signo_gorra(f'{TMP}/signo.png'), cap, (0, 0, zg + .205), .37, .41)]
    # visera amarilla curva
    v, f = [], []; NA, NR = 40, 10
    for lado in (0, 1):
        for i in range(NR + 1):
            for j in range(NA + 1):
                a = pi * (.09 + .82*j/NA); u = i/NR; ex = .66; bx, by = .575*math.copysign(abs(cos(a))**ex, cos(a)), -.535*abs(sin(a))**ex
                fx = bx * (1 + .035*u*sin(a)); fy = by - .40*u*max(0, sin(a) - .28)**.62; z = -.115*(abs(cos(a))**2.4)*(.35 + .65*u) - .055*u*u
                v.append((fx, fy + .02, zg + .012 + z - lado*.034))
    W = NA + 1; T = (NR + 1) * W
    for i in range(NR):
        for j in range(NA): k = i*W + j; f += [(k, k+W, k+W+1, k+1), (T+k, T+k+1, T+k+W+1, T+k+W)]
    for j in range(NA): k = NR*W + j; f.append((k, T+k, T+k+1, k+1)); f.append((j, j+1, T+j+1, T+j))
    vis = _malla('visera', v, f, ama); b = vis.modifiers.new('b', 'BEVEL'); b.width = .018; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = .9; P['cabeza'].append(vis)
    pesp = []
    for j in range(3, NA - 2): k = int(NR*.86)*W + j; pesp.append((v[k][0], v[k][1], v[k][2] + .002))
    for j in range(0, len(pesp) - 1, 2): P['cabeza'].append(tubo('puntada', [pesp[j], pesp[j+1]], .006, mat('#B87A08', .7)))
    for k, o in P.items(): cuelga(o, J[k])
    for h, p in [('cadera', 'raiz'), ('torso', 'cadera'), ('cabeza', 'torso'), ('hombroI', 'torso'), ('hombroD', 'torso'), ('codoI', 'hombroI'), ('codoD', 'hombroD'), ('piernaI', 'cadera'), ('piernaD', 'cadera'), ('rodillaI', 'piernaI'), ('rodillaD', 'piernaD')]: cuelga([J[h]], J[p])
    return s

def escena(w=1080, h=1920, muestras=48, cielo='#BFD9F2', fuerza=.9):
    bpy.ops.wm.read_factory_settings(use_empty=True); _mat.clear(); s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = muestras; c.use_denoising = True; c.max_bounces = 4; c.transparent_max_bounces = 12
    s.render.resolution_x, s.render.resolution_y = w, h; s.view_settings.view_transform = 'Standard'; s.render.film_transparent = False; W = s.world = bpy.data.worlds.new('w'); W.use_nodes = True; b = W.node_tree.nodes['Background']; b.inputs[0].default_value = rgb(cielo); b.inputs[1].default_value = fuerza; return s
def luz(n, tipo, p, mira, e, col='#FFFFFF', t=2.):
    l = bpy.data.lights.new(n, tipo); l.energy = e; l.color = rgb(col)[:3]; o = bpy.data.objects.new(n, l); bpy.context.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(mira) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    if tipo == 'AREA': l.size = t
    if tipo == 'SUN': l.angle = t
    return o
def camara(p, mira, mm=60):
    c = bpy.data.cameras.new('c'); c.lens = mm; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; o = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(o); bpy.context.scene.camera = o; apunta(o, p, mira); return o
def apunta(o, p, mira): o.location = p; o.rotation_euler = (Vector(mira) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
def foto(ruta): bpy.context.scene.render.filepath = ruta; bpy.ops.render.render(write_still=True)
