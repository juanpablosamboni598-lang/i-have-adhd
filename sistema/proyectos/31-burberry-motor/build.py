#!/usr/bin/env python3
"""Burberry — recreación completa con el motor de capas.

Genera timeline.json (video, esquema de capas del motor) y audio.json (esquema de mezcla.py).
Cada plano es un grupo con su propia composición, cámara y entrada. Reglas verificadas al final:
sin imágenes repetidas, sin huecos, todo lo importante centrado en x≈0.46 dentro de la zona segura.

  python3 build.py
  python3 ../../engine/motor/mezcla.py audio.json audio.wav
  python3 ../../engine/motor/render.py timeline.json -o final.mp4
"""
import json, os, sys
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
MOTOR = os.path.join(HERE, '..', '..', 'engine', 'motor'); sys.path.insert(0, MOTOR)
import capas as CP

FU = os.path.join(HERE, 'fuente')
I = lambda n: f'{FU}/img/{n}.jpg'
CUT = lambda n: f'{FU}/cut/{n}.png'
CAP = lambda n: f'{FU}/caps/{n}.png'
CLIP = lambda n: f'{FU}/clips/{n}.mp4'
CAPINFO = json.load(open(f'{FU}/caps/info.json'))
WORDS = json.load(open(os.path.join(HERE, '..', '29-burberry', 'words.json')))
for k, v in {56: 'gabardina.', 88: 'trench', 89: 'coat.', 129: '¿La'}.items(): WORDS[k][0] = v
T = lambda i: WORDS[i][1]
DUR = 60.4

BLANCO = [244, 242, 236]; NEGRO = [11, 11, 13]; AZUL = [36, 98, 235]; AZUL_CLARO = [118, 170, 255]
CX = 0.46                                                       # centro óptico (la interfaz de TikTok tapa la derecha)
USADOS = {}


def usa(src, plano):
    assert src not in USADOS, f'imagen repetida: {src} (planos {USADOS[src]} y {plano})'
    USADOS[src] = plano; return src


def L(tipo, t0, t1, **k):
    d = {'tipo': tipo, 't0': round(t0, 3), 't1': round(t1, 3)}; d.update(k); return d

def fit(texto, fuente='black', max_w=800, max_tam=260):
    """Tamaño de letra para que el texto quepa en max_w px (a 1080 de ancho)."""
    f = ImageFont.truetype(CP.FUENTES[fuente], 100)
    w = max(f.getlength(l) for l in texto.split('\n'))
    return min(max_tam, int(100 * max_w / max(w, 1)))

def sombra(o=0.75, b=16, dy=10): return {'blur': b, 'opacidad': o, 'dy': dy}


def camara(entrada, dur, mov=None):
    """Keyframes del grupo del plano: transición de entrada + deriva lenta de cámara."""
    k = {}; e0 = 0.2; z1 = {'in': 1.06, 'out': 0.96}.get(mov, 1.02)
    if entrada == 'zoom':
        k['escala'] = [[0, 1.32, 'out'], [e0, 1.0, 'lin'], [dur, z1]]; k['opacidad'] = [[0, 0, 'lin'], [0.08, 1]]
    elif entrada == 'gira':
        k['escala'] = [[0, 1.25, 'out'], [e0, 1.0, 'lin'], [dur, z1]]; k['rot'] = [[0, -9, 'out'], [e0, 0]]
    elif entrada == 'barrido':
        k['x'] = [[0, 1.55, 'out'], [0.16, 0.5]]; k['escala'] = [[0, 1.0, 'lin'], [dur, z1]]
    elif entrada == 'barrido_izq':
        k['x'] = [[0, -0.55, 'out'], [0.16, 0.5]]; k['escala'] = [[0, 1.0, 'lin'], [dur, z1]]
    elif entrada == 'sube':
        k['y'] = [[0, 1.5, 'out'], [0.2, 0.5]]; k['escala'] = [[0, 1.0, 'lin'], [dur, z1]]
    else:
        k['escala'] = [[0, 1.0, 'lin'], [dur, z1]]
    return k


PLANOS = []

def plano(t0, t1, capas, fondo=None, entrada='corte', sub='claro', mov=None, solo_imagen=False, nombre=''):
    PLANOS.append(dict(t0=t0, t1=t1, capas=capas, fondo=fondo, entrada=entrada, sub=sub, mov=mov, solo=solo_imagen, nombre=nombre))

def foto(src, t0, t1, mov='in', **k):
    """Imagen a pantalla completa con movimiento propio (paneo/zoom)."""
    d = t1 - t0 + 0.3
    kf = {'in': {'escala': [[0, 1.04, 'lin'], [d, 1.16]]}, 'out': {'escala': [[0, 1.18, 'lin'], [d, 1.05]]},
          'izq': {'escala': 1.18, 'x': [[0, 0.56, 'lin'], [d, 0.44]]}, 'der': {'escala': 1.18, 'x': [[0, 0.44, 'lin'], [d, 0.56]]},
          'sube': {'escala': 1.2, 'y': [[0, 0.57, 'lin'], [d, 0.43]]}, 'baja': {'escala': 1.2, 'y': [[0, 0.43, 'lin'], [d, 0.57]]}}.get(mov, {})
    kf = dict(kf); kf.update(k)
    return L('imagen', t0, t1 + 0.3, src=src, ajuste='cubrir', **kf)

def video(src, t0, t1, desde=0.0, mov='in', **k):
    d = t1 - t0 + 0.3
    kf = {'in': {'escala': [[0, 1.02, 'lin'], [d, 1.12]]}, 'out': {'escala': [[0, 1.14, 'lin'], [d, 1.03]]}}.get(mov, {})
    kf = dict(kf); kf.update(k); kf.setdefault('ajuste', 'cubrir')
    return L('video', t0, t1 + 0.3, src=src, desde=desde, **kf)

