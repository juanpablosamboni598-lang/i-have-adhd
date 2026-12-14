"""SFX en capas para a01 (estilo neón), sincronizados con los MISMOS anclajes que remotion/src/neonA01.jsx
(fracciones de línea, palabras dichas, eventos de palancas, puertas y pasos según la zancada del personaje).
Uso: python3 sfx_neon.py <dataA01n.json> <salida.json>   -> lista ['*', segundos, archivo, dB] para mezclar.py
También crea sfx_lib/propio/{sub,riser}.wav (sintetizados aquí, propios)."""
import sys, json, re, numpy as np, soundfile as sf, os
D = json.load(open(sys.argv[1])); L = D['lineas']; R = '/home/user/vg/videos-geopolitica/sfx_lib'
SR = 44100; t = np.arange(int(0.9 * SR)) / SR
sf.write(f'{R}/propio/sub.wav', (np.sin(2 * np.pi * np.cumsum(38 + 70 * np.exp(-t * 9)) / SR) * np.exp(-t * 4.5)).astype(np.float32), SR)
t2 = np.arange(int(1.6 * SR)) / SR; rng = np.random.default_rng(3)
sf.write(f'{R}/propio/riser.wav', (rng.standard_normal(len(t2)) * (t2 / 1.6) ** 2 * 0.5 + np.sin(2 * np.pi * (200 + 500 * t2 ** 2) * t2) * (t2 / 1.6) * 0.3).astype(np.float32), SR)
A = lambda i, fr=0: L[i]['ini'] + fr * (L[i]['fin'] - L[i]['ini'])
def WS(i, s, fb=0.5):
    for w in L[i]['palabras']:
        if re.sub(r'[^a-záéíóúñü]', '', w['w'].lower()).startswith(s): return w['ini']
    return A(i, fb)
def bez(x1, y1, x2, y2):
    def f(u):
        lo, hi = 0.0, 1.0
        for _ in range(40):
            m = (lo + hi) / 2; bx = 3 * (1 - m) ** 2 * m * x1 + 3 * (1 - m) * m ** 2 * x2 + m ** 3
            lo, hi = (m, hi) if bx < u else (lo, m)
        m = (lo + hi) / 2; return 3 * (1 - m) ** 2 * m * y1 + 3 * (1 - m) * m ** 2 * y2 + m ** 3
    return f
EIO, ERUN = bez(.65, 0, .35, 1), bez(.4, 0, .6, 1)
E = []; ev = lambda tt, f, db: E.append(['*', round(tt, 3), f, db])
G = lambda n: f'golpe/{n}'; M = lambda n: f'metal/100-cc0-sfx-2__sfx100v2_{n}.wav'
WH = [f'whoosh/swishes-sound-pack__swish_{k}.wav' for k in (1, 3, 5, 7, 9, 11, 13)] + ['whoosh/air-whoosh__whoosh2_0.wav']
STEP = ['golpe/sound-effects-pack__hard_footstep1.wav', 'golpe/sound-effects-pack__hard_footstep2.wav', 'golpe/sound-effects-pack__hard_footstep3.wav', 'golpe/sound-effects-pack__hard_footstep4.wav']
POP = ['pop/3-pop-sounds__pop1.wav', 'pop/3-pop-sounds__pop2.wav', 'pop/3-pop-sounds__pop3.wav']
SW = ['clic/100-cc0-sfx-2__sfx100v2_switch_01.wav', 'clic/100-cc0-sfx-2__sfx100v2_switch_02.wav', 'clic/100-cc0-sfx__switch_01.wav']
tSh = A(0, 0.17)
# --- barridos de cámara (las mismas claves 'latigo' que el motor) ---
for k, tt in enumerate([A(0, .36), A(2), A(4), A(8), A(11), A(12), A(14), WS(14, 'entró', .75) - .2, A(16), A(17), A(18), A(19)]):
    ev(tt - 0.06, WH[k % len(WH)], -15); ev(tt - 0.02, 'whoosh/100-cc0-sfx-2__sfx100v2_air_02.wav', -24)
