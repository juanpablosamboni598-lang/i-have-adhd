"""Rasgos v3 compartidos por Xeno y Sofía: ojos con iris degradado, párpado, pestañas, doble brillo; cejas y bocas
para 12 expresiones. Misma geometría base que v2 (ojos en x=±52/±50, y≈4) para que los personajes se reconozcan."""
OUT = '#1A1424'
EXPS3 = ['normal', 'sorprendido', 'sonrojado', 'riendo', 'llorando', 'enojado', 'pensando', 'preocupado',
         'asustado', 'decidido', 'triste', 'picaro', 'sonrisa']

def iris_defs(k, a, b, c):
    """Degradado del iris: a=centro claro abajo, b=medio, c=borde oscuro arriba."""
    return (f'<radialGradient id="ir{k}" cx="0.5" cy="0.72" r="0.75"><stop offset="0" stop-color="{a}"/>'
            f'<stop offset="0.55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient>')

def eye(x, k, s=1.0, look=0, up=0, lid=0.0, pup=1.0, fem=False, y0=4, tag=''):
    """Ojo grande: blanco, sombra del párpado, iris degradado, pupila, 2 brillos + destello, pestaña superior gruesa.
    lid 0..1 = cuánto baja el párpado superior (0 abierto, 0.5 medio cerrado). pup = escala de la pupila (asustado < 1)."""
    side = -1 if x < 0 else 1
    rx, ry = 28 * s, 34 * s
    top = y0 - ry + 2 * ry * lid
    cid = f'ce{k}{tag}{"m" if x < 0 else "p"}{int(s*100)}{int(lid*100)}'
    g = [f'<clipPath id="{cid}"><ellipse cx="{x}" cy="{y0}" rx="{rx}" ry="{ry}"/></clipPath>',
         f'<ellipse cx="{x}" cy="{y0}" rx="{rx}" ry="{ry}" fill="#fff" stroke="{OUT}" stroke-width="4"/>',
         f'<g clip-path="url(#{cid})">',
         f'<ellipse cx="{x+look}" cy="{y0+4+up}" rx="{19*s}" ry="{25*s}" fill="url(#ir{k})"/>',
         f'<ellipse cx="{x+look}" cy="{y0+4+up}" rx="{19*s}" ry="{25*s}" fill="none" stroke="{OUT}" stroke-width="2.5" opacity="0.6"/>',
         f'<ellipse cx="{x+look}" cy="{y0+4+up}" rx="{8.5*s*pup}" ry="{11.5*s*pup}" fill="#0A0812"/>',
         f'<path d="M{x+look-12*s} {y0+18+up} Q{x+look} {y0+26*s+up} {x+look+12*s} {y0+18+up}" stroke="#fff" stroke-width="2.5" fill="none" opacity="0.45"/>',
         f'<circle cx="{x+look-7*s}" cy="{y0-6+up}" r="{7.5*s}" fill="#fff"/><circle cx="{x+look+8*s}" cy="{y0+14+up}" r="{3.6*s}" fill="#fff"/>',
         f'<circle cx="{x+look+4*s}" cy="{y0-12+up}" r="{2.2*s}" fill="#fff" opacity="0.9"/>',
         # sombra del párpado sobre el blanco
         f'<path d="M{x-rx-4} {top-40} L{x+rx+4} {top-40} L{x+rx+4} {top+10*s} Q{x} {top+2} {x-rx-4} {top+10*s}Z" fill="#B8A8D8" opacity="0.45"/>']
    if lid > 0.05:
        g.append(f'<path d="M{x-rx-4} {top-60} L{x+rx+4} {top-60} L{x+rx+4} {top} Q{x} {top-10} {x-rx-4} {top}Z" fill="url(#skA)"/>')
    g.append('</g>')
    # pestaña superior (sigue al párpado)
    ly = top + 4
    g.append(f'<path d="M{x-rx-2} {ly+10*s} Q{x} {ly-14*s} {x+rx+3} {ly+8*s}" stroke="{OUT}" stroke-width="{9 if fem else 8}" fill="none" stroke-linecap="round"/>')
    g.append(f'<path d="M{x+side*(rx-2)} {ly+6*s} l{side*12} {-9}" stroke="{OUT}" stroke-width="5" stroke-linecap="round"/>')
    if fem:
        g.append(f'<path d="M{x+side*(rx-8)} {ly-2*s} l{side*11} {-12} M{x+side*(rx-16)} {ly-8*s} l{side*7} {-12}" stroke="{OUT}" stroke-width="4.5" stroke-linecap="round"/>')
    # línea inferior suave
    g.append(f'<path d="M{x-rx*0.7} {y0+ry*0.86} Q{x} {y0+ry*1.08} {x+rx*0.7} {y0+ry*0.86}" stroke="{OUT}" stroke-width="2.5" fill="none" opacity="0.35"/>')
    return ''.join(g)

