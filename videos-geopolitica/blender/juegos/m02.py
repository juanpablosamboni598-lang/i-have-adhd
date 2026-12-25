"""m02 "Las galletas de la abuela" (Minecraft, ~29 s). Uso: python m02.py <carpeta cuadros> [planos,separados] [spp] [esc%] [paso]
Variables: HILOS, YO/DE (repartir cuadros entre procesos), VOCES (carpeta con <id>.wav)."""
import sys, json; from minecraft import *
SAL = sys.argv[1]; EL = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] != '-' else None; SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 4; ESC = int(sys.argv[4]) if len(sys.argv) > 4 else 62; PASO = int(sys.argv[5]) if len(sys.argv) > 5 else 1
G_ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm02_tiempos.json'))); VO = os.environ.get('VOCES', ''); ENV = {}
def boca(pl, quien, t, d=None):
    """Boca según el volumen real de la voz."""
    for v in G_['voces']:
        if v[0] == pl and v[4] == quien:
            f = f'{VO}/{v[2]}.wav'
            if v[2] not in ENV: ENV[v[2]] = envolvente(f) if os.path.exists(f) else [.8, .3] * 20
            i = int((t - v[1]) * 30)
            if 0 <= i < len(ENV[v[2]]): x = max(ENV[v[2]][max(0, i - 1):i + 2]); return ('g' if v[2][0] == 'x' else 'a') if x > .42 else 'o' if x > .1 else (d or 'm')
    return d
DUR = {p[0]: p[1] for p in G_['planos']}; VERDE = '#5CFF38'
liso = lambda n, c, **k: mat(n, c, **{'rug': .7, 'esp': .3, **k})
def chispa(f=1.0): return mat('chispa', VERDE, rug=.5, emis=VERDE, fuerza=f)
par = lambda t, *T: any(0 <= t - x < .12 for x in T)   # parpadeo
def piso(x0, x1, y0, y1):
    r = np.random.default_rng(4); H, W = 1024, 512; a = np.zeros((H, W, 3))
    for i in range(8):
        y = int(r.integers(0, 300)) - 400
        for j in range(5):
            c = np.array(hx('#CDB9A3')) + r.integers(-10, 9); s = y + j * 400; s0, s1 = max(0, s), min(H, s + 400)
            if s1 > s0: a[s0:s1, i * 64:i * 64 + 64] = c + np.cumsum(r.normal(0, 1.1, (1, 64)), 1)[..., None] + r.normal(0, 1.6, (1, 64, 1)); a[s0:s0 + 2, i * 64:i * 64 + 64] -= 28
        a[:, i * 64:i * 64 + 2] -= 24
    objeto('piso', [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)], [(0, 1, 2, 3)], [(0, 0), ((x1 - x0) / 1.4, 0), ((x1 - x0) / 1.4, (y1 - y0) / 2.8), (0, (y1 - y0) / 2.8)], mats=[mat('piso', img=imagen('piso', np.clip(a, 0, 255).astype(np.uint8)), pixel=False, rug=.42, esp=.4)])
def pasillo(w=1.55, L=8, h=3.3, luz=1):
    P = liso('pared', '#E9E8E8', bump=60); B = liso('marco', '#F4F2EE', rug=.45); piso(-w, w, -5, L)
    for s in (-1, 1):
        caja('p', (.1, L + 5, h), (s * (w + .05), (L - 5) / 2, h / 2), P); caja('z', (.03, L + 5, .16), (s * (w - .015), (L - 5) / 2, .08), B, bisel=.008)
        for y in (.9, 4.2):
            caja('v', (.02, 1.0, 2.35), (s * (w - .005), y, 1.18), liso('puerta', '#BDB9B4')); [caja('m', (.09, .13, 2.5), (s * (w - .04), y + k * .56, 1.25), B, bisel=.01) for k in (-1, 1)]; caja('m', (.09, 1.25, .13), (s * (w - .04), y, 2.45), B, bisel=.01)
    caja('fondo', (2 * w, .1, h), (0, L, h / 2), P); caja('techo', (2 * w, L + 5, .1), (0, (L - 5) / 2, h + .05), liso('techo', '#E9E6E1'))
    area((0, -3.6, 3.1), (0, .6, 1), 2.4, 135 * luz, '#FFFBF5'); area((0, 3.2, 3.25), (0, 3.2, 0), 1.6, 52 * luz, '#FFFBF5'); area((0, 6.3, 3.25), (0, 6.3, 0), 1.6, 28 * luz, '#FFFBF5'); mundo('#E6EDF7', .45 * luz)
