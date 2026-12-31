# Pintor de decorados: geometría 3D sencilla en metros (x derecha, y arriba, z hacia el fondo), rayos con Embree y acabado de cómic pintado.
# Línea fina del tono del objeto, aguadas grandes, luz a escalones con sombra violeta. Cada capa se pinta entera (lo tapado también) para el paralaje.
#   pip install numpy opencv-python-headless pillow embreex numba
import numpy as np, cv2, numba as nb, zlib
from embreex.rtcore_scene import EmbreeScene
from embreex.mesh_construction import TriangleMesh
nb.set_num_threads(2); cv2.setNumThreads(2)
hx = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255 if isinstance(c, str) else np.asarray(c, np.float32)
TAU = 2 * np.pi

# ---------------- ruido repetible (2 texturas), en metros ----------------
def _ruido(n, sx, sy, s):
    r = np.random.default_rng(s).standard_normal((n, n)).astype(np.float32); r = np.tile(r, (3, 3)); r = cv2.GaussianBlur(r, (0, 0), sx, sigmaY=sy)[n:2 * n, n:2 * n]
    r = (r - r.mean()) / r.std(); return (1 / (1 + np.exp(-1.7 * r))).astype(np.float32)
N_ = 1024
MANCHA = .6 * _ruido(N_, 60, 48, 1) + .4 * _ruido(N_, 16, 22, 2)       # aguadas anchas
SECO = .65 * _ruido(N_, 40, 3.2, 3) + .35 * _ruido(N_, 14, 1.8, 4)         # pincel seco, estirado en u
FINO = _ruido(N_, 2.2, 2.2, 5)
@nb.njit(parallel=True, fastmath=True)
def _mues(T, u, v, o):
    n, m, c = T.shape
    for i in nb.prange(len(u)):
        x = u[i] - np.floor(u[i]); y = v[i] - np.floor(v[i]); x *= m; y *= n; a = int(x); b = int(y); fx = x - a; fy = y - b; a %= m; b %= n; a1 = (a + 1) % m; b1 = (b + 1) % n
        for k in range(c): o[i, k] = (T[b, a, k] * (1 - fx) + T[b, a1, k] * fx) * (1 - fy) + (T[b1, a, k] * (1 - fx) + T[b1, a1, k] * fx) * fy
    return o
def mues(T, u, v):
    t = T if T.ndim == 3 else T[..., None]; o = _mues(t, np.asarray(u, np.float32), np.asarray(v, np.float32), np.empty((len(u), t.shape[2]), np.float32)); return o if T.ndim == 3 and t.shape[2] > 1 else o[:, 0]
def azar(i, s=0):   # número estable por celda, 0..1
    h = (np.asarray(i, np.int64) * 2654435761 + s * 40503 + 12345) & 0xFFFFFFFF; h ^= h >> 15; h = (h * 2246822519) & 0xFFFFFFFF; h ^= h >> 13; return (h & 0xFFFF).astype(np.float32) / 65535
suave = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))

# ---------------- materiales: color(u, v, h) con h = metros por píxel; celda(u, v) = número de pieza (donde cambia, hay línea fina) ----------------
class Liso:
    lw = .55; emis = 0.; vidrio = 0.; brillo = 0.
    def __init__(s, c, amp=.07, seco=.05, dir=0, **k): s.c = hx(c); s.amp, s.seco, s.dir = amp, seco, dir; s.__dict__.update(k)
    def lava(s, c, u, v, k=1.):
        a = mues(MANCHA, u * .21 + .13, v * .21 + .37) - .5; b = mues(SECO, (u if s.dir == 0 else v) * .24, (v if s.dir == 0 else u) * .3) - .5
        t = (a * s.amp * 2.3 + b * s.seco * 1.1) * k; return c * (1 + t[:, None] * np.array([.94, 1., 1.08], np.float32))
    def color(s, u, v, h): return s.lava(np.broadcast_to(s.c, (len(u), 3)), u, v)
    def celda(s, u, v): return None
class Sillar(Liso):   # bloques de piedra o ladrillo
    lw = .5
    def __init__(s, c, bw=1., bh=.5, var=.05, **k): super().__init__(c, **k); s.bw, s.bh, s.var = bw, bh, var
    def celda(s, u, v): f = np.floor(v / s.bh); x = u / s.bw + (f % 2) * .5 + .11 * (f % 3); return (np.floor(x) + 500 + (f + 500) * 4096).astype(np.int64)
    def color(s, u, v, h): c = super().color(u, v, h); a = azar(s.celda(u, v)); return c * (1 + (np.where(a > .72, 1, np.where(a < .22, -1, 0)) * s.var))[:, None]
class Losa(Liso):     # baldosas: dos colores en damero o una sola con variación
    lw = .6
    def __init__(s, c, c2=None, lado=.6, var=.035, rombo=False, **k): super().__init__(c, **k); s.c2 = hx(c2) if c2 else None; s.l, s.var, s.rombo = lado, var, rombo
    def _ij(s, u, v): u, v = ((u + v) * .7071, (u - v) * .7071) if s.rombo else (u, v); return np.floor(u / s.l).astype(np.int64), np.floor(v / s.l).astype(np.int64)
    def celda(s, u, v): i, j = s._ij(u, v); return i + 500 + (j + 500) * 4096
    def color(s, u, v, h):
        i, j = s._ij(u, v); c = np.broadcast_to(s.c, (len(u), 3)) if s.c2 is None else np.where(((i + j) % 2 == 0)[:, None], s.c, s.c2); return s.lava(c, u, v) * (1 + (azar(i + 500 + (j + 500) * 4096) - .5) * 2 * s.var)[:, None]
