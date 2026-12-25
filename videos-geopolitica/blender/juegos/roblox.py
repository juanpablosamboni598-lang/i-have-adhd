"""Avatar de bloques redondeados al estilo clásico de Roblox (cabeza cilíndrica, brazos y piernas de bloque, manos en pinza), con ropa, pelo y cara propios.
Unidades del personaje: 5 "studs" de alto; esc lo pasa a metros. Mira hacia -Y."""
from base import *
def tela(nom, c, costuras=(), n=256, manchas=6):
    r = np.random.default_rng(sum(map(ord, nom))); b = r.normal(0, 1, (n // 16, n // 16)); g = np.asarray(Image.fromarray(((b - b.min()) / np.ptp(b) * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC), float) / 255 - .5
    a = np.array(hx(c), float) + (g * manchas * 4)[..., None] + r.normal(0, 3.2, (n, n, 1)); a[::3] -= 3; [a.__setitem__((slice(y, y + 3), slice(None)), a[y:y + 3] - 26) for y in costuras]
    return mat('t' + nom, img=imagen('t' + nom, np.clip(a, 0, 255).astype(np.uint8)), pixel=False, rug=.88, esp=.2)
CR = {}
def cara_rbx(e, boca=None, n=640):
    """e: susto feliz sueno espiral nervios enojo decidido. boca: a o m g l (si no, la propia de la expresión)."""
    if (e, boca) in CR: return CR[(e, boca)]
    K = 2; N = n * K; im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im); q = N / 512; k = '#140C0A'; Z = 1.3 if e == 'susto' else 1.14
    X = lambda x: ((x - 256) * Z + 256) * q; Y = lambda y: ((y - 240) * Z + 244) * q
    E = lambda x, y, a, b, c: d.ellipse([X(x - a), Y(y - b), X(x + a), Y(y + b)], fill=c)
    def curva(P, w, c=k, fin=.45):
        P = [Vector(p) for p in P]; w *= Z
        for t in np.linspace(0, 1, 60).tolist(): a = (1 - t) ** 2 * P[0] + 2 * t * (1 - t) * P[1] + t * t * P[2]; g = w * (fin + (1 - fin) * math.sin(math.pi * t)) * q / 2; d.ellipse([X(a.x) - g, Y(a.y) - g, X(a.x) + g, Y(a.y) + g], fill=c)
    for s in (-1, 1):
        x = 256 + s * 74
        if e == 'susto': E(x, 200, 47, 52, k); E(x, 200, 38, 43, '#FFFFFF'); E(x - 3, 202, 11, 12, k); curva([(x - s * 34, 118), (x + s * 4, 92), (x + s * 48, 122)], 18)
        if e in ('feliz', 'nervios', 'enojo', 'decidido'):
            dx = {'nervios': 13}.get(e, 0); E(x, 206, 40, 50, k); E(x, 206, 32, 42, '#FFFFFF'); E(x + dx, 212, 23, 31, '#5A3416'); E(x + dx, 214, 15, 21, k); E(x + dx - 8, 199, 10, 11, '#FFFFFF'); E(x + dx + 8, 226, 5, 5, '#FFFFFF')
            curva({'feliz': [(x - s * 36, 128), (x, 104), (x + s * 42, 124)], 'nervios': [(x - s * 38, 120), (x, 112), (x + s * 40, 146)]}.get(e, [(x - s * 44, 164), (x, 140), (x + s * 44, 120)]), 17)
        if e == 'sueno': curva([(x - 38, 208), (x, 236), (x + 38, 208)], 13); curva([(x - s * 34, 150), (x, 132), (x + s * 40, 150)], 13)
        if e == 'espiral':
            E(x, 204, 46, 48, k); E(x, 204, 39, 41, '#FFFFFF')
            for t in np.linspace(0, 1, 160).tolist(): a = t * 11; r_ = 3 + 31 * t; E(x + s * r_ * math.cos(a), 204 + r_ * math.sin(a), 2.7, 2.7, k)
            curva([(x - s * 36, 126), (x, 116), (x + s * 40, 140)], 15)
    b = boca or {'susto': 'g', 'feliz': 'a', 'sueno': 'o', 'espiral': 'onda', 'nervios': 'onda', 'enojo': 't', 'decidido': 'm'}[e]
    if b == 'g': d.polygon([(X(a), Y(c)) for a, c in ((182, 366), (204, 318), (240, 298), (290, 302), (324, 328), (334, 370), (300, 358), (256, 352), (212, 360))], fill=k); curva([(186, 364), (256, 346), (330, 368)], 17); [d.rectangle([X(212 + i * 22), Y(318), X(229 + i * 22), Y(333)], fill='#FFFFFF') for i in range(4)]
    if b == 'a': d.chord([X(180), Y(262), X(332), Y(384)], 0, 180, fill=k); d.chord([X(193), Y(272), X(319), Y(373)], 8, 172, fill='#FFFFFF'); d.chord([X(214), Y(330), X(298), Y(388)], 180, 360, fill='#D9485C')
    if b == 'o': E(258, 336, 24, 30, k); E(258, 344, 15, 16, '#8E2F3B')
    if b == 'm': curva([(206, 322), (256, 354), (306, 322)], 12)
    if b == 'l': curva([(214, 332), (256, 332), (298, 332)], 12)
    if b == 't': curva([(206, 346), (256, 312), (306, 346)], 14)
    if b == 'onda': curva([(202, 336), (224, 312), (246, 334)], 11, fin=.9); curva([(246, 334), (266, 354), (286, 332)], 11, fin=.9); curva([(286, 332), (298, 318), (312, 336)], 11, fin=.9)
    if e == 'nervios': d.polygon([(X(a), Y(c)) for a, c in ((398, 120), (384, 160), (412, 160))], fill='#7CC8F5'); E(398, 164, 15, 17, '#7CC8F5'); E(393, 162, 4, 6, '#FFFFFF')
    CR[(e, boca)] = np.asarray(im.resize((n, n), Image.LANCZOS)); return CR[(e, boca)]
def giro(nom, perfil, m, N=48):
    """Sólido de revolución suave."""
    v = [(r * math.cos(2 * math.pi * i / N), r * math.sin(2 * math.pi * i / N), z) for r, z in perfil for i in range(N)]; f = [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i) for j in range(len(perfil) - 1) for i in range(N)]
    o = objeto(nom, v, f, mats=[m]); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return o