def cocina():
    P = liso('pared', '#DAD8D4'); B = liso('mueble', '#F3F1ED', rug=.4); caja('fondo', (7, .1, 4), (0, 4.2, 2), P); piso(-3.5, 3.5, -3, 4.2); caja('techo', (7, 8, .1), (0, .5, 3.4), liso('techo', '#E9E6E1'))
    for x in (-.35, .45, 1.25, 2.05): caja('alto', (.76, .4, 1.1), (x, 3.95, 2.55), B, bisel=.02); caja('pan', (.52, .02, .84), (x, 3.74, 2.55), liso('pan', '#E4E1DB'), bisel=.01); caja('tir', (.03, .04, .2), (x + .28, 3.72, 2.2), liso('tir', '#8C8F94', rug=.3), bisel=.008); caja('bajo', (.76, .65, .92), (x, 3.8, .46), B, bisel=.02)
    caja('enc', (3.4, .72, .07), (.9, 3.78, .96), liso('marmol', '#C9C4BC', rug=.25), bisel=.01); caja('salp', (3.4, .02, .75), (.9, 4.14, 1.4), mbloque('ladrillo'), rep=True)
    caja('vent', (1.1, .03, 1.2), (-1.5, 4.13, 2.0), mat('cielo', '#A9CBEA', emis='#A9CBEA', fuerza=1.1)); [caja('vm', a, c, B, bisel=.01) for a, c in (((.08, .08, 1.3), (-2.06, 4.1, 2)), ((.08, .08, 1.3), (-.94, 4.1, 2)), ((1.2, .08, .08), (-1.5, 4.1, 2.62)), ((1.2, .08, .08), (-1.5, 4.1, 1.38)), ((.05, .06, 1.2), (-1.5, 4.1, 2)))]
    caja('mesa', (3.4, 1.1, .12), (0, -.75, .98), liso('meson', '#D9D4CC', rug=.3), bisel=.015); caja('mb', (3.2, .8, .92), (0, -.65, .46), B)
    r = np.random.default_rng(2); t = np.clip(np.array(hx('#D2A56B')) + np.cumsum(r.normal(0, 2.2, (64, 1)), 0)[..., None] + r.normal(0, 3, (64, 256, 1)), 0, 255); t[::16] -= 30; caja('tabla', (1.45, .8, .07), (.1, -.83, 1.075), mat('tabla', img=imagen('tabla', np.clip(t, 0, 255).astype(np.uint8)), pixel=False, rug=.5), bisel=.02)
    area((-1.6, -2.6, 3.1), (0, 0, 1.2), 1.8, 125, '#FFF8EF'); area((1.8, 2.2, 3.2), (.5, 3, 1), 1.5, 75, '#FFF8EF'); mundo('#DCE6F2', .42)
