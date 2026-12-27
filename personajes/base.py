"""Base comun de los personajes: cuerpo con morphs y huesos (numpy), piezas, trazos de tinta,
materiales de comic, luz y camara. Blender 5.x como modulo (import bpy) con CYCLES.
Ejes: X = su izquierda, -Y = hacia la camara, Z = arriba. Metros."""
import os, json, math
import numpy as np
import scipy.sparse as sp
import scipy.sparse.csgraph
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

AQ = os.path.dirname(os.path.abspath(__file__))
D = dict(np.load(f'{AQ}/datos/humano.npz'))
F0, G0, GR = D['F'], D['G'], list(D['grupos'])
HUESO = {b: i for i, b in enumerate(D['huesos'])}
PADRE = D['padre']; TN = {t: i for i, t in enumerate(D['tn'])}
NV = len(D['V']); NB = len(HUESO)
W0 = np.zeros((NV, NB), np.float32); np.add.at(W0, (D['wi'], D['wb']), D['ww']); W0 /= np.maximum(W0.sum(1, keepdims=True), 1e-9)
TINTA = '#1C142E'
unit = lambda v: np.asarray(v, float) / max(np.linalg.norm(v), 1e-9)
suave = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x) - a) / (b - a), 0, 1))

def morph(n):
    """delta (indices, xyz) de un morph; '*' = izquierda y derecha"""
    i = TN[n]; a, b = D['tp'][i], D['tp'][i + 1]
    return D['ti'][a:b].astype(int), D['td'][a:b] / 4e4

def rodrigues(eje, ang):
    k = unit(eje); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(ang) * K + (1 - math.cos(ang)) * K @ K
def euler(x=0, y=0, z=0):
    """grados sobre ejes del mundo: x asiente (+ mira abajo), y ladea, z gira"""
    r = math.radians
    return rodrigues((0, 0, 1), r(z)) @ rodrigues((0, 1, 0), r(y)) @ rodrigues((1, 0, 0), r(x))
def marco(a, b):
    a = unit(a); c = unit(np.cross(a, b)); return np.stack([a, np.cross(c, a), c], 1)

# ------------------------------------------------------------------ cuerpo
class Cuerpo:
    def __init__(s, genero, nino, viejo, raza, peso=0., detalles=(), forma=None):
        V = D['V'].astype(float).copy(); s.genero = genero
        jov = 1 - nino - viejo
        for ed, we in (('child', nino), ('young', jov), ('old', viejo)):
            if we <= 0: continue
            for r, wr in raza.items(): s._suma(V, f'macrodetails/{r}-{genero}-{ed}', we * wr)
            u = f'macrodetails/universal-{genero}-{ed}-averagemuscle-'
            s._suma(V, u + 'averageweight', we * (1 - abs(peso)))
            if peso: s._suma(V, u + ('maxweight' if peso > 0 else 'minweight'), we * abs(peso))
        for n, w in dict(detalles).items(): s.detalle(V, n, w)
        s.V = V
        if forma: forma(s)          # deformaciones propias (cabeza, ojos...)
        s.esqueleto()
    @staticmethod
    def _suma(V, n, w):
        if n not in TN: return      # morph vacio en los datos
        i, d = morph(n); np.add.at(V, i, d * w)
    @classmethod
    def detalle(c, V, n, w):
        for m in ((n.replace('*', 'l'), n.replace('*', 'r')) if '*' in n else (n,)):
            if m not in TN: raise KeyError(m)
            c._suma(V, m, w)
    def cubo(s, j): return s.V[np.unique(F0[G0 == GR.index(j)])].mean(0)
    def _punto(s, js):
        j = json.loads(str(js)); st = j['strategy']
        if st == 'CUBE': return s.cubo(j['cube_name'])
        if st == 'VERTEX': return s.V[j['vertex_index']]
        if st == 'MEAN': return s.V[j['vertex_indices']].mean(0)
        raise ValueError(j)
    def esqueleto(s):
        s.H = np.array([s._punto(x) for x in D['cab']]); s.C = np.array([s._punto(x) for x in D['cola']])
    def escala(s, centro, k, w):
        """escala suave alrededor de un centro. k escalar o xyz, w peso por vertice"""
        s.V += w[:, None] * (np.asarray(k) - 1) * (s.V - centro)
    def peso_rama(s, hueso):
        r = HUESO[hueso]; m = [i for i in range(NB) if s._desc(i, r)]; return W0[:, m].sum(1)
    @staticmethod
    def _desc(i, r):
        while i >= 0:
            if i == r: return True
            i = PADRE[i]
        return False

    # --- pose: {'hueso': (x,y,z) grados o matriz 3x3} en ejes del mundo en reposo
    def matrices(s, pose, raiz=(0, 0, 0)):
        M = np.zeros((NB, 3, 4)); hecho = [False] * NB
        def f(i):
            if hecho[i]: return
            p = PADRE[i]
            if p >= 0: f(p); P = M[p]
            else: P = np.hstack([np.eye(3), np.array(raiz, float)[:, None]])
            r = pose.get(str(D['huesos'][i])); 
            R = np.eye(3) if r is None else (np.asarray(r) if np.ndim(r) == 2 else euler(*r))
            h = s.H[i]; M[i, :, :3] = P[:, :3] @ R; M[i, :, 3] = P[:, :3] @ (h - R @ h) + P[:, 3]; hecho[i] = True
        for i in range(NB): f(i)
        return M

