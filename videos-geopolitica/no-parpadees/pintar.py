# Fondos nuevos de "No parpadees": mismos lugares, piezas y luz que ../prueba-estilo/pintar.py (se importa, no se copia), con otras cámaras.
#   /home/user/tools/vk-venv/bin/python pintar.py [g1 g3 g5 g6 g7 g9]      -> src/pintura/*.png
# g1 = luz de día para la cámara de P1 (plano 17) · g3 = farol a 9 y 8 m (planos 5a, 6 y 7) · g5 = entrada de la sastrería (plano 3)
# g6 / g9 = sastrería hacia el escaparate, de noche (2b) y de día (15, 16) · g7 = galería de lado, con el escaparate encendido (5b, 6, 8, 11, 13)
import os, sys, numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..', 'prueba-estilo')); sys.dont_write_bytecode = True
import pintar as P
from pintar import Mundo, Capa, Luz, U, V, WW, tono, osc, relleno, emision, guarda, haz, PIEDRA, PIEDRA2, MADERA, MADERA2, SUELO, TECHO, TEAL, TEAL2, CREMA
P.SAL = os.path.join(AQUI, 'src', 'pintura')
LADO = dict(x=2.5, h=1.45, z=-.5, f=1060, cx=540, vy=810, yaw=-43)
P.CAM.update(g5=dict(x=-.36, h=1.5, z=0, f=1120, cx=540, vy=800, yaw=6), g6=LADO, g9=LADO, g7=dict(x=2.45, h=1.4, z=1.7, f=1250, cx=540, vy=820, yaw=-36))
som, lu = np.array([.865, .83, .815]), np.array([1.08, 1.01, .91])
sem = lambda n: setattr(P, 'R', np.random.default_rng(n))

def g1():      # la cámara de P1, de día: el sol entra por el escaparate, fuera de cuadro a la izquierda
    X0, X1, ZF, AL = P.X0, P.X1, P.ZF, P.AL; M = Mundo(P.CAM['g1']); A = Luz(som)
    P.sol(M, A, (1.35, -.75, .1), lu * [1.06, .98, .85]); A.poli(M.poli([(X0, 3.3, ZF), (X1, 1.9, ZF), (X1, 0, ZF), (X0, .9, ZF)]), lu * [.97, .965, .95], 1, 3); guarda(A.m / 1.15, 'g1_luz_dia')
    haz(M, [(X0, 3.2, 1.35), (X0, 3.2, 4.65), (2.6, .1, 5.3), (2.6, -.1, 2.0)], 'g1_haz_dia')
def g3():
    M, F = P.pasillo('g3', 22); base = [F.c.copy(), F.a.copy(), F.e.copy()]
    for z in (9, 8): F.c, F.a, F.e = [b.copy() for b in base]; P.farol(M, z); guarda(F.foto(), f'g3_fondo{z}'); guarda(P.luz_galeria(M, F, z, 0) / 1.15, f'g3_luz{z}'); P.cono(M, z, f'g3_haz{z}')

