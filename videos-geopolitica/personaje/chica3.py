"""Sofía v3: MISMO diseño que chica.py (pelo largo castaño chocolate con pinza de estrella amarilla, cárdigan lila abierto sobre
camiseta blanca, jeans, zapatillas blancas) con más detalle: ojos v3 con pestañas, mechones con brillo, sombra del flequillo,
botones con brillo, bolsillos y puños del cárdigan, costuras del jean. 13 expresiones, 6 poses."""
from alto2 import DEFS, limb, OUT, SKIN_D
from chica import EXTRA, HAIR_C, HAIR_CL, CARD_D, CARD_L, back_hair
import rasgos3 as R

DEFS3 = DEFS + EXTRA + '<defs>' + R.iris_defs('S', '#E0A860', '#8A5428', '#3A2010') + \
    '<linearGradient id="fqS" x1="0" y1="0" x2="0" y2="1"><stop offset="0.45" stop-color="#6A4060" stop-opacity="0.45"/><stop offset="1" stop-color="#6A4060" stop-opacity="0"/></linearGradient></defs>'
POSES = ['normal', 'saluda', 'manos', 'senala', 'cruzado', 'menton']

def head(exp='normal'):
    s = [DEFS3]
    s.append(f'<path d="M-100 -30 Q-104 60 -50 100 Q0 124 50 100 Q104 60 100 -30 Q92 -114 0 -118 Q-92 -114 -100 -30Z" fill="url(#skA)" stroke="{OUT}" stroke-width="6"/>')
    s.append(f'<path d="M56 -56 Q98 -8 86 48 Q72 86 38 104 Q80 56 64 -18Z" fill="{SKIN_D}" opacity="0.55"/>')
    s.append(f'<path d="M-36 108 Q0 120 36 108 Q0 116 -36 108Z" fill="{SKIN_D}" opacity="0.6"/>')
    s.append(f'<path d="M-98 -120 L98 -120 L98 -10 Q0 2 -98 -10Z" fill="url(#fqS)"/>')  # sombra del flequillo
    s.append(f'<path d="M-112 -10 Q-130 -110 -40 -144 Q40 -168 100 -120 Q128 -84 116 -10 Q104 -60 84 -78 Q60 -40 20 -36 Q50 -70 44 -96 Q0 -50 -50 -46 Q-20 -70 -24 -92 Q-60 -60 -92 -50 Q-100 -30 -112 -10Z" fill="url(#hcB)" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>')
    s.append(f'<path d="M-112 -20 Q-128 60 -110 130 Q-96 90 -92 40 Q-90 0 -96 -30Z M112 -20 Q128 60 110 130 Q96 90 92 40 Q90 0 96 -30Z" fill="url(#hcB)" stroke="{OUT}" stroke-width="5"/>')
    s.append(f'<path d="M-70 -122 Q-10 -150 50 -134" stroke="{HAIR_CL}" stroke-width="9" fill="none" stroke-linecap="round" opacity="0.9"/><path d="M-90 -100 Q-80 -124 -60 -132" stroke="#C88A6A" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.7"/>')
    s.append(f'<path d="M-106 10 q-8 40 2 80 M106 10 q8 40 -2 80" stroke="{HAIR_CL}" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.7"/>')
    s.append(f'<g transform="translate(78 -92) rotate(15)"><path d="M0 -22 L6 -7 L22 -7 L9 3 L14 19 L0 9 L-14 19 L-9 3 L-22 -7 L-6 -7Z" fill="#FFD23F" stroke="{OUT}" stroke-width="4"/><path d="M-4 -12 L0 -3 L-10 -3" stroke="#FFF3B0" stroke-width="3" fill="none" stroke-linecap="round"/></g>')
    s.append(R.brows(exp, HAIR_C, 6, (-76, -28), -38))
    s.append(R.eyes(exp, 'S', 50, fem=True))
    s.append(R.blush(exp, 62, fem=True))
    s.append(f'<path d="M3 42 q6 7 -2 11" stroke="#B8B0CC" stroke-width="4" fill="none" stroke-linecap="round"/>')
    s.append(R.mouth(exp, 0.85))
    if exp in ('normal', 'sonrisa', 'sonrojado', 'picaro'):
        s.append(f'<path d="M-10 86 Q0 90 10 86" stroke="#E87A90" stroke-width="3" fill="none" opacity="0.6"/>')
    s.append(R.extras(exp))
    if exp == 'sonrojado':
        s.append(f'<path d="M110 -150 C96 -168 76 -150 110 -126 C144 -150 124 -168 110 -150Z" fill="#FF4F7B" stroke="{OUT}" stroke-width="4"/>')
    if exp == 'pensando':
        s.append(f'<circle cx="-150" cy="-150" r="10" fill="#fff" stroke="{OUT}" stroke-width="4"/><circle cx="-178" cy="-188" r="16" fill="#fff" stroke="{OUT}" stroke-width="4"/><text x="-232" y="-216" font-family="Inter,Arial" font-weight="900" font-size="64" fill="{OUT}">?</text>')
    if exp == 'enojado':
        s.append('<path d="M110 -150 l26 0 m-13 -13 l0 26" stroke="#E8344A" stroke-width="10" stroke-linecap="round"/>')
    return ''.join(s)

