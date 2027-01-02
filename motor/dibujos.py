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
def cara_xeno(ruta, ojos='normal', boca='sonrisa', cejas='normal', mira=(0, 0), rubor=True, extra=None, ceja='#1E1826', arrugas=False):
    """Cara de Xeno, 1024x820. Ojos ámbar, rubor y la rayita blanca de la ceja: rasgos fijos."""
    L = Lienzo(1024, 820); ox = 205; cx = 512; ey = 330
    if rubor:
        for q in (-1, 1): L.suave(cx + q * 330, ey + 165, 88, 52, (255, 120, 130, 150), 12)
    for q in (-1, 1):
        x = cx + q * ox
        if ojos in ('normal', 'grande', 'medio', 'chico'):
            rx, ry = dict(normal=(96, 118), grande=(112, 136), medio=(96, 118), chico=(96, 118))[ojos]
            L.elipse(x, ey, rx, ry, NEG); L.elipse(x, ey + 2, rx - 18, ry - 18, (255, 255, 255, 255))
            mx, my = mira[0] * 24, mira[1] * 34; k = dict(normal=1, grande=.80, medio=1, chico=.5)[ojos]; X, Y = x + mx, ey + 6 + my
            L.elipse(X, Y, 62*k, 80*k, (190, 98, 8, 255)); L.elipse(X, Y + 5*k, 53*k, 70*k, (255, 172, 30, 255)); L.elipse(X, Y, 31*k, 43*k, NEG); L.elipse(X - 20*k, Y - 32*k, 19*k, 23*k, (255, 255, 255, 255))
            if ojos == 'medio':
                L.poli([(x - rx - 14, ey - ry - 14), (x + rx + 14, ey - ry - 14), (x + rx + 14, ey - 22), (x - rx - 14, ey - 22)], (0, 0, 0, 0)); L.linea([(x - rx - 4, ey - 22), (x + rx + 4, ey - 22)], NEG, 15)
        elif ojos == 'feliz': L.curva((x - 82, ey + 34), (x, ey - 96), (x + 82, ey + 34), NEG, 28)
        elif ojos == 'cerrado': L.curva((x - 80, ey), (x, ey + 56), (x + 80, ey), NEG, 26)
        elif ojos == 'apretado': L.linea([(x - q*-60, ey - 52), (x - q*62, ey), (x - q*-60, ey + 52)], NEG, 20)
    # cejas: (altura, inclinación) ; la rayita blanca corta la de la derecha
    al, inc = dict(normal=(0, 0), arriba=(-34, 0), triste=(-6, -26), bravo=(20, 30), duda=(0, 0))[cejas]
    for q in (-1, 1):
        x = cx + q * ox; y = ey - 178 + al - (34 if cejas == 'duda' and q == 1 else 0); a = (x - 70, y + (inc if q > 0 else -inc) * 1.0 + 10); b = (x, y - 22); c = (x + 70, y + (-inc if q > 0 else inc) + 10)
        L.curva(a, b, c, tuple(int(ceja[i:i+2], 16) for i in (1, 3, 5)) + (255,), 36)
        if q == 1: L.linea([(x + 22, y - 34), (x + 38, y + 30)], (0, 0, 0, 0), 15)
    L.curva((cx - 20, ey + 128), (cx, ey + 146), (cx + 20, ey + 128), (206, 140, 122, 255), 11)
    my = ey + 268; R = (124, 26, 44, 255); T = (250, 112, 124, 255); B = (255, 255, 255, 255)
    def abierta(w, h, dientes=True):
        pts = [(cx - w, my - h*.45)] + [(cx + w * (2*i/20-1), my - h*.45 + h * (1-(2*i/20-1)**2)**.6) for i in range(21)] + [(cx + w, my - h*.45)]
        g = Image.new('L', L.im.size, 0); gd = ImageDraw.Draw(g); P = [(x*S, y*S) for x, y in pts]; gd.polygon(P, fill=255)
        c = Lienzo(L.w, L.h); c.d.rectangle([0, 0, L.w*S, L.h*S], fill=R); c.elipse(cx, my + h*.62, w*.66, h*.42, T)
        if dientes: c.d.rectangle(c.p(cx - w, my - h*.45, cx + w, my - h*.45 + h*.24), fill=B)
        L.im.paste(c.im, (0, 0), g); L.d = ImageDraw.Draw(L.im); L.linea(pts + [pts[1]], NEG, 19)
    if boca == 'sonrisa': L.curva((cx - 78, my - 18), (cx, my + 56), (cx + 78, my - 18), NEG, 25)
    elif boca == 'lado': L.curva((cx - 50, my + 12), (cx + 30, my + 34), (cx + 84, my - 26), NEG, 25)
    elif boca == 'seria': L.linea([(cx - 56, my), (cx + 56, my)], NEG, 25)
    elif boca == 'triste': L.curva((cx - 68, my + 26), (cx, my - 46), (cx + 68, my + 26), NEG, 25)
    elif boca == 'risa': abierta(122, 128)
    elif boca == 'a': abierta(88, 100)
    elif boca == 'e': abierta(98, 58)
    elif boca == 'o': L.elipse(cx, my + 8, 47, 62, NEG); L.elipse(cx, my + 8, 35, 50, R); L.elipse(cx, my + 34, 24, 20, T)
    elif boca == 'm': L.linea([(cx - 42, my), (cx + 42, my)], NEG, 25)
    elif boca == 'grito': L.elipse(cx, my + 10, 96, 96, NEG); L.elipse(cx, my + 10, 83, 83, R); L.elipse(cx, my + 62, 54, 30, T)
    elif boca == 'ondas': L.linea([(cx - 90 + 30*i, my + (16 if i % 2 else -16)) for i in range(7)], NEG, 23)
    if arrugas:
        for q in (-1, 1): [L.curva((cx + q*(332+k*6), ey - 40 + k*38), (cx + q*(364+k*6), ey - 36 + k*42), (cx + q*(388+k*4), ey - 46 + k*56), (196, 168, 160, 255), 11) for k in (0, 1)]; L.curva((cx + q*205 - 62, ey + 142), (cx + q*205, ey + 166), (cx + q*205 + 62, ey + 142), (206, 178, 170, 255), 10)
    if extra == 'sudor': L.elipse(cx + 400, ey - 60, 26, 34, (120, 200, 255, 255)); L.poli([(cx + 376, ey - 74), (cx + 424, ey - 74), (cx + 400, ey - 130)], (120, 200, 255, 255)); L.elipse(cx + 391, ey - 52, 7, 11, B)
    if extra == 'lagrima':
        for q in (-1, 1): L.elipse(cx + q*ox + q*50, ey + 150, 22, 32, (110, 196, 255, 255)); L.poli([(cx + q*ox + q*50 - 20, ey + 140), (cx + q*ox + q*50 + 20, ey + 140), (cx + q*ox + q*50, ey + 84)], (110, 196, 255, 255))
    return L.guarda(ruta)