class Madera(Liso):   # tablas a lo largo de u (dir=0) o de v (dir=1), con veta dibujada
    lw = .55
    def __init__(s, c, ancho=.16, largo=2.4, veta=.17, var=.06, dir=0, **k): super().__init__(c, dir=dir, amp=.07, seco=.09); s.a, s.lg, s.veta, s.var = ancho, largo, veta, var; s.__dict__.update(k)
    def _uv(s, u, v): return (u, v) if s.dir == 0 else (v, u)
    def celda(s, u, v):
        if not s.a: return None
        a, b = s._uv(u, v); f = np.floor(b / s.a); return (np.floor(a / s.lg + azar(f.astype(np.int64) + 900, 3)) + 500 + (f + 500) * 4096).astype(np.int64)
    def color(s, u, v, h):
        c = super().color(u, v, h); a, b = s._uv(u, v); k = s.celda(u, v); d = azar(k) if k is not None else np.float32(.37)
        g = mues(MANCHA, a * .13 + d * 7, b * 1.15 + d * 3) * 7.5; t = np.abs(g - np.floor(g) - .5) * 2; L = suave(.8, .97, t) * np.clip(1.4 - h * 130, 0, 1) * (mues(FINO, a * .11, b * .6) > .36)
        return c * ((1 + (d - .5) * 2 * s.var) * (1 - s.veta * L))[:, None]
class Papel(Liso):    # papel de pared: franjas y un motivo propio (llave y ojo) muy tenue
    lw = .0
    def __init__(s, c, c2, paso=.42, motivo=None, op=1., **k): super().__init__(c, **k); s.c2, s.p, s.m, s.op = hx(c2), paso, motivo, op
    def color(s, u, v, h):
        f = np.floor(u / s.p); m = mues(s.m, u / s.p, v / (s.p * 1.5) + (f % 2) * .5) * s.op * np.clip(1.3 - h * 45, .25, 1); return s.lava(s.c * (1 - m[:, None]) + s.c2 * m[:, None], u, v)
