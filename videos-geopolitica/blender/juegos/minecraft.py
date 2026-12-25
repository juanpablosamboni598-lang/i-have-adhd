"""Personajes de bloques con proporciones del juego (32 px de alto: cabeza 8³, torso 8×12×4, brazos y piernas 4×12×4), piel de 64×64 pintada aquí,
pelo en relieve de 1 píxel y cara animable dibujada aparte (ojos, cejas y boca)."""
from base import *
def caja_uv(u, v, w, h, d): q = lambda x, y, a, b: (x / 64, 1 - (y + b) / 64, (x + a) / 64, 1 - y / 64); return {'t': q(u + d, v, w, d), 'd': q(u + d + w, v, w, d), 'l': q(u, v + d, d, h), 'f': q(u + d, v + d, w, h), 'r': q(u + d + w, v + d, d, h), 'b': q(u + 2 * d + w, v + d, w, h)}
def sombra(a, k): return np.clip(a.astype(int) + k, 0, 255).astype(np.uint8)
def piel(p):
    s = np.zeros((64, 64, 3), np.uint8); r = np.random.default_rng(p.get('sem', 1))
    def pinta(u, v, w, h, d, c, var=7):
        H, W = d + h, 2 * (w + d); b = np.array(hx(c), int) + r.integers(-var, var + 1, (H, W, 1)); b[d:] += np.linspace(5, -9, h).astype(int)[:, None, None]; s[v:v + H, u:u + W] = np.clip(b, 0, 255)
    pinta(0, 0, 8, 8, 8, p['piel'], 4); s[8:10, 0:32] = np.clip(np.array(hx(p['pelo'])) + r.integers(-8, 9, (2, 32, 1)), 0, 255); s[8:14, 24:32] = np.clip(np.array(hx(p['pelo'])) + r.integers(-8, 9, (6, 8, 1)), 0, 255)
    pinta(16, 16, 8, 12, 4, p['camisa']); [pinta(u, v, 4, 12, 4, p['camisa']) for u, v in ((40, 16), (32, 48))]; [pinta(u, v, 4, 12, 4, p['pant']) for u, v in ((0, 16), (16, 48))]
    for u, v in ((40, 16), (32, 48)): man = p.get('manga', 9); s[v + 4 + man:v + 16, u:u + 16] = np.clip(np.array(hx(p['piel'])) + r.integers(-5, 6, (12 - man, 16, 1)), 0, 255); s[v:v + 4, u + 8:u + 12] = hx(p['piel']); s[v + 3 + man, u:u + 16] = sombra(np.array(hx(p['camisa'])), -26)
    for u, v in ((0, 16), (16, 48)): s[v + 13:v + 16, u:u + 16] = np.clip(np.array(hx(p['zap'])) + r.integers(-6, 7, (3, 16, 1)), 0, 255)
    if p.get('extra'): p['extra'](s, r)
    return s
