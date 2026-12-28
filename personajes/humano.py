"""Secundarios (Sofia, Mateo, Bruno, Mama): piel, cara con expresiones, pelo por mechones y ropa.
Todo se calcula en reposo (forma + expresion) y despues se dobla con los huesos."""
from base import *

FC = F0[G0 == 0]                                   # caras de la piel
_A = (vecinos(FC, NV) > 0).tolil().rows
_vf = [[] for _ in range(NV)]
for _i, _f in enumerate(FC):
    for _v in _f:
        if _v >= 0: _vf[_v].append(set(_f))
def lazo(a, b, m=90):
    """sigue la arista a-b en linea recta por la malla hasta cerrar"""
    o = [a, b]
    while len(o) < m:
        p, q = o[-2:]
        if len(_A[q]) != 4: return None
        fs = [f for f in _vf[q] if p in f]; k = [x for x in _A[q] if x != p and not any(x in f for f in fs)]
        if len(k) != 1: return None
        if k[0] == a: return o
        o.append(k[0])
    return None
def niveles(sem, k):
    v = {x: 0 for x in sem}; r = list(sem)
    for i in range(1, k):
        n = []
        for a in r:
            for b in _A[a]:
                if b not in v: v[b] = i; n.append(b)
        r = n
    return v
def lazos(semilla, largo, k):
    """anillos concentricos de `largo` vertices alrededor de una cavidad, de dentro hacia fuera"""
    d = niveles([semilla], k); L = {}
    for v in list(d):
        for b in _A[v]:
            o = lazo(v, b)
            if o and len(o) == largo and all(x in d for x in o): L.setdefault(frozenset(o), o)
    return [np.array(o) for o in sorted(L.values(), key=lambda o: np.mean([d[x] for x in o]))]
_V0 = D['V']
_ojo0 = {l: _V0[np.unique(F0[G0 == GR.index(f'helper-{l}-eye')])].mean(0) for l in 'lr'}
LO, NO = {}, {}                                    # LO: 21 anillos del ojo; NO: nivel de cada vertice (0-20 anillos, 21+ hacia fuera)
for _l in 'lr':
    _s = int(np.linalg.norm(_V0[:13380] - (_ojo0[_l] + [0, .013, 0]), axis=1).argmin())
    LO[_l] = lazos(_s, 28, 30)[:21]; NO[_l] = np.full(NV, 99); _w = {int(x) for k in LO[_l] for x in k}; _n = {int(x): 0 for x in LO[_l][20]}
    _dent = niveles([_s], 6)
    for x in _dent: NO[_l][x] = 0
    r = [int(x) for x in LO[_l][20]]; vis = _w | set(_dent)
    for i in range(21, 34):
        r = sorted({b for a in r for b in _A[a]} - vis); vis |= set(r); NO[_l][r] = i
    for i, x in enumerate(LO[_l]): NO[_l][x] = i
LB = lazos(710, 38, 28)[:19]
_nl = [lazo(v, b) for v in niveles([312], 7) for b in _A[v]]
NARINA = [np.array(o) for o in {frozenset(o): o for o in _nl if o and len(o) == 12}.values()]
PARPADO = {l: LO[l][13] for l in 'lr'}; PLIEGUE = {l: LO[l][17] for l in 'lr'}
BOCA = LB[11]; LABIO = LB[15]
_bi = niveles([710], 30); _bd = {int(x) for x in LB[11]}
def _dentro():
    v = {710}; r = [710]
    while r:
        n = []
        for a in r:
            for b in _A[a]:
                if b not in v:
                    v.add(b)
                    if b not in _bd: n.append(b)
        r = n
    return np.array(sorted(v))
BDENTRO = _dentro()
MASC = lambda g: np.isin(np.arange(NV), np.unique(F0[G0 == GR.index(g)]))
CENEFA = np.arange(NV) < 13380

def mitad(c, V, arriba, desde_x):
    """parte de arriba o de abajo de un anillo, ordenada de la comisura interna (|x| menor) a la externa"""
    x = V[c][:, 0]; i, j = int(x.argmin()), int(x.argmax()); n = len(c); a = np.array([c[(i + k) % n] for k in range((j - i) % n + 1)]); b = np.array([c[(i - k) % n] for k in range((i - j) % n + 1)])
    s = a if V[a][:, 2].mean() > V[b][:, 2].mean() else b; t = b if s is a else a; r = s if arriba else t
    return r if (V[r[0]][0] - desde_x) ** 2 <= (V[r[-1]][0] - desde_x) ** 2 else r[::-1]

