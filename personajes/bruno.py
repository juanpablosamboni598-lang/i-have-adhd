"""BRUNO: rival presumido, en el fondo inseguro. Cresta rojo vino, lados rapados, curita, arete, chaqueta de cuero, camiseta con rayo, pantalon gris, botas."""
from xeno import Xeno
from ropa import *
from mateo import redondel

class Bruno(Xeno):
    nombre = 'bruno'; encuadre = .66
    genero, nino, viejo, raza, peso = 'male', .42, 0, dict(caucasian=.75, african=.1, asian=.15), -.05
    detalles = {'neck/neck-scale-horiz-incr': .1}
    piel_luz, piel_som = '#F4D0B4', '#B78A9E'
    R = .198; TR = .0054; K = 1.8; bota = (.062, .070, .092)
    CEJA = '#6A1630'; gc = 1.8; IRIS = ('#6FA3CF', '#DDF0FF'); eo = (.054, .080)
    base_x = {**Xeno.base_x, 'ab': (.62, .62), 'ceja': (.35, -.15), 'ceja_giro': (.1, .5), 'boca': 'picara'}
    CRESTA = ('#9A1B40', '#521033', '#C43B62')
    def curita(s):
        x, z, g, w, h = .262, -.165, .42, .060, .024; Ro = lambda a, b: (x + a * math.cos(g) - b * math.sin(g), z + a * math.sin(g) + b * math.cos(g))
        P = [Ro(-w - h * .7 * math.sin(a), h * math.cos(a)) for a in np.linspace(math.pi, 0, 7)] + [Ro(w + h * .7 * math.sin(a), h * math.cos(a)) for a in np.linspace(0, math.pi, 7)]
        s.en_cara(P, '#E9B27C', .0014, r=.0018); s.en_cara([Ro(-.020, -h), Ro(.020, -h), Ro(.020, h), Ro(-.020, h)], '#F6D9B0', .0022, r=.0010)
        for a, b in ((-.008, .009), (.008, .009), (-.008, -.009), (.008, -.009)): s.en_cara(redondel(*Ro(a, b), .0032, 7), '#A9744A', .0030, linea=0, paso=.003)
    def vestir(s):
        Vestido.vestir(s); c = s.c; H = lambda b: c.H[HUESO[b]]; zc = H('neck01')[2]; zh = H('upperleg01.L')[2]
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
        s.cinturon(zh + .075); s.engrosa()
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
        s.curita(); s.casco_liso('rapado', lambda a: float(np.interp(abs(a), [0, 26, 46, 66, 82, 100, 130, 180], [40, 34, 22, 8, -6, -8, -22, -30])), [toon('#A9808C', '#74506C')], .0022, 0, 0, contorno=0, grueso=0, sombra=False)
        P = s.CRESTA; mats = [toon(P[0], P[1], tercero=P[2], corte3=.955)]; rg = np.random.default_rng(2)
        pf = lambda t: np.interp(t, [0, .15, .45, .8, 1], [.55, .95, 1, .55, .03])
        for fila, (dx, w, h0) in enumerate(((0, .112, 1.0), (.042, .092, .84), (-.042, .092, .86))):
            for i, u in enumerate(np.linspace(0, 1, 9)):
                el = 52 + u * 140 + (0 if fila == 0 else 7); d = np.array([0, -math.cos(math.radians(el)), math.sin(math.radians(el))]); h = np.interp(u, [0, .15, .35, .6, .85, 1], [.17, .235, .25, .19, .11, .07]) * h0 * (1 + rg.uniform(-.08, .08)); b = s.crn(0 if d[1] < 0 else 180, math.degrees(math.asin(np.clip(d[2], -1, 1))), -.012) + [dx, 0, -abs(dx) * .22]
                lean = unit(np.array([dx * 7, d[1] * (.75 if d[1] > 0 else -.05), max(.12, d[2] + .20)])); fin = b + lean * h + np.array([rg.uniform(-.012, .012), .030 * (1 - u) + .010, 0]); mid = b + unit(lean + [dx * 5, -.26 * (1 - u) + .06, 0]) * h * .52
                s.mecha([], [b, mid, fin], w * (1 - .35 * u), .62, pf, liso=2)
        for a0, a1, e1, w in ((-7, -13, 25, .060), (7, 9, 28, .054), (0, -1, 22, .050)): s.mecha([(a0, 54, .004), ((a0 + a1) / 2, 42, .020), (a1, e1, .010)], [], w, .4, pf, liso=2)     # puntas sobre la frente
        s.cierra_pelo(mats, contorno=1.6, grueso=s.K)
        q = s.punto(94, -14) + [.020, -.004, -.040]; a = np.linspace(0, 2 * math.pi, 26, endpoint=False); s.aro(np.stack([np.full(26, q[0]), q[1] + .013 * np.cos(a), q[2] - .008 + .015 * np.sin(a)], 1), .0032, ('#E8E9F2', '#8E8DAE'))
