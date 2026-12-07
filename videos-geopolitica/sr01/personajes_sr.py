"""Don Ramiro (G, guardia) y Manolo (MQ, maniquí) · personajes de Sin resolver dibujados desde cero.
Reutiliza las piezas genéricas de personaje_nico.py (ojos con clipPath para el parpadeo, bocas, cejas) con otro diseño.
- Don Ramiro: ~55 años, piel morena, bigote canoso, cejas pobladas, ojeras, gorra de guardia con placa, camisa azul
  marino de uniforme con placa dorada y radio, barriga, cinturón con linterna, pantalón oscuro y zapatos negros.
- Manolo: maniquí de tienda beige brillante, cabeza de huevo sin pelo con una peluca plateada horrible torcida, ojos
  pintados (no parpadea ni cambia de cara: es un maniquí), articulaciones de bola, chaleco elegante y corbatín rojo.
Uso: python3 personajes_sr.py -> sr01/guardia_maniqui_preview.svg · python3 personajes_sr.py instalar -> claves G y MQ."""
import json, os, sys, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('nico', os.path.join(here, 'personaje_nico.py')); n = importlib.util.module_from_spec(spec); spec.loader.exec_module(n)
OUT = n.OUT
EXPS = ['normal', 'sorprendido', 'sonrojado', 'riendo', 'llorando', 'enojado', 'pensando', 'preocupado', 'asustado', 'decidido', 'triste', 'picaro', 'sonrisa']
POSES = ['normal', 'saluda', 'abraza', 'senala', 'cruzado', 'menton']