def happy_eye(x, s=1.0, fem=False, y0=4):
    side = -1 if x < 0 else 1
    r = (f'<path d="M{x-26*s} {y0+8} Q{x} {y0-22} {x+26*s} {y0+8}" stroke="{OUT}" stroke-width="9" stroke-linecap="round" fill="none"/>'
         f'<path d="M{x-16*s} {y0+2} Q{x} {y0-10} {x+16*s} {y0+2}" stroke="#fff" stroke-width="3" fill="none" opacity="0.0"/>')
    if fem:
        r += f'<path d="M{x+side*24*s} {y0+2} l{side*10} -8" stroke="{OUT}" stroke-width="5" stroke-linecap="round"/>'
    return r

BROWS = {  # (alto, giro): alto <0 sube; giro >0 baja el lado interior (enojo), <0 lo sube (tristeza)
    'normal': (0, 0), 'sorprendido': (-18, -2), 'sonrojado': (2, -6), 'riendo': (-8, 0), 'llorando': (2, -14),
    'enojado': (8, 18), 'pensando': (-8, 0), 'preocupado': (0, -14), 'asustado': (-14, -12), 'decidido': (6, 12),
    'triste': (4, -16), 'picaro': (2, 8), 'sonrisa': (-4, 0)}

def brows(exp, color, w=10, xs=(-80, -26), y=-40):
    a, g = BROWS[exp]
    L = f'<path d="M{xs[0]} {y+a} Q{(xs[0]+xs[1])/2} {y-14+a} {xs[1]} {y-4+a+g}" stroke="{color}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
    ra, rg = (a - 16, -4) if exp in ('picaro', 'pensando') else (a, g)
    R = f'<path d="M{-xs[1]} {y-4+ra+rg} Q{-(xs[0]+xs[1])/2} {y-14+ra} {-xs[0]} {y+ra}" stroke="{color}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
    return L + R

def eyes(exp, k, xs=52, fem=False):
    o = []
    if exp in ('riendo', 'sonrisa') and exp == 'riendo':
        return ''.join(happy_eye(x, fem=fem) for x in (-xs, xs))
    for x in (-xs, xs):
        if exp == 'sorprendido': o.append(eye(x, k, tag=exp[:3], s=1.08, pup=0.55, fem=fem))
        elif exp == 'asustado': o.append(eye(x, k, tag=exp[:3], s=1.06, look=0, up=-2, pup=0.42, fem=fem))
        elif exp == 'enojado': o.append(eye(x, k, tag=exp[:3], s=0.92, lid=0.28, fem=fem))
        elif exp == 'decidido': o.append(eye(x, k, tag=exp[:3], s=0.96, lid=0.34, look=-4 if x < 0 else -4, fem=fem))
        elif exp == 'triste': o.append(eye(x, k, tag=exp[:3], s=1.0, lid=0.3, up=8, fem=fem))
        elif exp == 'picaro': o.append(eye(x, k, tag=exp[:3], s=0.96, lid=0.42 if x < 0 else 0.22, look=8, fem=fem))
        elif exp == 'pensando': o.append(eye(x, k, tag=exp[:3], s=0.96, look=9, up=-9, fem=fem))
        elif exp == 'sonrisa': o.append(eye(x, k, tag=exp[:3], s=1.0, lid=0.12, fem=fem))
        elif exp in ('sonrojado', 'llorando', 'preocupado'): o.append(eye(x, k, tag=exp[:3], s=1.05, up=3, fem=fem))
        else: o.append(eye(x, k, tag=exp[:3], s=1.0, fem=fem))
    if exp == 'enojado':  # párpado en ángulo
        o.append(f'<path d="M{-xs-30} -22 L{-xs+28} -6 M{xs+30} -22 L{xs-28} -6" stroke="{OUT}" stroke-width="8" stroke-linecap="round"/>')
    return ''.join(o)

