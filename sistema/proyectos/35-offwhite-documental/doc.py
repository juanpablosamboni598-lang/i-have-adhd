"""Plantillas del estilo documental (formato A) para el motor de capas: subtítulo acumulado, planos, B/N selectivo, etc."""
import json, os, sys
import numpy as np
from PIL import Image, ImageFont, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
MOTOR = os.environ.get('MOTOR', '/home/user/tiktok-marcas/engine/motor'); sys.path.insert(0, MOTOR)
import capas as CP
FU, CL, TMP = (os.path.join(HERE, d) for d in ('fuente', 'clips', 'tmp')); os.makedirs(TMP, exist_ok=True)
CX = 0.46; W, H = 1080, 1920; ANCHO = 760
BL, TINTA, AZUL = [255, 255, 255], [17, 17, 17], [47, 133, 255]
SOMBRA = {'blur': 18, 'opacidad': 0.8, 'dy': 3}


def L(tipo, t0, t1, **k): return {'tipo': tipo, 't0': round(t0, 4), 't1': round(t1, 4), **k}


def rec(n, x=0.5, y=0.5, h=1.0, asp=9 / 16, ext='jpg', sub=None):
    """Recorte de encuadre: centro (x, y) y alto h en fracción de la foto. Devuelve la ruta."""
    src = f'{FU}/{n}.{ext}'; out = f'{TMP}/{n}_{x:.2f}_{y:.2f}_{h:.2f}_{asp:.2f}.{ext}'
    if not os.path.exists(out):
        im = Image.open(src); im = im.convert('RGBA' if ext == 'png' else 'RGB'); iw, ih = im.size
        ch = h * ih; cw = ch * asp
        if cw > iw: cw = iw; ch = cw / asp
        x0 = min(max(x * iw - cw / 2, 0), iw - cw); y0 = min(max(y * ih - ch / 2, 0), ih - ch)
        im = im.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch)))
        if im.size[1] < 1920: im = im.resize((round(1920 * asp), 1920), Image.LANCZOS)
        elif im.size[1] > 2300: im = im.resize((round(2300 * asp), 2300), Image.LANCZOS)
        im.save(out, **({'quality': 93} if ext == 'jpg' else {}))
    return out


def recorte(n):
    """Persona recortada con rembg (una vez) → fuente/<n>_c.png, mismo tamaño que la foto."""
    out = f'{FU}/{n}_c.png'
    if not os.path.exists(out):
        from rembg import remove, new_session          # ISNet: licencia Apache (BRIA, el de fábrica, no es comercial)
        remove(Image.open(f'{FU}/{n}.jpg').convert('RGB'), session=new_session('isnet-general-use')).save(out)
    return f'{n}_c'


MOV = {'in': (1.0, 1.06), 'out': (1.07, 1.0), 'in+': (1.0, 1.12)}
def mov(m, d):
    if m in ('izq', 'der'):
        a, b = (0.512, 0.488) if m == 'izq' else (0.488, 0.512); return {'escala': 1.05, 'x': [[0, a, 'lin'], [d, b]]}
    a, b = MOV[m]; return {'escala': [[0, a, 'lin'], [d, b]]}