def galleta(p, r=.1, rot=(0, 0, 0), mord=0, polvo=True, esq=1):
    L = []; C = []; a = random.Random(esq + 5)
    for x in range(-4, 4):
        for y in range(-4, 4):
            q = (x + .5) ** 2 + (y + .5) ** 2; c1, c2, c3, c4 = a.choice(['#C98A4B', '#BE7F42', '#D39858']), a.random(), a.random(), a.random()
            if q > 15.5 or (y > 3 - mord): continue
            for z in (0, 1):
                if z == 1 and q > 11: continue
                L.append(((x, y, z), ('#5A3418' if c4 < .13 and z else c1) if q < 11 else '#A56A34'))
            if polvo and q < 9 and c2 < .3: C.append(((x, y, 2), 'x'))
    M = Matrix.Translation(p) @ Euler([math.radians(k) for k in rot]).to_matrix().to_4x4()
    if L: voxeles('g', L, M, r / 4)
    if C: mat('v' + VERDE, VERDE, rug=.5, emis=VERDE, fuerza=.75); voxeles('gc', [(c, VERDE) for c, _ in C], M, r / 4)
def frasco(p, rot, lleno=1.0, tapa=False):
    M = Matrix.Translation(p) @ Euler([math.radians(k) for k in rot], 'XYZ').to_matrix().to_4x4(); v = mat('vidrio', '#EAF6F2', rug=.04, esp=.6); v.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = 1
    for a, c, m in (((.27, .27, .33), (0, 0, .165), v), ((.225, .225, .25 * lleno), (0, 0, .02 + .125 * lleno), mat('polvo', '#37E01C', emis=VERDE, fuerza=.28)), ((.22, .22, .045), (0, 0, .35), liso('boca', '#B98A58'))): o = caja('fr', a, (0, 0, 0), m, bisel=.012); o.matrix_world = M @ Matrix.Translation(c)
    im = Image.new('RGB', (440, 300), '#F6EFDC'); d = ImageDraw.Draw(im); from PIL import ImageFont; from fontTools.ttLib import TTFont
    if 'etq' not in IM:
        F = f'{TMP}/lil.ttf'; ft = TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../remotion/public/fonts/lilita400.woff2')); ft.flavor = None; ft.save(F); d.rectangle([8, 8, 431, 291], outline='#7A4B22', width=10)
        d.text((220, 95), 'NO ES', font=ImageFont.truetype(F, 112), fill='#C22B1E', anchor='mm'); d.text((220, 205), 'AZÚCAR', font=ImageFont.truetype(F, 112), fill='#C22B1E', anchor='mm')
    m = mat('etq', img=imagen('etq', np.asarray(im)), pixel=False, rug=.8); plano('etq', .25, .17, m, M @ Matrix.Translation((0, -.1365, .15))); plano('etq', .25, .17, m, M @ Matrix.Rotation(math.pi, 4, 'Z') @ Matrix.Translation((0, -.1365, .15)))
    return M
def granos(L, s=.02): r = random.Random(1); cajas('gr', [(p, s * r.uniform(.6, 1.3), (r.random() * 3, r.random() * 3, 0)) for p in L], chispa(.75))
SITIOS = [(-.4, -1.08), (-.2, -.86), (-.1, -1.1), (.2, -1.12), (.48, -1.08), (.66, -.84)]
def niño(t, p, ry=0, **k): return persona('nino', G['nino'], p, ry, esc=k.pop('esc', .64), **k)
def cerca(cab, d, dz=.0, mm=45, f=1.0, dx=0, t=0, zoom=.04, D=3): z = 1 - zoom * min(1, t / D); return camara((cab[0] + dx, cab[1] - d * z, cab[2] + dz), cab, mm, f, (cab[0], cab[1] - .3, cab[2]))
def humito(t, c, n=8, sem=1, col='#B9F7A8', v=.5, vida=.9, t0=0):
    """Vapor de cubitos que sube y se encoge."""
    r = random.Random(sem); L = []
    for i in range(n):
        f = r.random(); x = ((t - t0) / vida + f) % 1; a = r.uniform(0, 6.3)
        if t - t0 > f * vida * .6 or t0 < 0: L.append(((c[0] + math.cos(a) * (.1 + .12 * x), c[1] + math.sin(a) * .1, c[2] + x * v), .055 * math.sin(math.pi * min(1, x * 1.1 + .05)), (x * 2, i, 0)))
    cajas('hu', L, mat('hum' + col, col, rug=1))
