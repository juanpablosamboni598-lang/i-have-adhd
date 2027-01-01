"""VIDEO LARGO «¿Y si todas tus MENTIRAS se volvieran verdad?» (16:9). Guion y tiempos en largos/cinco_mentiras/. Motor: produccion/largo.py"""
import os
from base import *; import largo as G, movimiento as m, acabado as A, utileria as U, fondos as FO
from largo import P_, clip, actua, mano, letrero
from tizas import tr, circ, mono, fle, T_, Image, ImageDraw
R_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'largos', 'cinco_mentiras'); G.prende(R_ + '/guion.json', R_ + '/tiempos.json')
cuadro, acabado = G.cuadro, G.acabado; PA, CA, PT, HO = 'pasillo', 'cafe', 'patio', 'casa'
def prepara(ms):
    E = G.prepara(ms, {PA: lambda: FO.pasillo(13., 2.1, 3.1, -8.), CA: FO.cafeteria, PT: FO.patio, HO: FO.casa})
    E['cosas'] = dict(balon=U.balon_roto(), pizza=U.pizza(), lagri=U.Lagrimas(E['X']), florero=U.florero()); return E
o_ = lambda E, k: E['cosas'][k]
N = lambda k: f'narrador{k}'; ROJO, AMA = '#FF5F4A', '#FFD24A'
# ---------------------------------------------------------------- poses y objetos
PAL = ((.10, .62, -.05), (.9, -.2, -.6), (0, .1, 1), (0, 1, 0), 'abierta')
CARGA = ((-.02, .56, -.34), (.9, -.2, -.6), (-.35, .6, .5), (-.2, -.9, .4), 'agarra')      # algo en la mano, delante del pecho
COME = ((-.02, .52, -.26), (.9, -.2, -.5), (-.5, .3, .8), (-.2, -.9, .3), 'agarra')
RINDE = ((.12, .36, .02), (.9, -.2, -.6), (.1, .2, 1), (0, 1, 0), 'abierta')
SUJETA = ((.0, .86, .02), (.8, -.2, -.6), (0, 1, .1), (0, 0, -1), 'agarra')
PUNO = ((.34, .10, .46), (1, -.5, .1), (-.2, .3, 1), (0, 1, 0), 'puno')
ABRAZA = ((-.22, .62, -.28), (1, -.1, -.2), (-.95, .3, .05), (0, -1, 0), 'relajada')
SUELO = dict(z=-.62, pier=dict(L=((.12, .55, .60), 14), R=((.16, .62, .60), 14)))
BANCA = dict(z=-.34, pier=dict(L=((.02, .42, .34), 10), R=((.02, .40, .34), 10)))
def num(E, n, s, k=1., alfa=1., l='R', color='#D8321F', d=(0, 0, 0)):
    p = mano(E, n, l); w = aplica(E[n].M, f'wrist.{l}', E[n].c.H[HUESO[f'wrist.{l}']]); letrero(s, w * .40 + p * .60 + np.array(d), .104 * k * (.78 if n == 'S' else 1), color=color, borde='#FFF3DC', alfa=alfa)
def palma(n, a, b=None, en=.5, ex='susto', x=0, y=.5, cab=(6, 0, 0), ex2=None, **kw):
    """ensena la palma derecha con el numero a, que en la fraccion `en` se borra y pasa a b"""
    def f(E, u, t, d):
        s = d * en; actua(E, n, x, y, ex, t=t, u=u, d=d, br=dict(R=PAL), cab=cab, **(dict(cambia=(s + .1, ex2)) if ex2 else {}), **kw); q = clip((u - s) / .22)
        if b is None or u < s: num(E, n, a, 1.25 - .25 * m.suave(u, 0, .15))
        else: num(E, n, a, 1 + .5 * q, 1 - q); num(E, n, b, 1.6 - .6 * m.suave(u, s + .18, s + .36), clip((u - s - .18) / .1)) if b else None
    return f
def parpadea(a): return lambda E, u, t, d: (actua(E, 'X', 0, .5, 'susto', t=t, u=u, d=d, br=dict(R=PAL), cab=(8, 0, 0)), num(E, 'X', a, 1 + .10 * math.sin(u * 22), .55 + .45 * math.sin(u * 22)))
CMANO = ((-.14, .1, 1.33), .92, 2, 0, 60); CMANS = ((-.13, .1, 1.17), .92, 2, 0, 60)
def balon(n='B', l='R', letras=True, d=(.02, -.10, .05), giro=8): return lambda E, u, t, dd: (o_(E, 'balon').pon(mano(E, n, l, d), U.rot(0, 0, giro), .88), letrero('X y B', mano(E, n, l, d) + [0, -.13, .005], .052, giro=4, color='#2B2150', borde='#F7F1E5') if letras else None)
def pizza(n='M', l='R', k=1.15, d=(.02, -.06, .055)): return lambda E, u, t, dd: o_(E, 'pizza').pon(mano(E, n, l, d), U.rot(-22, 0, 12), k)
def junto(*F): return lambda E, u, t, d: [f(E, u, t, d) for f in F]
def lagri(E, u, t, d): o_(E, 'lagri').pon(t)
def flor(E, u, t, d): o_(E, 'florero').pon((1.55, 4.07, .76))
def acorrala(E, u, t, d):
    k = clip(m.gesto(u, .12, 5 / 30)); actua(E, 'X', -.62 - .06 * k, .9, 'susto', t=t, u=u, d=d, vuelta=42, esp=(-9 * k, 0, 0), cab=(-4, 0, 0), br=dict(L=RINDE, R=RINDE)); actua(E, 'B', .22 - .15 * k, .75, 'furia', t=t, u=u, d=d, vuelta=-55, esp=(10 * k, 0, 0), br=dict(L=SUJETA, R=((.25, .45, -.10), (.9, -.2, -.6), (-.1, .6, .5), (-.2, -.9, .4), 'agarra')), tarda=.05)
    balon(letras=False, d=(.05, -.1, .05))(E, u, t, d)
