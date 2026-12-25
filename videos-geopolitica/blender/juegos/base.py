"""Base Blender (bpy) para Shorts de Minecraft y Roblox. Texturas, piel, pelo y caras dibujados aquí; nada sacado de los juegos.
Unidades: 1 bloque = 1 m, 1 píxel = 1/16 m. Los personajes miran hacia -Y (la cámara va del lado -Y)."""
import bpy, math, random, os, tempfile
import numpy as np
from mathutils import Vector, Matrix, Euler
from PIL import Image, ImageDraw
PX = 1 / 16; TMP = tempfile.mkdtemp()
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
lin = lambda h: tuple((c / 255 / 12.92 if c / 255 <= .04045 else ((c / 255 + .055) / 1.055) ** 2.4) for c in hx(h)) + (1,)

def nueva(w=1080, h=1920, spp=48, esc=100):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = spp; s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'
    s.cycles.max_bounces = 5; s.cycles.diffuse_bounces = 3; s.cycles.glossy_bounces = 2; s.cycles.transparent_max_bounces = 8; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .03; s.cycles.caustics_reflective = s.cycles.caustics_refractive = False
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, esc; s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.render.use_persistent_data = True
    s.world = bpy.data.worlds.new('w'); s.world.use_nodes = True; return s
def mundo(c, f): b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = lin(c); b.inputs[1].default_value = f

# ---------- texturas y materiales ----------
IM = {}
def imagen(nom, arr):
    """arr HxWx3/4 uint8, fila 0 arriba."""
    if nom in IM: return IM[nom]
    p = f'{TMP}/{nom}.png'; Image.fromarray(arr).save(p); im = bpy.data.images.load(p); im.pack(); IM[nom] = im; return im