def mechones(M, c, sem=2, alto=1.0, largo=0):
    """Pelo 3D por mechones curvos que nacen en la coronilla."""
    r = random.Random(sem); ms = [mat(f'pelo{c}{i}', k, rug=.38, esp=.5) for i, k in enumerate(c)]; cap = giro('casco', [(.001, .74)] + [(.70 * math.sin(a), .22 + .52 * math.cos(a)) for a in np.linspace(.1, 1.6, 12).tolist()], ms[0]); cap.matrix_world = M @ Matrix.Translation((0, .06, .02)) @ Matrix.Rotation(-.5, 4, 'X')
    L = [(a, 1.0) for a in np.linspace(0, 2 * math.pi, 15, endpoint=False).tolist()] + [(a + .2, .62) for a in np.linspace(0, 2 * math.pi, 11, endpoint=False).tolist()] + [(a + .1, .3) for a in np.linspace(0, 2 * math.pi, 6, endpoint=False).tolist()]
    for i, (a, k) in enumerate(L):
        a += r.uniform(-.12, .12); x, y = math.cos(a), math.sin(a); fr = y < -.3; ab = (.5 if fr else -.12) if k == 1 else .7; t = r.uniform(-.3, .3)
        P = [(x * .12 * k, y * .12 * k, .74), (x * .52 * k, y * .52 * k, (.98 if k == 1 else 1.1) * alto + r.uniform(-.03, .06)), (x * (.80 if k == 1 else .86 * k) - y * t * .3, y * (.80 if k == 1 else .86 * k) + x * t * .3, (.66 if k == 1 else 1.0) * alto), (x * (.74 if k == 1 else 1.05 * k) - y * t, y * (.76 if k == 1 else 1.05 * k) + x * t, ab + r.uniform(-.06, .08) - (largo if y > -.35 and k == 1 else 0))]
        cu = bpy.data.curves.new('m', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .165; cu.bevel_resolution = 2; cu.resolution_u = 6; s = cu.splines.new('NURBS'); s.points.add(3); s.use_endpoint_u = True; s.order_u = 4; [setattr(s.points[j], 'co', (*p, 1)) for j, p in enumerate(P)]; [setattr(s.points[j], 'radius', w) for j, w in enumerate((.6, 1.25, 1.0, .04))]
        cu.materials.append(r.choice(ms)); o = bpy.data.objects.new('m', cu); o.matrix_world = M; bpy.context.collection.objects.link(o)
def avatar(p, pos=(0, 0, 0), rot=(0, 0, 0), esc=.36, e='feliz', boca=None, sq=1, tronco=(0, 0, 0), cabeza=(0, 0, 0), manoD=None, manoI=None, pieD=None, pieI=None, cadera=0, dedos=1):
    """Manos y pies en studs del personaje. rot = giro completo en grados (x, y, z)."""
    B = Matrix.Translation(pos) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4() @ Matrix.Diagonal((esc / sq ** .5, esc / sq ** .5, esc * sq, 1)); ca, pa, pi, za = p['camisa'], p['pant'], mat('piel' + p['piel'], p['piel'], rug=.55, esp=.35), p['zap']
    T = B @ Matrix.Translation((0, 0, 2 + cadera)) @ Euler([math.radians(a) for a in tronco]).to_matrix().to_4x4(); LT = B.inverted() @ T
    def pon(a, c, m, M, b=.12, **k): o = caja('a', a, (0, 0, 0), m, bisel=b, **k); o.matrix_world = M @ Matrix.Translation(c); return o
    pon((2, 1, 1.55), (0, 0, 1.22), ca, T, .13); pon((1.94, .97, .5), (0, 0, .26), ca, T, .1); pon((1.98, 1.0, .2), (0, 0, .06), pa, T, .05); pon((.62, .1, .16), (0, -.5, .08), mat('heb', '#B9BDC4', rug=.25, metal=.9), T, .03)
    if p.get('capucha'):
        o = pon((1.45, .62, .5), (0, .42, 1.98), ca, T, .2); [pon((.05, .05, .5), (s * .2, -.53, 1.5), mat('cord', '#F2EFE8'), T, .02) for s in (-1, 1)]; pon((1.15, .1, .5), (0, -.5, .72), ca, T, .05); pon((.62, .03, .62), (0, -.505, 1.32), p['logo'], T, .0) if p.get('logo') else 0
    if p.get('delantal'): pon((1.35, .05, 1.0), (0, -.51, .55), p['delantal'], T, .02); pon((.95, .05, .62), (0, -.51, 1.3), p['delantal'], T, .02); pon((.55, .03, .34), (0, -.545, .55), mat('bols', '#E59A7C', rug=.9), T, .012); [pon((.1, .05, .5), (s * .4, -.505, 1.8), p['delantal'], T, .015) for s in (-1, 1)]
    fr = LT.to_3x3() @ Vector((0, -1, 0))
    for s, m in ((-1, manoI), (1, manoD)):
        S = LT @ Vector((s * 1.5, 0, 1.62)); Q = Vector(m) if m else Vector((s * 1.62, -.05, 2.12 + cadera)); C, F = ik(S, Q, .92, 1.0, (s * .6, .55, -.5)); U = B @ eje(S, C, fr); W = B @ eje(C, F, fr)
        pon((.98, .98, 1.12), (0, 0, -.22), ca, U, .17); pon((.9, .9, .82), (0, 0, -.26), ca if p.get('capucha') else pi, W, .14); pon((.94, .94, .16), (0, 0, -.6), ca if p.get('capucha') else pi, W, .05)
        H = W @ Matrix.Translation((0, 0, -.92)); pon((.62, .74, .42), (0, 0, 0), pi, H, .13)   # mano: palma, dedos curvados y pulgar
        for a, c, g in (((.6, .24, .46), (0, -.33, -.28), 24), ((.56, .22, .36), (0, -.2, -.55), 72), ((.36, .22, .5), (0, .3, -.28), -16)): o = caja('d', a, (0, 0, 0), pi, bisel=.09); o.matrix_world = H @ Matrix.Translation(c) @ Matrix.Rotation(math.radians(g * dedos * -1), 4, 'X')
    for s, m in ((-1, pieI), (1, pieD)):
        S = LT @ Vector((s * .5, 0, 0)); Q = Vector(m) if m else Vector((s * .52, 0, .28)); C, F = ik(S, Q, .88, .88, (0, -1, 0)); f2 = (0, -1, 0) if abs((F - S).normalized().y) < .9 else (0, 0, 1); U = B @ eje(S, C, f2); W = B @ eje(C, F, f2)
        pon((.97, .98, 1.1), (0, 0, -.42), pa, U, .13); pon((.95, .96, .92), (0, 0, -.38), pa, W, .12); pon((.9, 1.22, .36), (0, -.14, -.92), za, W, .13); pon((.94, 1.28, .12), (0, -.14, -1.08), mat('suela', '#F4F4F2', rug=.6), W, .04)
    C = T @ Matrix.Translation((0, 0, 2.0)) @ Euler([math.radians(a) for a in cabeza]).to_matrix().to_4x4() @ Matrix.Scale(1.08, 4); c = giro('cuello', [(.001, -.1), (.3, -.1), (.3, .1), (.001, .1)], pi); c.matrix_world = C
    R, b = .62, .17; pf = [(.001, .04)] + [(R - b + b * math.sin(a), .04 + b - b * math.cos(a)) for a in np.linspace(0, math.pi / 2, 7).tolist()] + [(R - b + b * math.cos(a), 1.22 - b + b * math.sin(a)) for a in np.linspace(0, math.pi / 2, 7).tolist()] + [(.001, 1.22)]; o = giro('cab', pf, pi); o.matrix_world = C
    n = 24; A = math.radians(62); v = []; f = []; uv = []
    for i in range(n + 1): a = -A + 2 * A * i / n; v += [((R + .006) * math.sin(a), -(R + .006) * math.cos(a), z) for z in (.17, 1.11)]
    for i in range(n): f.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1)); u = [.5 + math.sin(-A + 2 * A * (i + k) / n) / math.sin(A) / 2 for k in (0, 1)]; uv += [(u[0], 0), (u[1], 0), (u[1], 1), (u[0], 1)]
    o = objeto('cara', v, f, uv, mats=[mat(f'cr{e}{boca}', img=imagen(f'cr{e}{boca}', cara_rbx(e, boca)), alfa=True, pixel=False, rug=.55)]); o.matrix_world = C; [setattr(q, 'use_smooth', True) for q in o.data.polygons]; mechones(C @ Matrix.Translation((0, 0, .42)), p['pelo'], p.get('sem', 2), 1.0, p.get('largo', 0)); return T
