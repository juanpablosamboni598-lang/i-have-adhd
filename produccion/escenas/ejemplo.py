"""Ejemplo minimo (2 s) para comprobar que todo funciona: Sofia habla, Xeno se asusta. NO es la prueba que espera el dueno."""
from base import *; from hoja import cuarto, piso_de
from xeno import Xeno; from sofia import Sofia
import movimiento as m
DUR = 2.0; ANCHO, ALTO = 1080, 1920
def prepara(muestras):
    escena(muestras=muestras); X, S = Xeno(), Sofia(); sol((.72, .80, -.62)); cuarto('sofia', 0, 2.2); Malla.e = 1.0
    return dict(X=X, S=S, rx=(-.26, 0, -piso_de(X)), rs=(.26, .02, -piso_de(S)))
def cuadro(E, t):
    X, S = E['X'], E['S']; z = m.respira(t); k = m.gesto(t, .9, dur=5 / 30)                       # susto de Xeno en t=0,9
    P = X.natural(E['rx']); P['spine03'] = (3 - 7 * k + .8 * z, 0, 0); P['head'] = (-2 - 5 * k, 10 * (1 - k), -14 - 8 * k)
    for l, s in (('L', 1), ('R', .94)): X.brazo(P, l, m.lerp((.10, .10, -.96), (.10, .50, .05 * s), k), (.6, -.4, -.8), m.lerp((.05, .2, -1), (.1, .2, 1), min(1, max(0, k))), m.lerp((-1, -.1, 0), (0, 1, 0), min(1, max(0, k))), 'abierta' if k > .5 else 'relajada', E['rx'])
    susto = t >= .9 + 3 / 30                                                                       # la cara cambia en 1 cuadro
    X.posar(P, dict(ojo='susto', boca='o', ceja=(.3, .3), gota=1) if susto else dict(ab=(m.parpadeo(t, 4),) * 2, mira=(.7, 0), boca='nervioso', ceja_giro=(-.5, -.5)), E['rx'])
    P = S.natural(E['rs']); P['spine03'] = (2 + .8 * m.respira(t, 1.3), 0, 0); P['head'] = (1.5 * math.sin(t * 7), -3, 16)
    S.posar(P, dict(ab=(m.parpadeo(t, 9),) * 2, mira=(-.7, 0), ceja=(.4, 0), boca=m.boca(t, [(.15, 1.0)], callada='sonrisa')), E['rs'])
    camara((0, 0, 1.02), 5.0 * m.empuje(t, 0, DUR, .05), 0, 2, 85, ANCHO, ALTO)
