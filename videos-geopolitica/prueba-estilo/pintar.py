# Pinta los fondos a mano, capa por capa, y los hornea en src/pintura/*.png. Semilla fija: siempre sale igual.
#   /home/user/tools/vk-venv/bin/python pintar.py [g1 g4 g2 g3 agua]
# Dos lugares propios en metros, con cámara girada (tres cuartos), la misma de src/mundo.js:
#   sastrería: g4 = de día (P8) · g1 = de noche, desde la otra esquina (P1, P2)      galería: g2 = general (P3) · g3 = desde los ojos de Nico (P4, P5, P7)
# Limpio y tranquilo: relleno casi liso + una aguada grande de bajo contraste + línea fina del tono del objeto. La luz va aparte (se multiplica) y el haz también (se suma).
import os, sys, cv2, numpy as np
from PIL import Image
S, W, H = 2, 1080, 1920
SAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'pintura')
CAM = {'g1': dict(x=-1.2, h=1.5, z=-0.6, f=1120, cx=540, vy=800, yaw=25), 'g4': dict(x=1.15, h=1.5, z=-0.35, f=1120, cx=540, vy=770, yaw=-19),
       'g2': dict(x=1.1, h=1.95, z=-2.75, f=1480, cx=540, vy=740, yaw=-9), 'g3': dict(x=-0.9, h=1.5, z=0, f=1480, cx=540, vy=830, yaw=10)}
hx = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
R = np.random.default_rng(7)