# ================= DON RAMIRO =================
def guardia():
    n.K = 'G'; n.SK = ('#C98E62', '#A86B42', '#7A4A2A'); n.IRIS = ('#C89A62', '#7A4A20', '#3A2008')
    n.HAIR, n.HAIR2, n.HAIRH = '#B8B8C2', '#7C7C88', '#E4E4EA'
    NAVY, NAVY2, NAVYH = '#24365E', '#18243F', '#3C5490'
    def defs():
        return n.defs() + (f'<defs><linearGradient id="un_G" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{NAVY2}"/>'
                           f'<stop offset="0.45" stop-color="{NAVY}"/><stop offset="0.8" stop-color="{NAVYH}"/><stop offset="1" stop-color="{NAVY2}"/></linearGradient></defs>')
    def face():
        s = f'<ellipse cx="-104" cy="38" rx="17" ry="24" fill="url(#skA_G)" stroke="{OUT}" stroke-width="5"/><ellipse cx="104" cy="38" rx="17" ry="24" fill="url(#skA_G)" stroke="{OUT}" stroke-width="5"/>'
        s += f'<path d="M-100 -6 Q-112 30 -96 58 L-82 52 Q-90 24 -84 -2Z" fill="{n.HAIR}" stroke="{OUT}" stroke-width="4"/><path d="M100 -6 Q112 30 96 58 L82 52 Q90 24 84 -2Z" fill="{n.HAIR}" stroke="{OUT}" stroke-width="4"/>'
        s += f'<path d="M-98 -4 Q-104 104 -46 130 Q0 142 46 130 Q104 104 98 -4 Q96 -60 0 -62 Q-96 -60 -98 -4Z" fill="url(#skA_G)" stroke="{OUT}" stroke-width="6"/>'
        s += f'<path d="M-62 56 q16 8 30 0 M32 56 q16 8 30 0" stroke="#6A3E22" stroke-width="4" fill="none" opacity="0.7"/>'
        s += f'<path d="M-8 44 Q-14 66 -4 70 Q8 74 14 66" stroke="#6A3E22" stroke-width="5" fill="none" stroke-linecap="round"/>'
        s += f'<path d="M-74 -26 q10 -4 20 0 M54 -26 q10 -4 20 0" stroke="#6A3E22" stroke-width="3" fill="none" opacity="0.6"/>'
        return s
    def mustache(): return (f'<path d="M-44 80 Q-30 64 0 72 Q30 64 44 80 Q36 92 18 86 Q6 82 0 86 Q-6 82 -18 86 Q-36 92 -44 80Z" fill="{n.HAIR}" stroke="{OUT}" stroke-width="5"/>'
                            f'<path d="M-30 76 q10 -4 22 0 M8 76 q10 -4 22 0" stroke="{n.HAIRH}" stroke-width="3" fill="none"/>')
    def cap():
        return (f'<g transform="translate(0 -16)"><path d="M-104 -10 Q-108 -96 0 -104 Q108 -96 104 -10 Z" fill="{NAVY}" stroke="{OUT}" stroke-width="6"/>'
                f'<path d="M-90 -40 Q0 -70 90 -40" stroke="{NAVYH}" stroke-width="6" fill="none" opacity="0.7"/>'
                f'<path d="M-112 -12 Q0 -34 112 -12 Q118 4 104 8 Q0 -10 -104 8 Q-118 4 -112 -12Z" fill="#101828" stroke="{OUT}" stroke-width="5"/>'
                f'<path d="M0 -84 L12 -70 L10 -50 L0 -42 L-10 -50 L-12 -70Z" fill="#FFD23F" stroke="{OUT}" stroke-width="4"/></g>')
    def brows(k):
        a, b = n.BROW[k]; return ''.join(f'<path d="{d}" stroke="{OUT}" stroke-width="17" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{n.HAIR}" stroke-width="11" fill="none" stroke-linecap="round"/>' for d in (a, b))
    def head(exp):
        eyes = lambda look=(0, 0), **kw: n.eye(-38, 'l', look, **{'rx': 18, 'ry': 20, 'iris': 13, **kw}) + n.eye(38, 'r', look, **{'rx': 18, 'ry': 20, 'iris': 13, **kw})
        sweat = '<path d="M86 10 q-10 18 0 26 q10 -8 0 -26Z" fill="#8FD8FF" stroke="#1A1424" stroke-width="3"/>'
        tear = '<path d="M-42 56 q-6 22 4 34 q10 -12 -4 -34Z" fill="#8FD8FF" stroke="#1A1424" stroke-width="3"/><path d="M42 56 q6 22 -4 34 q-10 -12 4 -34Z" fill="#8FD8FF" stroke="#1A1424" stroke-width="3"/>'
        m = {'normal': 'normal', 'sonrisa': 'sonrisa', 'sorprendido': 'abierta', 'sonrojado': 'ondulada', 'riendo': 'risa', 'llorando': 'triste', 'enojado': 'enojado',
             'pensando': 'chueca', 'preocupado': 'ondulada', 'asustado': 'abierta', 'decidido': 'chueca', 'triste': 'triste', 'picaro': 'chueca'}[exp]
        b = {'normal': 'normal', 'sonrisa': 'normal', 'sorprendido': 'alto', 'sonrojado': 'triste', 'riendo': 'alto', 'llorando': 'triste', 'enojado': 'enojado',
             'pensando': 'pensando', 'preocupado': 'triste', 'asustado': 'alto', 'decidido': 'enojado', 'triste': 'triste', 'picaro': 'picaro'}[exp]
        if exp == 'riendo': e = n.closed_eyes(True)
        elif exp == 'llorando': e = n.closed_eyes(False) + tear
        elif exp in ('sorprendido', 'asustado'): e = eyes((0, 0), rx=21, ry=25, iris=10)
        elif exp in ('enojado', 'decidido'): e = eyes((0, 2), ry=15)
        elif exp == 'pensando': e = eyes((8, -6))
        elif exp == 'picaro': e = eyes((-5, 2), ry=15)
        elif exp in ('triste', 'preocupado'): e = eyes((0, 4))
        else: e = eyes()
        extra = (n.blush(0.5) if exp in ('sonrojado', 'riendo') else '') + (sweat if exp in ('preocupado', 'asustado') else '')
        return defs() + face() + e + n.mouth(m) + mustache() + brows(b) + cap() + extra
    def leg(x1, x2):
        return (f'<path d="M{x1} 450 L{x2} 790" stroke="{OUT}" stroke-width="62" stroke-linecap="round"/><path d="M{x1} 450 L{x2} 790" stroke="#1C2236" stroke-width="50" stroke-linecap="round"/>'
                f'<path d="M{x1 + 8} 470 L{x2 + 8} 780" stroke="#2E3654" stroke-width="8" opacity="0.7"/>')
    def shoe(x, d): return (f'<path d="M{x - 34 * d} 792 Q{x - 34 * d} 772 {x} 772 Q{x + 56 * d} 774 {x + 66 * d} 810 L{x + 66 * d} 830 L{x - 34 * d} 830Z" fill="#141018" stroke="{OUT}" stroke-width="5"/>'
                            f'<path d="M{x - 14 * d} 782 q20 -6 40 2" stroke="#4A4458" stroke-width="4" fill="none"/>')
    def torso():
        s = f'<path d="M-30 86 L-30 118 L30 118 L30 86Z" fill="url(#skA_G)" stroke="{OUT}" stroke-width="4"/>'
        s += f'<path d="M-100 132 Q-128 320 -96 456 L96 456 Q128 320 100 132 Q54 112 0 114 Q-54 112 -100 132Z" fill="url(#un_G)" stroke="{OUT}" stroke-width="6"/>'
        s += f'<path d="M-34 112 L0 158 L34 112 L22 106 L0 132 L-22 106Z" fill="#D8DEF0" stroke="{OUT}" stroke-width="4"/>'
        s += f'<path d="M0 158 V440" stroke="{OUT}" stroke-width="4"/>' + ''.join(f'<circle cx="0" cy="{y}" r="5" fill="#C9C6D8" stroke="{OUT}" stroke-width="2"/>' for y in (196, 260, 324, 388))
        s += f'<path d="M-82 190 h50 v40 h-50Z M32 190 h50 v40 h-50Z" fill="{NAVY2}" stroke="{OUT}" stroke-width="3"/>'
        s += f'<path d="M-56 172 L-44 160 L-32 172 L-34 196 L-44 204 L-54 196Z" fill="#FFD23F" stroke="{OUT}" stroke-width="4"/>'
        s += f'<rect x="44" y="150" width="26" height="44" rx="5" fill="#2A2A30" stroke="{OUT}" stroke-width="4"/><path d="M62 150 v-22" stroke="{OUT}" stroke-width="5"/>'
        s += f'<path d="M-82 158 l-10 -20 M82 158 l10 -20" stroke="#FFD23F" stroke-width="6"/>'
        s += f'<rect x="-98" y="430" width="196" height="30" fill="#141018" stroke="{OUT}" stroke-width="5"/><rect x="-16" y="432" width="32" height="26" rx="4" fill="#C9C6D8" stroke="{OUT}" stroke-width="4"/>'
        s += f'<rect x="64" y="440" width="24" height="70" rx="8" fill="#3A3A44" stroke="{OUT}" stroke-width="4"/><rect x="62" y="500" width="28" height="14" rx="4" fill="#FFF3B0" stroke="{OUT}" stroke-width="3"/>'
        return s
    def arm(path, hand):
        hx, hy = hand
        return (f'<path d="{path}" stroke="{OUT}" stroke-width="58" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
                f'<path d="{path}" stroke="url(#un_G)" stroke-width="46" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
                f'<ellipse cx="{hx}" cy="{hy}" rx="24" ry="26" fill="url(#skA_G)" stroke="{OUT}" stroke-width="5"/>')
    A = {'normal': ('M-94 156 Q-134 280 -112 400', (-110, 420), 'M94 156 Q134 280 112 400', (110, 420)),
         'saluda': ('M-94 156 Q-134 280 -112 400', (-110, 420), 'M94 156 Q160 110 156 -6', (158, -30)),
         'abraza': ('M-94 156 Q-140 270 -44 340', (-30, 346), 'M94 156 Q140 270 44 340', (30, 346)),
         'senala': ('M-94 156 Q-134 280 -112 400', (-110, 420), 'M94 156 Q180 190 246 160', (270, 156)),
         'cruzado': ('M-94 156 Q-130 260 -20 310 L60 300', (68, 298), 'M94 156 Q130 260 20 320 L-60 316', (-68, 314)),
         'menton': ('M-94 156 Q-134 280 -112 400', (-110, 420), 'M94 156 Q130 270 44 230 L12 150', (8, 128))}
    def body(p):
        lp, lh, rp, rh = A[p]; L, R = arm(lp, lh), arm(rp, rh)
        base = defs() + leg(-40, -54) + leg(40, 54) + shoe(-54, -1) + shoe(54, 1)
        return base + torso() + R + L if p == 'cruzado' else base + L + torso() + R
    return {'h': {e: head(e) for e in EXPS}, 'b': {p: body(p) for p in POSES}}