def gigante(texto, t0, t1, rgb, fuente='black', y=0.43, max_w=800, max_tam=260, entrada='golpe', **k):
    tam = fit(texto, fuente, max_w, max_tam); d = t1 - t0 + 0.3
    if entrada == 'golpe': kf = {'escala': [[0, 1.35, 'out'], [0.16, 1.0, 'lin'], [d, 1.05]]}
    elif entrada == 'respira': kf = {'escala': [[0, 0.9, 'out'], [0.3, 1.04, 'ease'], [0.75, 0.98, 'ease'], [d, 1.03]]}
    elif entrada == 'sube': kf = {'y': [[0, y + 0.06, 'out'], [0.2, y]], 'opacidad': [[0, 0, 'lin'], [0.12, 1]], 'escala': [[0, 1, 'lin'], [d, 1.04]]}
    else: kf = {}
    kf.setdefault('y', y); kf.setdefault('x', CX); kf.update(k)
    return L('texto', t0, t1 + 0.3, texto=texto, fuente=fuente, tam=tam, rgb=rgb, interlineado=0.0, **kf)

def letras(texto, t0, t1, rgb, fuente='black', y=0.43, max_w=800, paso=0.05):
    """Palabra gigante letra por letra (cada letra es una capa que cae con retardo)."""
    tam = fit(texto, fuente, max_w); f = ImageFont.truetype(CP.FUENTES[fuente], tam)
    x = CX * 1080 - f.getlength(texto) / 2; out = []
    for i, ch in enumerate(texto):
        w = f.getlength(ch); cx = (x + w / 2) / 1080; x += w
        if ch == ' ': continue
        out.append(L('texto', t0 + i * paso, t1 + 0.3, texto=ch, fuente=fuente, tam=tam, rgb=rgb, x=cx,
                     y=[[0, y - 0.09, 'back'], [0.22, y]], opacidad=[[0, 0, 'lin'], [0.06, 1]]))
    return out

def tarjeta(src, t0, t1, x, y, ancho, giro, desde='abajo', retardo=0.0, borde=12, **k):
    a = t0 + retardo; d = t1 - a + 0.3
    dx, dy = {'abajo': (0, 0.5), 'arriba': (0, -0.5), 'izq': (-0.7, 0.1), 'der': (0.7, 0.1)}[desde]
    kf = {'x': [[0, x + dx, 'out'], [0.24, x, 'lin'], [d, x + 0.012]], 'y': [[0, y + dy, 'out'], [0.24, y, 'lin'], [d, y - 0.01]],
          'rot': [[0, giro * 2.6, 'out'], [0.26, giro, 'lin'], [d, giro + 1.5]]}
    kf.update(k)
    return L('imagen', a, t1 + 0.3, src=src, ancho=ancho, borde=borde, radio=6, sombra=sombra(0.7, 22, 16), **kf)

def recorte(src, t0, t1, x=CX, y=0.47, alto=0.62, **k):
    """Persona recortada (rembg) que entra escalando, con sombra."""
    from PIL import Image
    w, h = Image.open(src).size; ancho = alto * 1920 / 1080 * w / h; d = t1 - t0 + 0.3
    kf = {'escala': [[0, 0.82, 'back'], [0.26, 1.0, 'lin'], [d, 1.05]], 'opacidad': [[0, 0, 'lin'], [0.08, 1]]}
    kf.update(k)
    return L('imagen', t0, t1 + 0.3, src=src, ancho=ancho, x=x, y=y, sombra=sombra(0.55, 26, 18), **kf)

def captura(n, t0, t1, y=0.42, ancho=None, zoom=1.15):
    """Captura recortada al titular: la tarjeta se escala para que el resaltado ocupe ~70 % del ancho y quede en (CX, y);
    el resaltado amarillo se dibuja de izquierda a derecha y la cámara empuja hacia él."""
    inf = CAPINFO[n + '.png']; W, H = inf['size']; x0, y0, x1, y1 = inf['hl']
    if ancho is None: ancho = min(2.4, max(0.86, 0.70 / (x1 - x0)))
    cw = ancho * 1080; ch = cw * H / W
    cx = CX * 1080 - ((x0 + x1) / 2 - 0.5) * cw; cy = y * 1920 - ((y0 + y1) / 2 - 0.5) * ch
    left, top = cx - cw / 2, cy - ch / 2
    hx0, hy0, hx1, hy1 = left + x0 * cw, top + y0 * ch, left + x1 * cw, top + y1 * ch
    hcx, hcy = (hx0 + hx1) / 2 / 1080, (hy0 + hy1) / 2 / 1920; d = t1 - t0 + 0.3
    hijos = [L('imagen', t0, t1 + 0.3, src=usa(CAP(n), 'captura ' + n), ancho=ancho, x=cx / 1080, y=cy / 1920, radio=14, sombra=sombra(0.28, 30, 14)),
             L('color', t0 + 0.18, t1 + 0.3, rgb=[255, 214, 40], mezcla='multiplicar', w=(hx1 - hx0 + 14) / 1080, h=(hy1 - hy0) * 1.12 / 1920,
               x=(hx0 - 7) / 1080, y=hcy, ancla=[0, 0.5], ex=[[0, 0, 'out'], [0.3, 1]])]
    return L('grupo', t0, t1 + 0.3, capas=hijos, ancla=[hcx, hcy], x=hcx, y=hcy, r_max=1.0,
             escala=[[0, 0.94, 'out'], [0.22, 1.0, 'ease'], [d, zoom]])

def rafaga(srcs, t0, paso):
    return [L('imagen', t0 + i * paso, t0 + (i + 1) * paso, src=usa(s, 'ráfaga'), ajuste='cubrir', escala=[[0, 1.04, 'lin'], [paso, 1.12]])
            for i, s in enumerate(srcs)]

