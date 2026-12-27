"""SOFIA: adolescente dulce, lista y picara. Pelo negro largo y liso, gancho de estrella, saco lila abierto, blusa blanca, jean."""
from ropa import *

from xeno import Xeno

class Sofia(Xeno):
    """misma construccion que Xeno (bola lisa, rasgos de trazo): pelo, pestanas, iris verde y ropa propios"""
    nombre = 'sofia'; encuadre = .66
    genero, nino, viejo, raza, peso = 'female', .45, 0, dict(caucasian=.45, african=.15, asian=.4), -.15
    detalles = {'neck/neck-scale-horiz-decr': .35, 'legs/measure-upperleg-height-decr': .3}
    piel_luz, piel_som = '#F6D3B8', '#BD8C9C'
    R = .196; TR = .0052; K = 1.8; bota = (.050, .060, .080)
    PELO = ('#352C48', '#17111F', '#5A4C7C'); CEJA = '#241C2C'; gc = 1.15
    IRIS = ('#3FA873', '#CFF5DC'); orejas = False; pest = True; eo = (.056, .088)
    base_x = {**Xeno.base_x, 'boca': 'sonrisa', 'tam_boca': .85}
    def vestir(s):
        Vestido.vestir(s); c = s.c; H = lambda b: c.H[HUESO[b]]; zc = H('neck01')[2]; zh = H('upperleg01.L')[2]; k = 1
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
        for p in s.piezas:
            if p.m.cascos and p.m.cascos[-1][0] == 1.0 and p is not s.cara: p.m.cascos = [(1.4, 'FINO'), (s.K, 'GRUESO')]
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
    RAYA = -14
    def borde(s, az):
        """linea del pelo: pico en la raya y dos caidas limpias que enmarcan la cara"""
        return float(np.interp(az, [-180, -112, -84, -66, -44, -24, -14, -4, 14, 36, 56, 72, 88, 112, 180], [-34, -30, -20, -2, 17, 30, 40, 33, 24, 13, 1, -10, -22, -30, -34]))
    def pelo(s):
        P = s.PELO; mats = [toon(P[0], P[1], tercero=P[2], corte3=.955), plano(P[1])]; zc = s.c.H[HUESO['neck01']][2]; r = np.random.default_rng(3); ra = lambda a: float(r.uniform(-a, a))
        # casco de pelo liso, de una pieza
        n, m = 120, 26; A = np.linspace(-180, 180, n, endpoint=False); V = np.array([s.crn(a, 90 - (90 - s.borde(a)) * t, .010 + .020 * math.sin(math.pi * min(1, .25 + .75 * (1 - t)) / 2)) for t in np.linspace(0, 1, m) for a in A]); F = tubo_caras(m, n)
        if (normales(V, F) * (V - s.crc)).sum() < 0: F = F[:, ::-1]
        V, F, W, idm = espesa(V, F, solo(len(V), head=1.), .010); g = s._pieza('casco pelo', V, F, W, mats, idm=idm, contorno=1.6, grueso=s.K)
        t = Trazos('hebras', P[1]); s.trazos.append(t)
        def hebra(tz, a0, t0, a1, t1, g_):
            u = np.linspace(0, 1, 14); f = t0 + (t1 - t0) * u; c = (a0 + (a1 - a0) * u ** .8 + 180) / 3; i0, j0 = np.floor(f).astype(int), np.floor(c).astype(int); a, b = f - i0, c - j0; ix = lambda i, j: np.minimum(i, m - 1) * n + j % n
            tz.puntos(g, np.stack([ix(i0, j0), ix(i0 + 1, j0), ix(i0, j0 + 1), ix(i0 + 1, j0 + 1)], 1), np.stack([(1 - a) * (1 - b), a * (1 - b), (1 - a) * b, a * b], 1), g_, 'fino', 40, .0006)
        for a0, t0, a1, t1, g_ in ((-14, 5, -14, 23, .0017), (0, 7, 30, 23, .0014), (8, 5, 52, 22, .0014), (22, 4, 74, 21, .0013), (-30, 6, -46, 23, .0014), (-40, 4, -70, 21, .0013), (110, 5, 118, 22, .0013), (150, 5, 152, 22, .0013), (-165, 5, -166, 22, .0013), (-125, 5, -124, 22, .0013)): hebra(t, a0, t0, a1, t1, g_)
        # melena: cortina recta por detras y dos caidas por delante del hombro
        pf = lambda t: np.interp(t, [0, .1, .5, .88, 1], [.6, .9, 1, .86, .10])
        for az in np.linspace(96, 264, 11):
            a = az if az <= 180 else az - 360; q = s.crn(a, -6, .012); s.mecha([(a, 24, .000), (a, 8, .010), (a, -6, .012)], [(q[0] * 1.0, q[1], zc + .02), (q[0] * .97, q[1] * .92, zc - .12), (q[0] * .92 + ra(.005), q[1] * .84, zc - .27 + ra(.012))], .098, .30, pf, liso=8)
        for sg in (1, -1):
            for az, w, y1, x1, l in ((94, .086, .000, 1.0, .300), (82, .074, -.034, .98, .275), (72, .050, -.060, .95, .215)):
                q = s.crn(sg * az, -4, .016); s.mecha([(sg * az * .92, 26, .000), (sg * az, 10, .012), (sg * az, -4, .016)], [(q[0] * 1.02, q[1] * .8 + y1 * .3, zc + .05), (q[0] * x1, y1 - .050, zc - .06), (q[0] * x1 * .95, y1 - .062, zc - l * .75), (q[0] * x1 * .88, y1 - .060, zc - l)], w, .34, pf, liso=8, gira=-sg * (100 - az) * .8)
        s.cierra_pelo(mats[:1], largo=(zc + .02, zc - .14), contorno=1.6, grueso=s.K)
        q = s.crn(40, 34, .036); s.estrella(q, unit(q - s.crc), .046)
    def estrella(s, q, n, r):
        e1 = unit(np.cross((0, 0, 1), n)); e2 = np.cross(n, e1); V = [q + n * .007]; 
        for g in (0, 1):
            for i in range(10): a = math.pi / 2 + i * math.pi / 5 + .18; k = r * (1 if i % 2 == 0 else .50); V.append(q + (e1 * math.cos(a) + e2 * math.sin(a)) * k + n * (.002 if g == 0 else -.006))
        F = [(0, 1 + i, 1 + (i + 1) % 10, -1) for i in range(10)] + [(1 + i, 11 + i, 11 + (i + 1) % 10, 1 + (i + 1) % 10) for i in range(10)]; F = np.array(F); V = np.array(V)
        if normales(V, F)[0] @ n < 0: F = np.array([(a, c, b, -1) if d < 0 else (d, c, b, a) for a, b, c, d in F])
        W = np.zeros((21, NB), np.float32); W[:, s.HE] = 1; s._pieza('estrella', V, F, W, [toon('#FFD24A', '#D08A2C')], contorno=1.6, grueso=s.K, liso=False)