class Montaje:
    def __init__(s): s.planos = []; s.txt = []; s.fx = []
    def plano(s, t0, t1, capas, fondo=(0, 0, 0), fx=(), claro=False):
        for c in capas:
            c['t0'] = round(t0 + c.pop('d0', 0), 4); c['t1'] = round(t1 + 0.05, 4)   # dentro del grupo el tiempo es absoluto
        s.planos.append(dict(t0=t0, t1=t1, capas=capas, fondo=list(fondo), fx=list(fx), claro=claro))
        for f in fx: s.fx.append((f['tipo'], t0 + f.get('t', 0)))
    def subt(s, palabras, t1, y=0.50, oscuro=False, tam=54, x=CX, z=500, sombra=None):
        """palabras: [(texto, t, estilo)]; estilo '' | 'i' serif | 'a' azul | 'g' grande. Se suman y la línea se recentra."""
        P = []
        for w, t, e in palabras:
            fu, ta = ('serif', 58) if e == 'i' else ('black' if 'g' in e else 'bold', 120 if 'g' in e else tam)
            f = ImageFont.truetype(CP.FUENTES[fu], ta); P.append([w, t, fu, ta, f.getlength(w), f.getbbox(w, anchor='ls'), e])
        esp = 0.26 * max(p[3] for p in P)
        tot = sum(p[4] for p in P) + esp * (len(P) - 1)
        if tot > ANCHO:
            assert len(P) == 1 or 'g' in P[0][6], f'línea larga {tot:.0f}: {[p[0] for p in P]}'
            if len(P) == 1: k = ANCHO / tot; return s.subt([(palabras[0][0], palabras[0][1], palabras[0][2])], t1, y, oscuro, tam, x, z, sombra) if False else s._grande(P[0], k, t1, y, oscuro, x, z)
        for i, p in enumerate(P):
            ks = []
            for j in range(i, len(P)):
                wj = sum(q[4] for q in P[:j + 1]) + esp * j; izq = x * W - wj / 2 + sum(q[4] for q in P[:i]) + esp * i
                ks.append([round(P[j][1] - p[1], 4), (izq + (p[5][0] + p[5][2]) / 2) / W, 'hold'])
            s._pal(p, ks if len(ks) > 1 else ks[0][1], (y * H + 0.36 * max(q[3] for q in P) + (p[5][1] + p[5][3]) / 2) / H, t1, oscuro, z)
    def _grande(s, p, k, t1, y, oscuro, x, z):
        ta = int(p[3] * k); f = ImageFont.truetype(CP.FUENTES[p[2]], ta); bb = f.getbbox(p[0], anchor='ls')
        s._pal([p[0], p[1], p[2], ta, 0, bb, p[6]], x, (y * H + 0.36 * ta + (bb[1] + bb[3]) / 2) / H, t1, oscuro, z)
    def _pal(s, p, xk, y, t1, oscuro, z):
        g = 'g' in p[6]; col = AZUL if 'a' in p[6] else TINTA if oscuro else BL; d = t1 - p[1]
        fx = [{'tipo': 'barrido', 't': 0, 'n': 5 if g else 3, 'px': 190 if g else 40, 'margen': True}]
        if g and d > 0.5: fx.append({'tipo': 'barrido', 't': d - 0.1, 'n': 3, 'px': 190, 'sale': True, 'margen': True})
        c = L('texto', p[1], t1, texto=p[0], fuente=p[2], tam=p[3], rgb=col, x=xk, y=y, z=z, opacidad=[[0, 0.35, 'lin'], [0.07, 1]], fx=fx)
        if not oscuro: c['sombra'] = SOMBRA
        s.txt.append(c)
    def json(s, dur, audio, usuario='@juavxf'):
        C = [L('grupo', p['t0'], p['t1'], z=n, capas=p['capas'], fondo=p['fondo'], r_max=1.0, fx=p['fx']) for n, p in enumerate(s.planos)]
        tr = []
        for p in s.planos:                                       # la firma cambia de color según el fondo
            if tr and tr[-1][2] == p['claro']: tr[-1][1] = p['t1']
            else: tr.append([p['t0'], p['t1'], p['claro']])
        C += [L('texto', a, b, texto=usuario, fuente='medium', tam=26, rgb=TINTA if cl else BL, x=CX, y=0.128, z=600, opacidad=0.55) for a, b, cl in tr]
        return {'ancho': W, 'alto': H, 'fps': 30, 'dur': dur, 'fondo': [0, 0, 0], 'capas': C + s.txt, 'audio': audio}


