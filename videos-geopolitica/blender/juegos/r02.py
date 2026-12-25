"""r02 "POR QUÉ NO HICE LA TAREA" (Roblox, ~15 s). Uso igual que m02.py."""
import sys, json; from roblox import *
SAL = sys.argv[1]; EL = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] != '-' else None; SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 4; ESC = int(sys.argv[4]) if len(sys.argv) > 4 else 62; PASO = int(sys.argv[5]) if len(sys.argv) > 5 else 1
AQ = os.path.dirname(os.path.abspath(__file__)); G_ = json.load(open(f'{AQ}/r02_tiempos.json')); DUR = {p[0]: p[1] for p in G_['planos']}; VO = os.environ.get('VOCES', ''); ENV = {}
def boca(pl, t, d=None):
    for v in G_['voces']:
        if v[0] == pl:
            f = f'{VO}/{v[2]}.wav'
            if v[2] not in ENV: ENV[v[2]] = envolvente(f) if os.path.exists(f) else [.8, .3] * 15
            i = int((t - v[1]) * 30)
            if 0 <= i < len(ENV[v[2]]): x = max(ENV[v[2]][max(0, i - 1):i + 2]); return 'a' if x > .4 else 'o' if x > .1 else (d or 'l')
    return d
MAD = lambda: madera(); BL = lambda: mat('blanco', '#F2F2EF', rug=.45); PAPEL = lambda: mat('papel', '#F7F4EA', rug=.9)
def fuente(n):
    from PIL import ImageFont; from fontTools.ttLib import TTFont; F = f'{TMP}/lilita.ttf'
    if not os.path.exists(F): ft = TTFont(f'{AQ}/../../remotion/public/fonts/lilita400.woff2'); ft.flavor = None; ft.save(F)
    return ImageFont.truetype(F, n)
def logo():
    im = Image.new('RGB', (256, 256), hx('#D8452F')); d = ImageDraw.Draw(im); [d.ellipse(c, fill='#FFFDF5') for c in ([40, 60, 170, 200], [90, 44, 214, 170], [84, 100, 200, 222])]; d.ellipse([92, 92, 166, 166], fill='#FFC530'); d.ellipse([106, 102, 126, 120], fill='#FFE9A8'); return mat('logo', img=imagen('logo', np.asarray(im)), pixel=False, rug=.85)
LEO = lambda: dict(piel='#D9A06C', pelo=['#1C1412', '#2A1D18', '#3A2820'], camisa=tela('buzo', '#D8452F'), pant=tela('jean', '#34466B', (60, 180)), zap=mat('zap', '#F0C23C', rug=.6), capucha=True, logo=logo(), sem=4)
MAMA = lambda: dict(piel='#CF9563', pelo=['#4A2A1A', '#5C3522', '#6E4029'], camisa=tela('blusa', '#5E9C8F'), pant=tela('falda', '#39405E'), zap=mat('zapm', '#7A3B2E', rug=.6), sem=7, largo=.75, delantal=mat('delantal', '#F6E7C8', rug=.9))
def cartel():
    im = Image.new('RGB', (420, 560), hx('#2D2350')); d = ImageDraw.Draw(im); r = random.Random(2); [d.ellipse([x, y, x + 4, y + 4], fill='#FFF6D0') for x, y in ((r.randrange(420), r.randrange(560)) for _ in range(70))]
    d.ellipse([-80, 400, 500, 800], fill='#C96F4A'); d.ellipse([60, 450, 130, 480], fill='#A85636'); d.ellipse([270, 480, 370, 520], fill='#A85636'); d.rounded_rectangle([130, 300, 290, 450], 50, fill='#E9ECF2'); d.rectangle([170, 440, 185, 480], fill='#F0A030'); d.rectangle([235, 440, 250, 480], fill='#F0A030'); d.ellipse([90, 110, 330, 340], fill='#DDE6F2'); d.ellipse([112, 132, 308, 318], fill='#23405E'); d.ellipse([140, 150, 280, 312], fill='#FFFFFF')
    d.polygon([(190, 236), (232, 236), (211, 272)], fill='#F0A030'); [d.ellipse([x, 200, x + 26, 230], fill='#141414') for x in (166, 228)]; d.line([160, 192, 198, 202], fill='#141414', width=7); d.line([262, 192, 222, 202], fill='#141414', width=7); d.polygon([(190, 156), (200, 128), (212, 152), (224, 126), (232, 158)], fill='#D8372E'); return mat('cartel', img=imagen('cartel', np.asarray(im)), pixel=False, rug=.5)
def cuarto(techo=True, car=True):
    objeto('piso', [(-3, -4, 0), (3, -4, 0), (3, 2.2, 0), (-3, 2.2, 0)], [(0, 1, 2, 3)], [(0, 0), (5, 0), (5, 5), (0, 5)], mats=[alfombra()]); Q = mat('pared', '#BCE6F7', rug=.9, esp=.1, bump=90)
    caja('w', (6, .1, 3), (0, 2.25, 1.5), Q); [caja('w', (.1, 6.2, 3), (s * 3.05, -.9, 1.5), Q) for s in (-1, 1)]; caja('z', (6, .04, .14), (0, 2.18, .07), MAD(), bisel=.01)
    if techo: caja('t', (6, 6.2, .1), (0, -.9, 3.0), mat('techo', '#A9A8A4', rug=1))
    if car: plano('car', .78, 1.04, cartel(), Matrix.Translation((-.52, 2.19, 1.98))); caja('cm', (.8, .01, 1.06), (-.52, 2.196, 1.98), PAPEL())