def contador(t0, t1, desde, hasta, rgb, y=0.43, pasos=10, dur=0.45):
    out = []; tam = fit(str(hasta), 'black', 760, 330)
    for i in range(pasos + 1):
        v = round(desde + (hasta - desde) * (1 - (1 - i / pasos) ** 2)); a = t0 + dur * i / pasos
        b = t0 + dur * (i + 1) / pasos if i < pasos else t1 + 0.3
        k = {'escala': [[0, 1.12, 'out'], [0.15, 1.0, 'lin'], [b - a, 1.05]]} if i == pasos else {}
        out.append(L('texto', a, b, texto=str(v), fuente='black', tam=tam, rgb=rgb, x=CX, y=y, **k))
    return out

def corchetes(t0, t1, cx, cy, w, h, rgb=(255, 255, 255)):
    """Cuatro esquinas en L que encuadran al sujeto."""
    out = []; gx = 8 / 1080; gy = 8 / 1920; lx = 0.06; ly = lx * 1080 / 1920
    for sx in (-1, 1):
        for sy in (-1, 1):
            x = cx + sx * w / 2; y = cy + sy * h / 2; ax = 0 if sx < 0 else 1; ay = 0 if sy < 0 else 1
            for ww, hh in ((lx, gy), (gx, ly)):
                out.append(L('color', t0, t1 + 0.3, rgb=list(rgb), w=ww, h=hh, x=x, y=y, ancla=[ax, ay],
                             escala=[[0, 1.6, 'out'], [0.18, 1.0]], opacidad=[[0, 0, 'lin'], [0.08, 1]]))
    return out


# =====================================================================
#                          SECUENCIA
# =====================================================================
# --- GANCHO: un abrigo para la lluvia… creó un imperio de lujo ---
t0, t1 = 0.0, T(2)
plano(t0, t1, [video(usa(CLIP('st223788'), 'gancho'), t0, t1, blur=10, brillo=0.6),
               gigante('ABRIGO', t0, t1, [255, 255, 255], y=0.21, entrada=None, escala=[[0, 1.0, 'lin'], [0.9, 1.08]]),
               recorte(usa(CUT('c03'), 'gancho'), t0, t1, y=0.53, alto=0.56, escala=[[0, 1.0, 'lin'], [0.9, 1.05]], opacidad=1)],
      sub=None, nombre='recorte oficial + ABRIGO detrás')
t0, t1 = T(2), 1.20
plano(t0, t1, [video(usa(CLIP('st84916'), 'lluvia'), t0, t1, brillo=0.7),
               gigante('LLUVIA', t0, t1, AZUL_CLARO, sombra=sombra(0.8, 20, 6))], entrada='barrido', sub=None, nombre='lluvia en ventana + LLUVIA')
t0, t1 = 1.20, T(5)
plano(t0, t1, rafaga([I('c19'), I('c51'), I('b03'), I('c50')], t0, 0.12), sub=None, nombre='ráfaga de tiendas')
t0, t1 = T(5), T(7)
plano(t0, t1, [foto(usa(I('c21'), 'creó'), t0, t1, mov='sube')], solo_imagen=True, nombre='edificio contrapicado')
t0, t1 = T(7), T(9)
plano(t0, t1, letras('IMPERIO', t0, t1, AZUL, paso=0.035), fondo=BLANCO, entrada='zoom', sub=None, nombre='IMPERIO letra a letra')
t0, t1 = T(9), T(10)
plano(t0, t1, [tarjeta(usa(I('c22'), 'lujo'), t0, t1, CX - 0.17, 0.33, 0.42, -6, 'izq'),
               tarjeta(usa(I('c24'), 'lujo'), t0, t1, CX + 0.16, 0.42, 0.42, 5, 'der', 0.12),
               tarjeta(usa(I('b02'), 'lujo'), t0, t1, CX - 0.02, 0.57, 0.46, -2, 'abajo', 0.24)],
      fondo=NEGRO, entrada='sube', nombre='collage de lujo')

# --- 1856 ---
t0, t1 = T(10), 5.0
plano(t0, t1, contador(t0 + 0.3, t1, 1800, 1856, AZUL_CLARO) +
      [L('texto', t0, t1 + 0.3, texto='EN', fuente='bold', tam=70, rgb=[255, 255, 255], x=CX, y=0.33, opacidad=[[0, 0, 'lin'], [0.1, 1]])],
      fondo=NEGRO, sub=None, nombre='contador 1856')
t0, t1 = 5.0, T(12)
plano(t0, t1, [captura('wiki_burberry', t0, t1)], fondo=BLANCO, entrada='barrido', sub=None, nombre='Wikipedia: fundación 1856')
t0, t1 = T(12), T(17)
plano(t0, t1, [gigante('21', t0, t1, AZUL_CLARO, max_tam=420, y=0.40),
               L('texto', t0 + 0.25, t1 + 0.3, texto='AÑOS', fuente='black', tam=96, rgb=[255, 255, 255], x=CX, y=0.55, opacidad=[[0, 0, 'lin'], [0.1, 1]])],
      fondo=NEGRO, entrada='zoom', sub=None, nombre='21 años')
t0, t1 = T(17), T(22)
plano(t0, t1, [video(usa(CLIP('st148930'), 'telas'), t0, t1, brillo=0.85),
               L('video', t0 + 0.2, t1 + 0.3, src=usa(CLIP('st72684'), 'telas'), ancho=0.5, alto=0.3, radio=18, borde=8, x=CX + 0.12, y=0.34,
                 sombra=sombra(0.7, 24, 16), rot=[[0, 8, 'out'], [0.25, 3]], escala=[[0, 0.6, 'back'], [0.25, 1]])],
      entrada='barrido_izq', nombre='rollos de tela + taller')
t0, t1 = T(22), 9.20
plano(t0, t1, [foto(usa(I('c14'), 'pueblo'), t0, t1, mov=None, escala=[[0, 1.3, 'lin'], [1.1, 1.75]], bn=True, contraste=1.4),
               L('color', t0 + 0.15, t1 + 0.3, rgb=AZUL, w=0.05, h=0.05 * 1080 / 1920, radio=27, x=CX, y=0.43, escala=[[0, 0, 'back'], [0.2, 1]],
                 sombra=sombra(0.6, 10, 4)),
               L('texto', t0 + 0.25, t1 + 0.3, texto='BASINGSTOKE', fuente='black', tam=64, rgb=[255, 255, 255], x=CX, y=0.50,
                 sombra=sombra(0.9, 10, 4), opacidad=[[0, 0, 'lin'], [0.1, 1]], escala=[[0, 0.8, 'back'], [0.2, 1]])],
      entrada='zoom', nombre='mapa Basingstoke + pin')
