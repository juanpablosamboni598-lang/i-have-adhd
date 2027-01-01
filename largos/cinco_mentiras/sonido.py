"""Arma plan.json (voces, efectos y musica). Uso: python largos/cinco_mentiras/sonido.py planos.json CARPETA   (planos.json: herramientas/planos.py). CARPETA tiene voz/ y ef/ (musica.py)."""
import json, sys, os
P, O = json.load(open(sys.argv[1])), sys.argv[2]; V = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tiempos.json'))); DUR = P['dur']; L = P['planos']; e = []
def add(f, t, n='leve'): e.append(dict(f=f'ef/{f}.wav', t=round(max(.02, t), 2), nivel=n))
I = lambda k: V[k][0]; Z = lambda k: V[k][1]; N = lambda k: f'narrador{k}'; PL = lambda k, i=0: [p for p in L if p['l'] == k][i]
for p in L:
    if p.get('dibujo'): add('clic2', p['t'] + .05)
    if p.get('golpe') and p['l'] not in (N(1), N(43)): add('whoosh', p['t'] + p['golpe'] - .05)
def cambia(k, i, a, b, en): p = PL(k, i); add(f'n{a}', p['t'] + .12); add('mancha', p['t'] + p['d'] * en); add(f'n{b}', p['t'] + p['d'] * en + .30, 'medio')
cambia(N(6), 0, 4, 3, .52); cambia('xeno2', 1, 3, 2, .45); cambia(N(28), 0, 2, 1, .40); cambia(N(47), 0, 1, 0, .45); cambia(N(52), 1, 0, 5, .32)
def en(k, i, f, s, n='leve'): p = PL(k, i); add(s, p['t'] + p['d'] * f, n)
en(N(5), 0, .55, 'golpe', 'medio'); en(N(9), 0, .45, 'n4'); en(N(8), 0, .5, 'aire'); en(N(21), 0, .1, 'raya'); en(N(21), 0, .35, 'raya'); en(N(21), 0, .6, 'raya'); en(N(34), 0, .45, 'raya', 'medio'); en(N(36), 0, .5, 'rasga', 'medio'); en(N(36), 0, .74, 'aire', 'medio'); en(N(38), 0, .45, 'raya'); en(N(44), 0, .55, 'raya'); en(N(45), 0, .55, 'raya')
for i in range(4): en(N(48), 0, .62 - .17 * i, 'raya')
for i in range(3): add('raya', PL(N(42))['t'] + PL(N(42))['d'] * .42 + .28 * i + .1)
for k, c, f, n in [(N(1), .18, 'golpe', 'medio'), (N(15), .1, 'subida', 'leve'), (N(24), -.05, 'n2', 'medio'), (N(25), .9, 'hueco', 'medio'), ('sofia1', -.1, 'bajo', 'leve'), (N(32), 1.15, 'n0', 'medio'), (N(35), .0, 'whoosh2', 'leve'), (N(43), .05, 'whoosh', 'medio'), (N(43), 1.5, 'n1', 'leve'), ('xeno6', -1.0, 'bajo', 'medio'), (N(57), -.1, 'bajo', 'medio'), (N(59), .2, 'n0', 'leve'), ('bruno5', .1, 'aire', 'leve'), ('mateo4', -.1, 'golpe2', 'leve')]: add(f, I(k) + c, n)
add('bajo', DUR - .25, 'medio')
def m(f, a, b): return dict(f=f'ef/{f}.wav', t=round(a, 2), hasta=round(b, 2))
mus = [m('tension', .05, I(N(7)) - .3), m('misterio', I(N(7)) - .2, I(N(12)) - .4), m('gracioso', I(N(12)) - .3, I(N(13)) - .1), m('misterio', I(N(13)), I(N(15))), m('tension', I(N(15)), I('xeno2') - .6), m('vacio', I('mateo3') - .2, I('sofia1') - .3), m('misterio', I('sofia1'), I(N(20)) - .3), m('calido', I(N(20)) - .2, I(N(22))), m('misterio', I(N(22)), I('mama1') - .3), m('calido', I('mama1') - .2, I(N(24)) - .15), m('vacio', I(N(26)), I('sofia2') - .2), m('misterio', I('sofia2'), I(N(35)) - .4), m('tension', I(N(35)) - .2, I(N(38))), m('climax', I(N(39)) - .4, I(N(46))), m('tension', I(N(46)), I('xeno6') - 1.0), m('calido', I(N(48)), I('mateo5') - .3), m('gracioso', I('mateo5') - .2, I('mama4') - .2), m('calido', I('mama5') - .1, I(N(56)) - .5), m('misterio', I(N(56)) - .3, I(N(57)) - .3), m('vacio', I(N(58)), I('xeno10') - .1), m('misterio', I(N(59)) - .4, DUR - .3)]
sil = [[round(I('xeno6') - .9, 2), round(I('xeno6') - .05, 2)], [round(I('xeno2') - .55, 2), round(I('xeno2') - .05, 2)], [round(I(N(57)) - .75, 2), round(I(N(57)) - .2, 2)]]
json.dump(dict(dur=DUR, voz=[dict(f=f'voz/{k}.wav', t=V[k][0]) for k in V], efectos=e, musica=mus, silencios=sil), open(O + '/plan.json', 'w'), indent=0); print(len(e), 'efectos', len(mus), 'musicas', DUR)