# ---------- capas de plano (el tiempo se lo pone Montaje.plano; d0 = retraso) ----------
def foto(n, d, m='in', x=0.5, y=0.5, h=1.0, **k): return L('imagen', 0, 1, src=rec(n, x, y, h), ajuste='cubrir', **{**mov(m, d), **k})
def video(n, d, m='in', desde=0.0, **k): return L('video', 0, 1, src=f'{CL}/{n}.mp4', ajuste='cubrir', desde=desde, **{**mov(m, d), **k})
def color(rgb, **k): return L('color', 0, 1, rgb=list(rgb), **k)
def texto(s, tam, x=CX, y=0.5, rgb=BL, fuente='bold', **k): return L('texto', 0, 1, texto=s, tam=tam, x=x, y=y, rgb=list(rgb), fuente=fuente, **k)
def tarjeta(n, d, x=CX, yc=0.5, ancho=0.56, alto=0.42, fx_=0.5, fy=0.5, h=1.0, d0=0.0, entra=True, **k):
    asp = ancho * W / (alto * H)
    e = [[0, 0.85, 'out'], [0.25, 1.0, 'lin'], [max(d, 0.3), 1.04]] if entra else [[0, 1.0, 'lin'], [max(d, 0.1), 1.05]]
    return L('imagen', 0, 1, src=rec(n, fx_, fy, h, asp=asp), ancho=ancho, alto=alto, borde=5, x=x, y=yc, d0=d0, escala=e,
             sombra={'blur': 26, 'opacidad': 0.45, 'dy': 14}, **k)
def bn_selectivo(n, d, m='in', x=0.5, y=0.5, h=1.0, medio=None, brillo=0.8):
    """Foto en B/N con la persona a color encima; `medio` = capas entre fondo y persona (texto detrás)."""
    p = recorte(n)
    return [foto(n, d, m, x, y, h, bn=True, brillo=brillo, contraste=1.1), *(medio or []),
            L('imagen', 0, 1, src=rec(p, x, y, h, ext='png'), ajuste='cubrir', **mov(m, d))]
def gris(archivo='gris.png'):
    """Fondo gris claro con viñeta (#E7E4E8 → #CAC7CB)."""
    out = f'{TMP}/{archivo}'
    if not os.path.exists(out):
        yy, xx = np.mgrid[0:1920, 0:1080]; r = np.clip(np.hypot((xx - 540) / 760, (yy - 960) / 1200), 0, 1)[..., None] ** 1.6
        a = np.array([231, 228, 232]) * (1 - r) + np.array([202, 199, 203]) * r
        Image.fromarray((a + np.random.default_rng(1).uniform(0, 1, a.shape)).astype(np.uint8)).save(out)
    return out
def fondo_gris(d): return L('imagen', 0, 1, src=gris(), ajuste='cubrir', escala=[[0, 1.0, 'lin'], [d, 1.05]])
def letras(txt, tam, d0, paso, x, y, rgb, fuente='black', **k):
    """Letra a letra: una capa por letra, línea fija."""
    f = ImageFont.truetype(CP.FUENTES[fuente], tam); x0 = x * W - f.getlength(txt) / 2; out = []
    for i, ch in enumerate(txt):
        if ch == ' ': continue
        bb = f.getbbox(ch, anchor='ls'); px = x0 + f.getlength(txt[:i])
        out.append(texto(ch, tam, x=(px + (bb[0] + bb[2]) / 2) / W, y=(y * H + 0.36 * tam + (bb[1] + bb[3]) / 2) / H, rgb=rgb, fuente=fuente, d0=d0 + i * paso, **k))
    return out
def marcador(x0, y, ancho, alto, d0, dur=0.5):
    """Rotulador amarillo que se pinta de izquierda a derecha (x0 e y en fracción; ancho y alto en px)."""
    return color([253, 245, 77], w=ancho / W, h=alto / H, x=x0, y=y, ancla=[0, 0.5], ex=[[0, 0.001, 'ease'], [dur, 1.0]], d0=d0)