# cortes a negro: golpe sordo + baja de corriente
for tt in [A(6, .58), A(8, .46), A(15), A(10)]: ev(tt - 0.05, 'propio/sub.wav', -17); ev(tt - 0.07, 'electrico/electricity-game-sound-pack__powerdown.wav', -27)
# --- gancho: el farol ---
ev(A(0, .1), M('metal_hit_01'), -15); ev(A(0, .11), 'whoosh/swishes-sound-pack__swish_2.wav', -22)
ev(tSh, M('glass_01'), -9); ev(tSh + 0.03, M('glass_04'), -13); ev(tSh, 'propio/sub.wav', -10); ev(tSh + 0.01, G('100-cc0-sfx__slam_02.wav'), -16); ev(tSh + 0.05, 'electrico/electricity-game-sound-pack__hit.wav', -24)
ev(A(0, .36), 'papel/50-rpg-sound-effects__cloth2.wav', -20)
for tt in (A(0, .66), A(0, .78)): ev(tt, 'electrico/electricity-game-sound-pack__chargestart.wav', -25); ev(tt + 0.1, 'clic/100-cc0-sfx__switch_02.wav', -22)
ev(A(0, .64), POP[0], -18); ev(A(11, .47), POP[1], -18); ev(A(8, .7), POP[2], -18)
# --- reglas ---
for k in range(3): ev(WS(2, 'tres', .6) + k * .18, 'ui/interface-sounds__maximize_00%d.wav' % (k + 1), -21)
ev(A(3, .15), 'ui/interface-sounds__glitch_002.wav', -21); ev(A(3, .4), POP[0], -19)
EVP = [(A(4, .1), 1), (A(4, .24), 0), (A(4, .34), 1), (A(4, .48), 1), (A(4, .62), 0), (A(4, .76), 0), (A(6, .12), 1), (A(7, .9), 0), (A(8, .08), 1), (A(8, .22), 1),
       (A(9, .95), 0), (WS(12, 'primera', .25), 1), (WS(14, 'subió', .2), 0), (WS(14, 'bajó', .45), 1)]
for k, (tt, ab) in enumerate(EVP): ev(tt, SW[k % 3], -14 if ab else -16); ev(tt + 0.02, M('metal_0%d' % (1 + k % 5)), -22)
ev(WS(5, 'una', .25), 'mecanico/80-cc0-rpg-sfx__lock_01.wav', -14); ev(WS(5, 'sola', .3), 'propio/sub.wav', -15); ev(WS(5, 'sola', .3), G('100-cc0-sfx__hit_02.wav'), -18)
ev(A(5, .6), 'electrico/electricity-game-sound-pack__powerdown.wav', -21)
# --- puertas ---
for a, b in [(A(6, .4), A(6, .56)), (A(8, .33), A(8, .48)), (WS(14, 'entró', .75) - .25, A(15))]:
    ev(a - 0.3, 'mecanico/100-cc0-sfx-2__sfx100v2_door_02.wav', -18); ev(b, 'mecanico/100-cc0-sfx__door_close_02.wav', -15)
ev(A(19, .55), 'mecanico/100-cc0-sfx-2__sfx100v2_door_04.wav', -17)
# --- pasos: mismos tramos y curvas que el motor; un paso cada media zancada (80 px andando, 120 corriendo) ---
TRAMOS = [(0, A(0, .1), 120, 375, 0), (A(10), A(10, .55), 1430, 1760, 0), (WS(12, 'sentó', .7) - .25, WS(12, 'sentó', .7), 1880, 1760, 0),
          (WS(14, 'bajó', .45), WS(14, 'entró', .75) - .25, 1925, 2300, 1), (A(15), A(15, .3), 2580, 2730, 0), (A(19), A(19, .75), 920, 210, 0),
          (A(6, .12), A(6, .5), 1960, 2300, 1), (A(6, .6), A(6, .8), 2570, 2680, 1), (A(8, .22), A(8, .4), 1880, 2300, 1), (A(8, .5), A(8, .7), 2570, 2680, 0)]
