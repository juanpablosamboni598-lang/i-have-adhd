# Cámaras del catálogo de largos/museo_tres/PLANOS.md. Cada una está puesta para que el `x, y, esc` de planos.json caiga en el suelo del decorado.
import numpy as np
from pintor import Camara, MARGEN
def marca(P, az=0, f=.72, pxm=249, yp=880, h=1.5, baja=False, vertical=False, xp=None):
    """P = punto del suelo donde pisa el personaje; az = hacia dónde mira (0 al fondo, 90 derecha, 180 hacia nosotros); pxm = píxeles por metro en P; yp = altura en pantalla del pie."""
    W, H = (1080, 1920) if vertical else (1920, 1080); a = np.radians(az); d = np.array([np.sin(a), 0, np.cos(a)]); D = f * W / pxm; P = np.array([P[0], 0, P[1]], float)
    if not baja: o = P - d * D + np.array([0, h, 0]); c = Camara(o, o + d, f, vertical, cy=yp - pxm * h); c.d = D; return c
    mejor = None
    for t in np.radians(np.arange(-50, 50, .1)):       # inclinación (+ mira arriba): busca la que deja el pie en yp
        k = (D + h * np.sin(t)) / np.cos(t); y = H / 2 + f * W * (h * np.cos(t) + k * np.sin(t)) / D
        if k > .2 and (mejor is None or abs(y - yp) < mejor[0]): mejor = (abs(y - yp), t, k)
    _, t, k = mejor; o = P - d * k + np.array([0, h, 0]); c = Camara(o, o + d * np.cos(t) + np.array([0, np.sin(t), 0]), f, vertical); c.d = D; return c
