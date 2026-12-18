#!/usr/bin/env python3
""""Nadie va a venir a salvarte" rehecho en el estilo "estrategia" (sistema/referencias/FICHAS_ESTRATEGIA.md).

Estructura de la ficha: gancho en 1.ª persona -> lo que hace todo el mundo -> estrategia con nombre
("la regla de una sola cosa") -> ejemplo concreto -> porqué -> segundo nivel -> frase de transformación.
Un plano por frase; palabra guía serif itálica al centro sobre imagen; bloque titular (serif fina + Poppins
ExtraBold) en las frases clave; fondos foto / blanco / negro; tarjetas redondeadas para los ejemplos.

  python3 build.py && python3 ../../engine/motor/mezcla.py audio.json audio.wav
  python3 ../../engine/motor/render.py timeline.json --preview 0.5 -o preview_540x960.mp4
"""
import json, os, subprocess, sys
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'engine', 'motor'))
import capas as CP

FU = os.path.join(HERE, 'fuente'); VID = os.path.join(HERE, 'clips'); os.makedirs(VID, exist_ok=True)
I = lambda n: f'{FU}/{n}.jpg'
WORDS = json.load(open(os.path.join(HERE, 'words.json')))
T = lambda i: WORDS[i][1]
DUR = 54.6
BLANCO = [246, 245, 242]; NEGRO = [8, 8, 9]; TINTA = [14, 14, 16]; GRIS = [120, 120, 124]
CX = 0.46
USADOS = set()


def usa(s):
    assert s not in USADOS, f'repetida: {s}'
    USADOS.add(s); return s


def L(tipo, t0, t1, **k):
    d = {'tipo': tipo, 't0': round(t0, 3), 't1': round(t1, 3)}; d.update(k); return d


def ancho_txt(txt, fuente, tam): return ImageFont.truetype(CP.FUENTES[fuente], tam).getlength(txt)
def sombra(o=0.55, b=14, dy=4): return {'blur': b, 'opacidad': o, 'dy': dy}


def clip(n):
    """Video de Pixabay a 1080x1920 (recorte centrado), 30 fps, sin audio."""
    out = f'{VID}/{n}.mp4'
    if not os.path.exists(out):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{FU}/{n}.mp4', '-t', '8', '-an', '-vf',
                        'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30',
                        '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', out], check=True)
    return out


PLANOS = []
def plano(t0, t1, capas, fondo=None, guia=None, guia_y=0.50):
    PLANOS.append(dict(t0=t0, t1=t1, capas=capas, fondo=fondo, guia=guia, guia_y=guia_y))


def foto(n, t0, t1, mov='in', **k):
    d = t1 - t0
    kf = {'in': {'escala': [[0, 1.02, 'lin'], [d, 1.10]]}, 'out': {'escala': [[0, 1.12, 'lin'], [d, 1.03]]},
          'izq': {'escala': 1.14, 'x': [[0, 0.55, 'lin'], [d, 0.45]]}, 'der': {'escala': 1.14, 'x': [[0, 0.45, 'lin'], [d, 0.55]]},
          'baja': {'escala': 1.15, 'y': [[0, 0.45, 'lin'], [d, 0.55]]}}[mov]
    kf = dict(kf); kf.update(k)
    return L('imagen', t0, t1, src=usa(I(n)), ajuste='cubrir', **kf)


def video(n, t0, t1, mov='in', **k):
    d = t1 - t0
    kf = {'in': {'escala': [[0, 1.0, 'lin'], [d, 1.07]]}, 'out': {'escala': [[0, 1.08, 'lin'], [d, 1.0]]}}[mov]
    kf = dict(kf); kf.update(k)
    return L('video', t0, t1, src=usa(clip(n)), ajuste='cubrir', **kf)


def tarjeta(n, t0, t1, y=0.56, ancho=0.66, alto=0.44):
    d = t1 - t0
    return L('imagen', t0, t1, src=usa(I(n)), ancho=ancho, alto=alto, radio=40, x=CX, y=y,
             sombra=sombra(0.18, 30, 12), escala=[[0, 0.94, 'out'], [0.25, 1.0, 'lin'], [d, 1.03]],
             opacidad=[[0, 0, 'lin'], [0.12, 1]])