t0, t1 = 9.20, T(27)
plano(t0, t1, [video(usa(CLIP('st287393'), 'Inglaterra'), t0, t1, blur=8, brillo=0.6),
               tarjeta(usa(I('c13'), 'Inglaterra'), t0, t1, CX, 0.40, 0.56, -3, 'abajo', borde=0)], nombre='placa Basingstoke sobre Inglaterra')

# --- Thomas Burberry ---
t0, t1 = T(27), T(29)
plano(t0, t1, [L('texto', t0, t1 + 0.3, texto='se llamaba…', fuente='serif', tam=150, rgb=[255, 255, 255], x=CX, y=0.43,
                 opacidad=[[0, 0, 'lin'], [0.15, 1]], escala=[[0, 0.96, 'lin'], [0.9, 1.04]])], fondo=NEGRO, sub=None, nombre='se llamaba')
t0, t1 = T(29), T(31)
plano(t0, t1, [gigante('THOMAS\nBURBERRY', t0, t1, [255, 255, 255], y=0.27, max_w=820, entrada='sube'),
               recorte(usa(CUT('c11'), 'Thomas'), t0 + 0.08, t1, y=0.53, alto=0.36)] + corchetes(t0 + 0.12, t1, CX, 0.53, 0.66, 0.40),
      fondo=AZUL, entrada='barrido', sub=None, nombre='medallón recortado sobre azul')
t0, t1 = T(31), T(34)
plano(t0, t1, [foto(usa(I('c15'), 'tenía'), t0, t1, mov='in', bn=True),
               L('texto', t0 + 0.2, t1 + 0.3, texto='30 HAYMARKET · LONDRES', fuente='bold', tam=40, rgb=[255, 255, 255], x=CX, y=0.20,
                 sombra=sombra(0.9, 8, 3), opacidad=[[0, 0, 'lin'], [0.15, 1]])], nombre='tienda de Haymarket')
t0, t1 = T(34), T(35)
plano(t0, t1, [gigante('obsesión.', t0, t1, [16, 16, 18], fuente='serif', max_tam=230, entrada='respira')], fondo=BLANCO, entrada='gira', sub=None,
      nombre='obsesión (serif)')
t0, t1 = T(35), T(37)
plano(t0, t1, [video(usa(CLIP('st86746'), 'la lluvia'), t0, t1, ajuste='ancho', ancho=1.0, alto=0.5, y=0.25, mov=None, escala=[[0, 1, 'lin'], [1.7, 1.06]]),
               video(usa(CLIP('st315600'), 'la lluvia'), t0, t1, ajuste='ancho', ancho=1.0, alto=0.5, y=0.75, mov=None, x=[[0, -0.5, 'out'], [0.2, 0.5]]),
               L('color', t0, t1 + 0.3, rgb=[255, 255, 255], w=1.0, h=6 / 1920, y=0.5)], fondo=NEGRO, nombre='pantalla dividida: charco + paraguas')

# --- Número uno: gabardina ---
t0, t1 = T(37), T(39)
plano(t0, t1, [L('texto', t0, t1 + 0.3, texto='NÚMERO', fuente='bold', tam=70, rgb=[255, 255, 255], x=CX, y=0.27, opacidad=[[0, 0, 'lin'], [0.1, 1]]),
               gigante('#1', t0 + 0.08, t1, AZUL_CLARO, max_tam=460, y=0.45)], fondo=NEGRO, sub=None, nombre='#1')
t0, t1 = T(39), T(42)
plano(t0, t1, [captura('wiki_gabardine_en', t0, t1, zoom=1.3)], fondo=BLANCO, entrada='sube', sub=None, nombre='Wikipedia: Thomas Burberry creó la tela')
t0, t1 = T(42), T(47)
plano(t0, t1, [L('color', t0, t1 + 0.3, rgb=[20, 34, 60], w=1.0, h=1.0),
               tarjeta(usa(I('c02'), 'agua'), t0, t1, CX, 0.42, 0.5, 4, 'arriba', borde=10)], nombre='anuncio 1908 a prueba de agua')
t0, t1 = T(47), T(48)
plano(t0, t1, [gigante('AGUA', t0, t1, [255, 255, 255], max_tam=330)], fondo=AZUL, entrada='barrido', sub=None, nombre='AGUA')
t0, t1 = T(48), T(51)
plano(t0, t1, [L('imagen', t0, t1 + 0.3, src=usa(I('c00'), 'respirar'), ancho=0.9, x=CX, y=0.42, radio=8, ancla=[0.5, 0.18],
                 escala=[[0, 1.0, 'lin'], [t1 - t0, 1.5]], sombra=sombra(0.6, 20, 12))], fondo=NEGRO, nombre='anuncio 1898 "self-ventilating" con zoom')
t0, t1 = T(51), T(52) + 0.38
plano(t0, t1, [gigante('RESPIRAR', t0, t1, AZUL, entrada='respira')], fondo=BLANCO, entrada='zoom', sub=None, nombre='RESPIRAR')
t0, t1 = T(52) + 0.38, T(54)
plano(t0, t1, [L('color', t0, t1 + 0.3, rgb=[22, 30, 52], w=0.62, h=0.62 * 1080 / 1920, radio=330, x=CX, y=0.45, escala=[[0, 0.6, 'out'], [0.3, 1.0]]),
               recorte(usa(CUT('c06'), 'cuerpo'), t0, t1, y=0.45, alto=0.6)], fondo=NEGRO, nombre='soldado recortado en círculo')