MT = {}
def mat(nom, color=None, img=None, rug=.85, esp=.3, emis=None, fuerza=0, alfa=False, pixel=True, bump=0, metal=0, capa=0):
    if nom in MT: return MT[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; N = m.node_tree.nodes; K = m.node_tree.links; b = N['Principled BSDF']
    b.inputs['Roughness'].default_value = rug; b.inputs['Specular IOR Level'].default_value = esp; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = capa
    if color: b.inputs['Base Color'].default_value = lin(color)
    if img:
        t = N.new('ShaderNodeTexImage'); t.image = img; t.interpolation = 'Closest' if pixel else 'Linear'; K.new(t.outputs[0], b.inputs['Base Color'])
        if alfa: K.new(t.outputs[1], b.inputs['Alpha'])
        if emis == 'img': K.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = fuerza
    if emis and emis != 'img': b.inputs['Emission Color'].default_value = lin(emis); b.inputs['Emission Strength'].default_value = fuerza
    if bump:
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bump; q = N.new('ShaderNodeBump'); q.inputs['Strength'].default_value = .35; q.inputs['Distance'].default_value = .02; K.new(n.outputs[0], q.inputs['Height']); K.new(q.outputs[0], b.inputs['Normal'])
    MT[nom] = m; return m
def ruido(h, w, cols, sem=0, pesos=None):
    r = np.random.default_rng(sem); c = np.array([hx(k) for k in cols], np.uint8); return c[r.choice(len(c), (h, w), p=pesos)]
def bloque(tipo, k=0):
    a = None; r = np.random.default_rng(len(tipo) * 7 + k)
    if tipo in ('roble', 'abeto', 'abedul'):
        P = {'roble': ['#B8945A', '#AF8A50', '#C09D63', '#A7834B'], 'abeto': ['#735431', '#6A4C2B', '#7C5C38', '#614526'], 'abedul': ['#D3C391', '#C9B884', '#DACB9C', '#BFAE7A']}[tipo]; a = ruido(16, 16, P, 3)
        for i in range(16):  # vetas horizontales
            if i % 4 != 3: a[i] = np.where(r.random((16, 1)) < .65, np.array(hx(P[i % 3])), a[i])
        o = np.array(hx({'roble': '#7E6237', 'abeto': '#48331B', 'abedul': '#9C8C5C'}[tipo])); a[3::4] = o
        for i, x in enumerate((5, 12, 2, 9)): a[i * 4:i * 4 + 3, x] = o
    elif tipo == 'piedra': a = ruido(16, 16, ['#7F7F7F', '#747474', '#8A8A8A', '#6B6B6B'], 5)
    elif tipo == 'roca':
        a = ruido(16, 16, ['#8C8C8C', '#7B7B7B', '#9A9A9A'], 6)
        for y, x, h, w in ((0, 0, 5, 7), (0, 8, 4, 8), (6, 0, 4, 5), (5, 6, 6, 6), (5, 13, 5, 3), (11, 0, 5, 8), (12, 9, 4, 7)):
            a[y:y + h, x:x + w] = ruido(h, w, ['#8F8F8F', '#A5A5A5', '#828282'], y * 17 + x); a[min(15, y + h), x:x + w] = hx('#555555'); a[y:y + h, min(15, x + w)] = hx('#5B5B5B')
    elif tipo == 'ladrillo':
        a = ruido(16, 16, ['#7D7D7D', '#767676', '#868686'], 8); a[7] = a[15] = hx('#565656'); a[:7, 15] = a[8:15, 7] = hx('#5A5A5A'); a[0] = a[8] = hx('#979797')
    elif tipo == 'pasto': a = ruido(16, 16, ['#7CBD4B', '#6FAE41', '#88C957', '#64A03A'], 9)
    elif tipo == 'pastolado': a = ruido(16, 16, ['#8A6043', '#7A5338', '#96694A', '#6B4830'], 10); [a.__setitem__((slice(0, 3 + int(r.integers(0, 3))), x), ruido(1, 1, ['#7CBD4B', '#6FAE41', '#64A03A'], x)[0, 0]) for x in range(16)]
    elif tipo == 'tronco': a = ruido(16, 16, ['#6B5130', '#5C4527', '#775B38'], 11); a[:, ::4] = hx('#4A3720'); a[r.integers(0, 16, 6), r.integers(0, 16, 6)] = hx('#3D2D19')
    elif tipo == 'hojas': a = np.dstack([ruido(16, 16, ['#4F9A35', '#3F832A', '#5FAE41', '#34701F'], 12), np.full((16, 16), 255, np.uint8)])
    elif tipo == 'horno':
        a = bloque_arr('piedra').copy(); a[1:15, 1:15] = ruido(14, 14, ['#8E8E8E', '#858585', '#989898'], 2); a[8:14, 3:13] = hx('#1F1B18'); a[3:6, 3:13] = hx('#3A3836'); a[10:13, 4:12] = ruido(3, 8, ['#FF9A24', '#FFD257', '#E8601A'], 3); a[8, 3:13] = hx('#B0B0B0')
    elif tipo == 'mesa': a = bloque_arr('roble').copy(); a[0:2] = hx('#6E4E2A'); a[:, 0:2] = a[:, 14:] = hx('#6E4E2A'); a[4:7, 4:6] = hx('#9B9B9B'); a[6:11, 4] = hx('#5A3E20'); a[4:6, 9:13] = hx('#B9B9B9'); a[6:12, 10:12] = hx('#5A3E20')
    elif tipo == 'barril': a = ruido(16, 16, ['#8A6636', '#7C5A2E', '#96713F'], 14); a[2:4] = a[12:14] = hx('#4C4A48'); a[:, ::5] = hx('#5E431F')
    elif tipo == 'estante': 
        a = bloque_arr('roble').copy(); a[1:7, 1:15] = a[9:15, 1:15] = hx('#4A3318')
        for y in (1, 9):
            for x in range(1, 15): a[y + int(r.integers(0, 2)):y + 6, x] = hx(['#A33A32', '#3D5FA6', '#4F8A3B', '#C9A24A', '#7A4B9A', '#D9D3C2'][int(r.integers(0, 6))])
    return a
BA = {}
def bloque_arr(t): BA.setdefault(t, bloque(t)); return BA[t]
def mbloque(t, **k): return mat('b_' + t, img=imagen('b_' + t, bloque_arr(t)), alfa=t == 'hojas', **k)

# ---------- geometría ----------
def objeto(nom, v, f, uv=None, mi=None, mats=()):
    m = bpy.data.meshes.new(nom); m.from_pydata(v, [], f)
    if uv: l = m.uv_layers.new(); [setattr(l.data[i], 'uv', c) for i, c in enumerate(uv)]
    for q in mats: m.materials.append(q)
    if mi: [setattr(p, 'material_index', mi[i]) for i, p in enumerate(m.polygons)]
    m.update(); o = bpy.data.objects.new(nom, m); bpy.context.collection.objects.link(o); return o
CARAS = {'f': [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], 'b': [(1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)], 'r': [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], 'l': [(0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)], 't': [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)], 'd': [(0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0)]}
def caja(nom, a, c, m, uvs=None, bisel=0, seg=3, rep=False):
    """a = tamaño (x,y,z), c = centro. uvs = {cara: (u0,v0,u1,v1)} en 0–1; rep = textura repetida 1 por metro."""
    v, f, uv = [], [], []
    for k, q in CARAS.items():
        i = len(v); v += [((x - .5) * a[0], (y - .5) * a[1], (z - .5) * a[2]) for x, y, z in q]; f.append((i, i + 1, i + 2, i + 3))
        w, h = {'f': (a[0], a[2]), 'b': (a[0], a[2]), 'r': (a[1], a[2]), 'l': (a[1], a[2]), 't': (a[0], a[1]), 'd': (a[0], a[1])}[k]
        u0, v0, u1, v1 = uvs[k] if uvs else (0, 0, w, h) if rep else (0, 0, 1, 1); uv += [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
    o = objeto(nom, v, f, uv, mats=[m]); o.location = c
    if bisel:
        o.data.validate(); import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-5); b.to_mesh(o.data); b.free()
        q = o.modifiers.new('b', 'BEVEL'); q.width = bisel; q.segments = seg; [setattr(p, 'use_smooth', True) for p in o.data.polygons]; o.modifiers.new('n', 'WEIGHTED_NORMAL')
    return o
