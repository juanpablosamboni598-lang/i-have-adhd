"""Keyframes: cualquier valor numérico (o vector) puede ser fijo o animado.

Formato animado: [[t, valor, curva], [t, valor, curva], ...]  (t en segundos, local a la capa)
La curva del keyframe i rige el tramo i → i+1. Curvas: lin, ease (entrada+salida),
in, out, hold (salto al final del tramo), back (sobrepasa y vuelve).
"""
import math

CURVAS = {
    'lin': lambda u: u,
    'ease': lambda u: 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2,
    'in': lambda u: u ** 3,
    'out': lambda u: 1 - (1 - u) ** 3,
    'hold': lambda u: 0.0,
    'back': lambda u: 1 + 2.70158 * (u - 1) ** 3 + 1.70158 * (u - 1) ** 2,
}


def es_animado(v):
    return isinstance(v, list) and len(v) > 0 and isinstance(v[0], list) and len(v[0]) >= 2 and isinstance(v[0][0], (int, float))


def _mix(a, b, u):
    if isinstance(a, (list, tuple)): return [x + (y - x) * u for x, y in zip(a, b)]
    return a + (b - a) * u


def val(v, t):
    """Valor de v en el tiempo local t."""
    if not es_animado(v): return v
    if t <= v[0][0]: return v[0][1]
    if t >= v[-1][0]: return v[-1][1]
    for k in range(len(v) - 1):
        t0, a = v[k][0], v[k][1]; t1, b = v[k + 1][0], v[k + 1][1]
        if t0 <= t <= t1:
            u = (t - t0) / max(t1 - t0, 1e-9)
            c = v[k][2] if len(v[k]) > 2 else 'ease'
            return _mix(a, b, CURVAS[c](u))
    return v[-1][1]


def rango(v, n=64, t0=0.0, t1=1.0):
    """(mín, máx) de un valor escalar animado, muestreado (útil para reservar resolución)."""
    if not es_animado(v): return v, v
    ts = [t0 + (t1 - t0) * i / (n - 1) for i in range(n)] + [k[0] for k in v]
    xs = [val(v, t) for t in ts]
    return min(xs), max(xs)