t0, t1 = T(54), T(56)
plano(t0, t1, [foto(usa(I('c48'), 'llamó'), t0, t1, mov='izq')], solo_imagen=True, nombre='tejido gabardina')
t0, t1 = T(56), T(57)
plano(t0, t1, letras('GABARDINA', t0, T(56) + 0.75, AZUL, paso=0.04) +
      [L('imagen', T(56) + 0.75, t1 + 0.3, src=usa(I('c47'), 'gabardina'), mascara={'texto': 'GABARDINA', 'tam': fit('GABARDINA')}, x=CX, y=0.43,
         escala=[[0, 1.0, 'lin'], [t1 - t0, 1.06]])], fondo=BLANCO, sub=None, nombre='GABARDINA → tejido dentro de las letras')

# --- Amundsen ---
t0, t1 = T(57), T(59)
plano(t0, t1, [foto(usa(I('c29'), 'Fram'), t0, t1, mov='der', bn=True)], solo_imagen=True, entrada='barrido', nombre='el Fram')
t0, t1 = T(59), T(62)
plano(t0, t1, [gigante('AMUNDSEN', t0, t1, [255, 255, 255], y=0.28, entrada='sube'),
               recorte(usa(CUT('c25'), 'Amundsen'), t0 + 0.06, t1, y=0.52, alto=0.42)], fondo=AZUL, sub=None, nombre='Amundsen recortado')
t0, t1 = T(62), T(64) - 0.74
plano(t0, t1, [foto(usa(I('c26'), 'Polo'), t0, t1, mov='in', bn=True),
               tarjeta(usa(I('c27'), 'Polo'), t0, t1, CX + 0.14, 0.30, 0.34, 6, 'der', 0.1)], nombre='Polo Sur + bandera')
t0, t1 = T(64) - 0.74, T(64)
plano(t0, t1, [captura('wiki_amundsen_en', t0, t1, zoom=1.15),
               L('texto', t0 + 0.2, t1 + 0.3, texto='1911', fuente='black', tam=140, rgb=AZUL, x=CX + 0.12, y=0.66, rot=-8,
                 escala=[[0, 2.0, 'out'], [0.15, 1]], opacidad=[[0, 0, 'lin'], [0.06, 1]])], fondo=BLANCO, entrada='sube', sub=None,
      nombre='Wikipedia Amundsen + 1911')

# --- Número dos: la guerra ---
t0, t1 = T(64), T(66)
plano(t0, t1, [L('video', t0, t1 + 0.3, src=usa(CLIP('somme750'), '#2'), ancho=0.62, alto=0.36, x=CX, y=0.62, radio=10, bn=True,
                 opacidad=[[0, 0, 'lin'], [0.2, 0.9]]),
               L('texto', t0, t1 + 0.3, texto='NÚMERO', fuente='bold', tam=70, rgb=[255, 255, 255], x=CX, y=0.17),
               gigante('#2', t0 + 0.06, t1, AZUL_CLARO, max_tam=400, y=0.33, x=[[0, CX + 0.6, 'out'], [0.2, CX]])],
      fondo=NEGRO, sub=None, nombre='#2 + intertítulo del Somme')
t0, t1 = T(66), T(69)
plano(t0, t1, [video(usa(CLIP('somme105'), 'guerra'), t0, t1, desde=0.5)], solo_imagen=True, nombre='tropas marchando')
t0, t1 = T(69), T(70)
plano(t0, t1, [video(usa(CLIP('somme675'), 'guerra'), t0, t1, desde=1.0, mov='out')], solo_imagen=True, nombre='cañón')
t0, t1 = T(70), T(71)
plano(t0, t1, [video(usa(CLIP('somme1485'), 'Mundial'), t0, t1, brillo=0.5,
                     x=[[0, 0.5, 'lin'], [0.05, 0.515, 'lin'], [0.1, 0.49, 'lin'], [0.15, 0.505, 'lin'], [0.2, 0.5]]),
               gigante('1914', t0, t1, [255, 255, 255], max_tam=300, y=0.38, sombra=sombra(0.8, 18, 6)),
               L('texto', t0 + 0.15, t1 + 0.3, texto='PRIMERA GUERRA MUNDIAL', fuente='black', tam=52, rgb=AZUL_CLARO, x=CX, y=0.50,
                 sombra=sombra(0.9, 10, 4), opacidad=[[0, 0, 'lin'], [0.1, 1]])], sub=None, nombre='explosión + 1914')
t0, t1 = T(71), T(73)
plano(t0, t1, [tarjeta(usa(I('c05'), 'diseñó'), t0, t1, CX - 0.13, 0.36, 0.44, -5, 'izq'),
               tarjeta(usa(I('c04'), 'diseñó'), t0, t1, CX + 0.13, 0.46, 0.44, 4, 'der', 0.14)], fondo=NEGRO, nombre='anuncios de guerra')
t0, t1 = T(73), T(75)
plano(t0, t1, [video(usa(CLIP('somme1260'), 'abrigo'), t0, t1, blur=6, brillo=0.5),
               recorte(usa(CUT('c10'), 'abrigo'), t0, t1, y=0.47, alto=0.6)], nombre='abrigo recortado sobre trinchera')
t0, t1 = T(75), T(78)
plano(t0, t1, [video(usa(CLIP('somme2175'), 'oficiales'), t0, t1)] + corchetes(T(76), t1, CX, 0.42, 0.42, 0.34), nombre='oficial con corchetes')
t0, t1 = T(78), T(82)
plano(t0, t1, rafaga([I('c33'), I('c34'), I('c37')], t0, (t1 - t0) / 3), nombre='ráfaga de trincheras')
t0, t1 = T(82), T(83)
plano(t0, t1, [video(usa(CLIP('somme2070'), 'trincheras'), t0, t1, brillo=0.75),
               gigante('TRINCHERAS', t0, t1, [255, 255, 255], y=0.42, sombra=sombra(0.85, 20, 6))], sub=None, nombre='TRINCHERAS sobre video')