def piel(V, W, M):
    A = (W @ M.reshape(NB, 12).astype(np.float32)).reshape(-1, 3, 4)
    return np.einsum('nij,nj->ni', A[:, :, :3], V) + A[:, :, 3]

def aplica(M, b, p): m = M[HUESO[b]]; return m[:, :3] @ np.asarray(p, float) + m[:, 3]

# --- brazos y piernas por cinematica inversa
CAD = dict(brazo=('upperarm01', 'lowerarm01', 'lowerarm02', 'wrist'), pierna=('upperleg01', 'lowerleg01', 'lowerleg02', 'foot'))
def ik(c, pose, lado, tipo, meta, polo, orienta=None, raiz=(0, 0, 0)):
    """lleva la muneca/tobillo a `meta` (mundo) con el codo/rodilla hacia `polo` (direccion).
    orienta=(direccion de dedos, normal de palma) en el mundo."""
    a, b, b2, m = [f'{x}.{lado}' for x in CAD[tipo]]
    for k in (a, b, b2, m): pose.pop(k, None)
    M = c.matrices(pose, raiz); Hs, He, Hw = c.H[HUESO[a]], c.H[HUESO[b]], c.H[HUESO[m]]
    P = M[PADRE[HUESO[a]]]; S = aplica(M, a, Hs); L1, L2 = np.linalg.norm(He - Hs), np.linalg.norm(Hw - He)
    d = np.asarray(meta, float) - S; L = np.clip(np.linalg.norm(d), abs(L1 - L2) + 1e-3, (L1 + L2) * .9995); d = unit(d)
    co = (L1 * L1 + L * L - L2 * L2) / (2 * L1 * L); po = np.asarray(polo, float); po = unit(po - d * (po @ d))
    codo = S + d * L1 * co + po * L1 * math.sqrt(max(0, 1 - co * co)); fin = S + d * L
    u0, l0 = unit(He - Hs), unit(Hw - He); u1, l1 = unit(codo - S), unit(fin - codo)
    n0 = np.cross(u0, l0); n0 = n0 if np.linalg.norm(n0) > .02 else np.cross(u0, (0, -1, 0) if tipo == 'brazo' else (0, 1, 0))
    n1 = np.cross(u1, l1); n1 = n1 if np.linalg.norm(n1) > 1e-3 else np.cross(u1, -po)
    R1 = marco(u1, np.cross(n1, u1)) @ marco(u0, np.cross(n0, u0)).T
    R2 = marco(l1, np.cross(n1, l1)) @ marco(l0, np.cross(n0, l0)).T
    pose[a] = P[:, :3].T @ R1; pose[b] = R1.T @ R2
    if orienta is not None:
        f0, p0 = palma(c, lado); f1, p1 = orienta; R3 = marco(f1, p1) @ marco(f0, p0).T
        Q = R2.T @ R3                                   # giro relativo al antebrazo
        w = .5 * np.array([Q[2, 1] - Q[1, 2], Q[0, 2] - Q[2, 0], Q[1, 0] - Q[0, 1]]); tw = 2 * math.atan2(w @ l0, 1 + np.trace(Q))
        T = rodrigues(l0, np.clip(tw, -2.6, 2.6) * .6); pose[b2] = T; pose[m] = T.T @ Q
    return pose