# ---------------------------------------------------------------- dibujos de tiza
def tacha(im, x, y, k, s=1, r=130):
    q = clip(k * 2); tr(im, [(x - r, y - r), (x - r + 2 * r * q, y - r + 2 * r * q)], 26, ROJO, s) if q > .05 else 0; q = clip(k * 2 - 1); tr(im, [(x + r, y - r), (x + r - 2 * r * q, y - r + 2 * r * q)], 26, ROJO, s) if q > .05 else 0; return im
def bola(im, x, y, r, s, roto=0):
    circ(im, x, y, r, r * (1 - .32 * roto), se=s, w=18); tr(im, [(x - r * .5, y - r * .6), (x - r * .25, y), (x - r * .5, y + r * .6)], 12, ROJO, s); tr(im, [(x + r * .5, y - r * .6), (x + r * .25, y), (x + r * .5, y + r * .6)], 12, ROJO, s); return im
def d_sello(im, u, d, s):
    im = mono(im, 470, 760, 'X', 'nada', 1.45, s); k = m.suave(u, .15, .45); x0, y0, x1, y1 = 760, 220, 760 + 880 * max(.05, k), 560; tr(im, [(x0, y0), (x1, y0), (x1, y1), (x0 + 90, y1), (x0 - 60, y1 + 70), (x0, y1 - 60), (x0, y0)], 18, se=s); im = T_(im, 'FUE MATEO', (1200, 390), 150, u - .35, giro=-2)
    w = u - d * .55; return A.tiza(im, 'VERDAD', (1200, 640), 200, giro=-9, color=ROJO, escala=1.7 - .7 * m.suave(w, 0, .12), alfa=clip(w / .06), rayas=8 if w < .4 else 0) if w > 0 else im
def d_gente(im, u, d, s):
    k = u > d * .25; im = mono(im, 560, 760, 'M', 'mal' if k else 'feliz', 1.5, s); im = T_(im, 'GENTE', (560, 210), 120, u, giro=-3, color='#8CC8F0'); tr(im, [(960, 200), (960, 900)], 8, '#8FA0D8', s)
    w = u - d * .5; bola(im, 1370, 700, 150, s, 1); im = T_(im, 'COSAS', (1370, 210), 120, w, giro=3); return T_(im, 'IGUAL', (1370, 930), 90, w - .5, color=AMA)
def d_recuerda(im, u, d, s):
    for i, x in enumerate((380, 670, 1250, 1540)): im = mono(im, x, 760, 'n', 'nada', 1.0, s + i); im = T_(im, '?', (x, 420), 130, u - .15 * i, color='#8FA0D8')
    im = mono(im, 960, 760, 'X', 'mal', 1.3, s); im = T_(im, '4', (960, 300), 230, u - d * .45, color=ROJO, rayas=7); return im
def d_cinco(im, u, d, s):
    for i in range(4): k = m.suave(u, .1 + .14 * i, .24 + .14 * i); x = 760 + 190 * i; tr(im, [(x, 330), (x - 12, 330 + 430 * k)], 32, se=s + i) if k > .03 else 0
    w = u - d * .42; k = m.suave(w, 0, .25); tr(im, [(570, 330), (558, 330 + 430 * k)], 38, ROJO, s) if k > .03 else 0; im = T_(im, '¿?', (560, 200), 170, w - .2, color=ROJO, rayas=8); return im
def d_reja(im, u, d, s):
    for x in range(900, 1180, 90): tr(im, [(x, 400), (x, 930)], 12, '#8FA0D8', s)
    for y in (430, 600, 770): tr(im, [(870, y), (1200, y)], 12, '#8FA0D8', s)
    k = m.suave(u, .9, d * .55); x = 560 + 800 * k; y = 760 - 1250 * k * (1 - k); im = mono(im, x, y, 'X', 'feliz' if k < .5 else 'mal', 1.15, s, brazos=math.sin(math.pi * k), cae=.5 * math.sin(math.pi * k)); w = u - d * .50; bola(im, x + 150, y + 20, 70, s, clip(w * 5))
    im = T_(im, 'RRRIP', (960, 170), 150, w, giro=-6, color='#7FD08A', rayas=8 if w < .4 else 0); return T_(im, 'PAF', (1560, 420), 150, u - d * .74, giro=8, color=ROJO, rayas=8)
def d_tres(im, u, d, s):
    for i, q in enumerate('BMX'): x = 480 + 480 * i; im = mono(im, x, 700, q, 'mal', 1.3, s + i); tacha(im, x, 660, clip((u - d * .42 - .28 * i) / .25), s)
    for i in range(4): k = clip((u - .1 - .12 * i) / .12); tr(im, [(810 + 100 * i, 170), (805 + 100 * i, 170 + 150 * k)], 22, AMA, s + i) if k > .03 else 0
    return im
def d_arregla(bien, mal):
    def f(im, u, d, s): a = u > d * .18; w = u - d * .5; im = mono(im, 600, 740, bien, 'feliz' if a else 'mal', 1.5, s, brazos=.8 * m.suave(u, d * .18, d * .3)); im = mono(im, 1320, 740, mal, 'mal', 1.5, s); circ(im, 600, 640, 300, 360, se=s, color='#7FD08A') if a else 0; return tacha(im, 1320, 680, clip(w / .3), s, 190)
    return f
FR = ('BRUNO ME ODIA', 'FUE MATEO', 'NO LO CONOZCO', 'ESTOY BIEN')
def d_borra(im, u, d, s):
    for i, f in enumerate(FR):
        w = u - d * (.62 - .17 * i); y = 220 + 200 * i; k = clip(w / .2); im = A.tiza(im, f, (960, y), 130, giro=(-2, 1.5)[i % 2], alfa=1 - .88 * clip((w - .2) / .3)); tr(im, [(480, y + 10), (480 + 960 * k, y - 10)], 30, ROJO, s) if .03 < k and w < .6 else 0
    return im