def cara(e, ojo='#6B3F1D', ceja='#2A1710', n=512):
    """Cara dibujada en vector: se cambia de golpe, como en la referencia."""
    K = 2; N = n * K; im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im); q = N / 512
    def R(x, y, w, h, c, r=0): d.rounded_rectangle([x * q, y * q, (x + w) * q, (y + h) * q], r * q, fill=c)
    def curva(P, w, c='#1B0F0B'):
        P = [Vector(p) for p in P]; pts = [((1 - t) ** 2 * P[0] + 2 * t * (1 - t) * P[1] + t * t * P[2]) * q for t in np.linspace(0, 1, 40).tolist()]
        for a in pts: d.ellipse([a.x - w * q / 2, a.y - w * q / 2, a.x + w * q / 2, a.y + w * q / 2], fill=c)
    brillo = e in ('brilla', 'grito'); os_ = {'calma': (96, 112, 0), 'susto': (108, 132, 0), 'pena': (100, 104, 0), 'mira': (98, 112, 0), 'grito': (104, 112, 0), 'brilla': (104, 100, 0), 'hipo': (0, 0, 0)}[e]
    for i, cx in enumerate((136, 376)):
        w, h, _ = os_; g = -1 if i == 0 else 1
        if e == 'hipo': curva([(cx - 48, 258), (cx, 300), (cx + 48, 258)], 13)
        else:
            y = 262 - h / 2; R(cx - w / 2 - 5, y - 5, w + 10, h + 10, '#1B0F0B', 12); R(cx - w / 2, y, w, h, '#FFFFFF' if not brillo else '#DFFFD8', 8)
            iw = w * .5; ix = cx - iw / 2 + (-g * 10) + {'mira': 16, 'pena': 0}.get(e, 0); iy = y + h * (.28 if e != 'pena' else .3); ih = h * .68
            R(ix, iy, iw, ih, ojo if not brillo else '#8CFF6A', 4); R(ix + iw * .22, iy + ih * .24, iw * .56, ih * .62, '#120A08' if not brillo else '#F6FFF2'); R(ix + iw * .1, iy + ih * .06, iw * .32, ih * .28, '#FFFFFF')
        by = {'calma': 176, 'susto': 150, 'pena': 182, 'mira': 172, 'grito': 176, 'brilla': 184, 'hipo': 196}[e]; inc = {'pena': 18, 'susto': 10, 'grito': 20, 'hipo': 10}.get(e, -4)
        curva([(cx + g * 56, by + inc), (cx, by - 14), (cx - g * 52, by - inc)], 17, ceja)
    if e == 'calma': curva([(218, 392), (256, 412), (294, 392)], 9)
    if e == 'mira': curva([(236, 402), (258, 396), (280, 402)], 9)
    if e == 'pena': curva([(212, 416), (256, 382), (300, 416)], 10)
    if e in ('susto', 'hipo'): d.ellipse([234 * q, 376 * q, 278 * q, 424 * q], fill='#3A0D12', outline='#1B0F0B', width=int(7 * q))
    if e in ('grito',): R(170, 356, 172, 120, '#1B0F0B', 14); R(179, 365, 154, 102, '#4A0F16', 8); R(192, 365, 128, 24, '#FFFFFF'); R(200, 432, 112, 35, '#E2606C', 10)
    if e == 'brilla': R(196, 392, 120, 44, '#1B0F0B', 10); R(204, 400, 104, 28, '#FFFFFF', 4); [R(204 + 26 * i, 400, 3, 28, '#1B0F0B') for i in range(1, 4)]
    if e == 'pena':
        for cx in (150, 362): R(cx, 318, 20, 66, '#8FD4FF', 9)
    return np.asarray(im.resize((n, n), Image.LANCZOS))
def pelo(p):
    """Voxels en coordenadas de cabeza (px): x -4..3, y -4..3, z 0..7; una capa por fuera."""
    r = random.Random(p.get('sem', 1)); c0 = p['pelo']; P = ['#%02X%02X%02X' % tuple(int(max(0, min(255, v + k))) for v in hx(c0)) for k in (-14, -5, 5, 14)]; L = {}
    pon = lambda x, y, z: L.__setitem__((x, y, z), P[min(3, max(0, int((z + 1) / 9 * 3) + r.choice([-1, 0, 0, 1])))])
    largo = p.get('largo', 3); fle = p.get('flequillo', [3, 2, 1, 1, 2, 2, 3, 4])
    for x in range(-5, 5):
        for y in range(-5, 5):
            if -4 <= x <= 3 or -4 <= y <= 3: pon(x, y, 8)
    for z in range(-largo, 8) if largo > 3 else range(largo, 8):
        for i in range(-5, 5): pon(i, 4, z)
        for y in range(-4 if z > 4 else (-3 if z > 2 else -1), 4):
            if z >= 0 or y >= 0: pon(-5, y, z); pon(4, y, z)
    for x in range(-4, 4):
        for z in range(8 - fle[x + 4], 8): pon(x, -5, z)
    pon(-5, -5, 7); pon(4, -5, 7)
    if p.get('cola') == 'coletas':
        for s in (-7, 5):
            for z in range(-1, 5):
                for y in (0, 1): [pon(s + k, y, z) for k in (0, 1)]
            for k in (0, 1): L[(s + k, 0, 5)] = L[(s + k, 1, 5)] = p.get('liga', '#F0679E')
    if p.get('cola') == 'mono': [pon(x, y, z) for x in range(-2, 2) for y in range(0, 4) for z in range(9, 12)]
    if p.get('barba'): [L.__setitem__((x, -5, z), P[(x + z) % 2]) for x in range(-4, 4) for z in (0,)]; [L.__setitem__((x, y, z), P[1]) for x in (-5, 4) for y in range(-4, -1) for z in (0, 1, 2)]
    return [(k, v) for k, v in L.items()]
