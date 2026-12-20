"""SFX para a07 (mismos anclajes que remotion/src/bloqA07.jsx). Sonidos CC0 de sfx_lib y algunos propios sintetizados aquí
(ronquido, brillo, golpe grave, batería baja). Como la referencia: un efecto en cada caída, revelación, zoom y objeto; mezclados bajos.
Uso: python3 sfx_bloques_a07.py <dataA07.json> <salida.json>"""
import sys, json, re, numpy as np, soundfile as sf
D = json.load(open(sys.argv[1])); L = D['lineas']; R = '/home/user/vg/videos-geopolitica/sfx_lib'; SR = 44100
tt = lambda d: np.arange(int(d * SR)) / SR
rng = np.random.default_rng(5)
# ronquido: ruido filtrado que sube y baja + silbido
t = tt(1.6); n = rng.standard_normal(len(t)); n = np.convolve(n, np.ones(40) / 40, 'same')
env = np.where(t < 0.9, np.sin(np.pi * t / 0.9), 0); sil = np.where((t > 1.0) & (t < 1.5), np.sin(2 * np.pi * (900 + 300 * (t - 1)) * t) * np.sin(np.pi * (t - 1.0) / 0.5) * 0.15, 0)
sf.write(f'{R}/propio/ronquido.wav', ((n * env * (1 + 0.6 * np.sin(2 * np.pi * 28 * t)) * 2.5 + sil) * 0.5).astype(np.float32), SR)
# brillo: campanitas que suben
t = tt(0.9); b = sum(np.where(t >= k * 0.06, np.sin(2 * np.pi * f * (t - k * 0.06)) * np.exp(-(t - k * 0.06) * 9), 0) for k, f in enumerate([1568, 2093, 2637, 3136]))
sf.write(f'{R}/propio/brillo.wav', (b * 0.18).astype(np.float32), SR)
# golpe grave (revelación)
t = tt(1.2); g = np.sin(2 * np.pi * np.cumsum(38 + 60 * np.exp(-t * 12)) / SR) * np.exp(-t * 3.2); g += rng.standard_normal(len(t)) * np.exp(-t * 40) * 0.2
sf.write(f'{R}/propio/boom.wav', (g * 0.6).astype(np.float32), SR)
# batería baja: dos pitidos descendentes
t = tt(0.5); bb = np.where(t < 0.16, np.sign(np.sin(2 * np.pi * 880 * t)), 0) + np.where((t > 0.22) & (t < 0.4), np.sign(np.sin(2 * np.pi * 660 * t)), 0)
sf.write(f'{R}/propio/bateria_baja.wav', (bb * 0.12 * np.exp(-t * 2)).astype(np.float32), SR)

A = lambda i, fr=0: L[i]['ini'] + fr * (L[i]['fin'] - L[i]['ini'])
def WS(i, s, fb=0.5):
    for w in L[i]['palabras']:
        if re.sub(r'[^a-záéíóúñü0-9]', '', w['w'].lower()).startswith(s): return w['ini']
    return A(i, fb)
E = []; ev = lambda t, f, db: E.append(['*', round(max(0, t), 3), f, db])
WH = [f'whoosh/swishes-sound-pack__swish_{k}.wav' for k in (1, 3, 5, 7, 9, 11, 13, 2, 4)]
POP = ['pop/3-pop-sounds__pop1.wav', 'pop/3-pop-sounds__pop2.wav', 'pop/3-pop-sounds__pop3.wav', 'pop/58-random-sound-effects__pop_01.wav']
PASO = ['golpe/100-cc0-sfx-2__sfx100v2_footstep_01.wav', 'golpe/100-cc0-sfx-2__sfx100v2_footstep_02.wav']
# cortes (mismos t0 que SH del motor) con un roce suave; zoom de golpe con whoosh
CORTES = [WS(0, 'batería') - 0.1, WS(0, 'si') - 0.05, A(1) - 0.05, WS(1, 'duerme') - 0.05, A(2) - 0.05, WS(2, 'nadie') - 0.05, A(3) - 0.05, WS(3, 'dos') - 0.08,
          A(4) - 0.05, A(5) - 0.05, WS(5, 'hermana') - 0.05, A(6) - 0.05, WS(6, 'mi', .45) - 0.05, A(7) - 0.05, WS(7, 'licuadora') - 0.05, WS(7, 'abrazo') - 0.05,
          A(8) - 0.05, A(9) - 0.05, A(10) - 0.05, WS(10, 'sirvió') - 0.05, A(11) - 0.05, WS(11, 'nos') - 0.05, A(12) - 0.05, A(13) - 0.05, WS(13, 'lleva') - 0.05, A(14) - 0.05]
SNAP = {0, 3, 7, 20, 24}
for k, c in enumerate(CORTES):
    if k in SNAP: ev(c - 0.12, WH[k % 9], -15)
    else: ev(c - 0.02, 'papel/58-random-sound-effects__card_swipe_01.wav', -28)