class Foto(Liso):     # imagen pintada aparte (retratos, rótulos): u, v de 0 a 1 en metros/tamaño
    lw = .0
    def __init__(s, img, w=1., h=1., **k):
        super().__init__('#ffffff', amp=.03, seco=.02); s.w, s.h = w, h; s.T = [img[..., :3].astype(np.float32) / 255]; s.__dict__.update(k)
        while min(s.T[-1].shape[:2]) > 12: a = s.T[-1]; s.T.append(cv2.resize(a, (max(1, a.shape[1] // 2), max(1, a.shape[0] // 2)), interpolation=cv2.INTER_AREA))
    def color(s, u, v, h):
        o = np.empty((len(u), 3), np.float32); n = np.clip(np.log2(np.maximum(h * s.T[0].shape[1] / s.w, 1e-6)) + .3, 0, len(s.T) - 1).round().astype(int); U, V = np.clip(u / s.w, .002, .998), np.clip(1 - v / s.h, .002, .998)
        for k in np.unique(n): m = n == k; o[m] = mues(s.T[k], U[m] - .5 / s.T[k].shape[1], V[m] - .5 / s.T[k].shape[0])
        return s.lava(o, u, v)
class Tela(Liso):     # pliegues verticales por color; celda = costuras
    def __init__(s, c, pl=.12, prof=.16, **k): super().__init__(c, amp=.06, seco=.06, dir=1); s.pl, s.prof = pl, prof; s.__dict__.update(k)
    def color(s, u, v, h): c = super().color(u, v, h); w = np.sin(TAU * (u / s.pl + .35 * (mues(MANCHA, u * .3, v * .16) - .5) * 2)); return c * (1 - s.prof * suave(.15, .5, w))[:, None]
class Metal(Liso):
    def __init__(s, c, **k): super().__init__(c, amp=.05, seco=.05, brillo=.55); s.__dict__.update(k)

# ---------------- geometría ----------------
class Escena:
    def __init__(s): s.V, s.UV, s.NN, s.ob, s.ca, s.ma, s.la = [], [], [], [], [], [], []; s.mats, s.capas, s.no, s.nc = [], [], 0, 0; s.capa_ = 'fondo'; s.M = [np.eye(4)]; s.anclas = {}; s.luces = {}; s.grupo = None; s.suelo = set(); s.sin_sombra = set(); s.oculto = {}
    # --- estado
    def capa(s, n): s.capa_ = n; return s
    def _mat(s, m):
        if not isinstance(m, Liso): m = Liso(m)
        for i, q in enumerate(s.mats):
            if q is m: return i
        s.mats.append(m); return len(s.mats) - 1
    class _T:
        def __init__(t, s, m): t.s, t.m = s, m
        def __enter__(t): t.s.M.append(t.s.M[-1] @ t.m)
        def __exit__(t, *a): t.s.M.pop()
    def en(s, x=0, y=0, z=0, gy=0, gx=0, gz=0, e=1):
        a, b, c = np.radians([gx, gy, gz]); Rx = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]]); Ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]]); Rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
        m = np.eye(4); m[:3, :3] = Ry @ Rx @ Rz * np.asarray(e); m[:3, 3] = (x, y, z); return s._T(s, m)
    class _G:
        def __init__(g, s): g.s = s
        def __enter__(g): g.a = g.s.grupo; g.s.no += 1; g.s.grupo = g.s.no
        def __exit__(g, *a): g.s.grupo = g.a
    def uno(s): return s._G(s)            # todo lo de dentro cuenta como un solo objeto: entre sus piezas, línea fina
    def pto(s, p): return (s.M[-1] @ np.append(np.asarray(p, float), 1))[:3]
    def _obj(s):
        if s.grupo is not None: return s.grupo
        s.no += 1; return s.no
    def _add(s, T, uv, mat, cara, obj, N=None):      # T (n,3,3), uv (n,3,2)
        T = np.asarray(T, float); m = s.M[-1]; W = T @ m[:3, :3].T + m[:3, 3]; n = np.cross(W[:, 1] - W[:, 0], W[:, 2] - W[:, 0]); L = np.linalg.norm(n, axis=1); ok = L > 1e-10
        if N is None: N = np.repeat((n / np.maximum(L, 1e-12)[:, None])[:, None], 3, 1)
        else: N = np.asarray(N, float) @ np.linalg.inv(m[:3, :3]); N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9)
        k = ok.sum(); s.V.append(W[ok]); s.UV.append(np.asarray(uv, float)[ok]); s.NN.append(N[ok]); s.ob.append(np.full(k, obj)); s.ca.append(np.broadcast_to(cara, len(T))[ok]); s.ma.append(np.full(k, s._mat(mat)))
        if s.capa_ not in s.capas: s.capas.append(s.capa_)
        s.la.append(np.full(k, s.capas.index(s.capa_))); return obj
    def _cara(s): s.nc += 1; return s.nc
    # --- piezas
    def quad(s, a, b, c, d, mat, obj=None, uv=None):   # a→b = u, a→d = v (en metros)
        a, b, c, d = (np.asarray(p, float) for p in (a, b, c, d)); w, h = np.linalg.norm(b - a), np.linalg.norm(d - a); u0, v0 = uv or (0, 0); q = [(u0, v0), (u0 + w, v0), (u0 + w, v0 + h), (u0, v0 + h)]
        return s._add([[a, b, c], [a, c, d]], [[q[0], q[1], q[2]], [q[0], q[2], q[3]]], mat, s._cara(), obj or s._obj())
    def caja(s, x0, x1, y0, y1, z0, z1, mat, tapas=None, sin=''):
        o = s._obj(); t = tapas or mat; 
        if 'f' not in sin: s.quad((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), mat, o, (x0, y0))
        if 'b' not in sin: s.quad((x1, y0, z1), (x0, y0, z1), (x0, y1, z1), (x1, y1, z1), mat, o, (x0, y0))
        if 'i' not in sin: s.quad((x0, y0, z1), (x0, y0, z0), (x0, y1, z0), (x0, y1, z1), mat, o, (z0, y0))
        if 'd' not in sin: s.quad((x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0), mat, o, (z0, y0))
        if 'a' not in sin: s.quad((x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1), t, o, (x0, z0))
        if 'u' not in sin: s.quad((x0, y0, z1), (x1, y0, z1), (x1, y0, z0), (x0, y0, z0), t, o, (x0, z0))
        return o
    def malla(s, G, mat, cu=False, cv=False, obj=None, uv=None, cara=None):   # G (n,m,3): superficie lisa; cu / cv = cierra
        G = np.asarray(G, float)
        if cu: G = np.concatenate([G, G[:1]], 0)
        if cv: G = np.concatenate([G, G[:, :1]], 1)
        n, m = G.shape[:2]; du = np.gradient(G, axis=0); dv = np.gradient(G, axis=1)
        if cu: du[0] = du[-1] = (G[1] - G[-2]) / 2
        if cv: dv[:, 0] = dv[:, -1] = (G[:, 1] - G[:, -2]) / 2
        N = np.cross(dv, du); N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9)
        if uv is None: U = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=1), axis=2).mean(0))]; W = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).mean(1))]; uv = np.dstack(np.meshgrid(U, W))
        i, j = [q.ravel() for q in np.mgrid[0:n - 1, 0:m - 1]]; A = np.stack([np.stack([i, j], 1), np.stack([i, j + 1], 1), np.stack([i + 1, j + 1], 1)], 1); B = np.stack([np.stack([i, j], 1), np.stack([i + 1, j + 1], 1), np.stack([i + 1, j], 1)], 1); I = np.concatenate([A, B]); g = lambda X: X[I[..., 0], I[..., 1]]
        return s._add(g(G), g(uv), mat, cara or s._cara(), obj or s._obj(), g(N))
    def torno(s, perfil, mat, x=0, y=0, z=0, n=28, sx=1, sz=1, obj=None):    # perfil [(r, y)] de abajo arriba; los cambios bruscos parten la cara
        o = obj or s._obj(); a = np.linspace(0, TAU, n, endpoint=False); P = [np.asarray(p, float) for p in perfil]; tr = [[P[0]]]
        for i in range(1, len(P)):
            if len(tr[-1]) > 1:
                d1, d2 = tr[-1][-1] - tr[-1][-2], P[i] - P[i - 1]; c = d1 @ d2 / (np.linalg.norm(d1) * np.linalg.norm(d2) + 1e-9)
                if c < .72: tr.append([P[i - 1]])
            tr[-1].append(P[i])
        for t in tr:
            if len(t) == 2: t = [t[0], (t[0] + t[1]) / 2, t[1]]
            s.malla([[(x + r * sx * np.cos(q), y + h, z + r * sz * np.sin(q)) for q in a] for r, h in t], mat, cv=True, obj=o)
        return o
    def tubo(s, pts, r, mat, n=10, tapas=True, obj=None, cerrado=False, aplasta=1.):   # tubo por una línea; r número o lista
        o = obj or s._obj(); P = np.asarray(pts, float); r = np.broadcast_to(r, len(P)); D = np.gradient(P, axis=0)
        if cerrado: D[0] = P[1] - P[-1]; D[-1] = P[0] - P[-2]
        D /= np.maximum(np.linalg.norm(D, axis=1, keepdims=True), 1e-9); up = np.array([0, 1, .01]) if abs(D[:, 1]).mean() < .8 else np.array([0, .01, 1.]); a = np.linspace(0, TAU, n, endpoint=False); G = []
        for p, d, q in zip(P, D, r): e1 = np.cross(up, d); e1 /= max(np.linalg.norm(e1), 1e-9); e2 = np.cross(d, e1); G.append([p + q * (np.cos(t) * e1 + aplasta * np.sin(t) * e2) for t in a])
        s.malla(G, mat, cu=cerrado, cv=True, obj=o)
        if tapas and not cerrado:
            for g, p in ((G[0], P[0]), (G[-1], P[-1])): s._add([[p, g[i], g[(i + 1) % n]] for i in range(n)], [[(0, 0), (.1, 0), (0, .1)]] * n, mat, s._cara(), o)
        return o
    def bola(s, x, y, z, rx, mat, ry=None, rz=None, n=18, obj=None): ry, rz = ry or rx, rz or rx; f = np.linspace(-np.pi / 2, np.pi / 2, n // 2 + 1); a = np.linspace(0, TAU, n, endpoint=False); return s.malla([[(x + rx * np.cos(t) * np.cos(q), y + ry * np.sin(t), z + rz * np.cos(t) * np.sin(q)) for q in a] for t in f], mat, cv=True, obj=obj)
    def extruye(s, pol, z0, z1, mat, canto=None, obj=None, uv=(0, 0)):    # polígono (x, y), cara hacia −z
        o = obj or s._obj(); P = np.asarray(pol, float); area = .5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]); P = P if area > 0 else P[::-1]; T = orejas(P)
        for z, inv in ((z0, 0), (z1, 1)): c = s._cara(); q = [[(P[i][0], P[i][1], z) for i in (t[::-1] if inv else t)] for t in T]; s._add(q, [[(P[i][0] + uv[0], P[i][1] + uv[1]) for i in (t[::-1] if inv else t)] for t in T], mat, c, o)
        n = len(P); c = s._cara()
        for i in range(n):
            a, b, p = P[i], P[(i + 1) % n], P[i - 1]; d1, d2 = a - p, b - a
            if d1 @ d2 / (np.linalg.norm(d1) * np.linalg.norm(d2) + 1e-9) < .8: c = s._cara()
            w = np.linalg.norm(b - a); q = [(*b, z0), (*a, z0), (*a, z1), (*b, z1)]; s._add([[q[0], q[1], q[2]], [q[0], q[2], q[3]]], [[(0, 0), (w, 0), (w, z1 - z0)], [(0, 0), (w, z1 - z0), (0, z1 - z0)]], canto or mat, c, o)
        return o
    def marco(s, x0, x1, y0, y1, z, perfil, mat, obj=None):     # moldura cerrada: perfil [(hacia fuera, hacia la cámara)]
        o = obj or s._obj()
        for (a0, p0), (a1, p1) in zip(perfil[:-1], perfil[1:]):
            q = lambda a: [(x0 - a, y0 - a), (x1 + a, y0 - a), (x1 + a, y1 + a), (x0 - a, y1 + a)]; A, B = q(a0), q(a1)
            for i in range(4): j = (i + 1) % 4; s.quad((*B[i], z - p1), (*B[j], z - p1), (*A[j], z - p0), (*A[i], z - p0), mat, o)
        return o
    def moldura(s, a, b, perfil, mat, fuera, obj=None):         # tira recta de a a b: perfil [(sale, alto)], fuera = dirección (x, z)
        o = obj or s._obj(); a, b, f = np.asarray(a, float), np.asarray(b, float), np.array([fuera[0], 0, fuera[1]], float)
        for (p0, h0), (p1, h1) in zip(perfil[:-1], perfil[1:]): q = lambda t, p, h: t + f * p + np.array([0, h, 0]); s.quad(q(a, p0, h0), q(b, p0, h0), q(b, p1, h1), q(a, p1, h1), mat, o)
        for t in (a, b): P = [t + f * p + np.array([0, h, 0]) for p, h in perfil]; c = s._cara(); s._add([[P[0], P[i], P[i + 1]] for i in range(1, len(P) - 1)], [[(0, 0), (.05, 0), (0, .05)]] * (len(P) - 2), mat, c, o) if len(P) > 2 else None
        return o
    def ancla(s, nombre, *pts): s.anclas[nombre] = [[round(float(v), 4) for v in s.pto(p)] for p in pts]     # 1 punto o 4 esquinas (abajo-izq, abajo-der, arriba-der, arriba-izq)
    def luz(s, nombre, **k): s.luces[nombre] = k
    def cierra(s):
        s.V, s.UV, s.NN = (np.concatenate(q).astype(np.float32) for q in (s.V, s.UV, s.NN)); s.ob, s.ca, s.ma, s.la = (np.concatenate(q).astype(np.int32) for q in (s.ob, s.ca, s.ma, s.la)); s.vidr = np.array([m.vidrio for m in s.mats])[s.ma] > 0; s.emi = np.array([m.emis for m in s.mats])[s.ma] > .5; s._bvh = {}; return s
    def bvh(s, clave, sel):
        if clave not in s._bvh: e = EmbreeScene(); i = np.flatnonzero(sel); TriangleMesh(e, s.V[i]) if len(i) else None; s._bvh[clave] = (e, i)
        return s._bvh[clave]