_f = R_ + '/foto.jpg'; FOTO = Image.open(_f).convert('RGB') if os.path.exists(_f) else Image.new('RGB', (1020, 580), '#9FD3EE'); CARAS = ((618, 433), (811, 449), (1019, 417))      # foto.jpg: cuadro fijo de esta misma produccion (largos/cinco_mentiras/foto.py)
def foto(modo='', gr=0):
    """la foto de primer grado: Xeno, Mateo y Bruno abrazados, y un hueco a la derecha"""
    def f(im, u, d, s):
        im = Image.new('RGB', im.size, '#D9B893' if not gr else '#8D8AA0'); im = A.pincel(im, .08); k = min(im.size) / 1080; D = ImageDraw.Draw(im); z = 1 + .035 * u / d; q = lambda x, y: ((960 + (x - 960) * z) * k, (540 + (y - 540) * z) * k); R = lambda a, b, c, e, co: D.rectangle([*q(a, b), *q(c, e)], fill=co)
        R(372, 122, 1572, 992, '#7E5A58'); R(350, 100, 1550, 970, '#1C142E'); R(360, 110, 1540, 960, '#A8683F'); R(410, 160, 1490, 910, '#FBF1DC'); a, b = q(440, 190), q(1460, 770); a, b = tuple(map(round, a)), tuple(map(round, b)); im.paste(FOTO.resize((b[0] - a[0], b[1] - a[1]), Image.LANCZOS), a); im = T_(im, 'PRIMER GRADO', q_(960, 842, z), 74, 9, color='#3A2A4E', borde='#FBF1DC')
        if modo == 'tres': [circ(im, *q_(x, y, z), 118, 135, se=s + i, color=AMA, w=12) for i, (x, y) in enumerate(CARAS) if u > d * (.05 + .25 * i)]
        if modo == 'bruno': tacha(im, *q_(*CARAS[0], z), clip((u - d * .35) / .3), s, 130)
        if modo in ('hueco', 'quien'): w = u - .15; [tr(im, [q_(1310 + 95 * math.cos(a), 520 + 190 * math.sin(a), z), q_(1310 + 95 * math.cos(a + .2), 520 + 190 * math.sin(a + .2), z)], 12, '#3A2A4E' if modo == 'hueco' else ROJO, s) for a in np.arange(0, 6.28, .42) if w > a * .06]
        if modo == 'quien': im = T_(im, '?', q_(1310, 520, z), 230, u - .45, color=ROJO, rayas=8)
        return A.haz(im, .10, x=.05)
    return f
q_ = lambda x, y, z: (960 + (x - 960) * z, 540 + (y - 540) * z)
def ojos(im, u, d, s):
    """ojos de tiza que se abren alrededor: todos te miran"""
    for i, (x, y, r) in enumerate(((250, 300, 46), (420, 560, 36), (230, 800, 42), (1660, 280, 44), (1500, 540, 36), (1690, 790, 46), (560, 210, 30), (1370, 200, 30))):
        k = clip((u - .08 * i) / .12)
        if k > .05: [(circ(im, x + e * r * 1.25, y, r, r * k, se=s + i, w=12), circ(im, x + e * r * 1.25 + (960 - x) / 960 * r * .35, y, r * .28, r * .28 * k, se=s, w=14)) for e in (-1, 1)]
    return im
