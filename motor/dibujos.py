"""Dibujos planos (caras y ropa) que se pegan sobre los bloques. PIL a 4x y se reduce."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__)); F = AQUI + '/fuentes/Montserrat.ttf'
S = 3
def letra(t, peso=900):
    f = ImageFont.truetype(F, t); f.set_variation_by_axes([peso]); return f
class Lienzo:
    def __init__(s, w, h): s.w, s.h = w, h; s.im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); s.d = ImageDraw.Draw(s.im)
    def p(s, *a): return [v * S for v in a]
    def linea(s, pts, c, g):
        P = [(x * S, y * S) for x, y in pts]; s.d.line(P, fill=c, width=int(g * S), joint='curve')
        for x, y in (P[0], P[-1]): r = g * S / 2; s.d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    def curva(s, a, b, c, col, g, n=24): s.linea([((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0], (1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in [i/n for i in range(n+1)]], col, g)
    def elipse(s, cx, cy, rx, ry, c): s.d.ellipse(s.p(cx-rx, cy-ry, cx+rx, cy+ry), fill=c)
    def poli(s, pts, c): s.d.polygon([(x*S, y*S) for x, y in pts], fill=c)
    def texto(s, t, cx, cy, tam, c, borde=0, cb=None): s.d.text((cx*S, cy*S), t, font=letra(int(tam*S)), fill=c, anchor='mm', stroke_width=int(borde*S), stroke_fill=cb)
    def guiones(s, pts, c, g, largo=14, hueco=9):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = ((x1-x0)**2+(y1-y0)**2)**.5; n = max(1, int(L/(largo+hueco)))
            for i in range(n): a = i/n; b = a+largo/(largo+hueco)/n; s.linea([(x0+(x1-x0)*a, y0+(y1-y0)*a), (x0+(x1-x0)*b, y0+(y1-y0)*b)], c, g)
    def suave(s, cx, cy, rx, ry, c, r):
        t = Image.new('RGBA', s.im.size, c[:3] + (0,)); ImageDraw.Draw(t).ellipse(s.p(cx-rx, cy-ry, cx+rx, cy+ry), fill=c); s.im = Image.alpha_composite(s.im, t.filter(ImageFilter.GaussianBlur(r*S))); s.d = ImageDraw.Draw(s.im)
    def guarda(s, ruta): s.im.resize((s.w, s.h), Image.LANCZOS).save(ruta); return ruta

NEG = (30, 24, 34, 255)
def cara_xeno(ruta, ojos='normal', boca='sonrisa', cejas='normal', mira=(0, 0), rubor=True, extra=None):
    """Cara de Xeno, 1024x820. Ojos ámbar, rubor y la rayita blanca de la ceja: rasgos fijos."""
    L = Lienzo(1024, 820); ox = 205; cx = 512; ey = 330
    if rubor:
        for q in (-1, 1): L.suave(cx + q * 330, ey + 165, 88, 52, (255, 128, 138, 175), 18)
    for q in (-1, 1):
        x = cx + q * ox
        if ojos in ('normal', 'grande', 'medio', 'chico'):
            rx, ry = dict(normal=(84, 112), grande=(104, 136), medio=(84, 112), chico=(84, 112))[ojos]
            L.elipse(x, ey, rx, ry, NEG); L.elipse(x, ey + 3, rx - 13, ry - 13, (255, 255, 255, 255))
            mx, my = mira[0] * 24, mira[1] * 34; k = dict(normal=1, grande=.80, medio=1, chico=.5)[ojos]; X, Y = x + mx, ey + 8 + my
            L.elipse(X, Y, 58*k, 76*k, (168, 88, 10, 255)); L.elipse(X, Y + 7*k, 51*k, 66*k, (244, 158, 26, 255)); L.elipse(X, Y + 26*k, 36*k, 40*k, (255, 198, 74, 255))
            L.elipse(X, Y, 29*k, 40*k, NEG); L.elipse(X - 19*k, Y - 30*k, 18*k, 21*k, (255, 255, 255, 255)); L.elipse(X + 17*k, Y + 28*k, 8*k, 9*k, (255, 255, 255, 235))
            if ojos == 'medio':
                L.poli([(x - rx - 14, ey - ry - 14), (x + rx + 14, ey - ry - 14), (x + rx + 14, ey - 22), (x - rx - 14, ey - 22)], (0, 0, 0, 0)); L.linea([(x - rx - 4, ey - 22), (x + rx + 4, ey - 22)], NEG, 15)
        elif ojos == 'feliz': L.curva((x - 82, ey + 34), (x, ey - 96), (x + 82, ey + 34), NEG, 21)
        elif ojos == 'cerrado': L.curva((x - 80, ey), (x, ey + 56), (x + 80, ey), NEG, 19)
        elif ojos == 'apretado': L.linea([(x - q*-60, ey - 52), (x - q*62, ey), (x - q*-60, ey + 52)], NEG, 20)
    # cejas: (altura, inclinación) ; la rayita blanca corta la de la derecha
    al, inc = dict(normal=(0, 0), arriba=(-34, 0), triste=(-6, -26), bravo=(20, 30), duda=(0, 0))[cejas]
    for q in (-1, 1):
        x = cx + q * ox; y = ey - 178 + al - (34 if cejas == 'duda' and q == 1 else 0); a = (x - 70, y + (inc if q > 0 else -inc) * 1.0 + 10); b = (x, y - 22); c = (x + 70, y + (-inc if q > 0 else inc) + 10)
        L.curva(a, b, c, (38, 30, 46, 255), 30)
        if q == 1: L.linea([(x + 22, y - 34), (x + 38, y + 30)], (0, 0, 0, 0), 15)
    L.curva((cx - 20, ey + 128), (cx, ey + 146), (cx + 20, ey + 128), (206, 140, 122, 255), 11)
    my = ey + 268; R = (124, 26, 44, 255); T = (250, 112, 124, 255); B = (255, 255, 255, 255)
    def abierta(w, h, dientes=True):
        pts = [(cx - w, my - h*.45)] + [(cx + w * (2*i/20-1), my - h*.45 + h * (1-(2*i/20-1)**2)**.6) for i in range(21)] + [(cx + w, my - h*.45)]
        g = Image.new('L', L.im.size, 0); gd = ImageDraw.Draw(g); P = [(x*S, y*S) for x, y in pts]; gd.polygon(P, fill=255)
        c = Lienzo(L.w, L.h); c.d.rectangle([0, 0, L.w*S, L.h*S], fill=R); c.elipse(cx, my + h*.62, w*.66, h*.42, T)
        if dientes: c.d.rectangle(c.p(cx - w, my - h*.45, cx + w, my - h*.45 + h*.24), fill=B)
        L.im.paste(c.im, (0, 0), g); L.d = ImageDraw.Draw(L.im); L.linea(pts + [pts[1]], NEG, 13)
    if boca == 'sonrisa': L.curva((cx - 78, my - 18), (cx, my + 56), (cx + 78, my - 18), NEG, 17)
    elif boca == 'lado': L.curva((cx - 50, my + 12), (cx + 30, my + 34), (cx + 84, my - 26), NEG, 17)
    elif boca == 'seria': L.linea([(cx - 56, my), (cx + 56, my)], NEG, 17)
    elif boca == 'triste': L.curva((cx - 68, my + 26), (cx, my - 46), (cx + 68, my + 26), NEG, 17)
    elif boca == 'risa': abierta(122, 128)
    elif boca == 'a': abierta(88, 100)
    elif boca == 'e': abierta(98, 58)
    elif boca == 'o': L.elipse(cx, my + 8, 47, 62, NEG); L.elipse(cx, my + 8, 35, 50, R); L.elipse(cx, my + 34, 24, 20, T)
    elif boca == 'm': L.linea([(cx - 42, my), (cx + 42, my)], NEG, 17)
    elif boca == 'grito': L.elipse(cx, my + 10, 96, 96, NEG); L.elipse(cx, my + 10, 83, 83, R); L.elipse(cx, my + 62, 54, 30, T)
    elif boca == 'ondas': L.linea([(cx - 90 + 30*i, my + (16 if i % 2 else -16)) for i in range(7)], NEG, 16)
    if extra == 'sudor': L.elipse(cx + 400, ey - 60, 26, 34, (120, 200, 255, 255)); L.poli([(cx + 376, ey - 74), (cx + 424, ey - 74), (cx + 400, ey - 130)], (120, 200, 255, 255)); L.elipse(cx + 391, ey - 52, 7, 11, B)
    if extra == 'lagrima':
        for q in (-1, 1): L.elipse(cx + q*ox + q*50, ey + 150, 22, 32, (110, 196, 255, 255)); L.poli([(cx + q*ox + q*50 - 20, ey + 140), (cx + q*ox + q*50 + 20, ey + 140), (cx + q*ox + q*50, ey + 84)], (110, 196, 255, 255))
    return L.guarda(ruta)

def buzo_frente(ruta):
    L = Lienzo(1100, 960); O = (8, 58, 30, 255); C = (176, 244, 196, 255)
    L.texto('?', 550, 395, 330, (9, 84, 42, 255), 13, (122, 230, 152, 255))
    B = [(300, 660), (800, 660), (905, 868), (195, 868)]; L.poli(B, (24, 138, 66, 255)); L.linea(B + [B[0]], O, 9)
    L.guiones([(312, 688), (788, 688)], C, 6); L.guiones([(322, 700), (243, 846)], C, 6); L.guiones([(778, 700), (857, 846)], C, 6)
    L.linea([(20, 895), (1080, 895)], O, 9)
    for i in range(36): x = 32 + i * 29.6; L.linea([(x, 908), (x, 954)], (12, 92, 44, 255), 7)
    for q in (-1, 1): # pliegues
        X = lambda v: 550 + q * v
        L.curva((X(520), 120), (X(430), 170), (X(395), 265), O, 7); L.curva((X(525), 330), (X(470), 350), (X(430), 400), O, 6); L.curva((X(520), 780), (X(470), 770), (X(425), 730), O, 6)
    return L.guarda(ruta)
def signo_gorra(ruta): L = Lienzo(500, 560); L.texto('?', 250, 280, 470, (255, 202, 38, 255), 26, (18, 14, 22, 255)); return L.guarda(ruta)
def jean(ruta, q=1):
    """Dos dibujos: muslo (bolsillo) y canilla (costura, pliegues)."""
    O = (12, 20, 52, 255); C = (232, 176, 84, 255); X = lambda v: 250 + q * v; L = Lienzo(500, 560)
    L.curva((X(235), 150), (X(110), 165), (X(85), 12), O, 9); L.guiones([(X(228), 172), (X(150), 170), (X(108), 120), (X(100), 30)], C, 6); L.guiones([(X(205), 230), (X(205), 550)], C, 6)
    L.curva((X(-200), 60), (X(-120), 95), (X(-60), 80), O, 6); L.curva((X(-190), 470), (X(-90), 500), (X(20), 470), O, 7); a = L.guarda(ruta + 'a.png')
    L = Lienzo(500, 480); L.guiones([(X(205), 10), (X(205), 400)], C, 6); L.curva((X(-170), 60), (X(-60), 95), (X(60), 60), O, 7); L.curva((X(-150), 300), (X(-40), 330), (X(80), 296), O, 6); return a, L.guarda(ruta + 'b.png')
def tenis(ruta):
    L = Lienzo(500, 320); G = (74, 84, 130, 255)
    for i in range(3): L.linea([(150, 70 + i*78), (350, 70 + i*78)], G, 26)
    L.curva((110, 300), (90, 60), (150, 8), (176, 180, 196, 255), 8); L.curva((390, 300), (410, 60), (350, 8), (176, 180, 196, 255), 8); return L.guarda(ruta)