def arm(d, h, flip=False, point=None):
    return limb(d, 40, 'url(#cdB)', hl=CARD_L) + R.hand(*h, flip=flip, point=point, r=19)

def body(pose='normal'):
    s = [DEFS3, f'<g transform="translate(0 -40)">{back_hair()}<path d="M-120 40 q-10 120 6 240 M120 40 q10 120 -6 240" stroke="#2A160E" stroke-width="3.5" fill="none" opacity="0.6"/></g>']
    for d, fx in (('M-20 430 L-52 790', -56), ('M20 430 L52 790', 56)):
        s.append(limb(d, 46, 'url(#jnB)', hl='#8AA8E0'))
        s.append(f'<path d="{d}" stroke="#E8B04A" stroke-width="2.5" fill="none" stroke-dasharray="6 5" opacity="0.8" transform="translate({10 if fx>0 else -10} 0)"/>')
        mx = fx * 0.55
        s.append(f'<path d="M{mx-16} 600 q16 7 32 0 M{mx-14} 640 q14 5 28 0" stroke="#2A4070" stroke-width="3" fill="none" opacity="0.6"/>')
        s.append(f'<path d="M{fx-40} 816 Q{fx-42} 782 {fx} 780 Q{fx+48} 784 {fx+50} 818Z" fill="#F4F4FA" stroke="{OUT}" stroke-width="5"/><path d="M{fx-40} 808 H{fx+50}" stroke="{CARD_D}" stroke-width="6"/>')
        s.append(f'<path d="M{fx-12} 790 l9 7 m4 -9 l9 7" stroke="#9A96B0" stroke-width="3" stroke-linecap="round"/><path d="M{fx-36} 806 Q{fx-28} 794 {fx-12} 792" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>')
    front = []
    rest_l = ('M-66 150 Q-102 260 -88 390', (-88, 408))
    if pose == 'saluda':
        front += [arm(*rest_l, True), arm('M64 150 Q140 140 156 60 Q162 10 156 -30', (156, -50))]
    elif pose == 'manos':
        front += [arm('M-64 150 Q-96 250 -20 330', (-14, 336), True), arm('M64 150 Q96 250 20 330', (14, 336))]
    elif pose == 'senala':
        front += [arm(*rest_l, True), arm('M64 150 Q160 150 246 122', (264, 118), point=(36, -6))]
    elif pose == 'cruzado':
        front += [arm('M-66 150 Q-100 256 -20 264 L36 256', (46, 256)), arm('M66 150 Q100 236 20 232 L-36 232', (-46, 232), True)]
    elif pose == 'menton':
        front += [arm(*rest_l, True), arm('M66 150 Q140 296 36 98', (30, 84))]
    else:
        front += [arm(*rest_l, True), arm('M66 150 Q102 260 88 390', (88, 408))]
    s.append(f'<path d="M-72 120 Q-82 280 -68 440 L68 440 Q82 280 72 120 Q40 104 0 104 Q-40 104 -72 120Z" fill="#FAFAFE" stroke="{OUT}" stroke-width="6"/>')
    s.append(f'<path d="M-24 120 Q0 140 24 120 Q20 160 0 166 Q-20 160 -24 120Z" fill="#E4E2F0" opacity="0.8"/><path d="M-20 300 q20 10 40 0" stroke="#D4D0E4" stroke-width="4" fill="none"/>')
    s.append(f'<path d="M-28 106 Q0 128 28 106" stroke="{OUT}" stroke-width="5" fill="none"/>')
    s.append(f'<path d="M-74 118 Q-86 280 -72 444 L-26 444 Q-34 300 -24 110Z" fill="url(#cdB)" stroke="{OUT}" stroke-width="5"/><path d="M74 118 Q86 280 72 444 L26 444 Q34 300 24 110Z" fill="url(#cdB)" stroke="{OUT}" stroke-width="5"/>')
    s.append(f'<path d="M-30 116 Q-36 280 -30 440" stroke="{CARD_D}" stroke-width="3" fill="none" opacity="0.7"/><path d="M30 116 Q36 280 30 440" stroke="{CARD_D}" stroke-width="3" fill="none" opacity="0.7"/>')
    s.append(f'<path d="M-68 330 h34 v36 h-34Z M34 330 h34 v36 h-34Z" fill="{CARD_D}" opacity="0.4" stroke="{CARD_D}" stroke-width="3"/>')
    s.append(''.join(f'<circle cx="-30" cy="{200+k*70}" r="7" fill="#FFD23F" stroke="{OUT}" stroke-width="3"/><circle cx="-32" cy="{198+k*70}" r="2.5" fill="#FFF3B0"/>' for k in range(3)))
    s.append(f'<path d="M-72 424 H-26 M26 424 H72" stroke="{CARD_D}" stroke-width="10"/>')
    s.append(''.join(f'<path d="M{x} 418 v14" stroke="#5E46B0" stroke-width="2.5"/>' for x in list(range(-68, -28, 8)) + list(range(30, 72, 8))))
    s.append(f'<path d="M-18 86 L-18 108 L18 108 L18 86Z" fill="url(#skA)"/><path d="M-18 96 Q0 110 18 96 L18 108 L-18 108Z" fill="{SKIN_D}"/>')
    s.extend(front)
    return ''.join(s)