CAMG = ((.0, .8, 1.25), 3.3, -4, -2, 60); VAC = dict(apaga=.62); TA = dict(tarde=1)
# ================================================================ 1 gancho
P_(N(1), -.15, PA, acorrala, ((-.28, .8, 1.28), 3.0, -4, -3, 60), quien='XB', foco=3, golpe=.18, va=.07)
P_('bruno1', -.12, PA, [('B', 0, .5, 'furia', dict(br=dict(R=CARGA), cab=(2, 0, -4)))], ('B', 'PM', -4, -2, .05), luego=balon(), foco=8, va=.07)
P_(N(2), -.12, PA, [('X', 0, .6, 'nervioso', dict(cab=(0, 0, 6), mira=lambda u, d: (.5 - 1.1 * m.suave(u, .7, .95), -.1)))], ('X', 'PP', -6, -2, .08), foco=11, va=.06)
P_('xeno1', -.15, PA, [('X', 0, .6, 'nervioso', dict(br=dict(L=((.35, .80, -.05), (.8, -.2, -.6), (.3, 1, 0), (0, 0, -1), 'senala')), tarda=.02, cab=(0, 0, -14), mira=(.7, 0)))], ('X', 'PM', 8, -3, .05), foco=8, golpe=.15)
P_(N(3), -.12, PA, [('M', .15, 2.2, 'feliz', dict(br=dict(R='agarra', L='saluda'), cab=lambda u, d: (0, 4 * math.sin(u * 6), 0))), ('X', -.95, .7, 'nervioso', dict(vuelta=150))], ((-.05, 1.6, 1.3), 3.6, 4, -2, 60), luego=pizza(), foco=3)
P_(N(3), 1.15, PA, [('M', 0, .6, 'feliz', dict(br=dict(R=CARGA), cambia=(.35, 'duda')))], ('M', 'PM', -6, -2, .0), luego=pizza(), foco=9)
P_('mateo1', -.25, PA, [('M', 0, .6, 'culpa', dict(cab=(10, 0, -6)))], ('M', 'PP', 6, 0, -.05), foco=11, va=.04)
P_(N(4), -.12, PA, [('X', 0, .6, 'duda', dict(cambia=(.7, 'susto'), cab=(0, 0, -6)))], ('X', 'PP', -8, -2, .08), foco=11, va=.08)
P_(N(4), 1.35, PA, [('M', 0, .6, 'culpa', dict(cab=(6, 0, 4), cambia=(.1, 'triste')))], ('M', 'PPP', 0, 0, 0), foco=12, va=.05)
P_(N(5), -.10, None, [], CAMG, dibujo=d_sello)
P_(N(6), -.12, PA, palma('X', '4', '3', .52), CMANO, quien='X', gris=1, foco=11, va=.08)
# ================================================================ 2 regla
P_(N(7), -.15, PA, lambda E, u, t, d: (actua(E, 'X', 0, .5, 'duda', t=t, u=u, d=d, cab=(18, 0, 8), mira=(-.4, -.9), br=dict(R=PAL, L=((-.18 + .05 * math.sin(u * 14), .66, -.14 + .02 * math.cos(u * 14)), (.9, -.2, -.6), (-.9, .3, .4), (0, -1, 0), 'relajada')))), ('X', 'PM', -6, 0, -.05), quien='X', foco=8, haz=.25)
P_(N(8), -.10, None, [], CAMG, dibujo=d_gente)
P_(N(9), -.10, None, [], CAMG, dibujo=d_recuerda)
P_(N(10), -.12, PA, [('B', .35, 1.3, 'furia', dict(vuelta=-140, camina=(.10, .55))), ('X', -.60, .5, 'triste', dict(vuelta=150))], ((0, 1.5, 1.25), 4.2, -2, -2, 60), foco=2, va=.02)
P_(N(10), 1.35, None, [], CAMG, dibujo=lambda im, u, d, s: T_(mono(mono(im, 760, 740, 'X', 'feliz', 1.5, s, brazos=.5), 1160, 740, 'B', 'feliz', 1.5, s + 1, brazos=.5), 'AYER', (960, 190), 150, u, color=AMA, giro=-3))
P_(N(11), -.12, PA, [('B', 0, .6, 'furia', dict(vuelta=-20, cab=(0, 0, 14), mira=(.4, 0)))], ('B', 'PP', 6, -1, -.05), foco=10, va=.05)
P_(N(11), .95, PA, [('X', 0, .6, 'triste', dict(cab=(4, 0, 8), mira=(.3, -.2)))], ('X', 'PP', -6, -1, .10), foco=11, va=.05)
# ================================================================ 3 cafeteria
P_(N(12), -.15, CA, [('B', .45, .8, 'malo', dict(br=dict(R=COME), vuelta=-22)), ('M', -.55, .9, 'triste', dict(vuelta=18))], ((-.02, .8, 1.25), 3.7, 3, -2, 60), luego=pizza('B', k=1.2), foco=2)
P_(N(12), 1.75, CA, [('B', 0, .6, 'malo', dict(br=dict(R=COME), cab=(4, 0, -4), extra=dict(mandibula=8)))], ('B', 'PM', -6, -2, .05), luego=pizza('B', k=1.1), foco=8)
P_('mateo2', -.15, CA, [('M', 0, .6, 'culpa', dict(br=dict(L='manos', R='manos'), cab=(12, 0, -6)))], ('M', 'PM', 6, 1, -.05), foco=8, va=.04)
P_(N(13), -.12, CA, [('X', 0, .5, 'nervioso', dict(cab=(4, 0, 10), mira=(.5, -.2)))], ('X', 'PP', -8, -2, .10), foco=11)
P_(N(14), -.15, CA, [('X', 0, .5, 'culpa', dict(cab=lambda u, d: (4 + 12 * m.suave(u, .1, .5), 0, 4)))], ('X', 'PPP', 0, 0, 0), foco=12, va=.04)
P_('bruno2', -.15, CA, [('B', .35, .8, 'malo', dict(br=dict(L=((.05, .55, .05), (.8, -.2, -.6), (.5, .8, .1), (0, 0, -1), 'senala')), vuelta=-20, cab=(0, 0, -8))), ('M', .95, 1.3, 'triste', dict(vuelta=-20)), ('X', -.75, .6, 'nervioso', dict(vuelta=40))], ((.05, .9, 1.28), 3.5, 0, -2, 60), foco=2)
P_(N(15), -.12, CA, [('X', 0, .5, 'susto', dict(cab=(0, 0, 0), mira=lambda u, d: (.8 * math.sin(u * 6), 0)))], ('X', 'PM', 0, -4, 0), foco=10, gris=1, encima=ojos, va=.12)
P_(N(16), -.12, CA, [('M', 0, .6, 'feliz', dict(cab=(0, 0, -6), br=dict(R='pecho')))], ('M', 'PM', 8, -1, -.05), foco=9, haz=.25, va=.04)
P_(N(16), 1.0, CA, [('M', 0, .6, 'amor', dict(cab=(-2, 3, -4)))], ('M', 'PPP', 4, 0, 0), foco=12, va=.04)
P_('xeno2', -.55, CA, [('X', 0, .5, 'culpa', dict(cab=(6, 0, -10), mira=(-.6, -.6)))], ('X', 'PPP', -4, 0, 0), foco=12, va=.05)
P_('xeno2', .95, CA, palma('X', '3', '2', .45), CMANO, quien='X', gris=1, foco=11, va=.06)
P_('mateo3', -.35, CA, [('M', 0, .6, 'duda', dict(cab=(2, 8, -4), cambia=(.9, 'feliz')))], ('M', 'PP', 6, -1, -.05), foco=11, va=.03)
P_(N(17), -.15, CA, [('X', -.55, .7, 'triste', dict(vuelta=40)), ('M', .55, .8, 'duda', dict(vuelta=-40, br=dict(R='tiende')))], ((0, .75, 1.3), 3.0, 0, -1, 60), foco=5, va=.03)
P_(N(17), 1.45, CA, [('X', 0, .5, 'llora', dict(cab=(4, 0, 6), mira=(.3, 0)))], ('X', 'PP', -6, -1, .05), luego=lagri, foco=11, va=.05)
P_('sofia1', -.15, CA, [('X', -.35, .5, 'triste', dict(cambia=(.5, 'susto'))), ('S', .42, 1.35, 'serio', dict(br=dict(R='atras')))], ((0, .8, 1.38), 2.6, 0, -1, 60), foco=6, va=.05)
P_(N(18), -.12, CA, [('S', 0, .6, 'serio', dict(cab=(0, 0, -4), cambia=(1., 'dulce')))], ('S', 'PP', 6, -1, -.05), foco=11, va=.04)
P_(N(19), -.12, CA, [('S', .45, 1.4, 'serio', dict(vuelta=160, camina=(.12, .6))), ('X', -.55, .6, 'duda', dict(vuelta=140))], ((0, 1.4, 1.25), 3.9, -2, -2, 60), foco=2, va=.02)
P_(N(19), 1.25, CA, [('X', 0, .5, 'duda', dict(cab=(0, 0, 12), mira=(.6, 0), cambia=(.5, 'susto')))], ('X', 'PPP', -4, -1, 0), foco=12, va=.07)
# ================================================================ 4 casa
P_(N(20), -.15, HO, [('X', -.55, 2.4, 'triste', dict(vuelta=165, cab=(-6, 0, 0)))], ((.35, 2.9, 1.45), 3.6, 4, 0, 60), luego=flor, foco=1, tarde=.7)
P_(N(20), 1.15, None, [], CAMG, dibujo=foto())
P_(N(21), -.10, None, [], CAMG, dibujo=foto('tres'))
P_(N(22), -.10, None, [], CAMG, dibujo=foto('hueco'))
P_(N(22), 1.35, HO, [('X', 0, 1.0, 'duda', dict(cab=(0, 8, 6), mira=(.2, .3)))], ('X', 'PP', -8, -1, .08), foco=10, tarde=.7)
P_('mama1', -.15, HO, [('A', .55, 1.5, 'feliz', dict(vuelta=-24, br=dict(R='pecho'), cab=(4, 6, 0))), ('X', -.50, .8, 'triste', dict(vuelta=30))], ((.05, 1.1, 1.32), 3.1, 2, -1, 60), luego=flor, foco=3, tarde=.7)
P_('mama1', 1.35, HO, [('A', 0, 1.0, 'triste', dict(cab=(4, 8, -6), mira=(-.3, -.1)))], ('A', 'PP', 6, 0, -.05), foco=10, tarde=.7, va=.04)
P_(N(23), -.12, HO, [('X', 0, 1.0, 'triste', dict(cambia=(1.1, 'feliz'), cab=(4, 0, 4)))], ('X', 'PM', -6, -1, .0), foco=8, tarde=.7)
P_(N(23), 1.75, HO, [('X', 0, 1.0, 'feliz', dict(cab=(0, 0, 4), extra=dict(ceja=(.35, .35), ceja_giro=(-.9, -.9))))], ('X', 'PPP', 0, 0, 0), foco=12, tarde=.7, va=.07)
P_('xeno3', -.15, HO, [('X', 0, 1.0, 'feliz', dict(cab=(2, 0, 8), mira=(.5, 0), extra=dict(ceja=(.35, .35), ceja_giro=(-.9, -.9))))], ('X', 'PP', -8, -1, .05), foco=11, tarde=.7, va=.03)
P_(N(24), -.15, HO, parpadea('2'), CMANO, quien='X', foco=11, gris=1, va=.10)
P_(N(25), -.15, HO, [('X', 0, 1.0, 'susto', dict(cambia=(.9, 'vacio'), cab=(0, 0, 0)))], ('X', 'PP', 0, -1, 0), foco=11, tarde=.7, apaga=lambda u, d: .62 * m.suave(u, .35, 1.4), va=.07)
P_(N(26), -.12, HO, [('X', 0, 1.0, 'vacio', dict(quieto=True))], ('X', 'PM', -6, -1, .05), foco=8, va=.02, **VAC)
P_(N(26), 1.75, HO, [('X', 0, 1.0, 'vacio', dict(quieto=True))], ('X', 'PPP', 6, 0, 0), foco=12, va=.03, **VAC)
def abrazo(E, u, t, d): k = m.suave(u, 0, .5); actua(E, 'X', -.16, .70, 'vacio', t=t, u=u, d=d, quieto=True); actua(E, 'A', .30, .66, 'amor', t=t, u=u, d=d, vuelta=-52, esp=(8 * k, 0, 0), cab=(4, 10, 14), br=dict(L=ABRAZA, R=ABRAZA)); flor(E, u, t, d)
P_(N(27), -.12, HO, abrazo, ((.05, .7, 1.30), 2.7, 2, -1, 60), quien='XA', foco=4, va=.04, **VAC)
P_(N(27), 1.15, HO, abrazo, ((.06, .6, 1.50), 1.7, -4, 0, 60), quien='XA', foco=9, va=.04, **VAC)
P_('mama2', -.15, HO, [('A', 0, 1.0, 'amor', dict(cab=(2, 6, -4)))], ('A', 'PP', 4, 0, 0), foco=10, va=.04, **VAC)
P_(N(28), -.35, HO, palma('X', '2', '1', .40, 'vacio'), CMANO, quien='X', foco=11, va=.05, **VAC)
# ================================================================ 5 falta una
def solo(E, u, t, d): actua(E, 'M', 1.75, 2.62, 'triste', t=t, u=u, d=d, **BANCA, br=dict(L=((-.05, .62, -.52), (.9, -.2, -.5), (-.5, .8, .1), (0, 0, -1), 'relajada'), R=((-.05, .62, -.52), (.9, -.2, -.5), (-.5, .8, .1), (0, 0, -1), 'relajada')), cab=(12, 0, 0))
P_(N(29), -.15, CA, solo, ((1.75, 2.2, 1.10), 3.1, -2, 2, 60), quien='M', foco=1, va=.04, **VAC)
P_(N(29), 1.15, CA, solo, ((1.75, 2.5, 1.20), 1.5, 4, 2, 60), quien='M', foco=6, va=.04, **VAC)
P_(N(30), -.12, CA, junto(solo, lambda E, u, t, d: actua(E, 'X', .75, 1.9 - .55 * u, 'vacio', t=t, u=u, d=d, camina=(0, -.0001))), ((1.15, 2.0, 1.25), 4.0, -3, -1, 60), quien='MX', foco=1, va=.0, **VAC)
P_(N(30), 1.45, CA, [('X', 0, 1.4, 'vacio', dict(camina=(0, -.5)))], ('X', 'PM', -5, -2, .05), foco=8, sigue=1, va=.0, **VAC)
P_(N(31), -.12, CA, [('X', 0, .5, 'vacio', dict(quieto=True))], ('X', 'PPP', 0, 0, 0), foco=12, va=.06, **VAC)
P_('sofia2', -.15, PA, [('S', .48, .7, 'serio', dict(vuelta=-38, br=dict(L='tiende'))), ('X', -.48, .7, 'vacio', dict(vuelta=38, quieto=True))], ((0, .7, 1.36), 2.9, 0, -1, 60), foco=4, va=.05, **VAC)
P_('xeno4', -.15, PA, [('X', 0, .6, 'vacio', dict(cab=(0, 0, 12), mira=(.5, 0)))], ('X', 'PP', -8, -1, .08), foco=11, va=.02, **VAC)
P_('sofia3', -.15, PA, [('S', 0, .6, 'serio', dict(cab=(2, 0, -8), mira=(-.4, 0)))], ('S', 'PPP', 6, -1, 0), foco=12, va=.06, **VAC)
P_(N(32), -.12, PA, [('S', 0, .5, 'triste', dict(br=dict(R=PAL), tarda=.35, cab=(4, 0, -4)))], ('S', 'PM', 0, -1, 0), foco=9, va=.05, **VAC)
P_(N(32), 1.05, PA, palma('S', '0', ex='triste'), CMANS, quien='S', gris=1, foco=11, va=.06)
P_('sofia4', -.15, PA, [('S', .36, .7, 'serio', dict(vuelta=-28, br=dict(R=PAL))), ('X', -.50, .7, 'vacio', dict(vuelta=34, quieto=True))], ((-.05, .7, 1.40), 2.4, 2, -1, 60), foco=6, va=.05, luego=lambda E, u, t, d: num(E, 'S', '0'), **VAC)
P_(N(33), -.12, PA, [('X', 0, .6, 'vacio', dict(cambia=(1.3, 'duda')))], ('X', 'PPP', 0, -1, 0), foco=12, va=.07, **VAC)
P_(N(34), -.10, None, [], CAMG, dibujo=d_cinco)
P_(N(35), -.15, HO, [('X', -.35, .9, 'culpa', dict(br=dict(R='pecho'), cab=(8, 0, -6))), ('A', .75, 1.5, 'furia', dict(vuelta=-26, br=dict(L='cadera', R='cadera')))], ((.10, 1.1, 1.28), 3.5, 2, -1, 60), luego=flor, noche=1, foco=2, destello=1, sol=(.5, -.8, -.6))
P_('mama3', -.12, HO, [('A', 0, 1.0, 'furia', dict(br=dict(L='cadera', R='dedo'), cab=(2, 0, -6), mira=(-.3, -.2)))], ('A', 'PM', 6, 0, -.05), foco=8, noche=.6)
P_(N(36), -.10, None, [], CAMG, dibujo=d_reja)
P_('xeno5', -.15, HO, [('X', 0, 1.0, 'nervioso', dict(cab=(4, 0, -10), mira=lambda u, d: (-.7, -.5 + .7 * m.suave(u, .6, .9))))], ('X', 'PP', -6, 0, .05), foco=10, noche=.6, va=.05)
P_(N(37), -.12, HO, [('A', .60, 1.5, 'triste', dict(vuelta=-22, br=dict(R='pecho'))), ('X', -.50, .9, 'culpa', dict(vuelta=-20, cab=(10, 0, 0)))], ((.05, 1.1, 1.32), 3.2, -2, -1, 60), luego=flor, foco=3, noche=.6)
P_(N(38), -.10, None, [], CAMG, dibujo=foto('bruno'))
P_(N(38), 1.55, PA, [('X', 0, .6, 'vacio', dict(quieto=True))], ('X', 'PPP', 0, -1, 0), foco=12, va=.06, **VAC)
# ================================================================ 6 la ultima (patio, junto a la reja)
RX, RY = 2.9, 8.7
def reja(pu=0, ex='furia', exm='culpa', baja=0, suelta=0):
    def f(E, u, t, d):
        q = pu(u, d) if callable(pu) else pu; s = suelta(u, d) if callable(suelta) else suelta; R = tuple(m.lerp(a, b, clip(q)) if isinstance(a, tuple) else (b if q > .5 else a) for a, b in zip(((.14, .30, -.60), (.9, -.5, -.2), (-.1, .8, .2), (-.9, 0, -.2), 'relajada'), PUNO)); L = tuple(m.lerp(a, b, clip(s)) if isinstance(a, tuple) else (b if s > .5 else a) for a, b in zip(SUJETA, ((.15, .42, -.50), (.8, -.3, -.5), (0, .9, -.3), (-.9, 0, -.2), 'abierta')))
        actua(E, 'B', RX + .32 + .12 * s, RY - .35, ex, t=t, u=u, d=d, vuelta=-62, esp=(10 - 10 * s, 0, 0), br=dict(L=R, R=L)); actua(E, 'M', RX - .35, RY, exm, t=t, u=u, d=d, vuelta=38, esp=(-7 + 7 * s, 0, 0), cab=(-4, 0, 0))
    return f
