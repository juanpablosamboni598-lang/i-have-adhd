"""SOFIA: adolescente dulce, lista y picara. Pelo negro largo y liso, gancho de estrella, saco lila abierto, blusa blanca, jean."""
from ropa import *

s_x = lambda x: np.sign(x) * np.minimum(np.abs(x), .074)

class Sofia(Vestido):
    nombre = 'sofia'
    genero, nino, viejo, raza, peso = 'female', .45, 0, dict(caucasian=.45, african=.15, asian=.4), -.15
    detalles = {'head/head-scale-vert-decr': .35, 'head/head-oval': .8, 'forehead/forehead-scale-vert-decr': 1.0, 'head/head-triangular': .2, 'mouth/mouth-lowerlip-volume-decr': .5, 'head/head-fat-decr': .5, 'head/head-scale-horiz-decr': .55, 'nose/nose-scale-horiz-decr': .5, 'nose/nose-scale-vert-decr': .45, 'nose/nose-point-up': .4, 'nose/nose-scale-depth-decr': .35, 'chin/chin-width-decr': .55, 'chin/chin-height-decr': .3,
                'mouth/mouth-scale-horiz-decr': .75, 'mouth/mouth-upperlip-volume-decr': .8, 'mouth/mouth-scale-vert-decr': .5, 'cheek/*-cheek-volume-incr': .35, 'ears/*-ear-scale-decr': .4, 'neck/neck-scale-horiz-decr': .35, 'neck/measure-neck-height-decr': .5, 'legs/measure-upperleg-height-decr': .3, 'mouth/mouth-trans-up': .2}
    piel_luz, piel_som, labio, labio_som = '#E9B794', '#B97C80', '#D07F78', '#9F5A66'
    iris, iris_som, ceja = '#3F9A6C', '#1F5A48', '#241C2C'
    ojo = dict(esc=1.55, kx=1.04, kz=1.80, hondo=.005, iris=.90, sube=-.002); pestana = (.0023, 1.); ceja_g = .0025; ceja_alto = 1.70
    cabeza = 1.31; bota = (.050, .060, .080)
    PELO = ('#352C48', '#17111F', '#5A4C7C')
    base_x = {**Persona.base_x, 'ab': (.90, .90), 'u': {'mouth-corner-puller': .35}}
    def forma(s, c):
        for l, sg in (('l', 1), ('r', -1)):                    # ojo almendrado: comisura externa un poco mas alta
            ce, R = s.E[l]; w = 1 - suave(NO[l], 15, 24); c.V[:, 2] += w * (c.V[:, 0] - ce[0]) * sg * .13; s._sobre(c.V, l)
        for l in 'lr': i, _ = morph(f'ears/{l}-ear-scale-decr'); c.V[i, 0] = s_x(c.V[i, 0])      # orejas pegadas: las tapa el pelo
    def vestir(s):
        super().vestir(); c = s.c; H = lambda b: c.H[HUESO[b]]; zc = H('neck01')[2]; zh = H('upperleg01.L')[2]; k = 1
        lila, bl = [toon('#AB90E0', '#6D55A8', tercero='#C0A8EE', corte3=.965), plano('#4A3878')], [toon('#FBF7F6', '#B6AACF'), plano('#8E82AE')]
        jean = [toon('#4C6EB0', '#2B3F78', tercero='#6385C4', corte3=.965), plano('#1E2C58')]
        s.jean = s.pantalon(jean, zh + .075, H('foot.L')[2] + .012, holgura=.006, pliegues=.005)
        s.arrugas_piernas(s.jean, H('foot.L')[2] + .012); s.costuras_jean(s.jean, zh + .075)
        cam = s.torso('blusa', bl, zh + .015, holgura=.004, holg_manga=.002, manga=0, pliegues=.004, rcuello=.056, zcuello=zc, escote=.045, cae=.0)
        s.saco = sa = s.torso('saco', lila, zh - .030, holgura=.016, manga=.93, holg_manga=.013, abre=lambda z: .034 + .030 * suave(z, zh - .03, zc) , pliegues=.007, grosor=.007, zcuello=zc + .004, rcuello=.066, escote=.0, vuelo=.06)
        s.arrugas_brazos(sa)
        V, F, Wp = sa.ext
        for l in 'LR':
            d = unit(H(f'wrist.{l}') - H(f'lowerarm01.{l}')); an = sa.an['puno' + l]; s.banda(f'puno {l}', V[an], Wp[an], d, .034, .86, .003, lila, costillas=3)
        s.cuello_camisa(cam, bl, zc)
        # botones, bolsillos y pespuntes
        t = s.tr; zz = [zc - .045 - i * .062 for i in range(6)]
        s.linea(cam, [(.011, zc - .070), (.012, zc - .15), (.011, zh + .03)], .0007, 'parejo')
        for z in zz: s.calco(cam, [(.0055 * math.cos(a), z + .0055 * math.sin(a)) for a in np.linspace(0, 6.283, 12)[:-1]], '#CFC4DE', alto=.002, paso=.004, linea=1, r=.0007, trazos=t)
        for sg in (1, -1):
            x = sg * .098; z = zh + .030
            s.linea(sa, [(x - .030, z), (x, z - .003), (x + .030, z)], .0011, 'parejo'); s.linea(sa, [(x - .030, z - .012), (x, z - .015), (x + .030, z - .012)], .0006, 'parejo')
            s.linea(sa, [(sg * (.075), zc - .13), (sg * .088, zc - .20), (sg * .086, zc - .27)], .0007)
            s.linea(sa, [(sg * .125, zc - .30), (sg * .108, zc - .345), (sg * .080, zc - .36)], .0007)
        s.zapatos((toon('#4B3E63', '#2A2140', tercero='#6A5A88', corte3=.965), toon('#EFE8EE', '#A79BC2')), ancho=.92, alto=.072, suela=.018, cordones=None)
    def cuello_camisa(s, cam, mats, zc):
        c = s.c; cu = c.H[HUESO['neck01']]; ce = np.array([0, cu[1] - .002]); rx, ry = .052, .056
        for sg in (1, -1):
            a = np.linspace(0, 1, 12); al = [(sg * (180 - t * 168)) for t in a]; V = []
            for t, g in zip(a, al):
                r = math.radians(g); d = np.array([math.sin(r), -math.cos(r)]); fr = suave(t, .45, 1); b0 = np.array([ce[0] + d[0] * rx, ce[1] + d[1] * ry, zc + .036 - .040 * fr]); ou = .016 + .012 * fr; b1 = b0 + [d[0] * ou + sg * .020 * suave(t, .8, 1), d[1] * ou - .003, -.028 - .026 * suave(t, .55, 1)]
                for u in (0, .3, .65, 1): m = b0 + (b1 - b0) * u; m = m + np.array([d[0], d[1], .6]) * .007 * math.sin(math.pi * u); V.append(m)
            V = np.array(V); F = np.array([[i * 4 + j, i * 4 + j + 1, i * 4 + j + 5, i * 4 + j + 4] for i in range(11) for j in range(3)])
            if (normales(V, F)[:, :2] * (V[:, :2] - ce)).sum() < 0: F = F[:, ::-1]
            W = pesos_de(c, V); V, F, W, idm = espesa(V, F, W, .003, 0); s._pieza('cuello', V, F, W, mats, idm=idm, sub=1)
    def pelo(s):
        P = s.PELO; mats = [toon(P[0], P[1], tercero=P[2], corte3=.975)]; pz = -8; ch = s.crc[2]; hz = lambda b: s.c.H[HUESO[b]][2]
        s.gorra_pelo(lambda a: float(np.interp(abs(a), [0, 35, 60, 80, 100, 180], [30, 26, 14, 2, -14, -38])), .009, mats)
        zc = hz('neck01'); r = np.random.default_rng(3); ra = lambda a: float(r.uniform(-a, a)); pa = 14     # raya a su izquierda
        # espalda
        for i, az in enumerate(np.linspace(180 - 88, 180 + 88, 11)):
            a = az if az <= 180 else az - 360; q = s.crn(a, -8, .022); zf = zc - .215 + ra(.012); s.mecha([(pa + a * .15, 80, .010), (a, 45, .020), (a, -8, .022)], [(q[0] * 1.03, q[1] + .010, zc - .01), (q[0] * 1.00, q[1] + .024, zc - .12), (q[0] * .90 + ra(.006), q[1] + .022, zf)], .062, .30, lambda t: np.interp(t, [0, .1, .5, .86, 1], [.5, .85, 1, .8, .06]))
        # costados que caen por delante del hombro
        for sg in (1, -1):
            for j, (az, w, dy, x1, l, gi) in enumerate([(104, .060, .010, 1.10, .250, 0), (90, .062, -.012, 1.12, .285, 10), (76, .058, -.034, 1.06, .270, 25), (66, .046, -.050, .95, .215, 40), (57, .034, -.052, .97, .150, 45)]):
                q = s.crn(sg * az, 0, .026); l += ra(.012); s.mecha([(pa + sg * 6, 80 - j * 6, .014), (sg * az * .80, 48 - j * 4, .032), (sg * az, 8, .028)], [(q[0] * x1, q[1] + dy * .4, zc + .040), (q[0] * x1 * 1.05, q[1] + dy - .010, zc - .07), (q[0] * x1 * 1.0, q[1] + dy - .020, zc - l * .72), (q[0] * x1 * .90, q[1] + dy - .020, zc - l)], w, .34, lambda t: np.interp(t, [0, .1, .45, .8, 1], [.5, .85, 1, .72, .03]), gira=-sg * gi)
        # flequillo abierto: grande hacia su derecha, corto hacia su izquierda
        for j, (a0, e0, a1, e1, a2, e2, w) in enumerate([(12, 80, -24, 42, -62, -6, .052), (12, 74, -16, 34, -52, 0, .044), (13, 68, -8, 30, -40, 6, .036), (13, 60, -2, 27, -27, 10, .026), (16, 80, 40, 42, 66, -6, .048), (16, 72, 32, 34, 57, 1, .038), (16, 62, 26, 30, 47, 7, .028), (13, 66, 8, 34, 20, 13, .026), (13, 60, 4, 31, 2, 17, .018)]):
            s.mecha([(a0, e0, .016), (a1, e1, .022), (a2, e2, .017), (a2 * 1.18, e2 - 14, .015)], [], w, .28, lambda t: np.interp(t, [0, .15, .55, .85, 1], [.45, .9, 1, .6, .03]))
        # mechones que enmarcan la cara y tapan las orejas
        for sg, az, el, w, zf in ((-1, 66, -2, .040, .035), (-1, 58, 6, .026, .085), (1, 67, -2, .038, .020), (1, 60, 4, .022, .10)):
            q = s.crn(sg * az, el - 14, .016); s.mecha([(12, 78, .016), (sg * az * .72, 42, .028), (sg * az, el + 10, .022)], [(q[0] * 1.03, q[1], q[2]), (q[0] * 1.02, q[1] - .004, (q[2] + zc + zf) / 2), (q[0] * .90, q[1] - .006, zc + zf)], w, .30, lambda t: np.interp(t, [0, .15, .5, .82, 1], [.4, .9, 1, .62, .03]), gira=-sg * 25)
        # pelitos sueltos
        for a, e, b in ((-30, 74, -75),):
            p0, p1 = s.crn(a, e, .020), s.crn(b, 30, .038); s.mecha([(a, e, .018), ((a + b) / 2, 62, .034), (b, 38, .040)], [], .006, .5)
        s.cierra_pelo(mats, largo=(zc + .03, zc - .12)); p = s.piezas[-1]; s.lineas_pelo(p)
        # gancho de estrella
        q = s.crn(38, 34, .036); n = unit(q - s.crc); s.estrella(q, n, .026)
    def lineas_pelo(s, p): pass
    def estrella(s, q, n, r):
        e1 = unit(np.cross((0, 0, 1), n)); e2 = np.cross(n, e1); V = [q + n * .007]; 
        for g in (0, 1):
            for i in range(10): a = math.pi / 2 + i * math.pi / 5 + .18; k = r * (1 if i % 2 == 0 else .50); V.append(q + (e1 * math.cos(a) + e2 * math.sin(a)) * k + n * (.002 if g == 0 else -.006))
        F = [(0, 1 + i, 1 + (i + 1) % 10, -1) for i in range(10)] + [(1 + i, 11 + i, 11 + (i + 1) % 10, 1 + (i + 1) % 10) for i in range(10)]; F = np.array(F); V = np.array(V)
        if normales(V, F)[0] @ n < 0: F = np.array([(a, c, b, -1) if d < 0 else (d, c, b, a) for a, b, c, d in F])
        W = np.zeros((21, NB), np.float32); W[:, s.HE] = 1; s._pieza('estrella', V, F, W, [toon('#FFD24A', '#D08A2C')], contorno=1.2, liso=False)
