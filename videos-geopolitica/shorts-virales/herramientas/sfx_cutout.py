"""SFX en capas para a02 (estilo cutout), con los MISMOS anclajes que remotion/src/cutoutA02.jsx.
Uso: python3 sfx_cutout.py <dataA02.json> <salida.json>  -> lista ['*', segundos, archivo, dB] para mezclar.py
Sintetiza (propios) sfx_lib/propio/{viento,grillos,timbre,boing,crujido}.wav."""
import sys, json, re, glob, os, numpy as np, soundfile as sf
D = json.load(open(sys.argv[1])); L = D['lineas']; R = '/home/user/vg/videos-geopolitica/sfx_lib'; SR = 44100
rng = np.random.default_rng(5)
def lp(x, a):
    y = np.zeros_like(x); acc = 0.0
    aa = np.broadcast_to(a, x.shape)
    for i in range(len(x)): acc += aa[i] * (x[i] - acc); y[i] = acc
    return y
# --- sonidos propios ---
t = np.arange(int(6 * SR)) / SR; n = rng.standard_normal(len(t))
sw = 0.5 + 0.5 * np.sin(2 * np.pi * 0.35 * t) * np.sin(2 * np.pi * 0.13 * t + 1)
v = lp(n, 0.02 + 0.03 * sw) * (0.4 + 0.6 * sw) * np.minimum(1, t / 1.0) * np.minimum(1, (6 - t) / 1.0)
sf.write(f'{R}/propio/viento.wav', (v / np.max(np.abs(v)) * 0.8).astype(np.float32), SR)
t = np.arange(int(8 * SR)) / SR; g = np.zeros(len(t))
for k in range(3):
    f0 = 4200 + 600 * k; ph = rng.uniform(0, 1)
    chirp = (np.sin(2 * np.pi * 30 * t + k) > 0.2) * (((t * 0.9 + ph) % 1.4) < 0.5)
    g += np.sin(2 * np.pi * f0 * t) * chirp * 0.3
g = lp(g, 0.5) * np.minimum(1, t / 0.5) * np.minimum(1, (8 - t) / 0.5)
sf.write(f'{R}/propio/grillos.wav', (g * 0.6).astype(np.float32), SR)
t = np.arange(int(1.2 * SR)) / SR
b = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) * a for f, d, a in [(2100, 4, 1), (2100 * 2.4, 7, .4), (2100 * 3.9, 10, .2)])
b2 = np.zeros_like(b); s = int(0.11 * SR); b2[s:] = b[:-s]
sf.write(f'{R}/propio/timbre.wav', ((b + b2) * 0.35).astype(np.float32), SR)
t = np.arange(int(0.5 * SR)) / SR
sf.write(f'{R}/propio/boing.wav', (np.sin(2 * np.pi * np.cumsum(180 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 5)) / SR) * np.exp(-t * 6) * 0.6).astype(np.float32), SR)
t = np.arange(int(1.4 * SR)) / SR
cr = np.zeros(len(t))
for k in range(int(1.2 * 40)):
    i = int((k / 40 + rng.uniform(0, 0.01)) * SR); cr[i:i + 60] += rng.standard_normal(60) * np.exp(-np.arange(60) / 15) * (0.4 + 0.6 * np.sin(np.pi * k / 48))
sf.write(f'{R}/propio/crujido.wav', (lp(cr, 0.25) * 0.8).astype(np.float32), SR)
# --- anclajes ---
A = lambda i, fr=0: L[i]['ini'] + fr * (L[i]['fin'] - L[i]['ini'])
def WS(i, s, fb=0.5):
    for w in L[i]['palabras']:
        if re.sub(r'[^a-záéíóúñü]', '', w['w'].lower()).startswith(s): return w['ini']
    return A(i, fb)
def F(sub):
    m = sorted(glob.glob(f'{R}/**/*{sub}*', recursive=True)); assert m, sub; return os.path.relpath(m[0], R)
