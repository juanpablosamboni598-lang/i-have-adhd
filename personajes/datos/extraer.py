"""Convierte los datos CC0 de MakeHuman (repo makehumancommunity/mpfb2) en humano.npz.
Uso (solo si hay que regenerar): python extraer.py RUTA/mpfb2/src/mpfb/data
Guarda malla base, UV, esqueleto, pesos y los morphs elegidos."""
import sys, json, gzip, glob, os, re
import numpy as np
D = sys.argv[1]; AQ = os.path.dirname(os.path.abspath(__file__))
V, VT, F, FT, G, grupos, g = [], [], [], [], [], [], -1
for l in open(f'{D}/3dobjs/base.obj'):
    p = l.split()
    if not p: continue
    if p[0] == 'v': V.append([float(x) for x in p[1:4]])
    elif p[0] == 'vt': VT.append([float(x) for x in p[1:3]])
    elif p[0] == 'g':
        if p[1] not in grupos: grupos.append(p[1])
        g = grupos.index(p[1])
    elif p[0] == 'f':
        a = [t.split('/') for t in p[1:]]
        q = [int(t[0]) - 1 for t in a]; u = [int(t[1]) - 1 for t in a]
        F.append((q + [-1])[:4]); FT.append((u + [-1])[:4]); G.append(g)
eje = lambda a: np.stack([a[..., 0], -a[..., 2], a[..., 1]], -1) * .1   # decimetros Y arriba -> metros Z arriba, mira a -Y
ESC = 4e4
sal = dict(V=eje(np.array(V, np.float32)), VT=np.array(VT, np.float32), F=np.array(F, np.int32), FT=np.array(FT, np.int32),
           G=np.array(G, np.int16), grupos=np.array(grupos))
rig = json.load(open(f'{D}/rigs/standard/rig.default.json')); rig = rig.get('bones', rig)
pes = json.load(open(f'{D}/rigs/standard/weights.default.json'))['weights']
nom = list(rig); sal['huesos'] = np.array(nom)
sal['padre'] = np.array([nom.index(rig[b]['parent']) if rig[b]['parent'] else -1 for b in nom])
sal['cab'] = np.array([json.dumps({k: v for k, v in rig[b]['head'].items() if k != 'default_position'}) for b in nom])
sal['cola'] = np.array([json.dumps({k: v for k, v in rig[b]['tail'].items() if k != 'default_position'}) for b in nom])
wi, wb, ww = [], [], []
for b, l in pes.items():
    for i, w in l: wi.append(i); wb.append(nom.index(b)); ww.append(w)
sal.update(wi=np.array(wi, np.int32), wb=np.array(wb, np.int16), ww=np.array(ww, np.float32))
quiero = [r'macrodetails/(asian|african|caucasian)-(female|male)-(child|young|old)\.',
          r'macrodetails/universal-(female|male)-(child|young|old)-averagemuscle-(average|max|min)weight\.',
          r'expression/units/caucasian/', r'^head/', r'^eyes/', r'^mouth/', r'^nose/', r'^chin/', r'^cheek/', r'^eyebrows/', r'^neck/(neck|measure)',
          r'^hands/', r'^ears/', r'^forehead/', r'^torso/(torso-scale|measure|torso-v)', r'^stomach/', r'^hip', r'^arms/.*(scale|measure)', r'^legs/.*(scale|measure)']
ti, td, tn, tp = [], [], [], [0]
for f in sorted(glob.glob(f'{D}/targets/**/*.target.gz', recursive=True)):
    r = os.path.relpath(f, f'{D}/targets')
    if not any(re.search(q, r) for q in quiero): continue
    I, X = [], []
    for l in gzip.open(f, 'rt'):
        p = l.split()
        if len(p) == 4 and p[0] != '#': I.append(int(p[0])); X.append([float(x) for x in p[1:]])
    if not I: continue
    ti.append(np.array(I, np.uint16)); td.append((eje(np.array(X)) * ESC).round().astype(np.int16)); tn.append(r.replace('.target.gz', '')); tp.append(tp[-1] + len(I))
sal.update(ti=np.concatenate(ti), td=np.concatenate(td), tn=np.array(tn), tp=np.array(tp))
np.savez_compressed(f'{AQ}/humano.npz', **sal); print(len(tn), os.path.getsize(f'{AQ}/humano.npz') / 1e6, 'MB', len(V))