# ---------- planos ----------
def a_c(t):   # 1. mamá echa "azúcar"; el niño ya mastica
    k = math.sin(t * 17); v = sua(t, 2.0, 2.5); M = frasco((.10 + .012 * k, -.80, 1.40 + .02 * abs(k)), (0, 114 + 7 * k - 70 * v, 0), .9 - .1 * t); B = M @ Vector((0, 0, .36)); r = random.Random(8); L = []
    if v < .3:
        for i in range(70): f = r.random(); x = (t * 2.6 + f) % 1; L.append((B.x + .02 + .05 * x + r.gauss(0, .014), B.y + r.gauss(0, .018), B.z - x * x * (B.z - 1.15)))
    n = int(40 + 90 * min(1, t / 2.2))
    for i in range(n): d = abs(r.gauss(0, .085)); w = r.uniform(0, 6.3); L.append((B.x + .06 + d * math.cos(w) * 1.2, B.y - .02 + d * math.sin(w), 1.12 + max(0, .06 - d * .45) * r.random()))
    granos(L); [galleta((x, y, 1.115), .095, (0, 0, i * 37), esq=i) for i, (x, y) in enumerate(SITIOS)]
    persona('mama', G['mama'], (.38, .1, 0), -20, 'feliz' if t < 1.9 else 'calma', boca=boca('a', 'mama', t, 'm'), mira=(-.4, .8), manoD=(.40, -.66, 1.24 + .015 * k), manoI=(-.14, -.80, 1.30 + .015 * k), tronco=(8, 0, 2 * math.sin(t * 4)), cabeza=(9 + 2 * math.sin(t * 8), 5 * math.sin(t * 4), -6))
    q = int(t * 7) % 2; niño(t, (-.44, .0, .2 + .012 * abs(math.sin(t * 11))), 16, e='susto' if t < .5 else 'feliz', boca='q1' if q else 'q2', mira=(.5, .3), manoD=(.10, -.44, 1.42), manoI=(-.36, -.40, 1.36), cabeza=(-3 + 3 * q, 5, 8)); galleta((-.25, -.36, 1.17), .085, (80, 0, 14), 3)
    camara((.0, -3.02 + .1 * t / 2.8, 1.92), (.03, 0, 1.52), 36, .75, (.1, -.3, 1.5))
def b_c(t):   # 2. primer plano del niño: mastica, "¡qué rica!", hipo
    T = G_['hipos']['b']; z, s, c = salto(t, *T); h = t > T[0] - .02; q = int(t * 7) % 2; m = boca('b', 'nino', t, None if h else ('q1' if q else 'q2')); co = sua(t, 0, .35)
    niño(t, (0, 0, .2 + z), 4 * math.sin(t * 2), e='susto' if h else ('feliz' if t > .35 else 'calma'), boca='o' if h and m is None else m, sq=s, manoD=(.2, -.46, 1.42 if not h else 1.3), manoI=(-.24, -.44, 1.2), cabeza=(c - 2 * q * (not h), 0, 0), mira=(0, 0) if not h else (0, -.2)); galleta((.13, -.4, 1.12 + z * .6 - .06 * h), .085, (82, 0, -8), 3 + int(t * 1.5)) 
    [galleta((x, y, 1.115), .095, (0, 0, i * 37), esq=i) for i, (x, y) in enumerate(SITIOS)]
    if h: humito(t, (.0, -.3, 1.22 + z), 7, 3, '#C9FFB8', .4, .7, T[0])
    cerca((0, 0, 1.38), 1.75, .12, 46, .7, t=t, D=DUR['b'], zoom=.07)