E = []; ev = lambda tt, f, db: E.append(['*', round(tt, 3), f, db])
WH = [f'whoosh/swishes-sound-pack__swish_{k}.wav' for k in (1, 3, 5, 7, 9, 11, 13, 2, 4)]
POP = ['pop/3-pop-sounds__pop1.wav', 'pop/3-pop-sounds__pop2.wav', 'pop/3-pop-sounds__pop3.wav', 'pop/58-random-sound-effects__pop_01.wav']
STEP = ['golpe/sound-effects-pack__step1.wav', 'golpe/sound-effects-pack__step2.wav', 'golpe/sound-effects-pack__step3.wav', 'golpe/sound-effects-pack__step4.wav']
GRASS = ['golpe/sound-effects-pack__grassy_footstep2.wav', 'golpe/sound-effects-pack__grassy_footstep3.wav', 'golpe/sound-effects-pack__grassy_footstep4.wav']
CREAK = [F('creak1'), F('creak2'), F('creak3')]
# barridos de cámara: mismas claves 'latigo' del motor
LAT = [A(1), A(2), A(5), A(7), A(8), A(10, .7), A(14), A(15), A(16), A(18), A(18, .33), A(18, .66), A(19), A(22), A(23), A(25), A(26), A(27, .62), A(28)]
for k, tt in enumerate(LAT): ev(tt - 0.07, WH[k % len(WH)], -16); ev(tt - 0.03, 'whoosh/100-cc0-sfx-2__sfx100v2_air_01.wav', -26)
# cortes: pequeño "tic" de papel (cutout)
for tt in [A(3), A(6), A(11), A(12), A(13), A(17), A(20), A(24), A(27), A(30), A(31)]: ev(tt - 0.02, 'papel/58-random-sound-effects__card_swipe_01.wav', -24)
# ambiente nocturno (grillos) por tramos, viento en la línea 11
for t0 in np.arange(0, A(30), 7.5):
    if not (A(11) <= t0 < A(12)) and not (A(17) <= t0 < A(18)): ev(t0, 'propio/grillos.wav', -33)
ev(A(11) - 0.3, 'propio/viento.wav', -16); ev(A(11, .4), 'propio/viento.wav', -14); ev(A(11, .35), CREAK[0], -18)
ev(A(11, .6), CREAK[1], -17); ev(A(11, .8), 'mecanico/' + os.path.basename(F('small_chain_rattle')), -24)
# cuerdas que crujen al tensarse
for tt in [A(0, .3), A(1, .4), A(4, .1), A(23, .5), A(26, .2), A(26, .45)]: ev(tt, CREAK[int(tt) % 3], -26)
# nudos (amarrar): tela + cuerda
for tt in [A(1, .6), WS(5, 'nudo', .2), WS(5, 'doble', .3), A(31, .3), A(31, .55)]: ev(tt, 'papel/50-rpg-sound-effects__clothbelt.wav', -19); ev(tt + 0.12, 'papel/50-rpg-sound-effects__cloth3.wav', -23)
ev(WS(26, 'nudo', .75), 'papel/50-rpg-sound-effects__clothbelt2.wav', -16); ev(WS(26, 'nudo', .75) + 0.05, 'propio/sub.wav', -20)
# sellos y tarjetas
ev(WS(5, 'doble', .3), 'golpe/100-cc0-sfx__hit_02.wav', -17); ev(A(31, .55), 'golpe/100-cc0-sfx__hit_02.wav', -17)
RELOJ = [A(8), A(11), A(15), A(20), A(28), A(30), A(31)]
for k, tt in enumerate(RELOJ): ev(tt, POP[k % 4], -19); ev(tt + 0.05, 'clic/interface-sounds__tick_001.wav', -22)
ev(A(2, .15), POP[1], -20)
# globos de diálogo
for tt in [A(14, .3), WS(6, 'tomás', .65), WS(7, 'ya', .2), WS(9, 'carpa', .8), A(30, .05)]: ev(tt - 0.02, POP[2], -18)
# subtítulos: sin sonido (la voz manda)
# flashback de la panadería: rebobinado suave + campanita
ev(A(3) - 0.1, 'ui/interface-sounds__glitch_002.wav', -24); ev(A(3, .25), 'propio/boing.wav', -24); ev(A(3, .4), 'whoosh/air-whoosh__whoosh2_0.wav', -20)
for k in range(3): ev(A(4, .05) + k * .15, POP[k], -21)
# Elías ronca / grita
ev(A(2, .2), 'propio/crujido.wav', -27); ev(A(14, .3), 'golpe/sound-effects-pack__shouldergrab.wav', -21)
# mamá: pasos de entrada y señala
for k in range(3): ev(A(6, .35) + k * .18, STEP[k], -23)
# camping: tela de la carpa
ev(A(8, .3), 'papel/50-rpg-sound-effects__cloth1.wav', -20); ev(A(12), 'papel/50-rpg-sound-effects__cloth4.wav', -16); ev(A(12, .05), 'papel/50-rpg-sound-effects__cloth2.wav', -20)
# susto: no hay casa
tn = WS(12, 'no', .4); ev(tn, 'propio/sub.wav', -15); ev(tn, 'golpe/100-cc0-sfx__slam_02.wav', -22); ev(tn + 0.02, 'whoosh/rpg-sound-pack__swing2.wav', -20)
# Lu llora y se va: pasitos
for k in range(5): ev(A(10, .1) + k * .16, STEP[k % 4], -26)
# bici: timbre, cadena, pedaleo
ev(A(15, .05), 'propio/timbre.wav', -18); ev(A(18, .02), 'propio/timbre.wav', -20)
for t0, t1 in [(A(15), A(15, .8)), (A(18), A(19, .05))]:
    for tt in np.arange(t0, t1, 0.42): ev(tt, 'mecanico/' + os.path.basename(F('small_chain_rattle')), -30)