def persona(nom, p, pos=(0, 0, 0), ry=0, e='calma', esc=1, tronco=(0, 0, 0), cabeza=(0, 0, 0), manoD=None, manoI=None, pieD=None, pieI=None, cadera=0, bri=0, hincha=1, cara_ojo=None):
    """Manos y pies en coordenadas del personaje (m, sin escalar; -Y es el frente). hincha > 1 = inflado como a punto de explotar; bri = brillo blanco."""
    im = imagen('piel_' + nom, piel(p)); ma = mat(f'piel_{nom}_{bri}', img=im, rug=.82, esp=.25, emis='img' if bri else None, fuerza=bri)
    B = Matrix.Translation(pos) @ Matrix.Rotation(math.radians(ry), 4, 'Z') @ Matrix.Scale(esc, 4); g = PX
    H = Vector((0, 0, 12 * g + cadera)); T = B @ Matrix.Translation(H) @ Euler([math.radians(a) for a in tronco]).to_matrix().to_4x4(); iB = B.inverted(); LT = iB @ T
    def seg(a, uv, A, C, fr, z0, h, ancho=1):  # tramo que cuelga de A hacia C
        o = caja(nom, (a[0] * ancho, a[1] * ancho, h), (0, 0, 0), ma, uv); o.data.transform(Matrix.Translation((0, 0, -h / 2 + z0))); o.matrix_world = B @ eje(A, C, fr); return o
    o = caja(nom, (8 * g * hincha, 4 * g * hincha * 1.02, 12 * g), (0, 0, 0), ma, caja_uv(16, 16, 8, 12, 4)); o.matrix_world = T @ Matrix.Translation((0, 0, 6 * g))
    for s, m, (u, v) in ((-1, manoI, (40, 16)), (1, manoD, (32, 48))):
        S = LT @ Vector((s * (4 * hincha + 2) * g, 0, 11 * g)); Q = Vector(m) if m else Vector((s * 6.6 * g, -.02, 13 * g + cadera)); C, F = ik(S, Q, 6 * g, 6 * g, (s * .55, .5, -.6)); fr = (LT.to_3x3() @ Vector((0, -1, 0)))
        U = caja_uv(u, v, 4, 12, 4); sup = {k: (c[0], (c[1] + c[3]) / 2, c[2], c[3]) if k in 'flrb' else c for k, c in U.items()}; inf = {k: (c[0], c[1], c[2], (c[1] + c[3]) / 2) if k in 'flrb' else c for k, c in U.items()}; inf['t'] = inf['f']
        seg((4 * g, 4 * g), sup, S, C, fr, 1 * g, 7.6 * g); seg((4 * g, 4 * g), inf, C, F, fr, .6 * g, 7 * g, 1.015)
    for s, m, (u, v) in ((-1, pieI, (0, 16)), (1, pieD, (16, 48))):
        S = LT @ Vector((s * 2 * g, 0, 0)); Q = Vector(m) if m else Vector((s * 2.02 * g, 0, 0)); C, F = ik(S, Q, 6 * g, 6 * g, (0, -1, 0)); fr = (0, -1, 0)
        U = caja_uv(u, v, 4, 12, 4); sup = {k: (c[0], (c[1] + c[3]) / 2, c[2], c[3]) if k in 'flrb' else c for k, c in U.items()}; inf = {k: (c[0], c[1], c[2], (c[1] + c[3]) / 2) if k in 'flrb' else c for k, c in U.items()}
        seg((3.98 * g, 3.98 * g), sup, S, C, fr, .3 * g, 6.6 * g); seg((3.98 * g, 3.98 * g), inf, C, F, fr, .3 * g, 6.3 * g, 1.01)
    if p.get('falda'): f = objeto(nom + 'f', [(x * w, y * d, z) for z, w, d in ((3 * g, 4.15 * g, 2.15 * g), (-7 * g, 5.3 * g, 3.3 * g)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3)], mats=[mat('f' + nom, p['falda'], rug=.9)]); f.matrix_world = T
    C = T @ Matrix.Translation((0, 0, 12 * g)) @ Euler([math.radians(a) for a in cabeza]).to_matrix().to_4x4(); k = p.get('cab', 1); C = C @ Matrix.Scale(k, 4)
    o = caja(nom + 'c', (8 * g,) * 3, (0, 0, 0), ma, caja_uv(0, 0, 8, 8, 8)); o.matrix_world = C @ Matrix.Translation((0, 0, 4 * g))
    f = cara(e, p.get('ojo', '#6B3F1D'), p.get('ceja', '#2A1710')); luz = e in ('brilla', 'grito') and bri
    plano(nom + 'k', 7.6 * g, 7.6 * g, mat(f'cara_{nom}_{e}_{bri}', img=imagen(f'cara_{nom}_{e}', f), alfa=True, pixel=False, rug=.6, emis='img' if luz else None, fuerza=1.6 if luz else 0), C @ Matrix.Translation((0, -4 * g - .004, 3.7 * g)))
    v = voxeles(nom + 'p', pelo(p), C @ Matrix.Scale(1.0, 4), g); return C