def bloque(t0, t1, lineas, rgb, y=0.48, max_w=760, sh=None):
    """lineas: [(texto, fuente, tam, t_aparece)]. Contexto serif fina; la clave Poppins ExtraBold con empuje 1.08 -> 1."""
    out = []; filas = []
    for txt, fu, tam, ta in lineas:
        w = max(ancho_txt(l, fu, tam) for l in txt.split('\n'))
        if w > max_w: tam = int(tam * max_w / w)
        filas.append((txt, fu, tam, ta, tam * (0.95 if fu.startswith('pop') else 0.82) * len(txt.split('\n'))))
    total = sum(f[4] for f in filas) + 8 * (len(filas) - 1); yy = y * 1920 - total / 2
    for txt, fu, tam, ta, h in filas:
        cy = (yy + h / 2) / 1920; yy += h + 8; clave = fu.startswith('pop')
        k = {'escala': [[0, 1.08, 'out'], [0.22, 1.0, 'lin'], [max(t1 - ta, 0.3), 1.02]]} if clave else {}
        if sh: k['sombra'] = sh
        out.append(L('texto', ta, t1, texto=txt, fuente=fu, tam=tam, rgb=rgb, x=CX, y=cy, interlineado=-0.12 if clave else 0.0,
                     opacidad=[[0, 0, 'lin'], [0.08, 1]], **k))
    return out


C = lambda s, t, tam=74: (s, 'serif_r', tam, t)
K = lambda s, t, tam=170: (s, 'pop_xb', tam, t)
W_ = [255, 255, 255]; SH = sombra(0.6, 16, 4)

# =====================================================================
# 1. GANCHO: frase visible desde el cuadro 0 sobre el sujeto (mirada directa)
plano(0, T(6), [foto('rostro1', 0, T(6), escala=[[0, 1.18, 'lin'], [T(6), 1.28]], brillo=0.55),
                *bloque(0, T(6), [C('Nadie va a venir', 0), K('A SALVARTE', 0, 160)], W_, sh=SH)])
plano(T(6), T(11), [foto('libreta1', T(6), T(11), mov='in')], guia='clara')
plano(T(11), T(15), [foto('libreta0', T(11), T(15), mov='der')], guia='clara')
plano(T(15), T(17), bloque(T(15), T(17), [C('haría', T(15)), K('ESTO', T(16), 220)], TINTA), fondo=BLANCO)
# 2. LO QUE HACE TODO EL MUNDO
plano(T(17), T(22), [foto('espera0', T(17), T(22), mov='in')], guia='clara')
plano(T(22), T(25), [tarjeta('calendario0', T(22), T(25))], fondo=BLANCO, guia='oscura', guia_y=0.28)
plano(T(25), T(28), [video('v_cama0', T(25), T(28))], guia='clara')
plano(T(28), T(31), [foto('telefono0', T(28), T(31), mov='izq', bn=True)], guia='clara')
plano(T(31), T(34), bloque(T(31), T(34), [C('Y nunca', T(31)), K('LLEGA.', T(33), 190)], TINTA), fondo=BLANCO)
# 3. LA ESTRATEGIA CON NOMBRE
plano(T(34), T(40), bloque(T(34), T(40), [C('Yo aplicaría una regla', T(34)), C('que llamaría', T(38))], W_), fondo=NEGRO)
plano(T(40), T(46), bloque(T(40), T(46), [C('la regla de', T(40)), K('UNA SOLA\nCOSA', T(43), 170)], W_), fondo=NEGRO)
# 4. EL EJEMPLO
plano(T(46), T(48), [foto('nota2', T(46), T(48), mov='in')], guia='clara')
plano(T(48), T(53), [video('v_escribe0', T(48), T(53))], guia='clara')
plano(T(53), T(57), [tarjeta('nota1', T(53), T(57))], fondo=BLANCO, guia='oscura', guia_y=0.28)
plano(T(57), T(59), [L('texto', T(57), T(59), texto='No diez.', fuente='pop_r', tam=64, rgb=GRIS, x=CX, y=0.48)], fondo=BLANCO)
plano(T(59), T(60), bloque(T(59), T(60), [K('UNA.', T(59), 240)], W_), fondo=NEGRO)
plano(T(60), T(63), [foto('despertador0', T(60), T(63), mov='in')], guia='clara')
plano(T(63), T(68), [foto('telefono1', T(63), T(68), mov='baja')], guia='clara')
plano(T(68), T(70), [foto('levantarse0', T(68), T(70), mov='in', bn=True)], guia='clara')
plano(T(70), T(72), [video('v_correr1', T(70), T(72))], guia='clara')
# 5. EL PORQUÉ
plano(T(72), T(75), bloque(T(72), T(75), [K('¿Por qué\nfunciona?', T(72), 130)], TINTA), fondo=BLANCO)
plano(T(75), T(80), [foto('cerebro0', T(75), T(80), mov='in')], guia='clara')
plano(T(80), T(83), [video('v_escribe1', T(80), T(83), bn=True)], guia='clara')
plano(T(83), T(89), bloque(T(83), T(89), [C('La motivación llega', T(83)), K('DESPUÉS', T(86), 190)], W_), fondo=NEGRO)
# 6. SEGUNDO NIVEL
plano(T(89), T(94), [foto('correr0', T(89), T(94), mov='in', bn=True)], guia='clara')
plano(T(94), T(97), [video('v_correr0', T(94), T(97))], guia='clara')
plano(T(97), T(100), [foto('caminar1', T(97), T(100), mov='in')], guia='clara')
plano(T(100), T(106), [foto('confianza1', T(100), T(106), mov='in', brillo=0.5),
                       *bloque(T(100), T(106), [C('confías un poco más', T(100)), K('EN TI', T(104), 200)], W_, sh=SH)])