t0, t1 = T(83), T(88)
plano(t0, t1, [captura('smithsonian', t0, t1, zoom=1.2)], fondo=BLANCO, entrada='barrido', sub=None, nombre='Smithsonian: Trench Coat')
t0, t1 = T(88), T(90)
plano(t0, t1, [L('imagen', t0, t1 + 0.3, src=usa(I('c31'), 'trench coat'), mascara={'texto': 'TRENCH\nCOAT', 'tam': fit('TRENCH'), 'interlineado': -0.05}, brillo=1.6, contraste=1.3,
                 x=CX, y=0.43, escala=[[0, 1.25, 'out'], [0.2, 1.0, 'lin'], [t1 - t0, 1.05]])], fondo=NEGRO, sub=None,
      nombre='TRENCH COAT con trinchera dentro de las letras')

# --- El cuadro ---
t0, t1 = T(90), T(94)
plano(t0, t1, [foto(usa(I('c46'), 'forro'), t0, t1, mov='in')], solo_imagen=True, nombre='etiqueta con forro')
t0, t1 = T(94), T(97)
plano(t0, t1, [L('imagen', t0, t1 + 0.3, src=usa(I('c38'), 'cuadros'), mascara={'texto': 'CUADROS', 'tam': fit('CUADROS')}, x=CX, y=0.43,
                 escala=[[0, 0.7, 'back'], [0.25, 1.0, 'lin'], [t1 - t0, 1.05]])], fondo=NEGRO, sub=None, nombre='CUADROS con el cuadro dentro')
t0, t1 = T(97), T(101)
plano(t0, t1, [tarjeta(usa(I('c41'), 'ese cuadro'), t0, t1, CX - 0.1, 0.36, 0.5, -8, 'izq', rot=[[0, -200, 'out'], [0.3, -8]]),
               tarjeta(usa(I('c08'), 'ese cuadro'), t0, t1, CX + 0.12, 0.50, 0.4, 6, 'der', 0.15)], fondo=NEGRO, nombre='bufanda + anuncio 1929')
t0, t1 = T(101), T(104)
plano(t0, t1, [gigante('SÍMBOLO', t0, t1, [11, 11, 13], contorno=4, rgb_contorno=[255, 255, 255])], fondo=NEGRO, entrada='zoom', sub=None,
      nombre='SÍMBOLO en contorno')
t0, t1 = T(104), T(107)
plano(t0, t1, [video(usa(CLIP('st19248'), 'británico'), t0, t1, brillo=0.8),
               tarjeta(usa(I('c49'), 'británico'), t0, t1, CX - 0.1, 0.36, 0.46, -5, 'abajo'),
               tarjeta(usa(I('c52'), 'británico'), t0, t1, CX + 0.12, 0.47, 0.42, 4, 'abajo', 0.12)], entrada='sube', nombre='Londres + tiendas con bandera')

# --- Demasiado famoso ---
t0, t1 = T(107), T(111)
plano(t0, t1, [foto(usa(I('c17'), 'hasta que'), t0, t1, mov='out', brillo=0.55, tinte=[150, 20, 20, 0.15])], solo_imagen=True, nombre='Haymarket en penumbra')
t0, t1 = T(111), 42.80
plano(t0, t1, [gigante('demasiado\nfamoso.', t0, t1, [255, 255, 255], fuente='serif', max_tam=200, entrada='sube')], fondo=NEGRO, sub=None,
      nombre='demasiado famoso (serif)')
t0, t1 = 42.80, T(113)
plano(t0, t1, [captura('grailed_check', t0, t1, zoom=1.35)], fondo=BLANCO, entrada='barrido', sub=None, nombre='Grailed: "chavs"')
t0, t1 = T(113), T(118)
plano(t0, t1, contador(t0 + 0.25, t1, 1990, 2000, [255, 255, 255], pasos=10, dur=0.35) +
      [L('texto', t0, t1 + 0.3, texto='A INICIOS DE LOS', fuente='bold', tam=56, rgb=AZUL_CLARO, x=CX, y=0.31, opacidad=[[0, 0, 'lin'], [0.1, 1]])],
      fondo=NEGRO, sub=None, nombre='contador 2000')
t0, t1 = T(118), T(122)
plano(t0, t1, [captura('wiki_burberry_en', t0, t1, zoom=1.35)], fondo=BLANCO, sub=None, nombre='Wikipedia: "counterfeit"')
t0, t1 = T(122), T(124)
grid = []
for i in range(5):
    for j in range(4):
        a = t0 + 0.035 * (i * 4 + j)
        col = [[200, 168, 120], [20, 20, 22], [170, 30, 35], [235, 225, 205]][(i + j) % 4]
        txt = [11, 11, 13] if col[0] > 190 else [255, 255, 255]
        x = CX + (j - 1.5) * 0.19; y = 0.22 + i * 0.105
        grid.append(L('color', a, t1 + 0.3, rgb=col, w=0.175, h=0.095, radio=10, x=x, y=y, escala=[[0, 0, 'back'], [0.18, 1]]))
        grid.append(L('texto', a + 0.04, t1 + 0.3, texto='COPIA', fuente='black', tam=40, rgb=txt, x=x, y=y, escala=[[0, 0, 'back'], [0.18, 1]]))
plano(t0, t1, grid, fondo=BLANCO, sub=None, nombre='rejilla de COPIAS')
t0, t1 = T(124), T(128)
plano(t0, t1, [foto(usa(I('c20'), 'la marca'), t0, t1, mov='baja', bn=True, brillo=0.8)], solo_imagen=True, nombre='tienda que se hunde')
t0, t1 = T(128), T(129)
plano(t0, t1, letras('SE HUNDE', t0, t1, [255, 255, 255], paso=0.03) +
      [L('color', t0 + 0.25, t1 + 0.3, rgb=[200, 40, 40], w=0.6, h=10 / 1920, x=CX, y=0.52, ex=[[0, 0, 'out'], [0.25, 1]])],
      fondo=NEGRO, sub=None, nombre='SE HUNDE letras cayendo')

