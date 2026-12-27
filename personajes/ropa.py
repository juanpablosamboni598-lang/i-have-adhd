"""Ropa, calzado, pelo y calcos. Todo sale de la malla del cuerpo (mallas de ayuda CC0) o de superficies propias."""
from humano import *
from mathutils.geometry import delaunay_2d_cdt

FT, UT, _ = caja_caras(F0[G0 == GR.index('helper-tights')], MASC('helper-tights'))
WT = W0[UT]
rama = lambda c, *b: sum(c.peso_rama(x) for x in b)

def espesa(V, F, W, g=.004, dentro=1, idm=None):
    """da grosor hacia dentro y cierra los bordes. Devuelve V, F, W, idm (idm: fuera 0.., dentro = `dentro`, canto = como fuera)"""
    n = len(V); N = normales(V, F); Fi = np.where(F[:, ::-1] < 0, -1, F[:, ::-1] + n); m = F[:, 3] < 0
    if m.any(): Fi[m] = np.stack([F[m, 2] + n, F[m, 1] + n, F[m, 0] + n, np.full(m.sum(), -1)], 1)
    b = [np.stack([r, r + n, np.roll(r, -1) + n, np.roll(r, -1)], 1) for r in bordes(F)]; b = np.vstack(b) if b else np.zeros((0, 4), int)
    idm = np.zeros(len(F), int) if idm is None else idm
    return np.vstack([V, V - N * g]), np.vstack([F, Fi, b]), np.vstack([W, W]), np.r_[idm, np.full(len(Fi), dentro), np.zeros(len(b), int)]
def alisa(V, F, k=6, l=.5, w=None):
    A = vecinos(F, len(V)); fijo = np.zeros(len(V), bool)
    for r in bordes(F): fijo[r] = True
    q = np.where(fijo, 0, l)[:, None] * (1 if w is None else w[:, None]); V = V.copy()
    for _ in range(k): V += q * (A @ V - V); V -= q * .5 * (A @ V - V) * 0
    return V
def cuelga(V, sel, eje, holgura, cae=.10, ang=.9, desde=9.):
    """tela que cae: cada punto toma el radio mayor que haya encima, menos una pendiente. eje=(x,y)"""
    q = V[:, :2] - eje; r = np.linalg.norm(q, axis=1); t = np.arctan2(q[:, 1], q[:, 0]); s = np.where(sel & (V[:, 2] < desde))[0]; out = V.copy()
    for i in np.where(sel)[0]:
        dt = np.abs((t[s] - t[i] + np.pi) % (2 * np.pi) - np.pi); arr = V[s, 2] >= V[i, 2] - .004
        c = r[s] - ang * r[s] * dt ** 2 - cae * (V[s, 2] - V[i, 2]); R = max(r[i], c[arr].max() if arr.any() else 0) + holgura; out[i, :2] = eje + q[i] / max(r[i], 1e-6) * R
    return out
def pesos_de(c, P, quita=(), k=6):
    """pesos de hueso copiados de los vertices del cuerpo mas cercanos"""
    from scipy.spatial import cKDTree
    t = getattr(c, '_kd', None)
    if t is None: c._kd = t = cKDTree(c.V[:13380])
    d, i = t.query(P, k=k); w = 1 / (d + 1e-3) ** 2; w /= w.sum(1, keepdims=True); R = (W0[i] * w[..., None]).sum(1); 
    for b in quita: R[:, [j for j in range(NB) if c._desc(j, HUESO[b])]] = 0
    return R / np.maximum(R.sum(1, keepdims=True), 1e-9)
def solo(n, **b):
    W = np.zeros((n, NB), np.float32)
    for k, v in b.items(): W[:, HUESO[k.replace('__', '.').replace('_', '-') if False else k]] = v
    return W
def surco(V, N, P, ancho, alto, frente=-1):
    """pliegue dibujado: recorre la linea P (x,z) vista de frente (frente=-1) o de espalda (1). Un lado sube suave y el otro cae de golpe: da la cuna de sombra"""
    P = remuestrea(np.asarray(P, float), 14); q = V[:, [0, 2]]; d = np.full(len(V), 9.); s_ = np.zeros(len(V)); t_ = np.zeros(len(V))
    for i, (a, b) in enumerate(zip(P, P[1:])):
        u = b - a; t = np.clip(((q - a) @ u) / (u @ u), 0, 1); w = q - a - t[:, None] * u; r = np.linalg.norm(w, axis=1); m = r < d; d[m] = r[m]; s_[m] = np.sign(u[0] * w[m, 1] - u[1] * w[m, 0]); t_[m] = (i + t[m]) / (len(P) - 1)
    k = np.where(s_ < 0, np.exp(-(d / ancho) ** 2), np.exp(-(d / (ancho * .30)) ** 2)) * np.sin(np.pi * np.clip(t_ * .9 + .1, 0, 1)) ** .7 * (N[:, 1] * frente > .15)
    return V + N * (k * alto)[:, None]
def cresta(x): return np.clip(1 - np.abs(((x + .5) % 1) * 2 - 1) * 1.0, 0, 1) ** 1.5      # onda de pliegue, afilada

class Calco:
    """dibujo plano pegado a una pieza: triangulos propios que siguen la tela"""
    def __init__(s, pieza, poly, color, alto=.0012, dire=(0, 1, 0), paso=.006, plano_mundo=None, mat=None, linea=None, r=.0009, trazos=None, fondo=1.):
        """poly: lista de contornos 2D (x,z) en reposo; dire: hacia donde se proyecta"""
        s.p, s.alto = pieza, alto; polys = poly if isinstance(poly[0][0], (list, tuple, np.ndarray)) else [poly]
        a3 = plano_mundo or (lambda x, z: (x, -fondo, z) if dire[1] > 0 else (x, fondo, z)); I, B, F = [], [], []; k = 0
        for q in polys:
            q = np.asarray(q, float); q = np.vstack([np.linspace(a, b, max(2, int(np.linalg.norm(b - a) / paso) + 1))[:-1] for a, b in zip(q, np.roll(q, -1, 0))]); n = len(q)
            x0, x1 = q.min(0), q.max(0); g = np.array([(x, z) for x in np.arange(x0[0] + paso / 2, x1[0], paso) for z in np.arange(x0[1] + paso / 2, x1[1], paso)]).reshape(-1, 2)
            if len(g): g = g[np.min(np.linalg.norm(g[:, None] - q[None], axis=2), axis=1) > paso * .45]
            P = [Vector(p) for p in np.vstack([q, g])]; r_ = delaunay_2d_cdt(P, [], [list(range(n))], 1, 1e-6); v = [tuple(p) for p in r_[0]]
            i, b = pieza.proyecta([a3(*p) for p in v], dire, 0.); I.append(i); B.append(b); f = np.array([t for t in r_[2] if len(t) == 3]); F.append(f + k); k += len(v)
            if linea and trazos is not None:
                ii, bb = pieza.proyecta([a3(*p) for p in np.vstack([q, q[:1]])], dire, 0.); trazos.puntos(pieza, ii, bb, r, 'parejo', max(30, 2 * len(q)), alto + .0003)
        s.I, s.B, F = np.vstack(I), np.vstack(B), np.vstack(F); V = s.calcula(); N = normales(V, np.hstack([F, np.full((len(F), 1), -1)])); n = (pieza.N[s.I] * s.B[..., None]).sum(1)
        if (N * n).sum() < 0: F = F[:, ::-1]
        s.m = Malla('calco', V, np.hstack([F, np.full((len(F), 1), -1)]), [mat or plano(color)], contorno=0, grueso=0, sombra=False)
    def calcula(s): return ((s.p.P[s.I] + s.p.N[s.I] * s.alto) * s.B[..., None]).sum(1)
    def actualiza(s): s.m.pon(s.calcula())