def luces(k=1): area((-1.4, -2.2, 2.85), (.1, .6, .8), 1.4, 230 * k, '#FFF8EE'); area((1.8, 1, 2.9), (0, 1, .5), 1.2, 75 * k, '#FFF8EE'); mundo('#E6F1F8', 1.0 * k)
def silla(p, rz, rx=0):
    M = Matrix.Translation(p) @ Matrix.Rotation(math.radians(rz), 4, 'Z') @ Matrix.Rotation(math.radians(rx), 4, 'X')
    for a, c in [((.5, .5, .06), (0, 0, .5))] + [((.06, .06, .5), (x, y, .25)) for x in (-.2, .2) for y in (-.2, .2)] + [((.06, .06, .62), (x, .22, .82)) for x in (-.2, .2)] + [((.42, .04, .1), (0, .22, z)) for z in (.8, 1.0)]: o = caja('s', a, (0, 0, 0), MAD(), bisel=.012); o.matrix_world = M @ Matrix.Translation(c)
def escritorio(x, y, frente=False):
    m = MAD(); caja('e', (1.5, .7, .07), (x, y, .84), m, bisel=.012); [caja('e', (.09, .09, .82), (x + s * .68, y + t * .28, .41), m, bisel=.012) for s in (-1, 1) for t in (-1, 1)]
    if frente: caja('e', (1.3, .05, .55), (x, y - .27, .56), m, bisel=.01)
    else: caja('e', (.45, .6, .5), (x + .42, y, .56), m, bisel=.01)
    k = -1 if frente else 1
    for i, c in enumerate(('#3E7CB8', '#E2B33C', '#4E9A57')): o = caja('l', (.30, .22, .055), (x + .52, y + .1, .905 + i * .057), mat('l' + c, c, rug=.6), bisel=.008); o.rotation_euler.z = i * .15
    caja('lamp', (.2, .2, .03), (x - .58, y + .14, .89), mat('lam', '#E8E8E4', rug=.3), bisel=.01); caja('lamp', (.03, .03, .36), (x - .58, y + .14, 1.07), mat('lam', '')); giro('pant', [(.15, 0), (.09, .17), (.001, .17)], mat('pantalla', '#FFE7B0', emis='#FFD98A', fuerza=1.0)).location = (x - .58, y + .14, 1.2)
def patineta(M, k=1, g=0):
    t = tela('lija', '#2B2B2E'); m = mat('tab', '#35B6A6', rug=.3, capa=.4); o = caja('pt', (.27 * k, .78 * k, .035 * k), (0, 0, 0), m, bisel=.015 * k); o.matrix_world = M @ Matrix.Translation((0, 0, .13 * k)); o = caja('pl', (.25 * k, .76 * k, .006 * k), (0, 0, 0), t, bisel=.002); o.matrix_world = M @ Matrix.Translation((0, 0, .151 * k))
    for s in (-1, 1): o = caja('pp', (.265 * k, .2 * k, .034 * k), (0, 0, 0), m, bisel=.015 * k); o.matrix_world = M @ Matrix.Translation((0, s * .46 * k, .165 * k)) @ Matrix.Rotation(s * .42, 4, 'X')
    for s in (-1, 1):
        o = caja('eje', (.2 * k, .04 * k, .05 * k), (0, 0, 0), mat('acero', '#AEB4BC', rug=.25, metal=.9), bisel=.01 * k); o.matrix_world = M @ Matrix.Translation((0, s * .25 * k, .085 * k))
        for t2 in (-1, 1): o = giro('ru', [(.001, -.025 * k), (.045 * k, -.025 * k), (.055 * k, -.014 * k), (.055 * k, .014 * k), (.045 * k, .025 * k), (.02 * k, .025 * k), (.001, .018 * k)], mat('rueda', '#FFD23E', rug=.35), 32); o.matrix_world = M @ Matrix.Translation((t2 * .115 * k, s * .25 * k, .055 * k)) @ Matrix.Rotation(math.pi / 2, 4, 'Y')
def lapiz(p, rot, k=1):
    M = Matrix.Translation(p) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4() @ Matrix.Scale(k, 4)
    for pf, m in (([(.001, -.1), (.014, -.1), (.014, .08)], mat('lz1', '#F2B632', rug=.45)), ([(.014, .08), (.003, .115)], mat('lz2', '#E8C79A', rug=.8)), ([(.0045, .11), (.001, .122)], mat('lz3', '#2A2A2A')), ([(.0145, -.1), (.0145, -.115)], mat('lz4', '#B9BDC4', rug=.3, metal=.9)), ([(.014, -.115), (.012, -.135), (.001, -.137)], mat('lz5', '#E8788A', rug=.8))): o = giro('lz', pf, m, 12); o.matrix_world = M