# gancho: plaza, batería en la frente, alguien se apaga
for k in range(6): ev(0.1 + k * 0.42, PASO[k % 2], -30)
ev(WS(0, 'batería') + 0.05, 'propio/brillo.wav', -18); ev(WS(0, 'frente'), POP[1], -18)
ev(WS(0, 'cero'), 'propio/bateria_baja.wav', -20); ev(WS(0, 'apagas'), 'electrico/electricity-game-sound-pack__powerdown.wav', -17)
# panadero al cien y dormido
ev(A(1, .05), 'ui/interface-sounds__confirmation_002.wav', -20); ev(WS(1, 'cien'), POP[2], -18); ev(WS(1, 'duerme') + 0.1, 'propio/ronquido.wav', -17)
# banco: don Rubén se apaga y cae
ta = WS(2, 'apagó'); ev(ta, 'electrico/electricity-game-sound-pack__powerdown.wav', -17); ev(ta + 0.45, 'golpe/100-cc0-sfx__slam_02.wav', -15)
ev(WS(2, 'nadie') + 0.45, POP[3], -20)
# mamá con dos por ciento
for k in range(5): ev(A(3) + k * 0.4, PASO[k % 2], -29)
ev(WS(3, 'dos'), 'propio/boom.wav', -13); ev(WS(3, 'dos') + 0.05, 'propio/bateria_baja.wav', -18)
# silencio en la casa: tic-tac
ev(A(4) + 0.1, 'mecanico/sound-effects-pack__loopable_ticking_clock.wav', -24)
# control escondido, platos
ev(WS(5, 'escondió'), 'whoosh/rpg-sound-pack__swing.wav', -20); ev(WS(5, 'tele') + 0.1, 'clic/100-cc0-sfx__switch_01.wav', -19)
ev(WS(5, 'hermana') + 0.15, 'metal/100-cc0-sfx__dishes_01.wav', -22); ev(WS(5, 'lavó') + 0.2, 'burbuja/bubble-sound-effects__bubbles_single1.wav', -22)
ev(WS(5, 'pidiera') - 0.1, 'propio/brillo.wav', -20)
# cama tendida y baja a uno
ev(A(6, .1), 'whoosh/air-whoosh__whoosh2_0.wav', -22); ev(WS(6, 'cama') + 0.3, 'propio/brillo.wav', -18)
ev(WS(6, 'emocionó'), POP[0], -20); ev(WS(6, 'bajó'), 'propio/bateria_baja.wav', -16); ev(WS(6, 'bajó'), 'golpe/100-cc0-sfx__hit_02.wav', -20)
# intentos: cargador (chispas), licuadora, abrazo
ev(WS(7, 'cargador') + 0.05, 'electrico/electricity-game-sound-pack__hit.wav', -21); ev(WS(7, 'cargador') + 0.3, 'ui/interface-sounds__error_002.wav', -22)
ev(WS(7, 'licuadora') + 0.05, 'mecanico/30-cc0-sfx-loops__machine_03.wav', -24); ev(WS(7, 'abrazo') + 0.1, POP[2], -20)
# nada: sigue en uno
ev(A(8), 'ui/interface-sounds__error_001.wav', -20); ev(WS(8, 'uno'), 'propio/bateria_baja.wav', -20)
# papá: yo sé qué hacer; agua hirviendo; cafecito
ev(WS(9, 'tranquilos'), 'ui/interface-sounds__confirmation_004.wav', -21)
ev(A(10) + 0.05, 'agua/30-cc0-sfx-loops__water_boiling.wav', -25); ev(WS(10, 'sirvió'), 'agua/100-cc0-sfx__splash_01.wav', -26); ev(WS(10, 'cafecito'), 'metal/100-cc0-sfx-2__sfx100v2_glass_02.wav', -22)
# cien por ciento
tc = WS(11, 'cien'); ev(tc - 0.05, 'electrico/electricity-game-sound-pack__powerup.wav', -15); ev(tc + 0.05, 'propio/boom.wav', -17); ev(tc + 0.3, 'propio/brillo.wav', -17)
ev(WS(11, 'limpiar'), 'whoosh/rpg-sound-pack__swing2.wav', -20)
for k in range(6): ev(WS(11, 'nos') + 0.1 + k * 0.28, PASO[k % 2], -26)
# la gorra
ev(A(12, .2), 'propio/crujido.wav', -24)
ev(A(13), 'propio/viento.wav', -20); tv = WS(13, 'voló'); ev(tv - 0.05, WH[4], -15); ev(tv + 0.1, POP[0], -18)
ev(WS(13, 'uno'), 'propio/boom.wav', -14); ev(WS(13, 'uno') + 0.05, 'propio/bateria_baja.wav', -18)
# cierre
ev(WS(14, 'mándaselo'), POP[1], -19); ev(D['dur'] - 1.4, 'ui/interface-sounds__confirmation_002.wav', -20)
json.dump(E, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
print(len(E), 'eventos')
