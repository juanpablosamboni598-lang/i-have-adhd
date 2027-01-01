"""Subtítulos con el formato medido: bloques de 1 a 4 palabras, uno sí y otro no con palabra de color, sin animación. Saca PNG + lista para ffmpeg.
Uso: python subtitulos.py <tiempos.json> <carpeta> [alturas.json {"linea": 0.78}]"""
import sys, json, os, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
from dibujos import letra
T = json.load(open(sys.argv[1])); O = sys.argv[2]; os.makedirs(O, exist_ok=True); AL = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
RU = ['#FDCE32', '#FF8F2A', '#56C658', '#62C4FC', '#C484FD', '#FF453F', '#FF77B0']; MENOS = set('en este si te y se le que su era de el la los las no él por a mí me soy es mi con un una ni le lo al del más yo fui dijo dije ha va para qué'.split()); B, c = [], 0
FIJO = {'#FF453F': 'roja rojas rojo', '#56C658': 'verde verdes', '#62C4FC': 'azul azules', '#FDCE32': 'dorada doradas'}; FIJO = {w: k for k, v in FIJO.items() for w in v.split()} # la palabra que nombra un color va en ese color
def parte(P):
    """Corta una frase en bloques parejos: ni palabras sueltas ni un "de" colgando al final."""
    n = len(P); mejor = [(0, 0)] + [(1e9, 0)]*n; W = [p[2] for p in P]
    for j in range(1, n+1):
        for i in range(max(0, j-4), j):
            tx = ' '.join(W[i:j]); c = 3 + max(0, len(tx)-13)**2/3 + max(0, 8-len(tx))**1.5/3 + (200 if len(tx) > 20 else 0); fin = re.sub(r'\W', '', W[j-1].lower())
            if j < n and fin in MENOS: c += 9
            if j - i == 1 and n > 1 and len(tx) < 8: c += 7
            if mejor[i][0] + c < mejor[j][0]: mejor[j] = (mejor[i][0] + c, i)
    R = []; j = n
    while j: i = mejor[j][1]; R.insert(0, P[i:j]); j = i
    return R
for k, l in T['lineas'].items():
    g = []
    for p in l['palabras']:
        g.append(p)
        if re.search(r'[.,?!]$', p[2]) and not (len(g) == 1 and len(p[2]) < 4 and p[2].endswith(',')): B += [(k, x) for x in parte(g)]; g = []
    if g: B += [(k, x) for x in parte(g)]
for i, (k, g) in enumerate(B): # el bloque dura hasta el siguiente si no hay pausa
    a = 0 if i == 0 else g[0][0]; b = min(B[i+1][1][0][0], g[-1][1] + .35) if i+1 < len(B) else g[-1][1] + .25; I = Image.new('RGBA', (1080, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(I); W = [re.sub(r'(?<=.)\.$', '', x[2]) for x in g]; t = 74
    while d.textlength(' '.join(W), font=letra(t, 800)) > 690: t -= 2
    f = letra(t, 800); x = 540 - d.textlength(' '.join(W), font=f)/2; col = None
    if i % 2 == 0: j = max(range(len(W)), key=lambda q: (re.sub(r'\W', '', W[q].lower()) not in MENOS, len(W[q]), q)); col = RU[c % 7]; c += 1
    for q, w in enumerate(W):
        if re.sub(r'\W', '', w.lower()) in FIJO: j, col = q, FIJO[re.sub(r'\W', '', w.lower())]
    for q, w in enumerate(W): d.text((x, 80), w, font=f, fill=col if col and q == j else '#FFFFFF', anchor='lm', stroke_width=7, stroke_fill='#000000'); x += d.textlength(w + ' ', font=f)
    I.save(f'{O}/s{i:03d}.png'); B[i] = dict(png=f's{i:03d}.png', a=round(a, 3), b=round(b, 3), y=int(1920*AL.get(k, .765)) - 80, t=' '.join(W))
json.dump(B, open(f'{O}/bloques.json', 'w'), ensure_ascii=False); print(len(B), 'bloques', [b['t'] for b in B][:12])