NG = (6, 26, 14, 255)
def buzo_frente(ruta):
    """Todo el frente del torso: costuras negras, "?" y bolsillo. 1200x1000."""
    L = Lienzo(1200, 1000); C = (150, 232, 172, 255); X = lambda q, v: 600 + q * v
    for q in (-1, 1):
        L.curva((X(q, 250), 8), (X(q, 215), 120), (600, 150), NG, 13) # cuello
        L.curva((X(q, 575), 150), (X(q, 470), 200), (X(q, 430), 330), NG, 9); L.curva((X(q, 580), 420), (X(q, 500), 445), (X(q, 455), 520), NG, 8); L.curva((X(q, 575), 700), (X(q, 520), 690), (X(q, 480), 640), NG, 8)
        L.suave(X(q, 520), 560, 60, 330, (4, 60, 28, 90), 26)
    L.suave(600, 930, 520, 60, (4, 60, 28, 120), 24)
    L.texto('?', 600, 400, 350, (7, 74, 36, 255), 15, (120, 226, 148, 255))
    B = [(350, 690), (850, 690), (970, 930), (230, 930)]; L.poli(B, (22, 128, 60, 255)); L.linea(B + [B[0], B[1]], NG, 13); L.guiones([(366, 720), (834, 720)], C, 7); L.guiones([(376, 734), (284, 908)], C, 7); L.guiones([(824, 734), (916, 908)], C, 7)
    return L.guarda(ruta)