def c_c(t):   # 3. el frasco gira y se lee la etiqueta; mamá se asoma
    g = reb(t, .1, .5); frasco((.0, -1.05, 1.115 + .1 * (1 - g)), (0, 0, 170 * (1 - g)), .55); [galleta((x * 1.5, y + .1, 1.115), .095, (0, 0, i * 37), esq=i) for i, (x, y) in enumerate(SITIOS) if abs(x) > .25]; granos([(random.Random(i).gauss(.0, .16), -1.15 + random.Random(i + 99).gauss(0, .06), 1.12) for i in range(40)])
    a = reb(t, .45, .8); persona('mama', G['mama'], (.02, .42, .16 - .04 * a), 0, 'calma' if t < .7 else 'susto', boca=boca('c', 'mama', t, 'l' if t < .7 else 'o'), mira=(0, 1), tronco=(4 + 5 * a, 0, 0), cabeza=(8 + 4 * a, 5 * math.sin(t * 3), 0), manoD=(.42, -.34, 1.16), manoI=(-.42, -.34, 1.16))
    k = sua(t, .4, 1.0); camara((0, -2.75, 1.66), (0, -.5, 1.55), 43, 1.6, (0, -1.0, 1.4))
def d_c(t):   # 4. ojos verdes; segundo y tercer hipo, cada vez más inflado
    T = G_['hipos']['d']; z, s, c = salto(t, *T); i = sum(reb(t, x, x + .25) for x in T) / len(T); luz = .25 * max(0, math.sin(t * 22)) * (t > T[-1] + .1); on = t > .22
    niño(t, (0, 0, .2 + z), 3 * math.sin(t * 9) * on, e='brilla' if on else 'susto', boca=boca('d', 'nino', t, 'd' if on else 'o'), sq=s, hincha=1 + .5 * i, bri=round(luz, 1), manoD=(.3 + .1 * i, -.45, 1.22), manoI=(-.3 - .1 * i, -.45, 1.22), cabeza=(c, 4 * math.sin(t * 30) * on * .5, 0))
    if on: punto((0, -.55, 1.45 + z), 1.0 + luz * 6, VERDE, .12); humito(t, (0, 0, 1.65 + z), 10, 5, '#B9F7A8', .5, .8, .2)
    [galleta((x, y, 1.115), .095, (0, 0, j * 37), esq=j) for j, (x, y) in enumerate(SITIOS)]; cerca((0, 0, 1.40), 1.72, .1, 46, .7, t=t, D=DUR['d'], zoom=.1)
def e_c(t):   # 5. mamá prueba una "para comprobar"
    T = G_['hipos']['e']; z, s, c = salto(t, *T); on = t > T[0] + .15; mo = sua(t, .1, .55); com = .55 < t < T[0] - .1; q = int(t * 7) % 2; i = reb(t, T[0], T[0] + .3)
    persona('mama', G['mama'], (0, 0, z), 3 * math.sin(t * 2), 'brilla' if on else 'susto' if t > T[0] - .02 else 'cierra' if com and t > .8 else 'calma', boca=boca('e', 'mama', t, 'd' if on else ('q1' if q else 'q2') if com else 'o'), sq=s, hincha=1 + .28 * i, mira=(0, .7) if t < .5 else (0, 0), manoD=(.16 + .16 * i, -.5, mez(1.15, 1.50, mo) - .2 * i), manoI=(-.36 - .1 * i, -.42, 1.12), cabeza=(c + 3 * q * com, 0, 0))
    if t < T[0]: galleta((.07, -.56, mez(1.28, 1.63, mo)), .1, (84, 0, 0), int(sua(t, .5, 1.2) * 5))
    if on: punto((0, -.6, 1.85 + z), 1.6, VERDE, .12); humito(t, (0, 0, 2.05 + z), 10, 6, '#B9F7A8', .5, .8, T[0])
    cerca((0, 0, 1.76), 2.25, .06, 44, .75, t=t, D=DUR['e'], zoom=.07)