class Vestido(Persona):
    """utilidades de ropa sobre Persona"""
    def _tela(s): return s.c.V[UT].copy()
    def linea(s, pieza, pts, r=.0008, perf='fino', dire=(0, 1, 0), n=None, sube=.0003, t=None):
        """linea de tinta en la prenda. pts: (x,z) vistos de frente, o (x,y,z)"""
        P = [(p[0], (-1 if dire[1] > 0 else 1), p[1]) if len(p) == 2 else p for p in pts]
        if len(pts[0]) == 2: P = [tuple(q) for q in remuestrea(np.array(P, float), max(6, len(P) * 4))]
        I, B = pieza.proyecta(P, dire, 0. if len(pts[0]) == 2 else .5); (t or s.tr).puntos(pieza, I, B, r, perf, n or 30, sube)
    def calco(s, *a, **k): k = Calco(*a, **k); s.trazos.append(k); return k
    def banda(s, nombre, anillo, Wa, dirv, largo, encoge=.9, abulta=.006, mats=None, filas=6, n=44, costillas=1, r=.0006):
        """puno, cintura o cuello acanalado que nace del borde de una prenda"""
        P = np.vstack([anillo, anillo[:1]]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; x = np.linspace(0, L[-1], n, endpoint=False)
        Q = np.stack([np.interp(x, L, P[:, k]) for k in range(3)], 1); Wq = Wa[np.searchsorted(L, x, 'right') - 1]; ce = Q.mean(0); d = np.asarray(dirv, float); V = []
        for i, t in enumerate(np.linspace(-.12, 1, filas)):
            e = 1 + (encoge - 1) * suave(t, 0, .45) - (.05 if i == filas - 1 else 0); o = Q - ce; o = o - np.outer(o @ d, d) * suave(t, 0, 1); u_ = o / np.linalg.norm(o, axis=1, keepdims=True)
            V.append(ce + (Q - ce - o) + o * e + u_ * abulta * (math.sin(math.pi * np.clip(t, 0, 1)) + .3) + d * largo * t)
        V = np.vstack(V); F = tubo_caras(filas, n)
        if (normales(V, F) * (V - ce)).sum() < 0: F = F[:, ::-1]
        V, F, Wb, idm = espesa(V, F, np.vstack([Wq] * filas), .004); p = s._pieza(nombre, V, F, Wb, mats, idm=idm)
        if costillas:
            for j in range(0, n, costillas): s.tr.puntos(p, np.array([[j + n * i] for i in range(1, filas)]), np.ones((filas - 1, 1)), r, 'fino', 10, .0002)
        return p

    # ------------------------------------------------ torso (buzo, chaqueta, camisa)
    def torso(s, nombre, mats, zbajo, holgura=.012, manga=1., holg_manga=.010, abre=None, cae=.02, liso=8, sub=2, pliegues=.006, grosor=.005, zcuello=None, rcuello=.066, escote=.03, semilla=1, fondo_y=None, codo=1., vuelo=0.):
        """prenda de torso y mangas. abre(z)->media abertura delantera; manga = fraccion del brazo cubierta"""
        c = s.c; V = s._tela(); H = lambda b: c.H[HUESO[b]]; wb = rama(c, 'upperarm01.L', 'upperarm01.R')[UT]; wl = rama(c, 'upperleg01.L', 'upperleg01.R')[UT]
        so, ta = {}, {}
        T = np.zeros(len(V)); lado = np.where(V[:, 0] > 0, 1, -1); A = np.zeros(len(V))
        for sg, l in ((1, 'L'), (-1, 'R')):
            a, b, m = H(f'upperarm01.{l}'), H(f'lowerarm01.{l}'), H(f'wrist.{l}'); k = lado == sg
            t1 = (V - a) @ unit(b - a) / np.linalg.norm(b - a); t2 = 1 + (V - b) @ unit(m - b) / np.linalg.norm(m - b); T[k] = np.where(t1 < 1, t1, t2)[k]
        brazo = wb > .5
        zc = zcuello or H('neck01')[2] + .01
        ok = np.where(brazo, (T < manga * 2) if manga > 0 else False, (V[:, 2] > zbajo - .02) & (wl < 1.1)); yn = H('neck01')[1]; dn = np.hypot(V[:, 0], (V[:, 1] - yn) * np.where(V[:, 1] < yn, .85, 1.)); ok &= ~(~brazo & ((V[:, 2] > zc + .05) | ((dn < rcuello) & (V[:, 2] > np.where(V[:, 1] > yn, zc - .015, zc - .10)))))
        if not manga: ok &= wb < .30
        ok &= ~((abs(V[:, 0]) < H('upperarm01.L')[0] * 1.6) & (V[:, 2] < zbajo - .02))
        N = normales(V, FT); eje = np.array([0, V[(wb < .1) & (V[:, 2] > zbajo)][:, 1].mean() * .5 + .0]); tw = 1 - suave(wb, .25, .8)
        Vc = cuelga(V, (wb < .85) & (V[:, 2] > zbajo - .12), eje, holgura, cae, desde=H('upperarm01.L')[2] - .02)
        if vuelo: Vc[:, :2] += (Vc[:, :2] - eje) * (vuelo * suave(-Vc[:, 2], -H('spine02')[2], -zbajo))[:, None]
        Vm = V + N * (holg_manga * (1 - .15 * suave(T, .2, 1.9)))[:, None]; V = Vm + (Vc - Vm) * tw[:, None]
        if not manga: V = V - N * (.016 * np.maximum(suave(np.abs(V[:, 0]), .072, .098) * (V[:, 2] > zc - .14), 1.3 * suave(V[:, 1], yn - .01, yn + .03) * (V[:, 2] > zc - .30)))[:, None]      # camisa bajo chaqueta: no asoma en el hombro
        f_ = FT[ok[np.maximum(FT, 0)].all(1)]; _, co = sp.csgraph.connected_components(vecinos(f_, len(V)), directed=False); ok &= co == np.bincount(co[f_[f_ >= 0]]).argmax()      # solo el trozo grande
        F, u, _ = caja_caras(FT, ok); V, Wp, T, brz = V[u], WT[u], T[u], wb[u]
        V = alisa(V, F, liso, .5)
        # bordes rectos: abajo a zbajo, mangas perpendiculares
        if abre:
            cx = np.where(F < 0, 0, V[np.maximum(F, 0), 0]).sum(1) / (F >= 0).sum(1); cy = V[F[:, 0], 1]; cz = V[F[:, 0], 2]; ab = np.array([abre(z) for z in cz])
            qu = (cy < min(eje[1], yn - .02)) & (np.abs(cx) < ab) & (brz[F[:, 0]] < .5); F2 = F[~qu]; u2 = np.unique(F2[F2 >= 0]); r = np.full(len(V), -1); r[u2] = np.arange(len(u2)); F = np.where(F2 < 0, -1, r[np.maximum(F2, 0)]); V, Wp, T, brz = V[u2], Wp[u2], T[u2], brz[u2]
        for an in bordes(F):
            z = V[an]
            if brz[an].mean() > .5:
                sg = 1 if z[:, 0].mean() > 0 else -1; l = 'L' if sg > 0 else 'R'; b, m = (H(f'lowerarm01.{l}'), H(f'wrist.{l}')) if manga > .55 else (H(f'upperarm01.{l}'), H(f'lowerarm01.{l}')); d = unit(m - b); tt = manga * 2 - 1 if manga > .55 else manga * 2
                V[an] += np.outer((b + (m - b) * tt - z) @ d, d); so['puno' + l] = an
            else:
                lo = an[V[an][:, 2] < zbajo + .045]; V[lo, 2] = zbajo
                if abre:
                    fr = an[(V[an][:, 1] < eje[1]) & (V[an][:, 2] >= zbajo - .001) & (np.abs(V[an][:, 0]) < np.array([abre(q) for q in V[an][:, 2]]) + .03)]
                    V[fr, 0] = np.where(V[fr, 0] > 0, 1, -1) * np.array([abre(q) for q in V[fr, 2]])
        for an in bordes(F):                                   # escote redondo y parejo
            q = V[an]; m = (np.hypot(q[:, 0], q[:, 1] - yn) < rcuello * 1.9) & (q[:, 2] > zc - .16) & (brz[an] < .4)
            if abre: m &= np.abs(q[:, 0]) > np.array([abre(z) for z in q[:, 2]]) + .002 if m.sum() else m
            if m.sum() > 4:
                for _ in range(30): V[an] = np.where(m[:, None], V[an] * .5 + .25 * (np.roll(V[an], 1, 0) + np.roll(V[an], -1, 0)), V[an])
                k = m if not abre else m & (np.roll(m, 1) & np.roll(m, -1)); g = np.arctan2(V[an][:, 0], -(V[an][:, 1] - yn)); zz = zc + .012 - escote * suave(np.cos(g), .1, 1); r_ = np.hypot(V[an][:, 0], V[an][:, 1] - yn); R_ = rcuello * 1.06
                if not manga: zz = zz - .10 * suave(-np.cos(g), .0, .6)          # por detras queda bajo la chaqueta
                N3 = np.stack([np.sin(g) * R_, yn - np.cos(g) * R_ * 1.12, zz], 1); V[an] = np.where(k[:, None], V[an] * .15 + N3 * .85, V[an])
        V = alisa(V, F, 5, .45)
        Tm, bz = T[:, None], brz[:, None]
        for _ in range(sub):
            S, F, ori = subdivide(F, len(V)); V = S @ V; Wp = np.asarray(S @ Wp, np.float32); Tm = S @ Tm; bz = S @ bz
        T, brz = Tm[:, 0], bz[:, 0]; N = normales(V, F); rng = np.random.default_rng(semilla)
        # pliegues: codo, puno y costados
        if pliegues:
            d = np.zeros(len(V))
            for sg, l in ((1, 'L'), (-1, 'R')):
                k = (V[:, 0] * sg > 0); a, b, m = H(f'upperarm01.{l}'), H(f'lowerarm01.{l}'), H(f'wrist.{l}'); ax = unit(m - b); q = V - b; q = q - np.outer(q @ ax, ax); ph = np.arctan2(q @ np.array([0, -1., 0]), q @ unit(np.cross(ax, (0, -1, 0)))); f1, f2, f3 = rng.uniform(0, 1, 3)
                e = np.exp(-((T - 1.0) / .28) ** 2) * codo; d += k * suave(brz, .4, .8) * e * cresta(T * 3.4 + .22 * np.sin(ph + f1 * 6) + f1) * (.55 + .45 * np.cos(ph + sg * .6)) * 1.25
                e = suave(T, 1.45, 1.85) * (manga > .9); d += k * suave(brz, .4, .8) * e * cresta(T * 4.2 + .30 * np.sin(ph * 1 + f2 * 6) + f2) * (.6 + .4 * np.sin(ph * 2 + f3 * 6))
                e = np.exp(-((T - .22) / .2) ** 2); d += k * suave(brz, .15, .6) * e * cresta(T * 4 + .5 * np.sin(ph + f3 * 6)) * .6
            tz = suave(-V[:, 2], -(zbajo + .20), -zbajo - .01) * (1 - suave(brz, .1, .4)); th = np.arctan2(V[:, 0], -(V[:, 1] - eje[1])); d += tz * cresta(V[:, 2] / .10 + .9 * np.sin(th * 1.5 + rng.uniform(0, 6)) + .25 * np.sin(th * 4)) * (.35 + .65 * np.abs(np.sin(th))) * .9
            V = V + N * (d * pliegues)[:, None]
            zh_, zs = zbajo, H('upperarm01.L')[2]; w_ = H('upperarm01.L')[0]; alt = zs - zh_; f = pliegues / .010; s.plg = []
            for sg, l_ in ((1, 0), (-1, 1)):
                for P_, an_, al_ in (([(w_ * .98, zs - .10), (w_ * .78, zs - .17 - .02 * l_), (w_ * .50, zs - .20 - .02 * l_)], .030, .011), ([(w_ * 1.0, zs - .17), (w_ * .84, zs - .26), (w_ * .72 - .01 * l_, zs - .36)], .026, .010), ([(w_ * 1.06, zh_ + .16), (w_ * .80, zh_ + .105 + .02 * l_), (w_ * .52, zh_ + .095)], .030, .012), ([(w_ * 1.05, zh_ + .085), (w_ * .86, zh_ + .045), (w_ * .62, zh_ + .030)], .022, .009)):
                    if abre and P_[-1][0] < abre(P_[-1][1]) + .02: P_ = [(max(x, abre(z) + .02), z) for x, z in P_]
                    P_ = [(sg * x, z) for x, z in P_]; V = surco(V, N, P_ if sg > 0 else P_[::-1], an_, al_ * f); s.plg.append(P_)
                    V = surco(V, N, [(-x, z) for x, z in P_], an_, al_ * f, 1)
        s.Trop, s.brz = T, brz; Va, Fa, Wa, idm = espesa(V, F, Wp, grosor, dentro=len(mats) - 1 if len(mats) > 1 else 0); p = s._pieza(nombre, Va, Fa, Wa, mats, idm=idm); p.ext = (V, F, Wp); p.T, p.brz = T, brz; p.eje = eje
        p.an = {}
        for P_ in (s.plg if pliegues and manga else ()): s.linea(p, P_, .0009, 'entra')
        for an in bordes(F):
            z = V[an]; m = brz[an].mean()
            p.an['puno' + ('L' if z[:, 0].mean() > 0 else 'R') if m > .5 else ('cuello' if z[:, 2].mean() > zc - .12 and 'cuello' not in p.an else 'bajo')] = an
        return p
    # ------------------------------------------------ pantalon
    def pantalon(s, mats, zcint, ztob, holgura=.010, cae=.0, recto=.45, pliegues=.006, sub=2, semilla=2, entalla=0., nombre='pantalon'):
        c = s.c; V = s._tela(); N = normales(V, FT); H = lambda b: c.H[HUESO[b]]; wb = rama(c, 'upperarm01.L', 'upperarm01.R')[UT]; zp = H('upperleg01.L')[2]; piso = V[:, 2].min()
        ok = (wb < .3) & (V[:, 2] < zcint + .02) & (V[:, 2] > ztob - .012); V = V + N * (holgura * .5)
        for sg, l in ((1, 'L'), (-1, 'R')):
            k = (V[:, 0] * sg > 0) & (V[:, 2] < zp - .06); ro, to = H(f'lowerleg01.{l}'), H(f'foot.{l}'); ca = H(f'upperleg01.{l}')
            z = V[k, 2]; ex = np.where(z > ro[2], ro[0] + (ca[0] - ro[0]) * (z - ro[2]) / (ca[2] - ro[2]), to[0] + (ro[0] - to[0]) * (z - to[2]) / (ro[2] - to[2])); ey = np.where(z > ro[2], ro[1] + (ca[1] - ro[1]) * (z - ro[2]) / (ca[2] - ro[2]), to[1] + (ro[1] - to[1]) * (z - to[2]) / (ro[2] - to[2])) 
            q = np.stack([V[k, 0] - ex, V[k, 1] - ey], 1); r = np.linalg.norm(q, axis=1); rr = np.interp(z, [ztob, ro[2], zp], [s.bota[0], s.bota[1], s.bota[2]]); f = suave(-z, -zp + .05, -zp + .16) * recto + 0; R = r * (1 - f) + rr * f + holgura * .5
            V[k, 0] = ex + q[:, 0] / r * R; V[k, 1] = ey + q[:, 1] / r * R
        F, u, _ = caja_caras(FT, ok); V, Wp = alisa(V[u], F, 6, .5), WT[u]
        for an in bordes(F):
            z = V[an][:, 2].mean(); V[an, 2] = zcint if z > zp - .1 else ztob
        V = alisa(V, F, 2, .4)
        for _ in range(sub):
            S, F, o = subdivide(F, len(V)); V = S @ V; Wp = np.asarray(S @ Wp, np.float32)
        if pliegues:
            N = normales(V, F); d = np.zeros(len(V)); rng = np.random.default_rng(semilla)
            for sg, l in ((1, 'L'), (-1, 'R')):
                ro, to = H(f'lowerleg01.{l}'), H(f'foot.{l}'); k = V[:, 0] * sg > 0; ph = np.arctan2(V[:, 0] - ro[0], -(V[:, 1] - ro[1])); f1, f2 = rng.uniform(0, 1, 2)
                d += k * np.exp(-((V[:, 2] - ro[2] + .02) / .055) ** 2) * cresta((V[:, 2] - ro[2]) / .060 + .35 * np.sin(ph + f1 * 6)) * (.5 + .5 * np.abs(np.sin(ph))) * .9
                d += k * suave(-V[:, 2], -ztob - .15, -ztob - .03) * cresta((V[:, 2] - ztob) / .062 + .4 * np.sin(ph * 1 + f2 * 6)) * (.6 + .4 * np.cos(ph * 2 + f1 * 6)) * 1.3
                d += k * np.exp(-((V[:, 2] - zp + .06) / .06) ** 2) * cresta((V[:, 2] - zp) / .05 - abs(ph) * .35) * suave(np.cos(ph), .0, .8) * .8
            V = V + N * (d * pliegues)[:, None]
        if pliegues:
            N = normales(V, F); f = pliegues / .008
            for sg, l in ((1, 'L'), (-1, 'R')):
                ro, to, ca = H(f'lowerleg01.{l}'), H(f'foot.{l}'), H(f'upperleg01.{l}'); g = .01 * (sg < 0)
                for P_, w_, a_ in (([(ro[0] + sg * .060, ro[2] + .050 + g), (ro[0] + sg * .020, ro[2] + .012), (ro[0] - sg * .030, ro[2] + .020)], .024, .009), ([(ro[0] - sg * .058, ro[2] - .020 - g), (ro[0] - sg * .015, ro[2] - .050), (ro[0] + sg * .030, ro[2] - .040)], .022, .008),
                                  ([(to[0] - sg * .055, ztob + .100), (to[0], ztob + .062 + g), (to[0] + sg * .045, ztob + .072)], .022, .009), ([(to[0] + sg * .055, ztob + .055), (to[0], ztob + .026), (to[0] - sg * .040, ztob + .034)], .018, .009),
                                  ([(sg * .010, ca[2] - .070), (sg * .050, ca[2] - .050 + g), (sg * .100, ca[2] - .010)], .024, .008)):
                    V = surco(V, N, P_ if (P_[0][0] - P_[-1][0]) > 0 else P_[::-1], w_, a_ * f); V = surco(V, N, [(x, z + .01) for x, z in P_], w_, a_ * f, 1)
        Va, Fa, Wa, idm = espesa(V, F, Wp, .004, dentro=len(mats) - 1 if len(mats) > 1 else 0); p = s._pieza(nombre, Va, Fa, Wa, mats, idm=idm); p.ext = (V, F, Wp); return p
    bota = (.052, .062, .085)       # radio del pantalon en tobillo, rodilla y muslo

    # ------------------------------------------------ arrugas de tinta
    def arruga_brazo(s, p, l, T0, f0, f1, dT=.1, r=.0009, perf='entra'):
        """linea alrededor de la manga: T 0 hombro, 1 codo, 2 muneca; f = angulo (0 = frente, 90 = hacia fuera/arriba)"""
        c = s.c; h = lambda b: c.H[HUESO[f'{b}.{l}']]; a, b, m = h('upperarm01'), h('lowerarm01'), h('wrist'); sg = 1 if l == 'L' else -1; I, B = [], []
        for t in np.linspace(0, 1, 9):
            T = T0 + dT * t; o, ax = (a + (b - a) * T, unit(b - a)) if T < 1 else (b + (m - b) * (T - 1), unit(m - b)); e2 = unit(np.cross(ax, (0, -1, 0))) * sg; e1 = np.cross(e2, ax) * sg; e1 = e1 if e1[1] < 0 else -e1; e2 = e2 if e2[2] > 0 else -e2
            f = math.radians(f0 + (f1 - f0) * t); d = e1 * math.cos(f) + e2 * math.sin(f); i, w = p.proyecta([o + d * .16], -d, 0.); I.append(i[0]); B.append(w[0])
        s.tr.puntos(p, I, B, r, perf, 24, .0003)
    def arrugas_brazos(s, p, fuerza=1.):
        for l, k in (('L', 0), ('R', 1)):
            for T, a, b, d, r in ((1.05, -80, -20, .05, 1.2), (1.17, -65, 15, .04, .9), (.12, -75, -25, .16, 1.1), (1.62, 60, -10, .12, .9), (1.75, -60, 0, .05, .8), (.55, 70, 20, .16, .7)):
                s.arruga_brazo(p, l, T + .03 * k, a + 12 * k, b - 8 * k, d, .00085 * r * fuerza)
    def arrugas_piernas(s, p, ztob, fuerza=1.):
        c = s.c
        for sg, l in ((1, 'L'), (-1, 'R')):
            ro, to, ca = (c.H[HUESO[f'{b}.{l}']] for b in ('lowerleg01', 'foot', 'upperleg01')); x = ro[0]; q = lambda *P: s.linea(p, [(x + sg * a, z) for a, z in P], .0009 * fuerza, 'entra')
            q((-.050, ro[2] + .030), (-.020, ro[2] + .018), (.012, ro[2] + .022)); q((.052, ro[2] - .008), (.022, ro[2] - .020), (-.012, ro[2] - .014)); q((-.048, ro[2] - .045), (-.022, ro[2] - .052), (.004, ro[2] - .046))
            x = to[0]; q((.046, ztob + .060), (.012, ztob + .044), (-.016, ztob + .050)); q((-.046, ztob + .030), (-.012, ztob + .020), (.020, ztob + .026)); q((.044, ztob + .115), (.018, ztob + .100), (.002, ztob + .104))
            q2 = lambda *P: s.linea(p, [(sg * a, z) for a, z in P], .0009 * fuerza, 'entra'); z = ca[2]; q2((.012, z - .058), (.045, z - .046), (.085, z - .020)); q2((.016, z - .080), (.050, z - .078), (.075, z - .062))
    def costuras_jean(s, p, zcint):
        z = zcint; s.linea(p, [(0, z), (.002, z - .06), (.001, z - .115)], .0008, 'parejo'); s.linea(p, [(.020, z - .02), (.021, z - .06), (.014, z - .095), (.002, z - .108)], .0006, 'parejo')
        for sg in (1, -1): s.linea(p, [(sg * .060, z - .012), (sg * .072, z - .048), (sg * .112, z - .066)], .0009, 'parejo'); s.linea(p, [(sg * .054, z - .012), (sg * .067, z - .053), (sg * .110, z - .072)], .0005, 'parejo')
    # ------------------------------------------------ calzado
    def zapatos(s, mats, largo=None, ancho=1., alto=.085, suela=.026, punta=1., cana=0., cordones='#FFFFFF', puntera=None, tacon=.0, sucre=None):
        """zapato por secciones: capellada, suela, puntera y cordones. mats=(capellada, suela, forro)"""
        c = s.c; s.zap = {}
        for sg, l in ((1, 'L'), (-1, 'R')):
            k = CENEFA & (c.peso_rama(f'foot.{l}') > .5) & (c.V[:, 0] * sg > 0); f = c.V[k]; piso = f[:, 2].min(); y0, y1 = f[:, 1].max() + .012, f[:, 1].min() - .022; L = y0 - y1; an = ancho * L * .195
            tob = c.H[HUESO[f'foot.{l}']]; pt = c.H[HUESO[f'toe2-1.{l}']]; x0 = tob[0]; dx = (pt[0] - tob[0]) / max(1e-6, (tob[1] - pt[1]))
            t = np.linspace(0, 1, 26); y = y0 - t * L; cx = x0 + np.maximum(0, tob[1] - y) * dx * .9
            w = an * np.interp(t, [0, .04, .12, .3, .5, .7, .85, .94, .985, 1], [.30, .55, .72, .74, .80, 1.0, .98, .80, .50, .22]); w = np.convolve(np.pad(w, 1, 'edge'), [.25, .5, .25], 'valid')
            h = alto * np.interp(t, [0, .04, .12, .30, .42, .55, .70, .85, .95, 1], [.78, .95, 1.02, 1.05, .95, .72, .52, .46, .36, .14]) * 1.0
            m = 22; a = np.linspace(-.10, math.pi + .10, m); V = []
            for i in range(26):
                ca, sa = np.cos(a), np.sin(a); ex = .62 if t[i] > .55 else .8; X = cx[i] + w[i] * np.sign(ca) * np.abs(ca) ** ex * (1 - .30 * np.clip(sa, 0, 1) ** 2 * (t[i] < .5)); Z = piso + suela * .6 + h[i] * np.sign(sa) * np.abs(sa) ** .9; V.append(np.stack([X, np.full(m, y[i]) + (0 if t[i] > .1 else -.0), Z], 1))
            V = np.vstack(V); i, j = np.meshgrid(np.arange(25), np.arange(m - 1), indexing='ij'); q = i * m + j; F = np.stack([q, q + 1, q + m + 1, q + m], -1).reshape(-1, 4)
            cap = np.array([[0 * m + j, 0 * m + j + 1, 0 * m + m - 2 - j, 0 * m + m - 1 - j] for j in range(m // 2 - 1)]); F = np.vstack([F, cap, cap[:, ::-1] + 25 * m])
            # boca del zapato: se abre donde entra el tobillo
            cy = V[np.maximum(F, 0)].mean(1); tapa = (cy[:, 2] > piso + suela + alto * .86) & (cy[:, 1] > tob[1] - .045) & (cy[:, 1] < tob[1] + .05); F = F[~tapa] if not cana else F
            if (normales(V, F) * (V - V.mean(0))).sum() < 0: F = F[:, ::-1]
            Wz = np.zeros((len(V), NB), np.float32); td = suave(-V[:, 1], -(pt[1] + .02), -(pt[1] - .02)); Wz[:, HUESO[f'foot.{l}']] = 1 - td; Wz[:, HUESO[f'toe2-1.{l}']] = td; s._dedo = td
            up = s._pieza(f'zapato {l}', V, F, Wz, [mats[0]] + ([puntera] if puntera else []), idm=(cy[~tapa if not cana else slice(None)][:, 1] < y1 + L * .19).astype(int) if puntera else None, sub=1)
            # suela
            n2 = 60; ang = np.linspace(0, 1, 30); wS = np.interp(ang, t, w) + .006; yS = y0 + .005 - ang * (L + .010); cS = np.interp(ang, t, cx); cont = np.vstack([np.stack([cS + wS, yS], 1), np.stack([cS - wS, yS], 1)[::-1]]); cont = np.vstack([cont, cont[:1]]); cont = remuestrea(cont, n2 + 1)[:-1]; ce = cont.mean(0)
            perf = [(0, .90), (.12, 1.0), (.55, 1.02), (.88, 1.0), (1, .95)]; tk = lambda yy: 1 + tacon * suave(yy, y0 - L * .38, y0 - L * .28); V2 = np.vstack([np.column_stack([ce + (cont - ce) * [e, 1 + (e - 1) * .5], piso - .002 + suela * z * tk(cont[:, 1]) + .006 * suave(-cont[:, 1], -y1 - L * .16, -y1) * (1 - z)]) for z, e in perf])
            F2 = tubo_caras(5, n2); mid = np.array([[i, i + 1, n2 - 2 - i, n2 - 1 - i] for i in range(n2 // 2 - 1)]); F2 = np.vstack([F2, mid[:, ::-1], mid + 4 * n2])
            if (normales(V2, F2) * (V2 - V2.mean(0))).sum() < 0: F2 = F2[:, ::-1]
            td = suave(-V2[:, 1], -(pt[1] + .02), -(pt[1] - .02)); W2 = np.zeros((len(V2), NB), np.float32); W2[:, HUESO[f'foot.{l}']] = 1 - td; W2[:, HUESO[f'toe2-1.{l}']] = td
            su = s._pieza(f'suela {l}', V2, F2, W2, [mats[1]], sub=1)
            if cordones:
                for i, tt in enumerate((.44, .51, .58, .65)):
                    yy = y0 - tt * L; xx = np.interp(tt, t, cx); ww = np.interp(tt, t, w) * .46; P = [(xx + ww * u_, yy - .004 * abs(u_), 1) for u_ in np.linspace(-1, 1, 7)]; I, B = up.proyecta(P, (0, 0, -1), 0.)
                    s.tcord.puntos(up, I, B, .0062, lambda x: np.ones_like(x), 14, .0016)
                    s.tr.puntos(up, I, B, .0074, lambda x: np.ones_like(x), 14, -.0008)
            yy = [y0 - L * .70, y0 - L * .74, y0 - L * .70]; I, B = up.proyecta([(np.interp(.72, t, cx) + x * an * .85, y0 - L * (.72 + .05 * (1 - x * x)), 1) for x in np.linspace(-1, 1, 9)], (0, 0, -1), 0.); s.tr.puntos(up, I, B, .0009, 'fino', 24, .0003)
            s.zap[l] = (up, su)

    # ------------------------------------------------ pelo
    def dirp(s, az, el):
        """direccion desde el centro del craneo. az 0 = frente, + = su izquierda; el 90 = coronilla"""
        a, e = math.radians(az), math.radians(el); return np.array([math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)])
    def crn(s, az, el, m=.006):
        """punto sobre el craneo + margen"""
        d = s.dirp(az, el)
        if not hasattr(s, '_bc'):
            F, u, _ = caja_caras(FC, CENEFA & (s.wcab > .8) & (abs(s.c.V[:, 0] - s.crc[0]) < s.crr[0] * 1.02)); s._bc = BVHTree.FromPolygons([Vector(p) for p in s.c.V[u]], [tuple(int(x) for x in f if x >= 0) for f in F])
        h = s._bc.ray_cast(Vector(s.crc + d * .6), Vector(-d)); p = np.array(h[0]) if h[0] is not None else s.crc + d * s.crr.mean(); return p + d * m
    def mecha(s, vias, cae=(), ancho=.03, grueso=.30, perf=None, n=18, m=8, W=None, gira=0., liso=14):
        """mechon: vias = [(az, el, margen)] sobre el craneo, luego puntos absolutos `cae`. Devuelve nada; se junta en cierra_pelo"""
        P = []
        for i, (a, b) in enumerate(zip(vias, vias[1:])):
            for t in np.linspace(0, 1, 7)[:-1 if i < len(vias) - 2 else None]:
                d0, d1 = s.dirp(*a[:2]), s.dirp(*b[:2]); d = unit(d0 * (1 - t) + d1 * t); az = math.degrees(math.atan2(d[0], -d[1])); el = math.degrees(math.asin(np.clip(d[2], -1, 1))); P.append(s.crn(az, el, a[2] * (1 - t) + b[2] * t))
        P = np.vstack([np.array(P).reshape(-1, 3)] + ([np.array(cae)] if len(cae) else [])); P = remuestrea(P, 40)
        for _ in range(liso): P[1:-1] += .5 * (P[:-2] + P[2:] - 2 * P[1:-1]) * .9
        P = remuestrea(P, n); ce = s.crc; N = P - ce; N[:, 2] *= suave(P[:, 2], ce[2] - .04, ce[2] + .04); N /= np.linalg.norm(N, axis=1, keepdims=True)
        if gira: T = np.gradient(P, axis=0); N = np.array([rodrigues(t, math.radians(gira)) @ q for t, q in zip(T, N)])
        t = np.linspace(0, 1, n); f = perf or (lambda t: np.interp(t, [0, .12, .5, .85, 1], [.45, .9, 1, .62, .03])); V = tubo(P, ancho / 2 * f(t), m, N, grueso)
        F = tubo_caras(n, m); F = np.vstack([F, [[0, 1, 2, 3], [0, 3, 4, 7], [4, 5, 6, 7]] if m == 8 else np.zeros((0, 4), int)])
        k = sum(len(x[0]) for x in s._mech); s._mech.append((V, F + k, np.clip(np.repeat(f(t), m) * 1.8, .12, 1))); return P
    def gorra_pelo(s, linea_pelo, m=.008, mats=None, sub=1, **k):
        """capa base pegada al craneo por encima de la linea de pelo linea_pelo(az)->elevacion minima"""
        V = s.c.V; q = V - s.crc; az = np.degrees(np.arctan2(q[:, 0], -q[:, 1])); el = np.degrees(np.arcsin(q[:, 2] / np.linalg.norm(q, axis=1))); ok = CENEFA & (s.wcab > .6) & (el > np.array([linea_pelo(a) for a in az]) - 4) & (np.abs(q[:, 0]) < s.crr[0] * 1.05)
        F, u, _ = caja_caras(FC, ok); N = normales(V, FC)[u]; P = alisa(V[u] + N * m, F, 3)
        for an in bordes(F)[:1]:
            z = P[an]; a = az[u][an]; 
            P[an] = np.array([s.crn(x, linea_pelo(x), m * .7) for x in a])
        w = np.zeros((len(P), NB), np.float32); w[:, s.HE] = 1; return s._pieza('capa pelo', P, F, w, mats, sub=sub, **k)
    def cierra_pelo(s, mats, largo=None, contorno=.9, grueso=1.):
        V = np.vstack([x[0] for x in s._mech]); F = np.vstack([x[1] for x in s._mech]); W = np.zeros((len(V), NB), np.float32); W[:, s.HE] = 1
        if largo:                                    # la punta larga acompana a la espalda
            z0, z1 = largo; t = (1 - suave(V[:, 2], z1, z0)) * .85; W *= (1 - t)[:, None]; W[:, HUESO['spine01']] += t
        fi = np.concatenate([x[2] for x in s._mech]); contorno, grueso = fi * contorno, fi * grueso
        s._mech = []; return s._pieza('pelo', V, F, W, mats, sub=1, contorno=contorno, grueso=grueso)
    _mech = None
    def __init__(s):
        s._mech = []; super().__init__()
    def vestir(s): s.tr = Trazos('tinta ropa', TINTA); s.tcord = Trazos('cordones', '#F6F1EC'); s.trazos += [s.tr, s.tcord]

    def casco(s, nombre, borde, mats, m=.012, alto=1.0, filas=14, n=56, **k):
        """cupula sobre el craneo hasta la elevacion borde(az)"""
        V = []
        for t in np.linspace(0, 1, filas):
            for az in np.linspace(-180, 180, n, endpoint=False): e = 89.5 + (borde(az) - 89.5) * t; q = s.crn(az, e, m); q[2] += alto * (1 - t ** 2.2); V.append(q)
        V = np.array(V); F = tubo_caras(filas, n); F = F if (normales(V, F) * (V - s.crc)).sum() > 0 else F[:, ::-1]; Vs = alisa(V, F, 3)
        W = np.zeros((len(V), NB), np.float32); W[:, s.HE] = 1; return s._pieza(nombre, Vs, F, W, mats, sub=1, **k)
    def rodete(s, nombre, borde, mats, m=.012, a=.016, h=.030, n=72, cos_=0, **k):
        """vuelta de gorro: banda gruesa a lo largo del borde"""
        V = []; M = 12
        for az in np.linspace(-180, 180, n, endpoint=False):
            q = s.crn(az, borde(az), m); d = s.dirp(az, 0); t = np.array([0, 0, 1.]) * .97 - d * .24
            for j in range(M): u = 2 * math.pi * j / M; V.append(q + d * a * np.sign(math.cos(u)) * abs(math.cos(u)) ** .6 + t * h * np.sign(math.sin(u)) * abs(math.sin(u)) ** .6)
        V = np.array(V); i, j = np.meshgrid(np.arange(n), np.arange(M), indexing='ij'); F = np.stack([i * M + j, i * M + (j + 1) % M, ((i + 1) % n) * M + (j + 1) % M, ((i + 1) % n) * M + j], -1).reshape(-1, 4); ce = np.repeat(V.reshape(n, M, 3).mean(1), M, 0); F = F if (normales(V, F) * (V - ce)).sum() > 0 else F[:, ::-1]
        W = np.zeros((len(V), NB), np.float32); W[:, s.HE] = 1; p = s._pieza(nombre, V, F, W, mats, sub=1, **k)
        if cos_:
            for i in range(0, n, cos_): s.tr.puntos(p, np.array([[i * M + j] for j in (3, 2, 1, 0, M - 1, M - 2, M - 3)]), np.ones((7, 1)), .0009, 'fino', 14, .0004)
        return p
    def rizo(s, az, el, m, r=.011, w=.013, vueltas=1.4, cae=.022, f0=0., sg=1):
        """rizo en espiral que cuelga desde (az, el)"""
        q = s.crn(az, el, m); d = s.dirp(az, 0); l = np.cross(d, (0, 0, 1)); n = 26; t = np.linspace(0, 1, n); a = f0 + sg * t * vueltas * 2 * math.pi; rr = r * (1 - .45 * t)
        P = q + np.outer(np.cos(a) * rr, l) + np.outer(np.sin(a) * rr - cae * t, (0, 0, 1)) + np.outer(.006 * np.sin(a * .5) + t * .004, d); f = np.interp(t, [0, .1, .7, 1], [.6, 1, .85, .12]); V = tubo(P, w / 2 * f, 8, np.tile(d, (n, 1)), .75)
        F = np.vstack([tubo_caras(n, 8), [[0, 1, 2, 3], [0, 3, 4, 7], [4, 5, 6, 7]]]); k = sum(len(x[0]) for x in s._mech); s._mech.append((V, F + k, np.clip(np.repeat(f, 8), .2, 1)))

    def placa(s, poly, q, e1, e2, d, color, g=.004, linea=1., som=None, hueso='head'):
        """pieza rigida plana (parche, insignia): contorno 2D con grosor, en el marco (q, e1, e2), mirando a d"""
        P = np.asarray(poly, float); n = len(P); r = delaunay_2d_cdt([Vector(p) for p in P], [], [list(range(n))], 1, 1e-7); T = np.array(r[2]); X = q + np.outer(P[:, 0], e1) + np.outer(P[:, 1], e2); V = np.vstack([X + d * g, X - d * .004]); F = np.hstack([T, np.full((len(T), 1), -1)])
        if normales(V[:n], F).mean(0) @ d < 0: F = F[:, [0, 2, 1, 3]]
        i = np.arange(n); L = np.stack([i, np.roll(i, -1), np.roll(i, -1) + n, i + n], 1); ce = X.mean(0); L = L if (normales(V, L)[:n] * (X - ce)).sum() > 0 else L[:, ::-1]
        W = np.zeros((2 * n, NB), np.float32); W[:, HUESO[hueso]] = 1; return s._pieza('placa', V, np.vstack([F, L]), W, [plano(color) if som is None else toon(color, som)], contorno=.6 * linea, grueso=.25 * linea, sombra=False, liso=False)

    # ------------------------------------------------ capucha caida
    def capucha(s, mats, zc, rx=.080, ry=.072, a=.034, atras=.045, delante=.040, cy=.0, bolsa=1.):
        """rollo grueso alrededor del cuello + bolsa a la espalda"""
        c = s.c; n, m = 56, 16; V = []; ce = np.array([0, c.H[HUESO['neck01']][1] + cy])
        for i in range(n):
            t = 2 * math.pi * i / n; fr = (1 + math.cos(t)) / 2; d = np.array([math.sin(t), -math.cos(t)])             # fr 1 = delante
            r = a * (1.12 - .50 * suave(fr, .72, 1) + .10 * math.sin(3 * t + .6) * (1 - fr)); z = zc + atras * (1 - fr) - delante * suave(fr, .35, 1); P = np.array([d[0] * rx, d[1] * ry - .012 * suave(fr, .6, 1)]) + ce
            for j in range(m):
                q = 2 * math.pi * j / m; rr = r * (1 + .16 * cresta(j / m * 2 + .12 * math.sin(2 * t) + .1)); V.append((P[0] + d[0] * rr * math.cos(q) * .92, P[1] + d[1] * rr * math.cos(q) * .92, z + rr * 1.20 * math.sin(q) - .010 * math.cos(q)))
        V = np.array(V); i, j = np.meshgrid(np.arange(n), np.arange(m), indexing='ij'); F = np.stack([i * m + j, i * m + (j + 1) % m, ((i + 1) % n) * m + (j + 1) % m, ((i + 1) % n) * m + j], -1).reshape(-1, 4)
        ce3 = np.repeat(np.array([V[i * m:(i + 1) * m].mean(0) for i in range(n)]), m, 0)
        if (normales(V, F) * (V - ce3)).sum() < 0: F = F[:, ::-1]
        W = np.zeros((len(V), NB), np.float32); fr = (1 + np.cos(np.repeat(np.arange(n), m) * 2 * math.pi / n)) / 2; W[:, HUESO['spine01']] = .75; W[:, HUESO['neck01']] = .25; s.cap = p = s._pieza('capucha', V, F, W, mats, sub=1)
        for sg in (1, -1):                                             # quiebres
            for t0, dt, j0, j1 in ((.55, .10, 1, 6), (1.05, -.06, 0, 5), (1.7, .12, 1, 6), (2.4, .1, 0, 5)):
                I = []; 
                for u in np.linspace(0, 1, 7): t = (t0 + dt * u) * sg; k = int(round((t % (2 * math.pi)) / (2 * math.pi) * n)) % n; I.append(k * m + int(round(j0 + (j1 - j0) * u)))
                I = np.array(I)[:, None]; s.tr.puntos(p, I, np.ones((len(I), 1)), .0011, 'entra', 24, .0004)
        if bolsa:
            q = casquete(28, 8)[0]; Fq = casquete(28, 8)[1]; r = np.linalg.norm(q, axis=1); y0 = ce[1] + ry + .010; V = np.stack([q[:, 0] * .115 * bolsa * (1 - .18 * np.clip(-q[:, 1], 0, 1)), y0 + .050 * np.sqrt(np.maximum(0, 1 - r ** 2)) - .020 * r ** 2, zc - .035 + q[:, 1] * .105 * bolsa], 1)
            if normales(V, Fq)[0][1] < 0: Fq = np.where(Fq[:, [3]] < 0, np.stack([Fq[:, 0], Fq[:, 2], Fq[:, 1], Fq[:, 3]], 1), Fq[:, ::-1])
            W = np.zeros((len(V), NB), np.float32); W[:, HUESO['spine01']] = 1; s._pieza('bolsa capucha', V, Fq, W, mats)
    def cordon(s, P, r=.0042, color='#F6F1EC', punta=None, hueso='spine01', grueso=.9):
        """cordon de capucha que cuelga"""
        P = remuestrea(P, 16)
        if hasattr(s, 'buzo'):                                         # se apoya en el pecho
            for i in range(5, 16):
                h, w = s.buzo.proyecta([(P[i, 0], -1, P[i, 2])], (0, 1, 0), 0.); y_ = (s.buzo.R[h[0]] * w[0][:, None]).sum(0)[1] - r * 1.5; P[i, 1] += (y_ - P[i, 1]) * min(1, (i - 4) / 5)
            for _ in range(12): P[1:-1, 1] += .5 * (P[:-2, 1] + P[2:, 1] - 2 * P[1:-1, 1]) * .9
        V = tubo(P, np.full(16, r), 8); F = tubo_caras(16, 8); F = np.vstack([F, [[0, 1, 2, 3], [0, 3, 4, 7], [4, 5, 6, 7]], np.array([[3, 2, 1, 0], [7, 4, 3, 0], [7, 6, 5, 4]]) + 120])
        if (normales(V, F) * (V - np.repeat(P, 8, 0))).sum() < 0: F = np.where(F[:, ::-1] < 0, -1, F[:, ::-1])
        s._pieza('cordon', V, F, pesos_de(s.c, V), [toon(color, '#B9AECB')], contorno=1.2, grueso=grueso)
        q = P[-1]; b = casquete(12, 4)[0]; k = r * 1.7; V = tubo(np.array([q + [0, 0, .002], q, q - [0, 0, .010], q - [0, 0, .012]]), np.array([.3, 1, 1, .3]) * k, 8); F = tubo_caras(4, 8)
        if (normales(V, F) * (V - V.mean(0))).sum() < 0: F = F[:, ::-1]
        s._pieza('punta cordon', V, F, pesos_de(s.c, V), [toon(punta or color, '#8E82AE')], contorno=1.2, grueso=grueso)
    def bolsillo_canguro(s, p, z, ancho=.105, alto=.105, color=None):
        a, h = ancho, alto; pol = [(-a, z), (-a, z + h * .42), (-a * .62, z + h), (a * .62, z + h), (a, z + h * .42), (a, z)]
        s.calco(p, pol, '#000000', alto=.003, paso=.010, mat=color, linea=1, r=.0011, trazos=s.tr); 
        for sg in (1, -1): s.linea(p, [(sg * (a - .010), z + h * .40), (sg * a * .57, z + h * .90)], .0006, 'parejo', sube=.0036)

def interroga(x, z, h, g):
    """contorno del signo ? centrado en (x,z), alto h, grosor g -> [cuerpo, punto]"""
    r = h * .26; a = np.radians(np.linspace(200, -35, 16)); C = [(r * math.cos(t), h * .22 + r * math.sin(t)) for t in a] + [(r * .30, -h * .02), (0, -h * .12), (0, -h * .23)]; C = remuestrea(np.array(C), 30); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.stack([-T[:, 1], T[:, 0]], 1) * g / 2
    q = np.vstack([C + N, (C - N)[::-1]]); d = np.array([(-g / 2, -h * .5), (g / 2, -h * .5), (g / 2, -h * .5 + g), (-g / 2, -h * .5 + g)]) * 1.05
    return [[(x + u, z + v) for u, v in q], [(x + u, z + v) for u, v in d]]