def resorte(ruta):
    L = Lienzo(1200, 200)
    for i in range(40): x = 15 + i * 30; L.linea([(x, 16), (x, 186)], (8, 76, 36, 255), 9)
    L.suave(600, 190, 600, 30, (4, 60, 28, 120), 12); return L.guarda(ruta)
def signo_gorra(ruta): L = Lienzo(500, 560); L.texto('?', 250, 280, 470, (255, 202, 38, 255), 26, (18, 14, 22, 255)); return L.guarda(ruta)
def jean(ruta, q=1):
    """Frente de la pierna: a = muslo (bolsillo), b = canilla (costura y pliegues)."""
    O = (8, 13, 38, 255); C = (238, 176, 74, 255); X = lambda v: 300 + q * v; L = Lienzo(600, 560)
    L.curva((X(285), 170), (X(120), 190), (X(95), 0), O, 14); L.guiones([(X(275), 196), (X(170), 190), (X(122), 130), (X(116), 10)], C, 8); L.linea([(X(240), 200), (X(240), 560)], O, 10); L.guiones([(X(218), 240), (X(218), 550)], C, 7)
    L.curva((X(-290), 60), (X(-190), 105), (X(-110), 90), O, 9); L.curva((X(-250), 470), (X(-120), 510), (X(20), 470), O, 10); L.suave(X(-250), 300, 50, 240, (8, 13, 60, 110), 22); a = L.guarda(ruta + 'a.png')
    L = Lienzo(600, 420); L.linea([(X(240), 0), (X(240), 420)], O, 10); L.guiones([(X(218), 10), (X(218), 410)], C, 7); L.curva((X(-230), 70), (X(-90), 115), (X(70), 70), O, 10); L.curva((X(-200), 290), (X(-60), 330), (X(100), 285), O, 9); L.suave(X(-250), 200, 50, 180, (8, 13, 60, 110), 22); return a, L.guarda(ruta + 'b.png')
def tenis(ruta):
    L = Lienzo(500, 320); G = (74, 84, 130, 255)
    for i in range(3): L.linea([(150, 70 + i*78), (350, 70 + i*78)], G, 26)
    L.curva((110, 300), (90, 60), (150, 8), (176, 180, 196, 255), 8); L.curva((390, 300), (410, 60), (350, 8), (176, 180, 196, 255), 8); return L.guarda(ruta)