def f_c(t):   # 6. papá entra al pasillo, traga tres galletas y se infla
    T = G_['hipos']['f']; z, s, c = salto(t, *T); an = min(1, t / .8); y = mez(2.6, .1, sua(t, -.3, .8)); w = math.sin(t * 15) * (1 - sua(t, .6, .85)); on = t > T[0] + .15; i = reb(t, T[0], T[0] + .3); g = .95; n = min(3, int(max(0, t - g + .3) / .3)); f = ((t - g) % .3) / .3; com = g <= t < g + .9
    persona('papa', G['papa'], (0, y, z + .03 * abs(w)), 0, 'brilla' if on else 'susto' if t > T[0] - .02 else 'feliz', boca=boca('f', 'papa', t, 'd' if on else 'g' if com and f < .5 else ('q1' if int(t * 8) % 2 else 'q2') if t > g else 'm'), sq=s, hincha=1 + .36 * i, manoD=(.34 + .16 * i, -.42, 1.12 + (.5 * math.sin(math.pi * f) if com else 0)), manoI=(-.24 - .2 * i, -.46, 1.10), pieD=(.13, -.28 * w, .1 * max(0, -w)), pieI=(-.13, .28 * w, .1 * max(0, w)), cabeza=(c - (10 * math.sin(math.pi * f) if com else 0), 0, 0), mira=(0, .5) if t < g else (0, 0))
    caja('ban', (.42, .28, .03), (-.12 - .1 * i, y - .50, 1.09 + z), liso('bandeja', '#8D9299', rug=.25, metal=.8), bisel=.01); q = max(0, int((t - g) / .3) + 1) if t >= g else 0
    [galleta((-.24 - .1 * i + .11 * j, y - .52, 1.11 + z), .075, (0, 0, 20 * j), esq=j) for j in range(3) if j >= q]
    if com and n <= 3: x = f; galleta(mez((.0, y - .5, 1.15), (0, y - .34, 1.72), x)[:2] + (mez(1.15, 1.70, x) + .16 * math.sin(math.pi * x),), .075, (400 * x, 0, 0), esq=q)
    if on: punto((0, y - .6, 1.85 + z), 1.6, VERDE, .12); humito(t, (0, y, 2.05 + z), 10, 7, '#B9F7A8', .5, .8, T[0])
    cerca((0, .1, 1.55), 2.6, .0, 38, .9, t=t, D=DUR['f'], zoom=.06)
def g_c(t):   # 7. todos con hipo en el pasillo; la abuela llega con otra bandeja
    HI = G_['hipos']['g']; pr = lambda k: 1 + .06 * math.sin(t * 6 + k)
    for nom, p, x, y, ry, esc, k in (('mama', 'mama', -.6, .5, 10, 1, 0), ('papa', 'papa', -.02, 1.5, 0, 1, 1), ('nino', 'nino', .0, -.75, 0, .64, 2)):
        z, s, c = salto(t, *[h + .16 * k for h in HI[:-1]], HI[-1]); h = {'mama': 1.25, 'papa': 1.36, 'nino': 1.45}[nom]; u = 1 / esc if nom == 'nino' else 1
        persona(nom, G[p], (x, y, z), ry + 4 * math.sin(t * 9 + k), 'brilla', boca=boca('g', nom, t, 'g' if z > .02 else 'd'), esc=esc, sq=s, hincha=h * pr(k), manoD=(.42, -.38, 1.2 + z * 2), manoI=(-.42, -.38, 1.2 + z * 2), cabeza=(c, 0, 0)); punto((x, y - .5, (1.75 if nom != 'nino' else 1.15) + z), .9, VERDE, .12); humito(t, (x, y, (2.05 if nom != 'nino' else 1.35) + z), 6, k, '#B9F7A8', .45, .8, -1)
    e = sua(t, 1.0, 2.0); w = math.sin(t * 14) * (1 - sua(t, 1.8, 2.05)) * (t > 1.0); P = (mez(1.05, .62, e), mez(3.6, .1, e), .02 * abs(w))
    persona('abuela', G['abuela'], P, -8, 'feliz' if t > 1.9 else 'calma', boca=boca('g', 'abuela', t, 'm'), esc=.94, manoD=(.2, -.5, 1.2), manoI=(-.2, -.5, 1.2), pieD=(.13, -.24 * w, .07 * max(0, -w)), pieI=(-.13, .24 * w, .07 * max(0, w)), cabeza=(4, 3 * math.sin(t * 5), 8))
    caja('ban', (.44, .3, .03), (P[0] - .08, P[1] - .54, 1.14), liso('bandeja', '#8D9299', rug=.25, metal=.8), bisel=.01); [galleta((P[0] - .08 + a, P[1] - .54 + b, 1.16), .08, (0, 0, 20 * i), esq=i) for i, (a, b) in enumerate([(-.12, .04), (.02, -.05), (.13, .06)])]
    camara((0, -3.75 + .15 * t / DUR['g'], 1.7), (0, .5, 1.27), 37, .95, (0, .1, 1.3))