def palma(c, l):
    """(direccion de dedos, normal hacia la palma) en reposo"""
    h = lambda b: c.H[HUESO[f'{b}.{l}']]
    f = unit(h('finger3-1') - h('wrist')); t = h('finger2-1') - h('finger5-1'); n = unit(np.cross(f, t)) * (1 if l == 'L' else -1)
    return f, n
MANOS = {   # curvatura en grados por falange (pulgar, indice, medio, anular, menique) + separacion
    'relajada': ([8, 16, 14], [16, 24, 14], [22, 28, 18], [26, 32, 20], [30, 34, 20], 0),
    'abierta': ([0, 0, 0], [2, 4, 3], [2, 5, 3], [3, 6, 4], [5, 8, 5], 10),
    'puno': ([26, 34, 40], [78, 92, 55], [82, 94, 58], [84, 94, 58], [86, 92, 58], -2),
    'senala': ([24, 34, 38], [4, 6, 4], [80, 92, 55], [84, 92, 55], [86, 90, 55], 0),
    'garra': ([10, 20, 20], [20, 42, 30], [22, 45, 32], [24, 46, 32], [26, 44, 32], 8),
    'cadera': ([-6, 6, 4], [28, 26, 12], [32, 28, 14], [36, 30, 16], [40, 30, 16], 2),
    'agarra': ([18, 26, 26], [48, 58, 34], [52, 60, 36], [56, 62, 36], [60, 60, 36], 0),
    'pulgar': ([-14, -8, -6], [80, 92, 55], [82, 94, 58], [84, 94, 58], [86, 92, 58], -2)}
def mano(c, pose, l, nombre, mezcla=None):
    f, n = palma(c, l); P = MANOS[nombre]
    lat = np.cross(f, n)
    for d in range(1, 6):
        for k in range(1, 4):
            b = f'finger{d}-{k}.{l}'; i = HUESO[b]; dr = unit(c.C[i] - c.H[i]); a = P[d - 1][k - 1]
            if d == 1:
                o = c.H[HUESO[f'finger5-1.{l}']] - c.H[HUESO[f'finger1-1.{l}']]; ej = np.cross(dr, unit(o * .8 + n * .06))
            else: ej = np.cross(dr, n)
            R = rodrigues(ej, math.radians(a))
            if k == 1 and d > 1: R = rodrigues(n, math.radians(P[5] * (d - 3) * .55) * (1 if l == 'L' else -1)) @ R
            pose[b] = R
    return pose

