"""SFX para a09 (mismos anclajes que remotion/src/bloqA09.jsx). Firma del video: interruptor + campanita cada vez que se prende un foco.
Uso: python3 sfx_bloques_a09.py <dataA09.json> <salida.json>"""
import sys, json, re
D = json.load(open(sys.argv[1])); L = D['lineas']
A = lambda i, fr=0: L[i]['ini'] + fr * (L[i]['fin'] - L[i]['ini'])
def WS(i, s, fb=0.5):
    for w in L[i]['palabras']:
        if re.sub(r'[^a-záéíóúñü0-9]', '', w['w'].lower()).startswith(s): return w['ini']
    return A(i, fb)
E = []; ev = lambda t, f, db: E.append(['*', round(max(0, t), 3), f, db])
WH = [f'whoosh/swishes-sound-pack__swish_{k}.wav' for k in (1, 3, 5, 7, 9, 11, 13, 2, 4)]
POP = ['pop/3-pop-sounds__pop1.wav', 'pop/3-pop-sounds__pop2.wav', 'pop/3-pop-sounds__pop3.wav']
PASO = ['golpe/100-cc0-sfx-2__sfx100v2_footstep_01.wav', 'golpe/100-cc0-sfx-2__sfx100v2_footstep_02.wav']
def foco(t, g=0): ev(t, POP[0], -17 + g); ev(t + 0.03, 'propio/brillo.wav', -18 + g)
prende, disco, ex, boom = WS(0, 'prende', .65), WS(1, 'discoteca', .85), WS(2, 'prendi', .85), WS(3, 'revienta', .85)
cena, quien, luz, sera = WS(4, 'prendi', .3), WS(4, 'quién', .85), WS(11, 'prendi', .6), WS(12, 'quién', .7)
foco(0.0, 1)
for k in range(3): ev(prende + k * .25, POP[k], -17)
ev(prende + .5, 'propio/brillo.wav', -20)
CORTES = [prende, A(1), disco - .35, A(2), WS(2, 'su', .62) - .25, A(3), A(4), quien, A(5), A(6), A(7), A(8), A(9), A(10), A(12), A(13)]
for c in CORTES: ev(c - .07, 'papel/58-random-sound-effects__card_swipe_01.wav', -28)
for k, c in enumerate([disco - .3, ex, quien]): ev(c - .14, WH[k], -17)
for k in range(6): ev(disco - .3 + k * .143, POP[k % 3], -21)
foco(ex)
ev(boom, 'metal/100-cc0-sfx-2__sfx100v2_glass_02.wav', -13); ev(boom, 'propio/boom.wav', -14)
foco(cena); ev(quien, 'propio/boom.wav', -17)
ev(A(6) + .1, 'mecanico/sound-effects-pack__loopable_ticking_clock.wav', -25)
k, t = 0, A(7) + .1
while t < A(8) - .1: ev(t, PASO[k % 2], -25); t += .29; k += 1
ev(WS(9, 'apagado', .8), POP[0], -23)
foco(luz, 2); ev(luz + .25, 'propio/brillo.wav', -23)
ev(sera + .3, POP[1], -21)
json.dump(E, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print(len(E), 'eventos')
