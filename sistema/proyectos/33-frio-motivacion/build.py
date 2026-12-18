#!/usr/bin/env python3
"""Estilo FRÍO "Nadie va a venir a salvarte" (sistema/ESTILO_FRIO.md) con el motor de capas.

Herramientas:
- Gradación fría por clip con ffmpeg (saturación 0.22, sombras azules, negros aplastados, cámara lenta 0.8x).
- Motor de capas: push-in lento, viñeta como capa PNG, subtítulos palabra por palabra.
- Post: grano de película con ffmpeg; mezcla con cama de lluvia sintetizada, piano y 3 golpes graves.

Subtítulos nuevos: una frase a la vez, centrada, en 1-2 líneas equilibradas. Cada palabra aparece cuando
se dice (fundido 0.22 s + subida de 8 px). La palabra clave va en azul frío #6FA8FF en negrita.

  python3 build.py && python3 ../../engine/motor/mezcla.py audio.json audio.wav
  python3 ../../engine/motor/render.py timeline.json --preview 0.5 -o preview_540x960.mp4
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'engine', 'motor'))
import capas as CP

RAW = os.path.join(HERE, '..', '28-frio', 'clips_raw')
CLIPS = os.path.join(HERE, 'clips'); os.makedirs(CLIPS, exist_ok=True)
AZUL = [111, 168, 255]; BLANCO = [236, 240, 245]; NEGRO = [4, 6, 9]
CX = 0.46

# --- tiempos: palabras de ElevenLabs + las pausas que se agregaron a la voz ---
GAPS = [(10.50, 0.5), (21.00, 0.4), (34.60, 0.9)]
def ajusta(t): return t + sum(g for a, g in GAPS if t >= a)
W = []
prev_fin = 0.0
for w, a, b in json.load(open(os.path.join(HERE, 'words_el.json'))):
    # ElevenLabs adelanta el inicio de la palabra que sigue a una pausa: se estima por su duración
    if a - prev_fin > 0.25: a = max(a, b - (0.075 * len(w) + 0.18))
    W.append([w, round(ajusta(a), 3), round(ajusta(b), 3)]); prev_fin = b
FIN_VOZ = W[-1][2]
DUR = round(FIN_VOZ + 1.0, 2)

# frases: (índice primera palabra, índice última, palabra clave o None)
FRASES = [(0, 5, 'salvarte.'), (6, 8, 'motivación.'), (9, 15, None), (16, 19, 'llegar.'), (20, 24, 'mueve.'),
          (25, 29, 'haces...'), (30, 33, 'ganas.'), (34, 40, None), (41, 45, 'meses.'), (46, 49, None),
          (50, 54, 'esperar.'), (55, 60, 'sola'), (61, 67, 'teléfono.'), (68, 69, None), (70, 71, 'aplausos.'),
          (72, 75, None), (76, 81, 'tú.')]

# --- planos: (inicio, fin, clip, segundo de origen) ---
NEG_T0 = W[71][2] + 0.25                      # corte a negro antes de la frase final
PLANOS = [(0.0, 3.6, '229537', 2.0), (3.6, 6.65, '19044', 0.5), (6.65, W[20][1], '20112', 2.0),
          (W[20][1], W[25][1], '345996', 1.0), (W[25][1], W[34][1], '8257', 1.0), (W[34][1], W[41][1], '215407', 8.0),
          (W[41][1], W[46][1], '197974', 1.0), (W[46][1], W[50][1], '169445', 4.0), (W[50][1], W[55][1], '130979', 6.0),
          (W[55][1], W[61][1], '107240', 3.0), (W[61][1], W[68][1], '42408', 3.0), (W[68][1], NEG_T0, '52101', 0.5),
          (NEG_T0, W[72][1], None, 0), (W[72][1], DUR, '282995', 2.0)]


# ajustes por clip: recorte previo (quita marcos), foco horizontal del recorte vertical y brillo extra
PRE = {'229537': dict(crop='iw:990:0:165', fx=0.62), '19044': dict(fx=0.30, br=0.07), '8257': dict(fx=0.35),
       '42408': dict(fx=0.45, br=0.07)}


def gradua(clip, src, dur):
    """Recorta, pasa a vertical y aplica la gradación fría. Cámara lenta 0.8x."""
    out = os.path.join(CLIPS, f'{clip}.mp4')
    if os.path.exists(out): return out
    p = PRE.get(clip, {}); pre = f"crop={p['crop']}," if 'crop' in p else ''
    vf = (f'setpts=1.25*PTS,{pre}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*{p.get("fx", 0.5)}:0,'
          f'eq=saturation=0.22:contrast=1.18:brightness={-0.035 + p.get("br", 0):.3f}:gamma=0.93,'
          'colorbalance=rs=-0.05:gs=-0.01:bs=0.08:rm=-0.03:bm=0.05:rh=-0.02:bh=0.03,fps=30')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(src), '-i', os.path.join(RAW, f'{clip}.mp4'), '-t', str(dur / 1.25 + 0.6),
                    '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', out], check=True)
    return out


def vineta():
    p = os.path.join(HERE, 'vineta.png')
    if os.path.exists(p): return p
    y, x = np.mgrid[0:1920, 0:1080]; d = np.sqrt(((x - 540) / 620) ** 2 + ((y - 900) / 1050) ** 2)
    a = np.clip((d - 0.55) / 0.6, 0, 1) ** 1.6 * 235
    im = np.zeros((1920, 1080, 4), np.uint8); im[..., 3] = a.astype(np.uint8)
    Image.fromarray(im, 'RGBA').save(p); return p


def L(tipo, t0, t1, **k):
    d = {'tipo': tipo, 't0': round(t0, 3), 't1': round(t1, 3)}; d.update(k); return d


def subtitulos():
    capas = []; MAXW = 740
    for n, (i0, i1, clave) in enumerate(FRASES):
        gancho = n == 0
        tam = 84 if gancho else 64; tam_k = 96 if gancho else 72
        fN = ImageFont.truetype(CP.FUENTES['pop_r'], tam); fK = ImageFont.truetype(CP.FUENTES['pop'], tam_k)
        ws = list(range(i0, i1 + 1))
        anch = [(fK if W[i][0] == clave else fN).getlength(W[i][0]) for i in ws]; esp = fN.getlength(' ')
        # 1 o 2 líneas equilibradas
        total = sum(anch) + esp * (len(ws) - 1); lineas = [ws]
        if total > MAXW:
            mejor = None
            for c in range(1, len(ws)):
                a = sum(anch[:c]) + esp * (c - 1); b = sum(anch[c:]) + esp * (len(ws) - c - 1)
                if mejor is None or max(a, b) < mejor[0]: mejor = (max(a, b), c)
            lineas = [ws[:mejor[1]], ws[mejor[1]:]]
        alto_l = tam * 1.34; y0 = 0.50 * 1920 - alto_l * (len(lineas) - 1) / 2 + tam * 0.36   # línea base de la 1.ª línea
        fin = (W[FRASES[n + 1][0]][1] - 0.05) if n + 1 < len(FRASES) else DUR
        if n + 1 < len(FRASES) and W[FRASES[n + 1][0]][1] >= NEG_T0 > W[i1][2]: fin = NEG_T0 + 0.05
        for li, linea in enumerate(lineas):
            la = [anch[ws.index(i)] for i in linea]; x = CX * 1080 - (sum(la) + esp * (len(linea) - 1)) / 2
            base = y0 + li * alto_l
            for i, wpx in zip(linea, la):
                w, a, b = W[i]; k = w == clave; cx = (x + wpx / 2) / 1080; x += wpx + esp
                bt = (fK if k else fN).getbbox(w, anchor='ls'); cy = (base + (bt[1] + bt[3]) / 2) / 1920
                t_in = 0.0 if gancho else a - 0.04
                capas.append(L('texto', t_in, fin, texto=w, fuente='pop' if k else 'pop_r', tam=tam_k if k else tam,
                               rgb=AZUL if k else BLANCO, x=cx, z=200,
                               y=[[0, cy + 8 / 1920, 'out'], [0.22, cy]] if not gancho else cy,
                               opacidad=[[0, 0, 'lin'], [0.22, 1]] if not gancho else 1,
                               sombra={'blur': 22, 'opacidad': 0.9, 'dy': 3}))
    return capas


def ensamblar():
    capas = []
    for n, (t0, t1, clip, src) in enumerate(PLANOS):
        if clip is None: continue
        d = t1 - t0; f = gradua(clip, src, d + 0.6)
        hijos = [L('video', t0, t1, src=f, ajuste='cubrir', escala=[[0, 1.0, 'lin'], [d, 1.055]], **({'brillo': 0.72} if clip == '282995' else {}))]
        op = 1
        if PLANOS[n + 1:n + 2] and PLANOS[n + 1][2] is None: op = [[0, 1, 'hold'], [d - 0.3, 1, 'lin'], [d, 0]]
        if n == len(PLANOS) - 1: op = [[0, 0, 'lin'], [0.3, 1]]
        capas.append(L('grupo', t0, t1, z=n, capas=hijos, r_max=1.0, opacidad=op))
    capas.append(L('imagen', 0, DUR, src=vineta(), ancho=1.0, z=150))
    capas.append(L('color', DUR - 0.6, DUR, rgb=NEGRO, z=300, opacidad=[[0, 0, 'lin'], [0.6, 1]]))
    return capas + subtitulos()


def lluvia():
    """Cama de lluvia sintetizada; se calla en el corte a negro (silencio antes de la frase final)."""
    p = os.path.join(HERE, 'lluvia.wav'); a, b = NEG_T0 - 0.2, W[72][1]
    env = f"volume='if(between(t,{a:.2f},{b:.2f}),0,1)':eval=frame"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anoisesrc=c=pink:r=44100:a=0.5:d={DUR}',
                    '-af', f'highpass=f=400,lowpass=f=6000,volume=0.9,afade=t=in:d=1,{env}', p], check=True)
    return p


def audio_cfg():
    sfx = [[lluvia(), 0.0, 0.10]]
    for i in (29, 54, 81): sfx.append(['boom', W[i][1], 0.35])      # golpes graves: "haces", "esperar", "tú"
    sfx.append(['riser', NEG_T0 - 1.6, 0.18])
    musica = os.path.join(HERE, '..', '..', 'musica', 'The3amAssociation_-_Gmin_Piano_Improv_(Friday).mp3')
    return {'dur': DUR, 'voz': {'file': os.path.join(HERE, 'voz_will.mp3')},
            'musica': {'file': musica, 'vol': 0.14, 'duck': 0.55, 'segs': [[0, NEG_T0, 0.0], [W[72][1], DUR, NEG_T0 + 0.3]]},
            'sfx': sfx}


if __name__ == '__main__':
    json.dump({'ancho': 1080, 'alto': 1920, 'fps': 30, 'dur': DUR, 'fondo': NEGRO, 'capas': ensamblar(),
               'audio': os.path.join(HERE, 'audio.wav')}, open(os.path.join(HERE, 'timeline.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(audio_cfg(), open(os.path.join(HERE, 'audio.json'), 'w'), ensure_ascii=False, indent=1)
    durs = [round(b - a, 2) for a, b, c, s in PLANOS]
    print('dur', DUR, '| planos', len(PLANOS), durs, '| negro en', round(NEG_T0, 2))