def puf(p, ap=0):
    P = tela('puf', '#4C6FB8', manchas=10); o = giro('puf', [(.001, .0), (.72, .0), (.92, .16), (.95, .34), (.82, .5), (.52, .5), (.3, .4), (.001, .37)], P, 48); o.location = p; o.scale = (1 + .16 * ap, 1 + .16 * ap, 1 - .3 * ap); x = o.modifiers.new('s', 'SUBSURF'); x.render_levels = 1
    q = bpy.data.textures.get('n') or bpy.data.textures.new('n', 'CLOUDS'); q.noise_scale = .42; y = o.modifiers.new('d', 'DISPLACE'); y.texture = q; y.strength = .16
def mando(M, k=1.15):
    M = M @ Matrix.Scale(k, 4); W = mat('mando', '#F5F5F3', rug=.3)
    for a, c in (((.36, .17, .07), (0, 0, 0)), ((.1, .2, .075), (-.15, -.07, -.004)), ((.1, .2, .075), (.15, -.07, -.004))): o = caja('ma', a, (0, 0, 0), W, bisel=.034, seg=4); o.matrix_world = M @ Matrix.Translation(c)
    for c in (-.07, .07): o = giro('st', [(.026, .03), (.026, .05), (.02, .055), (.001, .052)], mat('st', '#2A2A2E', rug=.5), 24); o.matrix_world = M @ Matrix.Translation((c, -.03, 0))
    for (x, y), c in zip(((.13, .055), (.155, .03), (.105, .03), (.13, .005)), ('#F2C230', '#E0453A', '#3E7CD8', '#46B05A')): o = giro('bt', [(.012, .03), (.012, .042), (.001, .043)], mat('bt' + c, c, rug=.3), 16); o.matrix_world = M @ Matrix.Translation((x, y, 0))
    for a in ((.05, .017, .012), (.017, .05, .012)): o = caja('cr', a, (0, 0, 0), mat('st', '')); o.matrix_world = M @ Matrix.Translation((-.13, .03, .037))
def control(p, rz=0, rx=0, k=1, hund=0):
    M = Matrix.Translation(p) @ Euler((math.radians(rx), 0, math.radians(rz))).to_matrix().to_4x4() @ Matrix.Scale(k, 4); o = caja('ct', (.13, .4, .05), (0, 0, 0), mat('ctrl', '#26272B', rug=.4), bisel=.015); o.matrix_world = M
    o = giro('rojo', [(.03, .02), (.03, .042 - .014 * hund), (.024, .048 - .014 * hund), (.001, .05 - .014 * hund)], mat('rojo', '#F0372B', rug=.35, emis='#FF2A1A', fuerza=.2 + 1.2 * 0), 24); o.matrix_world = M @ Matrix.Translation((0, .15, 0))
    for i in range(3):
        for j in range(4): b = caja('bb', (.022, .026, .012), (0, 0, 0), mat('bot', '#D9DBDF', rug=.5), bisel=.004); b.matrix_world = M @ Matrix.Translation(((i - 1) * .034, .07 - j * .055, .028))
def hoja(p, rot, k=1, texto=True):
    if 'tarea' not in IM:
        im = Image.new('RGB', (420, 560), '#FBF8EE'); d = ImageDraw.Draw(im); d.text((210, 80), 'TAREA', font=fuente(104), fill='#D23A2C', anchor='mm'); [d.line([40, y, 380, y], fill='#A9C4E6', width=5) for y in range(170, 530, 44)]; [d.line([50, y - 12, 50 + w, y - 12], fill='#444', width=6) for y, w in ((214, 150),)]
        imagen('tarea', np.asarray(im))
    M = Matrix.Translation(p) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4() @ Matrix.Scale(k, 4); n = 8; v = []; f = []; uv = []
    for i in range(n + 1): v += [(x, .05 * math.sin(i / n * 3.1) * .8, (i / n - .5) * .4) for x in (-.15, .15)]
    for i in range(n): f.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)); uv += [(0, i / n), (1, i / n), (1, (i + 1) / n), (0, (i + 1) / n)]
    o = objeto('hj', v, f, uv, mats=[mat('tarea', img=IM['tarea'], pixel=False, rug=.9)]); o.matrix_world = M
