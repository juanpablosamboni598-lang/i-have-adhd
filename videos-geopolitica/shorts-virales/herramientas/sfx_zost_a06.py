"""SFX para a06 (misma fórmula y anclajes que remotion/src/zostA06.jsx). Reutiliza los sonidos propios que sintetiza sfx_zost.py.
Uso: python3 sfx_zost_a06.py <dataA06.json> <salida.json>"""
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
# planos (igual que SH de zostA06.jsx)
SH = [(0, 0, 'none'), (1, 0, 'punch'), (2, 0, 'corte'), (3, 0, 'whip'), (4, 0, 'corte'), (5, 0, 'fundido'), (6, 0, 'corte'), (7, 0, 'punch'),
      (8, 0, 'corte'), (9, 0, 'corte'), (10, 0, 'fundido'), (11, 0, 'whip'), (12, 0, 'corte'), (13, 0, 'corte'), (14, 0, 'whip'), (15, 0, 'corte')]
T0 = [0 if k == 0 else (A(li, fr) if fr else L[li]['ini'] - 0.12) for k, (li, fr, tr) in enumerate(SH)]
for k, (li, fr, tr) in enumerate(SH):
    if tr == 'punch': ev(T0[k] - 0.2, WH[k % 9], -15); ev(T0[k] - 0.05, 'whoosh/100-cc0-sfx-2__sfx100v2_air_01.wav', -24)
    if tr == 'whip': ev(T0[k] - 0.16, WH[(k + 3) % 9], -14)
    if tr == 'corte': ev(T0[k] - 0.01, 'papel/58-random-sound-effects__card_swipe_01.wav', -27)
    if tr == 'fundido': ev(T0[k] - 0.15, 'whoosh/air-whoosh__whoosh2_0.wav', -24)
dias = []; [dias.append((0 if i == 0 else A(i) - 0.15, l['dia'])) for i, l in enumerate(L) if not dias or dias[-1][1] != l['dia']]
for k, (tt, d) in enumerate(dias): ev(tt, POP[k % 4], -17); ev(tt + 0.06, 'clic/interface-sounds__tick_001.wav', -22)
ev(0.05, POP[1], -19)  # sorpresa inicial
# día 1: ruta en el mapa y cartel de otra ciudad
ev(T0[1] + 0.2, 'ui/interface-sounds__confirmation_003.wav', -21); ev(WS(1, 'panadería', .4), POP[2], -17); ev(WS(1, 'dos', .4), POP[0], -19)
for k in range(int((T0[3] - T0[2]) / 0.5)): ev(T0[2] + 0.2 + k * 0.5, 'whoosh/air-whoosh__whoosh2_0.wav', -30)
ev(WS(2, 'ciudad', .4) - 0.25, POP[3], -16); ev(WS(2, 'ciudad', .4), 'golpe/100-cc0-sfx__hit_02.wav', -18)
# día 3: aviso del GPS y tres vueltas
ev(WS(3, 'derecha', .4) - 0.6, 'propio/noti.wav', -19)
tg = WS(4, 'giró', .3); dv = max(1.2, A(4, 1) - tg)
for k in range(3): ev(tg + k * dv / 3, WH[(k + 2) % 9], -17); ev(tg + (k + 1) * dv / 3 - 0.05, POP[k % 4], -18)
# día 7: discusión y grito
ev(WS(5, 'discutir', .4), 'ui/interface-sounds__error_002.wav', -20); ev(A(6, .05), 'propio/noti.wav', -20)
ev(WS(6, 'recalcula', .6), 'propio/tadum.wav', -17); ev(WS(6, 'recalcula', .6), 'propio/sub.wav', -21)
# día 12: Doña Margarita, buenos días, abuela celosa
ev(WS(7, 'margarita', .3), 'ui/interface-sounds__confirmation_002.wav', -18); ev(WS(7, 'margarita', .3) + 0.05, POP[2], -17)
ev(WS(8, 'buenos', .3), POP[0], -18); ev(T0[9] + 0.05, 'whoosh/swishes-sound-pack__swish_6.wav', -20)
ev(WS(9, 'celosa', .3), 'golpe/100-cc0-sfx__hit_02.wav', -19); ev(WS(9, 'celosa', .3) + 0.2, POP[3], -17)
# día 20: sin GPS, perdido, perdón
ev(WS(10, 'quité', .4), POP[1], -16); ev(WS(11, 'perdón', .3), 'propio/boing.wav', -20); ev(WS(11, 'perdón', .3) + 0.05, POP[2], -18)
# día 30: rutas dibujándose y llamada
for k in range(5): ev(T0[13] + 0.1 + k * max(0.2, (T0[14] - T0[13] - 0.5) / 5), 'clic/interface-sounds__tick_004.wav', -22)
ev(WS(14, 'llaman', .3), 'propio/noti.wav', -17); ev(WS(14, 'recalculando', .2), 'propio/tadum.wav', -18)
tc = max(A(15, .55), D['dur'] - 2.4)
ev(tc, 'whoosh/swishes-sound-pack__swish_6.wav', -18); ev(tc + 0.9, 'clic/58-random-sound-effects__click_02.wav', -14); ev(tc + 0.95, 'ui/interface-sounds__confirmation_002.wav', -20)
json.dump(E, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
print(len(E), 'eventos')