# --- La solución ---
t0, t1 = T(129), T(131)
plano(t0, t1, [gigante('¿LA\nSOLUCIÓN?', t0, t1, [16, 16, 18], max_w=760, entrada='sube')], fondo=BLANCO, sub=None, nombre='¿LA SOLUCIÓN?')
t0, t1 = T(131), T(135)
plano(t0, t1, [foto(usa(I('c43'), 'esconder'), t0, t1, mov='in'),
               L('color', t0 + 0.55, t1 + 0.3, rgb=[11, 11, 13], w=1.0, h=1.0, x=0.0, ancla=[0, 0.5], ex=[[0, 0, 'in'], [0.45, 1]])],
      nombre='el cuadro se tapa con negro')
t0, t1 = T(135), T(138)
plano(t0, t1, [L('color', t0, t1 + 0.3, rgb=[232, 222, 200], w=0.7, h=0.7 * 1080 / 1920, radio=380, x=CX, y=0.44),
               recorte(usa(CUT('c09'), 'volver'), t0, t1, y=0.45, alto=0.6)], fondo=BLANCO, entrada='barrido', sub='oscuro', nombre='mujer con abrigo 1920 recortada')
t0, t1 = T(138), T(139)
plano(t0, t1, [gigante('ABRIGO.', t0, t1, AZUL_CLARO, y=0.42),
               L('color', t0 + 0.2, t1 + 0.3, rgb=[255, 255, 255], w=0.62, h=8 / 1920, x=CX - 0.31, y=0.52, ancla=[0, 0.5], ex=[[0, 0, 'out'], [0.3, 1]])],
      fondo=NEGRO, entrada='zoom', sub=None, nombre='ABRIGO (eco del gancho)')

# --- Cierre: un chico, una tela… y la lluvia ---
t0, t1 = T(139), T(141)
plano(t0, t1, [L('imagen', t0, t1 + 0.3, src=usa(I('c16'), 'un chico'), ancho=0.6, x=CX, y=0.35, radio=10, rot=-3, sombra=sombra(0.35, 24, 12),
                 escala=[[0, 0.9, 'out'], [0.25, 1.0, 'lin'], [1.2, 1.04]]),
               L('texto', t0 + 0.1, t1 + 0.3, texto='un chico,', fuente='serif', tam=150, rgb=[16, 16, 18], x=CX, y=0.62,
                 opacidad=[[0, 0, 'lin'], [0.12, 1]])], fondo=BLANCO, sub=None, nombre='un chico + letrero Burberrys')
t0, t1 = T(141), T(144)
plano(t0, t1, [video(usa(CLIP('st271463'), 'una tela'), t0, t1, brillo=0.6),
               L('texto', t0 + 0.05, t1 + 0.3, texto='una tela', fuente='serif', tam=170, rgb=[255, 255, 255], x=CX, y=0.43, sombra=sombra(0.9, 16, 5),
                 opacidad=[[0, 0, 'lin'], [0.12, 1]])], entrada='barrido', sub=None, nombre='una tela + taller')
t0, t1 = T(144), T(146)
plano(t0, t1, [video(usa(CLIP('st368211'), 'y la lluvia'), t0, t1, brillo=0.75),
               L('texto', t0 + 0.05, t1 + 0.3, texto='y la lluvia.', fuente='serif', tam=150, rgb=AZUL_CLARO, x=CX, y=0.43, sombra=sombra(0.9, 16, 5),
                 opacidad=[[0, 0, 'lin'], [0.15, 1]])], sub=None, nombre='y la lluvia (paraguas)')
t0, t1 = T(146), DUR
plano(t0, t1, [tarjeta(usa(I('c30'), 'cierre'), t0, t1, CX, 0.27, 0.36, -4, 'arriba', borde=10),
               L('texto', t0 + 0.05, t1 + 0.3, texto='¿Qué marca\nte cuento', fuente='black', tam=fit('¿Qué marca', 'black', 760), rgb=[16, 16, 18],
                 x=CX, y=0.52, opacidad=[[0, 0, 'lin'], [0.12, 1]], interlineado=0.0),
               L('texto', T(150), t1 + 0.3, texto='después?', fuente='serif', tam=150, rgb=AZUL, x=CX, y=0.66,
                 escala=[[0, 1.4, 'out'], [0.2, 1.0]], opacidad=[[0, 0, 'lin'], [0.08, 1]])], fondo=BLANCO, entrada='sube', sub=None,
      nombre='cierre: ¿Qué marca te cuento después?')


# =====================================================================
#                 subtítulos (palabra por palabra, centrados)
# =====================================================================
CLAVE = {'imperio', 'lujo.', 'Thomas', 'Burberry', 'obsesión.', 'lluvia.', 'gabardina.', 'Amundsen', 'Polo', 'Sur.', 'oficiales',
         'trincheras.', 'cuadros,', 'símbolo', 'británico,', 'famoso.', 'copias', 'hunde.', 'cuadro', 'abrigo.', 'tela', 'Inglaterra.',
         'telas', 'agua,', 'cuerpo.', 'pueblo', 'abrigo'}

def plano_en(t):
    for p in PLANOS:
        if p['t0'] - 1e-6 <= t < p['t1']: return p
    return PLANOS[-1]

