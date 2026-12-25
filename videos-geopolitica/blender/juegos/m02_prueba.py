"""m02 "Las galletas de la abuela": 3 fotogramas de prueba. Uso: python m02_prueba.py N salida.png [spp] [esc%]"""
import sys, time; from minecraft import *
N, OUT = int(sys.argv[1]), sys.argv[2]; SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 48; ESC = int(sys.argv[4]) if len(sys.argv) > 4 else 50
nueva(spp=SPP, esc=ESC); VERDE = '#6DFF4A'
liso = lambda n, c, **k: mat(n, c, **{'rug': .7, 'esp': .3, **k})
def piso(x0, x1, y0, y1):
    """Tablones de madera clara, como un suelo real."""
    r = np.random.default_rng(4); H, W = 1024, 512; a = np.zeros((H, W, 3)); 
    for i in range(8):
        y = int(r.integers(0, 300))
        while y > -400:
            y -= 400
        for j in range(5):
            c = np.array(hx('#CDB9A3')) + r.integers(-9, 9); s = y + j * 400; s0, s1 = max(0, s), min(H, s + 400)
            if s1 > s0: a[s0:s1, i * 64:i * 64 + 64] = c + np.cumsum(r.normal(0, 1.1, (1, 64)), 1)[..., None] + r.normal(0, 1.6, (1, 64, 1)); a[s0:s0 + 2, i * 64:i * 64 + 64] -= 28
        a[:, i * 64:i * 64 + 2] -= 24
    o = objeto('piso', [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)], [(0, 1, 2, 3)], [(0, 0), ((x1 - x0) / 1.4, 0), ((x1 - x0) / 1.4, (y1 - y0) / 2.8), (0, (y1 - y0) / 2.8)], mats=[mat('piso', img=imagen('piso', np.clip(a, 0, 255).astype(np.uint8)), pixel=False, rug=.42, esp=.4)])
def pasillo(w=1.55, L=8, h=3.3):
    P = liso('pared', '#E9E8E8', bump=60); B = liso('marco', '#F4F2EE', rug=.45); piso(-w, w, -5, L)
    for s in (-1, 1):
        caja('p', (.1, L + 5, h), (s * (w + .05), (L - 5) / 2, h / 2), P); caja('z', (.03, L + 5, .16), (s * (w - .015), (L - 5) / 2, .08), B, bisel=.008)
        for y in (.7, 4.2):
            caja('v', (.02, 1.0, 2.35), (s * (w - .005), y, 1.18), liso('puerta', '#CFCAC3')); [caja('m', (.07, .12, 2.5), (s * (w - .03), y + k * .56, 1.25), B, bisel=.01) for k in (-1, 1)]; caja('m', (.07, 1.24, .13), (s * (w - .03), y, 2.45), B, bisel=.01)
    caja('fondo', (2 * w, .1, h), (0, L, h / 2), P); caja('techo', (2 * w, L + 5, .1), (0, (L - 5) / 2, h + .05), liso('techo', '#E9E6E1'))
    area((0, -3.6, 3.1), (0, .6, 1), 2.4, 125, '#FFFBF5'); area((0, 3.2, 3.25), (0, 3.2, 0), 1.6, 48, '#FFFBF5'); area((0, 6.3, 3.25), (0, 6.3, 0), 1.6, 28, '#FFFBF5'); mundo('#E6EDF7', .42)
def galleta(p, r=.13, rot=(0, 0, 0), mordida=False):
    """Galleta de píxeles: redonda a la manera del juego, con chispas verdes que brillan."""
    L = []; a = random.Random(int(p[0] * 997 + p[1] * 331) + 5)
    for x in range(-4, 4):
        for y in range(-4, 4):
            q = (x + .5) ** 2 + (y + .5) ** 2
            if q > 15.5 or (mordida and x > 0 and y < -1): continue
            for z in (0, 1):
                if z == 1 and q > 11: continue
                L.append(((x, y, z), a.choice(['#C98A4B', '#BE7F42', '#D39858']) if q < 11 else '#A56A34'))
            if q < 9 and a.random() < .3: L.append(((x, y, 2), 'chispa'))
    ch = [c for c in L if c[1] == 'chispa']; L = [c for c in L if c[1] != 'chispa']; M = Matrix.Translation(p) @ Euler([math.radians(k) for k in rot]).to_matrix().to_4x4()
    mat('v' + VERDE, VERDE, rug=.5, emis=VERDE, fuerza=1.1); voxeles('g', L, M, r / 4); voxeles('gc', [(c, VERDE) for c, _ in ch], M, r / 4) if ch else 0