def mouth(exp, s=1.0):
    k = s
    M = {
        'normal': f'<path d="M{-22*k} 74 Q0 {88} {22*k} 74" stroke="{OUT}" stroke-width="6" stroke-linecap="round" fill="none"/>',
        'sonrisa': f'<path d="M{-28*k} 70 Q0 {94} {28*k} 70" stroke="{OUT}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M{-30*k} 66 q-6 4 -4 10 M{30*k} 66 q6 4 4 10" stroke="{OUT}" stroke-width="4" stroke-linecap="round" fill="none"/>',
        'sorprendido': f'<path d="M{-18*k} 70 Q0 62 {18*k} 70 Q{24*k} 106 0 110 Q{-24*k} 106 {-18*k} 70Z" fill="#5A1A2A" stroke="{OUT}" stroke-width="5"/><ellipse cx="0" cy="98" rx="{11*k}" ry="7" fill="#FF7E93"/>',
        'asustado': f'<path d="M{-26*k} 84 q{6.5*k} -10 {13*k} 0 q{6.5*k} 10 {13*k} 0 q{6.5*k} -10 {13*k} 0 q{6.5*k} 10 {13*k} 0" stroke="{OUT}" stroke-width="5.5" stroke-linecap="round" fill="none"/>',
        'sonrojado': f'<path d="M{-16*k} 78 q{8*k} -8 {16*k} 0 q{8*k} 8 {16*k} 0" stroke="{OUT}" stroke-width="5" stroke-linecap="round" fill="none"/>',
        'riendo': f'<path d="M{-34*k} 64 Q0 70 {34*k} 64 Q{28*k} 110 0 112 Q{-28*k} 110 {-34*k} 64Z" fill="#5A1A2A" stroke="{OUT}" stroke-width="5"/><path d="M{-30*k} 66 Q0 72 {30*k} 66 L{28*k} 76 Q0 82 {-28*k} 76Z" fill="#fff"/><ellipse cx="0" cy="100" rx="{15*k}" ry="8" fill="#FF7E93"/>',
        'llorando': f'<path d="M{-28*k} 92 Q0 66 {28*k} 92 Q0 82 {-28*k} 92Z" fill="#5A1A2A" stroke="{OUT}" stroke-width="5"/>',
        'preocupado': f'<path d="M{-22*k} 86 Q{-8*k} 76 0 80 Q{10*k} 84 {22*k} 78" stroke="{OUT}" stroke-width="5.5" stroke-linecap="round" fill="none"/>',
        'enojado': f'<path d="M{-26*k} 86 Q0 70 {26*k} 86" stroke="{OUT}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M{-14*k} 80 h{28*k}" stroke="#fff" stroke-width="4" opacity="0.0"/>',
        'decidido': f'<path d="M{-24*k} 78 Q{2*k} 84 {24*k} 72" stroke="{OUT}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M{24*k} 72 l{6*k} -5" stroke="{OUT}" stroke-width="4" stroke-linecap="round"/>',
        'triste': f'<path d="M{-20*k} 86 Q0 74 {20*k} 86" stroke="{OUT}" stroke-width="5.5" stroke-linecap="round" fill="none"/>',
        'picaro': f'<path d="M{-20*k} 78 Q{6*k} 86 {28*k} 66" stroke="{OUT}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M{28*k} 66 q6 -2 6 -8" stroke="{OUT}" stroke-width="4" stroke-linecap="round" fill="none"/>',
        'pensando': f'<path d="M{-8*k} 80 Q{12*k} 74 {26*k} 78" stroke="{OUT}" stroke-width="6" stroke-linecap="round" fill="none"/>',
    }
    return M[exp]