ev(A(19, .05), 'golpe/sound-effects-pack__scrape1.wav', -17); ev(A(19, .1), 'mecanico/' + os.path.basename(F('spring_03')), -22)
# catalejo
ev(A(17), 'mecanico/' + os.path.basename(F('lock_open_01')), -20); ev(A(17, .02), 'ui/interface-sounds__maximize_003.wav', -22)
# conejo encontrado: impacto + brillo
tc = A(19, .5); ev(tc, 'propio/sub.wav', -17); ev(tc, 'ui/interface-sounds__confirmation_002.wav', -20)
# puente y agua, maizal
ev(A(18, .05), 'agua/30-cc0-sfx-loops__water_flowing.wav', -30); ev(A(18, .38), 'papel/58-random-sound-effects__cards_riffle_shuffle_01.wav', -24)
# pueblo en el cielo: brillo ascendente, fogata
ev(A(20, .2), 'propio/riser.wav', -24); ev(A(20, .35), 'ui/interface-sounds__confirmation_004.wav', -21)
ev(A(21), 'agua/boiling-water-loops__cooking_without_cover_01.wav', -34)
for k in range(4): ev(A(22, .1) + k * .3, POP[k], -24)
# clímax: saltos, casas que casi lo aplastan
ev(A(25, .1), 'golpe/sound-effects-pack__stumble.wav', -18)
for k, tt in enumerate([A(25, .15), A(25, .62)]): ev(tt, 'propio/boing.wav', -19); ev(tt + 0.45, GRASS[k], -18)
for tt in [A(25, .08), A(25, .5)]: ev(tt - 0.15, 'whoosh/rpg-sound-pack__swing.wav', -16); ev(tt + 0.42, 'golpe/100-cc0-sfx__slam_05.wav', -16); ev(tt + 0.42, 'propio/sub.wav', -15); ev(tt + 0.44, 'golpe/80-cc0-rpg-sfx__wood_03.wav', -20)
# trepar por la cuerda
for k in range(5): ev(A(26) + k * .22, 'papel/50-rpg-sound-effects__cloth%d.wav' % (1 + k % 4), -22)
# silencio y miradas: un "tic" por cada par de ojos
for k in range(6): ev(A(27, .25) + k * .09, 'clic/interface-sounds__tick_004.wav', -24)
# la casa baja y abre la puerta
ev(A(28), 'propio/riser.wav', -27); ev(A(28, .7), 'golpe/100-cc0-sfx__wooden_02.wav', -18); ev(A(28, .74), 'mecanico/' + os.path.basename(F('dooropen_1')), -18)
# regreso volando
ev(A(29), 'propio/viento.wav', -24)
# mañana: gallo no; estirarse y "¡nunca dormí tan bien!"
ev(A(30), 'papel/50-rpg-sound-effects__cloth2.wav', -20); ev(WS(30, 'lu', .75), 'whoosh/swishes-sound-pack__swish_6.wav', -20)
# final: campanita suave en las luces
ev(A(32, .4), 'ui/interface-sounds__confirmation_001.wav', -25)
# pasos por zancada en tramos de caminar del motor (60 px de fase por paso)
for t0, t1, x0, x1 in [(A(1, .3), A(1, .55), 1300, 1400), (A(8), A(8, .6), 1670, 1850), (A(9), A(9, .45), 1510, 1690), (A(26, .45), A(26, .45) + .4, 7400, 7430)]:
    pasos = max(2, int(abs(x1 - x0) / 60))
    for k in range(pasos): ev(t0 + (t1 - t0) * (k + .5) / pasos, STEP[k % 4] if x0 < 2500 else GRASS[k % 3], -25)
for e in E:
    assert os.path.exists(f'{R}/{e[2]}'), e[2]
E = [e for e in E if 0 <= e[1] < D['dur']]
E.sort(key=lambda e: e[1]); json.dump(E, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print(len(E), 'eventos')
