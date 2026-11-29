"""Xeno v3: MISMO diseño que alto2 (gorra azul marino con "?" amarillo, sudadera verde con "?", jogger, zapatillas blancas,
pelo castaño ondulado) con más detalle: sombra de la visera en la frente, ojos v3, mechones con brillo, costuras, bolsillo
canguro, puños y bajo acanalados, pliegues, cordones, sombra del cuello. 13 expresiones, 6 poses."""
from alto2 import DEFS, limb, OUT, HOOD, HOOD_D, HOOD_L, SKIN_D, HAIR, HAIR_L, PANT_L
import rasgos3 as R

DEFS3 = DEFS + '<defs>' + R.iris_defs('X', '#8A7AD8', '#4A3C8E', '#1E1840') + \
    '<linearGradient id="vsX" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A4A78" stop-opacity="0.55"/><stop offset="1" stop-color="#5A4A78" stop-opacity="0"/></linearGradient></defs>'
POSES = ['normal', 'saluda', 'abraza', 'senala', 'cruzado', 'menton']

def head(exp='normal'):
    s = [DEFS3]
    for x in (-108, 108):
        s.append(f'<ellipse cx="{x}" cy="14" rx="18" ry="26" fill="url(#skA)" stroke="{OUT}" stroke-width="5"/>')
        s.append(f'<path d="M{x*0.97} 2 q{6 if x>0 else -6} 12 0 24" stroke="#C8C0DC" stroke-width="4" fill="none" stroke-linecap="round"/>')
    s.append(f'<path d="M-106 -30 Q-110 64 -54 104 Q0 130 54 104 Q110 64 106 -30 Q96 -118 0 -122 Q-96 -118 -106 -30Z" fill="url(#skA)" stroke="{OUT}" stroke-width="6"/>')
    s.append(f'<path d="M60 -60 Q104 -10 92 50 Q76 92 40 110 Q86 60 70 -20Z" fill="{SKIN_D}" opacity="0.6"/>')
    s.append(f'<path d="M-40 112 Q0 126 40 112 Q0 120 -40 112Z" fill="{SKIN_D}" opacity="0.6"/>')
    # sombra de la visera sobre la frente
    s.append(f'<path d="M-104 -70 L104 -70 L104 -16 Q0 -30 -104 -16Z" fill="url(#vsX)"/>')
    # pelo
    s.append(f'<path d="M-116 -40 Q-130 10 -112 50 Q-104 20 -100 -10 Q-96 30 -84 44 Q-86 0 -80 -30Z" fill="url(#hrA)" stroke="{OUT}" stroke-width="5"/>')
    s.append(f'<path d="M116 -40 Q130 10 112 50 Q104 20 100 -10 Q96 30 84 44 Q86 0 80 -30Z" fill="url(#hrA)" stroke="{OUT}" stroke-width="5"/>')
    s.append(f'<path d="M-96 -70 Q-90 -30 -70 -24 Q-74 -46 -60 -56 Q-56 -24 -30 -22 Q-40 -48 -20 -60 Q-14 -30 14 -28 Q4 -52 24 -62 Q34 -30 62 -30 Q50 -54 70 -62 Q80 -36 98 -40 Q104 -60 96 -74Z" fill="url(#hrA)" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>')
    s.append(f'<path d="M-60 -48 q10 10 6 22 M10 -50 q10 10 4 20 M62 -52 q8 10 4 20 M-30 -50 q6 8 4 16 M38 -52 q6 8 3 16" stroke="{HAIR_L}" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.85"/>')
    s.append(f'<path d="M-108 -20 q-6 22 2 40 M108 -20 q6 22 -2 40" stroke="{HAIR_L}" stroke-width="3.5" fill="none" stroke-linecap="round" opacity="0.7"/>')
    # gorra
    s.append(f'<path d="M-118 -62 Q-122 -170 0 -176 Q122 -170 118 -62 Q0 -84 -118 -62Z" fill="url(#cpA)" stroke="{OUT}" stroke-width="6"/>')
    s.append(f'<path d="M0 -176 L0 -78 M-60 -168 Q-40 -120 -46 -74 M60 -168 Q40 -120 46 -74" stroke="#4A5070" stroke-width="4" fill="none" opacity="0.8"/>')
    s.append(f'<path d="M-104 -80 Q0 -98 104 -80" stroke="#4A5070" stroke-width="3" fill="none" stroke-dasharray="7 7" opacity="0.9"/>')
    s.append(''.join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#14161F"/>' for x, y in ((-70, -140), (70, -140), (-30, -158), (30, -158))))
    s.append(f'<circle cx="0" cy="-174" r="9" fill="#262A3C" stroke="{OUT}" stroke-width="4"/>')
    s.append(f'<path d="M-70 -150 Q-30 -170 20 -164" stroke="#6A7090" stroke-width="9" fill="none" stroke-linecap="round" opacity="0.75"/><path d="M-84 -120 Q-80 -146 -60 -158" stroke="#8890B0" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.6"/>')
    s.append(f'<path d="M-128 -66 Q0 -96 128 -66 Q150 -54 132 -40 Q0 -66 -132 -40 Q-150 -54 -128 -66Z" fill="#FFC93C" stroke="{OUT}" stroke-width="6"/>')
    s.append(f'<path d="M-132 -42 Q0 -68 132 -42 Q0 -58 -132 -42Z" fill="#C8901A" opacity="0.8"/><path d="M-110 -70 Q0 -92 110 -70" stroke="#FFE69A" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.9"/>')
    s.append(f'<path d="M-118 -50 Q0 -74 118 -50" stroke="#E0A520" stroke-width="4" fill="none" stroke-dasharray="6 6"/>')
    s.append(f'<circle cx="0" cy="-122" r="30" fill="#FFC93C" stroke="{OUT}" stroke-width="5"/><path d="M-20 -136 a24 24 0 0 1 30 -8" stroke="#FFE69A" stroke-width="5" fill="none" stroke-linecap="round"/><text x="0" y="-106" text-anchor="middle" font-family="Inter,Arial" font-weight="900" font-size="44" fill="{OUT}">?</text>')
    # cara
    s.append(R.brows(exp, HAIR, 10))
    s.append(R.eyes(exp, 'X', 52))
    s.append(R.blush(exp, 66))
    s.append(f'<path d="M4 42 q8 9 -2 14" stroke="#B8B0CC" stroke-width="4.5" fill="none" stroke-linecap="round"/><circle cx="-2" cy="52" r="3" fill="#fff" opacity="0.8"/>')
    s.append(R.mouth(exp))
    s.append(R.extras(exp))
    if exp == 'pensando':
        s.append(f'<circle cx="150" cy="-150" r="10" fill="#fff" stroke="{OUT}" stroke-width="4"/><circle cx="178" cy="-188" r="16" fill="#fff" stroke="{OUT}" stroke-width="4"/><text x="214" y="-216" font-family="Inter,Arial" font-weight="900" font-size="64" fill="{OUT}">?</text>')
    if exp == 'enojado':
        s.append('<path d="M124 -170 l26 0 m-13 -13 l0 26" stroke="#E8344A" stroke-width="10" stroke-linecap="round"/>')
    return ''.join(s)

def arm(d, h, flip=False, point=None):
    return limb(d, 46, 'url(#hdA)', hl=HOOD_L) + R.hand(*h, flip=flip, point=point)

def body(pose='normal'):
    s = [DEFS3]
    for d, fx in (('M-22 440 L-64 800', -70), ('M22 440 L64 800', 70)):
        s.append(limb(d, 50, 'url(#ptA)', hl=PANT_L))
        s.append(f'<path d="{d}" stroke="#14161F" stroke-width="3" fill="none" opacity="0.6" transform="translate({8 if fx>0 else -8} 0)"/>')
        mx = fx * 0.6
        s.append(f'<path d="M{mx-18} 610 q18 8 36 0 M{mx-16} 650 q16 6 32 0" stroke="#14161F" stroke-width="3" fill="none" opacity="0.55"/>')
        s.append(f'<path d="M{fx-30} 770 h60 l2 18 h-64Z" fill="#2B2E3D" stroke="{OUT}" stroke-width="4"/><path d="M{fx-26} 776 h52" stroke="#454A60" stroke-width="3"/>')
        s.append(f'<path d="M{fx-44} 826 Q{fx-46} 790 {fx} 788 Q{fx+52} 792 {fx+56} 828Z" fill="#F4F4FA" stroke="{OUT}" stroke-width="5"/><path d="M{fx-44} 818 H{fx+56}" stroke="{HOOD}" stroke-width="7"/><path d="M{fx-38} 828 H{fx+52}" stroke="#C9C6D8" stroke-width="6"/>')
        s.append(f'<path d="M{fx-14} 796 l10 8 m4 -10 l10 8 m4 -10 l10 8" stroke="#9A96B0" stroke-width="3" stroke-linecap="round"/><path d="M{fx-40} 812 Q{fx-30} 800 {fx-12} 798" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>')
    # brazos según pose (detrás / delante del torso)
    back, front = [], []
    if pose == 'saluda':
        front.append(arm('M70 150 Q150 140 168 60 Q176 0 168 -40', (168, -62))); front.append(arm('M-72 150 Q-118 250 -84 360 Q-70 386 -40 400', (-36, 404), True))
    elif pose == 'abraza':
        front.append(arm('M70 150 Q190 120 300 220', (312, 228))); front.append(arm('M-70 150 Q100 300 310 330', (322, 332)))
    elif pose == 'senala':
        front.append(arm('M70 150 Q170 150 262 120', (282, 116), point=(40, -6))); front.append(arm('M-72 150 Q-118 250 -84 360 Q-70 386 -40 400', (-36, 404), True))
    elif pose == 'cruzado':
        front.append(arm('M-72 150 Q-110 260 -20 270 L40 262', (52, 262))); front.append(arm('M72 150 Q110 240 20 236 L-40 236', (-52, 236), True))
    elif pose == 'menton':
        front.append(arm('M72 150 Q150 300 40 96', (34, 82))); front.append(arm('M-72 150 Q-118 250 -84 360 Q-70 386 -40 400', (-36, 404), True))
    else:
        front.append(arm('M72 150 Q112 260 96 400', (96, 418))); front.append(arm('M-72 150 Q-118 250 -84 360 Q-70 386 -40 400', (-36, 404), True))
    # torso
    s.append(f'<path d="M-62 100 Q0 70 62 100 L66 130 Q0 112 -66 130Z" fill="{HOOD_D}" stroke="{OUT}" stroke-width="5"/>')
    s.append(f'<path d="M-80 124 Q-92 280 -76 450 L76 450 Q92 280 80 124 Q46 106 0 106 Q-46 106 -80 124Z" fill="url(#hdA)" stroke="{OUT}" stroke-width="6"/>')
    s.append(f'<path d="M-50 112 Q-30 150 -6 152 Q0 120 0 108 M50 112 Q30 150 6 152 Q0 120 0 108" fill="{HOOD_D}" opacity="0.45"/>')  # sombra del cuello
    s.append(f'<path d="M-80 140 Q-60 132 -50 120 M80 140 Q60 132 50 120" stroke="{HOOD_D}" stroke-width="4" fill="none"/>')  # costura hombro
    s.append(f'<path d="M-76 420 H76 L74 452 H-74Z" fill="{HOOD_D}" stroke="{OUT}" stroke-width="5"/>')
    s.append(''.join(f'<path d="M{x} 424 v24" stroke="#14603A" stroke-width="3"/>' for x in range(-66, 70, 12)))
    s.append(f'<path d="M-54 326 H54 L62 402 H-62Z" fill="{HOOD_D}" opacity="0.55" stroke="#14603A" stroke-width="3"/><path d="M-54 326 L-62 402 M54 326 L62 402" stroke="#14603A" stroke-width="4"/><path d="M-44 332 Q0 322 44 332" stroke="{HOOD_L}" stroke-width="4" fill="none" opacity="0.7"/>')
    s.append(f'<path d="M-60 200 Q-40 260 -54 320" stroke="{HOOD_D}" stroke-width="5" fill="none" opacity="0.7"/><path d="M48 180 Q62 240 50 300" stroke="{HOOD_L}" stroke-width="6" fill="none" opacity="0.55"/><path d="M-30 300 q12 10 26 6 M14 296 q10 8 22 4" stroke="{HOOD_D}" stroke-width="4" fill="none" opacity="0.7"/>')
    s.append(f'<path d="M-16 126 Q-22 160 -20 196 M16 126 Q22 160 20 196" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M-22 196 l0 14 M22 196 l0 14" stroke="#C9C6D8" stroke-width="8" stroke-linecap="round"/>')
    s.append(f'<circle cx="-16" cy="126" r="5" fill="#C9C6D8" stroke="{OUT}" stroke-width="2"/><circle cx="16" cy="126" r="5" fill="#C9C6D8" stroke="{OUT}" stroke-width="2"/>')
    s.append(f'<text x="0" y="292" text-anchor="middle" font-family="Inter,Arial" font-weight="900" font-size="66" fill="#fff" stroke="{OUT}" stroke-width="3">?</text>')
    s.append(f'<path d="M-20 86 L-20 110 L20 110 L20 86Z" fill="url(#skA)"/><path d="M-20 98 Q0 112 20 98 L20 110 L-20 110Z" fill="{SKIN_D}"/>')
    s.extend(back); s.extend(front)
    # puños acanalados en los extremos de los brazos (se ven sobre la mano dibujada)
    return ''.join(s)

if __name__ == '__main__':
    import sys
    print(head(sys.argv[1] if len(sys.argv) > 1 else 'normal'))