# ---------- aguada: manchas grandes de borde blando, en 3 tonos ----------
def ruido(sx, sy, s, w=W, h=H):
    n = np.random.default_rng(s).standard_normal((h // 4, w // 4)).astype(np.float32); n = cv2.GaussianBlur(n, (0, 0), sx / 4, sigmaY=sy / 4, borderType=cv2.BORDER_REFLECT)
    n = cv2.resize(n, (w * S, h * S), interpolation=cv2.INTER_CUBIC); n = (n - n.mean()) / n.std(); return 1 / (1 + np.exp(-1.7 * n))
def tonos(n, k=3, b=.35):
    e = np.clip((n - .5) * 1.25 + .5, 0, 1) * (k - 1); q = np.floor(e); return np.clip((q + np.clip((e - q - .5) / b + .5, 0, 1)) / (k - 1), 0, 1)
AGUA = .62 * tonos(ruido(95, 120, 1)) + .38 * tonos(ruido(22, 75, 2), 2, .5)         # manchas anchas + chorreados verticales muy leves

osc = lambda c, k=.62: np.clip((hx(c) if isinstance(c, str) else c) * np.array([k * 1.0, k * .95, k * 1.02], np.float32), 0, 1)
tono = lambda c, k: np.clip((hx(c) if isinstance(c, str) else c) * k, 0, 1)

class Capa:
    def __init__(self): self.c = np.zeros((H * S, W * S, 3), np.float32); self.a = np.zeros((H * S, W * S), np.float32); self.e = np.zeros((H * S, W * S), np.float32)
    def caja(self, P, m=4):
        x0, y0 = np.floor(P.min(0) - m).astype(int); x1, y1 = np.ceil(P.max(0) + m).astype(int)
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W * S, x1), min(H * S, y1); return (x0, y0, x1, y1) if x1 - x0 > 1 and y1 - y0 > 1 else None
    def masc(self, P, b): m = np.zeros((b[3] - b[1], b[2] - b[0]), np.uint8); cv2.fillPoly(m, [np.round((np.clip(P, -2e4, 2e4) - [b[0], b[1]]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(np.float32) / 255
    def mezcla(self, b, m, col, e=0.):
        s = np.s_[b[1]:b[3], b[0]:b[2]]; M = m[..., None]; self.c[s] = self.c[s] * (1 - M) + col * M; self.a[s] += (1 - self.a[s]) * m; self.e[s] = self.e[s] * (1 - m) + e * m
    # relleno: tono propio (±var) y aguada compartida, para que la mancha cruce de una pieza a otra
    def pieza(self, P, col, var=.02, amp=.05, op=1., e=0.):
        P = np.asarray(P, float) * S; b = self.caja(P)
        c = (hx(col) if isinstance(col, str) else np.asarray(col, np.float32)) * (1 + R.uniform(-var, var))
        if b:
            t = (AGUA[b[1]:b[3], b[0]:b[2]] - .5)[..., None]
            self.mezcla(b, self.masc(P, b) * op, np.clip(c * (1 + t * amp * 2 * np.array([.92, 1., 1.1], np.float32)), 0, 1), e)
        return c
    # línea fina: desvío lento de ±1 px, grosor ×0,8–1,15, algún hueco
    def trazo(self, P, col, g=2.6, huecos=.3, pasa=2., op=.9, cierra=False, suave=False, e=0.):
        P = np.asarray(P, float); col = hx(col) if isinstance(col, str) else col
        if cierra: P = np.vstack([P, P[:1]])
        for a in ([P] if suave else [P[i:i + 2] for i in range(len(P) - 1)]):
            L = np.hypot(*np.diff(a, axis=0).T); tot = L.sum()
            if tot < 2 or tot > 9000: continue
            if not suave and tot > 16: u = (a[1] - a[0]) / tot; a = np.array([a[0] - u * R.uniform(-.5, pasa), a[1] + u * R.uniform(-.5, pasa)]); L = np.array([np.hypot(*(a[1] - a[0]))]); tot = L[0]
            n = max(3, int(tot / 6)); s = np.linspace(0, tot, n); cu = np.r_[0, np.cumsum(L)]; Q = np.c_[np.interp(s, cu, a[:, 0]), np.interp(s, cu, a[:, 1])]
            k = max(2, int(tot / 95) + 1); kk = np.linspace(0, tot, k + 1); amp = min(1.1, tot * .012); j = np.interp(s, kk, R.uniform(-amp, amp, k + 1)); j = cv2.GaussianBlur(j.reshape(1, -1).astype(np.float32), (0, 0), 3).ravel()
            d = np.gradient(Q, axis=0); N = np.c_[-d[:, 1], d[:, 0]] / (np.hypot(*d.T)[:, None] + 1e-6); Q = Q + N * j[:, None]; gr = g * np.interp(s, kk, R.uniform(.8, 1.15, k + 1)); cortes = [(0, n)]
            if tot > 90 and R.random() < huecos: h0 = int(n * R.uniform(.2, .8)); cortes = [(0, h0), (h0 + max(1, int(n * R.uniform(.02, .06))), n)]
            for i0, i1 in cortes:
                if i1 - i0 < 2: continue
                q, nn, gg = Q[i0:i1], N[i0:i1], gr[i0:i1, None] / 2; V = np.vstack([q + nn * gg, (q - nn * gg)[::-1]]) * S; b = self.caja(V)
                if b: self.mezcla(b, self.masc(V, b) * op, col, e)
    # mancha blanda de contacto (multiplica)
    def mancha(self, P, op=.3, col=(.52, .44, .56), blur=9):
        P = np.asarray(P, float) * S; b = self.caja(P, int(blur * S * 3))
        if not b: return
        m = cv2.GaussianBlur(self.masc(P, b), (0, 0), blur * S) * op; s = np.s_[b[1]:b[3], b[0]:b[2]]; self.c[s] *= 1 - m[..., None] * (1 - np.asarray(col, np.float32))
    def foto(self, blur=0):
        P = np.dstack([self.c * self.a[..., None], self.a]); P = cv2.resize(P, (W, H), interpolation=cv2.INTER_AREA)
        if blur: P = cv2.GaussianBlur(P, (0, 0), blur)
        return np.dstack([P[..., :3] / np.maximum(P[..., 3:], 1e-4), P[..., 3]])
def guarda(I, nombre):
    I = np.clip(I * 255 + .5, 0, 255).astype(np.uint8); im = Image.fromarray(I[..., :3] if I.shape[-1] == 4 and I[..., 3].min() > 250 else I)
    if '_luz' in nombre or '_haz' in nombre: im = im.resize((W // 2, H // 2), Image.LANCZOS)     # son manchas: media resolución basta
    f = os.path.join(SAL, nombre + '.png'); im.save(f, optimize=True); print(f'{nombre:14s} {os.path.getsize(f) / 1e6:.2f} MB', flush=True)

# ---------- cámara y piezas en metros ----------
class Mundo:
    def __init__(self, cam): self.k = cam; self.L = Capa(); self.refl = False; a = np.radians(cam['yaw']); self.co, self.se = np.cos(a), np.sin(a)
    def cam(self, q): k = self.k; X, Y, Z = q; Y = -Y if self.refl else Y; a, b = X - k['x'], Z - k['z']; return np.array([a * self.co - b * self.se, k['h'] - Y, a * self.se + b * self.co])
    def pr(self, v): k = self.k; return (k['cx'] + k['f'] * v[0] / v[2], k['vy'] + k['f'] * v[1] / v[2])
    def poli(self, Q, n=.3):
        V = [self.cam(q) for q in Q]                                             # recorte contra el plano cercano y los cuatro lados de una pirámide ancha
        for d in (lambda v: v[2] - n, lambda v: 2 * v[2] - v[0], lambda v: 2 * v[2] + v[0], lambda v: 3 * v[2] - v[1], lambda v: 3 * v[2] + v[1]):
            o = []
            for a, b in zip(V, V[1:] + V[:1]):
                if d(a) >= 0: o.append(a)
                if (d(a) >= 0) != (d(b) >= 0): o.append(a + (b - a) * d(a) / (d(a) - d(b)))
            V = o
        return [self.pr(v) for v in V]
    def lin(self, a, b, n=.3):
        a, b = self.cam(a), self.cam(b)
        if a[2] < n and b[2] < n: return None
        if a[2] < n: a = a + (b - a) * (n - a[2]) / (b[2] - a[2])
        if b[2] < n: b = b + (a - b) * (n - b[2]) / (a[2] - b[2])
        return [self.pr(a), self.pr(b)]
    def g(self, Q): d = np.mean([max(.5, self.cam(q)[2]) for q in Q]); return float(np.clip(1.5 + 5.2 / d, 1.7, 4.2))
    def cara(self, Q, col, linea=1., k=.58, **kw):
        P = self.poli(Q)
        if len(P) < 3: return hx(col) if isinstance(col, str) else col
        c = self.L.pieza(P, col, **kw)
        if linea and not self.refl:
            for a, b in zip(Q, list(Q[1:]) + [Q[0]]): self.raya(a, b, osc(c, k), linea, huecos=.12, e=kw.get('e', 0.))
        return c
    def raya(self, a, b, col, g=1., **kw):
        if self.refl: return
        P = self.lin(a, b)
        if P: self.L.trazo(P, col, self.g([a, b]) * g, **kw)
    # contorno en un plano: o + u·a + v·b
    def pl(self, o, u, v, pts): o, u, v = (np.array(t, float) for t in (o, u, v)); return [tuple(o + u * a + v * b) for a, b in pts]
    def rect(self, o, u, v, a0, a1, b0, b1, col, **kw): return self.cara(self.pl(o, u, v, [(a0, b0), (a1, b0), (a1, b1), (a0, b1)]), col, **kw)
    # muro de sillares: un relleno para todo, pocas juntas muy finas y algún bloque de otro tono: hay zonas de descanso
    def muro(self, o, u, v, a0, a1, b0, b1, col, bw=1.05, bh=.46, falta=.34, linea=0):
        c = self.rect(o, u, v, a0, a1, b0, b1, col, linea=linea, var=0); lc = osc(c, .78)
        for f in range(int(np.floor(b0 / bh)), int(np.ceil(b1 / bh))):
            y0, y1 = max(b0, f * bh), min(b1, (f + 1) * bh); des = (f % 2) * bw * .5 + .13 * ((f * 7) % 3); x = np.floor((a0 - des) / bw) * bw + des
            while x < a1:
                x0, x1 = max(a0, x), min(a1, x + bw); x += bw
                if x1 - x0 < .08 or y1 - y0 < .05: continue
                if R.random() < .3: self.rect(o, u, v, x0, x1, y0, y1, c * R.choice([.965, .98, 1.025]), linea=0, var=0)
                p = self.pl(o, u, v, [(x0, y0), (x1, y0), (x1, y1)])
                if y0 > b0 + .02 and R.random() > falta * .6: self.raya(p[0], p[1], lc, .72, op=.75)
                if x1 < a1 - .02 and R.random() > falta: self.raya(p[1], p[2], lc, .72, op=.75)
        return c
    # tabla de madera: relleno + 2–3 vetas largas
    def tabla(self, Q, col, vetas=2, **kw):
        c = self.cara(Q, col, **kw); A, B, D, E = [np.array(q, float) for q in Q]
        for i in range(vetas):
            v = (i + R.uniform(.25, .75)) / vetas; t0, t1 = sorted(R.uniform(0, 1, 2))
            if t1 - t0 > .2: f = lambda t: tuple((A + (B - A) * t) * (1 - v) + (E + (D - E) * t) * v); self.raya(f(t0), f(t1), osc(c, .84), .7, op=.7, huecos=0)
        return c
    def caja(self, x0, x1, y0, y1, z0, z1, col, vetas=0, linea=1., **kw):
        k = self.k; F = []
        if k['z'] < z0: F.append((1., [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)]))
        if k['x'] < x0: F.append((.84, [(x0, y0, z1), (x0, y0, z0), (x0, y1, z0), (x0, y1, z1)]))
        if k['x'] > x1: F.append((.84, [(x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)]))
        if k['h'] > y1: F.append((1.12, [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)]))
        if k['h'] < y0: F.append((.7, [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)]))
        for s, q in F: self.tabla(q, tono(col, s), vetas, linea=linea, **kw) if vetas else self.cara(q, tono(col, s), linea=linea, **kw)
    def suelo(self, x0, x1, z0, z1, col, lado=1.25, falta=.12):
        c = self.cara([(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], col, linea=0, var=0)
        for X in np.arange(x0, x1, lado):
            for Z in np.arange(z0, z1, lado):
                X1, Z1 = min(x1, X + lado), min(z1, Z + lado)
                if R.random() < .35: self.cara([(X, 0, Z), (X1, 0, Z), (X1, 0, Z1), (X, 0, Z1)], c * R.choice([.96, .975, 1.025]), linea=0, var=0)
                if R.random() > falta: self.raya((X, 0, Z), (X1, 0, Z), osc(c, .74), .8, op=.8)
                if R.random() > falta: self.raya((X, 0, Z), (X, 0, Z1), osc(c, .74), .8, op=.8)
        return c

# ---------- luz ----------
class Luz:
    def __init__(self, base): self.m = np.ones((H, W, 3), np.float32) * np.asarray(base, np.float32)
    def poli(self, P, col, op=1., blur=2.5):
        if len(P) >= 3: self.masc(relleno(P), col, op, blur)
    def masc(self, m, col, op=1., blur=0):
        if blur: m = cv2.GaussianBlur(m, (0, 0), blur)
        m = (m * op)[..., None]; self.m = self.m * (1 - m) + np.asarray(col, np.float32) * m
    # charco de luz: elipse en tres tonos de borde blando
    def charco(self, x, y, rx, ry, col, op=1., b=.16, pasos=((1., .4), (.68, .7), (.4, 1.))):
        Y, X = np.mgrid[0:H, 0:W].astype(np.float32); d = np.sqrt(((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2); m = 0
        for r, o in pasos: m = np.maximum(m, np.clip((r - d) / b + .5, 0, 1) * o)
        self.masc(m, col, op)
def relleno(P): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.clip(np.asarray(P, float), -8000, 8000) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(np.float32) / 255
def emision(L, C): e = cv2.resize(C.e, (W, H), interpolation=cv2.INTER_AREA)[..., None]; return L * (1 - e) + e
def haz(M, Q, nombre):   # luz en el aire: una forma ancha, casi plana, que se apaga al alejarse
    P = np.array(M.poli(Q)); m = cv2.GaussianBlur(relleno(P), (0, 0), 5); a, b = P[:2].mean(0), P[2:].mean(0); d = b - a
    Y, X = np.mgrid[0:H, 0:W].astype(np.float32); t = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1]) / (d @ d), 0, 1); guarda(np.repeat((m * (1 - .7 * t))[..., None], 3, 2), nombre)

PIEDRA, PIEDRA2, MADERA, MADERA2, SUELO, TECHO, TEAL, TEAL2, CREMA = '#CDBCA8', '#D9CBB8', '#B87C4C', '#9A653D', '#C6B29A', '#D3C6B5', '#5F8A8C', '#4B7175', '#F1E6CF'
U, V, WW = (0, 0, 1), (0, 1, 0), (1, 0, 0)

# =============== SASTRERÍA ===============  x −2,6…3,1 · z −2…6 · alto 3,9. Escaparate a la izquierda; al fondo, cortina del probador y estantería de telas.
X0, X1, ZF, AL = -2.6, 3.1, 6.0, 3.9
VEN = [(1.35, 2.85), (3.15, 4.65)]; VY0, VY1 = .75, 3.15          # dos hojas de escaparate
def fuera(M, noche):   # la calle vista por el escaparate: pocas formas grandes
    q = lambda z0, z1, y0, y1, x, c, l=.6: M.cara([(x, y0, z0), (x, y0, z1), (x, y1, z1), (x, y1, z0)], c, linea=l, e=1.)
    cielo, casa, casa2, tejado, copa = ('#2C3A66', '#232E54', '#1E2848', '#1B2342', '#1C2A48') if noche else ('#F6E7C4', '#E3C9A2', '#D6B48C', '#B87B55', '#A9A878')
    q(-6, 40, -4, 16, -12, cielo, 0)
    for z0, z1, h, c in ((2, 6.5, 3.1, casa), (7, 12.5, 4.3, casa2), (13, 20, 3.3, casa)):
        q(z0, z1, -4, h, -10, c); q(z0 - .25, z1 + .25, h, h + .55, -10, tejado)
        for z in np.arange(z0 + .7, z1 - .9, 1.7): q(z, z + .7, h - 1.5, h - .6, -9.9, ('#E8B65E' if R.random() < .4 else '#18203C') if noche else '#8FA0A0', .5)
    for z, y, r in ((5.6, 1., 1.1), (6.9, 1.7, 1.4), (12.6, 1.2, 1.3)):
        t = np.linspace(0, 6.28, 30)[:-1]; rr = r * (1 + .07 * np.sin(t * 7)); M.cara([(-8, y + s * b, z + s * a) for s, a, b in zip(rr, np.cos(t), np.sin(t))], copa, linea=.6, e=1.)
def sastreria(M, noche=False):
    L = M.L; fuera(M, noche)
    M.cara([(X0, AL, -2), (X1, AL, -2), (X1, AL, ZF), (X0, AL, ZF)], tono(TECHO, .93), linea=0, var=0)
    oF = (0, 0, ZF); M.muro(oF, WW, V, X0, X1, 0, AL, PIEDRA); M.rect(oF, WW, V, X0, X1, AL - .2, AL, PIEDRA2); M.rect((0, 0, ZF - .04), WW, V, X0, X1, 0, .2, PIEDRA2)
    o = (X0, 0, 0); z1, z2 = VEN[0][0], VEN[1][1]                               # pared izquierda alrededor del escaparate
    for a in ((-2, z1, 0, AL), (z2, ZF, 0, AL), (z1, z2, 0, VY0), (z1, z2, VY1, AL), (VEN[0][1], VEN[1][0], VY0, VY1)): M.muro(o, U, V, *a, tono(PIEDRA, .955))
    M.rect(o, U, V, -2, ZF, AL - .2, AL, tono(PIEDRA2, .95)); M.rect(o, U, V, -2, ZF, 0, .2, tono(PIEDRA2, .95))
    oD = (X1, 0, 0); M.muro(oD, U, V, -2, ZF, 1.15, AL, tono(PIEDRA, .97), falta=.6); M.rect(oD, U, V, -2, ZF, 0, 1.15, tono(TEAL, .95), linea=.7); M.rect((X1 - .03, 0, 0), U, V, -2, ZF, 1.13, 1.23, PIEDRA2)
    for x in (X0, X1): M.raya((x, 0, ZF), (x, AL, ZF), osc(PIEDRA, .5), 1.05, huecos=0)
    for z in (4.2, 1.9, -.4): M.caja(X0, X1, AL - .32, AL, z, z + .3, MADERA2, vetas=2, var=.03)
    M.suelo(X0, X1, -2, ZF, SUELO); M.raya((X0, 0, ZF), (X1, 0, ZF), osc(SUELO, .5), 1., huecos=0)
    for x in (X0, X1): M.raya((x, 0, -2), (x, 0, ZF), osc(SUELO, .5), 1., huecos=0)
    for za, zb in VEN:                                                              # marcos: madera naranja gruesa, varillas finas oscuras
        for t in (1 / 3, 2 / 3): M.raya((X0 + .03, VY0, za + (zb - za) * t), (X0 + .03, VY1, za + (zb - za) * t), '#6B4A3A', 1.3, huecos=0, e=.4)
        M.raya((X0 + .03, 2.45, za), (X0 + .03, 2.45, zb), '#6B4A3A', 1.3, huecos=0, e=.4)
        for q in ((za, za + .1, VY0, VY1), (zb - .1, zb, VY0, VY1), (za, zb, VY1 - .1, VY1), (za, zb, VY0, VY0 + .1)): M.rect((X0 + .05, 0, 0), U, V, *q, MADERA, var=.03)
    M.caja(X0, X0 + .32, VY0 - .1, VY0, z1 - .1, z2 + .1, PIEDRA2)
    for z, r, h, c in ((3.9, .09, .3, '#D8C08A'), (2.2, .07, .2, '#7E8FA6'), (2.0, .07, .2, '#B4564A')): M.caja(X0 + .08, X0 + .08 + 2 * r, VY0, VY0 + h, z, z + 2 * r, c, linea=.8)
    # probador: arco de madera y cortina teal de pliegues grandes
    a0, a1, yh = -1.55, -.2, 2.35; M.rect((0, 0, ZF - .03), WW, V, a0, a1, 0, yh, '#3F5A60', linea=0)
    n = 5; bor = [(a0 + (a1 - a0) * i / n, .06 + .05 * (i % 2)) for i in range(n + 1)]; M.cara(M.pl((0, 0, ZF - .06), WW, V, bor + [(a1, yh), (a0, yh)]), TEAL, linea=.9)
    for i in range(n):
        xa = a0 + (a1 - a0) * (i + .62) / n; xb = a0 + (a1 - a0) * (i + 1) / n; M.cara(M.pl((0, 0, ZF - .065), WW, V, [(xa, .1), (xb, .1), (xb - .01, yh), (xb - .05, yh)]), TEAL2, linea=0)
        M.raya((xb, .1, ZF - .07), (xb - .02, yh - .1, ZF - .07), osc(TEAL, .6), .8)
    for q in ((a0 - .14, a0, 0, yh + .16), (a1, a1 + .14, 0, yh + .16)): M.rect((0, 0, ZF - .08), WW, V, *q, MADERA, var=.03)
    M.rect((0, 0, ZF - .09), WW, V, a0 - .22, a1 + .22, yh, yh + .2, MADERA)
    # reloj y patrón de costura
    t = np.linspace(0, 6.28, 40)[:-1]; cx, cy = .55, 2.72
    for r, c in ((.27, MADERA2), (.21, CREMA)): M.cara(M.pl((0, 0, ZF - .02), WW, V, [(cx + r * np.cos(a), cy + r * np.sin(a)) for a in t]), c, linea=.9)
    for a, l in ((1.2, .15), (2.6, .11)): M.raya((cx, cy, ZF - .03), (cx + l * np.cos(a), cy + l * np.sin(a), ZF - .03), '#4A342C', 1.1, huecos=0)
    M.rect((0, 0, ZF - .02), WW, V, .18, .86, 1.25, 2.15, CREMA, linea=.8); M.rect((0, 0, ZF - .03), WW, V, .12, .92, 2.13, 2.2, MADERA2, linea=.8)
    M.cara(M.pl((0, 0, ZF - .03), WW, V, [(.3, 1.4), (.34, 1.75), (.27, 1.92), (.42, 2.0), (.5, 1.93), (.58, 2.0), (.73, 1.92), (.68, 1.75), (.72, 1.4)]), '#D9B98C', linea=.7)
    # estantería de telas
    s0, s1 = 1.15, 2.75; zc = ZF - .45; L.mancha(M.poli(M.pl((0, 0, ZF - .01), WW, V, [(s0 - .12, 0), (s1, 0), (s1, 2.75), (s0 - .12, 2.7)])), .35)
    M.caja(s0, s1, 0, 2.6, zc, ZF, MADERA, vetas=2, var=.02); tel = ['#7F9A98', '#C9785C', '#D8B878', '#8B86A6', '#E2D3B6', '#6E8794', '#B98E74']
    for j, (y0, y1) in enumerate(((.12, .72), (.82, 1.4), (1.5, 2.0), (2.1, 2.5))):
        M.rect((0, 0, zc - .01), WW, V, s0 + .08, s1 - .08, y0, y1, '#7A4F38', linea=.8); x = s0 + .12
        while x < s1 - .3 and not (j == 3 and x > 1.9):
            an = R.uniform(.17, .27); al = (y1 - y0) * R.uniform(.72, .92); M.rect((0, 0, zc - .02), WW, V, x, x + an, y0, y0 + al, tel[R.integers(7)], linea=.8, var=.03); x += an + R.uniform(.01, .05)
def perchero(M, x0, x1, z, n=5):
    fe = '#7D6A60'; col = ['#8C86A4', '#C9785C', '#E2D3B6', '#6E8E92', '#C9A56E']
    for x in (x0, x1): M.caja(x - .02, x + .02, 0, 1.62, z, z + .04, fe, linea=.7)
    M.caja(x0 - .05, x1 + .05, 1.6, 1.65, z, z + .04, fe, linea=.7)
    for i in range(n):
        a = x0 + .1 + (x1 - x0 - .42) * i / max(1, n - 1); l = (.62, .5, .85, .55, .7)[i % 5]; c = col[i % 5]
        M.cara(M.pl((0, 0, z - .02), WW, V, [(a, l), (a + .3, l - .02), (a + .29, 1.36), (a + .17, 1.52), (a + .12, 1.52), (a + .01, 1.36)]), c, linea=.9, var=.03)
        M.cara(M.pl((0, 0, z - .025), WW, V, [(a + .2, l), (a + .3, l - .02), (a + .29, 1.36), (a + .22, 1.42)]), osc(c, .8), linea=0)
        for t in (.1, .18): M.raya((a + t, l + .06, z - .03), (a + t - .01, l + R.uniform(.35, .55), z - .03), osc(c, .7), .7, op=.7)
def mesa(M, x0, x1, z0, z1, alto=.82):
    for x, z in ((x0 + .08, z1 - .12), (x1 - .16, z1 - .12), (x0 + .08, z0 + .05), (x1 - .16, z0 + .05)): M.caja(x, x + .09, 0, alto, z, z + .09, MADERA2, linea=.9)
    M.caja(x0 + .06, x1 - .06, alto - .2, alto - .06, z0 + .05, z1 - .05, MADERA2, linea=.9); M.caja(x0, x1, alto - .06, alto, z0, z1, MADERA, vetas=4)
def carretes(M, x, z, y, cols):
    t = np.linspace(0, 6.28, 20)[:-1]
    for i, c in enumerate(cols):
        X, Z = x + i * .095, z + .05 * (i % 2); el = lambda h, r: [(X + r * np.cos(a), y + h, Z + r * np.sin(a)) for a in t]
        for h0, h1, r, k in ((0, .015, .036, MADERA2), (.015, .085, .027, c), (.085, .1, .036, MADERA2)):
            P = M.poli(el(h0, r)) + M.poli(el(h1, r)); H_ = cv2.convexHull(np.array(P, np.float32))[:, 0]; kk = M.L.pieza(H_, k); M.L.trazo(H_, osc(kk, .55), 2.8, cierra=True, suave=True)
        M.cara(el(.1, .036), tono(MADERA2, 1.15), linea=.9)
def telas(M, x, z, y, cols, an=.42, fo=.3):
    for i, c in enumerate(cols): d = R.uniform(-.02, .02, 2); M.caja(x + d[0], x + an + d[0], y + i * .07, y + (i + 1) * .07, z + d[1], z + fo + d[1], c, linea=.9)
def lampara(M, x, z, y=.82):
    t = np.linspace(0, 6.28, 24)[:-1]; M.cara([(x + .13 * np.cos(a), y + .01, z + .13 * np.sin(a)) for a in t], '#C99A4E', linea=.9); M.caja(x - .015, x + .015, y, y + .52, z, z + .02, '#C99A4E', linea=.7)
    M.cara([(x - .3, y + .48, z), (x + .3, y + .48, z), (x + .13, y + .82, z), (x - .13, y + .82, z)], '#FFE2A0', linea=1, e=1.)
# proyecta cada cristal del escaparate por la dirección del sol sobre el suelo
def sol(M, Lz, d, col, blur=2.2):
    d = np.array(d, float)
    for za, zb in VEN:
        for i in range(3):
            for ya, yb in ((VY0 + .12, 2.42), (2.48, VY1 - .1)):
                a, b = za + (zb - za) * i / 3 + (.1 if i == 0 else .02), za + (zb - za) * (i + 1) / 3 - (.1 if i == 2 else .02)
                Lz.poli(M.poli([tuple(c + d * (-c[1] / d[1])) for c in (np.array([X0, y, z]) for y, z in ((ya, a), (ya, b), (yb, b), (yb, a)))]), col, 1, blur)
def g4():
    global R; R = np.random.default_rng(11); M = Mundo(CAM['g4']); sastreria(M); F = M.L; guarda(F.foto(), 'g4_fondo')
    M.L = Capa(); perchero(M, 1.35, 2.75, 4.3); guarda(M.L.foto(), 'g4_medio')
    M.L = Capa(); mesa(M, .98, 2.6, -.2, .66, .78); telas(M, 1.36, .3, .78, ['#7F9A98', '#C9785C'], .34, .24); carretes(M, 1.12, .46, .78, ['#B4564A', '#E8D9B4', '#5F7F86']); guarda(M.L.foto(), 'g4_cerca')
    # luz de día: sombra malva clara en todo y un haz diagonal ancho y claro
    som, lu = np.array([.865, .83, .815]), np.array([1.08, 1.01, .91]); A = Luz(som)
    suelo = relleno(M.poli([(X0, 0, -2), (X1, 0, -2), (X1, 0, ZF), (X0, 0, ZF)]))[..., None]; fondo = relleno(M.poli([(X0, 0, ZF), (X1, 0, ZF), (X1, AL, ZF), (X0, AL, ZF)]))[..., None]
    B = Luz(som); sol(M, B, (1.0, -.92, .13), lu * [1.06, .98, .85]); A.m = A.m * (1 - suelo) + B.m * suelo
    C = Luz(som * 1.03); C.poli(M.poli([(X0, 3.25, ZF), (X1, 1.55, ZF), (X1, 0, ZF), (X0, 0, ZF)]), lu * [.97, .965, .95], 1, 3); A.m = A.m * (1 - fondo) + C.m * fondo
    guarda(emision(A.m, F) / 1.15, 'g4_luz_dia'); haz(M, [(X0, 3.2, 1.35), (X0, 3.2, 4.65), (2.2, .1, 5.3), (2.2, -.1, 2.0)], 'g4_haz_dia')
def g1():
    global R; R = np.random.default_rng(12); M = Mundo(CAM['g1']); sastreria(M, True); F = M.L; lx, lz = 2.3, 3.6; guarda(F.foto(), 'g1_fondo')
    M.L = Capa(); mesa(M, 1.45, 2.95, 3.1, 4.0); telas(M, 1.55, 3.4, .82, ['#7F9A98', '#E2D3B6']); lampara(M, lx, lz); guarda(M.L.foto(), 'g1_medio'); em = np.maximum(F.e * (1 - M.L.a), M.L.e); F.e = em
    A = Luz([.26, .30, .47]); w = np.array([1.12, .90, .62]); x, y = M.pr(M.cam((lx, 1.5, lz)))
    A.charco(x, y, 560, 520, w * .74, .85, b=.55); xf, yf = M.pr(M.cam((lx, 0, lz - .2))); A.charco(xf, yf, 560, 190, w * .8, .8, b=.35)
    guarda(emision(A.m, F) / 1.15, 'g1_luz_noche'); Z = Luz([0, 0, 0]); Z.charco(x, y, 330, 330, [1, 1, 1], 1, b=.5, pasos=((1, .3), (.6, .6), (.3, 1))); guarda(Z.m, 'g1_haz_noche')

# =============== GALERÍA ===============  pasaje comercial antiguo, x −2,7…2,9 · hasta z 15 · alto 4,3
GX0, GX1, GZ, GA = -2.7, 2.9, 15.0, 4.3
TI = [(-1.9, .4, 0), (1.5, 4.1, 0), (5.3, 7.9, 1), (9.1, 11.7, 0), (12.6, 14.4, 0)]
def tienda(M, z0, z1, luz):
    o = lambda d: (GX0 + d, 0, 0); y0, y1 = .7, 2.75; e = 1. if luz else .25; c = MADERA if luz else TEAL2; r2 = '#B0604C' if luz else '#6E8794'
    M.rect(o(0), U, V, z0, z1, y0, y1, '#F3C878' if luz else '#1E2740', linea=0, e=e)
    if luz:                                                                      # dentro: dos chaquetas colgadas y un mostrador
        M.rect(o(.004), U, V, z0, z1, y0, 1.2, '#D99F5B', linea=.5, e=e)
        for z, k, h in ((z0 + .62, '#9A5A44', 2.3), (z0 + 1.95, '#5F7F86', 2.25)): M.cara([(GX0 + .01, h + b, z + a) for a, b in ((-.3, -1.05), (.3, -1.05), (.3, -.2), (.08, 0), (-.08, 0), (-.3, -.2))], k, linea=.8, e=.9)
    else: M.cara([(GX0 + .004, y0, z0 + .5), (GX0 + .004, y0, z0 + 1.), (GX0 + .004, y1, z0 + 1.7), (GX0 + .004, y1, z0 + 1.2)], '#2A3658', linea=0, e=e)     # reflejo del cristal
    for q in ((z0, z0 + .12, y0, y1), (z1 - .12, z1, y0, y1), (z0, z1, y1 - .12, y1), (z0, z1, y0, y0 + .12), ((z0 + z1) / 2 - .04, (z0 + z1) / 2 + .04, y0, y1)): M.rect(o(.03), U, V, *q, c, var=.02, e=.3 if luz else 0)
    M.rect(o(.06), U, V, z0 - .05, z1 + .05, .62, .72, PIEDRA2); M.rect(o(.05), U, V, z0 - .15, z1 + .15, 2.85, 3.3, tono(c, .9), linea=1.)
    yb = 2.45; n = 6; zs = np.linspace(z0 - .1, z1 + .1, n + 1)                     # toldo corto a rayas anchas
    for i in range(n)[::-1]:
        k = (CREMA, r2)[i % 2]; M.cara([(GX0 + .05, 2.85, zs[i]), (GX0 + .05, 2.85, zs[i + 1]), (GX0 + .62, yb, zs[i + 1]), (GX0 + .62, yb, zs[i])], k, linea=.7, var=.01)
        M.cara([(GX0 + .62, yb, zs[i]), (GX0 + .62, yb, zs[i + 1]), (GX0 + .62, yb - .14, zs[i + 1] - .02), (GX0 + .62, yb - .14, zs[i] + .02)], tono(k, .92), linea=.7, var=.01)
def galeria(M):
    o, oD = (GX0, 0, 0), (GX1, 0, 0)
    M.cara([(GX0, GA, -4), (GX1, GA, -4), (GX1, GA, GZ), (GX0, GA, GZ)], tono(TECHO, .85), linea=0, var=0)
    for z in np.arange(-3.4, 14, 3.6):                                            # claraboyas con cielo de noche
        M.cara([(-1.1, GA - .01, z + .4), (1.3, GA - .01, z + .4), (1.3, GA - .01, z + 3.), (-1.1, GA - .01, z + 3.)], '#3A4C82', linea=1.1, e=.75); M.raya((.1, GA - .02, z + .4), (.1, GA - .02, z + 3), '#1E2848', 1.3, huecos=0); M.raya((-1.1, GA - .02, z + 1.7), (1.3, GA - .02, z + 1.7), '#1E2848', 1.3, huecos=0)
    oF = (0, 0, GZ); M.muro(oF, WW, V, GX0, GX1, 0, GA, PIEDRA); t = np.linspace(0, np.pi, 18); cx = .1   # fondo: arco con puerta teal
    for r, c in ((1.2, PIEDRA2), (.98, MADERA2)): M.cara(M.pl((0, 0, GZ - .02), WW, V, [(cx + r, 0)] + [(cx + r * np.cos(a), 2 + r * .8 * np.sin(a)) for a in t] + [(cx - r, 0)]), c, linea=1.)
    for x in (cx - .9, cx + .06): M.rect((0, 0, GZ - .04), WW, V, x, x + .84, 0, 2., TEAL, linea=1.); M.rect((0, 0, GZ - .05), WW, V, x + .14, x + .7, 1.05, 1.85, '#33466E', linea=.8, e=.6)
    M.muro(o, U, V, -4, GZ, 0, GA, tono(PIEDRA, .98)); M.muro(oD, U, V, -4, GZ, 1.1, GA, tono(PIEDRA, .94), falta=.5); M.rect(oD, U, V, -4, GZ, 0, 1.1, tono(TEAL, .8), linea=.6)
    M.rect((GX1 - .03, 0, 0), U, V, -4, GZ, 1.08, 1.2, tono(PIEDRA2, .95)); M.caja(GX0, GX0 + .22, 3.72, 3.95, -4, GZ, PIEDRA2); M.caja(GX1 - .22, GX1, 3.72, 3.95, -4, GZ, tono(PIEDRA2, .95))
    M.caja(GX0, GX0 + .2, 0, GA - .35, 11.88, 12.42, PIEDRA2)
    for i, (z0, z1, luz) in reversed(list(enumerate(TI))):                         # de lejos a cerca: tienda y pilastra
        tienda(M, z0, z1, luz); zp = (.95, 4.7, 8.5, 12.15)
        if i > 0: z = zp[i - 1]; M.caja(GX0, GX0 + .2, 0, GA - .6, z - .27, z + .27, PIEDRA2); M.caja(GX0, GX0 + .28, GA - .6, GA - .35, z - .36, z + .36, PIEDRA2)
    for z0 in (11.6, 5.6): M.rect((GX1 - .05, 0, 0), U, V, z0, z0 + 1.1, 1.55, 2.6, MADERA2, linea=.9); M.rect((GX1 - .06, 0, 0), U, V, z0 + .1, z0 + 1., 1.65, 2.5, '#8FA3A0', linea=.7)
    for z in (10.8, 4.8): M.caja(GX1 - .2, GX1, 0, GA - .35, z - .27, z + .27, tono(PIEDRA2, .97))
    for z0 in (8.9, 2.9):
        M.rect((GX1 - .04, 0, 0), U, V, z0 - .18, z0 + 1.38, 0, 2.62, PIEDRA2, linea=1.); M.rect((GX1 - .05, 0, 0), U, V, z0, z0 + 1.2, 0, 2.45, MADERA, linea=1.)
        for y0, y1 in ((.2, 1.), (1.2, 2.2)): M.rect((GX1 - .06, 0, 0), U, V, z0 + .2, z0 + 1., y0, y1, tono(MADERA, .9), linea=.8)
SU = [(GX0, 0, -4), (GX1, 0, -4), (GX1, 0, GZ), (GX0, 0, GZ)]
def pasillo(k, sem):    # el suelo pulido refleja la galería: se pinta otra vez cabeza abajo, sin línea
    global R; M = Mundo(CAM[k]); R = np.random.default_rng(sem); M.refl = True; galeria(M); E = M.L; M.refl = False; M.L = Capa(); R = np.random.default_rng(sem); galeria(M); M.suelo(GX0, GX1, -4, GZ, '#BBA994', 1.4)
    for x in (GX0, GX1): M.raya((x, 0, -4), (x, 0, GZ), osc(SUELO, .45), 1.1, huecos=0)
    M.raya((GX0, 0, GZ), (GX1, 0, GZ), osc(SUELO, .45), 1., huecos=0); F = M.L; s = cv2.resize(relleno(M.poli(SU)), (W * S, H * S)); ce, ee = (cv2.GaussianBlur(q, (0, 0), 3, sigmaY=12) for q in (E.c, E.e))
    m = (s * (.26 + .42 * np.clip(ee * 4 - 3, 0, 1)))[..., None]; F.c = F.c * (1 - m) + ce * m; F.e = np.maximum(F.e, s * np.clip(ee * 4 - 3, 0, 1) * .8); return M, F
NOCHE = np.array([.23, .30, .54]); CAL = np.array([1.12, .90, .60])
def luz_galeria(M, F, zl, tienda=1.):
    A = Luz(NOCHE); z0, z1 = 5.3, 7.9; T = np.linspace(0, 6.28, 40)[:-1]
    A.poli(M.poli([(GX0, 0, z0 - .2), (GX0, 0, z1 + .2), (1.7, 0, z1 + 1.4), (1.7, 0, z0 - 1.6)]), CAL * .62, .95 * tienda, 3); A.poli(M.poli([(GX0, 0, z0 + .1), (GX0, 0, z1 - .1), (.5, 0, z1 + .5), (.5, 0, z0 - .7)]), CAL * .86, .95 * tienda, 3)
    A.poli(M.poli([(1.5 * np.cos(t), 0, zl + 1.25 * np.sin(t)) for t in T]), CAL * .7, .95, 3); A.poli(M.poli([(1.05 * np.cos(t), 0, zl + .9 * np.sin(t)) for t in T]), CAL * .95, 1, 2.5)
    x, y = M.pr(M.cam((GX0 + .1, 2.2, 6.6))); e = M.k['f'] / M.cam((GX0, 2, 6.6))[2]; A.charco(x, y, 2.6 * e, 2.3 * e, NOCHE * 1.5 + [.1, .06, 0], .6, b=.5); return emision(A.m, F)
def farol(M, z):
    M.raya((0, GA, z), (0, 3.25, z), '#2A2438', 1.2, huecos=0); M.cara([(-.42, 3., z), (.42, 3., z), (.12, 3.3, z), (-.12, 3.3, z)], TEAL2, linea=1.1); M.cara([(-.36, 3., z), (.36, 3., z), (.3, 2.93, z), (-.3, 2.93, z)], '#FFE9B4', linea=.8, e=1.)
def cono(M, z, nombre): haz(M, [(-.3, 2.93, z), (.3, 2.93, z), (1.05, 0, z), (-1.05, 0, z)], nombre)
def g2(): M, F = pasillo('g2', 21); farol(M, 10); guarda(F.foto(), 'g2_fondo'); guarda(luz_galeria(M, F, 10) / 1.15, 'g2_luz'); cono(M, 10, 'g2_haz')
def g3():
    M, F = pasillo('g3', 22); base = [F.c.copy(), F.a.copy(), F.e.copy()]
    for z in (10, 5): F.c, F.a, F.e = [b.copy() for b in base]; farol(M, z); guarda(F.foto(), f'g3_fondo{z}'); guarda(luz_galeria(M, F, z, 0) / 1.15, f'g3_luz{z}'); cono(M, z, f'g3_haz{z}')
def agua(): a = cv2.resize(AGUA, (W // 2, H // 2), interpolation=cv2.INTER_AREA); guarda(np.repeat((.9 + .1 * a)[..., None], 3, 2), 'aguada')
if __name__ == '__main__':
    os.makedirs(SAL, exist_ok=True)
    for n in sys.argv[1:] or ['g1', 'g4', 'g2', 'g3', 'agua']: globals()[n]()