def h_c(t):   # 8. la abuela saborea; detrás, papá crece y parpadea
    D = DUR['h']; k = t / D; q = int(t * 6) % 2; m = .15 < t < G_['mastica']; pul = max(0, math.sin(t * (12 + 26 * k))) * k; bo = boca('h', 'abuela', t, ('q1' if q else 'q2') if m else 'm')
    persona('abuela', G['abuela'], (0, -.3, 0), 0, 'cierra' if m or par(t, 2.9) else 'feliz' if t > 2.2 and t < 3.4 else 'calma', boca=bo, manoD=(.14, -.48, mez(1.5, 1.3, sua(t, .2, .6))), manoI=(-.30, -.44, 1.05), cabeza=(3 + 2 * q * m, 4 * math.sin(t * 2.2), 0)); galleta((.08, -.86, mez(1.62, 1.42, sua(t, .2, .6))), .1, (84, 0, 8), 3 if t > .2 else 0)
    j = .012 * k * math.sin(t * 70); persona('papa', G['papa'], (j, .62, .55 + .27 * sua(t, 0, 1.2)), 0, 'brilla', boca='g' if pul > .3 else 'd', esc=1 + .04 * k, hincha=1.25 + .45 * k + .1 * pul, bri=round(.45 * pul, 1), manoD=(.56 + .1 * k, -.36, 1.72), manoI=(-.56 - .1 * k, -.36, 1.72), cabeza=(0, 5 * k * math.sin(t * 41), 0)); punto((0, .0, 2.55), 1.2 + 9 * pul * k, VERDE, .14); humito(t, (0, .6, 2.75), 12, 9, '#B9F7A8', .4, .6, -1)
    camara((0, -2.68 + .28 * k, 1.92), (0, 0, 1.93), 36, .6, (0, -.55, 1.7))
def i_c(t):   # 9. ¡PUM!
    r = random.Random(4); L = []; e = 1 - math.exp(-t * 5)
    for i in range(190):
        a = r.uniform(0, 6.3); b = r.uniform(-.5, 1); d = r.uniform(.3, 2.6) * e; s = r.uniform(.14, .42) * (.35 + e) * (1 - .35 * t); L.append(((math.cos(a) * d * .75, .4 + math.sin(a) * d - 1.1 * e, 1.3 + b * d * .8), s, (r.random(), r.random(), r.random()), r.choice([0, 0, 1, 1, 2, 3])))
    cajas('nube', L, [mat('n1', '#F1F1EE', rug=1), mat('n2', '#C4C5C4', rug=1), mat('n3', '#8D9190', rug=1), mat('n4', '#A9F598', rug=1, emis=VERDE, fuerza=.3)])
    L = []
    for i in range(60): a = r.uniform(0, 6.3); d = r.uniform(.8, 3.4) * e; L.append(((math.cos(a) * d * .7, -.6 - r.random() * e, 1.3 + math.sin(a) * d - 1.2 * t * t), r.uniform(.03, .07), (t * 9 * r.random(), t * 7, 0)))
    cajas('mig', L, [mat('miga', '#BE7F42', rug=.8)]); punto((0, -.4, 1.5), max(0, 260 * (1 - t * 4)), '#DFFFC8', .3); camara((.05 * math.sin(t * 90) * math.exp(-t * 4), -3.7, 1.32 + .06 * math.sin(t * 77) * math.exp(-t * 4)), (0, .5, 1.25), 37)
