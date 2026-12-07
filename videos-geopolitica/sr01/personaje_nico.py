"""Nico · personaje representativo del canal Sin resolver, dibujado desde cero (no deriva de ningún personaje de jxseng).
Rasgos: pelo rizado oscuro con un rizo en forma de "?" arriba, pecas, ojos verdes grandes, cortavientos mostaza
grande con un pin morado de "?", bermuda caqui, medias altas con rayas y tenis rojos, bolso cruzado.
Formato compatible con el motor (index42/43): cabeza centrada en (0,0) con boca en y=88 y ojos con clipPath "ce…"
(parpadeo); cuerpo con los pies en y=830 y cuello en y≈100. Uso:
  python3 personaje_nico.py          -> sr01/nico_preview.svg (hoja para aprobar)
  python3 personaje_nico.py instalar -> agrega la clave N a remotion/src/chars36.json (solo después de aprobar)."""
import json, sys, os
K = 'N'
OUT = '#1A1424'
HAIR, HAIR2, HAIRH = '#3B2416', '#24150C', '#6B4430'
SK = ('#F7D6B6', '#E8B48A', '#C98D62')
JK, JK2, JK3 = '#F5B90F', '#D99A00', '#FFD95A'   # cortavientos
IRIS = ('#7FE0A0', '#2F9E62', '#14502E')

def defs():
    return (f'<defs><radialGradient id="skA_{K}" cx="0.38" cy="0.32" r="0.85"><stop offset="0" stop-color="{SK[0]}"/>'
            f'<stop offset="0.65" stop-color="{SK[1]}"/><stop offset="1" stop-color="{SK[2]}"/></radialGradient>'
            f'<radialGradient id="ir_{K}" cx="0.5" cy="0.7" r="0.75"><stop offset="0" stop-color="{IRIS[0]}"/><stop offset="0.55" stop-color="{IRIS[1]}"/><stop offset="1" stop-color="{IRIS[2]}"/></radialGradient>'
            f'<linearGradient id="jk_{K}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{JK2}"/><stop offset="0.4" stop-color="{JK}"/><stop offset="0.75" stop-color="{JK3}"/><stop offset="1" stop-color="{JK2}"/></linearGradient>'
            f'<linearGradient id="hr_{K}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HAIRH}"/><stop offset="1" stop-color="{HAIR2}"/></linearGradient></defs>')

# ---------------- CABEZA ----------------
def hair_back():
    c = [(-92, -10, 44), (-70, -58, 50), (-30, -86, 52), (18, -90, 54), (62, -66, 50), (94, -20, 44), (-104, 30, 30), (106, 30, 30)]
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r + 6}" fill="{OUT}"/>' for x, y, r in c) + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#hr_{K})"/>' for x, y, r in c)

