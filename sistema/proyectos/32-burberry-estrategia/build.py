#!/usr/bin/env python3
"""Burberry en el estilo "estrategia" (sistema/referencias/FICHAS_ESTRATEGIA.md).

Reglas de la ficha aplicadas:
- Un plano por frase. Dentro del plano, una sola palabra guía al centro, la que se está diciendo.
- Bloque titular (serif fina de contexto + Poppins ExtraBold gigante) solo en las frases clave, ~1 de cada 3.
- Fondos: foto/video, blanco y negro. B/N solo cuando manda el texto. Tarjetas redondeadas sobre blanco para los ejemplos.
- Cortes secos, cámara lenta (zoom o paneo suave). Sin destellos, corchetes ni ráfagas.

  python3 build.py && python3 ../../engine/motor/mezcla.py audio.json audio.wav
  python3 ../../engine/motor/render.py timeline.json --preview 0.5 -o preview_540x960.mp4
"""
import json, os, sys
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'engine', 'motor'))
import capas as CP

FU = os.path.join(HERE, '..', '31-burberry-motor', 'fuente')
I = lambda n: f'{FU}/img/{n}.jpg'
CUT = lambda n: f'{FU}/cut/{n}.png'
CLIP = lambda n: f'{FU}/clips/{n}.mp4'
WORDS = json.load(open(os.path.join(HERE, 'words.json')))
for k, v in {0: 'Burberry', 22: 'Burberry', 59: 'gabardina.', 60: 'Amundsen', 64: 'Polo', 65: 'Sur,', 82: 'trench coat.', 125: '¿La'}.items():
    WORDS[k][0] = v
T = lambda i: WORDS[i][1]
DUR = 59.3
BLANCO = [246, 245, 242]; NEGRO = [8, 8, 9]; TINTA = [14, 14, 16]
CX = 0.46
USADOS = set()


def usa(s):
    assert s not in USADOS, f'repetida: {s}'
    USADOS.add(s); return s


def L(tipo, t0, t1, **k):
    d = {'tipo': tipo, 't0': round(t0, 3), 't1': round(t1, 3)}; d.update(k); return d


def ancho_txt(txt, fuente, tam):
    return ImageFont.truetype(CP.FUENTES[fuente], tam).getlength(txt)


def sombra(o=0.55, b=14, dy=4): return {'blur': b, 'opacidad': o, 'dy': dy}


PLANOS = []


def plano(t0, t1, capas, fondo=None, guia=None, guia_y=0.50):
    """guia: None (sin palabra guía), 'clara' (serif itálica blanca) u 'oscura' (Poppins regular negra, para fondo blanco)."""
    PLANOS.append(dict(t0=t0, t1=t1, capas=capas, fondo=fondo, guia=guia, guia_y=guia_y))


# ---------- fondos con movimiento lento ----------
def foto(src, t0, t1, mov='in', **k):
    d = t1 - t0
    kf = {'in': {'escala': [[0, 1.02, 'lin'], [d, 1.10]]}, 'out': {'escala': [[0, 1.12, 'lin'], [d, 1.03]]},
          'izq': {'escala': 1.14, 'x': [[0, 0.55, 'lin'], [d, 0.45]]}, 'der': {'escala': 1.14, 'x': [[0, 0.45, 'lin'], [d, 0.55]]},
          'baja': {'escala': 1.15, 'y': [[0, 0.45, 'lin'], [d, 0.55]]}}[mov]
    kf = dict(kf); kf.update(k)
    return L('imagen', t0, t1, src=usa(src), ajuste='cubrir', **kf)


def video(src, t0, t1, desde=0.0, mov='in', **k):
    d = t1 - t0
    kf = {'in': {'escala': [[0, 1.0, 'lin'], [d, 1.07]]}, 'out': {'escala': [[0, 1.08, 'lin'], [d, 1.0]]}}[mov]
    kf = dict(kf); kf.update(k)
    return L('video', t0, t1, src=usa(src), desde=desde, ajuste='cubrir', **kf)


def tarjeta(src, t0, t1, y=0.56, ancho=0.70, alto=0.46):
    """Tarjeta redondeada (radio 40) sobre fondo liso, como los ejemplos de la referencia."""
    d = t1 - t0
    return L('imagen', t0, t1, src=usa(src), ancho=ancho, alto=alto, radio=40, x=CX, y=y,
             sombra=sombra(0.18, 30, 12), escala=[[0, 0.94, 'out'], [0.25, 1.0, 'lin'], [d, 1.03]],
             opacidad=[[0, 0, 'lin'], [0.12, 1]])


