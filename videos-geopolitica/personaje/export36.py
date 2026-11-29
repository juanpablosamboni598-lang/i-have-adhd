"""Exporta personajes v3 para Remotion (remotion/src/chars36.json). Xeno y Sofía: alto3/chica3 (13 expresiones, 6 poses).
Secundarios: chicas desde chica3 recoloreada (mismas paletas de v28); chicos con cuerpo alto3 recoloreado y cabeza v1 sin gorra."""
import json, re, importlib, sys
sys.path.insert(0, '.')
import rasgos3 as R
from export28 import suf, recolor
import alto3, chica3, alto, chico3

def pack(hmod, bmod, k, poses, mp=None, exps=R.EXPS3, hb=None):
    h = {}
    for e in exps:
        try: h[e] = hmod.head(e)
        except KeyError: pass
    b = {p: bmod.body(p) for p in poses}
    out = {'h': h, 'b': b}
    for part in ('h', 'b'):
        for key in out[part]:
            s = out[part][key]
            if mp: s = recolor(s, mp)
            out[part][key] = suf(s, k)
    return out

C = json.load(open('../remotion/src/chars28.json'))
C['X'] = pack(alto3, alto3, 'X', alto3.POSES)
C['S'] = pack(chica3, chica3, 'S', chica3.POSES)
G = {'C': {'#6A3C2A': '#D0482C', '#2A160E': '#6E1E12', '#9A5E44': '#FF8A6A', '#4A2A1E': '#7A2A18', '#9A80F0': '#2E9C9A', '#C6AEFF': '#5CCBC6', '#7A5ED0': '#1E7472', '#B79CFF': '#4FBDB8', '#7E62D6': '#1E7472', '#DCCEFF': '#A8EEEA', '#5E46B0': '#14605E'},
     'M': {'#6A3C2A': '#9A6A40', '#2A160E': '#4A3018', '#9A80F0': '#E8735C', '#C6AEFF': '#FF9A84', '#7A5ED0': '#B8503C', '#B79CFF': '#F08A72', '#7E62D6': '#B8503C', '#DCCEFF': '#FFC9BC', '#5E46B0': '#8A3A2A'},
     'D': {'#6A3C2A': '#B8B8C4', '#2A160E': '#6A6A78', '#9A5E44': '#E8E8F0', '#4A2A1E': '#5A5A66', '#9A80F0': '#2E3A6A', '#C6AEFF': '#4A5A94', '#7A5ED0': '#1E2648', '#B79CFF': '#3A4A80', '#7E62D6': '#1E2648', '#DCCEFF': '#8A9AD0', '#5E46B0': '#141A34'}}
for k, mp in G.items():
    C[k] = pack(chica3, chica3, k, chica3.POSES, mp)

class Mama:  # la mamá: mismo cuerpo que Sofía pero con moño, lentes y pelo corto (sin pinza de estrella) para no confundirlas
    OUT = '#1A1424'
    @staticmethod
    def head(e):
        s = chica3.head(e)
        s = re.sub(r'<g transform="translate\(78 -92\) rotate\(15\)">.*?</g>', '', s, count=1)
        bun = f'<circle cx="0" cy="-176" r="48" fill="url(#hcB)" stroke="{Mama.OUT}" stroke-width="5"/><path d="M-30 -196 Q0 -214 26 -190" stroke="#C88A6A" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.7"/>'
        s = s.replace('<path d="M-100 -30 Q-104 60', bun + '<path d="M-100 -30 Q-104 60', 1)
        gl = (f'<g fill="none" stroke="#3A2A40" stroke-width="6"><rect x="-96" y="-38" width="92" height="80" rx="30"/><rect x="4" y="-38" width="92" height="80" rx="30"/>'
              f'<path d="M-4 -6 Q0 -14 4 -6 M-96 -10 L-108 -16 M96 -10 L108 -16"/></g><path d="M-80 -26 l20 -6 M20 -26 l20 -6" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.7"/>')
        i = s.find('<path d="M3 42 q6 7 -2 11"')
        return s[:i] + gl + s[i:]
    @staticmethod
    def body(p):
        s = chica3.body(p)
        return re.sub(r'<g transform="translate\(0 -40\)">.*?</g>', '', s, count=1)
C['M'] = pack(Mama, Mama, 'M', chica3.POSES, G['M'])
GREEN = ['#2FB86A', '#1E8048', '#7BE0A6', '#22A15A', '#43CC7E', '#18703E', '#14603A']
B = {'H': ['#2E6FD8', '#1E4EA8', '#9CC2FF', '#2A62C8', '#4C8EF0', '#163A80', '#123070'],
     'MT': ['#C8283A', '#8A1424', '#FF9AA6', '#B8202E', '#E84A5A', '#6A0E1A', '#5A0A14'],
     'T': ['#7A5A3E', '#4E3824', '#C8A888', '#6E5034', '#9A7656', '#3E2C1A', '#342414'],
     'K': ['#6A7484', '#424A58', '#B8C2D0', '#5E6878', '#8A94A4', '#363C48', '#2C3240']}
HEADMAP = {'H': {'#E8650E': '#2E6FD8', '#FF8A2E': '#4C8EF0', '#FF7A1A': '#3A7CE8', '#C24F06': '#1E4EA8', '#C9560A': '#1E4EA8', '#FFB070': '#9CC2FF'}}
for k, cols in B.items():
    mp = dict(zip(GREEN, cols))
    b = {p: suf(recolor(alto3.body(p), mp).replace('<text x="0" y="292"', '<text opacity="0" x="0" y="292"'), k) for p in alto3.POSES}
    C[k]['b'] = b
    C[k]['h'] = {e: suf(chico3.head(e), k) for e in R.EXPS3}
    C[k]['h']['preocupado'] = C[k]['h'].get('preocupado', C[k]['h']['llorando'])
json.dump(C, open('../remotion/src/chars36.json', 'w'), ensure_ascii=False)
print({k: (len(v['h']), len(v['b'])) for k, v in C.items()})