def madera(nom='madera', c='#6B4026', rep=1):
    r = np.random.default_rng(6); n = 512; y = np.arange(n)[:, None]; x = np.arange(n)[None]; b = np.cumsum(r.normal(0, 1, n)); w = np.interp(np.arange(n), np.linspace(0, n, 12), r.normal(0, 14, 12)); g = np.interp((y + w[None] * .8) % n, np.arange(n), b - np.linspace(b[0], b[-1], n)); a = np.array(hx(c), float) + (g * 1.5)[..., None] + (np.repeat(r.normal(0, 5, (n, n // 16)), 16, 1))[..., None]
    return mat(nom, img=imagen(nom, np.clip(a, 0, 255).astype(np.uint8)), pixel=False, rug=.5, esp=.35)
def alfombra():
    r = np.random.default_rng(3); n = 512; a = np.zeros((n, n, 3)); q = [np.asarray(Image.fromarray(r.integers(0, 255, (n // s, n // s), dtype=np.uint8)).resize((n, n), Image.BICUBIC), float) / 255 for s in (4, 8, 32)]; k = q[0] * .5 + q[1] * .3 + q[2] * .3; P = [hx(c) for c in ('#94806A', '#B8A182', '#D2BF9C', '#E8DCC2', '#BFA68C')]
    a = np.array(P, float)[np.clip((k - .25) * 6, 0, 4).astype(int)] + r.normal(0, 9, (n, n, 1)); return mat('alf', img=imagen('alf', np.clip(a, 0, 255).astype(np.uint8)), pixel=False, rug=1, esp=.05, bump=140)
