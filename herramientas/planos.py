"""Escribe los planos de una escena larga en JSON para el sonido. Uso: <python de blender> herramientas/planos.py tres_segundos_largo SALIDA.json"""
import sys, os, json, importlib
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path[:0] = [R + '/produccion', R + '/personajes', R + '/produccion/escenas']; T = importlib.import_module(sys.argv[1]); import largo as G
json.dump(dict(dur=T.DUR, planos=[dict(l=p['l'], t=p['t'], d=p['d'], dibujo=bool(p.get('dibujo')), **{k: p[k] for k in ('n', 'na', 'golpe', 'gris') if k in p}) for p in G.PL]), open(sys.argv[2], 'w'))
