"""Prueba de los personajes en una calle propia. python reparto.py <salida> <escala> <muestras> <vistas>"""
import sys, os, time; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
from muneco import *
OUT, ESC, MU, QUE = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4].split(',')
s = escena(int(1080*ESC), int(1920*ESC), MU, '#7DBBF0', .62); s.view_settings.look = 'None'
X = xeno()
V = dict(tila=lambda: vecino('tila', '#F0C3A4', '#9A6BC4', '#5B3B7C', '#3A2A4A', '#E9E4E8', 'chaleco', '#F2C94C', '#FFF4E6', dict(gafas=True, rubor='#F08A8A', cejas='#CFC7CE'), 'mono'),
 tono=lambda: vecino('tono', '#C98A5E', '#E8A93A', '#6A3F26', '#2A1A14', '#4A2A1A', 'delantal', '#C0392B', '#FBF7EE', dict(bigote='#4A2A1A'), 'gorro'),
 nina=lambda: vecino('nina', '#F2C6A0', '#FF8A70', '#2D8C8C', '#FFFFFF', '#B5502A', 'peto', '#2D8C8C', '#FFD75E', dict(ojos='feliz', boca='risa', rubor='#F7836F', cejas='#7A3418'), 'coletas', alto=.74))
# calle: piso de losas, casas, árboles de bola y nubes
losa, junta = mat('#D9CDB8', .9, .14), mat('#A89A85', .95)
bloque('piso', (0, 10, -.10), (60, 60, .12), junta, .01)
for i in range(-9, 10):
    for j in range(-13, 14): bloque('losa', (i*1.25 + (j % 2)*.6, j*1.25, -.05), (1.19, 1.19, .1), losa, .03, seg=2)
def casa(x, y, c, c2, techo, w=5, h=5.2):
    m = mat(c, .9, .07); b = mat('#FBF4E6', .8); bloque('casa', (x, y, h/2), (w, 4, h), m, .08); bloque('zocalo', (x, y, .3), (w+.16, 4.16, .6), mat(c2, .9, .1), .05); bloque('cornisa', (x, y, h), (w+.5, 4.5, .28), b, .08); bloque('techo', (x, y, h+.75), (w+.3, 4.3, 1.3), mat(techo, .85, .12), .12, (1, 1)).scale = (1, 1, 1)
    for q in (-1, 1): 
        for z in (1.7, 3.9): bloque('marco', (x+q*w*.29, y-2.02, z), (1.25, .16, 1.35), b, .05); bloque('vidrio', (x+q*w*.29, y-2.08, z), (1.0, .12, 1.1), mat('#5FA9E0', .2), .03); bloque('cruz', (x+q*w*.29, y-2.15, z), (.07, .05, 1.1), b, .01); bloque('cruz', (x+q*w*.29, y-2.15, z), (1.0, .05, .07), b, .01)
    bloque('puerta', (x, y-2.05, 1.05), (1.05, .18, 2.1), mat(c2, .7), .06); superelipse('pomo', (x+.36, y-2.2, 1.0), (.13, .13, .13), mat('#F2C230', .3, metal=.6), .9, .9)
casa(-4.3, 8.5, '#F2A7B0', '#B8475A', '#8E3B46'); casa(4.6, 9.5, '#8FD3C1', '#1F7F78', '#2C5F8A', 5.4, 6.2); casa(11, 9, '#F5D68A', '#C98A2B', '#A5552D'); casa(-10.6, 9.5, '#B7A6E8', '#6B52B5', '#4B3A8A', 5.4, 6)
def arbol(x, y, k=1., c=('#4FB65A', '#6CCB62', '#3B9C52')):
    bloque('tronco', (x, y, .9*k), (.36*k, .36*k, 1.8*k), mat('#8A5A34', .9, .15), .06)
    for i, (a, b, z, r) in enumerate([(0, 0, 2.6, 1.9), (-.6, .1, 2.2, 1.3), (.65, -.1, 2.3, 1.35), (.1, -.3, 3.3, 1.3)]): superelipse('hojas', (x+a*k, y+b*k, z*k), (r*k, r*k, r*.92*k), mat(c[i % 3], .95, .12), .95, .95)
arbol(-1.2, 6.6, .95); arbol(7.4, 5.8, 1.1); arbol(-6.4, 5.4, 1.15, ('#F2A24B', '#F6B95E', '#E48A3C'))
nb = mat('#FFFFFF', 1, 0, .35)
for x, y, z, k in [(-5, 30, 13.5, 2.2), (6, 34, 16.5, 2.8), (-1, 40, 20, 2.6)]:
    for a, b, r in [(0, 0, 2.4), (-1.6, -.3, 1.7), (1.7, -.25, 1.8), (.6, .6, 1.7), (-.7, .5, 1.5)]: superelipse('nube', (x+a*k*.8, y, z+b*k*.8), (r*k, r*k*.7, r*k*.62), nb, .9, .95)
luz('sol', 'SUN', (-5, -8.5, 7.5), (0, 0, 1), 3.7, '#FFE2B8', .045); luz('frente', 'AREA', (1.5, -9, 1.6), (0, 0, 2.2), 260, '#DCE6FF', 5); luz('borde', 'AREA', (4, 3.5, 5), (0, 0, 2), 260, '#FFF0D8', 2)
cam = camara((0, -9, 1.9), (0, 0, 1.6), 50); BR = dict(hombroI=(0, 6, 0), hombroD=(0, -6, 0)); hechos = {}
def ven(n, p, giro, **k):
    if n not in hechos: hechos[n] = V[n]()
    o = hechos[n]; o.pose(**{q: (0, 0, 0) for q in o.J}); o.pose(pos=p, raiz=(0, 0, giro), **{**BR, **k})
def limpia():
    for o in hechos.values(): o.pose(pos=(0, 80, 0))
def solo(): limpia(); X.pose(pos=(0, 0, 0), raiz=(0, 0, 4), torso=(0, 2, 0), cabeza=(0, -4, 0), hombroD=(-62, -10, 0), codoD=(-78, 0, 10), hombroI=(8, 7, 0), codoI=(-16, 0, 0)); X.cara(boca='risa', cejas='arriba'); apunta(cam, (.12, -8.6, 2.0), (.12, 0, 1.62))
def grupo():
    ven('tila', (-1.95, 1.3, 0), 12, hombroI=(-30, 6, 0), codoI=(-60, 0, 0)); ven('tono', (1.85, 1.3, 0), -8, hombroD=(-34, -4, 0), codoD=(-62, 0, 0)); ven('nina', (1.05, -1.9, 0), -14, hombroI=(-20, 10, 0), hombroD=(-14, -10, 0))
    X.pose(pos=(-.35, -.7, 0), raiz=(0, 0, 8), cabeza=(0, 4, 0), hombroI=(-52, 6, 0), codoI=(-74, 0, 20), hombroD=(0, -6, 0)); X.cara(); apunta(cam, (0, -14.6, 2.3), (0, 0, 1.75))
def cerca(): limpia(); X.pose(pos=(-.12, 0, 0), raiz=(0, 0, 10), torso=(5, 0, 0), cabeza=(-2, 5, 6), **BR); X.cara(boca='lado', cejas='duda', mira=(.6, .2)); apunta(cam, (.25, -4.9, 2.4), (0, 0, 2.12))
for q in QUE: t = time.time(); X.pose(**{k: (0, 0, 0) for k in X.J}); globals()[q](); foto(f'{OUT}/r_{q}.png'); print(q, round(time.time() - t, 1), flush=True)
