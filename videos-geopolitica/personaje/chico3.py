"""Chicos secundarios v3 (Mateo, hermano, profesor, kiosquero): MISMA cabeza sin gorra de alto.py (pelo negro con mechones)
pero con los rasgos v3 (ojos con iris degradado, párpados, 13 expresiones), igual que Xeno y Sofía."""
import re
import alto, rasgos3 as R
from alto import OUT, SKIN_D, HAIR, DEFS

BASE = alto.head('normal')
HAIRP = ''.join(re.findall(r'<path[^>]*(?:url\(#hrA\)|stroke="#4A4466")[^>]*/>', BASE))
DEFS3 = DEFS + '<defs>' + R.iris_defs('B', '#8A9AB8', '#3A4A6E', '#141C30') + '</defs>'

def head(exp='normal'):
    s = [DEFS3]
    for x in (-108, 108):
        s.append(f'<ellipse cx="{x}" cy="14" rx="18" ry="26" fill="url(#skA)" stroke="{OUT}" stroke-width="5"/>')
    s.append(f'<path d="M-106 -30 Q-110 64 -54 104 Q0 130 54 104 Q110 64 106 -30 Q96 -118 0 -122 Q-96 -118 -106 -30Z" fill="url(#skA)" stroke="{OUT}" stroke-width="6"/>')
    s.append(f'<path d="M60 -60 Q104 -10 92 50 Q76 92 40 110 Q86 60 70 -20Z" fill="{SKIN_D}" opacity="0.6"/>')
    s.append(HAIRP)
    s.append(R.brows(exp, HAIR, 10))
    s.append(R.eyes(exp, 'B', 52))
    s.append(R.blush(exp, 66))
    s.append(f'<path d="M4 42 q8 9 -2 14" stroke="#B8B0CC" stroke-width="4.5" fill="none" stroke-linecap="round"/>')
    s.append(R.mouth(exp))
    s.append(R.extras(exp))
    return ''.join(s)