def recorte(src, t0, t1, y=0.50, alto=0.60):
    from PIL import Image
    w, h = Image.open(src).size; d = t1 - t0
    return L('imagen', t0, t1, src=usa(src), ancho=alto * 1920 / 1080 * w / h, x=CX, y=y,
             escala=[[0, 1.0, 'lin'], [d, 1.05]], sombra=sombra(0.4, 24, 12))


# ---------- bloque titular ----------
def bloque(t0, t1, lineas, rgb, y=0.48, max_w=780):
    """lineas: [(texto, fuente, tam, t_aparece)]. Contexto en serif fina; la clave en Poppins ExtraBold con empuje 1.08 -> 1."""
    out = []; filas = []
    for txt, fu, tam, ta in lineas:
        w = max(ancho_txt(l, fu, tam) for l in txt.split('\n'))
        if w > max_w: tam = int(tam * max_w / w)
        filas.append((txt, fu, tam, ta, tam * (0.95 if fu.startswith('pop') else 0.82) * len(txt.split('\n'))))
    total = sum(f[4] for f in filas) + 8 * (len(filas) - 1); yy = y * 1920 - total / 2
    for txt, fu, tam, ta, h in filas:
        cy = (yy + h / 2) / 1920; yy += h + 8; clave = fu.startswith('pop')
        k = {'escala': [[0, 1.08, 'out'], [0.22, 1.0, 'lin'], [max(t1 - ta, 0.3), 1.02]]} if clave else {}
        out.append(L('texto', ta, t1, texto=txt, fuente=fu, tam=tam, rgb=rgb, x=CX, y=cy, interlineado=-0.12 if clave else 0.0,
                     opacidad=[[0, 0, 'lin'], [0.08, 1]], **k))
    return out


C = lambda s, t: (s, 'serif_r', 74, t)          # línea de contexto
K = lambda s, t, tam=170: (s, 'pop_xb', tam, t)  # línea clave

# =====================================================================
# 1. GANCHO: frase visible desde el cuadro 0 sobre el sujeto (el cuadro de Burberry en macro)
plano(0, T(9), [foto(I('c43'), 0, T(9), mov='in', escala=[[0, 1.35, 'lin'], [T(9), 1.5]], brillo=0.62),
                *bloque(0, T(9), [C('Burberry casi', 0), K('DESAPARECE', 0), C('por culpa de su propio cuadro.', T(5))], [255, 255, 255])])
plano(T(9), T(13), [foto(I('b02'), T(9), T(13), mov='in')], guia='clara')
plano(T(13), T(19), [foto(I('b03'), T(13), T(19), mov='izq')], guia='clara')
# 2. FECHA
plano(T(19), T(21), bloque(T(19), T(21), [C('En', T(19)), K('1856', T(20), 230)], [255, 255, 255]), fondo=NEGRO)
plano(T(21), T(26), [tarjeta(I('c11'), T(21), T(26), y=0.56, ancho=0.66, alto=0.40)], fondo=BLANCO, guia='oscura', guia_y=0.30)
plano(T(26), T(30), [foto(I('c15'), T(26), T(30), mov='in', bn=True)], guia='clara')
plano(T(30), T(34), [foto(I('c14'), T(30), T(34), mov='in', bn=True, contraste=1.2, brillo=0.65, escala=[[0, 1.3, 'lin'], [T(34) - T(30), 1.55]])], guia='clara')
# 3. LO QUE HACÍA TODO EL MUNDO: cartel plano, sin gracia
plano(T(34), T(39), [L('texto', T(34), T(39), texto='Todos vendían:', fuente='pop_r', tam=42, rgb=[90, 90, 92], x=CX, y=0.44),
                     L('texto', T(36), T(39), texto='Abrigos de goma.', fuente='pop', tam=70, rgb=TINTA, x=CX, y=0.50,
                       opacidad=[[0, 0, 'lin'], [0.08, 1]])], fondo=BLANCO)
