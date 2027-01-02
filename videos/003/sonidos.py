"""Uso: python sonidos.py <carpeta voces> <salida.wav>"""
import sys, os, json, csv; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/../../motor')
from sonido import *
T = json.load(open(AQ + '/tiempos.json')); L = T['lineas']; D = T['dur']; VO, OUT = sys.argv[1:3]; SFX = os.environ.get('SFX', '/home/user/i-have-adhd/assets/sfx')
I = lambda l, w=0, d=0: (L[l]['palabras'][w][0] if w else L[l]['ini']) + d
n = int(D*SR); voz, E = np.zeros(n), np.zeros(n)
for k, l in L.items(): y, _ = sf.read(f'{VO}/{k}.wav'); pon(voz, y, l['ini'], {'xeno': 0, 'nico': -4}.get(l['quien'], -1))
usa = {}
def S(t, f, db, d=None, vel=1): usa[f] = 1; pon(E, archivo(f'{SFX}/{f}.mp3', d, vel), t, db)
e = lambda t, y, db: pon(E, y, t, db)
F = L['j1']['fin']
# los tres golpes en la puerta son la firma: rápidos en la comedia, lentos con el viejito
e(.02, tocan(2, .13), -12); S(.30, 'cartoon-comedia/cartoon-pop-01', -22, .4); S(I('a2') + .15, 'ui-pops-clicks/ready-pop-01', -26, .4)
t = I('a4'); S(t + .05, 'impactos/body-fall-01', -22, .5); S(I('a4', 2), 'multitud/crowd-laughter-22', -27, 1.5); S(I('a4', 5), 'cartoon-comedia/cartoon-run-01', -26, .9)
e(I('b2') + .25, tocan(3, .17), -10); S(I('b3') + .05, 'fuego-electricidad/gentle-fire-crackling-01', -27, 1.6); S(I('b4', 3), 'fuego-electricidad/fire-electric-whoosh-flame-36', -29, .8)
e(I('c2') + .06, tocan(3, .15), -10); e(I('c2', 1) + .10, cuac(), -14); e(I('c3', 3) + .40, cuac(.16, 520), -13); e(I('c3', 3) + .62, cuac(.20, 470), -13)
S(I('d1', 1), 'ui-pops-clicks/ui-drag-04', -25, .7); e(I('d2') + .02, tocan(3, .14), -9); e(I('d3') + .30, toc(95), -13)
for i in range(5): S(I('e1') + .25 + .42*i, 'humanos/apple-bite-01', -30, .3, .9 + .07*i)
for i in range(4): S(I('e2') + .1 + .36*i, 'humanos/apple-bite-01', -28, .3, 1 + .08*i)
e(I('e3') + .02, toc(120), -15); e(I('e3b') + .02, toc(105), -15); e(I('e3b') + .25, cuac(.14, 560), -18); S(I('e4') + .35, 'ui-pops-clicks/ready-pop-01', -27, .4)
e(I('f1', 1) + .06, tocan(3, .46, 140), -13); S(I('f1', 3), 'ambiente/night-ambience-01', -28, I('f7') - I('f1', 3))
S(I('g1'), 'pasos/footsteps-stone-01', -26, I('g2') - I('g1')); S(I('g1') + .2, 'animales/animal-bird-03', -31, 1.6)
t = I('g2'); S(t, 'transiciones-whoosh/short-video-whoosh-01', -25, .5); S(t + .40, 'impactos/body-fall-01', -16, .7); S(t + .75, 'multitud/crowd-ooh-01', -28, 1.0)
t = I('g3'); S(t, 'transiciones-whoosh/short-video-whoosh-01', -26, .6, .8); [e(t + .7 + .17*i, toc(210 + 40*i), -19) for i in range(4)]; S(I('g3', 7) + .1, 'agua/water-plop-01', -19, .5)
S(I('g4'), 'multitud/crowd-laughter-22', -23, I('g5') - I('g4') + .1)
[e(I('h1') + .05 + .08*i, nota(hz(m), 1.4, 'caja'), -14) for i, m in enumerate((72, 76, 79))]; S(I('h4', 1) + .15, 'humanos/apple-bite-01', -24, .35, .85)
[e(I('i2') + .05 + .08*i, nota(hz(m), 1.5, 'caja'), -13) for i, m in enumerate((76, 81, 84))]; [e(I('i4', 6) + .05 + .08*i, nota(hz(m), 1.5, 'caja'), -14) for i, m in enumerate((79, 84, 88))]
S(F + .70, 'cartoon-comedia/cartoon-boing-01', -25, .6); e(F + .95, cuac(.20, 500), -12)
M = musica(D, [(0, I('a4') - .05, 'travieso'), (I('b1'), I('c2') - .05, 'travieso'), (I('c2', 1), I('d2') - .05, 'feliz'), (I('d3'), I('f1') - .05, 'feliz'), (I('f2'), I('f7'), 'triste'), (I('g1'), I('g2', 2) if len(L['g2']['palabras']) > 2 else I('g2'), 'feliz'), (I('g3'), I('g5') - .1, 'travieso'), (I('h1'), I('i4'), 'triste'), (I('i4'), F + .5, 'feliz')])
mezcla(voz, M, E, OUT, mus_db=-19, efe_db=-6, bajones=[(I('g5'), L['g5']['fin'] + .1)]); w = csv.writer(open(AQ + '/licencias.csv', 'w')); w.writerow(['archivo', 'titulo', 'licencia', 'fuente', 'url']); R = {r['archivo']: r for r in csv.DictReader(open(SFX + '/MANIFEST.csv'))}
for f in usa: r = R.get(f + '.mp3', {}); w.writerow([f, r.get('titulo'), r.get('licencia'), r.get('fuente'), r.get('url')])
for x in (['música, golpes y pato', 'síntesis propia (motor/sonido.py)', 'propia'], ['voz de Marco', 'narración con su voz', 'permiso grabado para jxseng y Quatoom', 'el dueño'], ['voces del viejito y de Nico', 'inventadas desde una descripción', 'propia'], ['Montserrat', 'tipografía', 'OFL', 'Google Fonts']): w.writerow(x + ['']*(5 - len(x)))
print('mezcla', round(D, 2), 's', len(usa), 'archivos CC0', [f for f in usa if f + '.mp3' not in R])
