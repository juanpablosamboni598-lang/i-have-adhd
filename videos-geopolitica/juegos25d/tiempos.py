"""Calcula <v>_tiempos.json desde las voces. Uso: python tiempos.py <v> <carpeta voces> '[["a",0.15,["a1","a2"],0.25,0.4], ["c",0,[],0,5.0]]'
Cada plano: [nombre, espera inicial, voces en orden, pausa entre voces, cola final]. Sin voces, la cola es la duración."""
import sys, json, soundfile as sf
V, D, L = sys.argv[1], sys.argv[2], json.loads(sys.argv[3]); P, Z = [], []
for n, a, ids, g, z in L:
    t = a
    for i, k in enumerate(ids):
        t += g if i else 0; Z.append([n, round(t, 2), k, -4]); t += sf.info(f'{D}/{k}.wav').duration
    P.append([n, round(t + z, 1)])
json.dump(dict(planos=P, voces=Z), open(f'{V}_tiempos.json', 'w')); print(sum(p[1] for p in P), P)