# ------------------------------------------------------------------ mallas
def subdivide(F, n):
    """Catmull-Clark como matriz dispersa. F cuadrados/triangulos (-1 relleno). Devuelve (matriz, caras, cara_origen)"""
    nf = len(F); ar = {}; caras = [[v for v in f if v >= 0] for f in F]; af = []
    for i, f in enumerate(caras):
        for a, b in zip(f, f[1:] + f[:1]):
            k = (a, b) if a < b else (b, a); j = ar.setdefault(k, len(ar))
            if j == len(af): af.append([])
            af[j].append(i)
    ne = len(ar); E = np.array(list(ar)); val = np.zeros(n); np.add.at(val, E.ravel(), 1)
    r, c, w = [], [], []
    def pon(i, j, x): r.append(i); c.append(j); w.append(x)
    FP = sp.lil_matrix((nf, n))
    fr = [(i, v, 1 / len(f)) for i, f in enumerate(caras) for v in f]
    FP = sp.csr_matrix(([x[2] for x in fr], ([x[0] for x in fr], [x[1] for x in fr])), (nf, n))
    borde = np.array([len(x) == 1 for x in af]); EM = sp.csr_matrix((np.full(2 * ne, .5), (np.repeat(np.arange(ne), 2), E.ravel())), (ne, n))
    ii = [(e, i) for e, x in enumerate(af) if len(x) >= 2 for i in x[:2]]
    EF = sp.csr_matrix((np.full(len(ii), .25), ([x[0] for x in ii], [x[1] for x in ii])), (ne, nf))
    EP = sp.diags(np.where(borde, 1., .5)) @ EM + EF @ FP
    vb = np.zeros(n, bool); vb[E[borde].ravel()] = True
    vf = [(v, i) for i, f in enumerate(caras) for v in f]; nfv = np.zeros(n); np.add.at(nfv, [x[0] for x in vf], 1)
    VF = sp.csr_matrix((np.ones(len(vf)), ([x[0] for x in vf], [x[1] for x in vf])), (n, nf)); VF = sp.diags(1 / np.maximum(nfv, 1)) @ VF
    VE = sp.csr_matrix((np.ones(2 * ne), (E.ravel(), np.repeat(np.arange(ne), 2))), (n, ne)); VEm = sp.diags(1 / np.maximum(val, 1)) @ VE
    v = np.maximum(val, 3)
    inte = sp.diags(1 / v) @ (VF @ FP) + sp.diags(2 / v) @ (VEm @ EM) + sp.diags((v - 3) / v)
    Eb = E[borde]; VB = sp.csr_matrix((np.full(2 * len(Eb), .125), (np.r_[Eb[:, 0], Eb[:, 1]], np.r_[Eb[:, 1], Eb[:, 0]])), (n, n)) + sp.identity(n) * .75
    raro = np.zeros(n); np.add.at(raro, Eb.ravel(), 1); fijo = vb & (raro != 2)
    VP = sp.diags((~vb).astype(float)) @ inte + sp.diags((vb & ~fijo).astype(float)) @ VB + sp.diags(fijo.astype(float))
    nF, ori = [], []
    for i, f in enumerate(caras):
        m = len(f)
        for q in range(m):
            a, b, z = f[q], f[(q + 1) % m], f[q - 1]
            e1 = ar[(a, b) if a < b else (b, a)]; e0 = ar[(z, a) if z < a else (a, z)]
            nF.append((a, n + e1, n + ne + i, n + e0)); ori.append(i)
    return sp.vstack([VP, EP, FP]).tocsr(), np.array(nF, np.int32), np.array(ori)

def normales(V, F):
    T = F.copy(); m = T[:, 3] < 0; T[m, 3] = T[m, 0]
    n = np.cross(V[T[:, 2]] - V[T[:, 0]], V[T[:, 3]] - V[T[:, 1]]); N = np.zeros_like(V)
    for k in range(4): np.add.at(N, T[:, k], n)
    return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)

def vecinos(F, n):
    a = []
    for k in range(4):
        x, y = F[:, k], F[:, (k + 1) % 4]; y = np.where(y < 0, F[:, 0], y); ok = x >= 0; a.append(np.stack([x[ok], y[ok]], 1))
    a = np.concatenate(a); A = sp.csr_matrix((np.ones(2 * len(a)), (np.r_[a[:, 0], a[:, 1]], np.r_[a[:, 1], a[:, 0]])), (n, n)); A.data[:] = 1
    return sp.diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)) @ A

def bordes(F):
    """aristas de borde ordenadas en anillos"""
    c = {}
    for f in F:
        f = [v for v in f if v >= 0]
        for a, b in zip(f, f[1:] + f[:1]): c[(a, b)] = 1
    s = {a: b for a, b in c if (b, a) not in c}; an = []
    while s:
        a0, b = next(iter(s.items())); r = [a0]; del s[a0]
        while b in s: r.append(b); b = s.pop(b)
        an.append(np.array(r))
    return sorted(an, key=len, reverse=True)

