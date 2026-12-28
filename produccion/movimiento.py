"""Curvas y gestos con las medidas de analisis/guia_estilo.md (30 fps). Todo es funcion pura del tiempo t en segundos."""
import math, random
FPS = 30
def lerp(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b)) if hasattr(a, '__len__') else a + (b - a) * k
def suave(t, a, b):
    """0 antes de a, 1 despues de b, entrada y salida suaves"""
    k = min(1, max(0, (t - a) / max(1e-6, b - a))); return k * k * (3 - 2 * k)
def gesto(t, t0, dur=15 / FPS, carga=3 / FPS, rebasa=.03, asienta=8 / FPS):
    """0 -> 1 con anticipacion (va un poco hacia atras), rebase pequeno y asiento. Golpe: dur=3-6 cuadros. Gesto: 12-18."""
    if t < t0: return 0.
    if t < t0 + carga: return -.06 * math.sin(math.pi / 2 * (t - t0) / carga)
    u = (t - t0 - carga) / dur
    if u < 1: k = 1 - (1 - u) ** 3; return -.06 + (1.06 + rebasa) * k
    v = min(1, (t - t0 - carga - dur) / asienta); return 1 + rebasa * (1 - v) ** 2
def respira(t, fase=0., cada=3.2): return math.sin(2 * math.pi * t / cada + fase)
def parpadeo(t, semilla=1, cada=(2.2, 4.5)):
    """factor de apertura 1..0 (multiplica `ab`). Parpadeo de 5 cuadros: medio, cerrado, cerrado, cerrado, medio"""
    r = random.Random(semilla); q = r.uniform(.4, cada[1])
    while q < t + 1:
        c = int(round((t - q) * FPS))
        if 0 <= c < 5: return (.5, 0, 0, 0, .5)[c]
        q += r.uniform(*cada)
    return 1.
def boca(t, tramos, callada='raya', abierta='abierta', semilla=3):
    """tramos = [(t0, t1)] donde el personaje habla (del analisis de su voz). Alterna abierta/cerrada cada 2-4 cuadros"""
    for a, b in tramos:
        if a <= t < b:
            r = random.Random(semilla + int(a * 1000)); q = a; ab = True
            while True:
                q += r.choice((2, 3, 3, 4)) / FPS
                if t < q: return abierta if ab else callada
                ab = not ab
    return callada
def habla(t, tramos, grados=(0, 7, 14, 5, 11), semilla=5):
    """grados de `mandibula` para Mateo, Bruno y la mama; cambia cada 2-3 cuadros, con paso intermedio"""
    for a, b in tramos:
        if a <= t < b: i = int((t - a) * FPS / 2.5); r = random.Random(semilla + i); s = random.Random(semilla + i + 1); k = ((t - a) * FPS / 2.5) % 1; return lerp(r.choice(grados), s.choice(grados), k)
    return 0.
def arrastre(f, t, retraso=.16, fuerza=.10, tope=.22):
    """lo que cuelga (pelo, cordones) llega tarde: f(t) = posicion (x, y) de lo que lo lleva; devuelve el empuje de la punta"""
    a, b, c = f(t), f(t - retraso), f(t - 2 * retraso); q = lambda i: max(-tope, min(tope, -((a[i] - b[i]) * 1.2 + (b[i] - c[i]) * .5) * fuerza / .10)); return q(0), q(1)
def camina(p, P, t, raiz, paso=.30, cada=.56, sube=.10, fase=0.):
    """piernas y brazos de caminata hacia la camara. cada = segundos por ciclo de 2 pasos. Devuelve cuanto baja la cadera"""
    for l, f in (('L', 0), ('R', math.pi)):
        a = 2 * math.pi * t / cada + fase + f; p.pierna(P, l, (-.03, paso * math.cos(a) * .5, sube * max(0, math.sin(-a))), 6, raiz)
        k = -math.cos(a); p.brazo(P, l, (.12, .10 + .34 * k, -.93 + .08 * abs(k)), (.4, -.9, 0), (.05, .3 + .3 * k, -1), (-1, -.1, 0), 'relajada', raiz)
    return .014 * math.cos(4 * math.pi * t / cada + 2 * fase)
def empuje(t, t0, t1, por_seg=.05):
    """factor de distancia de camara: se acerca por_seg (3-7 %/s) con arranque y frenada suaves"""
    return 1 / (1 + por_seg * (t1 - t0) * suave(t, t0, t1))