n = 0
for t0, t1, x0, x1, run in TRAMOS:
    e = ERUN if run else EIO; zz = 120 if run else 80; prev = None
    for tt in np.arange(t0, t1, 1 / 120):
        x = x0 + (x1 - x0) * e((tt - t0) / (t1 - t0)); c = int(np.floor(x / zz))
        if prev is not None and c != prev: ev(tt, STEP[n % 4], -19 if run else -23); n += 1
        prev = c
# --- trampillas y caídas ---
for tt in (A(7, .22), WS(9, 'mal', .6)):
    ev(tt, 'mecanico/100-cc0-sfx-2__sfx100v2_door_05.wav', -14); ev(tt, 'ui/interface-sounds__error_004.wav', -15); ev(tt + 0.05, 'propio/sub.wav', -14)
    ev(tt + 0.1, 'whoosh/100-cc0-sfx-2__sfx100v2_air_03.wav', -17); ev(tt + 0.95, G('100-cc0-sfx__slam_05.wav'), -24)
    for j in range(3): ev(tt + 0.25 + j * 0.42, 'ui/interface-sounds__error_002.wav', -24)
# --- lámpara ---
ev(A(8, .4), 'electrico/electricity-game-sound-pack__powerup.wav', -20); ev(A(8, .5), 'clic/100-cc0-sfx__switch_01.wav', -19)
ev(WS(9, 'adivinó', .1), POP[1], -21)
# --- el héroe ---
ev(A(10, .45), 'ui/interface-sounds__confirmation_002.wav', -21)
ev(A(11), POP[0], -22); [ev(A(11) + .2 + j * .25, POP[j % 3], -23) for j in range(3)]
ev(WS(12, 'sentó', .7), 'papel/50-rpg-sound-effects__cloth3.wav', -18); ev(WS(12, 'sentó', .7) + .05, G('50-rpg-sound-effects__dropleather.wav'), -21)
# reloj acelerado (10 minutos en segundos)
tt, paso = A(13), 0.24
while tt < A(13, .85): ev(tt, 'clic/interface-sounds__tick_001.wav', -22); tt += paso; paso = max(0.05, paso * 0.88)
[ev(A(13) + .2 + j * .25, POP[j % 3], -23) for j in range(3)]
tc = WS(15, 'tocó', .6) + .15
ev(tc, 'agua/40-cc0-water-splash-slime-sfx__slime_02.wav', -18); ev(tc, 'electrico/electricity-game-sound-pack__hit.wav', -20); ev(tc, 'propio/sub.wav', -19)
ev(WS(15, 'caliente', .85) - .1, G('100-cc0-sfx__hit_01.wav'), -17); ev(WS(15, 'caliente', .85) - .1, POP[2], -19)
# --- explicación: tableros ---
for i in range(3):
    t0 = A(16 + i); d = L[16 + i]['fin'] - t0
    ev(t0 + .15, 'electrico/electricity-game-sound-pack__chargestart.wav', -24); ev(t0 + .2, 'ui/interface-sounds__maximize_004.wav', -21)
    ev(t0 + d * .55, G('100-cc0-sfx__hit_03.wav'), -17); ev(t0 + d * .55, 'ui/interface-sounds__confirmation_00%d.wav' % (i + 1), -19)
# --- HUD (bajan los condenados) ---
for tt in (A(7, .25), WS(9, 'mal', .6)): ev(tt + .05, 'ui/interface-sounds__back_002.wav', -22)
# --- final ---
q = A(19, .55); ev(q - 1.6, 'propio/riser.wav', -20); ev(q, 'propio/sub.wav', -14); ev(q, G('100-cc0-sfx__slam_01.wav'), -18); ev(q + .28, POP[0], -16)
E.sort(key=lambda e: e[1]); json.dump(E, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print(len(E), 'eventos')