def cara_vecino(ruta, ojos='punto', boca='sonrisa', bigote=None, rubor=None, gafas=False, cejas='#3A2A22', inc=0, lagrima=False, mira=(0, 0), arrugas=False):
    """Cara sencilla de los secundarios: ojos de punto y boca de línea. 1024x820."""
    L = Lienzo(1024, 820); h = lambda c: tuple(int(c[i:i+2], 16) for i in (1, 3, 5)) + (255,)
    for q in (-1, 1):
        x = 512 + q * 175
        if rubor: L.suave(512 + q*300, 500, 74, 44, h(rubor)[:3] + (170,), 12)
        if ojos == 'punto': X0, Y0 = x + mira[0]*34, 335 + mira[1]*30; L.elipse(X0, Y0, 38, 68, NEG); L.elipse(X0 - 11, Y0 - 29, 12, 17, (255, 255, 255, 255))
        elif ojos == 'cerrado': L.curva((x - 60, 330), (x, 384), (x + 60, 330), NEG, 25)
        elif ojos == 'bravo': L.elipse(x, 345, 38, 52, NEG); L.poli([(x - 80, 250), (x + 80, 250), (x + 80, 316 + q*-26), (x - 80, 316 + q*26)], (0, 0, 0, 0))
        elif ojos == 'feliz': L.curva((x - 66, 362), (x, 262), (x + 66, 362), NEG, 25)
        elif ojos == 'aro': L.elipse(x, 335, 84, 96, NEG); L.elipse(x, 335, 64, 76, (255, 255, 255, 255)); L.elipse(x, 340, 26, 32, NEG)
        L.curva((x - 62, 196 - q*inc), (x, 164), (x + 62, 198 + q*inc), h(cejas), 24)
        if lagrima: L.elipse(x + q*30, 470, 21, 30, (110, 196, 255, 255)); L.poli([(x + q*30 - 19, 460), (x + q*30 + 19, 460), (x + q*30, 408)], (110, 196, 255, 255))
        if gafas: L.d.ellipse(L.p(x - 118, 217, x + 118, 453), outline=(70, 46, 40, 255), width=17*S)
    if gafas: L.linea([(455, 325), (569, 325)], (70, 46, 40, 255), 17)
    if boca == 'sonrisa': L.curva((400, 540), (512, 650), (624, 540), NEG, 25)
    elif boca == 'triste': L.curva((420, 620), (512, 520), (604, 620), NEG, 25)
    elif boca in ('seria', 'm'): L.linea([(440, 585), (584, 585)], NEG, 25)
    elif boca in ('a', 'e', 'grito'):
        w, k = dict(a=(74, 60), e=(84, 34), grito=(104, 92))[boca]; L.elipse(512, 590, w, k, NEG); L.elipse(512, 590, w - 17, k - 15, (150, 34, 50, 255)); L.elipse(512, 590 + k*.5, w*.55, k*.3, (250, 112, 124, 255))
    elif boca == 'o': L.elipse(512, 590, 52, 64, NEG); L.elipse(512, 594, 32, 44, (124, 26, 44, 255))
    elif boca == 'risa':
        L.d.pieslice(L.p(392, 440, 632, 700), 0, 180, fill=NEG); L.d.pieslice(L.p(416, 462, 608, 678), 0, 180, fill=(150, 34, 50, 255)); L.elipse(512, 658, 52, 22, (250, 112, 124, 255)); L.d.rectangle(L.p(424, 572, 600, 594), fill=(255, 255, 255, 255))
    if arrugas:
        for q in (-1, 1): [L.curva((512 + q*(286+k*6), 300 + k*36), (512 + q*(316+k*6), 300 + k*40), (512 + q*(338+k*4), 292 + k*52), h('#B98468'), 10) for k in (0, 1)]; L.curva((512 + q*176, 512), (512 + q*206, 560), (512 + q*184, 612), h('#B98468'), 10)
    if bigote:
        for q in (-1, 1): L.poli([(512, 486), (512 + q*90, 462), (512 + q*200, 520), (512 + q*236, 486), (512 + q*196, 578), (512 + q*90, 570), (512, 540)], h(bigote))
    return L.guarda(ruta)
