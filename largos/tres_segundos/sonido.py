"""Arma plan.json (voces, efectos y musica) a partir de los planos y los tiempos reales.
Uso: python largos/tres_segundos/sonido.py planos.json CARPETA   (planos.json lo escribe herramientas/planos.py). CARPETA tiene voz/, ef/ y sfx/."""
import json, sys, os
P, O = json.load(open(sys.argv[1])), sys.argv[2]; V = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tiempos.json'))); DUR = P['dur']; L = P['planos']; e = []
def add(f, t, n='leve'): e.append(dict(f=f, t=round(max(.02, t), 2), nivel=n))
I = lambda k: V[k][0]; Z = lambda k: V[k][1]; N = lambda k: f'narrador{k}'; X = 'sfx/'
# de los planos: destello gris, numeros, tiza y corte
for p in L:
    t, d = p['t'], p['d']
    if p.get('gris') == 1: add('ef/whoosh2.wav', t + .06)
    if p.get('n') is not None:
        n = p['n'] if isinstance(p['n'], list) else [p['n']]; a = p.get('na', .05); w = (d - a) / len(n)
        for k, q in enumerate(n): add('ef/ting.wav' if q == 0 else f'ef/nota{q}.wav', t + a + k * w + .05, 'medio' if q == 0 else 'leve')
    if p.get('dibujo'): add('ef/clic2.wav', t + .08); add('ef/clic.wav', t + d * .55)
    if p.get('golpe') and p['l'] not in ('narrador72', 'narrador62', 'narrador80'): add('ef/whoosh.wav', t + p['golpe'] - .05)
# a mano: (frase, corrimiento, sonido, nivel)
M = [(N(1), .55, 'ef/golpe.wav', 'medio'), (N(6), .55, 'ef/clic2.wav', 'medio'), (N(8), 1.0, 'ef/golpe2.wav', 'medio'), (N(8), 2.3, X + 'impactos/body-fall-01.mp3', 'medio'), (N(18), .55, X + 'cartoon-comedia/cartoon-splat-01.mp3', 'medio'), (N(19), .95, X + 'agua/water-plop-01.mp3', 'medio'), ('bruno1', 1.25, 'ef/golpe2.wav', 'medio'), (N(29), .52, 'ef/golpe3.wav', 'medio'), (N(31), .1, X + 'impactos/body-fall-01.mp3', 'medio'),
     (N(38), .05, 'ef/whoosh2.wav', 'medio'), (N(40), .30, 'ef/whoosh2.wav', 'medio'), (N(41), 2.15, X + 'vidrio/ceramic-plate-breaking-01.mp3', 'medio'), (N(48), .3, X + 'mecanicos/metronome-ticking-01.mp3', 'leve'), (N(51), 1.1, 'ef/clic2.wav', 'medio'), ('bruno3', 1.25, X + 'impactos/body-fall-01.mp3', 'fuerte'), (N(52), .8, X + 'multitud/crowd-laughter-22.mp3', 'leve'), (N(57), 1., X + 'multitud/crowd-cheer-43.mp3', 'leve'), (N(60), 1.6, X + 'suspenso/horror-creak-17.mp3', 'leve'), (N(62), .75, 'ef/clic2.wav', 'medio'), (N(62), 1.6, X + 'suspenso/horror-creak-17.mp3', 'medio'), (N(63), .1, 'ef/subida.wav', 'medio'),
     (N(70), .8, 'ef/golpe2.wav', 'leve'), (N(72), .05, X + 'mecanicos/rope-release-01.mp3', 'medio'), (N(75), .3, X + 'agua/water-plop-01.mp3', 'medio'), (N(75), .85, X + 'vidrio/ceramic-plate-breaking-01.mp3', 'medio'), (N(78), .3, 'ef/whoosh2.wav', 'medio'), (N(79), 2.6, 'ef/whoosh2.wav', 'medio'), (N(80), .47, X + 'impactos/impact-crate-break-08.mp3', 'fuerte'), (N(80), .45, 'ef/golpe3.wav', 'fuerte'), (N(83), .2, X + 'multitud/daily-20260923-hushed-crowd-walla-short.mp3', 'leve'), (N(84), 2.2, 'ef/clic2.wav', 'medio'), (N(86), .3, X + 'multitud/crowd-applause-01.mp3', 'leve'), (N(88), .2, 'ef/dron2.wav', 'leve')]
for k, c, f, n in M:
    if k in V: add(f, I(k) + c, n)
def m(f, a, b): return dict(f=f'ef/{f}.wav', t=round(a, 2), hasta=round(b, 2))
mus = [m('dron', .05, I(N(6))), m('motivo', I(N(6)), I(N(8))), m('dron2', I(N(8)), I(N(10))), m('dron', I(N(10)), I(N(15))), m('motivo', I(N(15)), I(N(17))), m('dron2', I(N(17)), I('mateo2')), m('motivo', I(N(20)), I('sofia2')), m('dron', I(N(22)), I(N(24))), m('motivo', I(N(24)), I('bruno1')), m('dron2', I('bruno1'), I(N(30))), m('dron', I('mateo3'), I(N(35))), m('dron', I(N(35)), I('mama1')), m('motivo', I('mama1'), I(N(38))), m('dron2', I(N(38)), I(N(41))), m('motivo', Z('mama2'), I(N(43))), m('dron', I(N(43)), I(N(48))), m('motivo', I(N(51)), I(N(53))), m('dron', I(N(54)), I(N(57))), m('dron', I(N(58)), I(N(62))), m('dron2', I(N(62)), I('xeno1')), m('motivo', I('sofia4'), I(N(68))), m('motivo', I(N(69)), I(N(72))), m('dron2', I(N(72)), I(N(79))), m('motivo', I(N(79)), I(N(80)) - .35), m('motivo', I(N(82)), I(N(88))), m('dron', I(N(88)), DUR - .1)]
sil = [[round(I(N(80)) - .3, 2), round(I(N(80)) - .02, 2)], [round(I(N(30)), 2), round(I(N(30)) + .9, 2)], [round(I(N(68)) - .1, 2), round(I(N(68)) + 1.0, 2)], [round(I(N(53)), 2), round(Z(N(53)) + .3, 2)]]
json.dump(dict(dur=DUR, voz=[dict(f=f'voz/{k}.wav', t=V[k][0]) for k in V], efectos=e, musica=mus, silencios=sil), open(O + '/plan.json', 'w'), indent=0); print(len(e), 'efectos', len(mus), 'musicas', DUR)
