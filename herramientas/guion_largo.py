"""Pasa un guion escrito en texto a guion.json y GUION.md. Uso: python herramientas/guion_largo.py guion.txt CARPETA "Título"
Texto: '# escena | lugar' y luego una linea por frase: N|frase|emoción|imagen   (N narrador, X Xeno, S Sofía, M Mateo, B Bruno, A mamá)."""
import sys, json
Q = dict(N='narrador', X='xeno', S='sofia', M='mateo', B='bruno', A='mama'); NO = dict(narrador='Narrador', xeno='Xeno', sofia='Sofía', mateo='Mateo', bruno='Bruno', mama='Mamá')
L, n, t, es = [], {}, .2, ''; md = []
for l in open(sys.argv[1]):
    l = l.strip()
    if not l: continue
    if l[0] == '#': es, lu = [x.strip() for x in l[1:].split('|')]; t += .5 if L else 0; md += ['', f'## {es} — {int(t // 60)}:{int(t % 60):02d}', f'*{lu}*', '', '| Quién | Frase | Imagen |', '|---|---|---|']; continue
    q, tx, e, im = l.split('|'); q = Q[q]; n[q] = n.get(q, 0) + 1; L.append(dict(id=f'{q}{n[q]}', q=q, t=tx, e=e, seg=round(t, 2), escena=es, imagen=im)); md.append(f'| {NO[q]} | {tx} | {im} |'); t += max(.6, len(tx.split()) / 3.0) + .5
W = sum(len(x['t'].split()) for x in L); json.dump(dict(titulo=sys.argv[3], dur_estimada=round(t), lineas=L), open(sys.argv[2] + '/guion.json', 'w'), ensure_ascii=False, indent=1)
cab = open(sys.argv[2] + '/premisa.md').read() if __import__('os').path.exists(sys.argv[2] + '/premisa.md') else ''
open(sys.argv[2] + '/GUION.md', 'w').write(f'# {sys.argv[3]}\n\n**Duración estimada:** {int(t // 60)}:{int(t % 60):02d} · {W} palabras · {len(L)} líneas. Manda la voz real.\n{cab}' + '\n'.join(md) + '\n'); print(W, 'palabras', len(L), 'lineas', round(t), 's', n)