def pecho(ruta, tipo, a, b='#FFFFFF'):
    """Ropa de los secundarios sobre el frente del torso. 1200x1000."""
    L = Lienzo(1200, 1000); h = lambda c, o=255: tuple(int(c[i:i+2], 16) for i in (1, 3, 5)) + (o,); N = (26, 18, 26, 255); X = lambda q, v: 600 + q*v
    if tipo == 'saco':
        L.poli([(420, 0), (780, 0), (600, 430)], h(b)); L.poli([(560, 40), (640, 40), (660, 330), (600, 420), (540, 330)], h(a)); L.linea([(560, 40), (540, 330), (600, 420), (660, 330), (640, 40)], N, 10); L.linea([(600, 430), (600, 1000)], N, 12)
        for q in (-1, 1): L.linea([(X(q, 200), 0), (X(q, 250), 170), (X(q, 180), 215), (600, 440)], N, 14); L.linea([(X(q, 330), 660), (X(q, 540), 640)], N, 13)
        for y in (560, 720, 880): L.elipse(640, y, 19, 19, N); L.elipse(640, y, 12, 12, h('#E8C35A'))
    elif tipo == 'delantal':
        P = [(330, 0), (870, 0), (870, 300), (980, 420), (980, 1000), (220, 1000), (220, 420), (330, 300)]; L.poli(P, h(b)); L.linea(P[4:] + P[:1] + P[1:5], N, 13); L.poli([(420, 560), (780, 560), (780, 800), (420, 800)], h(a, 70)); L.linea([(420, 560), (780, 560), (780, 800), (420, 800), (420, 560)], N, 11)
    elif tipo == 'chaleco':
        L.poli([(400, 0), (800, 0), (600, 380)], h(b)); L.linea([(400, 0), (600, 380), (800, 0)], N, 13); L.linea([(600, 380), (600, 1000)], N, 12)
        for y in (480, 650, 820): L.elipse(600, y, 26, 26, N); L.elipse(600, y, 17, 17, h(a))
        for q in (-1, 1): L.linea([(X(q, 250), 700), (X(q, 500), 700), (X(q, 500), 880), (X(q, 250), 880), (X(q, 250), 700)], N, 11)
    elif tipo == 'impermeable':
        L.poli([(380, 0), (820, 0), (600, 250)], h(b)); L.linea([(600, 250), (600, 1000)], N, 14)
        for q in (-1, 1): L.poli([(X(q, 190), 0), (X(q, 330), 0), (X(q, 300), 210), (600 + q*10, 300)], h(a)); L.linea([(X(q, 190), 0), (600 + q*8, 262), (X(q, 300), 210), (X(q, 335), 0)], N, 13); L.poli([(X(q, 190), 660), (X(q, 480), 640), (X(q, 480), 730), (X(q, 190), 750)], h(a)); L.linea([(X(q, 190), 660), (X(q, 480), 640), (X(q, 480), 730), (X(q, 190), 750), (X(q, 190), 660)], N, 12)
        for y in (400, 580, 760, 930): L.elipse(668, y, 34, 34, N); L.elipse(668, y, 24, 24, h('#D9403A'))
    elif tipo == 'chal':
        for i in range(34): x, y = 60 + (i*173) % 1090, 60 + (i*311) % 900; [L.elipse(x + 15*dx, y + 15*dy, 12, 12, h('#FFF3D6')) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]; L.elipse(x, y, 9, 9, h('#F7B52C'))
        for q in (-1, 1): P = [(X(q, 600), 0), (X(q, 130), 0), (X(q, -70), 560), (X(q, 90), 640), (X(q, 600), 300)]; L.poli(P, h(b)); L.linea(P[1:], N, 13); L.linea([(X(q, 520), 60), (X(q, 60), 520)], h(a), 12)
    elif tipo == 'peto':
        P = [(330, 330), (870, 330), (900, 1000), (300, 1000)]; L.poli(P, h(a)); L.linea(P + [P[0], P[1]], N, 13); L.poli([(480, 520), (720, 520), (720, 720), (480, 720)], h(b)); L.linea([(480, 520), (720, 520), (720, 720), (480, 720), (480, 520)], N, 11)
        for q in (-1, 1): L.poli([(X(q, 240), 340), (X(q, 180), 340), (X(q, 250), 0), (X(q, 320), 0)], h(a)); L.linea([(X(q, 180), 340), (X(q, 250), 0)], N, 11); L.linea([(X(q, 240), 340), (X(q, 320), 0)], N, 11); L.elipse(X(q, 212), 372, 34, 34, N); L.elipse(X(q, 212), 372, 23, 23, h('#F4C542'))
    for q in (-1, 1): L.curva((X(q, 580), 420), (X(q, 510), 445), (X(q, 470), 520), N, 8); L.suave(X(q, 540), 560, 46, 330, (20, 10, 30, 70), 26)
    return L.guarda(ruta)

def cartel(ruta, t, w, h, fondo, tinta, tam, borde=None):
    L = Lienzo(w, h); c = lambda x: tuple(int(x[i:i+2], 16) for i in (1, 3, 5)) + (255,); L.d.rectangle([0, 0, w*S, h*S], fill=c(fondo))
    if borde: L.d.rectangle([0, 0, w*S, int(h*S*.24)], fill=c(borde))
    L.texto(t, w/2, h*(.60 if borde else .5), tam, c(tinta)); return L.guarda(ruta)