plano(T(39), T(44), [video(CLIP('st84916'), T(39), T(44), brillo=0.75)], guia='clara')
plano(T(44), T(48), [video(CLIP('st223788'), T(44), T(48), bn=True, brillo=0.7)], guia='clara')
plano(T(48), T(49), [L('texto', T(48), T(49), texto='Incómodos.', fuente='pop_xb', tam=120, rgb=TINTA, x=CX, y=0.48,
                       escala=[[0, 1.06, 'out'], [0.2, 1.0]])], fondo=BLANCO)
# 4. LA ESTRATEGIA CON NOMBRE: la gabardina
plano(T(49), T(53), [recorte(CUT('c03'), T(49), T(53), y=0.47, alto=0.62)], fondo=NEGRO, guia='clara', guia_y=0.66)
plano(T(53), T(56), [foto(I('c47'), T(53), T(56), mov='in')], guia='clara')
plano(T(56), T(60), [foto(I('c48'), T(56), T(60), mov='izq', brillo=0.6),
                     *bloque(T(56), T(60), [C('que se llamó', T(56)), K('GABARDINA', T(59))], [255, 255, 255])])
# 5. PRUEBAS: Polo Sur y la guerra
plano(T(60), T(63), [foto(I('c29'), T(60), T(63), mov='der')], guia='clara')
plano(T(63), T(66), [foto(I('c27'), T(63), T(66), mov='in')], guia='clara')
plano(T(66), T(72), [video(CLIP('somme105'), T(66), T(72), desde=0.5)], guia='clara')
plano(T(72), T(76), [video(CLIP('somme2175'), T(72), T(76))], guia='clara')
plano(T(76), T(79), [video(CLIP('somme2070'), T(76), T(79), mov='out')], guia='clara')
plano(T(79), T(83), bloque(T(79), T(83), [C('Así nació el', T(79)), K('TRENCH\nCOAT', T(82), 190)], [255, 255, 255]), fondo=NEGRO)
# 6. EL SÍMBOLO: ejemplos en tarjetas redondeadas sobre blanco
plano(T(83), T(87), [foto(I('c08'), T(83), T(87), mov='in')], guia='clara')
plano(T(87), T(90), [foto(I('c46'), T(87), T(90), mov='der')], guia='clara')
plano(T(90), T(97), [tarjeta(I('c41'), T(90), T(97))], fondo=BLANCO, guia='oscura', guia_y=0.30)
plano(T(97), T(100), [tarjeta(I('c52'), T(97), T(100))], fondo=BLANCO, guia='oscura', guia_y=0.30)
# 7. EL GIRO
plano(T(100), T(106), bloque(T(100), T(106), [C('Pero pasó algo mucho', T(100)), K('MÁS\nPELIGROSO', T(104), 150)], [255, 255, 255]), fondo=NEGRO)
plano(T(106), T(111), bloque(T(106), T(111), [C('A inicios de los', T(106)), K('2000', T(110), 230)], TINTA), fondo=BLANCO)
plano(T(111), T(117), [video(CLIP('st315600'), T(111), T(117))], guia='clara')
plano(T(117), T(121), [foto(I('c24'), T(117), T(121), mov='in', blur=14, brillo=0.6),
                       L('texto', T(117), T(121), texto='COPIAS', fuente='pop_xb', tam=150, rgb=[255, 255, 255], x=CX, y=0.48,
                         escala=[[0, 1.08, 'out'], [0.22, 1.0]], sombra=sombra(0.5, 18, 6))])
plano(T(121), T(125), [foto(I('c20'), T(121), T(125), mov='baja', bn=True, brillo=0.8)], guia='clara')
# 8. LA SOLUCIÓN (silencio de música antes)
plano(T(125), T(127), [L('texto', T(125), T(127), texto='¿La solución?', fuente='pop_xb', tam=104, rgb=TINTA, x=CX, y=0.48,
                         escala=[[0, 1.06, 'out'], [0.2, 1.0]])], fondo=BLANCO)
plano(T(127), T(131), [tarjeta(I('c38'), T(127), T(131), y=0.50, ancho=0.70, alto=0.44),
                       L('color', T(127) + 1.0, T(131), rgb=NEGRO, w=0.74, h=0.47, radio=40, x=CX - 0.37, y=0.50,
                         ancla=[0, 0.5], ex=[[0, 0, 'in'], [0.5, 1]])], fondo=BLANCO, guia='oscura', guia_y=0.24)