def hair_front():
    # flequillo de rizos sobre la frente + rizo en forma de "?"
    b = [(-66, -34, 30), (-30, -48, 32), (8, -52, 32), (46, -44, 30), (78, -22, 26)]
    s = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{HAIR}" stroke="{OUT}" stroke-width="5"/>' for x, y, r in b)
    s += ''.join(f'<path d="M{x - r * 0.5} {y - r * 0.3} q{r * 0.5} -{r * 0.45} {r} 0" stroke="{HAIRH}" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y, r in b)
    q = 'M-6 -120 C-8 -170 58 -176 56 -138 C54 -112 18 -112 14 -92'
    s += f'<path d="{q}" stroke="{OUT}" stroke-width="30" fill="none" stroke-linecap="round"/><path d="{q}" stroke="{HAIR}" stroke-width="19" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M2 -138 C4 -160 40 -164 44 -142" stroke="{HAIRH}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return s

def face_base():
    s = f'<ellipse cx="-100" cy="34" rx="18" ry="24" fill="url(#skA_{K})" stroke="{OUT}" stroke-width="5"/><ellipse cx="100" cy="34" rx="18" ry="24" fill="url(#skA_{K})" stroke="{OUT}" stroke-width="5"/>'
    s += f'<path d="M-96 0 Q-100 96 -40 122 Q0 136 40 122 Q100 96 96 0 Q96 -66 0 -70 Q-96 -66 -96 0Z" fill="url(#skA_{K})" stroke="{OUT}" stroke-width="6"/>'
    for x, y in [(-60, 64), (-48, 72), (-70, 74), (60, 64), (48, 72), (70, 74)]:   # pecas
        s += f'<circle cx="{x}" cy="{y}" r="3.2" fill="#B5683E" opacity="0.75"/>'
    s += f'<path d="M-4 56 q6 8 12 0" stroke="#B9774C" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return s

def eye(cx, side, look=(0, 0), rx=22, ry=27, iris=16):
    lx, ly = look; cid = f'ce{K}{side}{abs(int(cx))}_{K}'
    return (f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="30" rx="{rx}" ry="{ry}"/></clipPath>'
            f'<ellipse cx="{cx}" cy="30" rx="{rx}" ry="{ry}" fill="#FFFFFF" stroke="{OUT}" stroke-width="5"/>'
            f'<g clip-path="url(#{cid})"><circle cx="{cx + lx}" cy="{34 + ly}" r="{iris}" fill="url(#ir_{K})"/><circle cx="{cx + lx}" cy="{35 + ly}" r="{iris * 0.5}" fill="#0A0812"/>'
            f'<circle cx="{cx + lx - 5}" cy="{28 + ly}" r="5" fill="#FFFFFF"/><circle cx="{cx + lx + 6}" cy="{40 + ly}" r="2.4" fill="#FFFFFF"/>'
            f'<path d="M{cx - rx} {30 - ry * 0.55} Q{cx} {30 - ry * 1.1} {cx + rx} {30 - ry * 0.55}" stroke="#D9C9E0" stroke-width="7" fill="none" opacity="0.6"/></g>')

def brows(l, r):
    return ''.join(f'<path d="{d}" stroke="{HAIR2}" stroke-width="9" fill="none" stroke-linecap="round"/>' for d in (l, r))

BROW = {
    'normal': ('M-58 -6 Q-40 -14 -20 -8', 'M20 -8 Q40 -14 58 -6'),
    'alto': ('M-60 -16 Q-40 -28 -20 -20', 'M20 -20 Q40 -28 60 -16'),
    'enojado': ('M-60 -14 Q-40 -8 -18 2', 'M18 2 Q40 -8 60 -14'),
    'triste': ('M-58 -2 Q-40 -10 -22 -20', 'M22 -20 Q40 -10 58 -2'),
    'pensando': ('M-58 -8 Q-40 -14 -20 -10', 'M20 -20 Q40 -30 60 -18'),
    'picaro': ('M-58 -4 Q-40 -8 -20 -4', 'M20 -16 Q40 -26 60 -14'),
}
def blush(o=0.45): return f'<ellipse cx="-62" cy="78" rx="18" ry="9" fill="#FF7E93" opacity="{o}"/><ellipse cx="62" cy="78" rx="18" ry="9" fill="#FF7E93" opacity="{o}"/>'
def mouth(kind):
    return {
        'sonrisa': f'<path d="M-22 84 Q0 102 22 84" stroke="{OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>',
        'normal': f'<path d="M-14 88 Q0 94 14 88" stroke="{OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>',
        'abierta': f'<ellipse cx="0" cy="92" rx="15" ry="19" fill="#5A1A2A" stroke="{OUT}" stroke-width="5"/><ellipse cx="0" cy="102" rx="8" ry="5" fill="#FF7E93"/>',
        'risa': f'<path d="M-30 80 Q0 80 30 80 Q28 118 0 120 Q-28 118 -30 80Z" fill="#5A1A2A" stroke="{OUT}" stroke-width="5"/><path d="M-24 82 H24 V90 H-24Z" fill="#FFFFFF"/><ellipse cx="0" cy="110" rx="12" ry="6" fill="#FF7E93"/>',
        'triste': f'<path d="M-18 96 Q0 84 18 96" stroke="{OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>',
        'enojado': f'<path d="M-20 94 Q0 86 20 94 L18 100 Q0 94 -18 100Z" fill="#5A1A2A" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>',
        'chueca': f'<path d="M-16 90 Q4 96 22 82" stroke="{OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>',
        'ondulada': f'<path d="M-20 92 q7 -7 13 0 q7 7 14 0 q7 -7 13 0" stroke="{OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>',
    }[kind]
def closed_eyes(up=True):
    d = 'M-58 34 Q-38 14 -18 34' if up else 'M-58 26 Q-38 44 -18 26'
    e = 'M18 34 Q38 14 58 34' if up else 'M18 26 Q38 44 58 26'
    return f'<path d="{d}" stroke="{OUT}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="{e}" stroke="{OUT}" stroke-width="7" fill="none" stroke-linecap="round"/>'

def head(exp):
    eyes = lambda look=(0, 0), **kw: eye(-38, 'l', look, **kw) + eye(38, 'r', look, **kw)
    tear = '<path d="M-44 60 q-6 22 4 34 q10 -12 -4 -34Z" fill="#8FD8FF" stroke="#1A1424" stroke-width="3"/><path d="M44 60 q6 22 -4 34 q-10 -12 4 -34Z" fill="#8FD8FF" stroke="#1A1424" stroke-width="3"/>'
    sweat = '<path d="M84 -4 q-10 18 0 26 q10 -8 0 -26Z" fill="#8FD8FF" stroke="#1A1424" stroke-width="3"/>'
    E = {
        'normal': brows(*BROW['normal']) + eyes() + mouth('normal'),
        'sonrisa': brows(*BROW['normal']) + eyes((0, 1)) + mouth('sonrisa') + blush(0.35),
        'sorprendido': brows(*BROW['alto']) + eyes((0, 0), rx=24, ry=31, iris=12) + mouth('abierta'),
        'sonrojado': brows(*BROW['triste']) + eyes((6, 4)) + mouth('ondulada') + blush(0.85),
        'riendo': brows(*BROW['alto']) + closed_eyes(True) + mouth('risa') + blush(0.5),
        'llorando': brows(*BROW['triste']) + closed_eyes(False) + mouth('triste') + tear,
        'enojado': brows(*BROW['enojado']) + eyes((0, 2), ry=22) + mouth('enojado'),
        'pensando': brows(*BROW['pensando']) + eyes((10, -8)) + mouth('chueca'),
        'preocupado': brows(*BROW['triste']) + eyes((0, 3)) + mouth('ondulada') + sweat,
        'asustado': brows(*BROW['alto']) + eyes((0, 0), rx=24, ry=31, iris=10) + mouth('ondulada') + sweat,
        'decidido': brows(*BROW['enojado']) + eyes((0, 0), ry=24) + mouth('chueca'),
        'triste': brows(*BROW['triste']) + eyes((0, 6)) + mouth('triste'),
        'picaro': brows(*BROW['picaro']) + eyes((-6, 2), ry=22) + mouth('chueca') + blush(0.3),
    }[exp]
    return defs() + hair_back() + face_base() + E + hair_front()

# ---------------- CUERPO ----------------
def leg(x1, x2):
    return (f'<path d="M{x1} 440 L{x2} 790" stroke="{OUT}" stroke-width="50" stroke-linecap="round"/><path d="M{x1} 440 L{x2} 790" stroke="url(#skA_{K})" stroke-width="38" stroke-linecap="round"/>'
            f'<path d="M{x2 - 1} 690 L{x2} 785" stroke="{OUT}" stroke-width="52"/><path d="M{x2 - 1} 694 L{x2} 785" stroke="#F4F4FA" stroke-width="40"/>'
            f'<path d="M{x2 - 21} 712 H{x2 + 19} M{x2 - 21} 726 H{x2 + 19}" stroke="#E8344A" stroke-width="6"/>')
def shoe(x, d):
    return (f'<path d="M{x - 30 * d} 790 Q{x - 32 * d} 768 {x} 766 Q{x + 52 * d} 768 {x + 62 * d} 806 L{x + 62 * d} 830 L{x - 32 * d} 830Z" fill="#E8344A" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x - 32 * d} 816 H{x + 62 * d}" stroke="#FFFFFF" stroke-width="10"/><path d="M{x - 6 * d} 778 l{12 * d} 6 m0 -12 l{12 * d} 6" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>')
def shorts():
    return (f'<path d="M-82 400 L-90 560 L-8 566 L0 470 L8 566 L90 560 L82 400Z" fill="#B59A6A" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-82" y="486" width="34" height="40" rx="4" fill="#A0855A" stroke="{OUT}" stroke-width="4"/><rect x="48" y="486" width="34" height="40" rx="4" fill="#A0855A" stroke="{OUT}" stroke-width="4"/>')
def torso():
    s = f'<path d="M-30 86 L-30 118 L30 118 L30 86Z" fill="url(#skA_{K})" stroke="{OUT}" stroke-width="4"/>'
    s += f'<path d="M-70 112 Q-60 96 0 98 Q60 96 70 112 L60 140 Q0 126 -60 140Z" fill="{JK2}" stroke="{OUT}" stroke-width="5"/>'  # capucha doblada
    s += f'<path d="M-92 130 Q-106 300 -88 450 L88 450 Q106 300 92 130 Q50 110 0 112 Q-50 110 -92 130Z" fill="url(#jk_{K})" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M0 116 V448" stroke="{OUT}" stroke-width="4"/><path d="M-6 120 V446 M6 120 V446" stroke="#B88200" stroke-width="2"/>'
    s += f'<path d="M-88 420 H88 L86 452 H-86Z" fill="{JK2}" stroke="{OUT}" stroke-width="5"/>'
    s += f'<path d="M-70 300 L-30 300 L-30 360 L-74 360Z M70 300 L30 300 L30 360 L74 360Z" fill="{JK2}" opacity="0.6" stroke="{OUT}" stroke-width="3"/>'
    s += f'<path d="M-80 140 L-40 190 M80 140 L40 190" stroke="#FFFFFF" stroke-width="7" opacity="0.5"/>'  # franja reflectiva
    s += f'<circle cx="-44" cy="226" r="24" fill="#7A4FE0" stroke="{OUT}" stroke-width="5"/><text x="-44" y="240" font-size="38" font-weight="900" text-anchor="middle" fill="#FFFFFF" font-family="Arial Black, Arial, sans-serif">?</text>'
    s += f'<path d="M58 124 L-70 420" stroke="{OUT}" stroke-width="16"/><path d="M58 124 L-70 420" stroke="#7A4A2A" stroke-width="9"/>'   # bolso cruzado
    s += f'<rect x="-104" y="404" width="64" height="50" rx="10" fill="#8A5A34" stroke="{OUT}" stroke-width="5"/><path d="M-104 420 H-40" stroke="{OUT}" stroke-width="4"/>'
    return s
def arm(path, hand):
    hx, hy = hand
    return (f'<path d="{path}" stroke="{OUT}" stroke-width="56" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
            f'<path d="{path}" stroke="url(#jk_{K})" stroke-width="44" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
            f'<ellipse cx="{hx}" cy="{hy}" rx="22" ry="24" fill="url(#skA_{K})" stroke="{OUT}" stroke-width="5"/>')
ARMS = {
    'normal': (arm('M-86 150 Q-122 270 -104 394', (-102, 414)), arm('M86 150 Q122 270 104 394', (102, 414))),
    'saluda': (arm('M-86 150 Q-122 270 -104 394', (-102, 414)), arm('M86 150 Q150 110 150 -10', (152, -34))),
    'abraza': (arm('M-86 150 Q-130 260 -40 330', (-26, 336)), arm('M86 150 Q130 260 40 330', (26, 336))),
    'senala': (arm('M-86 150 Q-122 270 -104 394', (-102, 414)), arm('M86 150 Q170 180 236 150', (260, 146))),
    'cruzado': (arm('M-86 150 Q-120 250 -20 300 L60 290', (66, 288)), arm('M86 150 Q120 250 20 310 L-60 306', (-66, 304))),
    'menton': (arm('M-86 150 Q-122 270 -104 394', (-102, 414)), arm('M86 150 Q120 260 40 220 L10 140', (6, 118))),
}
def body(pose):
    l, r = ARMS[pose]
    if pose == 'cruzado': return defs() + leg(-36, -52) + leg(36, 52) + shoe(-52, -1) + shoe(52, 1) + shorts() + torso() + r + l
    return defs() + leg(-36, -52) + leg(36, 52) + shoe(-52, -1) + shoe(52, 1) + shorts() + l + torso() + r

def personaje():
    exps = ['normal', 'sorprendido', 'sonrojado', 'riendo', 'llorando', 'enojado', 'pensando', 'preocupado', 'asustado', 'decidido', 'triste', 'picaro', 'sonrisa']
    return {'h': {e: head(e) for e in exps}, 'b': {p: body(p) for p in ARMS}}

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    P = personaje()
    if sys.argv[1:] == ['instalar']:
        f = os.path.join(here, '..', 'remotion', 'src', 'chars36.json'); d = json.load(open(f)); d[K] = P
        json.dump(d, open(f, 'w'), ensure_ascii=False, separators=(',', ':')); print('instalado', K)
    else:
        def full(e, p, x, sc=1.0, y=170):
            return f'<g transform="translate({x} {y}) scale({sc})"><g>{P["b"][p]}</g><g transform="translate(0 -40)">{P["h"][e]}</g></g>'
        big = full('sonrisa', 'saluda', 330, 0.92, 300)
        poses = ''.join(full(e, p, 790 + i * 300, 0.55, 140) for i, (p, e) in enumerate([('normal', 'normal'), ('senala', 'decidido'), ('cruzado', 'picaro'), ('menton', 'pensando')]))
        exps = ['sorprendido', 'riendo', 'enojado', 'triste', 'asustado', 'sonrojado', 'llorando', 'preocupado']
        heads = ''.join(f'<g transform="translate({790 + (i % 4) * 300} {790 + (i // 4) * 330}) scale(0.85)">{P["h"][e]}</g>'
                        f'<text x="{790 + (i % 4) * 300}" y="{790 + (i // 4) * 330 + 150}" text-anchor="middle" font-family="Arial Black, Arial" font-size="24" fill="#3A2E5A">{e}</text>' for i, e in enumerate(exps))
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1420" viewBox="0 0 1920 1420">'
               f'<defs><linearGradient id="bgp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF4DC"/><stop offset="1" stop-color="#F3D9A8"/></linearGradient></defs>'
               f'<rect width="1920" height="1420" fill="url(#bgp)"/>'
               f'<text x="330" y="70" text-anchor="middle" font-family="Arial Black, Arial" font-size="56" fill="#3A2E5A">NICO</text>'
               f'<text x="330" y="1180" text-anchor="middle" font-family="Arial, sans-serif" font-size="26" fill="#3A2E5A">Sin resolver · diseño nuevo</text>'
               f'{big}{poses}{heads}</svg>')
        open(os.path.join(here, 'nico_preview.svg'), 'w').write(svg); print('preview listo')