def frasco(p, rot):
    M = Matrix.Translation(p) @ Euler([math.radians(k) for k in rot]).to_matrix().to_4x4(); v = mat('vidrio', '#EAF6F2', rug=.04, esp=.6); v.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = 1
    for a, c, m in (((.3, .3, .36), (0, 0, .18), v), ((.25, .25, .2), (0, 0, .13), mat('polvo', VERDE, emis=VERDE, fuerza=.45)), ((.24, .24, .05), (0, 0, .385), liso('boca', '#B98A58'))): o = caja('fr', a, (0, 0, 0), m, bisel=.012); o.matrix_world = M @ Matrix.Translation(c)
if N == 1:   # cocina: mamá vuelca sin querer el polvo que brilla; el niño ya mastica
    P = liso('pared', '#DAD8D4'); B = liso('mueble', '#F3F1ED', rug=.4); caja('fondo', (7, .1, 4), (0, 4.2, 2), P); piso(-3.5, 3.5, -3, 4.2); caja('techo', (7, 8, .1), (0, .5, 3.4), liso('techo', '#E9E6E1'))
    for x in (-.35, .45, 1.25, 2.05): caja('alto', (.76, .4, 1.1), (x, 3.95, 2.55), B, bisel=.02); caja('pan', (.52, .02, .84), (x, 3.74, 2.55), liso('pan', '#E4E1DB'), bisel=.01); caja('bajo', (.76, .65, .92), (x, 3.8, .46), B, bisel=.02)
    caja('enc', (3.4, .72, .07), (.9, 3.78, .96), liso('marmol', '#C9C4BC', rug=.25), bisel=.01); caja('salp', (3.4, .02, .75), (.9, 4.14, 1.4), mbloque('ladrillo'), rep=True)
    caja('vent', (1.1, .03, 1.2), (-1.5, 4.13, 2.0), mat('cielo', '#A9CBEA', emis='#A9CBEA', fuerza=1.4)); [caja('vm', a, c, B, bisel=.01) for a, c in (((.08, .08, 1.3), (-2.06, 4.1, 2)), ((.08, .08, 1.3), (-.94, 4.1, 2)), ((1.2, .08, .08), (-1.5, 4.1, 2.62)), ((1.2, .08, .08), (-1.5, 4.1, 1.38)), ((.05, .06, 1.2), (-1.5, 4.1, 2)))]
    caja('mesa', (3.4, 1.1, .12), (0, -.75, .98), liso('meson', '#D9D4CC', rug=.3), bisel=.015); caja('mb', (3.2, .8, .92), (0, -.65, .46), B)
    r = np.random.default_rng(2); t = np.clip(np.array(hx('#D2A56B')) + np.cumsum(r.normal(0, 2.2, (64, 1)), 0)[..., None] + r.normal(0, 3, (64, 256, 1)) , 0, 255); t[::16] -= 30; caja('tabla', (1.55, .8, .07), (.12, -.83, 1.075), mat('tabla', img=imagen('tabla', np.clip(t, 0, 255).astype(np.uint8)), pixel=False, rug=.5), bisel=.02)
    a = random.Random(3)
    for i, (x, y) in enumerate([(-.46, -1.05), (-.2, -.9), (-.16, -1.12), (.14, -1.1), (.44, -1.08), (-.5, -.76), (.74, -.9)]): galleta((x, y, 1.115), .1, (0, 0, a.uniform(0, 90)))
    frasco((.0, -.78, 1.36), (0, 112, 8)); r = random.Random(8); mat('v' + VERDE, VERDE, rug=.5, emis=VERDE, fuerza=1.1)
    for i in range(230):   # chorro y montón de polvo
        k = r.random(); s = r.uniform(.012, .026)
        if i < 90: q = (.3 + .05 * math.sqrt(k) + r.gauss(0, .015), -.72 + r.gauss(0, .02), 1.3 - k * .18)
        else: d = abs(r.gauss(0, .1)); w = r.uniform(0, 6.3); q = (.38 + d * math.cos(w), -.74 + d * math.sin(w), 1.12 + max(0, .07 - d * .5) * r.random())
        o = caja('gr', (s,) * 3, q, mat('v' + VERDE)); o.rotation_euler = (r.random() * 3, r.random() * 3, 0)
    punto((.38, -.8, 1.35), 1.6, VERDE, .1)
    persona('mama', G['mama'], (.42, .12, 0), -22, 'mira', manoD=(.42, -.62, 1.22), manoI=(-.1, -.86, 1.3), tronco=(9, 0, 0), cabeza=(10, 0, -8)); persona('nino', G['nino'], (-.62, -.02, .18), 14, 'susto', .64, manoD=(.14, -.42, 1.42), manoI=(-.42, -.4, 1.36), cabeza=(-4, 6, 10)); galleta((-.42, -.33, 1.14), .1, (80, 0, 14), True)
    area((-1.6, -2.6, 3.1), (0, 0, 1.2), 1.8, 120, '#FFF8EF'); area((1.8, 2.2, 3.2), (.5, 3, 1), 1.5, 75, '#FFF8EF'); mundo('#DCE6F2', .4); camara((.02, -3.45, 1.98), (.07, 0, 1.5), 41, 2.4 / 3, (.1, -.3, 1.5))