def L(o, m, f=1.2, **k): c = Camara(o, m, f, **k); c.d = float(np.linalg.norm(np.subtract(m, o))); return c
G, M = 2860, 1430       # ancho del horneado: 1,4 veces el cuadro (acerca un 40 %) o la mitad para fondos que van desenfocados
CAL, NOC, UNI, PUE, REC = 'vestibulo_calida', 'vestibulo_noche', 'vestibulo_unica', 'puerta_luz', 'recuerdo'; F, LI, SI, DO, CO, FU = ('retratos_' + k for k in ('fria', 'linterna', 'silueta', 'dorada', 'confesion', 'fuga'))
DEN = ['calle', 'acera', 'farol', 'fachada', 'gradas']; pp = dict(f=1.7, pxm=1135, yp=1981, h=1.31)
# nombre: (lugar, cámara, ancho, luces, capas ocultas)
CAMARAS = {
 'V1': ('vestibulo', marca((0, 4.6)), G, [CAL, NOC, PUE, REC], []),
 'V2': ('vestibulo', marca((-1.8, 4.0), -90, .9, 367, 925, 1.45), G, [CAL, NOC, UNI, PUE, REC], []),
 'V3': ('vestibulo', marca((0, 4.8), 0, .65, 545, 1110, .42, baja=True), G, [NOC], []),
 'V4': ('vestibulo', marca((0, 4.6), 0, 1.3, 725, 1480, 1.42), M, [CAL, NOC, UNI, PUE, REC], []),
 'V5i': ('vestibulo', marca((0, 4.4), 33, **pp), M, [CAL, NOC, UNI, PUE], []), 'V5d': ('vestibulo', marca((0, 4.4), -33, **pp), M, [CAL, NOC, UNI, PUE], []),
 'V6': ('vestibulo', marca((0, 2.4), 180, .72, 249, 880, 4.1, baja=True), G, [CAL, NOC, UNI], []),
 'V7': ('vestibulo', L((1.12, 3.3, 3.1), (1.12, 3.3, 8), .84), G, [CAL, NOC, UNI], []),
 'V8': ('vestibulo', L((-2.2, 2.05, 1.35), (-3.2, 1.02, 3.05), 1.2), G, [CAL, NOC, UNI, PUE, REC], []),
 'R1': ('retratos', marca((0, 2.4)), G, [F, LI, DO], []),
 'R2': ('retratos', marca((.4, 1.6), -72, .9, 367, 925, 1.45), G, [F, LI, SI, FU], []),
 'R3': ('retratos', marca((0, 2.2), 0, 1.15, 605, 1370, 1.4), G, [F, SI, DO, CO, FU], []),
 'R4': ('retratos', marca((.1, 2.9), 0, .74, 545, 1110, .42, baja=True), G, [F, DO, FU], []),
 'R4m': ('retratos', L((-1.0, .95, 2.0), (-1.36, 1.74, 4.0), .95), G, [F, LI], []), 'R4b': ('retratos', L((1.75, .95, 2.0), (1.36, 1.74, 4.0), .95), M, [F], []),
 'R5i': ('retratos', marca((0, 1.8), 34, **pp), M, [F, LI, SI, DO, CO, FU], []), 'R5d': ('retratos', marca((0, 1.8), -34, **pp), M, [F, LI, SI, DO, CO, FU], []),
 'R6': ('retratos', L((.12, .52, 2.35), (0, .27, 3.5), 1.35), G, [F], []),
 'R7': ('retratos', marca((0, -1.05), 180, .9, 367, 925, 1.45), G, [F, SI, DO, FU], ['marco']),
 'R8': ('retratos', L((.75, 1.45, 2.3), (.1, .42, 3.55), 1.05), M, [F, LI, SI, DO, FU], []),
 'D1': ('dinosaurio', marca((0, 2.7)), G, ['dinosaurio_noche', 'dinosaurio_calida'], []),
 'D2': ('dinosaurio', marca((-.1, 2.85), 160, .9, 367, 925, 1.45), G, ['dinosaurio_noche', 'apagon'], ['atril']),
 'D3': ('dinosaurio', marca((-3.3, 3.25), 0, .74, 552, 1215, .5, baja=True), G, ['dinosaurio_noche'], []),
 'D4i': ('dinosaurio', marca((.3, 2.8), 30, **pp), M, ['dinosaurio_noche', 'dinosaurio_calida'], []), 'D4d': ('dinosaurio', marca((-.3, 2.8), -30, **pp), M, ['dinosaurio_noche'], []),
 'D5': ('dinosaurio', L((3.46, 1.86, -.12), (3.5, 1.02, 1.5), 1.02), G, ['dinosaurio_noche', 'apagon'], []),
 'D6': ('dinosaurio', L((.1, 1.75, 2.3), (1.0, .42, 4.7), 1.1), M, ['dinosaurio_noche', 'dinosaurio_calida'], []),
 'D7': ('dinosaurio', marca((.4, 2.6), -24, 1.15, 605, 1370, 1.4), G, ['dinosaurio_noche'], []),
 'O1': ('oficina', marca((-.35, 1.5), -26, .72, 249, 880, 1.5), G, ['oficina_calida', REC], ['pared_cerca']),
 'O2': ('oficina', marca((0, 3.05), 0, 1.3, 730, 1490, 1.42), G, ['oficina_calida', REC], ['pared_cerca']),
 'O3i': ('oficina', marca((0, 2.95), 32, **pp), M, ['oficina_calida'], ['pared_cerca']), 'O3d': ('oficina', marca((0, 2.95), -32, **pp), M, ['oficina_calida'], ['pared_cerca']),
 'O4': ('oficina', L((.12, 2.3, 2.22), (.12, .78, 2.36), .95), G, ['oficina_calida', REC], []),
 'O5': ('oficina', L((1.7, 1.42, 2.3), (2.03, 1.3, 4.3), .95), M, ['oficina_calida'], ['pared_cerca']),
 'O6': ('oficina', marca((-1.55, 2.35), -90, .9, 367, 925, 1.45), G, ['oficina_calida', REC], ['pared_cerca', 'pared_der']),
 'B1': ('deposito', marca((0, 3.2)), G, ['deposito_azul'], ['pared_cerca']),
 'B2': ('deposito', marca((.15, 5.3), 25, .62, 367, 925, 1.45), G, ['deposito_azul'], []),
 'B3': ('deposito', marca((.35, 5.5), 40, **{**pp, 'f': 1.25}), M, ['deposito_azul'], []),
 'B4': ('deposito', L((-.45, 1.95, 2.9), (-1.8, 1.4, 3.75), 1.0), M, ['deposito_azul'], []),
 'B5': ('deposito', marca((0, .5), 180, 1.3, 730, 1577, 1.42), M, ['deposito_azul'], []),
 'C1': ('vestibulo', marca((0, 9.9), 180, .9, 367, 925, 1.45), G, ['calle_noche', PUE], []),
 'C2': ('vestibulo', marca((0, 10.4), 180, 1.15, 605, 1370, 1.4), G, ['calle_noche'], []),
 'C4i': ('vestibulo', marca((0, 10.6), 212, **pp), M, ['calle_noche'], []), 'C4d': ('vestibulo', marca((0, 10.6), 128, **pp), M, ['calle_noche'], []),
 'C5': ('vestibulo', L((.55, 1.75, 9.9), (.35, .75, 7.2), 1.0), M, ['calle_noche', PUE], []),
 'C6': ('vestibulo', marca((.6, 10.5), 186, .72, 249, 880, 3.7, baja=True), G, ['calle_noche'], []),
}
# Verticales 1080×1920, una por sala
v = dict(vertical=True); VE = 1580
CAMARAS.update({
 'V1v': ('vestibulo', marca((0, 4.6), 0, 1.05, 330, 1500, 1.5, **v), VE, [CAL, NOC, PUE], []), 'V2v': ('vestibulo', marca((-1.9, 3.3), -72, 1.05, 400, 1520, 1.45, **v), VE, [CAL, NOC, UNI], []),
 'R1v': ('retratos', marca((0, 2.3), 0, 1.0, 400, 1500, 1.45, **v), VE, [F, DO], []), 'D1v': ('dinosaurio', marca((-1.9, 3.0), 0, .95, 330, 1560, 1.5, **v), VE, ['dinosaurio_noche'], []),
 'O1v': ('oficina', marca((-.1, 2.9), -8, 1.05, 420, 1500, 1.5, **v), VE, ['oficina_calida'], ['pared_cerca', 'pared_der']), 'B1v': ('deposito', marca((.1, 4.6), 9, .95, 360, 1520, 1.5, **v), VE, ['deposito_azul'], ['pared_cerca']),
 'C1v': ('vestibulo', marca((0, 9.9), 180, 1.05, 400, 1500, 1.45, **v), VE, ['calle_noche'], []) })
