"""Ordena las voces limpias y escribe tiempos.json. Uso: python largos/cinco_mentiras/tiempos.py CARPETA_VOZ   (wavs <id>.wav ya limpios)"""
import json, sys, os, soundfile as sf
A = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(A + '/guion.json'))['lineas']; n = lambda *k: [f'narrador{i}' for i in k]
# silencio ANTES de cada frase (s); lo normal es .40, o .32 si cambia quien habla
H = {**dict.fromkeys(n(5, 14, 24, 28, 31, 37, 47), .55), **dict.fromkeys(n(7, 12, 20, 29, 35, 39, 54, 56), .85), 'bruno2': .6, 'xeno2': .75, 'mateo3': 1.5, 'sofia1': .7, 'mama1': .7, 'xeno3': .6, 'narrador25': .5, 'sofia2': .6, 'sofia3': .5, 'sofia4': .5, 'mama3': .5, 'xeno5': .6, 'xeno6': 1.1, 'narrador48': 1.0, 'narrador29': 1.2, 'narrador49': .5, 'bruno4': .7, 'bruno5': .7, 'xeno7': .75, 'mateo5': .6, 'mama4': .7, 'xeno9': .6, 'sofia5': .6, 'sofia6': .45, 'narrador57': .9, 'narrador58': .55, 'xeno10': .8, 'narrador59': .8, 'narrador60': .6}
t, T, q = .15, {}, None
for i, l in enumerate(L):
    d = sf.info(f'{sys.argv[1]}/{l["id"]}.wav').duration; t += 0 if not i else H.get(l['id'], .40 if l['q'] == q else .32); T[l['id']] = [round(t, 2), round(t + d, 2)]; t += d; q = l['q']
json.dump(T, open(A + '/tiempos.json', 'w'), indent=0); w = sum(len(l['t'].split()) for l in L); print(f'{t:.1f} s, {w / t * 60:.0f} palabras/min')