def orejas(P):
    I = list(range(len(P))); T = []; cr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]); k = 0
    while len(I) > 3 and k < 9000:
        for q in range(len(I)):
            k += 1; a, b, c = I[q - 1], I[q], I[(q + 1) % len(I)]; A, B, C = P[a], P[b], P[c]
            if cr(A, B, C) <= 1e-12: continue
            if any(cr(A, B, P[j]) >= 0 and cr(B, C, P[j]) >= 0 and cr(C, A, P[j]) >= 0 for j in I if j not in (a, b, c)): continue
            T.append((a, b, c)); I.pop(q); break
        else: I.pop(0)
    T.append(tuple(I)); return T

# ---------------- cámara: ojo, a dónde mira, f en anchos de cuadro. El horneado lleva un margen alrededor del cuadro ----------------
MARGEN = 1.06
class Camara:
    def __init__(s, ojo, mira, f=1., vertical=False, giro=0, cy=None):
        s.o = np.asarray(ojo, float); d = np.asarray(mira, float) - s.o; d /= np.linalg.norm(d); u = np.array([0, 1, 0]) if abs(d[1]) < .98 else np.array([0, 0, 1.]); r = np.cross(u, d); r /= np.linalg.norm(r); a = np.radians(giro); up = np.cross(d, r); r, up = r * np.cos(a) + up * np.sin(a), up * np.cos(a) - r * np.sin(a)
        s.R = np.stack([r, -up, d]); s.v = vertical; s.W, s.H = (1080, 1920) if vertical else (1920, 1080); s.f = f * s.W; s.cy = s.H / 2 if cy is None else cy
    def rayos(s, w, h, v=None):      # v = ventana (x0, y0, x1, y1) en píxeles
        x0, y0, x1, y1 = v or (0, 0, w, h); X = (((np.arange(x0, x1) + .5) / w - .5) * s.W * MARGEN / s.f).astype(np.float32); Y = ((((np.arange(y0, y1) + .5) / h - .5) * s.H * MARGEN + s.H / 2 - s.cy) / s.f).astype(np.float32); R = s.R.astype(np.float32)
        return (X[None, :, None] * R[0] + Y[:, None, None] * R[1] + R[2]).reshape(-1, 3)
    def ventana(s, V, w, h):          # caja en pantalla de un montón de puntos, con aire
        q = (V.reshape(-1, 3) - s.o) @ s.R.T
        if not len(q) or q[:, 2].max() < .05: return None
        if q[:, 2].min() < .12: return (0, 0, w, h)
        x = ((q[:, 0] / q[:, 2] * s.f) / (s.W * MARGEN) + .5) * w; y = ((q[:, 1] / q[:, 2] * s.f + s.cy - s.H / 2) / (s.H * MARGEN) + .5) * h; m = 14; v = (int(np.clip(x.min() - m, 0, w)) // 2 * 2, int(np.clip(y.min() - m, 0, h)) // 2 * 2, int(np.clip(x.max() + m, 0, w)), int(np.clip(y.max() + m, 0, h))); return v if v[2] - v[0] > 8 and v[3] - v[1] > 8 else None
    def datos(s): r = lambda a: [round(float(q), 5) for q in np.ravel(a)]; return dict(ojo=r(s.o), R=r(s.R), f=round(float(s.f), 2), cy=round(float(s.cy), 2), w=s.W, h=s.H)

def lanza(E, clave, sel, O, D, dist=None):
    e, idx = E.bvh(clave, sel)
    if not len(idx): return np.full(len(D), -1), None, None, None
    r = e.run(np.broadcast_to(O, D.shape).astype(np.float32).copy(), D, query='INTERSECT', output=True); p = r['primID']; ok = p >= 0; t = np.where(ok, idx[np.maximum(p, 0)], -1); return t, r['u'], r['v'], np.where(ok, r['tfar'], 1e6)
def tapado(E, O, D, dist, clave='sombra', sel=None):
    e, idx = E.bvh(clave, sel); r = e.run(O.astype(np.float32), D.astype(np.float32), dists=dist.astype(np.float32), query='OCCLUDED'); return r >= 0   # comprobado: −1 = libre

# ---------------- luz ----------------
def escalones(I, k=4, b=.45, ruido=None):
    if ruido is not None: I = I * (1 + (ruido - .5) * .22)
    e = I * k; q = np.floor(e); return (q + np.clip((e - q - .5) / b + .5, 0, 1)) / k
_h = [(lambda f, a: (np.sqrt(1 - f * f) * np.cos(a), np.sqrt(1 - f * f) * np.sin(a), f))(1 - (i + .5) / 24 * .96, i * 2.399963) for i in range(24)]
DIRS = np.array(_h, np.float32)
def ilumina(E, L, P, N, ao=None, ruido=None, escalon=True):
    """L = dict(amb=(arriba, abajo), sombra=color del rincón, luces=[...]). Devuelve luz RGB por punto."""
    up, dn = hx(L['amb'][0]), hx(L['amb'][1]); t = (N[:, 1:2] * .5 + .5); C = (dn * (1 - t) + up * t) * L.get('kamb', 1.)
    if ao is not None: s = hx(L.get('sombra', '#6A5A8C')); C = C * (s + (1 - s) * ao[:, None])
    clave = 'sombra' + L.get('clave', ''); ocu = L.get('sin', ()); sel = ~E.vidr & ~E.emi & ~np.isin(E.la, [E.capas.index(c) for c in ocu if c in E.capas])
    for q in L['luces']:
        c = hx(q['c']) * q.get('k', 1.)
        if q['t'] == 'sol':
            d = -np.asarray(q['d'], float); d /= np.linalg.norm(d); nl = N @ d; m = nl > .02; I = np.zeros(len(P), np.float32)
            if m.any(): v = tapado(E, P[m] + N[m] * .008, np.broadcast_to(d, (m.sum(), 3)), np.full(m.sum(), 60.), clave, sel); I[m] = (~v) * (.5 + .5 * nl[m])
            C = C + c * I[:, None]
        else:
            o = np.asarray(q['p'], float); D = o - P; r = np.linalg.norm(D, axis=1); D = D / np.maximum(r, 1e-6)[:, None]; R = q['r']; I = np.clip(1 - r / R, 0, 1) ** q.get('g', 1.4)
            nl = np.einsum('ij,ij->i', N, D) if not q.get('amplia') else np.ones(len(P)) * .8; I = I * np.clip(nl * .75 + .25, 0, 1) * (nl > 0)
            if 'd' in q: e = np.asarray(q['d'], float); e /= np.linalg.norm(e); co = -(D @ e); a0, a1 = np.cos(np.radians(q['ang'])), np.cos(np.radians(q['ang'] * q.get('borde', .8))); I = I * suave(a0, a1, co)
            m = I > .004
            if m.any() and q.get('sombra', True):
                f = q.get('radio', 0.); v = np.zeros(m.sum(), np.float32); S = [(0, 0, 0)] if not f else [(f, 0, 0), (-f, 0, 0), (0, 0, f), (0, 0, -f)]
                for j in S: Q = o + np.array(j); d2 = Q - P[m]; r2 = np.linalg.norm(d2, axis=1); v += tapado(E, P[m] + N[m] * .008, d2 / r2[:, None], np.maximum(r2 - .03, .01), clave, sel)
                I[m] *= 1 - v / len(S)
            if escalon: I = escalones(I, q.get('esc', 5), .7, ruido)
            C = C + c * I[:, None]
    return C

def _amb(E, P, N, L, dist=1.1):
    a = np.where(np.abs(N[:, 1:2]) > .9, np.array([[1., 0, 0]]), np.array([[0, 1., 0]])); t = np.cross(a, N); t /= np.linalg.norm(t, axis=1, keepdims=True); b = np.cross(N, t); o = np.zeros(len(P), np.float32); sel = ~E.vidr & ~np.isin(E.la, [E.capas.index(c) for c in L.get('sin', ()) if c in E.capas]); k = azar(np.arange(len(P)), 9) * TAU
    for d in DIRS[::2]: c, s = np.cos(k), np.sin(k); x, y = d[0] * c - d[1] * s, d[0] * s + d[1] * c; D = t * x[:, None] + b * y[:, None] + N * d[2]; o += tapado(E, P + N * .01, D, np.full(len(P), dist), 'ao' + L.get('clave', ''), sel)
    return 1 - o / len(DIRS[::2])

# ---------------- pintar una capa ----------------
def atributos(E, t, u, v, D, O, tf):
    w = 1 - u - v; uv = E.UV[t, 0] * w[:, None] + E.UV[t, 1] * u[:, None] + E.UV[t, 2] * v[:, None]; n = E.NN[t, 0] * w[:, None] + E.NN[t, 1] * u[:, None] + E.NN[t, 2] * v[:, None]; n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    g = np.cross(E.V[t, 1] - E.V[t, 0], E.V[t, 2] - E.V[t, 0]); f = np.einsum('ij,ij->i', g, D) > 0; ng = np.where(f[:, None], -g, g); ng /= np.maximum(np.linalg.norm(ng, axis=1, keepdims=True), 1e-12); s = np.einsum('ij,ij->i', n, ng) < 0; n = np.where(s[:, None], -n, n); return uv.astype(np.float32), n.astype(np.float32), ng.astype(np.float32), O + D * tf[:, None]
def lineas(E, cam, clave, sel, wt, ht, esc, vt):
    """Líneas a doble resolución: contorno, arista y pieza. Devuelve (alfa de línea, cobertura) a w×h."""
    w, h = vt[2] - vt[0], vt[3] - vt[1]; W2, H2 = w * 2, h * 2; m1 = np.zeros((H2, W2), np.uint8); m2 = m1.copy(); m3 = m1.copy(); cob = np.zeros((H2, W2), np.uint8); dep = np.zeros((H2, W2), np.float32); n = 8; pas = H2 // n + 1; LW = np.array([m.lw for m in E.mats], np.float32)
    for k in range(n):
        a, b = k * pas, min(H2, (k + 1) * pas + 1)
        if a >= H2: break
        D = cam.rayos(wt * 2, ht * 2, (vt[0] * 2, vt[1] * 2 + a, vt[2] * 2, vt[1] * 2 + b)); t, u, v, tf = lanza(E, clave, sel, cam.o, D)
        if u is None or not (t >= 0).any(): continue
        ok = t >= 0; ob, ca, ce, z = np.zeros(len(t), np.int32), np.zeros(len(t), np.int32), np.zeros(len(t), np.int64), np.full(len(t), 1e4, np.float32); q = t[ok]; ob[ok] = E.ob[q]; ca[ok] = E.ca[q]; z[ok] = tf[ok]
        uv, N, Ng, P = atributos(E, q, u[ok], v[ok], D[ok], cam.o, tf[ok]); mk = E.ma[q]; c0 = np.zeros(len(q), np.int64); lw = LW[mk]
        for i in np.unique(mk):
            s = mk == i; r = E.mats[i].celda(uv[s, 0], uv[s, 1]) if E.mats[i].lw else None
            if r is not None: c0[s] = r
        ce[ok] = c0; F = lambda x: x.reshape(b - a, W2); ob, ca, ce, z = map(F, (ob, ca, ce, z)); PP = np.zeros((len(t), 3), np.float32); PP[ok] = P; NN = np.zeros((len(t), 3), np.float32); NN[ok] = Ng; PP, NN = PP.reshape(b - a, W2, 3), NN.reshape(b - a, W2, 3)
        for ax in (0, 1):
            A, B = (np.s_[:-1], np.s_[1:]) if ax == 0 else (np.s_[:, :-1], np.s_[:, 1:]); o = ob[A] != ob[B]; g = np.abs(np.einsum('ijk,ijk->ij', NN[A], PP[B] - PP[A])) > .02 + .004 * z[A]; e1 = o | (g & (ca[A] == ca[B]) & (ob[A] > 0)); e2 = (ca[A] != ca[B]) & ~e1; e3 = (ce[A] != ce[B]) & ~e1 & ~e2 & (ca[A] == ca[B])
            for M, e in ((m1, e1), (m2, e2), (m3, e3)): R = M[a:b]; R[A] |= e; R[B] |= e
        cob[a:b] = (ob > 0) * 255; dep[a:b] = np.where(ob > 0, z, 0)
    z = dep.copy(); d5 = cv2.dilate(z, np.ones((9, 9), np.uint8)); z = np.where(z > 0, z, d5); z = np.where(z > 0, z, 9.); R = cv2.resize(_tr(wt, ht)[vt[1]:vt[3], vt[0]:vt[2]], (W2, H2)); al = np.zeros((H2, W2), np.float32)
    for M, g0, g1, lo, op in ((m3, .75, 1.9, .55, .5), (m2, .95, 2.9, .8, .72), (m1, 1.3, 5.2, 1.25, .95)):
        if not M.any(): continue
        d = cv2.distanceTransform(1 - M, cv2.DIST_L2, 3); g = np.clip(g0 + g1 / np.maximum(z, .3), lo, g0 * 2.7) * esc * (.72 + .56 * R); a = np.clip(g - d + .3, 0, 1) * op * np.clip(1.25 - z * .022, .5, 1)
        if M is m3: a *= suave(.2, .34, R)
        al = np.maximum(al, a)
    c = cob.astype(np.float32) / 255; return cv2.resize(al, (w, h), interpolation=cv2.INTER_AREA), cv2.resize(np.maximum(c, al), (w, h), interpolation=cv2.INTER_AREA)
_trc = {}
def _tr(w, h):
    if (w, h) not in _trc: n = cv2.GaussianBlur(np.random.default_rng(8).standard_normal((h // 4 + 1, w // 4 + 1)).astype(np.float32), (0, 0), 9); n = (n - n.mean()) / n.std(); _trc[(w, h)] = cv2.resize(1 / (1 + np.exp(-1.6 * n)), (w, h))
    return _trc[(w, h)]
def pinta(E, cam, clave, sel, luces, w, h):
    """Devuelve {luz: RGBA float}, y la profundidad de la capa. Color a 1×, línea a 2×."""
    vt = cam.ventana(E.V[sel], w, h)
    if vt is None: return None
    wt, ht = w, h; D = cam.rayos(w, h, vt); w, h = vt[2] - vt[0], vt[3] - vt[1]; t, u, v, tf = lanza(E, clave, sel, cam.o, D)
    if u is None or (t >= 0).sum() < 30: return None
    ok = np.flatnonzero(t >= 0); q = t[ok]; uv, N, Ng, P = atributos(E, q, u[ok], v[ok], D[ok], cam.o, tf[ok]); zc = tf[ok]; hpp = zc * (cam.W * MARGEN / cam.f) / wt
    A = np.zeros((len(q), 3), np.float32); mk = E.ma[q]; em = np.zeros(len(q), np.float32); br = em.copy(); vi = em.copy()
    for i in np.unique(mk): s = mk == i; m = E.mats[i]; A[s] = m.color(uv[s, 0], uv[s, 1], hpp[s]); em[s] = m.emis; br[s] = m.brillo; vi[s] = m.vidrio
    A *= (1 + (azar(E.ob[q], 4) - .5) * .05)[:, None]; al, cob = lineas(E, cam, clave, sel, wt, ht, wt / cam.W / MARGEN * (1.2 if cam.v else 1), vt)
    ru = mues(MANCHA, P[:, 0] * .33 + P[:, 1] * .21, P[:, 2] * .33 + P[:, 1] * .27); ru = .7 * ru + .3 * mues(SECO, P[:, 0] * .4 + P[:, 2] * .3, P[:, 1] * .7 + P[:, 2] * .5); X, Y = ok % w, ok // w; out = {}
    # rincones a un cuarto, con filtro que respeta la forma
    paso = 3; g = (X % paso == 1) & (Y % paso == 1); hw, hh = w // paso + 1, h // paso + 1
    guard = {}
    for nl, L in luces.items():
        ck = (L.get('clave', ''), tuple(L.get('sin', ())))
        if ck not in guard:
            o = np.zeros((hh, hw), np.float32); pz = np.zeros((hh, hw), np.float32); o[Y[g] // paso, X[g] // paso] = _amb(E, P[g], N[g], L); pz[Y[g] // paso, X[g] // paso] = zc[g]; nn = np.zeros((hh, hw, 3), np.float32); nn[Y[g] // paso, X[g] // paso] = N[g]; so, sw = np.zeros_like(o), np.full_like(o, 1e-6)
            for dy in range(-4, 5):
                for dx in range(-4, 5): r = lambda T: np.roll(T, (dy, dx), (0, 1)); k = np.exp(-(dx * dx + dy * dy) / 11.) * (np.abs(r(pz) - pz) < .05 * pz + .02) * (np.einsum('ijk,ijk->ij', r(nn), nn) > .7) * (r(pz) > 0); so += r(o) * k; sw += k
            o = np.where(pz > 0, so / sw, 0); mm = (pz > 0).astype(np.float32); big = cv2.resize(o * mm, (hw * paso, hh * paso))[:h, :w] / np.maximum(cv2.resize(mm, (hw * paso, hh * paso))[:h, :w], .15); ao = np.clip(big[Y, X], 0, 1); ao = np.clip((ao - .12) * 1.3, 0, 1)
            guard[ck] = ao
        ao = guard[ck]
        C = ilumina(E, L, P, N, ao, ru)
        # suaviza la luz un poco dentro de cada objeto: borde de sombra limpio y sin dientes
        I = np.zeros((h, w, 3), np.float32); I[Y, X] = C; mo = np.zeros((h, w), np.float32); mo[Y, X] = 1; I = cv2.GaussianBlur(I, (0, 0), .9) / np.maximum(cv2.GaussianBlur(mo, (0, 0), .9), .05)[..., None]; C = I[Y, X]
        c = A * C
        if br.any():       # metal y barniz: reflejo recto con la luz más cercana
            for q2 in L['luces'][:4]:
                l = -np.asarray(q2['d'], float) + 0 * P if q2['t'] == 'sol' else np.asarray(q2['p'], float) - P; l = l / np.linalg.norm(l, axis=1, keepdims=True); hv = l - D[ok] / np.linalg.norm(D[ok], axis=1, keepdims=True); hv /= np.linalg.norm(hv, axis=1, keepdims=True); sp = suave(.90, .95, np.einsum('ij,ij->i', hv, N)); c = c + (br * sp)[:, None] * np.minimum(C, 1.3) * (.35 * A + .2)
        c = c * (1 - em[:, None]) + A * em[:, None] * L.get('kemis', 1.); 
        if 'grado' in L: gc, gk = L['grado']; Y1 = c @ np.array([.3, .56, .14]); c = c * (1 - gk) + Y1[:, None] * hx(gc) * gk
        c = np.where(c > .74, .74 + .26 * np.tanh((c - .74) / .4), c)
        F = np.zeros((h, w, 3), np.float32); F[Y, X] = c; ma = np.zeros((h, w), np.uint8); ma[Y, X] = 1
        if (ma == 0).any():     # el color sale unos píxeles para que la línea exterior tenga de dónde teñirse
            b = cv2.GaussianBlur(F, (0, 0), 3); bw = cv2.GaussianBlur(ma.astype(np.float32), (0, 0), 3); F = np.where(ma[..., None] > 0, F, b / np.maximum(bw, 1e-3)[..., None])
        base = cv2.GaussianBlur(F, (0, 0), 2.2); lin = base * hx(L.get('klinea', [.36, .31, .40])) + hx(L.get('linea', '#1B1130')) * .35; F = F * (1 - al[..., None]) + lin * al[..., None]
        a = cob.copy()
        if vi.any(): VI = np.zeros((h, w), np.float32); VI[Y, X] = np.where(vi > 0, vi, 1); st = suave(.62, .66, mues(SECO, (X + vt[0] + (Y + vt[1]) * .55) / wt * .55, (X * 0 + .3))); VI[Y, X] = np.where(vi > 0, vi + .10 * st, 1); a = np.maximum(np.minimum(cob, np.where(VI > 0, VI, cob)), al)
        q3 = np.zeros((ht, wt, 4), np.float32); q3[vt[1]:vt[3], vt[0]:vt[2]] = np.dstack([np.clip(F, 0, 1), np.clip(a, 0, 1)]); out[nl] = q3
    return out, dict(z=float(np.median(zc)), z0=float(np.percentile(zc, 3)))
def haz(E, cam, L, w, h, q, pasos=36, zmax=14, caja=None):
    """Luz en el aire de un sol o un foco: se marcha por el rayo y se cuenta lo iluminado."""
    D = cam.rayos(w, h); n = np.linalg.norm(D, axis=1); sel = ~E.vidr & ~E.emi & ~np.isin(E.la, [E.capas.index(c) for c in L.get('sin', ()) if c in E.capas]); t, u, v, tf = lanza(E, 'todo' + L.get('clave', ''), sel, cam.o, D); tf = np.minimum(tf, zmax); A = np.zeros(len(D), np.float32); j = azar(np.arange(len(D)), 5)
    for k in range(pasos):
        s = tf * (k + j) / pasos; P = cam.o + D * s[:, None]; den = 1. if caja is None else ((P[:, 0] > caja[0]) & (P[:, 0] < caja[1]) & (P[:, 2] > caja[2]) & (P[:, 2] < caja[3]))
        if q['t'] == 'sol': d = -np.asarray(q['d'], float); d /= np.linalg.norm(d); I = 1. * ~tapado(E, P, np.broadcast_to(d, P.shape), np.full(len(P), 60.), 'sombra' + L.get('clave', ''), sel)
        else:
            o = np.asarray(q['p'], float); V = o - P; r = np.linalg.norm(V, axis=1); V /= r[:, None]; I = np.clip(1 - r / q['r'], 0, 1) ** 2
            if 'd' in q: e = np.asarray(q['d'], float); e /= np.linalg.norm(e); I = I * suave(np.cos(np.radians(q['ang'])), np.cos(np.radians(q['ang'] * .8)), -(V @ e))
            I = I * ~tapado(E, P, V, np.maximum(r - .05, .01), 'sombra' + L.get('clave', ''), sel)
        A += I * den * tf * n / pasos
    a = cv2.GaussianBlur(A.reshape(h, w), (0, 0), 2.5); return a