# pared de la entrada, a 3,7 m: hueco de la puerta x ±1,3 y alto 2,15; por él se ve la galería apagada con la tienda de enfrente encendida
ZE, PX, PH = 3.7, 1.32, 2.12
def g5():
    sem(31); M = Mundo(P.CAM['g5']); L = M.L; o = (0, 0, ZE); X0, X1, AL = -3.2, 3.2, 4.4
    zz = 8.2; M.muro((0, 0, zz), WW, V, -5, 6, 0, 5, tono(PIEDRA, .95)); M.suelo(-5, 6, ZE, zz, '#BBA994', 1.3); M.raya((-5, 0, zz), (6, 0, zz), osc(SUELO, .45), 1.1)
    w = (0, 0, zz - .05); M.rect(w, WW, V, -.95, 2.25, .55, 2.75, '#F3C878', linea=0, e=1.); M.rect((0, 0, zz - .06), WW, V, -.95, 2.25, .55, 1.1, '#D99F5B', linea=.6, e=1.)
    for x, c in ((-.35, '#9A5A44'), (1.65, '#5F7F86')): M.cara(M.pl((0, 0, zz - .07), WW, V, [(x + a, 2.35 + b) for a, b in ((-.32, -1.1), (.32, -1.1), (.32, -.2), (.08, 0), (-.08, 0), (-.32, -.2))]), c, linea=.8, e=.9)
    for q in ((-1.05, -.93, .5, 2.8), (2.23, 2.35, .5, 2.8), (.6, .7, .5, 2.8), (-1.05, 2.35, .45, .57)): M.rect((0, 0, zz - .09), WW, V, *q, MADERA, var=.02, e=.25)
    for i in range(8): a = -1.2 + i * .46; M.cara([(a, 2.95, zz - .1), (a + .46, 2.95, zz - .1), (a + .46, 2.35, zz - .7), (a, 2.35, zz - .7)], (CREMA, '#B0604C')[i % 2], linea=.7)
    # la pared nuestra
    pp = tono(PIEDRA, .99)
    for a in ((X0, -PX, 1.15, AL), (PX, X1, 1.15, AL), (-PX, PX, PH, AL)): M.muro(o, WW, V, *a, pp, falta=.5)
    for a in ((X0, -PX), (PX, X1)): M.rect(o, WW, V, *a, 0, 1.15, tono(TEAL, .95), linea=.7); M.rect((0, 0, ZE - .03), WW, V, *a, 1.12, 1.23, PIEDRA2); M.rect((0, 0, ZE - .03), WW, V, *a, 0, .18, PIEDRA2)
    M.caja(X0, X1, 3.55, 3.8, ZE - .25, ZE, MADERA2, vetas=2)
    M.suelo(X0, X1, -2, ZE, SUELO); M.raya((X0, 0, ZE), (X1, 0, ZE), osc(SUELO, .5), 1.)
    for q in ((-PX - .17, -PX, 0, PH + .02), (PX, PX + .17, 0, PH + .02)): M.rect((0, 0, ZE - .06), WW, V, *q, MADERA, var=.03)
    M.caja(-PX - .26, PX + .26, PH, PH + .2, ZE - .16, ZE, MADERA, vetas=2)                  # cajón de la reja
    # reloj en las 3:00
    t = np.linspace(0, 6.28, 44)[:-1]; cx, cy = RELOJ
    for r, c in ((.34, MADERA2), (.275, CREMA)): M.cara(M.pl((0, 0, ZE - .03), WW, V, [(cx + r * np.cos(a), cy + r * np.sin(a)) for a in t]), c, linea=1.1)
    for i in range(12): a = i * np.pi / 6; r0 = .2 if i % 3 == 0 else .228; M.raya(*[(cx + r * np.sin(a), cy + r * np.cos(a), ZE - .04) for r in (r0, .25)], '#4A342C', 1.5 if i % 3 == 0 else .9, huecos=0)
    M.raya((cx, cy - .02, ZE - .05), (cx, cy + .2, ZE - .05), '#4A342C', 1.7, huecos=0); M.raya((cx - .02, cy, ZE - .05), (cx + .14, cy, ZE - .05), '#4A342C', 2.6, huecos=0)
    guarda(L.foto(), 'g5_fondo')
    # luz: la nuestra casi apagada, una lámpara cálida fuera de cuadro a la izquierda que pinta la pared y el suelo; al fondo, la tienda
    A = Luz([.25, .30, .50]); hueco = relleno(M.poli([(-PX, 0, ZE), (PX, 0, ZE), (PX, PH, ZE), (-PX, PH, ZE)])); B = Luz([.22, .29, .54]); x, y = M.pr(M.cam((.6, 1.3, zz))); B.charco(x, y, 420, 330, [.62, .52, .5], .9, b=.6)
    B.poli(M.poli([(-1.1, 0, zz - .1), (2.4, 0, zz - .1), (2.9, 0, 5.2), (-1.8, 0, 5.2)]), [.95, .74, .5], .85, 4)
    x, y = M.pr(M.cam((.35, 2.0, ZE))); A.charco(x, y, 760, 720, np.array([1.05, .84, .60]) * .86, .92, b=.5); xf, yf = M.pr(M.cam((.2, 0, 2.4))); A.charco(xf, yf, 640, 230, np.array([1.05, .84, .60]) * .62, .7, b=.6)
    A.m = A.m * (1 - hueco[..., None]) + B.m * hueco[..., None]; guarda(emision(A.m, L) / 1.15, 'g5_luz'); Z = Luz([0, 0, 0]); x, y = M.pr(M.cam((.65, 1.6, zz))); Z.charco(x, y, 420, 380, [1, 1, 1], 1, b=.6, pasos=((1, .3), (.6, .6), (.3, 1))); Z.m *= hueco[..., None]; guarda(Z.m, 'g5_haz')