def extras(exp, side=1):
    """Lágrimas, sudor y símbolos alrededor de la cabeza."""
    o = []
    if exp == 'llorando':
        for x in (-52, 52):
            o.append(f'<path d="M{x-6} 36 Q{x-16} 84 {x-8} 118 Q{x+6} 84 {x+4} 36Z" fill="#8FD8FF" stroke="{OUT}" stroke-width="3"/><path d="M{x-4} 50 q-4 20 -1 34" stroke="#fff" stroke-width="3" fill="none" opacity="0.8"/>')
    if exp == 'triste':
        o.append(f'<path d="M48 40 q-6 14 0 22 q6 -8 0 -22Z" fill="#8FD8FF" stroke="{OUT}" stroke-width="2.5"/>')
    if exp in ('sorprendido', 'asustado'):
        o.append(f'<path d="M98 -66 Q116 -38 104 -20 Q88 -20 90 -42Z" fill="#8FD8FF" stroke="{OUT}" stroke-width="3"/><path d="M98 -54 q2 10 -2 18" stroke="#fff" stroke-width="2.5" fill="none"/>')
    if exp == 'asustado':
        o.append(f'<path d="M-100 -60 Q-118 -34 -106 -18 Q-90 -18 -92 -40Z" fill="#8FD8FF" stroke="{OUT}" stroke-width="3"/>')
        o.append(''.join(f'<path d="M{-40+i*40} -150 v-30" stroke="{OUT}" stroke-width="6" stroke-linecap="round" opacity="0.7"/>' for i in range(3)))
    if exp == 'decidido':
        o.append(f'<path d="M140 -120 l22 -22 M150 -92 l30 -6 M132 -150 l6 -30" stroke="#FFD23F" stroke-width="8" stroke-linecap="round"/>')
    if exp == 'picaro':
        o.append(f'<path d="M140 -130 l8 -18 l8 18 l18 8 l-18 8 l-8 18 l-8 -18 l-18 -8Z" fill="#FFF6C8" stroke="{OUT}" stroke-width="3"/>')
    return ''.join(o)

def blush(exp, xs=66, fem=False):
    a = 0.95 if exp in ('sonrojado', 'sorprendido', 'llorando', 'riendo' if fem else '_') else 0.45
    o = []
    for x in (-xs, xs):
        o.append(f'<ellipse cx="{x}" cy="52" rx="24" ry="12" fill="#FF7E93" opacity="{a*0.55}"/><ellipse cx="{x}" cy="52" rx="15" ry="7" fill="#FF6A86" opacity="{a*0.6}"/>')
        if exp in ('sonrojado',):
            o.append(''.join(f'<path d="M{x-12+i*11} 46 l-5 11" stroke="#E04868" stroke-width="3" stroke-linecap="round"/>' for i in range(3)))
    return ''.join(o)

def hand(x, y, flip=False, point=None, r=22):
    """Mano con pulgar. point=(dx,dy) dibuja un índice que señala en esa dirección."""
    d = -1 if flip else 1
    s = (f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r+3}" fill="url(#skA)" stroke="{OUT}" stroke-width="5"/>'
         f'<ellipse cx="{x+d*r*0.8}" cy="{y-r*0.35}" rx="{r*0.38}" ry="{r*0.55}" transform="rotate({d*-30} {x+d*r*0.8} {y-r*0.35})" fill="url(#skA)" stroke="{OUT}" stroke-width="4"/>'
         f'<path d="M{x-r*0.5} {y+r*0.3} q{r*0.5} {r*0.3} {r} 0" stroke="#C8C0DC" stroke-width="3" fill="none"/>')
    if point:
        px, py = point
        s += f'<path d="M{x} {y} l{px} {py}" stroke="{OUT}" stroke-width="{r*0.75+8}" stroke-linecap="round"/><path d="M{x} {y} l{px} {py}" stroke="#F6F4FB" stroke-width="{r*0.75}" stroke-linecap="round"/>'
    return s
