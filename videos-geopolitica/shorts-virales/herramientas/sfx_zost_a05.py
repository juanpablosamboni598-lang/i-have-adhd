"""SFX para a05 (misma fórmula y anclajes que remotion/src/zostA05.jsx). Reutiliza los sonidos propios que sintetiza sfx_zost.py.
Uso: python3 sfx_zost_a05.py <dataA05.json> <salida.json>"""
import sys, json, re, numpy as np, soundfile as sf
D = json.load(open(sys.argv[1])); L = D['lineas']; R = '/home/user/vg/videos-geopolitica/sfx_lib'; SR = 44100
t = np.arange(int(0.45 * SR)) / SR
nota = lambda f, d: np.sin(2 * np.pi * f * t) * np.exp(-t * d)
noti = nota(1318, 9) * 0.6 + nota(2637, 14) * 0.2; n2 = np.zeros_like(noti); s = int(0.09 * SR); n2[s:] = (nota(1760, 9) * 0.6)[:-s]
sf.write(f'{R}/propio/noti.wav', ((noti + n2) * 0.5).astype(np.float32), SR)
t = np.arange(int(1.6 * SR)) / SR
al = np.sign(np.sin(2 * np.pi * 1900 * t)) * ((t * 6) % 1 < 0.45) * 0.25
sf.write(f'{R}/propio/alarma.wav', al.astype(np.float32), SR)
t = np.arange(int(1.4 * SR)) / SR
ac = lambda fs, t0, d: np.where(t >= t0, sum(np.sin(2 * np.pi * f * (t - t0)) for f in fs) * np.exp(-(t - t0) * d), 0)
sf.write(f'{R}/propio/tadum.wav', ((ac([196, 247, 294], 0, 6) * 0.5 + ac([262, 330, 392, 523], 0.16, 2.2)) * 0.25).astype(np.float32), SR)

A = lambda i, fr=0: L[i]['ini'] + fr * (L[i]['fin'] - L[i]['ini'])
def WS(i, s, fb=0.5):
    for w in L[i]['palabras']:
        if re.sub(r'[^a-záéíóúñü0-9]', '', w['w'].lower()).startswith(s): return w['ini']
    return A(i, fb)
E = []; ev = lambda tt, f, db: E.append(['*', round(max(0, tt), 3), f, db])
WH = [f'whoosh/swishes-sound-pack__swish_{k}.wav' for k in (1, 3, 5, 7, 9, 11, 13, 2, 4)]
POP = ['pop/3-pop-sounds__pop1.wav', 'pop/3-pop-sounds__pop2.wav', 'pop/3-pop-sounds__pop3.wav', 'pop/58-random-sound-effects__pop_01.wav']
STEP = ['golpe/sound-effects-pack__step1.wav', 'golpe/sound-effects-pack__step2.wav', 'golpe/sound-effects-pack__step3.wav', 'golpe/sound-effects-pack__step4.wav']
# planos (igual que SH de zostA05.jsx)
SH = [(0, 0, 'none'), (1, 0, 'punch'), (2, 0, 'corte'), (3, 0, 'whip'), (4, 0, 'corte'), (5, 0, 'fundido'), (6, 0, 'corte'), (7, 0, 'corte'),
      (9, 0, 'corte'), (10, 0, 'fundido'), (11, 0, 'corte'), (12, 0, 'corte'), (13, 0, 'punch'), (14, 0, 'whip'), (15, 0, 'corte')]
T0 = [0 if k == 0 else (A(li, fr) if fr else L[li]['ini'] - 0.12) for k, (li, fr, tr) in enumerate(SH)]
for k, (li, fr, tr) in enumerate(SH):
    if tr == 'punch': ev(T0[k] - 0.2, WH[k % 9], -15); ev(T0[k] - 0.05, 'whoosh/100-cc0-sfx-2__sfx100v2_air_01.wav', -24)
    if tr == 'whip': ev(T0[k] - 0.16, WH[(k + 3) % 9], -14)
    if tr == 'corte': ev(T0[k] - 0.01, 'papel/58-random-sound-effects__card_swipe_01.wav', -27)
    if tr == 'fundido': ev(T0[k] - 0.15, 'whoosh/air-whoosh__whoosh2_0.wav', -24)
dias = []; [dias.append((0 if i == 0 else A(i) - 0.15, l['dia'])) for i, l in enumerate(L) if not dias or dias[-1][1] != l['dia']]
for k, (tt, d) in enumerate(dias): ev(tt, POP[k % 4], -17); ev(tt + 0.06, 'clic/interface-sounds__tick_001.wav', -22)
# día 1: tono de videollamada y la oreja
ev(T0[1] + 0.05, 'propio/noti.wav', -16); ev(WS(1, 'oreja', .8) - 0.25, 'whoosh/100-cc0-sfx-2__sfx100v2_air_01.wav', -20); ev(WS(1, 'oreja', .8), 'propio/boing.wav', -20)
ev(T0[2] + 0.2, POP[0], -18); ev(WS(2, 'pelos', .5), POP[2], -17)
# día 3: la cámara baja a la nariz; ventilador
ev(WS(3, 'abajo', .5) - 0.3, 'whoosh/air-whoosh__whoosh2_0.wav', -20); ev(WS(3, 'abajo', .5), 'golpe/100-cc0-sfx__hit_02.wav', -20)
ev(WS(4, 'nariz', .5) - 0.05, POP[1], -18); ev(WS(4, 'ventilador', .5) - 0.05, POP[3], -18)
# día 7: alarma de llamada a las 5 y huevos
ev(A(5, .05), 'propio/alarma.wav', -24); ev(WS(5, 'cinco', .4), 'golpe/100-cc0-sfx__hit_02.wav', -19)
ev(WS(6, 'huevos', .4), POP[0], -18); ev(WS(6, 'huevos', .4) + 0.05, 'propio/crujido.wav', -26)
# día 12: 23 participantes entrando
tg = T0[7]; tf = WS(8, 'familiares', .6)
for i in range(24): ev(tg + (tf - tg) * i / 24, 'clic/interface-sounds__tick_004.wav' if i % 3 else 'propio/noti.wav', -25 if i % 3 else -22)
ev(WS(8, 'nadie', .3), 'ui/interface-sounds__error_002.wav', -21); ev(WS(9, 'botón', .4) - 0.1, POP[2], -16); ev(WS(9, 'botón', .4), 'clic/51-ui-sound-effects-buttons-switches-and-clicks__click3.wav', -18)
# día 20: filtros y orejas de gato
ev(T0[9] + 0.3, POP[1], -19); ev(WS(11, 'gato', .3), 'propio/tadum.wav', -16); ev(WS(11, 'gato', .3), 'propio/sub.wav', -21)
# día 30: llamada y abuela que aparece
ev(T0[12] + 0.05, 'propio/noti.wav', -17); ev(WS(13, 'abuela', .4) - 0.2, 'whoosh/swishes-sound-pack__swish_6.wav', -19)
ev(WS(14, 'oreja', .6), 'propio/boing.wav', -18); ev(WS(14, 'oreja', .6) + 0.05, POP[0], -18)
tc = max(A(15, .55), D['dur'] - 2.4)
ev(tc, 'whoosh/swishes-sound-pack__swish_6.wav', -18); ev(tc + 0.9, 'clic/58-random-sound-effects__click_02.wav', -14); ev(tc + 0.95, 'ui/interface-sounds__confirmation_002.wav', -20)
json.dump(E, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
print(len(E), 'eventos')