def sacude(t, t0, a=.03): x = t - t0; return (a * math.sin(x * 70) * math.exp(-x * 9), a * math.sin(x * 83 + 1) * math.exp(-x * 9)) if x > 0 else (0, 0)
# ---------- planos ----------
def e_a(): cuarto(); escritorio(0, .3, True); luces(); caja('hb', (.24, .32, .012), (.0, .16, .885), PAPEL())
def c_a(t):   # 1. "¡Hoy sí hago la tarea!" y el lápiz se le escapa
    k = sua(t, 0, .25); f = t - 1.12; s = 1 + .02 * math.sin(t * 9); lm = (.95, -1.5, 3.9 + .25 * math.sin(t * 16) * (f < 0)) if f < .1 else mez((.95, -1.5, 3.9), (.9, -1.5, 2.6), sua(t, 1.25, 1.5))
    avatar(LEO(), (0, .72, .0), (0, 0, 0), e='susto' if f > .12 else 'decidido', boca=boca('a', t, 'g' if f > .12 else 'm'), cadera=-.6, sq=s, tronco=(6, 0, 3 * math.sin(t * 5)), manoD=lm, manoI=(-.75, -1.25, 2.8), cabeza=(6 if f > .12 else -2 + 5 * math.sin(t * 14) * (f < 0), 0, 0))
    B = Vector((.37, .17, 1.52)); lapiz(tuple(B + Vector((0, 0, .09 * math.sin(t * 16))) if f < 0 else (B.x - .35 * f, B.y - 1.6 * f, B.z + 1.6 * f - 4.5 * f * f)), (20 + 900 * max(0, f), 20, 0), 1.6)
    hoja((-.02, .14, .905), (-90, 0, 4)); z = .07 * t; camara((0, -2.05 + z, 1.42), (0, .5, 1.22), 34, 6, (0, .4, 1.3))
def e_b(): cuarto(); luces(); escritorio(-1.5, 1.7)
def c_b(t):   # 2. detalle: el lápiz rebota y un pie pisa la patineta
    T = .45; x = max(0, t - T); d = 5.5 * x * x + .5 * x; M = Matrix.Translation((d * .9, -.1, 0)) @ Matrix.Rotation(math.radians(90), 4, 'Z'); patineta(M @ Matrix.Rotation(.10 * math.exp(-x * 8) * math.sin(x * 40), 4, 'X'))
    b = abs(math.cos(t * 9)) * math.exp(-t * 4); lapiz((-.28 + .28 * min(t, .6), -.52, .022 + .3 * b), (90 + 300 * b, 0, 60 + 200 * min(t, .6)), 1.5)
    p = 1 - reb(t, .08, T); pz = .155 + .55 * p; pz = pz / .36 + .3; avatar(LEO(), (-.18 + d * .9 - .1 * p, .06, .0), (0, 0, 62), e='susto', cadera=.42, pieI=(-.5, -.9 + 0 * x, pz), pieD=(.5, .8, .9 + 2 * x), tronco=(0, 0, 0))
    q = sacude(t, T, .02); camara((-.05 + q[0], -1.55, .42 + q[1]), (.02, 0, .27), 36, 5, (0, -.2, .15))
def e_c(): cuarto(); luces(); escritorio(-.95, 1.7); silla((-.78, .78, 0), 200)
def c_c(t):   # 3. se desliza, resbala y sale volando
    T = .62; x = max(0, t - T); y0 = mez(1.0, .55, sua(t, 0, T)); w = math.sin(t * 21); br = lambda a, s: (s * (1.95 + .25 * math.sin(a)), -1.35 + .5 * math.cos(a), 3.1 + .75 * math.sin(a + 1))
    sy = y0 if x == 0 else .55 - 3.0 * x - 1.5 * x * x; patineta(Matrix.Translation((.05 - .12 * x, sy, .25 * math.sin(min(math.pi, x * 7)) * .5)) @ Matrix.Rotation(math.radians(8 + 70 * min(1, x * 1.6)), 4, 'Z') @ Matrix.Rotation(-.5 * math.sin(min(math.pi, x * 6)), 4, 'X'))
    z = .165 + (1.75 * x - 1.55 * x * x if x else 0); avatar(LEO(), (.05 + .1 * x, y0 + .35 * x, z), (-46 * sua(x, 0, .8), 9 * w * (x == 0) - 8 * sua(x, 0, .3), -8), e='susto', boca=boca('c', t, 'g'), manoD=br(t * 19, 1), manoI=br(t * 19 + 2.4, -1), pieD=(.7, -1.1 * sua(x, 0, .25) - .1, .28 + 1.0 * sua(x, 0, .25)), pieI=(-.6, -.6 * sua(x, 0, .4) + .1, .28 + .45 * sua(x, 0, .4)), tronco=(10 * w * (x == 0), 0, 0), cabeza=(4 * w, 0, 5 * w))
    r = random.Random(5)
    if x: [hoja((r.choice((-1, 1)) * r.uniform(.3, .95) + .2 * math.sin(x * 5 + i), r.uniform(.6, 1.6), .9 + r.uniform(1.2, 2.4) * x - 1.5 * x * x), (200 * x + i * 50, 40 * i, 90 * x * i), .8) for i in range(5)]
    q = sacude(t, T, .025); camara((-.02 + q[0], -3.0, .82 + q[1]), (.05, .5, 1.08), 35, 7, (.1, .5, 1))
