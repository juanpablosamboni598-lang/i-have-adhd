"""XENO: protagonista. Heroe simple: cabeza casi de bola, rasgos minimos de trazo grueso, gorra con visera amarilla,
mechones negros, orejas pequenas, buzo verde. La cara se dibuja sobre la bola: al girar, resbala."""
from ropa import *

class Xeno(Vestido):
    nombre = 'xeno'; encuadre = .70
    genero, nino, viejo, raza, peso = 'male', .55, 0, dict(caucasian=.5, african=.2, asian=.3), -.1
    detalles = {'hands/*-hand-scale-incr': 1.0, 'hands/*-hand-fingers-diameter-incr': .8}
    piel_luz, piel_som = '#F8E4CF', '#B593B2'
    R = .208; TR = .0056                       # radio de la bola y del trazo de la cara (0,028 D de grosor)
    PELO = ('#2E2838', '#17111F'); VERDE = ('#3FAE5C', '#1F6B52', '#62C878'); AMAR = ('#FFC93C', '#C9822B')
    base_x = dict(ojo='normal', mira=(0, 0), ab=(1, 1), ceja=(0, 0), ceja_giro=(0, 0), boca='nervioso', tam_boca=1., boca_x=0., gota=0, rubor=0, u={}, mandibula=0)
    IRIS = ('#D08A2E', '#FFE9B8'); CEJA = '#17111F'; gc = 1.55; orejas = True; pest = False; eo = (.052, .082)
    K = 2.0                                     # contorno respecto a los secundarios
    def _forma(s, c): s.wcab = c.peso_rama('head'); s.E = {}
    # ---- piel: cuello y manos del cuerpo, cabeza propia
    def _piel(s):
        c = s.c; V = c.V; cab = s.wcab; H = lambda b: c.H[HUESO[b]]; zc = H('neck01')[2]; R = s.R
        s.crc = np.array([0, H('head')[1] - .012, H('head')[2] + R * .80]); s.crr = np.array([R, R, R]); s.mpiel = toon(s.piel_luz, s.piel_som)
        n, m = 72, 40; a = np.linspace(0, math.pi, m); b = np.linspace(0, 2 * math.pi, n, endpoint=False)
        P = np.array([[math.sin(u) * math.sin(w), -math.sin(u) * math.cos(w), math.cos(u)] for u in a for w in b]); s.bola = lambda d: s.crc + d * R * np.array([1, 1, .97]) * (1 + .018 * np.exp(-((d[..., [2]] + .45) / .35) ** 2)); F = tubo_caras(m, n); V2 = s.bola(P)
        if (normales(V2, F) * P).sum() < 0: F = F[:, ::-1]
        W = solo(len(V2), head=1.); s.cara = s._pieza('cabeza', V2, F, W, [s.mpiel], contorno=2.2, grueso=s.K * .98)
        cu = sum(W0[:, HUESO[f'neck0{i}']] for i in (1, 2, 3)); ok = CENEFA & (cab < .7) & (V[:, 2] > zc - .09) & (abs(V[:, 0]) < .07); F, u, _ = s._region(ok); s._pieza('cuello', V[u], F, W0[u], [s.mpiel], sub=1, contorno=2, grueso=s.K)
        mano_ = sum(W0[:, HUESO[f'lowerarm02.{l}']] + c.peso_rama(f'wrist.{l}') for l in 'LR'); F, u2, _ = s._region(CENEFA & (mano_ > .5)); s.umano = u2; s.manos = s._pieza('manos', V[u2], F, W0[u2], [s.mpiel], sub=1, contorno=1.6, grueso=s.K)
        s._unas()
        for sg in (1, -1) if s.orejas else ():                             # orejas
            q, Fq = casquete(24, 6); r = np.linalg.norm(q, axis=1); o = s.punto(sg * 92, -14, -.008); d = s.dirp(sg * 92, -14); e1 = np.array([0, -1., 0]); al = .022 * np.sqrt(np.maximum(0, 1 - r ** 2)) + .012
            Ve = np.vstack([o + d * al[:, None] + e1 * q[:, [0]] * .032 + np.array([0, 0, 1.]) * q[:, [1]] * .044, o - d * .012 + e1 * q[:, [0]] * .032 + np.array([0, 0, 1.]) * q[:, [1]] * .044]); k = len(q); an = np.arange(k - 24, k); F2 = np.vstack([Fq, np.stack([an, np.roll(an, -1), np.roll(an, -1) + k, an + k], 1)])
            if normales(Ve, F2)[0] @ d < 0: F2 = np.where(F2[:, [3]] < 0, np.stack([F2[:, 0], F2[:, 2], F2[:, 1], F2[:, 3]], 1), F2[:, ::-1])
            p = s._pieza('oreja', Ve, F2, solo(len(Ve), head=1.), [s.mpiel], contorno=1.6, grueso=s.K); t = Trazos('oreja l', TINTA); s.trazos.append(t); I, B = p.proyecta([o + d * .2 + e1 * x * .032 + np.array([0, 0, z * .044]) for x, z in ((.45, .35), (.05, .55), (-.25, .1), (.1, -.25))], -d, 0.); t.puntos(p, I, B, .0026, 'fino', 24, .0006)
    def punto(s, az, el, m=0.): d = s.dirp(az, el); return s.bola(d) + d * m
    def crn(s, az, el, m=.006): return s.punto(az, el, m)
    def uv(s, P, m=.0008):
        """plano de la cara (x, z en unidades de D, centro = centro de la bola) -> punto sobre la bola"""
        P = np.asarray(P, float) * 2; r = np.linalg.norm(P, axis=1); th = np.minimum(r * 1.06, 1.5); k = np.where(r > 1e-9, np.sin(th) / np.maximum(r, 1e-9), 1.06); d = np.stack([P[:, 0] * k, -np.cos(th), P[:, 1] * k], 1); return s.bola(d) + d * m, d
    # ---- cara
    def _ojos(s): s.m2 = {}
    def _boca(s): pass
    def _lineas_cara(s): pass
    def _mancha(s, n, P, color, M, m=.0008):
        """relleno: contorno (x,z) en forma de estrella alrededor de su centro"""
        P = np.asarray(P, float); ce = P.mean(0); q = remuestrea(np.vstack([P, P[:1]]), 41)[:-1] if len(P) != 40 else P; V = np.vstack([[ce]] + [ce + (q - ce) * k for k in (.25, .5, .75, 1)]); F = casquete(40, 4)[1]; X, _ = s.uv(V, m); X = piel(X, solo(len(X), head=1.), M)
        if n in s.m2: s.m2[n].pon(X); s.m2[n].ver(True)
        else: s.m2[n] = Malla(n, X, F, [plano(color)], contorno=0, grueso=0, sombra=False)
        s.usado.add(n)
    def _trazo(s, n, P, r, M, color=TINTA, k=28, m=.001):
        q = remuestrea(P, k) if len(P) > 2 else remuestrea(P, k); X, d = s.uv(q, m); V = tubo(X, r * (np.interp(np.linspace(0, 1, k), [0, .04, .96, 1], [.55, 1, 1, .55])), 8, d, .45); V = piel(V, solo(len(V), head=1.), M)
        F = np.vstack([tubo_caras(k, 8), [[0, 1, 2, 3], [0, 3, 4, 7], [4, 5, 6, 7]], np.array([[0, 1, 2, 3], [0, 3, 4, 7], [4, 5, 6, 7]]) + (k - 1) * 8])
        if n in s.m2: s.m2[n].pon(V); s.m2[n].ver(True)
        else: s.m2[n] = Malla(n, V, F, [plano(color)], contorno=0, grueso=0, sombra=False)
        s.usado.add(n)
    def _pestana(s, l, sg, cx, cz, a, b, r, M):
        """parpado de arriba marcado y dos pestanas hacia afuera"""
        s._trazo('parpado ' + l, [(cx - sg * a * 1.02, cz + b * .55), (cx - sg * a * .55, cz + b * .93), (cx, cz + b * 1.06), (cx + sg * a * .62, cz + b * .90), (cx + sg * a * 1.12, cz + b * .48)], r * 1.05, M, m=.0028)
        for i, (u, v, du, dv) in enumerate(((1.06, .52, .50, .20), (.80, .82, .42, .34))): s._trazo(f'pest {l}{i}', [(cx + sg * a * u, cz + b * v), (cx + sg * a * (u + du * .6), cz + b * v + a * dv * .4), (cx + sg * a * (u + du), cz + b * v + a * dv)], r * .62, M, k=12, m=.0028)
    def expresion(s, x):
        # ceja_giro positivo = fruncir, igual que en los demas
        M = s.M; s.usado = set(); r = s.TR; ov = lambda cx, cz, a, b, g=0, n=40: np.array([(cx + a * math.cos(t) * math.cos(g) - b * math.sin(t) * math.sin(g), cz + a * math.cos(t) * math.sin(g) + b * math.sin(t) * math.cos(g)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]); mx, mz = x['mira'][0] * .035, x['mira'][1] * .03; ez = -.045
        for j, sg in enumerate((1, -1)):
            ex = sg * .165; o = x['ojo']; ab = x['ab'][j]; l = 'lr'[j]; o = 'cerrado' if ab < .12 and o == 'normal' else o; by = ez + .135 + x['ceja'][j] * .05
            if o == 'normal':
                a, b = s.eo[0], s.eo[1] * ab; s._mancha('ojo ' + l, ov(ex + mx, ez + mz, a, b), '#2A1822', M); q = ov(ex + mx, ez + mz, a * .74, b * .80); q[:, 1] = np.minimum(q[:, 1], ez + mz - b * .16 + .30 * (q[:, 0] - ex - mx) ** 2 / a); s._mancha('ambar ' + l, q, s.IRIS[0], M, .0014)
                s._mancha('pupila ' + l, ov(ex + mx, ez + mz - b * .05, a * .52, b * .52), '#170E16', M, .0018); s._mancha('brillo ' + l, ov(ex + mx - .018, ez + mz + b * .42, .0165, .0195 * min(1, ab * 1.2)), '#FFFFFF', M, .0024); s._mancha('brillito ' + l, ov(ex + mx + .021, ez + mz - b * .48, .0075, .0085), s.IRIS[1], M, .0024)
                if s.pest: s._pestana(l, sg, ex + mx, ez + mz, a, b, r, M)
                elif ab < .8: s._trazo('parpado ' + l, [(ex + mx - a * 1.25, ez + mz + b * .80), (ex + mx, ez + mz + b * 1.02), (ex + mx + a * 1.25, ez + mz + b * .80)], r, M)
            elif o == 'susto':
                a = .100; s._mancha('blanco ' + l, ov(ex, ez, a, a * 1.06), '#FFFDF9', M); c_ = ov(ex, ez, a, a * 1.06); s._trazo('aro ' + l, np.vstack([c_, c_[:1]]), r * .72, M, k=60); s._mancha('pupila2 ' + l, ov(ex + mx, ez + mz, .026, .030), '#2A1822', M, .0014); s._mancha('brillo3 ' + l, ov(ex + mx - .008, ez + mz + .010, .008, .009), '#FFFFFF', M, .002); by += .055
            elif o == 'feliz': s._trazo('arco ' + l, [(ex - .062, ez - .012), (ex - .035, ez + .030), (ex, ez + .044), (ex + .035, ez + .030), (ex + .062, ez - .012)], r * 1.1, M)
            elif o == 'apretado': s._trazo('ang1 ' + l, [(ex + sg * .052, ez + .045), (ex - sg * .045, ez), (ex + sg * .052, ez - .042)], r * 1.05, M, k=40)
            else: s._trazo('cerrado ' + l, [(ex - .058, ez + .004), (ex, ez - .018), (ex + .058, ez + .004)], r * 1.05, M)
            g = -x['ceja_giro'][j] * .045; s._trazo('ceja ' + l, [(ex - sg * .066, by + g), (ex - sg * .010, by + .020 + g * .1), (ex + sg * .066, by - .006 - g * .6)], r * s.gc, M, s.CEJA)
        k = x['tam_boca']; bx, bz = x['boca_x'], -.215; b = x['boca']; q = lambda P: [(bx + u * k, bz + v * k) for u, v in P]
        if b == 'raya': s._trazo('raya', q([(-.050, 0), (0, -.004), (.050, 0)]), r * .95, M)
        elif b == 'triste': s._trazo('raya', q([(-.052, -.016), (0, .008), (.052, -.016)]), r * .95, M)
        elif b == 'nervioso': s._trazo('onda', q([(-.088, .008), (-.060, -.012), (-.030, .010), (0, -.013), (.030, .010), (.060, -.012), (.088, .004)]), r * .72, M, k=50)
        elif b == 'picara': s._trazo('curva p', q([(-.062, -.004), (-.030, -.016), (.012, -.012), (.052, .012), (.074, .036)]), r * .95, M); s._trazo('com p', q([(.062, .044), (.078, .038), (.088, .026)]), r * .7, M)
        elif b == 'dientitos':
            for sg in (1, -1): D_ = q([(sg * .0015, -.020), (sg * .021, -.018), (sg * .020, -.046), (sg * .003, -.047)]); s._mancha(f'diente {sg}', remuestrea(np.vstack([D_, D_[:1]]), 41)[:-1], '#FFFDF9', M); s._trazo(f'borde diente {sg}', D_ + D_[:1], r * .45, M, k=40, m=.0016)
            s._trazo('curva', q([(-.080, .020), (-.045, -.012), (0, -.022), (.045, -.012), (.080, .020)]), r * .95, M, m=.002)
        elif b == 'grunido':
            P = q([(.080 * np.sign(math.cos(t)) * abs(math.cos(t)) ** .45, -.012 + .034 * np.sign(math.sin(t)) * abs(math.sin(t)) ** .45) for t in np.linspace(0, 2 * math.pi, 40, endpoint=False)]); s._mancha('gru', P, '#FFFDF9', M); s._trazo('gru borde', P + P[:1], r * .85, M, k=60, m=.002); s._trazo('gru medio', q([(-.074, -.012), (0, -.010), (.074, -.012)]), r * .5, M, m=.002)
            for i, u in enumerate((-.044, -.015, .015, .044)): s._trazo(f'gru {i}', q([(u, .018), (u, -.042)]), r * .45, M, k=8, m=.002)
        elif b == 'sonrisa': s._trazo('curva', q([(-.080, .020), (-.045, -.012), (0, -.022), (.045, -.012), (.080, .020)]), r * .95, M); s._trazo('com', q([(.070, .028), (.084, .020), (.092, .008)]), r * .7, M)
        else:
            if b == 'abierta': P = q([(-.060, .030), (0, .042), (.060, .030), (.062, -.010), (.036, -.052), (0, -.062), (-.036, -.052), (-.062, -.010)])
            elif b == 'o': P = q([(.034 * math.cos(t), -.004 + .046 * math.sin(t)) for t in np.linspace(0, 6.283, 13)[:-1]])
            else: P = q([(-.092, .040), (-.045, .030), (0, .028), (.045, .030), (.092, .040), (.080, -.020), (.042, -.062), (0, -.072), (-.042, -.062), (-.080, -.020)])     # risa
            P = remuestrea(np.vstack([P, P[:1]]), 41)[:-1]; ce = P.mean(0); s._mancha('boca', P, '#46192F', M); z0, z1 = P[:, 1].min(), P[:, 1].max(); T = ce + (P - ce) * .90; T[:, 1] = np.minimum(T[:, 1], z0 + (z1 - z0) * (.40 - 6 * (T[:, 0] - bx) ** 2)); s._mancha('lengua', T, '#DE7F92', M, .0014)
            if b in ('abierta', 'risa'): D_ = ce + (P - ce) * .95; D_[:, 1] = np.maximum(D_[:, 1], z1 - (z1 - z0) * .24); s._mancha('dientes', D_, '#FFFDF9', M, .0018)
            s._trazo('borde boca', np.vstack([P, P[:1]]), r * .85, M, k=60, m=.0022)
        if x['rubor']:
            for sg in (1, -1):
                for i in range(3): s._trazo(f'rubor {sg}{i}', [(sg * .265 + i * .026 - .036, -.150), (sg * .265 + i * .026 - .014, -.110)], r * .55, M, '#E48A84')
        if x['gota']:
            P = [(.345, .135), (.322, .085), (.318, .058), (.332, .036), (.350, .030), (.368, .038), (.378, .060), (.370, .088)]; s._mancha('gota', P, '#8FD3F2', M, .003); s._trazo('gota borde', P + P[:1], r * .62, M, k=40, m=.004); s._mancha('gota luz', ov(.336, .062, .007, .013), '#FFFFFF', M, .0045)
        for n, m in s.m2.items():
            if n not in s.usado: m.ver(False)
    def posar(s, pose=None, expr=None, raiz=(0, 0, 0)):
        x = {**s.base_x, **(expr or {})}; s.M = M = s.c.matrices(dict(pose or {}), raiz); s.raiz = raiz
        for p in s.piezas: p.actualiza(M)
        for t in s.trazos: t.actualiza()
        s.expresion(x); bpy.context.view_layer.update(); return s

    # ---- piezas comunes a las cabezas lisas
    def engrosa(s, fino=1.4):
        for p in s.piezas:
            if p.m.cascos and p.m.cascos[-1][0] == 1.0 and p is not s.cara: p.m.cascos = [(fino, 'FINO'), (s.K, 'GRUESO')]
    def casco_liso(s, nombre, borde, mats, m0=.010, bombo=.020, g=.010, az=(-180, 180), t0=0., n=120, m=26, **k):
        """pelo de una pieza sobre la bola hasta la linea borde(az). az distinto de la vuelta entera = franja"""
        ci = az[1] - az[0] >= 360; A = np.linspace(*az, n, endpoint=not ci); V = np.array([s.crn(a, 90 - (90 - borde(a)) * t, m0 + bombo * math.sin(math.pi * min(1, .25 + .75 * (1 - t)) / 2)) for t in np.linspace(t0, 1, m) for a in A]); q = (np.arange(m - 1)[:, None] * n + np.arange(n - 1)).ravel(); F = tubo_caras(m, n) if ci else np.stack([q, q + 1, q + n + 1, q + n], 1)
        if (normales(V, F) * (V - s.crc)).sum() < 0: F = F[:, ::-1]
        if g: V, F, W, idm = espesa(V, F, solo(len(V), head=1.), g); k['idm'] = idm
        else: W = solo(len(V), head=1.)
        return s._pieza(nombre, V, F, W, mats, **{**dict(contorno=1.6, grueso=s.K), **k})
    def hebra(s, g, tz, a0, t0, a1, t1, r, n=120, m=26):
        """linea de pelo sobre casco_liso, de (az, fila) a (az, fila)"""
        u = np.linspace(0, 1, 14); f = t0 + (t1 - t0) * u; c = (a0 + (a1 - a0) * u ** .8 + 180) * n / 360; i0, j0 = np.floor(f).astype(int), np.floor(c).astype(int); a, b = f - i0, c - j0; ix = lambda i, j: np.minimum(i, m - 1) * n + j % n
        tz.puntos(g, np.stack([ix(i0, j0), ix(i0 + 1, j0), ix(i0, j0 + 1), ix(i0 + 1, j0 + 1)], 1), np.stack([(1 - a) * (1 - b), a * (1 - b), (1 - a) * b, a * b], 1), r, 'fino', 40, .0006)
    def en_cara(s, poly, color, alto=.0012, linea=1, r=.0016, paso=.006, trazos=None):
        """dibujo fijo en la cara; poly en las mismas unidades (x, z) que los ojos"""
        c = np.mean(poly, 0); d = s.uv([c], 0)[1][0]; s.calco(s.cara, poly, color, alto=alto, linea=linea, r=r, trazos=trazos or s.tr, paso=paso, dire=tuple(-d), plano_mundo=lambda x, z: s.uv([(x, z)], .02)[0][0])
    def aro(s, C, r, col, n=8, hueso='head'):
        N = len(C); ce = C.mean(0); T = np.roll(C, -1, 0) - np.roll(C, 1, 0); T /= np.linalg.norm(T, axis=1, keepdims=True); O = C - ce; O /= np.linalg.norm(O, axis=1, keepdims=True); B = np.cross(T, O); a = np.linspace(0, 2 * math.pi, n, endpoint=False)
        V = (C[:, None] + r * (np.cos(a)[None, :, None] * O[:, None] + np.sin(a)[None, :, None] * B[:, None])).reshape(-1, 3); i, j = np.meshgrid(np.arange(N), np.arange(n), indexing='ij'); F = np.stack([i * n + j, i * n + (j + 1) % n, ((i + 1) % N) * n + (j + 1) % n, ((i + 1) % N) * n + j], -1).reshape(-1, 4)
        F = F if (normales(V, F) * (V - np.repeat(C, n, 0))).sum() > 0 else F[:, ::-1]; s._pieza('arete', V, F, solo(len(V), **{hueso: 1.}), [toon(*col)], contorno=1.2, grueso=1.1)

    # ---- gorra y pelo
    def pelo(s):
        R = s.R; ce = s.crc + [0, .006, 0]; ti = math.radians(-13); Q = rodrigues((1, 0, 0), ti); neg = [toon('#38323F', '#17111F', tercero='#5C5468', corte3=.93), plano('#17111F')]; am = [toon(*s.AMAR, tercero='#FFE07A', corte3=.95), plano('#8F5A22')]; h0 = .24; rg = R * 1.055
        n, m = 60, 18; a = np.linspace(0, math.acos(h0), m); P = np.array([[math.sin(u) * math.sin(w), -math.sin(u) * math.cos(w), math.cos(u) * 1.04] for u in a for w in np.linspace(0, 2 * math.pi, n, endpoint=False)]); L = lambda p: ce + (np.asarray(p) * rg) @ Q.T; V = L(P); F = tubo_caras(m, n)
        if (normales(V, F) * (V - ce)).sum() < 0: F = F[:, ::-1]
        V, F, W, idm = espesa(V, F, solo(len(V), head=1.), .006); g = s._pieza('gorra', V, F, W, neg, idm=idm, contorno=2, grueso=s.K); t = Trazos('costura gorra', '#17111F'); s.trazos.append(t)
        for w in (30, 90, 150, 210, 270, 330): j = int(round(w / 360 * n)); t.verts(g, [i * n + j for i in range(1, m)], .0013, 'parejo', 40, .0004)
        t.verts(g, [(m - 3) * n + j for j in list(range(n)) + [0]], .0010, 'parejo', 160, .0004)
        # boton
        q, Fq = casquete(20, 5); r = np.linalg.norm(q, axis=1); Vb = L(np.stack([q[:, 0] * .10, q[:, 1] * .10, 1.03 + .085 * np.sqrt(np.maximum(0, 1 - r ** 2))], 1)); Fq = Fq if normales(Vb, Fq)[0][2] > 0 else np.where(Fq[:, [3]] < 0, np.stack([Fq[:, 0], Fq[:, 2], Fq[:, 1], Fq[:, 3]], 1), Fq[:, ::-1]); s._pieza('boton gorra', Vb, Fq, solo(len(Vb), head=1.), am[:1], contorno=2, grueso=s.K)
        # visera
        na, nr = 36, 9; sh = math.sqrt(1 - h0 ** 2); V = []
        for k in (0, 1):
            for i in range(nr):
                for j in range(na):
                    w = math.radians(-66 + 132 * j / (na - 1)); u = i / (nr - 1); la = .56 * (math.cos(w * 90 / 66) ** .55 if abs(j / (na - 1) - .5) < .499 else 0); rr = sh * .985 + la * u; V.append((math.sin(w) * rr, -math.cos(w) * rr, h0 + .012 - .20 * (math.sin(w) ** 2) * (.35 + .65 * u) + .055 * u - .10 * u * u - .040 * k))
        V = L(V); q = np.arange((nr - 1) * na).reshape(nr - 1, na)[:, :-1].ravel(); T = np.stack([q, q + 1, q + na + 1, q + na], 1); k = nr * na; b = lambda x: np.stack([x[:-1], x[1:], x[1:] + k, x[:-1] + k], 1); an = np.r_[np.arange(0, k, na), np.arange(k - na, k)[1:], np.arange(na - 1, k, na)[::-1][1:]]; F = np.vstack([T[:, ::-1], T + k, b(an)])
        if normales(V[:k], T[:, ::-1]).mean(0)[2] < 0: F = np.vstack([T, T[:, ::-1] + k, b(an)[:, ::-1]])
        idm = np.r_[np.zeros(len(T), int), np.ones(len(T), int), np.zeros(len(b(an)), int)]; vi = s._pieza('visera', V, F, solo(len(V), head=1.), am, idm=idm, sombra=False, contorno=2, grueso=s.K); t2 = Trazos('pespunte visera', '#B9741F'); s.trazos.append(t2)
        for fi in (nr - 2, nr - 4): t2.verts(vi, [fi * na + j for j in range(3, na - 3)], .0010, 'parejo', 90, .0005)
        i = np.arange(nr)[:3]; Fc = np.array([[a_ * na + j, a_ * na + j + 1, (a_ + 1) * na + j + 1, (a_ + 1) * na + j] for a_ in range(2) for j in range(na - 1)]); s._pieza('sombra visera', V[:na * 3], Fc, solo(na * 3, head=1.), [nada_camara()], contorno=0, grueso=0)
        # signo ? bordado
        a0 = [ (x, z) for x, z in [] ]; d = L((0, -1.2, .72)); n3 = unit(Q @ np.array([0, -.78, .62])); e2 = unit(np.cross(n3, (1, 0, 0))); e2 = e2 if e2[2] > 0 else -e2; W3 = lambda x, z: d + np.array([1., 0, 0]) * x + e2 * z
        s.calco(g, interroga(0, .012, .120, .029), s.AMAR[0], alto=.0025, dire=tuple(-n3), paso=.008, plano_mundo=W3, linea=1, r=.0024, trazos=s.tr)
        # pelo: mechones cortos que asoman
        neg2 = [toon(s.PELO[0], s.PELO[1], tercero='#5A4C7C', corte3=.96)]; pf = lambda t: np.interp(t, [0, .2, .55, .85, 1], [.8, 1, .82, .42, .03]); rg_ = np.random.default_rng(4)
        for sg in (1, -1):
            for az, e0, e1, daz, w, mg in ((62, 24, -4, 6, .052, .012), (76, 22, -20, 4, .058, .014), (90, 16, -12, 14, .054, .024), (108, 10, -30, 6, .064, .014), (126, 4, -26, 16, .062, .022), (146, -2, -40, 4, .066, .014), (166, -4, -36, 10, .064, .020)):
                s.mecha([(sg * az, min(e0 + 2, 17), -.003), (sg * (az + daz * .4), (e0 + e1) / 2, .012), (sg * (az + daz), e1, mg + .010)], [], w, .34, pf, liso=2)
        for az, az1, e1, w in ((38, 28, 13, .046), (17, 5, 11, .052), (-2, -14, 15, .044), (-20, -36, 9, .056), (-42, -54, 8, .050), (52, 52, 8, .050)):
            s.mecha([(az, 27, -.004), ((az + az1) / 2, 23, .006), (az1, e1, .012)], [], w, .30, pf, liso=2)
        # nuca: base de pelo bajo la gorra
        ae = [(a_, e_) for e_ in np.linspace(20, -26, 9) for a_ in np.linspace(74, 286, 41)]; V = np.array([s.punto(a_, e_ + (12 * suave(abs(a_ - 180), 60, 106) if e_ < 0 else 0), .006) for a_, e_ in ae]); q = (np.arange(8)[:, None] * 41 + np.arange(40)).ravel(); F = np.stack([q, q + 1, q + 42, q + 41], 1); F = F if (normales(V, F) * (V - s.crc)).sum() > 0 else F[:, ::-1]
        s._pieza('nuca', V, F, solo(len(V), head=1.), neg2, contorno=1.6, grueso=s.K)
        s.cierra_pelo(neg2, contorno=1.6, grueso=s.K)

    # ---- ropa
    def vestir(s):
        super().vestir(); c = s.c; H = lambda b: c.H[HUESO[b]]; zc = H('neck01')[2]; zh = H('upperleg01.L')[2]; K = dict(contorno=1.6, grueso=s.K); s._k = K
        ver = [toon(*s.VERDE[:2], tercero=s.VERDE[2], corte3=.965), plano('#154A3C')]; jean = [toon('#3B4C86', '#1F2752', tercero='#5164A4', corte3=.965), plano('#161B3A')]
        zt = H('foot.L')[2] + .016; s.bota = (.056, .066, .082); s.jean = s.pantalon(jean, zh + .07, zt, holgura=.010, pliegues=.009); s.arrugas_piernas(s.jean, zt, 1.8)
        zb = zh - .005; s.buzo = b = s.torso('buzo', ver, zb + .045, holgura=.016, manga=.90, holg_manga=.017, pliegues=.012, grosor=.007, zcuello=zc - .035, rcuello=.088, escote=.05); s.arrugas_brazos(b, 1.9)
        V, F, Wp = b.ext
        for l in 'LR': d = unit(H(f'wrist.{l}') - H(f'lowerarm01.{l}')); an = b.an['puno' + l]; s.banda(f'puno {l}', V[an], Wp[an], d, .044, .80, .004, ver, costillas=3, r=.0011)
        an = b.an['bajo']; s.banda('cintura', V[an], Wp[an], (0, 0, -1), .060, .90, .007, ver, costillas=2, r=.0011, n=64)
        s.capucha(ver, zc + .006, .096, .090, .036, .040, .052)
        for sg in (1, -1): s.cordon([(sg * .034, H('neck01')[1] - .118, zc - .072), (sg * .036, H('neck01')[1] - .148, zc - .115), (sg * .033, H('neck01')[1] - .146, zc - .160 - .010 * sg)], .0052, grueso=1.2)
        s.bolsillo_canguro(b, zb + .062, .100, .110, toon('#37A054', s.VERDE[1])); s.calco(b, interroga(0, zc - .240, .115, .026), '#14523F', alto=.0032, linea=1, r=.0014, trazos=s.tb2()) 
        s.linea(b, [(.115, zc - .15), (.095, zc - .19), (.098, zc - .23)], .0016, 'entra'); s.linea(b, [(-.120, zc - .17), (-.092, zc - .215), (-.088, zc - .26)], .0016, 'entra')
        s.zapatos((toon('#FBF7F2', '#A9A0CE'), toon('#35A85A', '#1E6B55')), ancho=1.12, alto=.090, suela=.030, cordones=1)
        for p in s.piezas:
            if p.m.cascos and p.m.cascos[-1][0] == 1.0 and p not in (s.cara,): p.m.cascos = [(1.6, 'FINO'), (s.K, 'GRUESO')]
    def tb2(s): t = Trazos('borde ?', '#8FE09A'); s.trazos.append(t); return t
