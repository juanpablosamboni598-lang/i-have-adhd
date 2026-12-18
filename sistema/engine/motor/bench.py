#!/usr/bin/env python3
"""Benchmark del compositor: cuadros/s y diferencia de píxel entre dos implementaciones.
  python3 bench.py timeline.json [modulo_a modulo_b] [--n 30 --desde 1.5]"""
import sys, time, json, importlib, argparse, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def correr(mod, tl, ts):
    C = importlib.import_module(mod).Compositor
    c = C(tl.get('ancho', 1080), tl.get('alto', 1920), tl['capas'], fps=tl.get('fps', 30), K=tl.get('ancho', 1080) / 1080, fondo=tl.get('fondo'))
    c.render(ts[0]); t0 = time.time(); fr = [c.render(t) for t in ts]; dt = time.time() - t0; c.cerrar()
    return fr, len(ts) / dt

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('timeline'); ap.add_argument('mods', nargs='*', default=['compositor'])
    ap.add_argument('--n', type=int, default=30); ap.add_argument('--desde', type=float, default=1.5)
    a = ap.parse_args(); tl = json.load(open(a.timeline)); fps = tl.get('fps', 30)
    ts = [a.desde + i / fps for i in range(a.n)]; res = {}
    for m in a.mods:
        fr, cps = correr(m, tl, ts); res[m] = fr; print(f'{m}: {cps:.2f} cuadros/s')
    if len(a.mods) == 2:
        d = [np.abs(x.astype(int) - y.astype(int)) for x, y in zip(res[a.mods[0]], res[a.mods[1]])]
        print(f'diferencia de píxel: media {np.mean([x.mean() for x in d]):.3f}, p99.9 {np.percentile(np.concatenate([x.ravel() for x in d]), 99.9):.0f}, máx {max(x.max() for x in d)}')