def e_p(): cuarto(False, False); area((-1.2, 1.4, 2.9), (0, 0, .4), 1.2, 125, '#FFF6EA'); area((1.4, -2, 2.6), (0, -.4, .4), 1.2, 60, '#FFF6EA'); mundo('#DDEBF5', .8); r = random.Random(9); [hoja((r.choice((-1, 1)) * r.uniform(.78, .98), r.uniform(-1.2, .8), .02), (-90, 0, r.uniform(0, 360)), .8) for i in range(5)]
def picado(z=0, y=0): camara((0 + z, -.95 + y, 3.42), (0, .02, .5), 33, 8, (0, 0, 1))
def tirado(z, ap, **k): puf((0, -.42, .02), ap); return avatar(LEO(), (0, -1.12, .5 + z), (-68, 0, 0), pieD=(.85, -.7, .35), pieI=(-.85, -.7, .35), **k)
def c_d(t):   # 4. cae en el puf, mareado
    T = .36; f = max(0, 1 - (t / T) ** 2) if t < T else 0; x = max(0, t - T); ap = math.exp(-x * 5) * math.cos(x * 15) if x else 0; k = 1 - f; br = .5 * math.exp(-x * 4) + f
    tirado(.85 * f + .10 * -ap, max(0, ap), e='susto' if x < .08 else 'espiral', manoD=(1.9 + .2 * br, -.6 - br, 2.4 + 1.2 * br), manoI=(-1.9 - .2 * br, -.6 - br, 2.4 + 1.2 * br), cabeza=(24 + 8 * ap, 0, 9 * math.sin(x * 9) * (x > .1))); q = sacude(t, T); picado(*q)
def estante(x, y, ch=0):
    m = MAD(); [caja('rep', (1.3, .42, .06), (x, y, z), m, bisel=.01) for z in (.06, .8, 1.5, 2.2)]; [caja('rep', (.07, .42, 2.24), (x + s * .64, y, 1.13), m, bisel=.01) for s in (-1, 1)]; caja('rep', (1.3, .03, 2.2), (x, y + .19, 1.13), m)