def casquete(n=28, m=5):
    """disco unitario (u,v) por anillos -> puntos y caras"""
    P = [(0, 0)] + [(r / m * math.cos(a), r / m * math.sin(a)) for r in range(1, m + 1) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    F = [(0, 1 + i, 1 + (i + 1) % n, -1) for i in range(n)] + [(1 + (r - 1) * n + i, 1 + r * n + i, 1 + r * n + (i + 1) % n, 1 + (r - 1) * n + (i + 1) % n) for r in range(1, m) for i in range(n)]
    return np.array(P), np.array(F)
CP, CF = casquete()

EXPR = {   # unidades de MakeHuman + parametros propios
    'neutra': {}, }

class Persona:
    piel_luz, piel_som, labio, iris, ceja = '#E2AE8A', '#A96F78', '#B9665F', '#5A3420', '#241A20'
    pupila, brillo, color_linea = '#1A1016', '#FFFFFF', '#2A1626'
    iris_som = '#3A2018'; esclera = '#F6F0EC'; esclera_som = '#C3B3C4'
    ojo = dict(esc=1.30, kx=1.0, kz=1.75, hondo=.0045, iris=.60, sube=.0)
    pestana = (.0013, .5)                 # grosor y colita
    ceja_forma = [(-.62, .0), (-.2, .30), (.35, .42), (.95, .12)]; ceja_g = .0030; ceja_alto = 1.62
    encuadre = .42; ancho_cuello = .075; cabeza = 1.14; redondo = .93
    genero, nino, viejo, raza, peso, detalles = 'female', .4, 0, dict(caucasian=.5, african=.2, asian=.3), 0, {}

    def __init__(s):
        s.c = c = Cuerpo(s.genero, s.nino, s.viejo, s.raza, s.peso, s.detalles, s._forma)
        s.piezas, s.trazos, s.ocultas = [], [], []; s.HE = HUESO['head']
        s.centro = bpy.data.objects.new('centro', None); bpy.context.scene.collection.objects.link(s.centro)
        s._piel(); s._ojos(); s._boca(); s._lineas_cara(); s.vestir(); s.pelo()
        s.posar()
    def vestir(s): pass
    def pelo(s): pass

    # ---------------------------------------------------- forma base
    def _forma(s, c):
        w = c.peso_rama('head') ; s.wcab = w
        cu = c.cubo('joint-head') if 'joint-head' in GR else c.V[:13380][w[:13380] > .9].mean(0)
        c.escala(cu, s.cabeza, w)
        s.E = {}
        for l in 'lr':
            o = s.ojo; m = MASC(f'helper-{l}-eye'); ce = c.V[m].mean(0); R0 = np.linalg.norm(c.V[m] - ce, axis=1).mean()
            wr = 1 - suave(NO[l], 15, 30)
            wr[m] = 1
            c.V += wr[:, None] * (o['esc'] - 1) * (c.V - ce); R = R0 * o['esc']; dy = (R - R0) + o['hondo']
            c.V[:, 1] += wr * dy; ce = ce + [0, dy, 0]; c.V[:, 2] += wr * o['sube']; ce[2] += o['sube']
            wk = 1 - suave(NO[l], 14, 25)
            wk[m] = 0; c.V[:, 0] += wk * (o['kx'] - 1) * (c.V[:, 0] - ce[0]); c.V[:, 2] += wk * (o['kz'] - 1) * (c.V[:, 2] - ce[2])
            s.E[l] = [ce, R]; s._sobre(c.V, l)
        s.forma(c)
    def forma(s, c): pass
    def _sobre(s, V, l):
        """pega los parpados a la bola del ojo"""
        ce, R = s.E[l]; Rp = R + .0009
        k = NO[l]; r = np.where((k <= 19))[0]; k = k[r]; q = V[r] - ce; ys = -np.sqrt(np.maximum(Rp ** 2 - q[:, 0] ** 2 - q[:, 2] ** 2, (R * .35) ** 2)); a = 1 - suave(k, 14, 19)
        y = np.where(k > 12, np.minimum(ys, q[:, 1]), ys + np.minimum((13 - k) * .0012, .012)); V[r, 1] = ce[1] + q[:, 1] * (1 - a) + y * a

    # ---------------------------------------------------- piel
    def _pieza(s, n, V, F, Wp, mats, **k): p = Pieza(s.c, n, V, F, Wp, mats, **k); s.piezas.append(p); return p
    def _region(s, ok, f=FC): return caja_caras(f, ok)
    def _piel(s):
        c = s.c; V = c.V; cab = s.wcab
        s.mcara = toon(s.piel_luz, s.piel_som, s.centro, s.redondo); s.mpiel = toon(s.piel_luz, s.piel_som)
        mano = sum(W0[:, HUESO[f'{b}.{l}']] for l in 'LR' for b in ('wrist', 'lowerarm02'))
        for l in 'LR': mano = mano + c.peso_rama(f'wrist.{l}') - W0[:, HUESO[f'wrist.{l}']]
        cuello = sum(W0[:, HUESO[b]] for b in ('neck01', 'neck02', 'neck03')); zc = c.H[HUESO['neck01']][2]
        ok = CENEFA & ((cab + cuello > .35) | ((V[:, 2] > zc - .115) & (abs(V[:, 0]) < s.ancho_cuello) & (V[:, 2] < zc + .2)))
        ok = ok & (V[:, 2] > zc - .115)
        ok = ok & ~((V[:, 1] > c.H[HUESO['neck01']][1] - .02) & (V[:, 2] < zc + .012))      # por detras la piel acaba en el cuello
        F, u, idc = s._region(ok); s.uc = u; inv = np.full(NV, -1); inv[u] = np.arange(len(u)); s.inv = inv
        in_b = np.zeros(NV, bool); in_b[BDENTRO] = True; lab = np.zeros(NV, bool); lab[np.concatenate(LB[11:16])] = True
        fo = FC[idc]; mt = lambda m: np.where(fo < 0, True, m[np.maximum(fo, 0)]).all(1)
        s.mbajo = s.mpiel; dentro = plano('#46192F'); mlab = toon(s.labio, s.labio_som if hasattr(s, 'labio_som') else s.piel_som, s.centro, s.redondo)
        idm = np.where(mt(in_b), 1, np.where(mt(lab), 2, np.where(mt(cab > .5), 0, 3)))
        s.cara = s._pieza('cara', V[u], F, W0[u], [s.mcara, dentro, mlab, s.mpiel], idm=idm, sub=1, sombra=False, contorno=np.where((s.wcab[u] > .6) & ~np.isin(u, np.concatenate(LB[:17] + [BDENTRO])), 1., 0.), grueso=np.where((s.wcab[u] < .5) & ((np.abs(V[u][:, 0]) < .03) | (normales(V, FC)[u][:, 1] < -.15)), 0., 1.))
        F, u2, _ = s._region(CENEFA & (mano > .5)); s.umano = u2; s.manos = s._pieza('manos', V[u2], F, W0[u2], [s.mpiel], sub=1)
        s._unas()
        # proyectores de sombra: craneo y nariz (la piel de la cara no se proyecta a si misma)
        k = (cab > .9) & CENEFA; p = V[k]; s.cr0, s.cr1 = p.min(0), p.max(0)
        fr = p[p[:, 2] > np.percentile(p[:, 2], 55)]; s.crc = (fr.min(0) + fr.max(0)) / 2; s.crr = (fr.max(0) - fr.min(0)) / 2
        Fk, uk, _ = s._region(CENEFA & (cab > .6)); ck = V[uk].mean(0); s._pieza('sombra craneo', ck + (V[uk] - ck) * .86 + [0, .008, 0], Fk, W0[uk], [nada_camara()], contorno=0, grueso=0)
        # la nariz si proyecta su cuna de sombra sobre la mejilla
        pn, ba = V[297], V[312]; kc = s.cabeza; nz = CENEFA & (abs(V[:, 0]) < .017 * kc) & (V[:, 2] > ba[2] - .001) & (V[:, 2] < pn[2] + .016 * kc) & (V[:, 1] < pn[1] + .026 * kc)
        nz[BDENTRO] = False; Fn, un, _ = s._region(nz); s._pieza('sombra nariz', V[un] - normales(V, FC)[un] * .0012, Fn, W0[un], [nada_camara()], contorno=0, grueso=0)
    def _unas(s):
        """linea de una por dedo"""
        c = s.c; t = Trazos('unas', s.color_linea); s.trazos.append(t); inv = np.full(NV, -1); inv[s.umano] = np.arange(len(s.umano))
        for l in 'LR':
            f, n = palma(c, l)
            for d in range(1, 6):
                i = HUESO[f'finger{d}-3.{l}']; h, q = c.H[i], c.C[i]; dr = unit(q - h); L = np.linalg.norm(q - h)
                dor = -n if d > 1 else unit(np.cross(dr, np.cross(dr, n)) * 1.0); dor = unit(dor - dr * (dor @ dr)); la = np.cross(dr, dor); w = L * (.26 if d > 1 else .30)
                pts = [h + dr * L * (.95 - .55 * math.sin(a)) + la * w * math.cos(a) for a in np.linspace(-.25, math.pi + .25, 9)]
                I, B = s.manos.proyecta(pts, -dor, .03); t.puntos(s.manos, I, B, .00045, 'parejo', 20)
                for k in (1, 2):                                    # nudillos
                    j = HUESO[f'finger{d}-{k + 1}.{l}'] if d > 1 or k == 2 else None
                    if j is None: continue
                    m = c.H[j]; I, B = s.manos.proyecta([m + la * w * x for x in (-.55, 0, .55)], -dor, .03); t.puntos(s.manos, I, B, .0004, 'fino', 8)

    # ---------------------------------------------------- ojos
    def _ojos(s):
        c = s.c; s.op = {}
        for l in 'lr':
            ce, R = s.E[l]; n = 24; uv = [(a, b) for a in np.linspace(0, math.pi, 14) for b in np.linspace(0, 2 * math.pi, n, endpoint=False)]
            P = np.array([[math.sin(a) * math.cos(b), -math.cos(a), math.sin(a) * math.sin(b)] for a, b in uv]) * R + ce
            wh = np.zeros((len(P), NB), np.float32); wh[:, s.HE] = 1
            s._pieza(f'ojo {l}', P, tubo_caras(14, n)[:, ::-1], wh, [plano(s.esclera)], contorno=0, grueso=0, sombra=False)
            w1 = np.zeros((len(CP), NB), np.float32); w1[:, s.HE] = 1; Z = np.zeros((len(CP), 3))
            s.op[l] = [s._pieza(f'{n2} {l}', Z, CF, w1, [plano(col)], contorno=0, grueso=0, sombra=False) for n2, col in (('aro', s.color_linea), ('iris', s.iris), ('iris sombra', s.iris_som), ('pupila', s.pupila), ('brillo', s.brillo), ('brillo2', s.brillo))]
    def _iris(s, l, x):
        """coloca aro, iris, pupila y brillos sobre la bola segun la mirada x=(derecha, arriba) -1..1"""
        ce, R = s.E[l]; o = s.ojo; a0 = math.asin(min(.95, o['iris'] * .0118 * s.cabeza * x['tam_iris'] / R * 1.35))
        gx, gy = x['mira']; yaw = gx * .42; pit = gy * .34
        dr = lambda ax, ay: unit([math.sin(ax), -math.cos(ax) * math.cos(ay), math.sin(ay)])
        g = dr(yaw, pit); sg = 1
        def cap(p, d, a, alt, uv=CP):
            b = marco(d, (0, 0, 1)); q = uv * a; r = np.hypot(q[:, 0], q[:, 1]); se = np.where(r > 0, np.sin(r) / np.maximum(r, 1e-9), 1)
            e1 = unit(np.cross(d, (0, 0, 1))) * -1; e2 = np.cross(e1, d) * 1; e2 = e2 if e2[2] > 0 else -e2
            p.V = ce + (R + alt) * (np.cos(r)[:, None] * d + (q[:, 0] * se)[:, None] * e1 + (q[:, 1] * se)[:, None] * e2)
        P = s.op[l]; cap(P[0], g, a0, .00015); cap(P[1], g, a0 * .88, .00025)
        sh = CP.copy(); sh = np.stack([sh[:, 0], np.where(sh[:, 1] < .12, .12 + (sh[:, 1] - .12) * .02, sh[:, 1])], 1); cap(P[2], g, a0 * .88, .00035, sh)
        cap(P[3], g, a0 * .47 * x['tam_pup'], .00045); cap(P[4], dr(yaw - a0 * .34, pit + a0 * .42), a0 * .27, .00055); cap(P[5], dr(yaw + a0 * .38, pit - a0 * .42), a0 * .13, .00055)

    # ---------------------------------------------------- boca
    def _boca(s):
        for g, col, n in (('helper-tongue', '#D9788C', 'lengua'),):
            F, u, _ = caja_caras(F0[G0 == GR.index(g)], MASC(g)); p = s._pieza(n, s.c.V[u], F, W0[u], [plano(col)], contorno=0, grueso=0, sombra=False, sub=1); p.u = u
        s.mdi = None
    def _dientes(s, V, M):
        """tira de dientes de arriba: cuelga del labio y crece con la abertura"""
        up, lo = mitad(LB[10], s.c.V, True, -1)[2:-2], mitad(LB[10], s.c.V, False, -1)[2:-2]; P, Q = piel(V[up], W0[up], M), piel(V[lo], W0[lo], M); n = 24; P, Q = remuestrea(P, n), remuestrea(Q, n)
        R_ = M[s.HE][:, :3]; at = R_ @ np.array([0, 1., 0]); ar = R_ @ np.array([0, 0, 1.]); ab = np.linalg.norm(P - Q, axis=1).max(); h = min(.0085 * s.cabeza, ab * .34) * np.sin(np.linspace(.35, math.pi - .35, n)) ** .4
        X = np.vstack([P + at * .0035 + ar * .003, P + at * .0045 - ar * h[:, None]]); q = np.arange(n - 1); F = np.stack([q, q + 1, q + 1 + n, q + n], 1)
        if s.mdi is None: s.mdi = Malla('dientes', X, F, [plano('#F8F2EA')], contorno=0, grueso=0, sombra=False)
        else: s.mdi.pon(X)
        s.mdi.ver(ab > .006 * s.cabeza)

    def _lineas_cara(s):
        V = s.c.V; t = s.tc = Trazos('tinta cara', s.color_linea); s.trazos.append(t); I = s.inv; s.tpl = Trazos('pliegue parpado', s.piel_som); s.trazos.append(s.tpl)
        g, cola = s.pestana
        for l in 'lr':
            up = mitad(PARPADO[l], V, True, 0); lo = mitad(PARPADO[l], V, False, 0); pl = mitad(PLIEGUE[l], V, True, 0)
            s.tcer = getattr(s, 'tcer', None) or Trazos('ojo cerrado', s.color_linea); s.tcer.verts(s.cara, I[up[1:-1]], .0021, 'parejo', 40, .0010)
            t.verts(s.cara, I[up], g, lambda x: .35 + 1.0 * suave(x, .02, .75) * (1 - .45 * suave(x, .9, 1)), 40, .0006)
            if cola:                                                  # pestana externa
                o, o1 = V[up[-1]], V[up[-3]]; sg = 1 if l == 'l' else -1; q = [o1, o, o + [sg * .0045 * cola, 0, .0022 * cola], o + [sg * .0080 * cola, 0, .0060 * cola]]
                t.puntos(s.cara, *s.cara.proyecta([(x, -.4, z) for x, _, z in q], (0, 1, 0), 0.), g * 1.05, lambda x: np.clip(1.15 - x, .05, 1), 16, .0008)
            t.verts(s.cara, I[lo[1:-1]], g * .42, 'fino', 30, .0002)
            s.tpl.verts(s.cara, I[pl[3:-3]], .00075, 'fino', 30, .0001)
        b = mitad(BOCA, V, True, -1); s.tb = t; t.verts(s.cara, I[b], .0010, lambda x: .55 + .55 * np.sin(np.pi * x), 50, .0004)
        b2 = mitad(BOCA, V, False, -1); t.verts(s.cara, I[b2], .0007, 'fino', 50, .0003)
        s.lineas_cara(t)
        s.tce = {l: Cinta(s, s.ceja) for l in 'lr'}
    def lineas_cara(s, t):
        """nariz y labio inferior; cada personaje agrega las suyas"""
        V = s.c.V; na = V[312]; p = V[297]; ho = lambda q: [np.array([x, na[1], z]) for x, z in q]; k = s.cabeza
        for sg in (1, -1):
            t.puntos(s.cara, *s.cara.proyecta(ho([(sg * .0045 * k, na[2] + .0015), (sg * .0075 * k, na[2] + .0035), (sg * .0105 * k, na[2] + .0025)])), .00075, 'fino', 14)
        lb = V[LB[16]][:, 2].min(); t.puntos(s.cara, *s.cara.proyecta(ho([(-.008 * k, lb - .003), (0, lb - .0045), (.008 * k, lb - .003)])), .0005, 'fino', 14)

    # ---------------------------------------------------- expresion y pose
    base_x = dict(mira=(0, 0), ab=(1, 1), abajo=(1, 1), tam_iris=1., tam_pup=1., ceja_y=(0, 0), ceja_in=(0, 0), ceja_giro=(0, 0), mandibula=0., u={}, cejas_z=0, arco=1)
    def expresion(s, x):
        """devuelve los vertices en reposo con la expresion aplicada"""
        V = s.c.V.copy(); k = s.cabeza
        for n, w in x['u'].items():
            for m in ((n.replace('*', 'left'), n.replace('*', 'right')) if '*' in n else (n,)):
                i, d = morph('expression/units/caucasian/' + m) if 'expression/units/caucasian/' + m in TN else morph(m)
                q = np.ones(len(i))
                np.add.at(V, i, d * w * k)
        for j, l in enumerate('lr'):
            ce, R = s.E[l]; zl = -.0045 * k
            # los morphs de boca no deben mover la bola: se rehace el parpado sobre ella
            n = NO[l]; r = np.where((n > 5) & (n < 23))[0]; a = 1 - suave(n[r], 14, 23); q = V[r, 2] - ce[2] - zl; f = np.where(q > 0, x['ab'][j], x['abajo'][j]); V[r, 2] = ce[2] + zl + q * (1 - a + a * f)
            s.cerrado = getattr(s, 'cerrado', {}); s.cerrado[l] = x['ab'][j] < .12
            if s.cerrado[l]:                                    # parpado cerrado: arco hacia arriba (arco=1, risa) o hacia abajo (-1, sueno)
                r = np.where(n <= 17)[0]; u = np.clip((V[r, 0] - ce[0]) / (R * .95), -1, 1); a = 1 - suave(n[r], 13, 18); z = ce[2] + zl + x['arco'] * R * .42 * (1 - u * u) - R * .16 * (x['arco'] > 0); V[r, 2] = V[r, 2] * (1 - a) + (z + np.sign(s.c.V[r, 2] - ce[2] - zl) * np.maximum(0, n[r] - 12) * .0002) * a
            s._sobre(V, l); s._iris(l, x)
        return V
    def posar(s, pose=None, expr=None, raiz=(0, 0, 0)):
        x = {**s.base_x, **(expr or {})}; pose = dict(pose or {}); V = s.expresion(x)
        if x['mandibula']: pose['jaw'] = euler(x['mandibula'])
        M = s.M = s.c.matrices(pose, raiz); s.raiz = raiz
        s.centro.location = aplica(M, 'head', s.crc + np.array([0, .03, -.03]))
        for p in s.piezas:
            if p is s.cara: p.actualiza(M, V[s.uc])
            elif hasattr(p, 'u'): p.actualiza(M, V[p.u] + [0, .005, -.004])
            else: p.actualiza(M)
        for l in 'lr':
            for p in s.op[l]: p.m.ver(not s.cerrado[l])
        s._dientes(V, M)
        for j, l in enumerate('lr'): s.tce[l].pon(s._ceja(l, x, j, V), M)
        for t in s.trazos: t.actualiza()
        if any(s.cerrado.values()): s.tcer.actualiza()
        if s.tcer.m: s.tcer.m.ver(all(s.cerrado.values()))
        bpy.context.view_layer.update(); return s
    # --- poses comodas
    def brazo(s, pose, l, d, polo=None, dedos=None, palma_=None, mano_='relajada', raiz=(0, 0, 0)):
        """d = (afuera, adelante, arriba) de la muneca respecto al hombro, en largos de brazo"""
        c = s.c; sg = 1 if l == 'L' else -1; h = lambda b: c.H[HUESO[f'{b}.{l}']]; La = np.linalg.norm(h('lowerarm01') - h('upperarm01')) + np.linalg.norm(h('wrist') - h('lowerarm01'))
        M = c.matrices(pose, raiz); S = aplica(M, f'shoulder01.{l}', h('upperarm01')); v = lambda q: np.array([q[0] * sg, -q[1], q[2]], float)
        ik(c, pose, l, 'brazo', S + v(d) * La, v(polo or (.5, -.6, -.2)), None if dedos is None else (v(dedos), v(palma_)), raiz); mano(c, pose, l, mano_); return pose
    def pierna(s, pose, l, d=(0, 0, 0), giro=8, raiz=(0, 0, 0)):
        """tobillo desplazado d=(afuera, adelante, arriba) en metros desde su sitio; el pie queda plano, abierto `giro` grados"""
        c = s.c; sg = 1 if l == 'L' else -1; h = c.H[HUESO[f'foot.{l}']]; ik(c, pose, l, 'pierna', h + np.array(raiz, float) + [d[0] * sg, -d[1], d[2]], (.15 * sg, -1, 0), None, raiz)
        M = c.matrices(pose, raiz); R = M[HUESO[f'lowerleg02.{l}']][:, :3]; pose[f'foot.{l}'] = R.T @ euler(0, 0, giro * sg); return pose
    def natural(s, raiz=(0, 0, 0)):
        """de pie, peso en una pierna, brazos sueltos"""
        P = {'root': (0, 0, 0), 'spine03': (2, 1.5, -2), 'neck01': (3, 0, 1), 'head': (-2, -2, 2)}
        for l, d in (('L', (.10, .10, -.965)), ('R', (.12, .04, -.975))):
            P[f'clavicle.{l}'] = (0, 7 if l == 'L' else -7, 0); s.brazo(P, l, d, (.35, -.9, 0), (.05, .18, -1), (-1, -.15, 0), 'relajada', raiz)
        s.pierna(P, 'L', (-.045, .02, 0), 14, raiz); s.pierna(P, 'R', (-.03, -.01, 0), 10, raiz); return P
    def _ceja(s, l, x, j, V):
        ce, R = s.E[l]; sg = 1 if l == 'l' else -1; k = s.cabeza; an = .0205 * k; zt = ce[2] + R * .78 * s.ceja_alto + x['ceja_y'][j] * .012 + x['cejas_z'] * .012; P = []
        for n, (a, b) in enumerate(s.ceja_forma):
            t = (a + .62) / 1.57; z = zt + b * .010 * k + x['ceja_in'][j] * .012 * (1 - t) ** 1.3 - x['ceja_giro'][j] * .012 * (1 - 1.7 * t); P.append((ce[0] + sg * a * an, z))
        return P

class Cinta:
    """ceja: tira gruesa pegada a la cara, se vuelve a proyectar en cada expresion"""
    def __init__(s, per, color): s.p, s.color, s.m = per, color, None
    def pon(s, P, M):
        q = remuestrea(P, 18); c = s.p.cara; I, B = c.proyecta([(x, -.3, z) for x, z in q], (0, 1, 0), 0.)
        A = (c.R[I] * B[..., None]).sum(1); N = normales(c.R, c.F) if not hasattr(c, 'NR') else c.NR; c.NR = N; n = (N[I] * B[..., None]).sum(1); A = A + n * .0002
        t = np.linspace(0, 1, 18); g = s.p.ceja_g * np.interp(t, [0, .06, .35, .75, 1], [.55, 1, 1.05, .75, .12]); T = tubo(A, g, 8, n, .35)
        T = np.vstack([T]); W = np.zeros((len(T), NB), np.float32); W[:, s.p.HE] = 1; V = piel(T, W, M)
        if s.m is None: s.m = Malla('ceja', V, tubo_caras(18, 8), [plano(s.color)], contorno=0, grueso=0, sombra=False)
        else: s.m.pon(V)

def nada_camara():
    """no lo ve la camara pero si tapa la luz"""
    if 'nc' in _M: return _M['nc']
    from base import _nuevo
    m, n, l = _nuevo('solo sombra'); lp = n.new('ShaderNodeLightPath'); a = n.new('ShaderNodeBsdfTransparent'); b = n.new('ShaderNodeBsdfDiffuse'); mx = n.new('ShaderNodeMixShader'); o = n.new('ShaderNodeOutputMaterial')
    l.new(lp.outputs['Is Shadow Ray'], mx.inputs[0]); l.new(a.outputs[0], mx.inputs[1]); l.new(b.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], o.inputs[0]); _M['nc'] = m; return m
from base import _M