def muro(tipo, celdas):
    """Muchos bloques de 1 m en una sola malla; celdas = [(x,y,z)] esquina mínima. Omite caras tapadas."""
    S = set(celdas); v, f, uv, mi = [], [], [], []; D = {'f': (0, -1, 0), 'b': (0, 1, 0), 'r': (1, 0, 0), 'l': (-1, 0, 0), 't': (0, 0, 1), 'd': (0, 0, -1)}
    for x, y, z in celdas:
        for k, d in D.items():
            if (x + d[0], y + d[1], z + d[2]) in S: continue
            i = len(v); v += [(x + a, y + b, z + c) for a, b, c in CARAS[k]]; f.append((i, i + 1, i + 2, i + 3)); uv += [(0, 0), (1, 0), (1, 1), (0, 1)]; mi.append(1 if k == 't' and tipo == 'pasto' else 0)
    ms = [mbloque('pastolado'), mbloque('pasto')] if tipo == 'pasto' else [mbloque(tipo)]
    return objeto('muro_' + tipo, v, f, uv, mi, ms)
def plano(nom, w, h, m, M): o = objeto(nom, [(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [(0, 1, 2, 3)], [(0, 0), (1, 0), (1, 1), (0, 1)], mats=[m]); o.matrix_world = M; return o
def voxeles(nom, L, M=None, t=PX):
    """L = [((x,y,z) en píxeles, color)] → cubitos con color por cara (pelo, migas, humo)."""
    S = {p for p, _ in L}; v, f, mi = [], [], []; cs = sorted({c for _, c in L}); D = {'f': (0, -1, 0), 'b': (0, 1, 0), 'r': (1, 0, 0), 'l': (-1, 0, 0), 't': (0, 0, 1), 'd': (0, 0, -1)}
    for (x, y, z), c in L:
        for k, d in D.items():
            if (x + d[0], y + d[1], z + d[2]) in S: continue
            i = len(v); v += [((x + a) * t, (y + b) * t, (z + q) * t) for a, b, q in CARAS[k]]; f.append((i, i + 1, i + 2, i + 3)); mi.append(cs.index(c))
    o = objeto(nom, v, f, None, mi, [mat('v' + c, c, rug=.75) for c in cs]); 
    if M is not None: o.matrix_world = M
    return o

# ---------- luz y cámara ----------
def area(loc, mira, tam, W, c='#FFFFFF'):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = W; l.size = tam; l.color = lin(c)[:3]; o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (Vector(mira) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o); return o
def sol(rot, W, c='#FFF1DC', ang=3): l = bpy.data.lights.new('s', 'SUN'); l.energy = W; l.angle = math.radians(ang); l.color = lin(c)[:3]; o = bpy.data.objects.new('s', l); o.rotation_euler = [math.radians(a) for a in rot]; bpy.context.collection.objects.link(o); return o
def punto(loc, W, c='#FFB45A', r=.15): l = bpy.data.lights.new('p', 'POINT'); l.energy = W; l.shadow_soft_size = r; l.color = lin(c)[:3]; o = bpy.data.objects.new('p', l); o.location = loc; bpy.context.collection.objects.link(o); return o
def camara(loc, mira, mm=35, f=None, foco=None, roll=0):
    c = bpy.data.cameras.new('c'); c.lens = mm; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; o = bpy.data.objects.new('c', c); o.location = loc; o.rotation_euler = ((Vector(mira) - Vector(loc)).to_track_quat('-Z', 'Y') @ Euler((0, 0, math.radians(roll))).to_quaternion()).to_euler()
    if f: c.dof.use_dof = True; c.dof.aperture_fstop = f; c.dof.focus_distance = (Vector(foco or mira) - Vector(loc)).length
    bpy.context.collection.objects.link(o); bpy.context.scene.camera = o; return o
def render(p): s = bpy.context.scene; s.render.filepath = p; s.render.image_settings.file_format = 'PNG'; bpy.ops.render.render(write_still=True)

def ik(S, T, l1, l2, polo):
    """Codo o rodilla: devuelve (articulación, extremo)."""
    S, T, polo = Vector(S), Vector(T), Vector(polo); e = T - S; d = min(max(e.length, .05), (l1 + l2) * .998); u = e.normalized(); x = (l1 * l1 - l2 * l2 + d * d) / (2 * d); h = math.sqrt(max(0, l1 * l1 - x * x))
    p = polo - u * polo.dot(u); p = p.normalized() if p.length > 1e-4 else Vector((0, 0, 1)); return S + u * x + p * h, S + u * d
def eje(A, B, frente):
    """Matriz con -Z a lo largo de A→B y -Y hacia `frente` (caras rectas, sin girar la caja)."""
    z = (Vector(A) - Vector(B)).normalized(); y = -Vector(frente); y = y - z * y.dot(z); y = y.normalized() if y.length > 1e-3 else z.orthogonal(); x = y.cross(z); return Matrix(((x.x, y.x, z.x, A[0]), (x.y, y.y, z.y, A[1]), (x.z, y.z, z.z, A[2]), (0, 0, 0, 1)))

# ---------- animación: cada cuadro borra lo móvil y lo vuelve a construir; lo fijo (decorado) se queda ----------
def sua(t, a, b): x = min(1, max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x)
def reb(t, a, b): x = min(1, max(0, (t - a) / (b - a))); return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2 if x < 1 else 1   # llega pasándose un poco
def mez(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * k
def salto(t, *T):
    """Hipo: (alto, estirado, cabezazo) para cada instante de T."""
    z = s = c = 0
    for t0 in T:
        x = t - t0
        if -.13 < x < 0: s -= .10 * math.sin(math.pi * (x + .13) / .13 / 2)
        if 0 <= x < .27: z += .16 * math.sin(math.pi * x / .27); s += .13 * math.sin(math.pi * x / .27)
        if 0 <= x < 1.1: s += -.10 * math.exp(-(x - .27) * 7) * math.cos((x - .27) * 24) * (x >= .27); c += 20 * math.exp(-x * 5) * math.sin(min(1, x / .07) * math.pi / 2)
    return z, 1 + s, -c
def envolvente(wav, fps=30):
    """Volumen por cuadro (0–1) para mover la boca."""
    import wave; w = wave.open(wav); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768; n = w.getframerate() // fps; e = [float(np.sqrt(np.mean(a[i:i + n] ** 2))) for i in range(0, len(a), n)]; m = max(e) or 1; return [x / m for x in e]
def cajas(nom, L, m):
    """Muchas cajas en una malla. L = [(centro, lado, (rx, ry, rz))]; m = material o lista con índice en el 4.º dato."""
    v, f, mi = [], [], []
    for q in L:
        R_ = Euler(q[2]).to_matrix()
        for k, F_ in CARAS.items(): i = len(v); v += [tuple(R_ @ (Vector((a - .5, b - .5, c - .5)) * q[1]) + Vector(q[0])) for a, b, c in F_]; f.append((i, i + 1, i + 2, i + 3)); mi.append(q[3] if len(q) > 3 else 0)
    return objeto(nom, v, f, None, mi, m if isinstance(m, list) else [m]) if v else None
def ajustes(spp=4, w=1080, h=1920, esc=62):
    c = bpy.context.scene.cycles; c.samples = spp; c.use_adaptive_sampling = False; c.max_bounces = 4; c.diffuse_bounces = 3; c.glossy_bounces = 2; c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'; r = bpy.context.scene.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, esc; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('HILOS', '4'))
def anima(PLANOS, sal, elegidos=None, spp=4, esc=62, fps=30, paso=1, post=None):
    """PLANOS = [dict(n, dur, est, cua, tam=(w, h) opcional)]. Reanuda: salta los cuadros que ya existen."""
    import time
    for P in PLANOS:
        if elegidos and P['n'] not in elegidos: continue
        N = round(P['dur'] * fps); D = f'{sal}/{P["n"]}'; os.makedirs(D, exist_ok=True); falta = [i for i in range(0, N, paso) if not os.path.exists(f'{D}/{i:04d}.jpg') and i % int(os.environ.get('DE', '1')) == int(os.environ.get('YO', '0'))]
        if not falta: continue
        MT.clear(); IM.clear(); nueva(); ajustes(spp, *P.get('tam', (1080, 1920)), esc); P['est'](); fijo = set(bpy.data.objects); t0 = time.time()
        for i in falta:
            P['cua'](i / fps); p = f'{TMP}/{P["n"]}_{i}.png'; render(p); im = Image.open(p).convert('RGB'); im = post(im, P, i / fps) if post else im; im.save(f'{D}/{i:04d}.tmp.jpg', quality=96); os.replace(f'{D}/{i:04d}.tmp.jpg', f'{D}/{i:04d}.jpg'); os.remove(p)
            q = [o for o in bpy.data.objects if o not in fijo]; dd = {o.data for o in q if o.data}; bpy.data.batch_remove(q); bpy.data.batch_remove(list(dd))
        print('PLANO', P['n'], len(falta), 'cuadros', round((time.time() - t0) / len(falta), 1), 's/cuadro', flush=True)
def brillo(im, col=(80, 255, 60), k=.9, r=.018):
    """Halo alrededor de lo que brilla en ese color."""
    from PIL import ImageFilter
    a = np.asarray(im, float); m = np.clip((a[..., 1] - np.maximum(a[..., 0], a[..., 2]) - 70) / 110, 0, 1) * (a[..., 1] > 175); g = np.zeros(m.shape); w = im.width
    for f in (r, r * 3): g += np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(w * f)), float) / 255 * .6
    return Image.fromarray(np.clip(255 - (255 - a) * (1 - np.clip(g[..., None] * k, 0, 1) * np.array(col) / 255), 0, 255).astype(np.uint8))
