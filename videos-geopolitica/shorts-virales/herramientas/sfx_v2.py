"""SFX de a10 y a11 (mismos anclajes que remotion/src/bloqA10.jsx y bloqA11.jsx).
Uso: python3 sfx_v2.py 10|11 <dataA1x.json> <salida.json>"""
import sys, json, re
V = sys.argv[1]; D = json.load(open(sys.argv[2])); L = D['lineas']
A = lambda i, fr=0: L[i]['ini'] + fr * (L[i]['fin'] - L[i]['ini'])
def WS(i, s, fb=0.5):
    for w in L[i]['palabras']:
        if re.sub(r'[^a-záéíóúñü0-9]', '', w['w'].lower()).startswith(s): return w['ini']
    return A(i, fb)
E = []; ev = lambda t, f, db: E.append(['*', round(max(0, t), 3), f, db])
WH = [f'whoosh/swishes-sound-pack__swish_{k}.wav' for k in (1, 3, 5, 7, 9, 11, 13, 2, 4)]
POP = ['pop/3-pop-sounds__pop1.wav', 'pop/3-pop-sounds__pop2.wav', 'pop/3-pop-sounds__pop3.wav']
PASO = ['golpe/100-cc0-sfx-2__sfx100v2_footstep_01.wav', 'golpe/100-cc0-sfx-2__sfx100v2_footstep_02.wav']
CORTE = 'papel/58-random-sound-effects__card_swipe_01.wav'; BR, BOOM = 'propio/brillo.wav', 'propio/boom.wav'
CLOCK = 'mecanico/sound-effects-pack__loopable_ticking_clock.wav'
def encoge(t, g=0):                       # tres pops que bajan de volumen: firma del encogimiento
    for k in range(3): ev(t + k * .07, POP[2 - k], -16 - 2 * k + g)
def pasos(a, b, paso, db):
    k = 0
    while a < b: ev(a, PASO[k % 2], db); a += paso; k += 1
if V == '10':
    chi, mama, todav, ahora = WS(0, 'chiquito', .85), WS(1, 'mamá', .3), WS(1, 'todavía', .6), WS(2, 'ahora', .65)
    noenc, yo, papchi, ese, crec = WS(3, 'encogi', .9), WS(7, 'chiquito', .85), WS(9, 'chiquito', .85), WS(10, 'ese', .55), WS(11, 'crecimos', .5)
    encoge(0); encoge(chi)
    ev(mama, POP[1], -17); encoge(mama + .6, 1); encoge(ahora + .2)
    for k in range(5): ev(A(3) + .2 + k * .5, PASO[k % 2], -24)
    ev(noenc - .4, WH[2], -17); encoge(A(4) + .1)
    ev(A(5), WH[4], -19); pasos(A(6) + .05, A(6) + 1.1, .29, -23)
    encoge(yo - .25, -3); encoge(papchi - .15, -4); ev(papchi, BOOM, -21)
    pasos(A(10) + .05, ese - .2, .17, -23); ev(ese - .2, WH[6], -17)
    ev(A(11) + .1, WH[0], -16); ev(crec + .25, WH[1], -14); ev(crec + .25, BR, -17)
    ev(A(12), BOOM, -12); ev(A(12) + .1, BR, -15); ev(A(12) + .9, BR, -21)
    cortes = [chi - .45, A(1), todav, A(2), ahora, A(3), A(4), A(5), A(6), A(7), A(8), A(9), A(10), A(11)]
else:
    vuelve, gatos, sueg, papan, sal = WS(0, 'vuelve', .65), WS(1, 'volvieron', .55), WS(2, 'suegra', .85), WS(3, 'papá', .3), WS(3, 'sal', .92)
    doce, nadie, ido, mece = WS(7, 'doce', .35), WS(7, 'y', .6), WS(10, 'ido', .8), WS(11, 'mecedora', .55)
    def vuelve_(t, g=0): ev(t, BR, -15 + g); ev(t, POP[1], -18 + g)
    ev(0, BR, -17); vuelve_(vuelve)
    for k in range(7): ev(gatos - .1 + k * .13, POP[k % 3], -18)
    ev(gatos, BR, -19); ev(sueg - .14, WH[1], -16); ev(sueg, BOOM, -12); vuelve_(papan)
    ev(sal, POP[0], -20); pasos(A(6) + .05, A(6) + 1.0, .3, -25)
    ev(A(7), CLOCK, -21); ev(doce, 'metal/100-cc0-sfx__dishes_01.wav', -26)
    ev(ido, BR, -24); ev(mece, BR, -17)
    for k in range(3): ev(mece + .1 + k * .75, PASO[k % 2], -23)
    cortes = [vuelve - .12, A(1), A(2), A(3), sal - 1.35, A(4), A(5), A(6), nadie, A(8), A(9), A(10), A(11)]
for c in cortes: ev(c - .07, CORTE, -29)
json.dump(E, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print(len(E), 'eventos')
