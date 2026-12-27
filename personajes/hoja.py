"""Rinde las hojas de personaje.  python hoja.py [nombre ...] [--prueba] [--solo cuerpo|caras|elenco]"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
from PIL import Image
SAL = f'{AQ}/hojas'; TMP = os.environ.get('HOJA_TMP', '/tmp/hojas_tmp')
NOM = ['xeno', 'sofia', 'mateo', 'bruno', 'mama']
FONDO = dict(xeno=('#D9A25E', '#A56A58', '#9A5F55', '#6B3E50'), sofia=('#8FB6C9', '#5C7DA6', '#6B8CAE', '#465C8C'), mateo=('#E2B173', '#B07A62', '#A66C58', '#74465A'), bruno=('#7F8FB4', '#535D90', '#5C678F', '#3E4470'), mama=('#EBC9A0', '#BC8F86', '#B98468', '#85556A'))
def crea(n): return getattr(importlib.import_module(n), n.capitalize())()

# ---------- poses propias: p = personaje, devuelve (pose, expresion)
def pose_frente(p, r=(0, 0, 0)):
    n = p.nombre; P = {}; x = {}
    def pies(a=(-.03, 0, 0), b=(-.03, 0, 0), g=(12, 12)): p.pierna(P, 'L', a, g[0], r); p.pierna(P, 'R', b, g[1], r)
    if n == 'xeno':
        P.update({'spine03': (6, 0, 0), 'spine01': (4, 0, 3), 'neck01': (4, 0, 0), 'head': (-4, 6, 4), 'clavicle.L': (0, -9, 0), 'clavicle.R': (0, 9, 0)})
        p.brazo(P, 'L', (-.12, .50, -.42), (1, -.1, -.5), (-.75, .45, .30), (-.35, -.55, -.75), 'garra', r); p.brazo(P, 'R', (-.16, .56, -.47), (1, -.1, -.5), (-.80, .45, .15), (.3, -.55, .75), 'agarra', r); pies((-.05, .01, 0), (-.05, -.01, 0), (-6, -8)); x = dict(gota=1, ceja=(.35, .35), ceja_giro=(-.9, -.9), mira=(-.6, 0))
    elif n == 'sofia':
        P.update({'root': (0, -2, 0), 'spine03': (0, 4, 2), 'spine01': (-1, -3, 4), 'neck01': (2, -3, 0), 'head': (0, -5, -4), 'clavicle.R': (0, 4, 0)})
        p.brazo(P, 'R', (.17, .10, -.63), (1, -.35, .1), (-.30, .80, -.50), (-1, -.35, .05), 'cadera', r); p.brazo(P, 'L', (.36, .42, -.12), (.5, -.3, -1), (.10, .10, 1), (0, 1, -.1), 'abierta', r); pies((-.02, .03, 0), (-.05, -.02, 0), (18, 6)); x = dict(ab=(.92, .92), u={'mouth-corner-puller': .75}, ceja_y=(.35, .1))
    elif n == 'mateo':
        P.update({'spine03': (-3, 0, 0), 'spine01': (-5, 0, 0), 'neck01': (-2, 0, 0), 'head': (-3, 5, 3), 'clavicle.L': (0, -14, 0), 'clavicle.R': (0, 14, 0)})
        p.brazo(P, 'L', (.38, .46, .20), (.6, -.4, -1), (.25, .15, 1), (0, 1, .1), 'abierta', r); p.brazo(P, 'R', (.38, .48, .26), (.6, -.4, -1), (.2, .15, 1), (0, 1, .1), 'abierta', r); pies((.03, .02, 0), (.03, -.02, 0), (20, 20)); x = dict(ab=(1.12, 1.12), mandibula=16, u={'mouth-corner-puller': .7, 'mouth-open': .25}, ceja_y=(.9, .9), tam_iris=.86)
    elif n == 'bruno':
        P.update({'root': (0, 2, 0), 'spine03': (-3, -4, -3), 'spine01': (-4, 3, -4), 'neck01': (0, 2, 0), 'head': (1, 6, 4), 'clavicle.L': (0, -3, 0)})
        p.brazo(P, 'L', (.20, .10, -.62), (1, -.35, .1), (-.30, .80, -.50), (-1, -.35, .05), 'cadera', r); p.brazo(P, 'R', (.02, .60, -.30), (.9, -.2, -.6), (-.35, .30, .88), (-.75, -.45, -.1), 'pulgar', r); pies((.02, .03, 0), (.0, -.02, 0), (22, 10))
    else:
        P.update({'root': (0, 2, 0), 'spine03': (2, -4, 0), 'spine01': (2, 3, -3), 'neck01': (3, 2, 0), 'head': (0, 6, 3)})
        p.brazo(P, 'L', (.17, .10, -.62), (1, -.35, .1), (-.30, .80, -.50), (-1, -.35, .05), 'cadera', r); p.brazo(P, 'R', (.20, .55, -.02), (.7, -.2, -1), (-.05, .15, 1), (-.15, 1, 0), 'senala', r); pies((-.02, .03, 0), (-.03, -.02, 0), (16, 8)); x = dict(mandibula=9, u={'mouth-corner-puller': .9, 'mouth-open': .1}, ceja_y=(.5, .2))
    return P, x
def pose_tres(p, r=(0, 0, 0)):
    P = p.natural(r); n = p.nombre; x = {}
    if n == 'xeno': P.update({'clavicle.R': (0, 8, 0), 'head': (2, -4, 0)}); p.brazo(P, 'R', (.40, .38, .02), (.6, -.3, -1), (.10, .15, 1), (0, 1, .1), 'abierta', r); x = dict(boca='sonrisa', ceja=(.3, .3), ceja_giro=(-.5, -.5), mira=(-.3, 0))
    elif n == 'mateo': p.brazo(P, 'R', (-.05, .42, -.40), (1, -.1, -.5), (-.7, -.1, .5), (-.2, -1, 0), 'pulgar', r); x = dict(u={'mouth-corner-puller': .9})
    elif n == 'bruno': p.brazo(P, 'L', (.24, .62, -.40), (.8, -.3, -.6), (-.1, .9, .45), (-1, 0, .1), 'puno', r)
    elif n == 'mama': p.brazo(P, 'R', (.30, .55, -.48), (.7, -.4, -.8), (.25, .85, .15), (-.1, 0, 1), 'abierta', r); p.brazo(P, 'L', (.26, .58, -.44), (.7, -.4, -.8), (.2, .85, .2), (-.1, 0, 1), 'abierta', r)
    return P, x
CARAS = dict(
    xeno=[('NERVIOSO', dict(gota=1, ceja=(.35, .35), ceja_giro=(-.9, -.9))), ('SUSTO', dict(ojo='susto', boca='o', ceja_giro=(-.4, -.4), gota=1)), ('FELIZ', dict(ojo='feliz', boca='risa', ceja=(.5, .5), rubor=1)), ('DECIDIDO', dict(ab=(.72, .72), ceja=(-.55, -.55), ceja_giro=(1.2, 1.2), boca='raya'))],
    sofia=[('DULCE', dict(ab=(.9, .9), u={'mouth-corner-puller': .8})), ('PICARA', dict(ab=(.62, .62), mira=(.75, 0), ceja_y=(.8, -.15), u={'mouth-corner-puller': 1.0, 'mouth-compression': .3})), ('RISA', dict(ab=(0, 0), mandibula=15, ceja_y=(.5, .5), u={'mouth-corner-puller': 1.1, 'mouth-open': .2})), ('PREOCUPADA', dict(ab=(1.08, 1.08), ceja_in=(1.1, 1.1), tam_iris=.88, mandibula=4, u={'mouth-depression': .5, 'mouth-pursing': .3}))],
    mateo=[('CONTENTO', dict(u={'mouth-corner-puller': 1.0})), ('ASOMBRO', dict(ab=(1.3, 1.3), abajo=(1.15, 1.15), tam_iris=.66, mandibula=21, ceja_y=(1.4, 1.4), u={'mouth-pursing': .5})), ('CARCAJADA', dict(ab=(0, 0), mandibula=19, ceja_y=(.8, .8), u={'mouth-corner-puller': 1.1, 'mouth-open': .3})), ('SOSPECHA', dict(ab=(.45, .7), mira=(-.8, 0), ceja_y=(-.5, 1.1), ceja_giro=(.5, 0), u={'mouth-pursing': .5}))],
    bruno=[('PRESUMIDO', dict()), ('BURLA', dict(ab=(.5, .5), mandibula=11, media=1.0, ceja_y=(.9, .4), u={'mouth-corner-puller': .5, 'mouth-open': .15})), ('FURIA', dict(ab=(.72, .72), abajo=(.8, .8), ceja_y=(-.5, -.5), ceja_giro=(1.2, 1.2), media=0, mandibula=8, u={'mouth-retraction': .8, 'mouth-depression': .4, 'nose-compression': .5})), ('INSEGURO', dict(ab=(.95, .95), abajo=(1, 1), mira=(-.7, -.2), ceja_y=(.3, .3), ceja_giro=(-.5, -.5), ceja_in=(.9, .9), media=0, u={'mouth-depression': .6}))],
    mama=[('ALEGRE', dict(mandibula=9, u={'mouth-corner-puller': 1.0, 'mouth-open': .1})), ('SORPRESA', dict(ab=(1.2, 1.2), tam_iris=.78, mandibula=15, ceja_y=(1.2, 1.2), u={'mouth-pursing': .45})), ('REGANO', dict(ab=(.75, .75), ceja_y=(-.45, -.45), ceja_giro=(.9, .9), u={'mouth-pursing': .4, 'mouth-depression': .4})), ('TERNURA', dict(ab=(0, 0), ceja_in=(.8, .8), ceja_y=(.4, .4), u={'mouth-corner-puller': 1.0}))])

def cuarto(n, piso, prof=1.5):
    a, b, c, d = FONDO.get(n, FONDO['sofia']); G = Malla('piso', [(-30, -30, piso), (30, -30, piso), (30, prof, piso), (-30, prof, piso)], np.array([[0, 1, 2, 3]]), [toon(c, d)], contorno=0, grueso=0, liso=False)
    w = Malla('pared', [(-30, prof, piso), (30, prof, piso), (30, prof, piso + 20), (-30, prof, piso + 20)], np.array([[0, 1, 2, 3]]), [toon(a, b)], contorno=0, grueso=0, liso=False); z = Malla('zocalo', [(-30, prof - .03, piso), (30, prof - .03, piso), (30, prof - .03, piso + .12), (-30, prof - .03, piso + .12), (30, prof, piso + .12), (-30, prof, piso + .12)], np.array([[0, 1, 2, 3], [3, 2, 4, 5]]), [toon(b, d)], contorno=0, grueso=0, liso=False)
    k = lambda x, z, y=.004: (x, prof - y, piso + z); q = [k(-.95, 1.05), k(-.30, 1.30), k(-.30, 2.75), k(-.95, 2.50), k(-.22, 1.33), k(.45, 1.59), k(.45, 3.04), k(-.22, 2.78)]
    cl = lambda h, f: '#' + ''.join(f'{min(255, int(int(h[i:i + 2], 16) * (1 - f) + 255 * f)):02x}' for i in (1, 3, 5)); Malla('luz ventana', q, np.array([[0, 1, 2, 3], [4, 5, 6, 7]]), [toon(cl(a, .28), b)], contorno=0, grueso=0, liso=False, sombra=False)
    return G, w, z
def piso_de(p): return min(q.V[:, 2].min() if q.S is None else q.R[:, 2].min() for q in p.piezas if 'suela' in q.m.o.name)
def pinta(n, que, pct, ms):
    escena(muestras=ms); p = crea(n); pi = piso_de(p); alto = p.crc[2] + p.crr[2] + .14 - pi; zc = p.c.H[HUESO['neck01']][2]; cuarto(n, pi); os.makedirs(TMP, exist_ok=True); R = []
    pinta.p = p; sol((.72, .80, -.62))
    if que in ('todo', 'cuerpo'):
        Malla.e = 1.25 if n != 'xeno' else 1.0; d = alto * 1.20 * 85 / 36
        for k, (f, az, W_) in enumerate(((pose_frente, -4, 780), (pose_tres, -33, 660))):
            P, x = f(p); p.posar(P, x); camara((0, 0, pi + alto * .505), d, az, 5, 85, W_, 1350); rinde(f'{TMP}/{n}_c{k}.png', pct); R.append(f'{TMP}/{n}_c{k}.png')
        Malla.e = .95 if n != 'xeno' else 1.0; P, x = pose_frente(p); p.posar(P, x); e = p.encuadre; camara((0, -.05, zc - e * (.16 if n == 'mateo' else .06)), dict(mateo=2.4, sofia=2.2, xeno=1.8).get(n, 1.95) * e / .42, -10 if n in ('mateo', 'sofia') else -22, 2, 85, 1080, 1350); rinde(f'{TMP}/{n}_m.png', pct); R.append(f'{TMP}/{n}_m.png'); junta(R, f'{SAL}/{n}.png')
    if que in ('todo', 'caras'):
        R = []; Malla.e = .85 if n != 'xeno' else 1.0; e = p.encuadre
        for i, (t, x) in enumerate(CARAS[n]):
            P = p.natural(); P['head'] = [(0, 4, 3), (-3, -3, -8), (-6, 6, 6), (4, -2, -3)][i]; p.posar(P, x); camara((0, -.05, zc + e * dict(bruno=.39, xeno=.33).get(n, .36)), (1.22 if n == 'xeno' else 1.12) * e / .42, [-16, 8, -24, 14][i], 1, 85, 720, 900); rinde(f'{TMP}/{n}_x{i}.png', pct); R.append(f'{TMP}/{n}_x{i}.png')
        junta(R, f'{SAL}/{n}_caras.png')
def junta(R, sal, sep=8, col='#F7F1E5'):
    I = [Image.open(r).convert('RGB') for r in R]; W_ = sum(i.width for i in I) + sep * (len(I) + 1); H_ = I[0].height + 2 * sep; o = Image.new('RGB', (W_, H_), col); x = sep
    for i in I: o.paste(i, (x, sep)); x += i.width + sep
    o.save(sal)
def elenco(pct, ms):
    escena(muestras=ms); X = dict(mama=-1.44, mateo=-.76, xeno=.0, sofia=.70, bruno=1.40); cuarto('sofia', 0, 2.2); sol((.72, .80, -.62)); Malla.e = 1.2
    for n, x in X.items():
        p = crea(n); r = (x, {'xeno': -.12}.get(n, 0), -piso_de(p)); P, q = pose_frente(p, r); p.posar(P, q, r)
    camara((-.02, 0, .93), 6.6, 0, 3, 85, 2400, 1350); bpy.context.scene.camera.data.sensor_height = 36 * .82; rinde(f'{SAL}/elenco_nuevo.png', pct)
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; pr = '--prueba' in sys.argv; so = next((x.split('=')[1] for x in sys.argv if x.startswith('--solo=')), 'todo'); pct, ms = (45, 4) if pr else (100, 12)
    if pr: SAL = TMP; os.makedirs(TMP, exist_ok=True)
    for n in a or (NOM if so != 'elenco' else []): pinta(n, so, pct, ms)
    if (so == 'elenco') or (so == 'todo' and not a): elenco(pct, ms)
