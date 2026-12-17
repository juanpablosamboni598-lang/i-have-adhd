"""SFX para a04 (misma fórmula y anclajes que remotion/src/zostA04.jsx). Reutiliza los sonidos propios que sintetiza sfx_zost.py.
Uso: python3 sfx_zost_a04.py <dataA04.json> <salida.json>"""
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
# planos (igual que SH de zostA04.jsx)
SH = [(0, 0, 'none'), (1, 0, 'punch'), (2, 0, 'corte'), (3, 0, 'whip'), (4, 0, 'corte'), (5, 0, 'fundido'), (6, 0, 'punch'), (7, 0, 'corte'), (8, 0, 'whip'),
      (9, 0, 'corte'), (10, 0, 'fundido'), (11, 0, 'corte'), (12, 0, 'corte'), (13, 0, 'punch'), (14, 0, 'whip'), (15, 0, 'corte')]
T0 = [0 if k == 0 else (A(li, fr) if fr else L[li]['ini'] - 0.12) for k, (li, fr, tr) in enumerate(SH)]
for k, (li, fr, tr) in enumerate(SH):
    if tr == 'punch': ev(T0[k] - 0.2, WH[k % 9], -15); ev(T0[k] - 0.05, 'whoosh/100-cc0-sfx-2__sfx100v2_air_01.wav', -24)
    if tr == 'whip': ev(T0[k] - 0.16, WH[(k + 3) % 9], -14)
    if tr == 'corte': ev(T0[k] - 0.01, 'papel/58-random-sound-effects__card_swipe_01.wav', -27)
    if tr == 'fundido': ev(T0[k] - 0.15, 'whoosh/air-whoosh__whoosh2_0.wav', -24)
dias = []; [dias.append((0 if i == 0 else A(i) - 0.15, l['dia'])) for i, l in enumerate(L) if not dias or dias[-1][1] != l['dia']]
for k, (tt, d) in enumerate(dias): ev(tt, POP[k % 4], -17); ev(tt + 0.06, 'clic/interface-sounds__tick_001.wav', -22)
# día 1: llega la cadena y la reenvía a 40
ev(T0[1] + 0.1, 'propio/noti.wav', -16); ev(WS(1, 'mala', .7), 'propio/boing.wav', -22)
t40 = WS(2, 'cuarenta', .3); ev(t40 - 0.3, POP[0], -16); ev(t40, 'golpe/100-cc0-sfx__hit_02.wav', -19)
for i in range(12): ev(t40 - 0.2 + i * 0.06, 'whoosh/100-cc0-sfx-2__sfx100v2_air_01.wav' if i % 4 == 0 else 'clic/interface-sounds__tick_004.wav', -26)
# día 3: reloj, flores enviadas, el jefe
ev(T0[3] + 0.1, POP[1], -18); ev(WS(3, 'imagen', .4), POP[2], -17); ev(WS(3, 'todos', .8), 'ui/interface-sounds__confirmation_003.wav', -21)
ev(WS(4, 'jefe', .6) - 0.05, POP[3], -17); ev(WS(4, 'jefe', .6), 'propio/tadum.wav', -19); ev(WS(4, 'jefe', .6) + 0.35, 'propio/noti.wav', -18)
# día 7: mensaje asustado + alarma
ev(T0[6] + 0.06, 'propio/noti.wav', -16); ev(WS(6, 'apagan', .3), 'golpe/100-cc0-sfx__hit_02.wav', -20); ev(WS(6, 'avís', .7) + 0.15, 'propio/alarma.wav', -26)
tn = WS(7, 'nevera', .4); ev(tn - 0.15, 'ui/interface-sounds__open_002.wav', -18); ev(tn + 0.3, STEP[0], -20); ev(tn + 0.42, STEP[2], -21); ev(WS(7, 'acaso', .8) - 0.1, POP[1], -18)
# día 12: ráfaga de cadenas en el grupo
tg = T0[8]; tf = T0[9]
for i in range(24): ev(tg + (tf - tg - 0.6) * i / 24, 'clic/interface-sounds__tick_004.wav' if i % 3 else 'propio/noti.wav', -25 if i % 3 else -22)
ev(WS(9, 'falsas', .3) - 0.1, POP[0], -18); ev(WS(9, 'tío', .85) - 0.15, 'propio/noti.wav', -16)
# día 20: tarjeta y lupa
ev(T0[10] + 0.3, POP[2], -19); ev(WS(11, 'lupa', .6), 'ui/interface-sounds__confirmation_002.wav', -18); ev(WS(11, 'lupa', .6) + 0.1, POP[3], -18)
# día 30: cadena del tío y respuesta en 2 s
ev(T0[13] + 0.05, 'propio/noti.wav', -17); tr = WS(13, 'falso', .6)
ev(tr - 0.6, 'clic/keyboard-soundpack-1-typing-and-single-keystrokes__generated_005_fast.wav', -24); ev(tr - 0.15, 'ui/interface-sounds__confirmation_003.wav', -18)
ev(tr + 0.05, 'golpe/100-cc0-sfx__hit_02.wav', -16); ev(tr + 0.05, 'propio/sub.wav', -21)
ev(WS(14, 'pregunt', .6) - 0.2, 'propio/noti.wav', -18)
tc = max(A(15, .55), D['dur'] - 2.4)
ev(tc, 'whoosh/swishes-sound-pack__swish_6.wav', -18); ev(tc + 0.9, 'clic/58-random-sound-effects__click_02.wav', -14); ev(tc + 0.95, 'ui/interface-sounds__confirmation_002.wav', -20)
json.dump(E, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
print(len(E), 'eventos')