# ------------------------------------------------------------------ materiales
def lin(h): return [((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 if int(h[i:i + 2], 16) > 10 else int(h[i:i + 2], 16) / 255 / 12.92 for i in (1, 3, 5)]
_M = {}
def _nuevo(n):  # sin correccion de relieve: los bordes de sombra quedan duros
    m = bpy.data.materials.new(n); m.use_nodes = True; m.cycles.use_bump_map_correction = False; t = m.node_tree; t.nodes.clear(); return m, t.nodes, t.links
def _grupo_luz():
    """grupo de nodos con la direccion HACIA el sol; sol() la cambia para todos los materiales a la vez"""
    g = bpy.data.node_groups.get('luz')
    if g: return g
    g = bpy.data.node_groups.new('luz', 'ShaderNodeTree'); g.interface.new_socket('L', in_out='OUTPUT', socket_type='NodeSocketVector')
    c = g.nodes.new('ShaderNodeCombineXYZ'); c.name = 'L'; o = g.nodes.new('NodeGroupOutput'); g.links.new(c.outputs[0], o.inputs[0]); return g
def _emite(n, l, col):
    """color plano que solo ve la camara (no ilumina a los vecinos)"""
    e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); lp = n.new('ShaderNodeLightPath'); l.new(lp.outputs['Is Camera Ray'], e.inputs[1]); return e
def toon(luz, som, centro=None, redondo=.75, corte=.12, tercero=None, corte3=.80, cara=False):
    """tonos planos de borde duro: luz, sombra propia (normal contra sol) y sombra proyectada (rayo real).
    centro: Empty; mezcla la normal con la de una bola (cara limpia). tercero: tono claro donde da de lleno."""
    k = ('t', luz, som, centro.name if centro else None, redondo, corte, tercero, corte3)
    if k in _M: return _M[k]
    m, n, l = _nuevo(f'toon {luz}'); m.cycles.emission_sampling = 'NONE'; a, b = lin(luz), lin(som); L = n.new('ShaderNodeGroup'); L.node_tree = _grupo_luz(); g = n.new('ShaderNodeNewGeometry'); N = g.outputs['Normal']
    if centro:
        tc = n.new('ShaderNodeTexCoord'); tc.object = centro; nz = n.new('ShaderNodeVectorMath'); nz.operation = 'NORMALIZE'; l.new(tc.outputs['Object'], nz.inputs[0])
        mx = n.new('ShaderNodeMix'); mx.data_type = 'VECTOR'; mx.inputs[0].default_value = redondo; l.new(N, mx.inputs[4]); l.new(nz.outputs[0], mx.inputs[5])
        n2 = n.new('ShaderNodeVectorMath'); n2.operation = 'NORMALIZE'; l.new(mx.outputs[1], n2.inputs[0]); N = n2.outputs[0]
    d = n.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; l.new(N, d.inputs[0]); l.new(L.outputs[0], d.inputs[1])
    def paso(c):
        q = n.new('ShaderNodeMath'); q.operation = 'GREATER_THAN'; q.inputs[1].default_value = c; l.new(d.outputs['Value'], q.inputs[0]); return q.outputs[0]
    col = n.new('ShaderNodeMix'); col.data_type = 'RGBA'; col.inputs[6].default_value = (0, 0, 0, 1); col.inputs[7].default_value = (*[max(0, x - y) for x, y in zip(a, b)], 1); l.new(paso(corte), col.inputs[0]); C = col.outputs[2]
    if tercero:
        t = lin(tercero); c3 = n.new('ShaderNodeMix'); c3.data_type = 'RGBA'; c3.inputs[7].default_value = (*[max(0, x - y) for x, y in zip(t, b)], 1); l.new(C, c3.inputs[6]); l.new(paso(corte3), c3.inputs[0]); C = c3.outputs[2]
    e = _emite(n, l, b); s = e.outputs[0]
    for tipo in ('ShaderNodeBsdfDiffuse', 'ShaderNodeBsdfTranslucent'):      # normal = sol: brillo 1 exacto si no hay sombra proyectada
        f = n.new(tipo); l.new(C, f.inputs['Color']); l.new(L.outputs[0], f.inputs['Normal']); ad = n.new('ShaderNodeAddShader'); l.new(s, ad.inputs[0]); l.new(f.outputs[0], ad.inputs[1]); s = ad.outputs[0]
    o = n.new('ShaderNodeOutputMaterial'); l.new(s, o.inputs[0]); _M[k] = m; return m
def plano(color):
    k = ('p', color)
    if k in _M: return _M[k]
    m, n, l = _nuevo(f'plano {color}'); m.cycles.emission_sampling = 'NONE'; e = _emite(n, l, lin(color)); o = n.new('ShaderNodeOutputMaterial'); l.new(e.outputs[0], o.inputs[0]); _M[k] = m; return m
def nada():
    if 'nada' in _M: return _M['nada']
    m, n, l = _nuevo('nada'); e = n.new('ShaderNodeBsdfTransparent'); o = n.new('ShaderNodeOutputMaterial'); l.new(e.outputs[0], o.inputs[0]); _M['nada'] = m; return m
def tinta(color=TINTA, lejos=0.):
    """casco invertido que solo ve la camara. lejos>0: solo se dibuja si detras no hay personaje a menos de esa distancia (silueta gruesa)"""
    k = ('n', color, lejos)
    if k in _M: return _M[k]
    m, n, l = _nuevo(f'tinta {lejos}'); m.cycles.emission_sampling = 'NONE'; g = n.new('ShaderNodeNewGeometry'); e = _emite(n, l, lin(color))
    tr = n.new('ShaderNodeBsdfTransparent'); mx = n.new('ShaderNodeMixShader'); lp = n.new('ShaderNodeLightPath'); o = n.new('ShaderNodeOutputMaterial')
    mm = n.new('ShaderNodeMath'); mm.operation = 'SUBTRACT'; mm.use_clamp = True; l.new(lp.outputs['Is Camera Ray'], mm.inputs[0]); l.new(g.outputs['Backfacing'], mm.inputs[1]); f = mm.outputs[0]
    if lejos:
        neg = n.new('ShaderNodeVectorMath'); neg.operation = 'SCALE'; neg.inputs['Scale'].default_value = -1; l.new(g.outputs['Incoming'], neg.inputs[0])
        r = n.new('ShaderNodeRaycast'); r.inputs['Length'].default_value = lejos; l.new(neg.outputs[0], r.inputs['Direction']); l.new(g.outputs['Position'], r.inputs['Position'])
        m2 = n.new('ShaderNodeMath'); m2.operation = 'SUBTRACT'; m2.use_clamp = True; l.new(f, m2.inputs[0]); l.new(r.outputs['Is Hit'], m2.inputs[1]); f = m2.outputs[0]
    l.new(f, mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(e.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], o.inputs[0]); _M[k] = m; return m

# ------------------------------------------------------------------ objetos
FINO, GRUESO = .0018, .0056       # metros; Malla.e los escala todos (1 = primer plano y medio; 1.2-1.4 en cuerpo entero)
class Malla:
    """objeto de Blender cuyos vertices se reescriben en cada pose. Lleva dentro dos cascos invertidos:
    fino (siempre) y grueso (solo en la silueta). contorno/grueso: factor, o arreglo por vertice"""
    todas = []; e = 1.
    def __init__(s, nombre, V, F, mats, idm=None, contorno=1., grueso=1., sombra=True, liso=True, lejos=.3, color=TINTA):
        s.F, s.n = F, len(V); me = bpy.data.meshes.new(nombre); f = [[int(v) for v in q if v >= 0] for q in F]; nf = len(f); nm = len(mats); idm = np.zeros(nf, int) if idm is None else np.asarray(idm)
        s.cascos = []; caras, mi = list(f), [idm]; mats = list(mats)
        for g, base, l in ((contorno, 'FINO', 0), (grueso, 'GRUESO', lejos)):
            if np.max(g) <= 0: continue
            k = s.n * (len(s.cascos) + 1); s.cascos.append((g, base)); caras += [[v + k for v in q[::-1]] for q in f]; mi.append(np.full(nf, len(mats))); mats.append(tinta(color, l))
        s.V = V; me.from_pydata(s._todo(V), [], caras); o = bpy.data.objects.new(nombre, me); bpy.context.scene.collection.objects.link(o); s.o, s.me = o, me
        for m in mats: me.materials.append(m)
        me.polygons.foreach_set('material_index', np.concatenate(mi).astype(np.int32))
        if liso: me.polygons.foreach_set('use_smooth', np.ones(len(caras), bool))
        o.visible_shadow = sombra; Malla.todas.append(s)
    def _todo(s, V):
        V = np.asarray(V, np.float32)
        if not s.cascos: return V
        N = normales(V, s.F); return np.vstack([V] + [V + N * (np.multiply(g, globals()[b] * Malla.e)[..., None]) for g, b in s.cascos])
    def pon(s, V): s.V = V; s.me.vertices.foreach_set('co', s._todo(V).astype(np.float32).ravel()); s.me.update()
    def ver(s, si): s.o.hide_render = not si

def remuestrea(P, n):
    """curva suave (Catmull-Rom) por los puntos P -> n puntos a distancia pareja"""
    P = np.asarray(P, float)
    if len(P) == 2: return P[0] + (P[1] - P[0]) * np.linspace(0, 1, n)[:, None]
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); t = np.linspace(0, 1, 9)[:-1, None]; o = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    o = np.vstack(o + [P[-1:]]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(o, axis=0), axis=1))]
    return np.stack([np.interp(np.linspace(0, L[-1], n), L, o[:, k]) for k in range(o.shape[1])], 1)