QM = {n: dict(G[n], hollin=True) for n in ('nino', 'mama', 'papa')}
def panel(nom, x0):
    def c(t):
        z, s, k = salto(t, *G_['hipos'].get('fin_' + nom, [])); ab = max(0, 1 - t * 1.5); ca = par(t, .55, .7, 1.5, 2.3)
        persona('q' + nom, QM[nom], (0, 0, z), 3 * math.sin(t * 1.7 + x0), 'cierra' if ca else 'susto', boca='o' if t < 1.0 else 'l', sq=s, manoD=(.36, -.1, .85), manoI=(-.36, -.1, .85), cabeza=(k, 4 * math.sin(t * 1.3 + x0), 0)); humito(t, (0, 0, 2.2), 14, x0 + 2, '#B9F7A8', .55, 1.3, -1); cerca((0, 0, 1.86), 1.95, .0, 48, None, t=t, D=4, zoom=.05)
    return c
def abu(t):   # la abuela, impecable, da su veredicto… y le llega el hipo
    T = G_['hipos']['fin']; z, s, c = salto(t, *T); h = t > T[0] - .02; on = t > T[0] + .22; q = int(t * 6) % 2; bo = boca('z', 'abuela', t, 'd' if on else 'o' if h else ('q1' if q else 'q2') if t < .8 else 'l')
    persona('abuela', G['abuela'], (0, 0, z), 0, 'brilla' if on else 'susto' if h else 'cierra' if t < .6 or par(t, 1.0, 2.2) else 'calma', boca=bo, sq=s, manoD=(.15, -.48, 1.32), manoI=(-.3, -.44, 1.05), cabeza=(c, 0, 0)); galleta((.09, -.56, 1.46 + z), .1, (84, 0, 8), 4)
    if on: punto((0, -.6, 1.8 + z), 2, VERDE, .12)
    humito(t, (-.5, .8, 1.5), 10, 3, '#CFF5C4', .9, 1.6, -1); humito(t, (.5, .8, 1.3), 10, 8, '#CFF5C4', .9, 1.6, -1); camara((0, -2.5 + .1 * t, 1.72), (0, 0, 1.74), 40, .7, (0, -.3, 1.7))
osc = lambda: pasillo(luz=.8)
PL = [dict(n='a', est=cocina, cua=a_c), dict(n='b', est=cocina, cua=b_c), dict(n='c', est=cocina, cua=c_c), dict(n='d', est=cocina, cua=d_c), dict(n='e', est=cocina, cua=e_c), dict(n='f', est=pasillo, cua=f_c), dict(n='g', est=pasillo, cua=g_c), dict(n='h', est=pasillo, cua=h_c), dict(n='i', est=pasillo, cua=i_c),
      dict(n='z1', est=osc, cua=panel('mama', 1), tam=(356, 760)), dict(n='z2', est=osc, cua=panel('nino', 2), tam=(356, 760)), dict(n='z3', est=osc, cua=panel('papa', 3), tam=(356, 760)), dict(n='z4', est=pasillo, cua=abu, tam=(1080, 1152))]
for p in PL: p['dur'] = DUR[p['n'][0]]
def post(im, P, t):
    im = brillo(im)
    if P['n'] == 'i': f = max(0, 1 - t * 5); im = Image.blend(im, Image.new('RGB', im.size, '#F4FFEC'), f)
    if P['n'] == 'h' and t > DUR['h'] - .1: im = Image.blend(im, Image.new('RGB', im.size, '#F4FFEC'), .55)
    return im
anima(PL, SAL, EL, SPP, ESC, 30, PASO, post)
