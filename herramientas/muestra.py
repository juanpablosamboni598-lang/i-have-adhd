"""Hoja de cuadros sueltos de una escena larga, para revisar planos sin rendir el video (un solo proceso, 2 capas como el final).
Uso: <python de blender> herramientas/muestra.py produccion/escenas/X.py SALIDA.jpg [--planos=0-20 | --t=1.2,3.4] [--pct=25] [--col=4] [--en=.5]   cada plano se mira en la fraccion `en` de su duracion"""
import sys, os, importlib.util, tempfile
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path[:0] = [R + '/produccion', R + '/personajes']; a = [x for x in sys.argv[1:] if x[:2] != '--']; o = dict(x[2:].split('=') for x in sys.argv[1:] if x[:2] == '--')
import bpy; from base import rinde, Malla; from PIL import Image, ImageDraw; import largo as G
s = importlib.util.spec_from_file_location('escena_', a[0]); M = importlib.util.module_from_spec(s); s.loader.exec_module(M); pct = int(o.get('pct', 25)); E = M.prepara(4); F = set(map(id, E['fondo'])); S = bpy.context.scene; S.render.threads_mode = 'AUTO'; en = [float(x) for x in o.get('en', '.5').split(',')]
if 't' in o: T = [float(x) for x in o['t'].split(',')]
else: i, j = (list(map(int, o.get('planos', f'0-{len(G.PL) - 1}').split('-'))) * 2)[:2]; T = [p['t'] + p['d'] * e for p in G.PL[i:j + 1] for e in en]
L, d = [], tempfile.mkdtemp()
for t in T:
    k, p, u, _ = G.donde(t); W, H = M.ANCHO * pct // 100, M.ALTO * pct // 100
    if M.plano_dibujo(t): im = M.acabado(Image.new('RGBA', (W, H)), None, t)
    else:
        M.cuadro(E, t); C = []
        for capa in ('gente', 'fondo'):
            for x in Malla.todas: x.o.visible_camera = (id(x) in F) == (capa == 'fondo')
            S.render.film_transparent = capa == 'gente'; S.cycles.samples = 4 if capa == 'gente' else 2; f = f'{d}/{capa}.png'; rinde(f, pct); C.append(Image.open(f).copy())
        im = M.acabado(C[0], C[1], t)
    ImageDraw.Draw(im).text((6, 4), f"{k} {p['l']} {t:.1f}s", fill='#FFFF00', stroke_width=2, stroke_fill='#000000'); L.append(im.convert('RGB'))
c = int(o.get('col', 4)); w, h = L[0].size; I = Image.new('RGB', (w * c, h * -(-len(L) // c)))
for i, x in enumerate(L): I.paste(x, (i % c * w, i // c * h))
I.save(a[1], quality=88); print(a[1], len(L), I.size)