# ================= MANOLO (maniquí) =================
def maniqui():
    BE, BE2, BEH = '#EADBC4', '#C9B494', '#FFF6E8'
    d = (f'<defs><radialGradient id="skA_MQ" cx="0.38" cy="0.3" r="0.85"><stop offset="0" stop-color="{BEH}"/><stop offset="0.65" stop-color="{BE}"/><stop offset="1" stop-color="{BE2}"/></radialGradient>'
         f'<linearGradient id="vs_MQ" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3A3048"/><stop offset="0.5" stop-color="#5A4A70"/><stop offset="1" stop-color="#2E2638"/></linearGradient>'
         f'<linearGradient id="wg_MQ" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4F6FF"/><stop offset="1" stop-color="#A8AEC4"/></linearGradient></defs>')
    def head(_):
        s = d + f'<path d="M-86 10 Q-90 -96 0 -100 Q90 -96 86 10 Q84 110 0 132 Q-84 110 -86 10Z" fill="url(#skA_MQ)" stroke="{OUT}" stroke-width="6"/>'
        s += f'<ellipse cx="-34" cy="-50" rx="26" ry="12" fill="#FFFFFF" opacity="0.6" transform="rotate(-20 -34 -50)"/>'
        s += f'<ellipse cx="-34" cy="34" rx="9" ry="12" fill="#3A3048"/><ellipse cx="34" cy="34" rx="9" ry="12" fill="#3A3048"/><circle cx="-37" cy="30" r="3" fill="#FFFFFF"/><circle cx="31" cy="30" r="3" fill="#FFFFFF"/>'
        s += f'<path d="M-54 10 q16 -8 34 -2 M20 8 q18 -6 34 2" stroke="{BE2}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        s += f'<path d="M-4 56 q4 10 10 4" stroke="{BE2}" stroke-width="4" fill="none"/><path d="M-16 92 H16" stroke="#A88A6A" stroke-width="5" stroke-linecap="round"/>'
        s += (f'<g transform="rotate(-12 0 -60)"><path d="M-100 -20 Q-112 -120 -10 -126 Q96 -132 104 -30 Q90 -44 76 -34 Q66 -60 40 -50 Q20 -74 -6 -56 Q-30 -78 -52 -52 Q-76 -66 -84 -36 Q-94 -40 -100 -20Z" fill="url(#wg_MQ)" stroke="{OUT}" stroke-width="5"/>'
              f'<path d="M-70 -96 q20 -14 40 -4 M-10 -110 q24 -12 46 2 M40 -100 q20 -6 34 10" stroke="#FFFFFF" stroke-width="5" fill="none" stroke-linecap="round"/>'
              f'<path d="M-104 -24 q-14 30 4 46 M104 -32 q14 26 -2 44" stroke="url(#wg_MQ)" stroke-width="14" fill="none" stroke-linecap="round"/></g>')
        return s
    def joint(x, y, r=16): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#skA_MQ)" stroke="{OUT}" stroke-width="4"/>'
    def limb(path, w=40): return (f'<path d="{path}" stroke="{OUT}" stroke-width="{w + 12}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
                                  f'<path d="{path}" stroke="url(#skA_MQ)" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    def torso():
        s = f'<rect x="-22" y="80" width="44" height="44" fill="url(#skA_MQ)" stroke="{OUT}" stroke-width="5"/>'
        s += f'<path d="M-86 128 Q-100 300 -70 450 L70 450 Q100 300 86 128 Q44 112 0 114 Q-44 112 -86 128Z" fill="url(#skA_MQ)" stroke="{OUT}" stroke-width="6"/>'
        s += f'<path d="M-62 150 Q-74 300 -52 440 L52 440 Q74 300 62 150 L24 150 L0 230 L-24 150Z" fill="url(#vs_MQ)" stroke="{OUT}" stroke-width="5"/>'
        s += ''.join(f'<circle cx="0" cy="{y}" r="5" fill="#FFD23F" stroke="{OUT}" stroke-width="2"/>' for y in (270, 320, 370))
        s += f'<path d="M-30 128 L-2 142 L-30 156Z M30 128 L2 142 L30 156Z" fill="#E8344A" stroke="{OUT}" stroke-width="4"/><circle cx="0" cy="142" r="7" fill="#B8203A" stroke="{OUT}" stroke-width="3"/>'
        s += f'<path d="M-70 450 L70 450 L62 480 L-62 480Z" fill="url(#skA_MQ)" stroke="{OUT}" stroke-width="5"/>'
        return s
    def legs():
        s = limb('M-34 470 L-40 640', 40) + limb('M-40 640 L-44 800', 38) + limb('M34 470 L40 640', 40) + limb('M40 640 L44 800', 38)
        s += joint(-40, 640) + joint(40, 640)
        s += f'<rect x="-120" y="806" width="240" height="24" rx="10" fill="#7A7A88" stroke="{OUT}" stroke-width="5"/><path d="M0 806 V780" stroke="#7A7A88" stroke-width="12"/>'
        return s
    def arm(a, b, hand):
        return limb(f'M{a[0]} {a[1]} L{b[0]} {b[1]}', 34) + limb(f'M{b[0]} {b[1]} L{hand[0]} {hand[1]}', 30) + joint(*a, 18) + joint(*b, 14) + f'<ellipse cx="{hand[0]}" cy="{hand[1]}" rx="18" ry="22" fill="url(#skA_MQ)" stroke="{OUT}" stroke-width="4"/>'
    A = {'normal': (((-86, 150), (-104, 280), (-100, 400)), ((86, 150), (104, 280), (100, 400))),
         'saluda': (((-86, 150), (-104, 280), (-100, 400)), ((86, 150), (150, 70), (160, -30))),
         'manos': (((-86, 150), (-130, 260), (-150, 340)), ((86, 150), (130, 260), (150, 340))),
         'senala': (((-86, 150), (-104, 280), (-100, 400)), ((86, 150), (170, 170), (250, 150))),
         'cruzado': (((-86, 150), (-60, 286), (50, 300)), ((86, 150), (60, 298), (-50, 312))),
         'menton': (((-86, 150), (-104, 280), (-100, 400)), ((86, 150), (90, 260), (10, 120)))}
    def body(p):
        (l1, l2, l3), (r1, r2, r3) = A[p]
        L, R = arm(l1, l2, l3), arm(r1, r2, r3)
        return d + legs() + (torso() + R + L if p == 'cruzado' else L + torso() + R)
    return {'h': {e: head(e) for e in EXPS}, 'b': {p: body(p) for p in A}}

if __name__ == '__main__':
    G, MQ = guardia(), maniqui()
    if sys.argv[1:] == ['instalar']:
        f = os.path.join(here, '..', 'remotion', 'src', 'chars36.json'); dd = json.load(open(f)); dd['G'] = G; dd['MQ'] = MQ
        json.dump(dd, open(f, 'w'), ensure_ascii=False, separators=(',', ':')); print('instalados G y MQ')
    else:
        def full(P, e, p, x, sc=1.0, y=170):
            return f'<g transform="translate({x} {y}) scale({sc})"><g>{P["b"][p]}</g><g transform="translate(0 -40)">{P["h"][e]}</g></g>'
        sv = full(G, 'decidido', 'cruzado', 260, 0.85, 260) + full(MQ, 'normal', 'normal', 700, 0.85, 260)
        sv += ''.join(full(G, e, p, 1060 + i * 230, 0.42, 140) for i, (p, e) in enumerate([('senala', 'enojado'), ('saluda', 'sonrisa'), ('menton', 'pensando'), ('normal', 'sorprendido')]))
        sv += ''.join(f'<g transform="translate({1060 + i * 230} 690) scale(0.72)">{G["h"][e]}</g><text x="{1060 + i * 230}" y="800" text-anchor="middle" font-family="Arial Black, Arial" font-size="20" fill="#3A2E5A">{e}</text>' for i, e in enumerate(['riendo', 'triste', 'asustado', 'picaro']))
        sv += ''.join(full(MQ, 'normal', p, 1060 + i * 230, 0.42, 900) for i, p in enumerate(['saluda', 'senala', 'cruzado', 'manos']))
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1300" viewBox="0 0 1920 1300"><rect width="1920" height="1300" fill="#F3EAD8"/>'
               f'<text x="260" y="70" text-anchor="middle" font-family="Arial Black, Arial" font-size="48" fill="#24365E">DON RAMIRO</text>'
               f'<text x="700" y="70" text-anchor="middle" font-family="Arial Black, Arial" font-size="48" fill="#8A6A3A">MANOLO</text>'
               f'<text x="480" y="1080" text-anchor="middle" font-family="Arial, sans-serif" font-size="24" fill="#3A2E5A">Sin resolver · el guardia y el maniquí · diseño nuevo</text>{sv}</svg>')
        open(os.path.join(here, 'guardia_maniqui_preview.svg'), 'w').write(svg); print('preview listo')
