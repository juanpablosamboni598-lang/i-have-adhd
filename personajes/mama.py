"""MAMA de Xeno: adulta, alegre y metida en todo. Pelo castano ondulado con mechon canoso, aros dorados, lunar, saco rosado, delantal verde con corazon y bolsillo."""
from xeno import Xeno
from ropa import *
from mateo import redondel

class Mama(Xeno):
    nombre = 'mama'; encuadre = .66
    genero, nino, viejo, raza, peso = 'female', .05, .12, dict(caucasian=.5, african=.2, asian=.3), .30
    detalles = {}
    piel_luz, piel_som = '#EBC09C', '#A9767F'
    R = .200; TR = .0052; K = 1.8; bota = (.060, .070, .092)
    CEJA = '#4A2A20'; gc = 1.15; IRIS = ('#86A83F', '#EEF7C4'); orejas = False; pest = True; eo = (.054, .083)
    base_x = {**Xeno.base_x, 'boca': 'sonrisa'}; PELO = ('#7C482C', '#40211F', '#A56A3C')
    def vestir(s):
        Vestido.vestir(s); c = s.c; H = lambda b: c.H[HUESO[b]]; zc = H('neck01')[2]; zh = H('upperleg01.L')[2]; y = H('neck01')[1]
        ro = [toon('#E98DA6', '#A9527F', tercero='#F6ACC0', corte3=.965), plano('#7E3A62')]; je = [toon('#4F6C9E', '#2C3E70', tercero='#6885B6', corte3=.965), plano('#1E2A50')]; s.ver = ve = [toon('#3FA07C', '#22624F', tercero='#5CBB94', corte3=.95), plano('#184A3E')]
        zt = H('foot.L')[2] + .012; s.jean = s.pantalon(je, zh + .08, zt, holgura=.008, pliegues=.008); s.arrugas_piernas(s.jean, zt, 1.2)
        s.saco = sa = s.torso('saco', ro, zh - .010, holgura=.012, manga=.92, holg_manga=.013, pliegues=.010, grosor=.006, zcuello=zc - .004, rcuello=.064, escote=.03); s.arrugas_brazos(sa, 1.2); V, F, Wp = sa.ext
        for l in 'LR': d = unit(H(f'wrist.{l}') - H(f'lowerarm01.{l}')); an = sa.an['puno' + l]; s.banda(f'puno {l}', V[an], Wp[an], d, .036, .84, .004, ro, costillas=3)
        an = sa.an['bajo']; s.banda('cintura', V[an], Wp[an], (0, 0, -1), .040, .97, .004, ro, costillas=2, n=72); an = sa.an.get('cuello')
        if an is not None: s.banda('cuello', V[an], Wp[an], (0, 0, 1), .034, .88, .005, ro, costillas=2, n=56)
        # delantal: panel que cuelga del pecho y del talle
        zp = zc - .125; ztal = zh + .115; zb = zh - .215; an_ = lambda z: float(np.interp(z, [zb, ztal - .01, ztal + .025, zp], [.172, .136, .112, .088])); nz, nx = 34, 21; V = []
        for z in np.linspace(zp, zb, nz):
            for u in np.linspace(-1, 1, nx):
                x = u * an_(z); i, w = sa.proyecta([(x, -1, max(z, zh + .012))], (0, 1, 0), 0.); q = (sa.R[i[0]] * w[0][:, None]).sum(0); V.append((x, q[1] - .009 - .020 * suave(-z, -zh - .01, -zb) + .010 * suave(-z, -zh, -zb) * math.cos(u * 7.5 + .6), z))
        V = np.array(V).reshape(nz, nx, 3); Y = np.minimum.accumulate(V[:, :, 1], 0); V[:, :, 1] = np.where(V[:, :, 2] < ztal, V[:, :, 1] * .5 + Y * .5, V[:, :, 1]); V = V.reshape(-1, 3); q = (np.arange(nz - 1)[:, None] * nx + np.arange(nx - 1)).ravel(); F = np.stack([q, q + 1, q + nx + 1, q + nx], 1); F = F if normales(V, F).mean(0)[1] < 0 else F[:, ::-1]; V = alisa(V, F, 4)
        Wd = pesos_de(c, np.c_[V[:, 0], V[:, 1] + .03, V[:, 2]], quita=('upperarm01.L', 'upperarm01.R')); wl = c.peso_rama; k = suave(-V[:, 2], -zh, -zb); L_ = suave(V[:, 0], -.07, .07); Wd *= (1 - k)[:, None]; Wd[:, HUESO['root']] += k * .55; Wd[:, HUESO['upperleg01.L']] += k * .45 * L_; Wd[:, HUESO['upperleg01.R']] += k * .45 * (1 - L_)
        Va, Fa, Wa, idm = espesa(V, F, Wd, .004); s.del_ = de = s._pieza('delantal', Va, Fa, Wa, ve, idm=idm, sub=1)
        ln = Trazos('pespunte', '#BFE6CC'); s.trazos.append(ln)
        for sg in (1, -1):
            s.linea(de, [(sg * (an_(z) - .008), z) for z in np.linspace(zp - .01, ztal + .03, 6)], .0007, 'parejo', t=ln)
            P = [(sg * .072, y - .118, zp - .002), (sg * .072, y - .095, zc - .055), (sg * .066, y - .045, zc + .004), (sg * .050, y + .045, zc + .010), (sg * .030, y + .075, zc - .02)]; P = remuestrea(P, 24); N_ = P - np.array([0, y, zc - .10]); N_ /= np.linalg.norm(N_, axis=1, keepdims=True)
            I = []; Pq = []
            for p_, n_ in zip(P, N_):
                h = sa._bvh.ray_cast(Vector(p_ + n_ * .15), Vector(-n_)); Pq.append(np.array(h[0]) + n_ * .004 if h[0] is not None else p_)
            Pq = np.array(Pq); Vt = tubo(Pq, np.full(24, .0135), 8, N_, .28); Ft = tubo_caras(24, 8); Ft = Ft if (normales(Vt, Ft) * (Vt - np.repeat(Pq, 8, 0))).sum() > 0 else Ft[:, ::-1]; s._pieza('tirante', Vt, Ft, pesos_de(c, Vt, k=10), ve[:1], sub=1)
            s.linea(sa, [(sg * .150, ztal + .010), (sg * .19, ztal + .014)], .001) if False else None
            tt = np.radians(np.linspace(26, 178, 28)); Pq, N_ = [], []
            for a_ in tt:                                              # cinta que da la vuelta al talle
                n_ = np.array([sg * math.sin(a_), -math.cos(a_), 0]); o_ = np.array([0, y + .01, ztal + .004 + .006 * math.sin(a_)]); h = sa._bvh.ray_cast(Vector(o_ + n_ * .24), Vector(-n_), .24); Pq.append(np.array(h[0]) + n_ * (.0100 * suave(a_, .45, .85) - .006 * suave(a_, 1.0, 1.6) + .001) if h[0] is not None else o_ + n_ * .14); N_.append(n_)
            Pq, N_ = np.array(Pq), np.array(N_); Pq[1:-1] = (Pq[:-2] + Pq[2:] + 2 * Pq[1:-1]) / 4; Vt = tubo(Pq, np.full(28, .0125), 8, N_, .30); Ft = tubo_caras(28, 8); Ft = Ft if (normales(Vt, Ft) * (Vt - np.repeat(Pq, 8, 0))).sum() > 0 else Ft[:, ::-1]
            Wt = pesos_de(c, Vt - np.repeat(N_, 8, 0) * .02, quita=('upperarm01.L', 'upperarm01.R'), k=10); s._pieza('cinta', Vt, Ft, Wt, ve[:1], sub=1)
        s.linea(de, [(-an_(ztal) + .002, ztal + .004), (0, ztal - .002), (an_(ztal) - .002, ztal + .004)], .0009, 'parejo')
        co = lambda t: (16 * math.sin(t) ** 3 / 17, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17); s.calco(de, [(.026 * a, zp - .062 + .026 * b) for a, b in map(co, np.linspace(0, 2 * math.pi, 28, endpoint=False))], '#FFF3E2', alto=.002, linea=1, r=.0010, trazos=s.tr, paso=.005)
        bz = zh - .060; s.calco(de, [(-.075, bz - .055), (.075, bz - .055), (.080, bz + .045), (-.080, bz + .045)], '#000000', alto=.0028, mat=toon('#379070', '#22624F'), linea=1, r=.0010, trazos=s.tr, paso=.012); s.linea(de, [(-.076, bz + .034), (.076, bz + .034)], .0007, 'parejo', t=ln, sube=.004)
        for x, z in ((-.120, .02), (.125, -.03), (-.098, -.09)): s.linea(de, [(x, zh + z), (x * .97, zh + z - .05), (x * 1.0, zh + z - .095)], .0009, 'entra')
        s.zapatos((toon('#F4E7D6', '#B49CB0'), toon('#D9728C', '#93466E')), ancho=1.0, alto=.078, suela=.024, cordones=1); s.engrosa()
    def borde(s, az): return float(np.interp(az, [-180, -112, -88, -72, -56, -36, -14, 4, 14, 24, 44, 66, 84, 112, 180], [-34, -30, -20, -8, 3, 14, 25, 33, 41, 31, 17, -2, -18, -30, -34]))
    def pelo(s):
        P = s.PELO; mats = [toon(P[0], P[1], tercero=P[2], corte3=.955), plano(P[1])]; cana = [toon('#D9D3D8', '#9488A8'), plano('#9488A8')]; zc = s.c.H[HUESO['neck01']][2]; rg = np.random.default_rng(8)
        g = s.casco_liso('casco pelo', s.borde, mats, bombo=.028); t = Trazos('hebras', P[1]); s.trazos.append(t)
        for h in ((2, 5, -10, 23, .0016), (-8, 4, -32, 22, .0015), (-20, 4, -54, 22, .0014), (-40, 4, -76, 21, .0013), (56, 5, 74, 22, .0014), (110, 5, 118, 22, .0013), (150, 5, 152, 22, .0013), (-165, 5, -166, 22, .0013), (-125, 5, -124, 22, .0013)): s.hebra(g, t, *h)
        # mechon canoso: franja sobre el casco, de la raya hacia su izquierda
        f = lambda a: s.borde(a) + 1; s.casco_liso('cana', f, cana, m0=.016, bombo=.030, g=.008, az=(17, 44), t0=.10, n=14, m=22)
        pf = lambda t: np.interp(t, [0, .1, .5, .85, 1], [.6, .95, 1, .80, .10])
        def onda(q, x1, dy, largo, fase, amp, n=9):
            """caida ondulada desde q"""
            o = []; d = unit(np.array([q[0], q[1] - s.crc[1], 0]))
            for t in np.linspace(.10, 1, n): z = q[2] - (q[2] - largo) * t; w = amp * math.sin(t * 7.6 + fase) * min(1, t * 2.5); o.append((q[0] * (1 + (x1 - 1) * t) + d[0] * w, q[1] + dy * t + d[1] * w, z))
            return o
        for i, a in enumerate(np.linspace(98, 262, 10)): a = a if a <= 180 else a - 360; q = s.crn(a, -4, .014); s.mecha([(a, 24, .000), (a, 8, .010), (a, -4, .014)], onda(q, 1.0, -.030 if abs(a) > 130 else 0, zc - .10 + rg.uniform(-.012, .012), i * .8, .018), .104, .40, pf, n=26, liso=4)
        for sg in (1, -1):
            for az, w, x1, dy, l, fa in ((98, .092, 1.10, -.020, -.120, .4), (86, .086, 1.08, -.050, -.135, 1.2), (75, .058, 1.04, -.066, -.100, 2.0)): q = s.crn(sg * az, -4, .018); s.mecha([(sg * az * .92, 26, .000), (sg * az, 10, .012), (sg * az, -4, .018)], onda(q, x1, dy, zc + l, fa, .020), w, .42, pf, n=28, liso=4, gira=-sg * (100 - az) * .7)
        s.cierra_pelo(mats[:1], contorno=1.6, grueso=s.K)
        s.en_cara(redondel(.150, -.205, .0095, 12), '#4A2420', .0014, linea=0, paso=.003)                 # lunar
        for sg in (1, -1):                                                 # aros dorados
            q = s.punto(sg * 70, -27, .016); a = np.linspace(0, 2 * math.pi, 30, endpoint=False); e = unit(np.array([math.cos(math.radians(50)), sg * math.sin(math.radians(50)), 0])); s.aro(q + np.outer(np.cos(a) * .026, e) + np.outer(-.024 + .028 * np.sin(a), (0, 0, 1)), .0046, ('#F5C443', '#B9772A'))