plano(T(131), T(134), [foto(I('c50'), T(131), T(134), mov='in', bn=True)], guia='clara')
plano(T(134), T(137), [L('color', T(134), T(137), rgb=[232, 224, 206], w=0.62, h=0.62 * 1080 / 1920, radio=335, x=CX, y=0.52),
                       recorte(CUT('c09'), T(134), T(137), y=0.53, alto=0.52)], fondo=BLANCO, guia='oscura', guia_y=0.21)
# 9. FRASE DE TRANSFORMACIÓN + CIERRE
plano(T(137), T(146), [], fondo=NEGRO, guia='clara')
plano(T(146), T(151), [video(CLIP('st368211'), T(146), T(151), brillo=0.7),
                       *bloque(T(146), T(151), [C('Vale por lo que', T(146)), K('PROTEGE', T(150))], [255, 255, 255])])
plano(T(151), DUR, bloque(T(151), DUR, [C('¿Qué marca te cuento', T(151)), K('DESPUÉS?', T(155), 170)], TINTA), fondo=BLANCO)


# =====================================================================
def palabra_guia():
    capas = []
    for p in PLANOS:
        if not p['guia']: continue
        ws = [i for i, (w, a, b) in enumerate(WORDS) if p['t0'] - 0.05 <= a < p['t1'] - 0.05]
        corte = p['t1']
        if p['t0'] == T(53): ws = [i for i in ws if i < 56]; corte = T(56)   # la gabardina pasa a bloque en "que se llamó"
        for j, i in enumerate(ws):
            fin = WORDS[ws[j + 1]][1] if j + 1 < len(ws) else min(WORDS[i][2] + 0.4, corte)
            w = WORDS[i][0]
            if p['guia'] == 'clara':
                capas.append(L('texto', WORDS[i][1], fin, texto=w, fuente='serif', tam=74, rgb=[255, 255, 255], x=CX, y=p['guia_y'],
                               z=100, sombra=sombra(0.8, 12, 3)))
            else:
                capas.append(L('texto', WORDS[i][1], fin, texto=w, fuente='pop_r', tam=50, rgb=TINTA, x=CX, y=p['guia_y'], z=100))
    return capas


def ensamblar():
    capas = [L('grupo', p['t0'], p['t1'], z=n, capas=p['capas'], fondo=p['fondo'], r_max=1.0) for n, p in enumerate(PLANOS)]
    return capas + palabra_guia()


def audio_cfg():
    sx = os.path.join(FU, 'sfx'); sfx = []
    for p in PLANOS[1:]:
        if any(c.get('radio') == 40 and c['tipo'] == 'imagen' for c in p['capas']): sfx.append([f'{sx}/click.wav', p['t0'], 0.25])
    for t in (T(104), T(150)): sfx.append(['boom', t, 0.45])     # solo 2 golpes: el giro y el remate
    return {'dur': DUR, 'voz': {'file': os.path.join(HERE, 'voz_will.mp3')},
            'musica': {'file': os.path.join(HERE, '..', '..', 'musica2', 'Robbero_-_Whisper.mp3'), 'vol': 0.16, 'duck': 0.5,
                       'segs': [[0, T(125) - 0.1, 20.0], [T(127), DUR, 20.0 + T(127)]]},
            'sfx': sfx}


if __name__ == '__main__':
    json.dump({'ancho': 1080, 'alto': 1920, 'fps': 30, 'dur': DUR, 'fondo': NEGRO, 'capas': ensamblar(),
               'audio': os.path.join(HERE, 'audio.wav')}, open(os.path.join(HERE, 'timeline.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(audio_cfg(), open(os.path.join(HERE, 'audio.json'), 'w'), ensure_ascii=False, indent=1)
    huecos = [(round(a['t1'], 2), round(b['t0'], 2)) for a, b in zip(PLANOS, PLANOS[1:]) if abs(a['t1'] - b['t0']) > 1e-6]
    bloques = sum(any(c.get('fuente') == 'pop_xb' for c in p['capas']) for p in PLANOS)
    fondos = {}
    for p in PLANOS:
        k = {str(BLANCO): 'blanco', str(NEGRO): 'negro'}.get(str(p['fondo']), 'imagen'); fondos[k] = fondos.get(k, 0) + 1
    durs = sorted(p['t1'] - p['t0'] for p in PLANOS)
    print(f'planos {len(PLANOS)} | mediana {durs[len(durs)//2]:.2f}s | bloques {bloques} | fondos {fondos} | huecos {huecos}')