def subtitulos():
    capas = []; fB = ImageFont.truetype(CP.FUENTES['bold'], 60); fS = ImageFont.truetype(CP.FUENTES['serif'], 76)
    trozos = []; cur = []
    for i, (w, a, b) in enumerate(WORDS):
        p = plano_en(a)
        if p['sub'] is None:
            if cur: trozos.append(cur); cur = []
            continue
        if cur and (len(cur) >= 3 or a - WORDS[cur[-1]][2] > 0.35 or plano_en(WORDS[cur[0]][1]) is not p
                    or sum(len(WORDS[j][0]) for j in cur) + len(w) > 17 or WORDS[cur[-1]][0][-1] in '.,?'):
            trozos.append(cur); cur = []
        cur.append(i)
    if cur: trozos.append(cur)
    for n, tr in enumerate(trozos):
        p = plano_en(WORDS[tr[0]][1])
        fin = min(WORDS[tr[-1]][2] + 0.3, WORDS[trozos[n + 1][0]][1] if n + 1 < len(trozos) else DUR, p['t1'])
        oscuro = p['sub'] == 'oscuro'
        anchos = [(fS if WORDS[i][0] in CLAVE else fB).getlength(WORDS[i][0]) for i in tr]
        esp = fB.getlength(' '); total = sum(anchos) + esp * (len(tr) - 1); x = CX * 1080 - total / 2
        for i, wpx in zip(tr, anchos):
            w, a, b = WORDS[i]; clave = w in CLAVE; cx = (x + wpx / 2) / 1080; x += wpx + esp
            rgb = (AZUL if oscuro else AZUL_CLARO) if clave else ([16, 16, 18] if oscuro else [255, 255, 255])
            capas.append(L('texto', a, fin, texto=w, fuente='serif' if clave else 'bold', tam=76 if clave else 60, rgb=rgb, x=cx, y=0.70,
                           z=100, escala=[[0, 0.75, 'back'], [0.14, 1.0]], opacidad=[[0, 0, 'lin'], [0.05, 1]],
                           **({} if oscuro else {'sombra': sombra(0.85, 8, 3), 'contorno': 2, 'rgb_contorno': [0, 0, 0]})))
    return capas


# =====================================================================
#                             ensamblado
# =====================================================================
MOVILES = ('sube', 'barrido', 'barrido_izq', 'zoom', 'gira')

def ensamblar():
    capas = []
    for n, p in enumerate(PLANOS):
        sig = PLANOS[n + 1] if n + 1 < len(PLANOS) else None
        extra = 0.22 if sig and sig['entrada'] in MOVILES else 0.0     # el plano saliente queda debajo mientras entra el siguiente
        g = L('grupo', p['t0'], p['t1'] + extra, z=n, capas=p['capas'], fondo=p['fondo'], r_max=1.0, **camara(p['entrada'], p['t1'] - p['t0'], p['mov']))
        capas.append(g)
    for t in (T(10), T(37), T(64), T(70), T(128)):                    # destellos en cortes de impacto
        capas.append(L('color', t, t + 0.12, rgb=[255, 255, 255], z=90, opacidad=[[0, 0.85, 'out'], [0.12, 0]]))
    return capas + subtitulos()


def audio_cfg():
    sx = os.path.join(HERE, '..', '30-burberry-doc', 'sfx'); sfx = []
    for p in PLANOS[1:]:
        e = p['entrada']
        if e in ('barrido', 'barrido_izq', 'sube'): sfx.append([f'{sx}/whoosh.wav', p['t0'] - 0.08, 0.35])
        elif e in ('zoom', 'gira'): sfx.append([f'{sx}/whoosh.wav', p['t0'] - 0.1, 0.28])
        if any(c.get('tipo') == 'grupo' for c in p['capas']): sfx.append([f'{sx}/click.wav', p['t0'] + 0.18, 0.4])
        elif any(c.get('tipo') == 'imagen' and c.get('borde') for c in p['capas']): sfx.append([f'{sx}/click.wav', p['t0'] + 0.05, 0.25])
    for t in (T(7), T(10) + 0.3, T(12), T(37), T(47), T(51), T(64), T(70), T(82), T(88), T(94), T(101), T(113) + 0.25, T(128), T(138)):
        sfx.append(['boom', t, 0.55])  # golpes en palabras clave
    for t in (T(70), T(128)): sfx.append([f'{sx}/impact.wav', t, 0.55])
    for i in range(10): sfx.append(['tick', T(10) + 0.3 + 0.045 * i, 0.25])
    for i in range(10): sfx.append(['tick', T(113) + 0.25 + 0.035 * i, 0.25])
    sfx.append(['riser', T(129) - 1.25, 0.35])
    sfx.append([f'{sx}/punch.wav', T(131), 0.5])
    return {'dur': DUR, 'voz': {'file': os.path.join(HERE, '..', '29-burberry', 'voz_will.mp3')},
            'musica': {'file': os.path.join(HERE, '..', '..', 'musica2', 'Robbero_-_Spheres_(Hip_Hop_Instrumental).mp3'), 'vol': 0.2, 'duck': 0.5,
                       'segs': [[0, T(129), 20.0], [T(131), DUR, 70.88]]},              # silencio en "¿La solución?"; ambos tramos sobre el pulso
            'sfx': sorted(sfx, key=lambda s: s[1])}


if __name__ == '__main__':
    capas = ensamblar()
    json.dump({'ancho': 1080, 'alto': 1920, 'fps': 30, 'dur': DUR, 'fondo': NEGRO, 'capas': capas, 'audio': os.path.join(HERE, 'audio.wav')},
              open(os.path.join(HERE, 'timeline.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(audio_cfg(), open(os.path.join(HERE, 'audio.json'), 'w'), ensure_ascii=False, indent=1)
    solo = sum(p['solo'] for p in PLANOS); fondos = {}
    for p in PLANOS:
        k = {str(BLANCO): 'blanco', str(NEGRO): 'negro', str(AZUL): 'azul'}.get(str(p['fondo']), 'imagen'); fondos[k] = fondos.get(k, 0) + 1
    huecos = [(a['t1'], b['t0']) for a, b in zip(PLANOS, PLANOS[1:]) if abs(a['t1'] - b['t0']) > 1e-6]
    durs = sorted(p['t1'] - p['t0'] for p in PLANOS)
    print(f'planos {len(PLANOS)} | mediana {durs[len(durs) // 2]:.2f}s | solo imagen+subtítulo {solo} ({100 * solo / len(PLANOS):.0f} %) | '
          f'fondos {fondos} | archivos únicos {len(USADOS)} | huecos {huecos}')
