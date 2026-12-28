"""python3 tiempos.py <guion.json> <salida.json> [palabras.json]
Sin palabras.json: tiempos provisionales a 248 palabras/min. Con él: los reales medidos en la voz.
Arma también los bloques de letra: 1-4 palabras, uno de color en un bloque sí y otro no."""
import json, sys, re, unicodedata
G = json.load(open(sys.argv[1]))['lineas']; R = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
VACIAS = set('a al de del la las el los un una unos y o en con que se su sus me mi le les lo por para es era muy ni no yo si como tan pero'.split())
nor = lambda w: ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if c.isalnum())
L, t = [], 0.04
for i, l in enumerate(G):
    ws = l['t'].split()
    if R:
        r = R['lineas'][i]; ps = [dict(w=w, ini=a, fin=b) for w, (a, b) in zip(ws, r['palabras'])]; ini, fin = r['ini'], r['fin']
    else:
        ini = t; ps = []
        for w in ws:
            d = 0.075 * max(2, len(nor(w))) * 0.62 + 0.05; ps.append(dict(w=w, ini=round(t, 3), fin=round(t + d, 3))); t += d + (0.12 if w[-1] in '.,?!' else 0)
        fin = t; t += l.get('pausa', 0) + 0.06
    L.append(dict(id=l['id'], q=l['q'], t=l['t'], ini=round(ini, 3), fin=round(fin, 3), palabras=ps))
dur = round(R['dur'] if R else t + 0.3, 3); B = []; color = 0
for l in L:
    g = []
    def cierra():
        global color
        if not g: return
        pal = [re.sub(r'[.,;:]+$', '', p['w']) for p in g]; b = dict(a=round(g[0]['ini'], 3), b=round(g[-1]['fin'], 3), pal=pal, txt=' '.join(pal)); k = max(range(len(pal)), key=lambda j: (nor(pal[j]) not in VACIAS, len(nor(pal[j]))))
        if len(B) % 2 == 0: b['k'] = k; b['c'] = color % 7; color += 1
        else: b['k'] = -1
        B.append(b); g.clear()
    for p in l['palabras']:
        if g and (len(g) >= 4 or len(' '.join(x['w'] for x in g) + ' ' + p['w']) > 20): cierra()
        g.append(p)
        if p['w'][-1] in '.,?!:': cierra()
    cierra()
for a, b in zip(B, B[1:]):
    if b['a'] - a['b'] < 0.45: a['b'] = b['a']
    else: a['b'] = round(a['b'] + 0.18, 3)
json.dump(dict(dur=dur, lineas=L, bloques=B), open(sys.argv[2], 'w'), ensure_ascii=False)
print('dur', dur, 'palabras', sum(len(l['palabras']) for l in L), 'bloques', len(B))