def tubo_caras(n, m):
    i, j = np.meshgrid(np.arange(n - 1), np.arange(m), indexing='ij'); a = i * m + j; b = i * m + (j + 1) % m
    return np.stack([a, b, b + m, a + m], -1).reshape(-1, 4)
def tubo(P, r, m=6, N=None, aplana=1.):
    """tubo a lo largo de P con radio r(por punto); N = normal de referencia; aplana = grosor/ancho"""
    T = np.gradient(P, axis=0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-12)
    if N is None:
        N = np.tile((0, -1, 0.), (len(P), 1))
    B = np.cross(T, N); B /= np.maximum(np.linalg.norm(B, axis=1, keepdims=True), 1e-9); N = np.cross(B, T)
    a = np.linspace(0, 2 * math.pi, m, endpoint=False); r = np.asarray(r)[:, None, None]
    return (P[:, None] + r * (np.cos(a)[None, :, None] * B[:, None] + aplana * np.sin(a)[None, :, None] * N[:, None])).reshape(-1, 3)

PERF = {'fino': lambda t: np.sin(np.pi * np.clip(t, .04, .96)) ** .6, 'parejo': lambda t: np.clip(np.minimum(t, 1 - t) * 14, .35, 1), 'entra': lambda t: np.clip(1.12 - t, .06, 1) ** .8 * np.clip(t * 12, .4, 1), 'sale': lambda t: np.clip(t + .12, .06, 1) ** .8 * np.clip((1 - t) * 12, .4, 1)}

