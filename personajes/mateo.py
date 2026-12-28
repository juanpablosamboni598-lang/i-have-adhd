"""MATEO: mejor amigo, corpulento, exagerado y gracioso. Gorro de lana morado con parche de pizza, rizos castanos, buzo celeste con pizza, caqui, tenis rojos."""
from ropa import *

def porcion(x, z, w, h, g=0.):
    """triangulo de pizza con borde redondo (punta abajo), girado g rad"""
    P = [(-w, h * .38)] + [(-w + 2 * w * t, h * .38 + h * .16 * math.sin(math.pi * t)) for t in np.linspace(.12, .88, 6)] + [(w, h * .38), (w * .52, -.12 * h), (0, -h * .62), (-w * .52, -.12 * h)]
    return [(x + a * math.cos(g) - b * math.sin(g), z + a * math.sin(g) + b * math.cos(g)) for a, b in P]
def redondel(x, z, r, n=12, k=1.): return [(x + r * math.cos(a), z + r * k * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]

class Mateo(Vestido):
    nombre = 'mateo'; encuadre = .50; ancho_cuello = .085
    genero, nino, viejo, raza, peso = 'male', .35, 0, dict(caucasian=.35, african=.4, asian=.25), 1.0
    detalles = {'head/head-round': .8, 'head/head-fat-incr': .45, 'nose/nose-scale-horiz-incr': .3, 'nose/nose-scale-vert-decr': .4, 'nose/nose-point-up': .3, 'cheek/*-cheek-volume-incr': .7, 'chin/chin-height-decr': .3, 'mouth/mouth-scale-horiz-incr': .35, 'mouth/mouth-upperlip-volume-decr': .6, 'mouth/mouth-lowerlip-volume-decr': .3, 'neck/neck-double-incr': .25, 'forehead/forehead-scale-vert-decr': .6, 'legs/measure-lowerleg-height-decr': .5, 'legs/measure-upperleg-height-decr': .5}
    piel_luz, piel_som, labio, labio_som = '#C98E66', '#8A5562', '#A9605A', '#7A4250'
    iris, iris_som, ceja = '#4B2B1C', '#2A1812', '#38201C'
    ojo = dict(esc=1.42, kx=1.0, kz=1.75, hondo=.0045, iris=.92, sube=-.002); pestana = (.0021, 0); ceja_g = .0046; ceja_alto = 1.62; ceja_forma = [(-.62, .02), (-.2, .26), (.35, .36), (.95, -.02)]
    cabeza = 1.32; bota = (.072, .088, .116)
    base_x = {**Persona.base_x, 'ab': (.95, .95), 'u': {'mouth-corner-puller': .5}}
    PIZZA = ('#F7C948', '#C9702E', '#C4392F')
    def pizza(s, pieza, x, z, w, h, g=0., alto=.0022, r=.0010, **k):
        T = s.tr; s.calco(pieza, porcion(x, z, w, h, g), s.PIZZA[0], alto=alto, linea=1, r=r, trazos=T, paso=min(.008, w / 5), **k)
        R = lambda a, b: (x + a * math.cos(g) - b * math.sin(g), z + a * math.sin(g) + b * math.cos(g)); b0 = [R(-w * 1.06, h * .34)] + [R(-w + 2 * w * t, h * .33 + h * .13 * math.sin(math.pi * t)) for t in np.linspace(.1, .9, 6)] + [R(w * 1.06, h * .34), R(w * 1.06, h * .46)] + [R(-w + 2 * w * t, h * .47 + h * .18 * math.sin(math.pi * t)) for t in np.linspace(.9, .1, 6)] + [R(-w * 1.06, h * .46)]
        s.calco(pieza, b0, s.PIZZA[1], alto=alto * 1.35, linea=1, r=r, trazos=T, paso=min(.008, w / 5), **k)
        for a, b, q in ((-.34, .12, .20), (.32, .06, .19), (-.02, -.22, .17)): s.calco(pieza, redondel(*R(a * w, b * h), q * w), s.PIZZA[2], alto=alto * 1.25, linea=1, r=r * .7, trazos=T, paso=w / 8, **k)
    def vestir(s):
        super().vestir(); c = s.c; H = lambda b: c.H[HUESO[b]]; zc = H('neck01')[2]; zh = H('upperleg01.L')[2]
        cel = [toon('#74C2EE', '#3A78B4', tercero='#9AD8F8', corte3=.965), plano('#27598E')]; caq = [toon('#CDA86C', '#8A6550', tercero='#DFBF88', corte3=.965), plano('#5E4238')]
        zt = H('foot.L')[2] + .010; s.pant = s.pantalon(caq, zh + .08, zt, holgura=.010, pliegues=.009); s.arrugas_piernas(s.pant, zt, 1.2)
        s.buzo = b = s.torso('buzo', cel, zh + .020, holgura=.026, manga=.91, holg_manga=.021, pliegues=.013, grosor=.007, zcuello=zc - .030, rcuello=.082, escote=.05); s.arrugas_brazos(b, 1.25); V, F, Wp = b.ext
        for l in 'LR': d = unit(H(f'wrist.{l}') - H(f'lowerarm01.{l}')); an = b.an['puno' + l]; s.banda(f'puno {l}', V[an], Wp[an], d, .042, .80, .004, cel, costillas=3)
        an = b.an['bajo']; s.banda('cintura', V[an], Wp[an], (0, 0, -1), .058, .92, .008, cel, costillas=2, n=72)
        s.capucha(cel, zc - .004, .100, .092, .036, .036, .050, bolsa=1.15); y = H('neck01')[1]
        for sg in (1, -1): s.cordon([(sg * .036, y - .135, zc - .080), (sg * .038, y - .175, zc - .120), (sg * .035 + .004, y - .185, zc - .180 - .012 * sg)], .0046)
        s.pizza(b, 0, zc - .262, .060, .130, .12); s.bolsillo_canguro(b, zh + .040, .118, .100, toon('#69B7E6', '#3A78B4'))
        s.zapatos((toon('#D9402F', '#8C2434', tercero='#EE6A50', corte3=.965), toon('#F6F0EA', '#ABA0C6')), ancho=1.15, alto=.088, suela=.030, cordones=1)
    def pelo(s):
        s.mor = mor = [toon('#7A4FC0', '#432A78', tercero='#9668DA', corte3=.95)]; cla = [toon('#A57BE4', '#6446A4', tercero='#BC98F2', corte3=.95)]; bo = lambda a: float(np.interp(abs(a), [0, 60, 100, 180], [30, 24, 8, -6]))
        g = s.casco('gorro', bo, mor, .016, .030); r = s.rodete('vuelta', bo, cla, .016, .011, .024, cos_=2); n = 56
        for az in range(-150, 180, 30):                                    # tejido
            j = int(round((az + 180) / 360 * n)) % n; s.tr.puntos(g, [[i * n + j] for i in range(2, 13)], np.ones((11, 1)), .0010, 'fino', 40, .0004)
        # parche de pizza
        d = unit(s.dirp(24, 0) + [0, 0, .12]); h_ = r._bvh.ray_cast(Vector(s.crn(24, bo(24), .10)), Vector(-d)) if r._bvh else None; q = s.crn(24, bo(24), .016) + d * .013; e1 = unit(np.cross((0, 0, 1), d)); e1 = e1 if e1[0] > 0 else -e1; e2 = np.cross(d, e1); e2 = e2 if e2[2] > 0 else -e2
        ps = lambda P, c_, g, l=1.: s.placa(P, q, e1, e2, d, c_, g, l); ps([(-.025, -.021), (.025, -.021), (.025, .021), (-.025, .021)], '#FFF0C8', .003); ps(porcion(0, .0005, .0145, .030, .2), s.PIZZA[0], .0052, .7); ps([(x * 1.0, z) for x, z in porcion(-.0012, .0098, .0145, .012, .2)][:8] , s.PIZZA[1], .0066, .6)
        for x, z in ((-.004, .003), (.005, .002), (.001, -.0065)): ps(redondel(x, z, .0026, 9), s.PIZZA[2], .0070, .3)
        # rizos
        cas = [toon('#6A3F2A', '#33191C', tercero='#8C5A38', corte3=.93)]; rg = np.random.default_rng(6)
        for f, (e, m, paso, a0) in enumerate(((-4, .012, 13, 78), (-20, .010, 12, 84), (-36, .008, 12, 96), (6, .010, 14, 72))):
            for sg in (1, -1):
                for a in np.arange(a0, 184, paso): s.rizo(sg * (a + rg.uniform(-3, 3)), min(e, bo(a) - 13) + rg.uniform(-3, 3), m + .004, .0125 + rg.uniform(-.002, .002), .0165, 1.35, .020, rg.uniform(0, 6), sg)
        for a in (-52, -37, -22, -8, 6, 20, 35, 50, 64, -66): s.rizo(a + rg.uniform(-2, 2), 16 - abs(a) * .10 + rg.uniform(-2, 1), .008, .0110, .0145, 1.3, .016, rg.uniform(0, 6), 1 if a > 0 else -1)
        s.cierra_pelo(cas)
