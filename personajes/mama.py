"""MAMA de Xeno: adulta, alegre y metida en todo. Pelo castano ondulado con mechon canoso, aros dorados, lunar, saco rosado, delantal verde con corazon y bolsillo."""
from ropa import *
from bruno import Bruno
from mateo import redondel

class Mama(Vestido):
    nombre = 'mama'; encuadre = .46
    genero, nino, viejo, raza, peso = 'female', .05, .12, dict(caucasian=.5, african=.2, asian=.3), .30
    detalles = {'head/head-oval': .5, 'head/head-round': .3, 'nose/nose-scale-horiz-decr': .25, 'nose/nose-scale-vert-decr': .3, 'nose/nose-point-up': .25, 'neck/measure-neck-height-decr': .4, 'chin/chin-width-decr': .3, 'cheek/*-cheek-volume-incr': .4, 'cheek/*-cheek-bones-incr': .3, 'mouth/mouth-scale-horiz-decr': .15, 'mouth/mouth-upperlip-volume-decr': .5, 'mouth/mouth-lowerlip-volume-decr': .2, 'forehead/forehead-scale-vert-decr': .6}
    piel_luz, piel_som, labio, labio_som = '#DBA47C', '#9E6A72', '#C2605E', '#8E4052'
    iris, iris_som, ceja = '#6E8F3E', '#3F5A2C', '#4A2A20'
    ojo = dict(esc=1.40, kx=1.04, kz=1.62, hondo=.0045, iris=.82, sube=-.001); pestana = (.0021, .9); ceja_g = .0027; ceja_alto = 1.62; ceja_forma = [(-.62, -.02), (-.2, .32), (.35, .46), (.95, .08)]
    cabeza = 1.24; bota = (.060, .070, .092)
    base_x = {**Persona.base_x, 'ab': (.86, .86), 'abajo': (.92, .92), 'u': {'mouth-corner-puller': .75}}
    aro = Bruno.aro; PELO = ('#7C482C', '#40211F', '#A56A3C')
    def forma(s, c):
        for l, sg in (('l', 1), ('r', -1)): ce, R = s.E[l]; w = 1 - suave(NO[l], 15, 24); c.V[:, 2] += w * (c.V[:, 0] - ce[0]) * sg * .08; s._sobre(c.V, l)
    def lineas_cara(s, t):
        super().lineas_cara(t); t2 = Trazos('risa', s.piel_som); s.trazos.append(t2); L = lambda P, r, pf='fino': t.puntos(s.cara, *s.cara.proyecta([(x, -.4, z) for x, z in remuestrea(np.array(P), 9)], (0, 1, 0), 0.), r, pf, 20)
        for l, sg in (('l', 1), ('r', -1)):
            e = s.E[l][0]; L([(e[0] + sg * .030, e[2] + .003), (e[0] + sg * .036, e[2] + .006)], .0005); L([(e[0] + sg * .030, e[2] - .003), (e[0] + sg * .036, e[2] - .004)], .0005)
            z = s.c.V[BOCA][:, 2].mean(); t2.puntos(s.cara, *s.cara.proyecta([(x, -.4, q) for x, q in remuestrea(np.array([(sg * .029, z + .020), (sg * .035, z + .011), (sg * .036, z + .003)]), 9)], (0, 1, 0), 0.), .0009, 'fino', 20)
        z = s.c.V[BOCA][:, 2].mean(); s.calco(s.cara, redondel(.042, z + .006, .0019, 10), '#4A2420', alto=.0012, paso=.002)
    def vestir(s):
        super().vestir(); c = s.c; H = lambda b: c.H[HUESO[b]]; zc = H('neck01')[2]; zh = H('upperleg01.L')[2]; y = H('neck01')[1]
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
        s.zapatos((toon('#F4E7D6', '#B49CB0'), toon('#D9728C', '#93466E')), ancho=1.0, alto=.078, suela=.024, cordones=1)
    def pelo(s):
        P = s.PELO; mats = [toon(P[0], P[1], tercero=P[2], corte3=.955)]; zc = s.c.H[HUESO['neck01']][2]; rg = np.random.default_rng(8); s.gorra_pelo(lambda a: float(np.interp(abs(a), [0, 35, 60, 80, 100, 180], [34, 28, 16, 2, -14, -38])), .010, mats); pa = 16
        pf = lambda t: np.interp(t, [0, .1, .5, .85, 1], [.5, .9, 1, .72, .05])
        def onda(q, x1, dy, largo, fase, amp, n=9):
            """caida ondulada desde q"""
            o = []; d = unit(np.array([q[0], q[1] - s.crc[1], 0]))
            for t in np.linspace(.10, 1, n): z = q[2] - (q[2] - largo) * t; o.append((q[0] * (1 + (x1 - 1) * t) + d[0] * amp * math.sin(t * 7.6 + fase), q[1] + dy * t + d[1] * amp * math.sin(t * 7.6 + fase), z))
            return o
        for i, a in enumerate(np.linspace(92, 268, 10)): a = a if a <= 180 else a - 360; q = s.crn(a, 0, .030); s.mecha([(pa + a * .15, 80, .012), (a, 45, .030), (a, 0, .030)], onda(q, 1.10, .012, zc - .075 + rg.uniform(-.015, .015), i * .9, .018), .062, .42, pf, n=26, liso=5)
        for a in (150, 170, -170, -150): q = s.crn(a, -10, .012); s.mecha([(a, 40, .012), (a, -10, .012)], onda(q, 1.0, .004, zc - .02, 1., .004), .078, .30, pf, n=20, liso=4)      # relleno de la nuca
        for sg in (1, -1):
            for j, (az, w, x1, dy, l, f) in enumerate(((100, .058, 1.16, -.004, -.075, .4), (86, .058, 1.20, -.026, -.095, 1.4), (73, .050, 1.18, -.040, -.080, 2.3))): q = s.crn(sg * az, 2, .030); s.mecha([(pa + sg * 6, 80 - j * 5, .016), (sg * az * .78, 46, .036), (sg * az, 8, .032)], onda(q, x1, dy, zc + l, f, .018), w, .42, pf, n=28, liso=5, gira=-sg * 15 * j)
        for a1, e1, a2, e2, x1, w in ((-26, 42, -62, 4, .98, .050), (-16, 36, -52, 6, 0, .040), (-6, 32, -38, 13, 0, .030), (44, 42, 68, 2, 1.0, .046), (34, 34, 58, 8, 0, .034)):
            c_ = onda(s.crn(a2, e2 - 6, .022), 1.0, -.004, zc + .045, 1.2, .009, 6) if x1 else (); s.mecha([(14, 78, .016), (a1, e1, .028), (a2, e2, .020)], c_, w, .36, pf, n=24, liso=5)
        s.cierra_pelo(mats)
        s.mecha([(20, 76, .022), (32, 44, .036), (52, 12, .032)], onda(s.crn(58, 0, .034), 1.10, -.014, zc - .040, 1.0, .010), .030, .40, pf, n=28, liso=5); s.cierra_pelo([toon('#D9D3D8', '#9488A8')])
        for l, sg in (('l', 1), ('r', -1)):
            i, _ = morph(f'ears/{l}-ear-lobe-incr'); q = s.c.V[i]; q = q[q[:, 2].argmin()]; a = np.linspace(0, 2 * math.pi, 28, endpoint=False); g = .55 * sg; C = np.array([q + [sg * .008 + .016 * math.cos(t) * math.sin(abs(g)) * sg, -.012 - .016 * math.cos(t) * math.cos(g) * .3, -.018 + .018 * math.sin(t)] for t in a]); s.aro(C, .0024, ('#F5C443', '#B9772A'))
