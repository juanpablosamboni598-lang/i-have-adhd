"""SFX para a03 (estilo de la referencia Zost, ver estilos/FICHA_ESTILO_CUTOUT_ZOST.md §12), con los MISMOS anclajes que remotion/src/zostA03.jsx:
whoosh en cada zoom al celular y whip, pop del calendario en cada día, notificación por cada audio que llega, alarma a las 5:00,
ráfaga de 40 notificaciones, pops de globos y stickers, 'ta-dum' en el giro y clic en la tarjeta final. Todo bajito.
Uso: python3 sfx_zost.py <dataA03.json> <salida.json>   (sintetiza propio/{noti,alarma,tadum}.wav, que no van al repo)"""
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
# planos (igual que SH del motor)
SH = [(0, 0, 'none'), (1, 0, 'punch'), (2, 0, 'corte'), (3, 0, 'whip'), (4, 0, 'corte'), (5, 0, 'fundido'), (6, 0, 'corte'), (7, 0, 'corte'), (8, 0, 'punch'),
      (9, 0, 'corte'), (10, 0, 'fundido'), (11, 0, 'punch'), (12, 0, 'corte'), (12, .42, 'punch'), (13, 0, 'whip'), (14, 0, 'tilt'), (15, 0, 'corte')]
T0 = [0 if k == 0 else (A(li, fr) if fr else L[li]['ini'] - 0.12) for k, (li, fr, tr) in enumerate(SH)]
for k, (li, fr, tr) in enumerate(SH):
    if tr == 'punch': ev(T0[k] - 0.2, WH[k % 9], -15); ev(T0[k] - 0.05, 'whoosh/100-cc0-sfx-2__sfx100v2_air_01.wav', -24)
    if tr == 'whip': ev(T0[k] - 0.16, WH[(k + 3) % 9], -14)
    if tr == 'corte': ev(T0[k] - 0.01, 'papel/58-random-sound-effects__card_swipe_01.wav', -27)
    if tr == 'fundido': ev(T0[k] - 0.15, 'whoosh/air-whoosh__whoosh2_0.wav', -24)
    if tr == 'tilt': ev(T0[k] + 0.55, 'whoosh/rpg-sound-pack__swing.wav', -20)
# calendario: pop + tic al cambiar de día
dias = []; [dias.append((0 if i == 0 else A(i) - 0.15, l['dia'])) for i, l in enumerate(L) if not dias or dias[-1][1] != l['dia']]
for k, (tt, d) in enumerate(dias): ev(tt, POP[k % 4], -17); ev(tt + 0.06, 'clic/interface-sounds__tick_001.wav', -22)
# audios que llegan
ev(T0[1] + 0.1, 'propio/noti.wav', -16); ev(WS(1, 'siete', .5), 'propio/boing.wav', -22)
ev(WS(11, 'audio', .3), 'propio/noti.wav', -16); ev(WS(9, 'audio', .9), 'propio/noti.wav', -17)
# globos "¿ya?" y stickers
for fr in (0.12, 0.38, 0.68): ev(A(2, fr), POP[int(fr * 10) % 4], -18)
for s in [WS(4, 'novela', .2), WS(4, 'licuadora', .45), WS(4, 'tía', .75)]: ev(s, POP[2], -17)
ev(WS(4, 'licuadora', .45) + 0.05, 'propio/crujido.wav', -26)
# grabando en la cocina: botón
ev(A(3, .1), 'clic/51-ui-sound-effects-buttons-switches-and-clicks__click3.wav', -20)
# día 7: alarma a las 5
ev(A(5, .05), 'propio/alarma.wav', -24); ev(WS(5, 'cinco', .6), 'golpe/100-cc0-sfx__hit_02.wav', -19)
ev(A(6, .1), 'ui/interface-sounds__confirmation_003.wav', -21)   # campanita de "al aire"
# grupo: ráfaga de 40 notificaciones
tg = T0[8]; tu = WS(8, 'uno', .5)
for i in range(40): ev(tg + (tu - tg) * i / 40, 'clic/interface-sounds__tick_004.wav' if i % 3 else 'propio/noti.wav', -25 if i % 3 else -22)
ev(WS(8, 'respirando', .8), 'whoosh/100-cc0-sfx-2__sfx100v2_air_01.wav', -22)
# salió / volvió a meter
ev(A(9, .05), 'ui/interface-sounds__close_002.wav', -18); ev(WS(9, 'volvió', .55), 'ui/interface-sounds__open_002.wav', -18)
# día 20: teclado
ev(A(10, .5), 'clic/keyboard-soundpack-1-typing-and-single-keystrokes__generated_005_fast.wav', -24)
# día 30: silencio (nada) y campana tachada
ev(T0[13] + 0.4, 'ui/interface-sounds__error_002.wav', -22)
# calle: pasos rápidos
for k in range(int((T0[15] - T0[14]) / 0.16)): ev(T0[14] + 0.1 + k * 0.16, STEP[k % 4], -24)
# giro: ta-dum + sacudida
ev(WS(14, 'clases', .3), 'propio/tadum.wav', -15); ev(WS(14, 'clases', .3), 'propio/sub.wav', -20)
# tarjeta final: entra, clic
tc = max(A(15, .55), D['dur'] - 2.4)
ev(tc, 'whoosh/swishes-sound-pack__swish_6.wav', -18); ev(tc + 0.9, 'clic/58-random-sound-effects__click_02.wav', -14); ev(tc + 0.95, 'ui/interface-sounds__confirmation_002.wav', -20)
json.dump(E, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
print(len(E), 'eventos')