plano(T(106), T(112), [foto('rostro0', T(106), T(112), mov='in', bn=True)], guia='clara')
plano(T(112), T(117), bloque(T(112), T(117), [C('lo que nadie', T(112)), K('TE PUEDE\nDAR', T(114), 160)], W_), fondo=NEGRO)
# 7. FRASE DE TRANSFORMACIÓN + CIERRE
plano(T(117), T(125), [foto('caminar0', T(117), T(125), mov='in')], guia='clara')
plano(T(125), T(130), [foto('cima1', T(125), T(130), mov='baja')], guia='clara')
plano(T(130), T(135), [foto('cima0', T(130), T(135), mov='in', brillo=0.6),
                       *bloque(T(130), T(135), [C('la persona que se', T(130)), K('SALVA\nSOLA', T(133), 180)], W_, sh=SH)])
plano(T(135), T(139), [], fondo=NEGRO, guia='clara')
plano(T(139), DUR, bloque(T(139), DUR, [C('Por eso tienes que', T(139)), K('IR TÚ.', T(143), 220)], TINTA), fondo=BLANCO)


# =====================================================================
def palabra_guia():
    capas = []
    for p in PLANOS:
        if not p['guia']: continue
        ws = [i for i, (w, a, b) in enumerate(WORDS) if p['t0'] - 0.05 <= a < p['t1'] - 0.05]
        for j, i in enumerate(ws):
            fin = WORDS[ws[j + 1]][1] if j + 1 < len(ws) else min(WORDS[i][2] + 0.4, p['t1'])
            w = WORDS[i][0]
            if p['guia'] == 'clara':
                capas.append(L('texto', WORDS[i][1], fin, texto=w, fuente='serif', tam=74, rgb=W_, x=CX, y=p['guia_y'],
                               z=100, sombra=sombra(0.95, 16, 3)))
            else:
                capas.append(L('texto', WORDS[i][1], fin, texto=w, fuente='pop_r', tam=50, rgb=TINTA, x=CX, y=p['guia_y'], z=100))
    return capas


def ensamblar():
    capas = [L('grupo', p['t0'], p['t1'], z=n, capas=p['capas'], fondo=p['fondo'], r_max=1.0) for n, p in enumerate(PLANOS)]
    return capas + palabra_guia()


def audio_cfg():
    sx = os.path.join(HERE, '..', '31-burberry-motor', 'fuente', 'sfx'); sfx = []
    for p in PLANOS[1:]:
        if any(c.get('radio') == 40 and c['tipo'] == 'imagen' for c in p['capas']): sfx.append([f'{sx}/click.wav', p['t0'], 0.25])
    for t in (T(43), T(143)): sfx.append(['boom', t, 0.45])     # la regla con nombre y el remate
    return {'dur': DUR, 'voz': {'file': os.path.join(HERE, 'voz_will.mp3')},
            'musica': {'file': os.path.join(HERE, '..', '..', 'musica2', 'Robbero_-_The_Power_of_Will.mp3'), 'vol': 0.16, 'duck': 0.5,
                       'segs': [[0, T(135) - 0.1, 20.0], [T(139), DUR, 20.0 + T(139)]]},
            'sfx': sfx}


if __name__ == '__main__':
    json.dump({'ancho': 1080, 'alto': 1920, 'fps': 30, 'dur': DUR, 'fondo': NEGRO, 'capas': ensamblar(),
               'audio': os.path.join(HERE, 'audio.wav')}, open(os.path.join(HERE, 'timeline.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(audio_cfg(), open(os.path.join(HERE, 'audio.json'), 'w'), ensure_ascii=False, indent=1)
    huecos = [(round(a['t1'], 2), round(b['t0'], 2)) for a, b in zip(PLANOS, PLANOS[1:]) if abs(a['t1'] - b['t0']) > 1e-6]
    durs = sorted(p['t1'] - p['t0'] for p in PLANOS)
    print(f'planos {len(PLANOS)} | mediana {durs[len(durs)//2]:.2f}s | huecos {huecos}')
