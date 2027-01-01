"""Dibujos de tiza: trazos, munequitos, flechas y textos que aparecen. Coordenadas de 1920x1080 (se escalan solas)."""
import math, random, numpy as np
from PIL import Image, ImageDraw
import acabado as A, movimiento as m
clip = lambda k: min(1, max(0, k))
def tr(im, P, w=16, color='#F7F1E5', se=1):
    r = random.Random(se); k = min(im.size) / 1080; A._trazo(ImageDraw.Draw(im), [((x + r.uniform(-3, 3)) * k, (y + r.uniform(-3, 3)) * k) for x, y in P], w, color, '#141E48', k); return im
def circ(im, x, y, rx, ry=None, se=1, **k): ry = ry or rx; return tr(im, [(x + rx * math.cos(a), y + ry * math.sin(a)) for a in np.linspace(0, 6.4, 34)], se=se, **k)
def mono(im, x, y, quien='X', cara='feliz', s=1., se=1, brazos=0, cae=0):
    """munequito de tiza; quien = X (gorra), S (pelo y estrella), M (gorro), B (cresta), n (nadie en especial)"""
    c = dict(X='#7FD08A', S='#C9A6F2', M='#8CC8F0', B='#F08A8A', n='#F7F1E5')[quien]; q = lambda a, b: (x + (a * math.cos(cae) - b * math.sin(cae)) * s, y + (a * math.sin(cae) + b * math.cos(cae)) * s); L = lambda *P, **k: tr(im, [q(*p) for p in P], se=se, **{'color': c, 'w': 14 * s + 2, **k})
    X = [(62 * math.cos(a), -150 + 62 * math.sin(a)) for a in np.linspace(0, 6.4, 30)]; L(*X); L((0, -88), (0, 60)); L((0, 60), (-42, 160)); L((0, 60), (42, 160)); h = -60 * brazos; L((-70, 10 + h * 1.6), (0, -40), (70, 10 + h * 1.6))
    if quien == 'X': L((-66, -172), (0, -222), (62, -172), (100, -166)); L((-66, -172), (62, -172))
    if quien == 'S': L((-60, -170), (-78, -60)); L((60, -170), (78, -60)); L((20, -205), (36, -180), (50, -205), color='#FFD24A')
    if quien == 'M': L((-60, -170), (-40, -222), (40, -222), (60, -170), (-60, -170))
    if quien == 'B': L((-34, -205), (-22, -262), (-6, -212), (8, -270), (20, -212), (38, -252), (40, -200))
    for a in (-22, 22): L(*([(a - 8, -168), (a + 8, -152)] if cara == 'mal' else [(a, -164), (a, -152)]), color='#F7F1E5')
    if cara == 'mal':
        for a in (-22, 22): L((a + 8, -168), (a - 8, -152), color='#F7F1E5')
    if cara != 'nada': L(*([(-20, -126), (0, -116), (20, -126)] if cara == 'feliz' else [(-20, -116), (0, -126), (20, -116)]), color='#F7F1E5')
    return im
def fle(im, a, b, w=20, se=1, color='#F7F1E5', sube=120):
    P = [(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k - sube * 4 * k * (1 - k)) for k in np.linspace(0, 1, 14)]; tr(im, P, w, color, se); g = math.atan2(P[-1][1] - P[-3][1], P[-1][0] - P[-3][0]); l = w * 2.6
    return tr(im, [(b[0] - l * math.cos(g - .6), b[1] - l * math.sin(g - .6)), b, (b[0] - l * math.cos(g + .6), b[1] - l * math.sin(g + .6))], w, color, se)
T_ = lambda im, s, xy, al, u=9, **k: A.tiza(im, s, xy, al, escala=1.25 - .25 * m.suave(u, 0, .14), alfa=clip(u / .1), **k) if u > 0 else im
