"""Uso: python sonidos.py <carpeta voces> <salida.wav>"""
import sys, os, json, csv; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/../../motor')
from sonido import *
T = json.load(open(AQ + '/tiempos.json')); L = T['lineas']; D = T['dur']; VO, OUT = sys.argv[1:3]; SFX = os.environ.get('SFX', '/home/user/i-have-adhd/assets/sfx')
I = lambda l, w=0, d=0: (L[l]['palabras'][w][0] if w else L[l]['ini']) + d
n = int(D*SR); voz, E = np.zeros(n), np.zeros(n)
for k, l in L.items(): y, _ = sf.read(f'{VO}/{k}.wav'); pon(voz, y, l['ini'], 0 if l['quien'] == 'xeno' else -1)
usa = {}
def S(t, f, db, d=None, vel=1): usa[f] = 1; pon(E, archivo(f'{SFX}/{f}.mp3', d, vel), t, db)
c = lambda t, db=-14, **k: pon(E, canica_s(**k), t, db)
F = L['h2']['fin'] + .15; d3 = I('d4') - I('d3'); h1 = I('h2') - I('h1')
# la canica que rebota es la firma: suena cada vez que alguien olvida algo
c(.66, -11); c(1.47, -18, f=3000); c(I('a1', 6) + .55, -9, f=1900)
S(I('a2'), 'foley/keys-jingling-01', -25, 1.1); c(I('a2', 6) + .65, -11)
S(I('a3') + .4, 'multitud/crowd-cheer-43', -31, 1.2); t = I('a3', 7); pon(E, muchas(1.5, 90), t - .1, -14); S(t + .35, 'multitud/crowd-ooh-01', -29, 1.2); [S(t + q, 'impactos/body-fall-01', -25, .5, v) for q, v in ((.55, 1), (.75, 1.15), (.9, .9))]
S(I('b1'), 'pasos/footsteps-stone-01', -28, 1.4); c(I('b1', 4) + 1.0, -20, n=3); S(I('b2') + .05, 'ui-pops-clicks/ready-pop-01', -24, .4)
for l, w in (('b3', 0), ('b3', 4)): S(I(l, w), 'vidrio/glass-clink-01', -24, .5)
for i in (.1, .22, .34): S(I('b3', 4) + i, 'vidrio/glass-clink-01', -28, .4, 1 + i)
c(I('c1') + .15, -10, oro=True, n=4); S(I('c1', 6), 'puertas/door-open-01', -25, .8)
for i in range(3): c(I('c2') + .12 + .16*i, -15, f=2500 + 200*i, n=3, oro=i == 2)
pon(E, muchas(.8, 40, False), I('c2', 5), -18)
pon(E, muchas(1.0, 40, False), I('c4') + 1.2, -18); [pon(E, nota(hz(m), .8, 'caja'), I('c4') + .95 + .06*i, -18) for i, m in enumerate((72, 76, 79, 84, 88))]
for w in (0, 3, 5): S(I('c5', w), 'vidrio/glass-clink-01', -20, .5, .85); pon(E, muchas(.35, 60, False), I('c5', w), -20)
S(I('d2'), 'casa-cocina/sand-pour-01', -25, I('d3') - I('d2')); S(I('d3'), 'ambiente/night-ambience-01', -29, d3 + (I('e1') - I('d4'))); c(I('d3') + .75, -17, oro=True, f=2500)
S(I('e1', 5) - .1, 'puertas/door-creak-01', -24, .9)
c(I('e4') - .12, -7, oro=True, f=2300, salto=.3, n=6)
S(I('f1'), 'pasos/footsteps-concrete-03', -22, L['f1']['fin'] - I('f1') + .1, 1.35)
for l, w in (('f2', 2), ('f3', 4), ('f3', 7)): [pon(E, nota(hz(m), 1.3, 'caja'), I(l, w) + .07*i, -14) for i, m in enumerate((76, 81, 84))]
S(I('g1'), 'vidrio/glass-clink-01', -25, .5); S(I('g1') + .3, 'vidrio/glass-clink-01', -27, .5, 1.2)
[c(I('g4') + .75 + .40*i, -15, f=2400 + 150*i, oro=i == 0) for i in range(3)]; c(I('g5') + 1.2, -22, n=2)
c(I('h1') + h1*.42 + .77, -13, n=1); S(I('h1'), 'animales/animal-bird-03', -31, 2.2)
S(F, 'cartoon-comedia/cartoon-eye-blink-01', -24, .5); S(F + .55, 'exito-feedback/feedback-fail-04', -25, 1.0)
M = musica(D, [(0, I('b1'), 'travieso'), (I('b1'), I('c1') - .1, 'travieso'), (I('c1'), I('d1') - .05, 'feliz'), (I('d1'), I('e1') - .1, 'travieso'), (I('f1'), I('f2'), 'tenso'), (I('f2') + .1, I('h1') - .25, 'triste'), (I('h1'), F, 'travieso')])
mezcla(voz, M, E, OUT, mus_db=-20.5, efe_db=-6); w = csv.writer(open(AQ + '/licencias.csv', 'w')); w.writerow(['archivo', 'titulo', 'licencia', 'fuente', 'url']); R = {r['archivo']: r for r in csv.DictReader(open(SFX + '/MANIFEST.csv'))}
for f in usa: r = R.get(f + '.mp3', {}); w.writerow([f, r.get('titulo'), r.get('licencia'), r.get('fuente'), r.get('url')])
for x in (['música y canicas', 'síntesis propia (motor/sonido.py)', 'propia'], ['voz de Marco', 'narración con su voz', 'permiso grabado para jxseng y Quatoom', 'el dueño'], ['voces de Nina y de la abuela', 'inventadas desde una descripción', 'propia'], ['Montserrat', 'tipografía', 'OFL', 'Google Fonts']): w.writerow(x + ['']*(5 - len(x)))
print('mezcla', round(D, 2), 's', len(usa), 'archivos CC0')