def _tor(s, x, y, w, h, c): s[20 + y:20 + y + h, 20 + x:20 + x + w] = hx(c) if isinstance(c, str) else c
def _bot(c, x=3, n=4): return lambda s: [_tor(s, x, 2 + 3 * i, 1, 1, c) for i in range(n)]
def ropa_nino(s, r):
    s[24:26, 16:40] = hx('#F5F1E4'); s[27, 16:40] = hx('#F5F1E4'); _tor(s, 2, 0, 4, 1, '#C9862A'); s[31, 16:40] = hx('#C98A2C')
    for v, u in ((16, 40), (48, 32)): s[v + 7, u:u + 16] = hx('#F5F1E4')
    s[24, 0:16] = s[56, 16:32] = hx('#3C5C8C')
def ropa_mama(s, r):   # delantal crema con bolsillo
    A = lambda h, w: np.clip(np.array(hx('#F3E9D6')) + r.integers(-5, 6, (h, w, 1)), 0, 255); s[23:32, 21:27] = A(9, 6); s[20:23, 21] = s[20:23, 26] = hx('#F3E9D6'); s[20, 22:26] = hx('#E2AC82'); s[27, 16:40] = hx('#D9CBB0'); s[29:31, 23:25] = hx('#E8A0A0')
def ropa_papa(s, r):   # camisa de cuadros abierta sobre camiseta
    for u, v, W in ((16, 20, 24), (40, 20, 16), (32, 52, 16)):
        H = 12 if W == 24 else 5
        for x in range(W):
            for y in range(H): s[v + y, u + x] = hx(['#B5483E', '#8E332E', '#D9776A'][(x % 4 == 0) + (y % 4 == 0)] if (x % 4 == 0) + (y % 4 == 0) < 2 else '#6E2422')
    _tor(s, 3, 0, 2, 11, '#EFE8DA'); _tor(s, 0, 11, 8, 1, '#3A2C20'); _tor(s, 3, 11, 2, 1, '#E3BC4F')
def ropa_abuela(s, r):   # chal tejido y collar de perlas
    for x in range(24): s[20:25 + (x % 2), 16 + x] = np.array(hx('#E9DDF2')) - (x % 3) * 7
    for x in (1, 2, 3, 4, 5, 6): _tor(s, x, 1 if x in (1, 6) else 2, 1, 1, '#FFFFFF' if x % 2 else '#D8CFE6')
    _tor(s, 3, 4, 2, 1, '#E3BC4F'); [_tor(s, 3, y, 1, 1, '#F3E6B0') for y in (7, 9)]
G = dict(
    nino=dict(extra=ropa_nino, piel='#EDBE94', pelo='#8A5A2E', camisa='#E8A93A', pant='#4A6FA5', zap='#F0F0F0', ojo='#3E8E5A', ceja='#4E3015', cab=1.12, flequillo=[4, 3, 3, 2, 3, 2, 2, 3], sem=3),
    mama=dict(extra=ropa_mama, piel='#E2AC82', pelo='#2E2A3C', camisa='#6FB59A', pant='#3D4660', zap='#A8553A', ojo='#5A3A8A', ceja='#1C1826', largo=6, flequillo=[4, 3, 2, 2, 1, 2, 3, 4], falda='#5C9C84', sem=5, manga=6),
    papa=dict(extra=ropa_papa, piel='#D69C6E', pelo='#6E2F1C', camisa='#B5483E', pant='#5A4632', zap='#3A2C20', ojo='#3A6FA5', ceja='#4A1D10', barba=True, flequillo=[2, 2, 1, 1, 1, 1, 2, 2], sem=7, manga=5),
    abuela=dict(extra=ropa_abuela, piel='#EBC3A0', pelo='#D8D4DE', camisa='#A77BC0', pant='#6A5A80', zap='#5A4632', ojo='#6A6A72', ceja='#A8A4AE', cola='mono', flequillo=[3, 2, 2, 1, 1, 2, 2, 3], falda='#8E66A8', sem=9, largo=3))
