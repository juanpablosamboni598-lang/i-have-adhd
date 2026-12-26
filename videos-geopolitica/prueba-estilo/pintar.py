# Pinta el pasillo a mano, capa por capa, y lo hornea en src/pintura/*.png. Semilla fija: siempre sale igual.
#   /home/user/tools/vk-venv/bin/python pintar.py [g1 g2 g3 agua]
# Mundo en metros (misma cámara que src/mundo.js). Por cámara: fondo (techo, suelo, paredes) · medio (pilares, percheros, plantas) · cerca (primer término)
# y aparte la luz (se multiplica) y los haces (se suman): así el mismo pasillo sirve de noche, congelado y encendido.
import os, sys, cv2, numpy as np
from PIL import Image
S, W, H = 2, 1080, 1920
SAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'pintura')
SEMI, ALTO, FONDO, MOD = 1.9, 3.15, 17.0, 2.4
CAM = {'g1': dict(h=1.5, f=1075, vy=760, z=-1), 'g2': dict(h=2.15, f=1650, vy=700, z=-2.5), 'g3': dict(h=1.5, f=1650, vy=830, z=0)}
hx = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
R = np.random.default_rng(7)

# ---------- campos de pincel (2x) ----------
T = 4096
def ruido(sx, sy=None, s=1, ang=0):
    n = np.random.default_rng(s).standard_normal((T // 2, T // 2)).astype(np.float32); sy = sy or sx
    n = cv2.GaussianBlur(n, (0, 0), sx / 2, sigmaY=sy / 2, borderType=cv2.BORDER_REFLECT)
    if ang: n = cv2.warpAffine(n, cv2.getRotationMatrix2D((T / 4, T / 4), ang, 1), (T // 2, T // 2), borderMode=cv2.BORDER_REFLECT)
    n = cv2.resize(n, (T, T), interpolation=cv2.INTER_LINEAR); n -= n.mean(); n /= n.std() + 1e-9
    return 1 / (1 + np.exp(-1.7 * n))                      # ≈ uniforme 0…1
def campos():
    global MANCHA, MEDIA, FIBRA, SECO
    b = 0.55 * ruido(110, s=1) + 0.3 * ruido(46, s=2) + 0.15 * ruido(20, s=3); b = np.clip((b - 0.5) * 2.1 + 0.5, 0, 1)
    e = b * 4; k = np.floor(e); f = e - k; MANCHA = np.clip((k + np.clip((f - 0.5) / 0.30 + 0.5, 0, 1)) / 4, 0, 1)   # 4 escalones de borde blando
    q = 0.6 * ruido(70, s=5) + 0.4 * ruido(16, s=6); SECO = np.exp(-((q - 0.52) / 0.011) ** 2) * (ruido(90, s=7) > 0.55)          # borde seco de la aguada
    MEDIA = np.clip(0.6 * ruido(17, s=8) + 0.4 * ruido(7, s=9), 0, 1)
    FIBRA = [np.clip(0.6 * ruido(95, 2.6, s=20 + i, ang=a) + 0.4 * ruido(150, 9, s=30 + i, ang=a), 0, 1) for i, a in enumerate((0, 45, 90, 135))]

class Capa:
    def __init__(self): self.c = np.zeros((H * S, W * S, 3), np.float32); self.a = np.zeros((H * S, W * S), np.float32)
    def caja(self, P, m=4):
        x0, y0 = np.floor(P.min(0) - m).astype(int); x1, y1 = np.ceil(P.max(0) + m).astype(int)
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W * S, x1), min(H * S, y1); return (x0, y0, x1, y1) if x1 - x0 > 1 and y1 - y0 > 1 else None
    def masc(self, P, b): m = np.zeros((b[3] - b[1], b[2] - b[0]), np.uint8); cv2.fillPoly(m, [np.round((P - [b[0], b[1]]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m
    def mezcla(self, b, m, col):
        s = np.s_[b[1]:b[3], b[0]:b[2]]; m = m[..., None] if m.ndim == 2 else m
        self.c[s] = self.c[s] * (1 - m) + col * m; self.a[s] = self.a[s] + (1 - self.a[s]) * m[..., 0]

    # Una pieza pintada: tono propio, aguada, fibra en su dirección y pigmento acumulado en el borde
    def pieza(self, P, col, amp=0.15, ang=None, var=1.0, op=1.0, charco=0.16):
        P = np.asarray(P, float) * S; b = self.caja(P)
        if not b: return hx(col) if isinstance(col, str) else col
        c = (hx(col) if isinstance(col, str) else np.asarray(col, np.float32)).copy()
        c = c * (1 + R.uniform(-.055, .055) * var) + R.uniform(-.012, .012, 3) * var; w, h = b[2] - b[0], b[3] - b[1]
        ox, oy = R.integers(0, T - w + 1), R.integers(0, T - h + 1); s = np.s_[oy:oy + h, ox:ox + w]
        if ang is None: d = P[1] - P[0]; ang = np.degrees(np.arctan2(-d[1], d[0]))
        F = FIBRA[int(round((ang % 180) / 45)) % 4][s]; m = self.masc(P, b); t = 0.5 * MANCHA[s] + 0.2 * MEDIA[s] + 0.3 * F
        d = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 3); g = max(3.0, min(16.0, 0.09 * min(w, h)))
        t = t - charco * 2.2 * np.exp(-d / g) * (0.35 + MEDIA[s]) - 0.16 * SECO[s]; t = np.clip(t, -.5, 1)[..., None]
        osc, cla = c * (1 - amp * np.array([1.05, 1.28, .82], np.float32)), c * (1 + amp * np.array([.62, .5, .3], np.float32))
        self.mezcla(b, m.astype(np.float32) / 255 * op, np.clip(osc + (cla - osc) * t, 0, 1)); return c

    # Trazo a mano: punto cada 60–90 px, desvío ±1,5 px, grosor ×0,7–1,2, huecos y extremos que se pasan
    def trazo(self, P, col, g=4.0, huecos=True, pasa=4.0, op=0.92, cierra=False, suave=False):
        P = np.asarray(P, float)
        if cierra: P = np.vstack([P, P[:1]])
        for a, z in ([(P, None)] if suave else [(P[i:i + 2], 0) for i in range(len(P) - 1)]):
            L = np.hypot(*np.diff(a, axis=0).T); tot = L.sum()
            if tot < 2: continue
            if not suave and tot > 16: u = (a[1] - a[0]) / tot; a = np.array([a[0] - u * R.uniform(-1, pasa), a[1] + u * R.uniform(-1, pasa)]); tot = np.hypot(*(a[1] - a[0])); L = np.array([tot])
            n = max(3, int(tot / (7 if tot > 60 else 2.5))); s = np.linspace(0, tot, n); cu = np.r_[0, np.cumsum(L)]; Q = np.c_[np.interp(s, cu, a[:, 0]), np.interp(s, cu, a[:, 1])]
            k = max(2, int(tot / R.uniform(60, 90)) + 1); kk = np.linspace(0, tot, k + 1); amp = min(1.5, tot * .02)
            j = np.interp(s, kk, R.uniform(-amp, amp, k + 1)); j = cv2.GaussianBlur(j.reshape(1, -1).astype(np.float32), (0, 0), 2.2).ravel(); d = np.gradient(Q, axis=0); N = np.c_[-d[:, 1], d[:, 0]] / (np.hypot(*d.T)[:, None] + 1e-6); Q = Q + N * j[:, None]
            gr = g * np.interp(s, kk, R.uniform(.7, 1.2, k + 1)); pt = min(12, tot * .2); gr = gr * np.clip(.45 + .55 * np.minimum(s, tot - s) / max(pt, 1), .45, 1)
            cortes = [(0, n)]
            if huecos and tot > 90 and R.random() < .55:
                h0 = int(n * R.uniform(.2, .8)); hn = max(1, int(n * R.uniform(.02, .04))); cortes = [(0, h0), (h0 + hn, n)]
            for i0, i1 in cortes:
                if i1 - i0 < 2: continue
                q, nn, gg = Q[i0:i1], N[i0:i1], gr[i0:i1, None] / 2; V = np.vstack([q + nn * gg, (q - nn * gg)[::-1]]) * S; b = self.caja(V)
                if b: self.mezcla(b, self.masc(V, b).astype(np.float32) / 255 * op, col)

    # Mancha sucia y blanda (contacto, humedad). op<0 aclara
    def mancha(self, x, y, rx, ry, op=.35, col=(.36, .27, .33), giro=0):
        rx, ry = max(rx, 2), max(ry, 2); P = np.array([[x - 1.5 * max(rx, ry), y - 1.5 * max(rx, ry)], [x + 1.5 * max(rx, ry), y + 1.5 * max(rx, ry)]]) * S; b = self.caja(P)
        if not b: return
        Y, X = np.mgrid[b[1]:b[3], b[0]:b[2]].astype(np.float32) / S; X -= x; Y -= y; c, s = np.cos(giro), np.sin(giro); U, V = (X * c + Y * s) / rx, (-X * s + Y * c) / ry
        h, w = U.shape; ox, oy = R.integers(0, T - w + 1), R.integers(0, T - h + 1); n = MANCHA[oy:oy + h, ox:ox + w] * .6 + MEDIA[oy:oy + h, ox:ox + w] * .4
        m = np.clip(1.15 - np.sqrt(U * U + V * V) - .55 * (n - .3), 0, 1); m = (m * m * (3 - 2 * m) * op)[..., None]; sl = np.s_[b[1]:b[3], b[0]:b[2]]; self.c[sl] *= 1 - m * (1 - np.asarray(col, np.float32))

    def guarda(self, nombre, colores=256, blur=0, escala=1.0):
        c, a = self.c, self.a
        P = np.dstack([c * a[..., None], a]); P = cv2.resize(P, (W, H), interpolation=cv2.INTER_AREA)
        if blur: P = cv2.GaussianBlur(P, (0, 0), blur)
        a = P[..., 3:]; c = P[..., :3] / np.maximum(a, 1e-4); I = np.clip(np.dstack([c, a]) * 255 + .5, 0, 255).astype(np.uint8)
        im = Image.fromarray(I if a.min() < .99 else I[..., :3]); guarda(im, nombre, escala)
def guarda(im, nombre, escala=1.0):
    if escala != 1: im = im.resize((round(im.width * escala), round(im.height * escala)), Image.LANCZOS)
    f = os.path.join(SAL, nombre + '.png'); im.save(f, optimize=True); print(f'{nombre:12s} {os.path.getsize(f) / 1e6:.2f} MB', flush=True)

# ---------- paleta de albedo: apagada, una gama cálida (la luz se multiplica después) ----------
C = dict(techo='#C8BAAE', viga='#9A7D66', marcoL='#8F7A6A', lampara='#FFF3D2', baldosa=['#E3C8A4', '#D9BC98', '#DDC5AA', '#CFB18E'], alfombra='#94605A', alfombraB='#83504E', ribete='#C9A067',
         muro=['#D9C2A6', '#D2BAA2', '#DCC4A2'], ladrillo='#B98468', azulejo=['#9DAA98', '#A8B09A', '#93A297', '#B2B49E'], madera=['#A77B5C', '#9A7056', '#B0866A', '#8E6750'], persiana='#A9A7A6', interior=['#8A6F5E', '#75777A', '#8D7F6A'],
         tela=['#8A9A94', '#A8756A', '#C0A274', '#78809A', '#94788A', '#D8C8AE', '#6F7F78'], metal='#8C8A92', hoja=['#7F8E68', '#6E805F', '#93996E'], barro='#B07A5C', papel='#E2D3B6')
osc = lambda c, k=.6: np.clip((hx(c) if isinstance(c, str) else c) * np.array([k * 1.02, k * .95, k * 1.0], np.float32), 0, 1)

class Pasillo:
    def __init__(self, cam):
        self.k = cam; self.near = cam['z'] + .36; self.fondo, self.medio, self.cerca = Capa(), Capa(), Capa()
    def p(self, X, Y, Z): k = self.k; d = max(.35, Z - k['z']); return (540 + k['f'] * X / d, k['vy'] + k['f'] * (k['h'] - Y) / d)
    def esc(self, Z): return self.k['f'] / max(.35, Z - self.k['z'])
    def z(self, z): return min(FONDO, max(self.near, z))
    def g(self, Z): return float(np.clip(1.7 + self.esc(Z) / 165, 1.8, 5.6))      # 4–6 px cerca, más fina lejos
    def cara(self, L, v3, col, Z, linea=1.0, k=.6, doble=False, **kw):
        P = [self.p(*q) for q in v3]; c = L.pieza(P, col, **kw)
        if linea: L.trazo(P, osc(c, k), self.g(Z) * linea, cierra=True)
        if doble:
            q = np.array(P); m = q.mean(0); r = 7 / max(20, np.abs(q - m).min(1).max()); L.trazo(q + (m - q) * r, osc(c, k + .1), self.g(Z) * .55, cierra=True)
        return c

    # tablón con vetas entre 4 puntos 3D (a,b = largo; c,d = vuelta)
    def tabla(self, L, v3, Z, col=None, n=4, linea=1.0):
        col = col or C['madera'][R.integers(4)]; c = self.cara(L, v3, col, Z, linea, amp=.2); A, B, D, E = [np.array(q, float) for q in v3]; e = self.esc(Z); ancho = np.linalg.norm(E - A) * e
        for _ in range(int(min(n, ancho / 7))):
            v = R.uniform(.12, .88); a, b = sorted(R.uniform(0, 1, 2));
            if b - a < .25: continue
            pt = [self.p(*((A + (E - A) * (v + R.normal(0, .025))) * (1 - t) + (B + (D - B) * v) * t)) for t in np.linspace(a, b, 4)]; L.trazo(pt, osc(c, R.uniform(.68, .85)), max(1.1, self.g(Z) * .42), huecos=False, op=.7, suave=True)
        if ancho > 24 and R.random() < .5:
            t, v = R.uniform(.2, .8), R.uniform(.3, .7); x, y = self.p(*((A + (E - A) * v) * (1 - t) + (B + (D - B) * v) * t)); r = min(9, ancho * .13); th = np.linspace(0, 5.6, 10); L.trazo(np.c_[x + r * np.cos(th), y + 1.6 * r * np.sin(th)], osc(c, .66), 1.6, huecos=False, suave=True, op=.8)
        return c

    # ---------- techo, suelo y fondo ----------
    def techo(self):
        L = self.fondo; P = self.p
        for i in range(int(FONDO / MOD), int(np.floor(self.k['z'] / MOD)) - 1, -1):
            z0, z1 = i * MOD, (i + 1) * MOD
            if z1 <= self.near: continue
            c = self.z; xs = np.array([-SEMI, -.72, .72, SEMI]) + np.r_[0, R.uniform(-.05, .05, 2), 0]; zm = c(z0 + 1.3)
            for j in range(3):
                for (u, v) in ((.3, 1.32), (1.32, MOD)):
                    if c(z0 + v) - c(z0 + u) > .02: self.cara(L, [(xs[j], ALTO, c(z0 + u)), (xs[j + 1], ALTO, c(z0 + u)), (xs[j + 1], ALTO, c(z0 + v)), (xs[j], ALTO, c(z0 + v))], C['techo'], zm, .8, k=.72, amp=.13, ang=0)
            if R.random() < .8: x, y = P(R.uniform(-1.6, 1.6), ALTO, c(z0 + R.uniform(.5, 2))); e = self.esc(c(z0 + 1)); L.mancha(x, y, e * .5, e * .13, .22, (.62, .5, .42))
            l0, l1 = c(z0 + .85), c(z0 + 1.72)
            if l1 - l0 > .05:
                x, y = P(0, ALTO, (l0 + l1) / 2); e = self.esc((l0 + l1) / 2); L.mancha(x, y, e * .75, max(6, abs(P(0, ALTO, l0)[1] - P(0, ALTO, l1)[1]) * .75), .25)
                self.cara(L, [(-.56, ALTO, l0 - .04), (.56, ALTO, l0 - .04), (.56, ALTO, l1 + .04), (-.56, ALTO, l1 + .04)], C['marcoL'], l0, 1, amp=.16)
                for a, b in ((-.47, -.02), (.02, .47)): self.cara(L, [(a, ALTO, l0 + .04), (b, ALTO, l0 + .04), (b, ALTO, l1 - .04), (a, ALTO, l1 - .04)], C['lampara'], l0, .6, amp=.05, var=.2)
            a, b = c(z0), c(z0 + .28)
            if b - a > .02:
                yb = ALTO - .16
                self.tabla(L, [(-SEMI, yb, a), (SEMI, yb, a), (SEMI, yb, b), (-SEMI, yb, b)], a, C['viga'], 5)
                self.tabla(L, [(-SEMI, ALTO, a), (SEMI, ALTO, a), (SEMI, yb, a), (-SEMI, yb, a)], a, C['viga'], 6)
    def suelo(self):
        L = self.fondo; c = self.z; t = .62; y0 = self.p(0, 0, FONDO)[1]; L.pieza([(-9, y0), (W + 9, y0), (W + 9, H + 9), (-9, H + 9)], '#9C8468', amp=.15)
        for iz in range(int(FONDO / t), int(self.near // t) - 1, -1):
            a, b = c(iz * t), c((iz + 1) * t)
            if b - a < .02: continue
            dx = R.uniform(-.03, .03)
            for ix in range(-4, 4):
                x0, x1 = max(-SEMI, ix * t + dx), min(SEMI, (ix + 1) * t + dx)
                if x1 - x0 < .04 or (x0 > -.62 and x1 < .62): continue
                k = 0 if (ix + iz) % 2 else 1; col = C['baldosa'][(k * 2 + R.integers(2)) % 4]; z = (a + b) / 2; q = self.cara(L, [(x0, 0, a), (x1, 0, a), (x1, 0, b), (x0, 0, b)], col, z, .8, k=.7, amp=.17, var=1.5, ang=R.choice([0, 45, 135]))
                e = self.esc(z)
                if e > 110 and R.random() < .2:   # grieta o desconchón
                    u, v = R.uniform(.1, .7), R.uniform(.1, .6); pt = [(x0 + (x1 - x0) * (u + d * .13 + R.uniform(-.05, .05)), 0, a + (b - a) * (v + d * .12 + R.uniform(-.05, .05))) for d in range(4)]; L.trazo([self.p(*w) for w in pt], osc(q, .72), self.g(z) * .5, suave=True, huecos=False)
        for z in range(int(FONDO), -4, -1):       # manchas de pisadas
            if z > self.near + .3 and R.random() < .85: x, y = self.p(R.uniform(-1.6, 1.6), 0, z); e = self.esc(z); L.mancha(x, y, e * R.uniform(.25, .6), e * .1, .2, (.55, .45, .45))
        A = .74; zs = [self.near] + [z for z in np.arange(np.floor(self.near) + 1, FONDO, 1.0)] + [FONDO]
        for a, b in list(zip(zs, zs[1:]))[::-1]:
            m = (a + b) / 2; g = self.g(a)
            self.cara(L, [(-A, 0, a), (A, 0, a), (A, 0, b), (-A, 0, b)], C['ribete'], m, 0, amp=.18, var=.4); q = L.pieza([self.p(*v) for v in [(-A + .09, 0, a), (A - .09, 0, a), (A - .09, 0, b), (-A + .09, 0, b)]], C['alfombra'], amp=.2, var=.25, ang=90)
            if b - a > .5:                          # rombos tono sobre tono, gastados y desiguales
                for x in (-.3, .3): w = .13 * R.uniform(.85, 1.1); h = .2 * R.uniform(.85, 1.1); d = m + R.uniform(-.05, .05) + (.25 if x > 0 else -.2); self.cara(L, [(x, 0, d - h), (x + w, 0, d), (x, 0, d + h), (x - w, 0, d)], C['alfombraB'], m, .45, amp=.2, k=.8, op=R.uniform(.55, .95))
            for s in (-1, 1):
                e = self.esc(m); L.trazo([self.p(s * A, 0, a), self.p(s * A, 0, b)], osc(C['ribete'], .5), g); L.trazo([self.p(s * (A - .09), 0, a), self.p(s * (A - .09), 0, b)], osc(q, .55), g * .7); L.trazo([self.p(s * (A - .15), 0, a), self.p(s * (A - .15), 0, b)], osc(C['ribete'], .8), g * .45)
                x, y = self.p(s * (A + .07), 0, m); L.mancha(x, y, e * .1, abs(self.p(0, 0, a)[1] - self.p(0, 0, b)[1]) * .62, .35)
            for _ in range(5): # pelo gastado
                x, z = R.uniform(-.55, .55), R.uniform(a, b); l = R.uniform(.05, .16); L.trazo([self.p(x, 0, z), self.p(x + R.uniform(-.02, .02), 0, min(FONDO, z + l))], osc(q, R.choice([.75, 1.22])), max(1.1, g * .4), huecos=False, op=.6)
    def salida(self):
        L = self.fondo; Z = FONDO; self.cara(L, [(-SEMI, 0, Z), (SEMI, 0, Z), (SEMI, ALTO, Z), (-SEMI, ALTO, Z)], C['muro'][1], Z, amp=.18)
        for x0, x1 in ((-1.12, 0), (0, 1.12)):
            self.tabla(L, [(x0, 2.2, Z), (x0, 0, Z), (x1, 0, Z), (x1, 2.2, Z)], Z, C['madera'][1], 5); m = (x0 + x1) / 2
            self.cara(L, [(m - .3, 1.2, Z), (m + .3, 1.2, Z), (m + .3, 1.9, Z), (m - .3, 1.9, Z)], '#C9BFA0', Z, .8, amp=.2); self.cara(L, [(m - .32, .2, Z), (m + .32, .2, Z), (m + .32, .9, Z), (m - .32, .9, Z)], C['madera'][3], Z, .7, amp=.2)
        self.tabla(L, [(-1.25, 2.34, Z), (1.25, 2.34, Z), (1.25, 2.2, Z), (-1.25, 2.2, Z)], Z)
        self.cara(L, [(-.62, 2.5, Z), (.62, 2.47, Z), (.62, 2.86, Z), (-.62, 2.88, Z)], '#5E7A6C', Z, amp=.18)
        F = {'S': [(1, .1), (.5, 0), (0, .25), (.5, .5), (1, .75), (.5, 1), (0, .9)], 'A': [(0, 1), (.5, 0), (1, 1)], 'a': [(.2, .65), (.8, .65)], 'L': [(0, 0), (0, 1), (.9, 1)], 'I': [(.5, 0), (.5, 1)], 'D': [(0, 0), (0, 1), (.7, .85), (.95, .5), (.7, .15), (0, 0)]}
        for n, l in enumerate('SALIDA'):
            for q in ([F[l], F['a']] if l == 'A' else [F[l]]): L.trazo([self.p(-.5 + n * .175 + x * .115, 2.79 - y * .22, Z) for x, y in q], hx('#EFE6C8'), 2.6, huecos=False, suave=True)

    # ---------- paredes ----------
    def modulo(self, s, i, tipo):
        L, z0, X = self.fondo, i * MOD, s * SEMI; c = self.z; Z = z0 + 1.2
        if z0 + MOD <= self.near + .02: return
        q = lambda a, b, y0, y1, x=X: [(x, y0, c(z0 + a)), (x, y0, c(z0 + b)), (x, y1, c(z0 + b)), (x, y1, c(z0 + a))]; e = self.esc(c(Z)); g = self.g(c(Z)); pt = lambda a, y, x=X: self.p(x, y, c(z0 + a))
        if c(z0 + MOD) - c(z0) < .05: return
        mc = self.cara(L, q(0, MOD, 0, ALTO), C['muro'][(i + (s > 0)) % 3], c(Z), .7, amp=.2, var=1.2)
        for _ in range(3): x, y = pt(R.uniform(.3, 2.2), R.uniform(.5, 2.9)); L.mancha(x, y, e * R.uniform(.15, .4), e * R.uniform(.2, .5), .16, (.7, .56, .5))
        if R.random() < .7 and e > 90:            # grieta del yeso
            a, y = R.uniform(.4, 2), 2.95; w = [pt(a + .06 * k + R.uniform(-.05, .05), y - .09 * k) for k in range(5)]; L.trazo(w, osc(mc, .7), g * .5, suave=True, huecos=False)
        # zócalo de azulejos desiguales
        for r in range(2):
            a = 0.0
            while a < MOD - .02:
                w = .24 * R.uniform(.9, 1.12); b = min(MOD, a + w)
                if c(z0 + b) - c(z0 + a) > .015: self.cara(L, q(a, b, .2 * r + .02, .2 * r + .2), C['azulejo'][R.integers(4)], c(z0 + a), .55, k=.68, amp=.2, var=1.6)
                a = b
        self.tabla(L, q(0, MOD, .42, .5), c(Z), C['madera'][2], 2)
        if tipo != 3: self.escaparate(s, i, tipo, q, pt, e, g, Z)
        else:                                      # muro con carteles y reloj
            for a, b, y0, y1, col in ((.55, 1.15, 1.0, 1.95, C['papel']), (1.4, 1.95, 1.2, 1.85, '#B7A58E')):
                if c(z0 + b) - c(z0 + a) < .1: continue
                x, y = pt((a + b) / 2, (y0 + y1) / 2); L.mancha(x + 6 * s, y + 10, e * (b - a) * .6, e * (y1 - y0) * .62, .4); self.tabla(L, q(a, b, y0, y1), c(Z), None, 2); self.cara(L, q(a + .07, b - .07, y0 + .07, y1 - .07), col, c(Z), .6, amp=.22)
                L.trazo([pt(a + .15, y0 + .25), pt((a + b) / 2, y1 - .2), pt(b - .15, y0 + .25)], osc(col, .62), g * .7); L.trazo([pt(a + .14, y0 + .17), pt(b - .16, y0 + .16)], osc(col, .7), g * .6)
        # cornisa: doble línea y dentículos
        self.tabla(L, q(0, MOD, 2.97, 3.13), c(Z), C['madera'][0], 4)
        for k in range(8):
            a = .15 + k * .29
            if c(z0 + a + .12) - c(z0 + a) > .05: self.cara(L, q(a, a + .13 * R.uniform(.9, 1.1), 2.9, 2.98), C['madera'][3], c(z0 + a), .5, amp=.2)
        x, y = pt(1.2, 0); L.mancha(x, y, abs(pt(0, 0)[0] - pt(MOD, 0)[0]) * .55 + 6, e * .12, .45, giro=np.arctan2(pt(MOD, 0)[1] - pt(0, 0)[1], pt(MOD, 0)[0] - pt(0, 0)[0]))

    def escaparate(self, s, i, tipo, q, pt, e, g, Z):
        L, c, z0 = self.fondo, self.z, i * MOD; Z = c(Z); a0, a1 = .46, 2.24; X = s * SEMI
        x, y = pt(1.35, 1.35); L.mancha(x, y, abs(pt(a0, 1)[0] - pt(a1, 1)[0]) * .78, e * 1.15, .3)
        A = lambda u: a0 + (a1 - a0) * u; f = lambda V: [(X, y, c(z0 + A(u))) for u, y in V]
        # rótulo de madera con dibujo pintado
        self.tabla(L, q(.38, 2.32, 2.42, 2.82), Z, C['madera'][3] if i % 2 else '#7F8F88', 5)
        L.trazo([pt(.46, 2.47), pt(2.24, 2.47), pt(2.24, 2.77), pt(.46, 2.77)], osc(C['papel'], .8), g * .5, cierra=True)
        for k in range(5):
            a = .72 + k * .28; h = R.uniform(.1, .19); w = R.uniform(.09, .16); L.trazo([pt(a, 2.54), pt(a + w * .1, 2.54 + h), pt(a + w, 2.54 + h * R.uniform(.2, 1)), pt(a + w * .9, 2.54)], hx(C['papel']), g * 1.0, huecos=False, suave=R.random() < .5)
        if tipo == 0:                              # persiana
            y = .5
            while y < 2.28: h = .125 * R.uniform(.92, 1.08); self.cara(L, q(a0, a1, y, min(2.3, y + h)), C['persiana'], Z, .65, k=.68, amp=.2, var=1.5); y += h
            L.trazo([pt(a, 1.2 + .3 * np.sin(a * 5)) for a in np.linspace(.7, 1.9, 14)], hx('#8C6A72'), g * 1.7, suave=True, op=.6)
            u, v = pt(1.35, .58); r = e * .05; L.pieza([(u - r, v - r), (u + r, v - r), (u + r, v + r), (u - r, v + r)], C['ribete']); L.trazo([(u - r, v - r), (u + r, v - r), (u + r, v + r), (u - r, v + r)], osc(C['ribete'], .5), g * .6, cierra=True)
        elif tipo == 4:                            # puerta doble
            for u0, u1 in ((a0, 1.35), (1.35, a1)):
                w = (u1 - u0) / 3
                for k in range(3):
                    if c(z0 + u0 + w * (k + 1)) - c(z0 + u0 + w * k) > .02: v = q(u0 + w * k, u0 + w * (k + 1), .02, 2.3); self.tabla(L, [v[3], v[0], v[1], v[2]], Z, None, 3, .8)
                m = (u0 + u1) / 2; self.cara(L, q(m - .25, m + .25, 1.25, 1.95), '#B9B391', Z, .9, amp=.24, doble=True)
                for y in (.35, 1.0): self.tabla(L, q(u0, u1, y, y + .1), Z, C['madera'][3], 2, .7)
                u, v = pt(1.35 + (.09 if u0 > a0 else -.09), 1.08); L.pieza([(u + e * .035 * np.cos(t), v + e * .035 * np.sin(t)) for t in np.linspace(0, 6.28, 12)], C['ribete'])
        else:
            col = C['interior'][(i + tipo) % 3]; self.cara(L, q(a0, a1, .5, 2.3), col, Z, .8, amp=.3)
            u, v = pt(1.35, 2.25); L.mancha(u, v, abs(pt(a0, 1)[0] - pt(a1, 1)[0]) * .6, e * .5, .45)
            if tipo == 1:                          # vestido, abrigo y sombrero
                self.tabla(L, f([(0, 2.06), (1, 2.06), (1, 2.02), (0, 2.02)]), Z, None, 0, .5); n = R.integers(7)
                V = [(.16, 1.94), (.34, 1.94), (.36, 1.5), (.49, .78), (.27, .7), (.05, .8), (.14, 1.5)]; k = self.cara(L, f(V), C['tela'][n], Z, 1, amp=.26)
                for a, b in ((.2, .15), (.26, .28), (.31, .4)): L.trazo([self.p(*w) for w in f([(a, 1.45), ((a + b) / 2, 1.1), (b, .84)])], osc(k, .7), g * .6, suave=True, huecos=False)
                L.trazo([self.p(*w) for w in f([(.14, 1.5), (.36, 1.48)])], osc(k, .6), g * .8)
                V = [(.62, 1.98), (.84, 1.98), (.95, 1.72), (.9, 1.2), (.86, 1.25), (.86, .92), (.6, .9), (.6, 1.25), (.55, 1.2), (.52, 1.72)]; k = self.cara(L, f(V), C['tela'][(n + 3) % 7], Z, 1, amp=.26)
                L.trazo([self.p(*w) for w in f([(.73, 1.98), (.73, .92)])], osc(k, .6), g * .8); L.trazo([self.p(*w) for w in f([(.66, 1.98), (.73, 1.6), (.8, 1.98)])], osc(k, .6), g * .8)
                for y in (1.5, 1.35, 1.2): u, v = self.p(*f([(.76, y)])[0]); L.mancha(u, v, e * .02, e * .02, .8)
            else:                                  # estantes
                for y in (.92, 1.36, 1.8):
                    u = .05
                    while u < .86:
                        w, h = R.uniform(.12, .24), R.uniform(.14, .3); k = C['tela'][R.integers(7)]; m = R.integers(4)
                        if u + w > .96: break
                        if m == 0: k = self.cara(L, f([(u, y), (u + w, y), (u + w * .8, y + .07), (u + w * .78, y + .24), (u + w * .22, y + .24), (u + w * .2, y + .07)]), k, Z, .8, amp=.24)
                        elif m == 1:
                            for t in range(3): self.cara(L, f([(u, y + t * .075), (u + w, y + t * .075), (u + w * R.uniform(.92, 1.04), y + t * .075 + .07), (u + w * R.uniform(-.04, .06), y + t * .075 + .07)]), C['tela'][R.integers(7)], Z, .6, amp=.22)
                        else: k = self.cara(L, f([(u, y), (u + w, y), (u + w, y + h), (u + .01, y + h * .97)]), k, Z, .8, amp=.24); L.trazo([self.p(*v) for v in f([(u, y + h * .68), (u + w, y + h * .7)])], osc(k, .66), g * .6)
                        u += w + R.uniform(.02, .08)
                    self.tabla(L, f([(0, y), (1, y), (1, y - .06), (0, y - .06)]), Z, C['madera'][2], 1, .7); a, b = pt(1.35, y - .1); L.mancha(a, b, abs(pt(a0, 1)[0] - pt(a1, 1)[0]) * .5, e * .06, .35)
            for u0, w in ((.12, .16), (.34, .05)): L.pieza([self.p(*v) for v in f([(u0 + .3, 2.3), (u0 + .3 + w, 2.3), (u0 + w, .5), (u0, .5)])], '#FFFFFF', op=.13, amp=.02)
        # marco: jambas, dintel y alféizar, cada uno con su tono
        for v in (q(a0 - .1, a0 + .01, .42, 2.34), q(a1 - .01, a1 + .1, .42, 2.34)):
            if v[1][2] - v[0][2] > .01: self.tabla(L, [v[3], v[0], v[1], v[2]], Z, None, 2)
        self.tabla(L, q(a0 - .14, a1 + .14, 2.28, 2.42), Z, None, 3)
        if tipo != 4: self.tabla(L, q(a0 - .14, a1 + .14, .42, .54), Z, None, 3)

    # ---------- capa media ----------
    def pilar(self, s, i):
        L, z0 = self.medio, i * MOD; X = s * SEMI; r = .2
        if z0 - .02 < self.near + .25: return
        Z = z0; e = self.esc(Z); xi = X - s * r; y = 0.0; x, yy = self.p(X - s * .1, 0, Z); L_ = self.fondo; L_.mancha(x, yy, e * .3, e * .09, .5)
        while y < ALTO - .05:                      # bloques de alto desigual, cara frontal y canto
            h = min(ALTO - y, .42 * R.uniform(.82, 1.18)); h = ALTO - y if ALTO - y - h < .15 else h; k = C['muro'][R.integers(3)]; k = C['azulejo'][R.integers(4)] if y < .3 else k
            self.cara(L, [(xi, y, Z), (xi, y, min(FONDO, Z + .32)), (xi, y + h, min(FONDO, Z + .32)), (xi, y + h, Z)], hx(k) * .8, Z, .8, k=.66, amp=.2, var=1.4)
            w = self.cara(L, [(X, y, Z), (xi, y, Z), (xi, y + h, Z), (X, y + h, Z)], k, Z, 1, k=.62, amp=.2, var=1.4, doble=e > 170)
            if e > 130 and R.random() < .35: a, b = R.uniform(.2, .6), R.uniform(.2, .6); L.trazo([self.p(X - s * r * (a + d * .1), y + h * (b + d * .1 + R.uniform(-.05, .05)), Z) for d in range(4)], osc(w, .7), self.g(Z) * .45, suave=True, huecos=False)
            y += h
        for y0, y1, m in ((0, .16, .05), (2.72, 2.84, .04), (2.84, 2.98, .08)): self.tabla(L, [(X, y0, Z - .02), (xi - s * m, y0, Z - .02), (xi - s * m, y1, Z - .02), (X, y1, Z - .02)], Z, C['madera'][0], 2)
    def toldo(self, s, i, col):
        L, z0, X, c = self.medio, i * MOD, s * SEMI, self.z
        if z0 + .4 < self.near + .4: return
        xs = X - s * .45; a = .34
        x, y = self.p(X, 2.2, z0 + 1.3); self.fondo.mancha(x, y, abs(self.p(X, 1, z0 + .3)[0] - self.p(X, 1, z0 + 2.3)[0]) * .6, self.esc(z0 + 1.3) * .32, .4)
        k = 0
        while a < 2.3:
            b = a + .25 * R.uniform(.93, 1.07); k += 1; t = C['papel'] if k % 2 else col; d = R.uniform(-.025, .025); self.cara(L, [(X, 2.5, z0 + a), (X, 2.5, z0 + b), (xs, 2.2, z0 + b), (xs, 2.05 + d, z0 + (a + b) / 2 + .04), (xs, 2.05 + d, z0 + (a + b) / 2 - .04), (xs, 2.2, z0 + a)], t, z0 + a, .85, amp=.22, var=1.3); a = b
        L.trazo([self.p(xs, 2.2, z0 + .34), self.p(xs, 2.2, z0 + a)], osc(col, .6), self.g(z0 + 1) * .7)
    def perchero(self, X, Z, n=6, L=None, tam=1.0):
        L = L or self.medio; e = self.esc(Z) * tam
        if Z - self.k['z'] < 1.0: return
        x, y = self.p(X, 0, Z); g = self.g(Z); q = lambda u, v: (x + u * e, y - v * e); self.fondo.mancha(x, y, e * .62, e * .13, .55)
        def tubo(a, b, w=.045):
            a, b = np.array(a, float), np.array(b, float); d = b - a; m = np.array([-d[1], d[0]]) / np.hypot(*d) * w / 2; P = [q(*(a + m)), q(*(b + m)), q(*(b - m)), q(*(a - m))]; k = L.pieza(P, C['metal'], amp=.2); L.trazo(P, osc(k, .55), g * .75, cierra=True); L.trazo([q(*(a + m * .2)), q(*(b + m * .2))], np.clip(k * 1.35, 0, 1), g * .4)
        for s in (-1, 1): tubo((s * .42, 0.02), (s * .42 + R.uniform(-.01, .01), 1.46)); tubo((s * .42 - .15, .02), (s * .42 + .15, .02), .05)
        u = -.34
        for j in range(n):
            w = R.uniform(.1, .15); l = R.uniform(.62, 1.0); f = R.uniform(-.03, .03); t = C['tela'][R.integers(7)]; V = [(u, 1.36), (u + w * .8, 1.37), (u + w * 1.15 + f, 1.36 - l), (u + w * .5 + f, 1.33 - l), (u - w * .25 + f, 1.36 - l * .98)]; L.trazo([q(u + w * .4, 1.36), q(u + w * .4, 1.43), q(u + w * .5, 1.47)], osc(C['metal'], .5), g * .7, huecos=False)
            k = L.pieza([q(*v) for v in V], t, amp=.28, ang=90); L.pieza([q(*v) for v in [(u + w * .55, 1.36), V[1], V[2], (u + w * .75 + f, 1.35 - l)]], k * np.array([.72, .66, .76], np.float32), amp=.15, op=.8, ang=90, charco=.05); L.trazo([q(*v) for v in V], osc(k, .56), g * .9, cierra=True)
            for r in (.2, .45): L.trazo([q(u + w * r, 1.28), q(u + w * r * .8 + f, 1.36 - l * R.uniform(.6, .95))], osc(k, .7), g * .5, huecos=False)
            u += .68 / n * R.uniform(.88, 1.12)
        tubo((-.45, 1.45), (.45, 1.45 + R.uniform(-.012, .012)))
    def planta(self, X, Z, L=None, tam=1.0, hojas=15):
        L = L or self.medio; x, y = self.p(X, 0, Z); e = self.esc(Z) * tam; g = self.g(Z); q = lambda u, v: (x + u * e, y - v * e); self.fondo.mancha(x, y, e * .38, e * .1, .55)
        for j in range(hojas):
            t = R.uniform(-1.25, 1.25); l = R.uniform(.45, .95); b = np.array([R.uniform(-.06, .06), .42]); f = b + l * np.array([np.sin(t) * .8, np.cos(t)]) ; m = (b + f) / 2 + [0, .12]; d = f - b; nn = np.array([-d[1], d[0]]) / np.hypot(*d) * R.uniform(.05, .085); P = [b, b * .5 + m * .5 + nn * .8, m + nn, f * .6 + m * .4 + nn * .6, f, f * .6 + m * .4 - nn * .5, m - nn, b * .5 + m * .5 - nn * .7]
            k = L.pieza([q(*v) for v in P], C['hoja'][R.integers(3)], amp=.3, var=1.8, ang=90); L.trazo([q(*v) for v in P], osc(k, .55), g * .7, cierra=True, pasa=0); L.trazo([q(*b), q(*m), q(*f)], osc(k, .7), g * .5, suave=True, huecos=False)
        P = [(-.2, .44), (.2, .44), (.15, 0), (-.15, 0)]; k = L.pieza([q(*v) for v in P], C['barro'], amp=.26); L.pieza([q(.05, .44), q(.2, .44), q(.15, 0), q(.06, 0)], k * np.array([.7, .64, .74], np.float32), op=.8); L.trazo([q(*v) for v in P], osc(k, .55), g, cierra=True); k = L.pieza([q(-.23, .5), q(.23, .5), q(.22, .4), q(-.22, .4)], C['barro'], amp=.2); L.trazo([q(-.23, .5), q(.23, .5), q(.22, .4), q(-.22, .4)], osc(k, .55), g, cierra=True)
    def cajas(self, X, Z):
        L = self.medio; x, y = self.p(X, 0, Z); e = self.esc(Z); g = self.g(Z); self.fondo.mancha(x, y, e * .5, e * .12, .55)
        for u, v, w, h, t in ((-.3, 0, .5, .4, -.02), (.16, 0, .34, .3, .03), (-.2, .4, .38, .3, .05)):
            P = [(x + (u) * e, y - v * e), (x + (u + w) * e, y - (v + t * .3) * e), (x + (u + w) * e, y - (v + h + t * .3) * e), (x + u * e, y - (v + h) * e)]; k = L.pieza(P, '#C49A6E', amp=.24); L.trazo(P, osc(k, .55), g, cierra=True); a = np.array(P); L.trazo([(a[0] + a[1]) / 2, (a[2] + a[3]) / 2], osc(k, .78), g * 2.4, op=.6); L.trazo([a[3] * .7 + a[0] * .3, a[2] * .7 + a[1] * .3], osc(k, .7), g * .5)

    def pinta(self, prox):
        self.salida(); self.techo(); self.suelo(); IZ, DE = [1, 0, 2, 4, 1, 3, 2, 0, 1], [2, 4, 1, 3, 0, 2, 1, 4, 0]; n0 = int(np.floor(self.k['z'] / MOD))
        for i in range(int(FONDO / MOD), n0 - 1, -1):
            for s, T_ in ((-1, IZ), (1, DE)): self.modulo(s, i, T_[(i + 2) % 9])
        cosas = sorted([(13.6, 'p', -1.3), (11.4, 'p', 1.34), (9.9, 'm', -1.45), (8.0, 'p', -1.36), (7.2, 'c', 1.45), (5.8, 'p', 1.38), (4.6, 'm', -1.55), (3.3, 'p', -1.42), (2.5, 'm', 1.55)], reverse=True); j = 0
        for i in range(int(FONDO / MOD), n0 - 1, -1):
            for s, T_, col in ((-1, IZ, '#9A6A60'), (1, DE, '#7C8C84')):
                if T_[(i + 2) % 9] in (1, 2): self.toldo(s, i, col)
                self.pilar(s, i)
            while j < len(cosas) and cosas[j][0] >= i * MOD:
                Z, t, X = cosas[j]; j += 1
                if Z - self.k['z'] > 1.6: {'p': self.perchero, 'm': self.planta, 'c': self.cajas}[t](X, Z)
        for t, X, Z, k in prox: self.planta(X, Z, L=self.cerca, tam=k, hojas=30) if t == 'm' else self.perchero(X, Z, L=self.cerca, tam=k)

# ---------- luz: se calcula sobre el pasillo real (rayo -> punto del mundo) y se recorta en tonos con borde de pincel ----------
def mundo(k):
    Y, X = np.mgrid[:H, :W].astype(np.float32); dx, dy = (X - 540) / k['f'], -(Y - k['vy']) / k['f']; e = 1e-6
    ts = np.stack([(np.where(dx > 0, SEMI, -SEMI)) / np.where(np.abs(dx) < e, e, dx), (np.where(dy > 0, ALTO, 0) - k['h']) / np.where(np.abs(dy) < e, e, dy), np.full_like(dx, FONDO - k['z'])]); ts[ts <= 0] = 1e9; q = ts.argmin(0); t = ts.min(0)
    return dx * t, k['h'] + dy * t, k['z'] + t, np.where(q == 0, np.where(dx > 0, 1, -1), np.where(q == 1, np.where(dy > 0, 3, 2), 0))   # x, y, z, cara (−1 izq, 1 der, 2 suelo, 3 techo, 0 fondo)
def pincel(sem, a=1.0): r = np.random.default_rng(sem); o = r.integers(0, T - 2 * H - 100, 2); n = lambda F, d: F[o[0] + d:o[0] + d + H * 2:2, o[1]:o[1] + W * 2:2] - .5; return n(MANCHA, 0) * .6 * a + n(MEDIA, 100) * .5 * a, n(FIBRA[1], 50) * a
corte = lambda v, b=.02: np.clip(v / b + .5, 0, 1)
def vineta(): Y, X = np.mgrid[:H, :W].astype(np.float32); r = np.hypot((X - 540) / 540, (Y - 900) / 960) / 1.41; return (1 - .17 * np.clip(r - .35, 0, 1) / .65)[..., None]
def luz_noche(k, zL, nombre, fuerza=1.0, radio=1.0, zS=None):   # zL lámpara encendida · zS centro del charco en el suelo
    zS = zS or zL; x, y, z, c = mundo(k); zq = zS + (zL - zS) * np.clip(y / ALTO, 0, 1); n, f = pincel(int(zL * 10) + 3); esc = k['f'] / np.maximum(.35, z - k['z']); mv = np.clip(40 / esc, .02, .35)   # ondulación del borde ≈ constante en pantalla
    ap = .55 + (ALTO - y) * .3; r = np.hypot(x / (ap * 1.25), (z - zq) / (ap * 1.55)) / radio + n * .17 + f * .04
    amb = np.array([.27, .285, .39], np.float32); I = np.empty((H, W, 3), np.float32); I[:] = amb; I *= (1 + .45 * n[..., None] + .14 * f[..., None])
    for lim, col in ((3.3, (.33, .315, .39)), (2.05, (.50, .43, .43)), (1.28, (.80, .66, .52)), (.82, (1.0, .87, .66))):
        m = corte(lim - r, .05 * lim)[..., None] * np.where(c == 3, .55, 1)[..., None]; I = I * (1 - m) + np.array(col, np.float32) * fuerza * (1 + .10 * n[..., None] + .10 * f[..., None]) * m
    lam = corte(np.minimum(.5 - np.abs(x), .42 - np.abs(z - zL)), .02) * (c == 3); I = I * (1 - lam[..., None]) + lam[..., None]
    g = np.exp(-((z - FONDO) / .8) ** 2) * .1 * (np.hypot(x, y - 2.65) < .9); I += g[..., None] * np.array([.4, 1, .7]); I = np.clip(I * vineta(), 0, 1); guarda(Image.fromarray((I * 255).astype(np.uint8)).quantize(256, dither=0), nombre)
    # haz en el aire: dos conos de borde irregular
    P = lambda X, Y, Z: (540 + k['f'] * X / max(.35, Z - k['z']), k['vy'] + k['f'] * (k['h'] - Y) / max(.35, Z - k['z'])); A = np.zeros((H, W), np.float32)
    for m, o in ((1, .5), (.62, .5)):
        q = np.array([P(-.46 * m, ALTO, zL), P(.46 * m, ALTO, zL), P(1.05 * m, 0, zS), P(-1.05 * m, 0, zS)]); b = np.zeros((H, W), np.uint8); cv2.fillPoly(b, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); A += b / 255. * o
    haz(A, nombre, sem=int(zL * 7), vert=(P(0, ALTO, zL)[1], P(0, 0, zS)[1]))
def haz(A, nombre, sem, vert, fin=.35):
    n, f = pincel(sem); Y, X = np.mgrid[:H, :W].astype(np.float32); A = cv2.remap(A, X + n * 34 + f * 14, Y + n * 20, cv2.INTER_LINEAR); t = np.clip((Y - vert[0]) / max(1, vert[1] - vert[0]), 0, 1); A = A * (1 - (1 - fin) * t) * (.82 + .5 * n + .5 * f)
    guarda(Image.fromarray((np.clip(cv2.GaussianBlur(A, (0, 0), 1.3), 0, 1) * 255).astype(np.uint8)).resize((W // 2, H // 2), Image.LANCZOS), nombre.replace('luz', 'haz'))
def luz_dia(k, nombre):
    x, y, z, c = mundo(k); n, f = pincel(41); esc = k['f'] / np.maximum(.35, z - k['z']); mv = np.clip(26 / esc, .015, .25); u = x + n * mv * 2.2; I = np.empty((H, W, 3), np.float32); I[:] = np.array([.80, .765, .81], np.float32)
    I[c == 2] = [.70, .655, .69]; I[c == 3] = [.70, .68, .76]; I[c == -1] = [.84, .79, .80]; I *= (1 + .17 * n + .05 * f)[..., None]
    # luz de los escaparates de la izquierda: cae en diagonal hacia la derecha y hacia el fondo
    dy, dz = .74, .30; t = (u + SEMI); yy = y + t * dy + n * mv; zz = z - t * dz + n * mv; a = np.mod(zz, MOD); mod = np.floor(zz / MOD)
    v = np.minimum(np.minimum(a - .55, 2.16 - a), np.minimum(yy - .62, 2.28 - yy)); v = np.minimum(v, np.maximum(np.abs(a - 1.35) - .035, 0) + np.where(np.abs(a - 1.35) < .035, -.02, 0)); v = np.minimum(v, np.abs(yy - 1.55) - .035)
    enc = np.isin(mod, [0, 1, 3, 4, 6]); m = corte(v, mv * .35 + .01) * enc * (c != -1) * (c != 3); m = (m * np.clip(1.12 - .02 * z, .5, 1))[..., None]; I = I * (1 - m) + np.array([1.0, .955, .87], np.float32) * (1 + .07 * n + .05 * f)[..., None] * m
    lam = (np.abs(x) < .5) & (np.abs(np.mod(z, MOD) - 1.285) < .42) & (c == 3); I[lam] = 1; r = np.hypot(x / .95, (np.mod(z, MOD) - 1.285) / .85) + n * .3; m = (corte(1 - r, .06) * (c == 3) * .55)[..., None]; I = np.where(lam[..., None], I, I * (1 - m) + np.array([.96, .92, .84]) * m)
    I = np.clip(I * vineta(), 0, 1); guarda(Image.fromarray((I * 255).astype(np.uint8)).quantize(256, dither=0), nombre)
    P = lambda X, Y, Z: (540 + k['f'] * X / max(.35, Z - k['z']), k['vy'] + k['f'] * (k['h'] - Y) / max(.35, Z - k['z'])); A = np.zeros((H, W), np.float32)
    for i in (0, 1, 3):
        for a0, a1 in ((.55, 1.3), (1.4, 2.16)):
            for y0, y1 in ((.95, 1.5), (1.6, 2.28)):
                za, zb = i * MOD + a0, i * MOD + a1; L1, L0 = y1 / dy, y0 / dy; q = np.array([P(-SEMI, y1, za), P(-SEMI, y1, zb), P(-SEMI + L1, 0, zb + L1 * dz), P(-SEMI + L0, 0, za + L0 * dz), P(-SEMI, y0, za)]); b = np.zeros((H, W), np.uint8); cv2.fillPoly(b, [np.round(cv2.convexHull(q.astype(np.float32))[:, 0] * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); A = np.maximum(A, b / 255. * (.75 - .1 * i))
    haz(A, nombre, 77, (500, 1500), .45)

def agua():   # aguada suelta en gris: piel, ojo, cinta y personajes
    n = np.clip(.5 * MANCHA + .2 * MEDIA + .3 * FIBRA[1] - .06 * SECO, 0, 1)[:H * 2:2, :W * 2:2]; guarda(Image.fromarray((np.clip(.80 + .2 * n / n.max() * 1.15, 0, 1) * 255).astype(np.uint8)), 'aguada')
    r = np.random.default_rng(3); t = np.clip(.6 * ruido(1.3, s=60) + .4 * ruido(9, 2.2, s=61, ang=45), 0, 1)[:512, :1024]; guarda(Image.fromarray((np.clip((t - .27) / .12, .15, 1) * 255).astype(np.uint8)), 'tiza')

PROX = {'g1': [], 'g2': [('p', -.98, -.55, 1.0), ('m', 1.22, -.55, 1.3)], 'g3': []}
if __name__ == '__main__':
    os.makedirs(SAL, exist_ok=True); campos(); pide = sys.argv[1:] or ['g1', 'g2', 'g3', 'agua']
    if 'agua' in pide: agua()
    for n in ('g1', 'g2', 'g3'):
        if n not in pide and 'luz' not in pide: continue
        k = CAM[n]
        if n in pide:
            R = np.random.default_rng(100 + int(n[1])); P = Pasillo(k); P.pinta(PROX[n]); P.fondo.guarda(n + '_fondo'); P.medio.guarda(n + '_medio')
            if PROX[n]: P.cerca.guarda(n + '_cerca', blur=5)
        if n == 'g1': luz_noche(k, 3.685, 'g1_luz_noche'); luz_dia(k, 'g1_luz_dia')
        if n == 'g2': luz_noche(k, 10.885, 'g2_luz', radio=1.15, zS=10)
        if n == 'g3': luz_noche(k, 10.885, 'g3_luz10', radio=1.1, zS=10); luz_noche(k, 6.085, 'g3_luz5', zS=5)