CR = ((RX - .02, RY - .2, 1.28), 3.1, 0, -2, 60)
P_(N(39), -.15, PT, reja(), ((RX - .1, RY - .3, 1.2), 4.4, -6, -2, 60), quien='BM', foco=1, golpe=.15, va=.07, **VAC)
P_('bruno3', -.12, PT, [('B', RX, RY - 1, 'furia', dict(cab=(4, 0, -4), esp=(8, 0, 0)))], ('B', 'PP', 8, -2, -.05), foco=9, va=.08, **VAC)
P_(N(40), -.12, PT, reja(exm='llora'), CR, quien='BM', foco=3, va=.05, **VAC)
P_(N(40), 1.15, PT, [('M', RX, RY - 1, 'culpa', dict(cab=(8, 0, 4), extra=dict(ab=(0, 0))))], ('M', 'PP', -6, 0, .0), foco=10, va=.05, **VAC)
P_(N(41), -.12, PT, [('X', RX - .4, 5.6, 'vacio', dict(quieto=True))], ((RX - .2, 5.8, 1.25), 3.2, -4, -2, 60), foco=3, va=.05, **VAC)
P_(N(41), 1.15, PT, [('X', RX, 5.6, 'vacio', dict(cambia=(1.3, 'duda'), cab=(8, 0, -4), mira=(-.2, -.6)))], ('X', 'PP', -6, 0, .05), foco=10, va=.05, **VAC)
P_(N(42), -.10, None, [], CAMG, dibujo=d_tres)
P_(N(43), -.12, PT, reja(lambda u, d: m.gesto(u, .10, 6 / 30)), CR, quien='BM', foco=3, golpe=.25, va=.08, **VAC)
P_(N(43), 1.45, PT, palma('X', '1', ex='vacio', x=RX, y=5.6), ((RX - .14, 5.2, 1.33), .92, 2, 0, 60), quien='X', foco=9, va=.06, **VAC)
P_(N(44), -.10, None, [], CAMG, dibujo=d_arregla('M', 'B'))
P_(N(45), -.10, None, [], CAMG, dibujo=d_arregla('B', 'M'))
P_(N(46), -.12, PT, [('X', RX, 5.6, 'duda', dict(cab=(2, 0, 0), mira=lambda u, d: (.7 * math.sin(u * 5), 0), cambia=(1.5, 'firme')))], ('X', 'PPP', 0, -1, 0), foco=12, va=.08, **VAC)
P_('xeno6', -1.0, PT, reja(1.), ((RX, RY - .2, 1.35), 2.6, 4, -3, 60), quien='BM', foco=4, va=.06, **VAC)
P_('xeno6', -.15, PT, [('X', RX, 5.6, 'vacio', dict(quieto=True))], ('X', 'PP', 0, -2, 0), foco=10, va=.05, **VAC)
P_(N(47), -.25, PT, palma('X', '1', '0', .45, 'vacio', x=RX, y=5.6), ((RX - .14, 5.2, 1.33), .92, 2, 0, 60), quien='X', gris=1, foco=9, va=.05)
P_(N(48), -.10, None, [], CAMG, dibujo=d_borra)
P_(N(49), -.12, PT, reja(lambda u, d: 1 - m.suave(u, .3, .9), 'duda', 'duda', suelta=lambda u, d: m.suave(u, .4, 1.0)), CR, quien='BM', foco=3, va=.04, apaga=lambda u, d: .62 * (1 - m.suave(u, .1, 1.2)), haz=.2)
P_(N(50), -.12, PT, [('M', RX, RY - 1, 'culpa', dict(cab=(4, 0, 0), cambia=(.6, 'feliz')))], ('M', 'PP', -4, -1, 0), foco=10, va=.04, haz=.25)
P_(N(51), -.15, PT, [('X', RX, 5.6, 'vacio', dict(cambia=(.9, 'llora'), cab=(4, 0, 0)))], ('X', 'PP', 0, -1, 0), luego=lambda E, u, t, d: lagri(E, u, t, d) if u > 1.1 else None, foco=10, va=.06, apaga=lambda u, d: .62 * (1 - m.suave(u, .5, 1.3)), haz=.25)
P_('bruno4', -.15, PT, [('B', RX + .5, 5.9, 'triste', dict(vuelta=-32, br=dict(L='tiende'), cab=(4, 0, 0))), ('X', RX - .45, 5.6, 'llora', dict(vuelta=14, cab=(8, 0, 0)))], ((RX, 5.7, 1.32), 2.9, 0, -1, 60), luego=lagri, foco=4, va=.05, haz=.2)
P_('bruno4', 1.0, PT, [('B', RX, 5.6, 'triste', dict(cab=(4, 6, -6), mira=(-.4, 0)))], ('B', 'PP', 6, -1, -.05), foco=10, va=.03)
P_('mateo4', -.15, PT, [('M', RX - .3, RY - .5, 'duda', dict(**SUELO, br=dict(R='cabeza'), cab=(-4, 6, 6)))], ((RX - .3, RY - .7, .78), 2.7, -4, 4, 60), foco=3, va=.03)
# ================================================================ 7 la verdad
P_('bruno5', -.15, PT, [('B', RX, 5.6, 'duda', dict(br=dict(R=CARGA), cab=(10, 0, -4), mira=(-.2, -.6)))], ('B', 'PM', -4, -2, .05), luego=balon(), foco=7, va=.07, haz=.2)
P_(N(52), -.12, PT, [('X', RX, 5.6, 'duda', dict(cab=(10, 0, -6), mira=(-.3, -.8)))], ('X', 'PM', -6, -1, -.05), foco=7, va=.04)
P_(N(52), 1.95, PT, palma('X', '0', '5', .32, 'susto', x=RX, y=5.6), ((RX - .14, 5.2, 1.33), .92, 2, 0, 60), quien='X', gris=1, foco=9, va=.06)
P_(N(53), -.12, PT, [('X', RX, 5.6, 'nervioso', dict(mira=lambda u, d: (-.8 + 1.5 * m.suave(u, .5, .8), 0), cab=(0, 0, 4)))], ('X', 'PPP', 0, -1, 0), foco=12, va=.05)
P_(N(53), 1.35, PT, [('S', RX + .1, 6.6, 'serio', dict(br=dict(R='atras'), cab=(0, 0, -4)))], ((RX, 6.5, 1.25), 3.0, 4, -1, 60), foco=3, va=.06)
P_('xeno7', -.45, PT, [('X', RX, 5.6, 'nervioso', dict(cab=(4, 0, 8), mira=(.4, 0), cambia=(.5, 'triste')))], ('X', 'PP', -6, -1, .05), foco=10, va=.03)
def piso(E, u, t, d): o_(E, 'balon').pon((RX + .05, 4.6, .10), U.rot(0, 0, 12), 1.1); letrero('X y B', (RX + .04, 4.43, .11), .062, giro=4, color='#2B2150', borde='#F7F1E5')
P_(N(54), -.12, PT, lambda E, u, t, d: piso(E, u, t, d), ((RX, 4.6, .22), 1.35, -6, 12, 60), quien='', foco=3, va=.05)
def tres(E, u, t, d): actua(E, 'X', RX, 5.5, 'dulce', t=t, u=u, d=d, **SUELO, cab=(0, 0, 6)); actua(E, 'B', RX - .85, 5.6, 'feliz', t=t, u=u, d=d, **SUELO, vuelta=14, cab=(0, 0, 10)); actua(E, 'M', RX + .85, 5.6, 'risa', t=t, u=u, d=d, **SUELO, vuelta=-14, cab=(0, 0, -6)); piso(E, u, t, d)
P_(N(54), 1.55, PT, tres, ((RX, 5.3, .72), 3.6, 0, 3, 60), quien='XBM', foco=2, va=.03, haz=.2, **TA)
P_(N(55), -.12, PT, tres, ((RX, 5.3, .82), 2.7, 3, 2, 60), quien='XBM', foco=4, va=.04, haz=.25, **TA)
P_('mateo5', -.15, PT, [('M', RX, 5.6, 'pasmo', dict(**SUELO, br=dict(L='tiende', R='tiende'), cab=(-4, 0, 6), extra=dict(ceja_giro=(.5, .5))))], ('M', 'PM', 6, 1, 0), foco=7, va=.04, **TA)
P_('mateo5', 1.25, PT, [('B', RX, 5.6, 'culpa', dict(**SUELO, cab=(0, 0, -16), mira=(-.8, .3)))], ('B', 'PP', -6, 0, 0), foco=10, va=.04, **TA)
P_('mama4', -.15, HO, [('A', 0, 1.0, 'duda', dict(br=dict(L='cadera', R='cadera'), cab=(2, 0, -4)))], ('A', 'PM', 4, -1, 0), foco=8, va=.06)
P_('xeno8', -.15, HO, [('X', 0, 1.0, 'culpa', dict(cab=(6, 0, 6), br=dict(R='nuca')))], ('X', 'PM', -6, -1, .0), foco=8, va=.03)
P_('mama5', -.15, HO, [('A', .42, 1.3, 'feliz', dict(vuelta=-20, br=dict(R='tiende'))), ('X', -.45, .9, 'dulce', dict(vuelta=26))], ((0, 1.1, 1.34), 2.9, 0, -1, 60), luego=flor, foco=4, va=.04)
P_('mama5', 1.05, HO, [('A', 0, 1.0, 'amor', dict(cab=(0, 6, -4)))], ('A', 'PP', 4, 0, 0), foco=10, va=.03)
# ================================================================ 8 la ultima mentira de Sofia
P_(N(56), -.15, PA, [('X', -.38, 2.1, 'feliz', dict(camina=(0, -.40))), ('S', .38, 2.1, 'serio', dict(camina=(0, -.40)))], ((0, 1.2, 1.25), 4.4, 0, -3, 55), foco=1, va=.0, haz=.25, **TA)
P_(N(56), 1.55, PA, [('S', 0, 1.2, 'serio', dict(camina=(0, -.35), cab=(6, 0, 0), mira=(0, -.4)))], ('S', 'PM', 6, -2, 0), foco=9, sigue=1, va=.0, **TA)
P_('xeno9', -.15, PA, [('X', 0, .9, 'feliz', dict(cab=(0, 4, 14), mira=(.6, 0)))], ('X', 'PP', -8, -1, .08), foco=10, va=.03, **TA)
P_('sofia5', -.15, PA, [('S', .38, .9, 'serio', dict(cab=(4, 0, 6), mira=(.4, -.3))), ('X', -.45, 1.0, 'duda', dict(vuelta=30))], ((0, .95, 1.38), 2.7, 2, -1, 60), foco=5, va=.04, **TA)
P_('sofia6', -.15, PA, [('S', 0, .8, 'serio', dict(cab=(4, 0, 4), mira=(.3, -.4), cambia=(1.4, 'triste')))], ('S', 'PP', 6, -1, -.05), foco=11, va=.05, **TA)
P_('sofia6', 1.9, PA, [('X', 0, .8, 'feliz', dict(cab=(0, 0, 10), mira=(.5, 0), cambia=(.5, 'susto')))], ('X', 'PP', -6, -1, .05), foco=11, va=.06, **TA)
P_(N(57), -.25, None, [], CAMG, dibujo=foto('quien'))
P_(N(58), -.15, PA, [('X', 0, .8, 'susto', dict(quieto=True))], ('X', 'PPP', 0, -1, 0), gris=1, foco=12, va=.06)
P_('xeno10', -.20, PA, [('X', -.52, .8, 'nervioso', dict(vuelta=40, esp=(-5, 0, 0))), ('S', .52, .8, 'serio', dict(vuelta=-40))], ((0, .8, 1.38), 2.9, 0, -1, 60), foco=4, va=.05, **TA)
P_(N(59), -.15, PA, palma('S', '0', ex='serio'), CMANS, quien='S', foco=11, va=.06, **TA)
P_(N(60), -.15, PA, [('S', 0, .8, 'serio', dict(cab=(4, 0, 0), mira=(0, -.5), quieto=True))], ('S', 'PP', 0, -1, 0), foco=11, va=.05, **TA)
P_(N(60), 1.35, PA, [('S', 0, .8, 'serio', dict(mira=(0, 0), quieto=True, extra=dict(ceja=(.2, .2))))], ('S', 'PPP', 0, -1, 0), foco=12, va=.10, **TA)
DUR = G.cierra(); ANCHO, ALTO = G.W, G.H; plano_dibujo = lambda t: bool(G.donde(t)[1].get('dibujo'))