if N == 2:   # pasillo: a todos les da hipo a la vez y se inflan
    pasillo(); M = lambda s=1: dict(manoD=(.24, -.40, 1.62 * s), manoI=(-.24, -.40, 1.62 * s))
    persona('mama', G['mama'], (-.62, .4, 0), 10, 'grito', bri=0, hincha=1.18, tronco=(-6, 0, 0), manoD=(.25, -.4, 1.5), manoI=(-.25, -.4, 1.5)); persona('papa', G['papa'], (0, 1.9, 0), 0, 'grito', hincha=1.25, tronco=(-5, 0, 0), manoD=(.5, -.35, 1.95), manoI=(-.5, -.35, 1.95)); persona('nino', G['nino'], (.0, -.55, .0), 0, 'brilla', .62, hincha=1.3, manoD=(.2, -.36, 1.1), manoI=(-.2, -.36, 1.1), pieD=(.2, -.05, .02), pieI=(-.2, -.05, .02)); persona('abuela', G['abuela'], (.62, .35, 0), -10, 'calma', .93, manoD=(.2, -.5, 1.2), manoI=(-.2, -.5, 1.2), cabeza=(6, 0, 14))
    caja('ban', (.46, .3, .03), (.52, -.19, 1.14), liso('bandeja', '#8D9299', rug=.25, metal=.8), bisel=.01); [galleta((.52 + x, -.19 + y, 1.16), .085, (0, 0, 20 * i)) for i, (x, y) in enumerate([(-.12, .04), (.03, -.05), (.14, .06)])]
    for p in ((-.72, -.1, 1.75), (0, 1.45, 1.8), (0, -.85, 1.12)): punto(p, 1.3, VERDE, .12)
    camara((0, -3.95, 1.35), (0, .5, 1.22), 36, 2.8 / 3, (0, 0, 1.3))
if N == 3:   # primer plano: la abuela mastica tranquila; detrás, papá a punto de reventar
    pasillo(); persona('abuela', G['abuela'], (0, -.3, 0), 0, 'calma', 1, manoD=(.17, -.46, 1.36), manoI=(-.36, -.42, 1.12), cabeza=(3, 0, 0)); galleta((.12, -.86, 1.42), .11, (84, 0, 8), True); persona('papa', G['papa'], (.0, .6, .82), 0, 'grito', 1.06, hincha=1.3, manoD=(.5, -.36, 1.82), manoI=(-.5, -.36, 1.82)); punto((0, .1, 2.6), 1.6, VERDE, .12)
    camara((0, -2.95, 1.9), (0, 0, 1.92), 36, 1.6 / 3, (0, -.55, 1.7))
t = time.time(); render(OUT); print('RENDER', round(time.time() - t, 1), 's')
