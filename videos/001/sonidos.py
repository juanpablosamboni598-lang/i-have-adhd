"""Uso: python sonidos.py <carpeta voces> <salida.wav>"""
import sys, os, json, csv; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/../../motor')
from sonido import *
T = json.load(open(AQ + '/tiempos.json')); L = T['lineas']; D = T['dur']; VO, OUT = sys.argv[1:3]; SFX = os.environ.get('SFX', '/home/user/i-have-adhd/assets/sfx')
I = lambda l, w=0, d=0: (L[l]['palabras'][w][0] if w else L[l]['ini']) + d
n = int(D*SR); voz, E = np.zeros(n), np.zeros(n)
for k, l in L.items(): y, _ = sf.read(f'{VO}/{k}.wav'); pon(voz, y, l['ini'], 0 if l['quien'] == 'xeno' else -1)
usa = {}
def S(t, f, db, d=None, vel=1): usa[f] = 1; pon(E, archivo(f'{SFX}/{f}.mp3', d, vel), t, db)
def lu(a, b, f=1, db=-17): pon(E, lluvia(max(.3, b-a), f), a, db+6)
F = L['h2']['fin'] + .3
# la firma de la nube marca cada mentira, de inicio a fin
pon(E, firma(), .02, -15); lu(0, I('a2'), 1, -19); S(.35, 'multitud/crowd-laughter-22', -31, 1.6)
t = I('a2', 4); pon(E, firma(), t + .1, -13); lu(t + .4, I('a3'), 1.2)
t = I('a3', 7); pon(E, trueno(1.2), t, -22); lu(t, I('b1'), 1.4)
S(I('b1'), 'animales/animal-bird-03', -30, 2.4)
t = I('b2') + .1; pon(E, firma(), t, -21); lu(t + 1.1, I('b3'), .8, -23)
lu(I('b3'), I('b5'), 1, -20); lu(I('b5'), I('c1'), 1, -23); S(I('b5'), 'multitud/angry-crowd-01', -33, 1.4)
S(I('c1'), 'papel-tela/paper-fabric-card-flip-06', -21, .5); S(I('c1', 2), 'vidrio/glass-shatter-01', -21, 1.5); S(I('c2'), 'transiciones-whoosh/dun-dun-dun-01', -25, 1.5)
t = I('c5'); pon(E, firma(), t, -11); pon(E, trueno(1.8), t + .1, -18); lu(t + .2, I('c6'), 1.8, -14); S(t + .25, 'multitud/crowd-ooh-01', -30, 1.5); lu(I('c6'), I('d1'), 1, -23)
t = I('d1', 5) + .62; S(t, 'impactos/growth-8a240c2d666bd9242d41a6c3-retry', -20, .7); lu(I('d1', 5), I('d2'), 1, -23)
for l in ('e1', 'e4', 'e7'): S(I(l), 'papel-tela/paper-fabric-card-flip-06', -21, .5)
for l in ('e3', 'e6'): pon(E, firma(), I(l), -12); lu(I(l) + .15, L[l]['fin'] + .1, 1.2, -17)
t = I('e9'); pon(E, firma(), t, -13); S(t + .05, 'agua/flood-water-rush-01', -22, L['e9']['fin'] - t + .1)
S(I('f1') - .4, 'suspenso/horror-heartbeat-34', -23, 1.9)
S(I('f2') + .28, 'impactos/growth-8a240c2d666bd9242d41a6c3-retry', -23, .4, 1.5); S(I('f2', 2) + .2, 'vidrio/glass-shatter-01', -20, 1.0)
pon(E, firma(), I('f3'), -17); pon(E, firma(), I('f3', 5), -17); pon(E, trueno(2.2), I('f3b'), -23); t = I('f5'); S(I('f4'), 'transiciones-whoosh/short-video-whoosh-01', -27, .6); pon(E, firma(), t + .5, -14); lu(t + .55, I('f6'), 1.5, -18); lu(I('f6', 3), I('g1'), .8, -25)
lu(I('g1'), I('g1', 5), 1, -23); S(I('g2', 2), 'multitud/crowd-ooh-01', -30, 1.4)
t = I('g3'); pon(E, firma(True), t + .7, -14); S(I('g3', 6), 'multitud/crowd-cheer-43', -31, 1.6); S(I('h1') - .6, 'animales/animal-bird-03', -31, 2.4)
pon(E, firma(), F + .1, -10); pon(E, trueno(1.6), F + .15, -18); lu(F + .35, D, 1.7, -15); S(F + .75, 'multitud/crowd-laughter-22', -30, 1.3)
M = musica(D, [(0, I('b3'), 'travieso'), (I('b3'), I('c1') - .05, 'triste'), (I('c1'), I('c5'), 'tenso'), (I('c5'), I('d1'), 'triste'), (I('d1'), I('e1'), 'tenso'), (I('e1'), L['e9']['fin'], 'triste'), (I('f3'), I('f6'), 'tenso'), (I('f6'), I('g1'), 'triste'), (I('g1'), I('g2'), 'tenso'), (I('g3'), I('h1') - .1, 'feliz'), (I('h1'), F, 'travieso')])
mezcla(voz, M, E, OUT, mus_db=-20.5, efe_db=-6); w = csv.writer(open(AQ + '/licencias.csv', 'w')); w.writerow(['archivo', 'titulo', 'licencia', 'fuente', 'url']); R = {r['archivo']: r for r in csv.DictReader(open(SFX + '/MANIFEST.csv'))}
for f in usa: r = R.get(f + '.mp3', {}); w.writerow([f, r.get('titulo'), r.get('licencia'), r.get('fuente'), r.get('url')])
w.writerow(['música, nube, trueno y lluvia', 'síntesis propia (motor/sonido.py)', 'propia', '', '']); w.writerow(['voz de Marco', 'narración con su voz', 'permiso grabado para jxseng y Quatoom', 'el dueño', '']); w.writerow(['voces de Nina y del alcalde', 'inventadas desde una descripción', 'propia', '', '']); w.writerow(['Montserrat', 'tipografía', 'OFL', 'Google Fonts', '']); print('mezcla', round(D, 2), 's', len(usa), 'archivos CC0')