class Trazos:
    """lineas de tinta pegadas a una malla. Cada linea: puntos (indices de vertices y pesos) de la malla fuente"""
    def __init__(s, nombre, color=TINTA, lados=6):
        s.n, s.color, s.lados, s.l = nombre, color, lados, []; s.m = None; s.e = 1
    def verts(s, fuente, ids, r=.001, perf='fino', n=None, sube=.0002):
        ids = np.asarray(ids); s.puntos(fuente, ids[:, None], np.ones((len(ids), 1)), r, perf, n, sube)
    def puntos(s, fuente, I, B, r=.001, perf='fino', n=None, sube=.0002):
        s.l.append([fuente, np.asarray(I), np.asarray(B, float), r, PERF[perf] if isinstance(perf, str) else perf, n or max(8, len(I) * 3), sube])
    def calcula(s):
        P = []
        for fu, I, B, r, pf, n, sube in s.l:
            q = (fu.P[I] * B[..., None]).sum(1); N = (fu.N[I] * B[..., None]).sum(1); q = q + N * sube
            q = remuestrea(q, n); N = remuestrea(N, n); P.append(tubo(q, r * s.e * Malla.e * pf(np.linspace(0, 1, n)), s.lados, N))
        return np.vstack(P)
    def actualiza(s):
        if not s.l: return
        V = s.calcula()
        if s.m is None:
            F, k = [], 0
            for *_, n, _2 in s.l: F.append(tubo_caras(n, s.lados) + k); k += n * s.lados
            s.m = Malla(s.n, V, np.vstack(F), [plano(s.color)], contorno=0, grueso=0, sombra=False)
        else: s.m.pon(V)

