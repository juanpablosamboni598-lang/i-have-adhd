"""BRUNO: rival presumido, en el fondo inseguro. Cresta rojo vino, lados rapados, curita, arete, chaqueta de cuero, camiseta con rayo, pantalon gris, botas."""
from ropa import *
from mateo import redondel

class Bruno(Vestido):
    nombre = 'bruno'; encuadre = .50
    genero, nino, viejo, raza, peso = 'male', .36, 0, dict(caucasian=.75, african=.1, asian=.15), -.05
    detalles = {'head/head-rectangular': .05, 'head/head-oval': .3, 'head/head-scale-vert-decr': .3, 'chin/chin-width-incr': .1, 'chin/chin-prominent-incr': .15, 'chin/chin-bones-incr': .25, 'mouth/mouth-trans-up': .45, 'chin/chin-height-decr': .45, 'nose/nose-scale-vert-decr': .15, 'nose/nose-scale-horiz-decr': .35, 'nose/nose-hump-incr': .25, 'mouth/mouth-upperlip-volume-decr': .8, 'mouth/mouth-lowerlip-volume-decr': .5, 'mouth/mouth-scale-horiz-decr': .15, 'cheek/*-cheek-bones-incr': .2, 'cheek/*-cheek-volume-incr': .2, 'head/head-fat-decr': .4, 'forehead/forehead-scale-vert-decr': .5, 'neck/neck-scale-horiz-incr': .1, 'neck/measure-neck-height-decr': .8}
    piel_luz, piel_som, labio, labio_som = '#F0C4A2', '#B07F92', '#DC9C8A', '#A06A7A'
    iris, iris_som, ceja = '#7F9DB8', '#4A6484', '#5A1428'
    ojo = dict(esc=1.50, kx=1.04, kz=1.50, hondo=.004, iris=.74, sube=-.001); pestana = (.0021, 0); ceja_g = .0042; ceja_alto = 1.55; ceja_forma = [(-.72, -.30), (-.2, .10), (.40, .46), (.98, .20)]
    cabeza = 1.27; bota = (.062, .070, .092)
    base_x = {**Persona.base_x, 'ab': (.72, .72), 'abajo': (.85, .85), 'ceja_giro': (.25, -.10), 'ceja_y': (.55, 0), 'u': {'mouth-corner-puller': .15}, 'media': .8}
    CRESTA = ('#9A1B40', '#521033', '#C43B62')
    def expresion(s, x):
        """media sonrisa de un solo lado (media > 0 = su izquierda)"""
        V = super().expresion(x); k = x.get('media', 0)
        if k:
            i, d = morph('expression/units/caucasian/mouth-corner-puller'); l = s.c.V[i, 0] > 0; w = np.where(l, 1, -.1) * suave(np.abs(s.c.V[i, 0]), 0, .012); np.add.at(V, i, d * (w * k * s.cabeza)[:, None])
        return V
    def lineas_cara(s, t):
        super().lineas_cara(t); V = s.c.V; L = lambda P, r, pf='fino': t.puntos(s.cara, *s.cara.proyecta([(x, -.4, z) for x, z in remuestrea(np.array(P), 9)], (0, 1, 0), 0.), r, pf, 20)
        for sg, l in ((1, 'l'), (-1, 'r')): e = s.E[l][0]; L([(sg * .010, e[2] - .004), (sg * .0085, e[2] - .020)], .0005) if sg > 0 else None; None
        # curita
        z = s.E['l'][0][2] - .050; x = .050; g = .42; R = lambda a, b: (x + a * math.cos(g) - b * math.sin(g), z + a * math.sin(g) + b * math.cos(g)); w, h = .0185, .0070
        P = [R(-w + h * (1 - math.cos(a)) * 0 - h * .75 * math.sin(a) if False else -w - h * .7 * math.sin(a), h * math.cos(a)) for a in np.linspace(math.pi, 0, 6)] + [R(w + h * .7 * math.sin(a), h * math.cos(a)) for a in np.linspace(0, math.pi, 6)]
        s.cur = [P, [R(-.0062, -h), R(.0062, -h), R(.0062, h), R(-.0062, h)]]
        s.calco(s.cara, P, '#E9B27C', alto=.0008, linea=1, r=.0008, trazos=t, paso=.004); s.calco(s.cara, s.cur[1], '#F6D9B0', alto=.0013, linea=1, r=.0005, trazos=t, paso=.003)
        for a, b in ((-.0025, .003), (.0025, .003), (-.0025, -.003), (.0025, -.003)): s.calco(s.cara, redondel(*R(a, b), .0007, 6), '#A9744A', alto=.0017, paso=.002)
    def vestir(s):
        super().vestir(); c = s.c; H = lambda b: c.H[HUESO[b]]; zc = H('neck01')[2]; zh = H('upperleg01.L')[2]
        cu = [toon('#3A3646', '#17131F', tercero='#77728C', corte3=.90), plano('#6E1F34')]; bl = [toon('#F7F3F2', '#ACA2C4'), plano('#8E82AE')]; gr = [toon('#747C8C', '#434763', tercero='#8D96A6', corte3=.97), plano('#2B2E48')]
        zt = H('foot.L')[2] + .035; s.pant = s.pantalon(gr, zh + .085, zt, holgura=.006, pliegues=.008); s.arrugas_piernas(s.pant, zt, 1.2); s.costuras_jean(s.pant, zh + .085)
        s.cam = cam = s.torso('camiseta', bl, zh + .010, holgura=.006, holg_manga=.004, manga=0, pliegues=.005, rcuello=.080, zcuello=zc - .035, escote=.035, cae=.0)
        s.linea(cam, [(-.040, zc - .078), (0, zc - .086), (.040, zc - .078)], .0008, 'parejo')
        bz = [(.020, .078), (-.034, -.012), (-.004, -.006), (-.022, -.082), (.036, .018), (.006, .012), (.034, .070)]; s.calco(cam, [(x * 1.02, zc - .185 + z * 1.05) for x, z in bz], '#F6BE34', alto=.003, linea=1, r=.0013, trazos=s.tr)
        zj = zh + .025; s.saco = sa = s.torso('chaqueta', cu, zj, holgura=.020, manga=.95, holg_manga=.015, abre=lambda z: .050 + .022 * suave(z, zc - .30, zc - .05) + .010 * (z < zj + .02), pliegues=.012, grosor=.008, zcuello=zc - .004, rcuello=.070, escote=0); s.arrugas_brazos(sa, 1.25)
        gris = Trazos('cierre', '#C9CBD8'); s.trazos.append(gris); V, F, Wp = sa.ext
        for sg in (1, -1):                                             # cierre del borde y solapas
            zz = np.linspace(zj + .012, zc - .16, 14); ab = lambda z: .050 + .022 * suave(z, zc - .30, zc - .05); s.linea(sa, [(sg * (ab(z) + .006), z) for z in zz], .0022, 'parejo', t=gris, sube=.0010, n=60)
            for z in np.arange(zj + .016, zc - .16, .010): s.linea(sa, [(sg * (ab(z) + .002), z), (sg * (ab(z) + .010), z)], .0005, 'parejo', sube=.0034, n=6)
            y0 = cam.R[:, 1].min(); 
            s.solapa(sa, sg, zc, ab, cu)
            s.linea(sa, [(sg * .112, zj + .075), (sg * .088, zj + .115)], .0016, 'parejo', t=gris, sube=.001); s.linea(sa, [(sg * .115, zj + .072), (sg * .086, zj + .119)], .0026, 'parejo', sube=-.0002)
            s.linea(sa, [(sg * .150, zc - .085), (sg * .120, zc - .140), (sg * .100, zc - .150)], .0009)
        s.linea(sa, [(-.150, zj + .022), (-.09, zj + .018), (-.055, zj + .020)], .0008, 'parejo'); s.linea(sa, [(.150, zj + .022), (.09, zj + .018), (.055, zj + .020)], .0008, 'parejo')
        for l in 'LR':
            for T in (1.86,): s.arruga_brazo(sa, l, T, -170, 170, 0., .0010, 'parejo')
        s.zapatos((toon('#35303E', '#17121E', tercero='#6A6478', corte3=.90), toon('#241F2C', '#120E18')), ancho=1.12, alto=.120, suela=.032, cordones=1, tacon=.35)
        ra = Trazos('rotos', '#C9CEDA'); s.trazos.append(ra); x = H('lowerleg01.R')[0]
        for dx, z in ((0, .115), (.006, .100), (-.004, .085)): s.linea(s.pant, [(x - .030 + dx, H('lowerleg01.R')[2] + z + .004), (x + dx, H('lowerleg01.R')[2] + z), (x + .024 + dx, H('lowerleg01.R')[2] + z + .005)], .0017, 'fino', t=ra)
        s.cinturon(zh + .075)
    def cinturon(s, z):
        p = s.pant; an = max((r for r in bordes(p.ext[1])), key=lambda r: p.ext[0][r][:, 2].mean()); V = p.ext[0][an]; ci = s.banda('cinturon', V + [0, 0, .004], p.ext[2][an], (0, 0, -1), .034, 1.0, .006, [toon('#5B3428', '#2E1822'), plano('#2E1822')], costillas=0)
        s.calco(ci, [(-.021, z - .008), (.021, z - .008), (.021, z + .020), (-.021, z + .020)], '#C9CBD8', alto=.003, linea=1, r=.0011, trazos=s.tr); s.calco(ci, [(-.012, z - .001), (.012, z - .001), (.012, z + .013), (-.012, z + .013)], '#5B3428', alto=.0045, linea=1, r=.0007, trazos=s.tr)
    def solapa(s, sa, sg, zc, ab, mats):
        """solapa ancha doblada + cuello"""
        P = []; A = [(ab(zc - .045) - .004, zc - .045), (ab(zc - .10) - .002, zc - .10), (ab(zc - .16), zc - .16), (ab(zc - .215) + .001, zc - .215)]; B = [(.112, zc - .052), (.126, zc - .098), (.108, zc - .150), (ab(zc - .215) + .004, zc - .216)]
        A, B = remuestrea(np.array(A), 12), np.array([np.interp(np.linspace(0, 3, 12), range(4), [b[k] for b in B]) for k in (0, 1)]).T; V, W = [], []
        for a, b in zip(A, B):
            for u in np.linspace(0, 1, 7):
                x, z = a + (b - a) * u; i, w = sa.proyecta([(sg * max(x, ab(z) + .004), -1, z)], (0, 1, 0), 0.); q = (sa.R[i[0]] * w[0][:, None]).sum(0); q = q + [0, -(.006 + .010 * math.sin(math.pi * u) ** .8 * (1 - .4 * u)), 0]; q[0] = sg * x; V.append(q)
        V = np.array(V); F = np.array([[i * 7 + j, i * 7 + j + 1, i * 7 + j + 8, i * 7 + j + 7] for i in range(11) for j in range(6)]); F = F if normales(V, F).mean(0)[1] < 0 else F[:, ::-1]; W = pesos_de(s.c, V); V, F, W, idm = espesa(V, F, W, .005, 0); s._pieza('solapa', V, F, W, mats[:1], idm=idm, sub=1)
        # cuello parado
        y = s.c.H[HUESO['neck01']][1]; V = []
        for t in np.linspace(0, 1, 14):
            g = math.radians(sg * (180 - 130 * t)); d = np.array([math.sin(g), -math.cos(g)]); 
            for u in np.linspace(0, 1, 5): rr = .072 + .010 * u + .018 * t * u; V.append((d[0] * rr, y + d[1] * rr * 1.05, zc - .015 - .034 * t + (.058 - .012 * t) * u))
        V = np.array(V); F = np.array([[i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5] for i in range(13) for j in range(4)]); F = F if (normales(V, F)[:, :2] * (V[:, :2] - [0, y])).sum() > 0 else F[:, ::-1]; W = solo(len(V), spine01=.9, neck01=.1); V, F, W, idm = espesa(V, F, W, .005, 0); s._pieza('cuello', V, F, W, mats[:1], idm=idm, sub=1)
    def pelo(s):
        s.gorra_pelo(lambda a: float(np.interp(abs(a), [0, 28, 50, 70, 84, 100, 130, 180], [44, 34, 16, -2, -16, -14, -28, -38])), .0048, [toon('#A07684', '#6E4A66')], contorno=0, grueso=0)
        P = s.CRESTA; mats = [toon(P[0], P[1], tercero=P[2], corte3=.965)]; rg = np.random.default_rng(2); ce = s.crc
        pf = lambda t: np.interp(t, [0, .15, .45, .8, 1], [.35, .85, 1, .55, .03])
        for fila, (dx, w, h0) in enumerate(((0, .056, 1.0), (.020, .046, .86), (-.020, .046, .88))):
            for i, u in enumerate(np.linspace(0, 1, 9 if fila == 0 else 8)):
                el = 50 + u * 160 + (0 if fila == 0 else 8); d = np.array([0, -math.cos(math.radians(el)), math.sin(math.radians(el))]); h = np.interp(u, [0, .15, .35, .6, 1], [.105, .155, .165, .125, .055]) * h0 * (1 + rg.uniform(-.08, .08)); b = s.crn(0 if d[1] < 0 else 180, math.degrees(math.asin(np.clip(d[2], -1, 1))), -.006); b = b + [dx, 0, -abs(dx) * .15]
                lean = unit(np.array([dx * 8, d[1] * (.45 if d[1] > 0 else -.05), max(.25, d[2] + .35)])); fin = b + lean * h + np.array([rg.uniform(-.008, .008), .022 * (1 - u) + .010, 0]); mid = b + unit(lean + [dx * 9, -.28 * (1 - u) + .06, 0]) * h * .52
                s.mecha([], [b, mid, fin], w, .62, pf, liso=2)
        for x0, x1, z1, w in ((-.012, -.034, -.012, .030), (.012, .020, -.004, .026)):     # puntas sobre la frente
            b = s.crn(0, 46, .004) + [x0, 0, 0]; f = s.crn(math.degrees(x1 * 9), 24, .008); s.mecha([], [b, (b + f) / 2 + [0, -.014, .006], f + [x1 * .3, 0, z1]], w, .4, pf, liso=2)
        s.cierra_pelo(mats)
        # arete
        i, _ = morph('ears/l-ear-lobe-incr'); q = s.c.V[i]; q = q[q[:, 2].argmin()] ; a = np.linspace(0, 2 * math.pi, 22, endpoint=False); C = np.stack([np.full(22, q[0] + .001), q[1] + .0075 * np.cos(a), q[2] - .004 + .0085 * np.sin(a)], 1); s.aro(C, .0016, ('#E8E9F2', '#8E8DAE'))
    def aro(s, C, r, col, n=8):
        N = len(C); ce = C.mean(0); T = np.roll(C, -1, 0) - np.roll(C, 1, 0); T /= np.linalg.norm(T, axis=1, keepdims=True); O = C - ce; O /= np.linalg.norm(O, axis=1, keepdims=True); B = np.cross(T, O); a = np.linspace(0, 2 * math.pi, n, endpoint=False)
        V = (C[:, None] + r * (np.cos(a)[None, :, None] * O[:, None] + np.sin(a)[None, :, None] * B[:, None])).reshape(-1, 3); i, j = np.meshgrid(np.arange(N), np.arange(n), indexing='ij'); F = np.stack([i * n + j, i * n + (j + 1) % n, ((i + 1) % N) * n + (j + 1) % n, ((i + 1) % N) * n + j], -1).reshape(-1, 4)
        F = F if (normales(V, F) * (V - np.repeat(C, n, 0))).sum() > 0 else F[:, ::-1]; W = np.zeros((len(V), NB), np.float32); W[:, s.HE] = 1; s._pieza('arete', V, F, W, [toon(*col)], contorno=.8, grueso=.35)
