"""SFX para a08 (mismos anclajes que remotion/src/bloqA08.jsx). CC0 de sfx_lib y propios (los crea sfx_bloques_a07.py en sfx_lib/propio).
Cada verdad que salta en la frente suena igual (campanita + pop): es la firma del video. Uso: python3 sfx_bloques_a08.py <dataA08.json> <salida.json>"""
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
def verdad(t, g=0): ev(t, POP[1], -15 + g); ev(t + 0.03, 'propio/brillo.wav', -17 + g)
cama, papa, corran, santi = WS(1, 'sigue', .65), WS(2, 'parece', .7), WS(3, 'corran', .85), WS(4, 'sant', .9)
comido, mentira, feliz = WS(8, 'no', .45), WS(11, 'mentira', .7), WS(13, 'es', .5); v0 = WS(0, 'verdad', .55)
# gancho: jarrón recién roto, y letreros en la plaza
ev(0, 'metal/100-cc0-sfx-2__sfx100v2_glass_02.wav', -15); ev(0.02, POP[1], -16)
for k in range(3): ev(v0 + 0.1 + k * 0.2, POP[k], -18)
CORTES = [v0, A(1), A(2), WS(2, 'le', .62), papa + .55, A(3), A(4), A(5), A(6), A(7), A(8), A(9), A(10), A(11), A(12), WS(12, 'y'), A(13)]
for c in CORTES: ev(c - 0.07, 'papel/58-random-sound-effects__card_swipe_01.wav', -28)
for k, c in enumerate([cama, papa, corran, santi]): ev(c - 0.14, WH[k], -16)
verdad(cama); verdad(papa); verdad(santi)
ev(corran, 'propio/boom.wav', -12); ev(corran, POP[1], -16)
for k in range(7): ev(corran + 0.5 + k * 0.11, PASO[k % 2], -22)
ev(WS(1, 'ya') - 0.25, 'ui/interface-sounds__confirmation_002.wav', -23)
ev(A(5) + 0.1, 'mecanico/sound-effects-pack__loopable_ticking_clock.wav', -24)
ev(A(6) + 0.2, 'metal/100-cc0-sfx__dishes_01.wav', -27)
ev(comido, POP[0], -20); ev(comido + 0.02, 'propio/boom.wav', -20)      # golpe emotivo: casi en silencio
verdad(mentira); ev(mentira + 0.12, POP[2], -17)
ev(WS(12, 'pan'), 'papel/58-random-sound-effects__card_swipe_01.wav', -18); ev(WS(12, 'pan') + 0.3, POP[0], -20)
verdad(feliz, -1)
json.dump(E, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print(len(E), 'eventos')