class Pieza:
    """malla en reposo con pesos de hueso. sub = subdivisiones. V puede cambiar con la expresion (fn)"""
    def __init__(s, c, nombre, V, F, W, mats, idm=None, sub=0, fn=None, **k):
        s.c, s.fn = c, fn; s.S = None; F = np.asarray(F)
        if F.shape[1] == 3: F = np.hstack([F, np.full((len(F), 1), -1)])
        idm = np.zeros(len(F), int) if idm is None else np.asarray(idm)
        for _ in range(sub):
            S, F, ori = subdivide(F, S_n if (S_n := (s.S.shape[0] if s.S is not None else len(V))) else 0); idm = idm[ori]; s.S = S if s.S is None else S @ s.S
        s.V, s.W, s.F, s.idm = np.asarray(V, float), np.asarray(W, np.float32), F, idm
        s.P = s._sub(s.V); s.N = normales(s.P, F); s.R = s.P.copy()      # R = reposo subdividido (para proyectar)
        for q in ('contorno', 'grueso'):
            if isinstance(k.get(q), np.ndarray) and s.S is not None: k[q] = s.S @ k[q]
        s.m = Malla(nombre, s.P, F, mats, idm, **k); s._bvh = None
    def _sub(s, V): return V if s.S is None else s.S @ V
    def actualiza(s, M, V=None):
        s.P = s._sub(piel(s.V if V is None else V, s.W, M)); s.N = normales(s.P, s.F); s.m.pon(s.P)
    def proyecta(s, pts, dire=(0, 1, 0), lejos=1.):
        """puntos del mundo en reposo -> (indices, pesos) sobre la malla, tirando un rayo en `dire`"""
        if s._bvh is None:
            s._T = np.vstack([s.F[:, [0, 1, 2]], s.F[s.F[:, 3] >= 0][:, [0, 2, 3]]]); s._bvh = BVHTree.FromPolygons([Vector(p) for p in s.R], [tuple(map(int, t)) for t in s._T])
        I, B = [], []
        for p in pts:
            p = np.asarray(p, float); h = s._bvh.ray_cast(Vector(p - np.asarray(dire) * lejos), Vector(dire)) if dire is not None else (None,) * 4
            if h[2] is None: h = s._bvh.find_nearest(Vector(p))
            t = s._T[h[2]]; a, b, c = s.R[t]; q = np.array(h[0]); n = np.cross(b - a, c - a); d = n @ n
            w = np.array([np.cross(c - b, q - b) @ n, np.cross(a - c, q - c) @ n, np.cross(b - a, q - a) @ n]) / d; I.append(t); B.append(w)
        return np.array(I), np.array(B)

def caja_caras(F, ok):
    """caras cuyos vertices cumplen la mascara ok -> (caras reindexadas, indices de vertices)"""
    m = np.where(F < 0, True, ok[np.maximum(F, 0)]).all(1); f = F[m]; u = np.unique(f[f >= 0]); r = np.full(len(ok), -1); r[u] = np.arange(len(u))
    return np.where(f < 0, -1, r[np.maximum(f, 0)]), u, np.where(m)[0]

# ------------------------------------------------------------------ escena
def escena(fondo='#8E9BB8', piso='#6E7A9C', muestras=16):
    bpy.ops.wm.read_factory_settings(use_empty=True); _M.clear(); Malla.todas.clear(); s = bpy.context.scene
    s.render.engine = 'CYCLES'; c = s.cycles; c.samples = muestras; c.use_denoising = False; c.max_bounces = 0; c.transparent_max_bounces = 48; c.use_adaptive_sampling = False
    c.pixel_filter_type = 'BLACKMAN_HARRIS'; s.view_settings.view_transform = 'Standard'; s.render.threads_mode = 'FIXED'; s.render.threads = 4
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 0
    return s
def sol(dire=(.72, .72, -.62), fuerza=1.0):
    """dire = hacia donde viaja la luz"""
    l = bpy.data.lights.new('sol', 'SUN'); l.energy = math.pi * fuerza; l.angle = 0; o = bpy.data.objects.new('sol', l); bpy.context.scene.collection.objects.link(o)
    for q, v in zip(_grupo_luz().nodes['L'].inputs, -unit(dire)): q.default_value = v
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(dire).to_track_quat('-Z', 'Y'); return o
def camara(mira, dist=6., azim=0., elev=0., lente=85, ancho=1080, alto=1920, giro=0):
    """azim>0: la camara se va hacia su izquierda (X+)."""
    s = bpy.context.scene; c = s.camera
    if c is None:
        c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); s.collection.objects.link(c); s.camera = c
    a, e = math.radians(azim), math.radians(elev); d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    c.location = Vector(mira) + d * dist; c.rotation_mode = 'QUATERNION'; c.rotation_quaternion = (-d).to_track_quat('-Z', 'Y'); c.data.lens = lente; c.data.sensor_fit = 'VERTICAL'; c.data.sensor_height = 36
    s.render.resolution_x, s.render.resolution_y = ancho, alto; return c
def alto_visible(dist, lente=85): return dist * 36 / lente
def rinde(ruta, pct=100):
    s = bpy.context.scene; s.render.resolution_percentage = pct; s.render.filepath = ruta; s.render.image_settings.file_format = 'PNG'; bpy.ops.render.render(write_still=True)
