"""MATEO: mejor amigo, corpulento, exagerado y gracioso. Gorro de lana morado con parche de pizza, rizos castanos, buzo celeste con pizza, caqui, tenis rojos."""
from xeno import Xeno
from ropa import *

def porcion(x, z, w, h, g=0.):
    """triangulo de pizza con borde redondo (punta abajo), girado g rad"""
    P = [(-w, h * .38)] + [(-w + 2 * w * t, h * .38 + h * .16 * math.sin(math.pi * t)) for t in np.linspace(.12, .88, 6)] + [(w, h * .38), (w * .52, -.12 * h), (0, -h * .62), (-w * .52, -.12 * h)]
    return [(x + a * math.cos(g) - b * math.sin(g), z + a * math.sin(g) + b * math.cos(g)) for a, b in P]
def redondel(x, z, r, n=12, k=1.): return [(x + r * math.cos(a), z + r * k * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]

class Mateo(Xeno):
    nombre = 'mateo'; encuadre = .66
    genero, nino, viejo, raza, peso = 'male', .35, 0, dict(caucasian=.35, african=.4, asian=.25), 1.0
    detalles = {'legs/measure-lowerleg-height-decr': .5, 'legs/measure-upperleg-height-decr': .5}
    piel_luz, piel_som = '#D29A72', '#91596A'
    R = .212; TR = .0056; K = 1.8; bota = (.072, .088, .116)
    CEJA = '#38201C'; gc = 1.75; IRIS = ('#96592F', '#FFDFB0'); eo = (.055, .085)
    base_x = {**Xeno.base_x, 'boca': 'dientitos'}
    PIZZA = ('#F7C948', '#C9702E', '#C4392F')
    def pizza(s, pieza, x, z, w, h, g=0., alto=.0022, r=.0010, **k):
        T = s.tr; s.calco(pieza, porcion(x, z, w, h, g), s.PIZZA[0], alto=alto, linea=1, r=r, trazos=T, paso=min(.008, w / 5), **k)
        R = lambda a, b: (x + a * math.cos(g) - b * math.sin(g), z + a * math.sin(g) + b * math.cos(g)); b0 = [R(-w * 1.06, h * .34)] + [R(-w + 2 * w * t, h * .33 + h * .13 * math.sin(math.pi * t)) for t in np.linspace(.1, .9, 6)] + [R(w * 1.06, h * .34), R(w * 1.06, h * .46)] + [R(-w + 2 * w * t, h * .47 + h * .18 * math.sin(math.pi * t)) for t in np.linspace(.9, .1, 6)] + [R(-w * 1.06, h * .46)]
        s.calco(pieza, b0, s.PIZZA[1], alto=alto * 1.35, linea=1, r=r, trazos=T, paso=min(.008, w / 5), **k)
        for a, b, q in ((-.34, .12, .20), (.32, .06, .19), (-.02, -.22, .17)): s.calco(pieza, redondel(*R(a * w, b * h), q * w), s.PIZZA[2], alto=alto * 1.25, linea=1, r=r * .7, trazos=T, paso=w / 8, **k)
    def vestir(s):
        Vestido.vestir(s); c = s.c; H = lambda b: c.H[HUESO[b]]; zc = H('neck01')[2]; zh = H('upperleg01.L')[2]
        cel = [toon('#74C2EE', '#3A78B4', tercero='#9AD8F8', corte3=.965), plano('#27598E')]; caq = [toon('#CDA86C', '#8A6550', tercero='#DFBF88', corte3=.965), plano('#5E4238')]
        zt = H('foot.L')[2] + .010; s.pant = s.pantalon(caq, zh + .08, zt, holgura=.010, pliegues=.009); s.arrugas_piernas(s.pant, zt, 1.2)
        s.buzo = b = s.torso('buzo', cel, zh + .020, holgura=.026, manga=.91, holg_manga=.021, pliegues=.013, grosor=.007, zcuello=zc - .030, rcuello=.082, escote=.05); s.arrugas_brazos(b, 1.25); V, F, Wp = b.ext
        for l in 'LR': d = unit(H(f'wrist.{l}') - H(f'lowerarm01.{l}')); an = b.an['puno' + l]; s.banda(f'puno {l}', V[an], Wp[an], d, .042, .80, .004, cel, costillas=3)
        an = b.an['bajo']; s.banda('cintura', V[an], Wp[an], (0, 0, -1), .058, .92, .008, cel, costillas=2, n=72)
        s.capucha(cel, zc - .004, .100, .092, .036, .036, .050, bolsa=1.15); y = H('neck01')[1]
        for sg in (1, -1): s.cordon([(sg * .036, y - .135, zc - .080), (sg * .038, y - .175, zc - .120), (sg * .035 + .004, y - .185, zc - .180 - .012 * sg)], .0046)
        s.pizza(b, 0, zc - .262, .060, .130, .12); s.bolsillo_canguro(b, zh + .040, .118, .100, toon('#69B7E6', '#3A78B4'))
        s.zapatos((toon('#D9402F', '#8C2434', tercero='#EE6A50', corte3=.965), toon('#F6F0EA', '#ABA0C6')), ancho=1.15, alto=.088, suela=.030, cordones=1); s.engrosa()
    def pelo(s):
        s.mor = mor = [toon('#7A4FC0', '#432A78', tercero='#9668DA', corte3=.95)]; cla = [toon('#A57BE4', '#6446A4', tercero='#BC98F2', corte3=.95)]; bo = lambda a: float(np.interp(abs(a), [0, 60, 100, 180], [35, 30, 13, -4])); G = dict(contorno=1.6, grueso=s.K)
        g = s.casco('gorro', bo, mor, .020, .050, **G); r = s.rodete('vuelta', bo, cla, .020, .018, .040, cos_=2, **G); n = 56
        for az in range(-150, 180, 30):                                    # tejido
            j = int(round((az + 180) / 360 * n)) % n; s.tr.puntos(g, [[i * n + j] for i in range(2, 13)], np.ones((11, 1)), .0016, 'fino', 40, .0004)
        # parche de pizza
        d = unit(s.dirp(26, 0) + [0, 0, .16]); q = s.crn(26, bo(26), .020) + d * .021; e1 = unit(np.cross((0, 0, 1), d)); e1 = e1 if e1[0] > 0 else -e1; e2 = np.cross(d, e1); e2 = e2 if e2[2] > 0 else -e2; k = 1.65; S = lambda P: [(x * k, z * k) for x, z in P]
        ps = lambda P, c_, g, l=1.: s.placa(S(P), q, e1, e2, d, c_, g, l); ps([(-.025, -.021), (.025, -.021), (.025, .021), (-.025, .021)], '#FFF0C8', .004, 2); ps(porcion(0, .0005, .0145, .030, .2), s.PIZZA[0], .0068, 1.2); ps(porcion(-.0012, .0098, .0145, .012, .2)[:8], s.PIZZA[1], .0084, 1.)
        for x, z in ((-.004, .003), (.005, .002), (.001, -.0065)): ps(redondel(x, z, .0026, 9), s.PIZZA[2], .0090, .5)
        # rizos
        cas = [toon('#6A3F2A', '#33191C', tercero='#8C5A38', corte3=.93)]; rg = np.random.default_rng(6)
        for e, m, paso, a0 in ((4, .016, 13, 72), (-12, .014, 13, 106), (-27, .010, 14, 112)):
            for sg in (1, -1):
                for a in np.arange(a0, 184, paso): s.rizo(sg * (a + rg.uniform(-3, 3)), min(e, bo(a) - 12) + rg.uniform(-2, 2), m, .024 + rg.uniform(-.003, .003), .034, 1.35, .036, rg.uniform(0, 6), sg)
        for a in (-60, -45, -30, -15, 0, 15, 30, 45, 60): s.rizo(a + rg.uniform(-2, 2), 26 - abs(a) * .09 + rg.uniform(-1.5, 1), .010, .019, .027, 1.3, .020, rg.uniform(0, 6), 1 if a > 0 else -1)
        s.cierra_pelo(cas, contorno=1.5, grueso=s.K * .8)