RELOJ = (-.42, 2.82)

def lado(k, noche):
    sem(41); X0, X1, ZF, AL = P.X0, P.X1, P.ZF, P.AL; M = Mundo(P.CAM[k]); P.sastreria(M, noche); F = M.L; guarda(F.foto(), f'{k}_fondo')
    M.L = Capa(); P.mesa(M, -2.15, -1.15, 1.9, 3.5, .8); P.telas(M, -2.0, 2.9, .8, ['#7F9A98', '#C9785C', '#E2D3B6'], .4, .34); P.carretes(M, -1.7, 2.2, .8, ['#B4564A', '#E8D9B4', '#5F7F86'])
    lx, lz = -1.75, 2.6
    if noche: P.lampara(M, lx, lz, .8)
    guarda(M.L.foto(), f'{k}_medio'); F.e = np.maximum(F.e * (1 - M.L.a), M.L.e); return M, F, lx, lz
def g6():
    M, F, lx, lz = lado('g6', True); A = Luz([.25, .30, .50]); w = np.array([1.12, .90, .62]); x, y = M.pr(M.cam((lx, 1.45, lz)))
    P.sol(M, A, (1.0, -.8, .1), [.46, .56, .86]); A.charco(x, y, 520, 470, w * .74, .85, b=.55); xf, yf = M.pr(M.cam((lx + .7, 0, lz))); A.charco(xf, yf, 520, 170, w * .78, .75, b=.35)
    guarda(emision(A.m, F) / 1.15, 'g6_luz'); Z = Luz([0, 0, 0]); Z.charco(x, y, 320, 320, [1, 1, 1], 1, b=.5, pasos=((1, .3), (.6, .6), (.3, 1))); guarda(Z.m, 'g6_haz')
def g9():
    M, F, *_ = lado('g9', False); A = Luz(som); X0, X1, ZF = P.X0, P.X1, P.ZF; P.sol(M, A, (1.0, -.92, .13), lu * [1.06, .98, .85])
    A.poli(M.poli([(X0, 3.25, ZF), (X1, 1.55, ZF), (X1, 0, ZF), (X0, 0, ZF)]), lu * [.97, .965, .95], 1, 3); guarda(emision(A.m, F) / 1.15, 'g9_luz'); haz(M, [(X0, 3.2, 1.35), (X0, 3.2, 4.65), (2.2, .1, 5.3), (2.2, -.1, 2.0)], 'g9_haz')
def g7():
    M, F = P.pasillo('g7', 23); P.farol(M, 5.2); guarda(F.foto(), 'g7_fondo'); guarda(P.luz_galeria(M, F, 5.2) / 1.15, 'g7_luz'); P.cono(M, 5.2, 'g7_haz')
if __name__ == '__main__':
    os.makedirs(P.SAL, exist_ok=True)
    for n in sys.argv[1:] or ['g1', 'g3', 'g5', 'g6', 'g7', 'g9']: globals()[n]()