def e_e(): cuarto(car=False); luces(); estante(.35, 1.9); plano('car', .7, .93, cartel(), Matrix.Translation((-1.0, 2.19, 1.7)))
COL = ['#C9473A', '#3E7CB8', '#E2B33C', '#4E9A57', '#8A5AA8', '#E07F3A']
def bola(p, a, inc=0, k=1):
    if 'globo' not in IM:
        n = 1024; r = np.random.default_rng(12); g = sum(np.asarray(Image.fromarray(r.integers(0, 255, (s, 2 * s), dtype=np.uint8)).resize((n, n // 2), Image.LANCZOS), float) / 255 * w for s, w in ((4, .42), (9, .3), (22, .2), (64, .1))); q = np.where((g > .55)[..., None], np.array(hx('#5FA84F')), np.array(hx('#2F86C9'))).astype(float); q[(g > .53) & (g <= .55)] = hx('#E9DDAE'); q[g > .66] = hx('#C9A45A'); q[::64] = q[::64] * .8 + 40; q[:, ::85] = q[:, ::85] * .8 + 40; q[:26] = q[-26:] = 240; imagen('globo', np.clip(q, 0, 255).astype(np.uint8))
    B = Matrix.Translation(p) @ Matrix.Rotation(inc, 4, 'Y') @ Matrix.Scale(k, 4); C = B @ Matrix.Translation((0, 0, .6)); n, m_ = 48, 24; v = [(.36 * math.sin(math.pi * j / m_) * math.cos(2 * math.pi * i / n), .36 * math.sin(math.pi * j / m_) * math.sin(2 * math.pi * i / n), -.36 * math.cos(math.pi * j / m_)) for j in range(m_ + 1) for i in range(n + 1)]; f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m_) for i in range(n)]; uv = [c for j in range(m_) for i in range(n) for c in ((i / n, j / m_), ((i + 1) / n, j / m_), ((i + 1) / n, (j + 1) / m_), (i / n, (j + 1) / m_))]
    o = objeto('gl', v, f, uv, mats=[mat('globo', img=IM['globo'], pixel=False, rug=.25, capa=.5)]); o.matrix_world = C @ Matrix.Rotation(.35, 4, 'Y') @ Matrix.Rotation(a, 4, 'Z'); [setattr(q, 'use_smooth', True) for q in o.data.polygons]
    A = mat('laton', '#D9A441', rug=.22, metal=1); v = [((.42 + .018 * math.cos(b)) * math.cos(c), .018 * math.sin(b), (.42 + .018 * math.cos(b)) * math.sin(c)) for c in np.linspace(0, 2 * math.pi, 65).tolist() for b in np.linspace(0, 2 * math.pi, 9)[:-1].tolist()]; f = [(i * 8 + j, i * 8 + (j + 1) % 8, (i + 1) * 8 + (j + 1) % 8, (i + 1) * 8 + j) for i in range(64) for j in range(8)]; o = objeto('ar', v, f, mats=[A]); o.matrix_world = C; [setattr(q, 'use_smooth', True) for q in o.data.polygons]; o = giro('pie', [(.001, 0), (.2, 0), (.2, .03), (.05, .06), (.028, .1), (.028, .18), (.001, .18)], A); o.matrix_world = B
def libros(x, y, z, n, k=0, c0=0, falta=()):
    r = random.Random(c0); u = x
    for i in range(n):
        h = r.uniform(.36, .5); 
        if i not in falta: o = caja('li', (.075, .28, h), (u, y, z + h / 2), mat('li' + COL[(i + c0) % 6], COL[(i + c0) % 6], rug=.6), bisel=.008); o.rotation_euler.y = k * math.sin(i * 1.7 + 1) * .3; e = caja('lf', (.077, .01, h * .12), (u, y - .137, z + h * .75), mat('dor', '#EBD9A0', rug=.4)); e.rotation_euler.y = o.rotation_euler.y
        u += .084
def c_e(t):   # 5. la patineta sigue sola y se estrella contra el estante
    T = .42; x = max(0, t - T); g = min(t, T) / T; px = mez(-1.5, -.16, g) - .35 * min(x, .4) if x else mez(-1.5, -.16, g); patineta(Matrix.Translation((px, 1.38, .12 * math.sin(min(math.pi, x * 8)) if x else 0)) @ Matrix.Rotation(math.radians(-76 + 30 * min(1, x * 3)), 4, 'Z') @ Matrix.Rotation(.5 * math.sin(min(math.pi, x * 8)), 4, 'X'), 1.1)
    k = math.exp(-x * 4) * math.sin(x * 34) if x else 0; libros(-.12, 1.88, 1.53, 9, k, 1); libros(.1, 1.88, .09, 8, k * .5, 3); f = max(0, x - .12); caja('lx', (.32, .24, .08), (-.02, 1.82 - .3 * f, 2.27 - 5 * f * f), mat('liX', '#C9473A', rug=.6), bisel=.008).rotation_euler = (3 * f, .15 * k, .2); bola((.2, 1.8, .83), .3 + k * .3, .05 * k, .62); control((.7, 1.76, .855), -20, k=.8)
    r = random.Random(3); x and cajas('ast', [((-.2 + r.gauss(0, .1) - r.uniform(-.3, .9) * x, 1.45 - r.uniform(0, 1) * x, .15 + r.uniform(.4, 1.6) * x - 2.5 * x * x), .035, (x * 9, i, 0)) for i in range(16)], mat('ast', '#C98A52', rug=.8)); q = sacude(t, T, .05); camara((.2 + q[0], -1.55, 1.12 + q[1]), (.25, 1.8, 1.12), 33, 8, (.1, 1.7, 1))
def e_f(): cuarto(car=False); m = MAD(); [caja('rep', a, c, m, bisel=.01) for a, c in (((2.4, .6, .07), (.3, 1.75, .8)), ((2.4, .5, .06), (.9, 1.95, 1.95)), ((.07, .5, 1.9), (-.62, 1.95, 1.7)), ((2.4, .04, 1.9), (.6, 2.17, 1.7)))]; area((-1.6, -.9, 2.8), (0, 1.4, 1.3), 1.0, 135, '#FFF8EE'); mundo('#E6F1F8', 1.0); libros(.28, 1.95, 1.98, 6, 0, 2)
def c_f(t):   # 6. el libro golpea la bola, que gira y empuja el control
    T = .28; x = max(0, t - T); a = .6 + 34 * (1 - math.exp(-x * 1.1)); inc = .16 * math.exp(-x * 3) * math.sin(x * 19) + .1 * sua(t, .75, .95) * (1 - sua(t, .95, 1.15)); dx = .20 * sua(t, .75, 1.0); bola((-.02 + dx, 1.38, .835), a, inc)
    p = (-.05 - .5 * x, 1.2 - .5 * x, 1.90 + (1 - (t / T) ** 2) * .9 - .08 if t < T else 1.82 + .8 * x - 5 * x * x); o = caja('lx', (.34, .26, .08), p, mat('liX', '#C9473A', rug=.6), bisel=.008); o.rotation_euler = (4 * t, 6 * x, 1); y = max(0, t - .86); control((.43 + .9 * y, 1.3, .86 - 4.5 * max(0, y - .12) ** 2), -28, -200 * max(0, y - .12))
    q = sacude(t, T, .025); camara((.0 + q[0], -.42, 1.28 + q[1]), (.05, 1.4, 1.31), 32, 6, (0, 1.05, 1.4))
def e_g(): cuarto(car=False); luces(); estante(1.3, 1.9)
def c_g(t):   # 7. el control cae sobre el botón rojo
    T = .3; f = max(0, 1 - (t / T) ** 2) if t < T else 0; x = max(0, t - T); b = .13 * abs(math.sin(x * 11)) * math.exp(-x * 5) if x else 0; control((0, .0, .05 + 1.2 * f + b), -14 + 8 * b, 160 * f + 60 * b, 1.5, 1 if x < .3 else 0)
    if x: k = math.exp(-x * 2.2); punto((-.05, .2, .22), 5 * k * (.6 + .4 * math.sin(x * 40)), '#FF3A28', .05)
    q = sacude(t, T, .015); camara((q[0], -1.02, .72 + q[1]), (0, .03, .1), 40, 5, (0, .1, .1))
def tele(on, t):
    m = MAD(); K = mat('tvn', '#17181B', rug=.25)
    if not on: return caja('sc', (1.12, .01, .66), (0, 1.735, 1.12), mat('off', '#0B0C10', rug=.12), bisel=0)
    k = f'tv{int(t * 8) % 2}'
    if k not in IM:
        im = Image.new('RGB', (672, 396), hx('#2A55D8')); d = ImageDraw.Draw(im); [d.rectangle([x, y, x + 33, y + 33], fill='#3462E8') for x in range(0, 672, 66) for y in range(0, 396, 66)]; [d.ellipse(c, fill='#FFFFFF') for c in ([60, 50, 180, 110], [110, 34, 200, 100], [470, 70, 600, 120], [510, 54, 580, 110])]; d.rectangle([0, 340, 672, 396], fill='#54C04A'); d.rectangle([0, 340, 672, 352], fill='#7BE06C')
        d.text((336, 150), 'SÚPER HUEVO', font=fuente(92), fill='#FFD23E', stroke_width=8, stroke_fill='#1B1B3A', anchor='mm'); (k == 'tv0') and d.text((336, 262), '¡JUGAR!', font=fuente(70), fill='white', stroke_width=7, stroke_fill='#1B1B3A', anchor='mm'); [d.ellipse(c, fill='#FFFDF5') for c in ([80, 280, 160, 346], [110, 270, 180, 344])]; d.ellipse([112, 290, 148, 326], fill='#FFC530'); imagen(k, np.asarray(im))
    plano('sc', 1.12, .66, mat('mt' + k, img=IM[k], pixel=False, rug=.3, emis='img', fuerza=.85), Matrix.Translation((0, 1.73, 1.12))); area((0, 1.6, 1.1), (0, 0, .9), .9, 26, '#7FA8FF')
def e_h():
    cuarto(car=False); luces(.72); m = MAD(); caja('mu', (1.7, .5, .07), (0, 1.85, .62), m, bisel=.012); caja('mu', (1.6, .45, .5), (0, 1.88, .33), m, bisel=.012); [caja('cj', (.72, .02, .36), (s * .39, 1.64, .34), mat('mad2', '#7B4C2E', rug=.5), bisel=.01) for s in (-1, 1)]; K = mat('tvn', '#17181B', rug=.25); caja('tv', (1.24, .07, .78), (0, 1.79, 1.12), K, bisel=.015); caja('tp', (.3, .2, .08), (0, 1.8, .69), K, bisel=.01); [caja('alt', (.18, .2, .5), (s * .75, 1.8, .9), K, bisel=.015) for s in (-1, 1)]
def c_h(t):   # 8. la tele se prende; el mando vibra y salta
    T = .2; on = t > T; tele(on, t); y = max(0, t - .62); v = .008 * math.sin(t * 130) * (on and y == 0); mando(Matrix.Translation((v, 1.62 - 2.6 * y, .70 + abs(v) + 2.6 * y - 3.2 * y * y)) @ Matrix.Rotation(1.0 * sua(y, 0, .15) + 2 * y, 4, 'X'), 1.1); camara((0, -.55 + .1 * t, 1.12), (0, 1.75, 1.0), 34, 6, (0, 1.7, 1))
def c_i(t):   # 9. el mando le cae en las manos
    T = .38; f = max(0, 1 - (t / T) ** 2) if t < T else 0; x = max(0, t - T); r = math.exp(-x * 7) * math.sin(x * 22) if x else 0; g = sua(t, .1, T); mano = lambda s: mez((s * 1.9, -.6, 2.4), (s * .62, -1.35, 2.75 - .12 * r), g)
    tirado(-.02 * r, max(0, r) * .3, e='espiral' if x < .1 else 'feliz', boca=None if x < .1 else boca('i', t, 'a'), manoD=mano(1), manoI=mano(-1), cabeza=(24, 0, 6 * math.sin(t * 9) * (x < .1)), dedos=1.2)
    mando(Matrix.Translation((0, -.47, 1.28 + 1.6 * f - .04 * r)) @ Matrix.Rotation(math.radians(14) + 7 * f, 4, 'X') @ Matrix.Rotation(.1 * math.sin(x * 26) * (x > .5), 4, 'Z')); x > .1 and area((0, -2.6, 1.2), (0, -.4, .7), 1.4, 60 * (.8 + .2 * math.sin(t * 23)), '#6FA8FF'); q = sacude(t, T, .012); picado(q[0], q[1] + .12 * x)
def e_j():
    cuarto(car=False); luces(); escritorio(-1.55, 1.7); g = mat('cesto', '#59657A', rug=.4, metal=.3); o = giro('cs', [(.24, .01), (.31, .56), (.325, .56), (.325, .58), (.295, .58), (.225, .03), (.001, .03)], g, 40); o.location = (0, .55, 0); [setattr(caja('bol', (.13, .12, .11), (x, y + .55, z), PAPEL(), bisel=.035), 'rotation_euler', (x * 9, y * 7, z)) for x, y, z in ((-.09, .02, .42), (.1, -.05, .4), (.02, .1, .44))]
def c_j(t):   # 10. la tarea planea… directo a la basura
    k = min(1, t / .95); s = math.sin(k * 8.5) * (1 - k) ** .7; z = mez(1.75, .52, k ** 1.15); hoja((.42 * s, .5, z), (-62 + 45 * k - 30 * abs(s), 34 * s, 16 * s), 1.0 - .12 * sua(t, .85, 1.0)); x = max(0, t - .95); q = sacude(t, .95, .006); camara((q[0], -1.75, 1.2), (0, .5, mez(1.12, .92, sua(t, .2, .9)) + q[1]), 36, 6, (0, .5, .8))
def e_k():
    objeto('piso', [(-3, -4, 0), (3, -4, 0), (3, 4, 0), (-3, 4, 0)], [(0, 1, 2, 3)], [(0, 0), (5, 0), (5, 6), (0, 6)], mats=[alfombra()]); Q = mat('pared', '#BCE6F7', rug=.9, esp=.1, bump=90); [caja('w', (2.3, .1, 3), (s * 1.75, 1, 1.5), Q) for s in (-1, 1)]; caja('w', (1.2, .1, .7), (0, 1, 2.75), Q); m = MAD(); [caja('mj', (.1, .16, 2.45), (s * .62, .96, 1.22), m, bisel=.012) for s in (-1, 1)]; caja('mj', (1.34, .16, .1), (0, .96, 2.44), m, bisel=.012); caja('t', (6, 6.2, .1), (0, -.9, 3.0), mat('techo', '#A9A8A4', rug=1)); caja('fp', (4, .1, 3), (0, 3, 1.5), mat('fondo', '#F3DDB6', rug=1)); area((0, 2.6, 2.8), (0, 1.6, .8), .8, 90, '#FFE2AE'); luces(.72)
def c_k(t):   # 11. se abre la puerta: mamá
    a = reb(t, 0, .28); m = mat('hojap', '#8A5636', rug=.5); o = caja('hp', (1.12, .05, 2.36), (0, 0, 0), m, bisel=.012); o.data.transform(Matrix.Translation((.56, 0, 1.18))); o.matrix_world = Matrix.Translation((-.56, 1.02, 0)) @ Matrix.Rotation(1.75 * a, 4, 'Z')
    p = .1 * math.sin(max(0, t - .3) * 13) * (t > .3); av = sua(t, .1, .45); avatar(MAMA(), (0, mez(1.7, 1.02, av), .03 * abs(math.sin(t * 16)) * (1 - av)), (0, 0, 0), esc=.4, e='enojo', boca=boca('k', t, 't'), manoD=(1.12, -.35, 2.2), manoI=(-1.12, -.35, 2.2), pieD=(.55, -.25 - .3 * max(0, p) * 0, .28), cabeza=(-3 + 14 * p, 7 * p * 3, 0), tronco=(3, 0, 0)); camara((0, -1.75 + .16 * t, 1.62), (0, 1.0, 1.52), 38, 6, (0, .8, 1.6))
def e_l(): cuarto(car=False); luces(.85)
def c_l(t):   # 12. "Yo no fui"
    puf((0, .75, .02), .12); s = 1 + .012 * math.sin(t * 8); v = .02 * math.sin(t * 60) * (t < .35); av = boca('l', t, 'onda'); fin = max(0, t - 1.25); avatar(LEO(), (v, .42, .22), (-14, 0, 0), e='susto' if t < .3 else 'nervios', boca='g' if t < .3 else av, sq=s, cadera=-.75, manoD=(.62, -1.75, 1.95), manoI=(-.62, -1.75, 1.95), pieD=(.95, -1.9, .1), pieI=(-.95, -1.9, .1), cabeza=(12, 0, 4 * math.sin(t * 5)), dedos=1.2); mando(Matrix.Translation((v, -.22, .92 - .5 * 0)) @ Matrix.Rotation(math.radians(38), 4, 'X'), 1.1)
    area((0, -2.6, 1.2), (0, .2, .9), 1.2, 30 * (.8 + .2 * math.sin(t * 23)), '#7FB0FF'); camara((0, -1.95 + .22 * t, 1.36), (0, .5, 1.12), 36, 6, (0, .2, 1.2))
PL = [dict(n=n, est=e, cua=c) for n, e, c in (('a', e_a, c_a), ('b', e_b, c_b), ('c', e_c, c_c), ('d', e_p, c_d), ('e', e_e, c_e), ('f', e_f, c_f), ('g', e_g, c_g), ('h', e_h, c_h), ('i', e_p, c_i), ('j', e_j, c_j), ('k', e_k, c_k), ('l', e_l, c_l))]
for p in PL: p['dur'] = DUR[p['n']]
def post(im, P, t):
    w, h = im.size; ImageDraw.Draw(im).text((w / 2, h * .108), 'POR QUÉ NO HICE LA TAREA', font=fuente(int(w * .072)), fill='white', stroke_width=max(2, int(w * .0085)), stroke_fill='black', anchor='mm'); return im
anima(PL, SAL, EL, SPP, ESC, 30, PASO, post)
