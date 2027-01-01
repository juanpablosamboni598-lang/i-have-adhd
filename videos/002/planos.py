"""Planos de 002. Uso: planos.py <carpeta voces> <salida> <ancho> <muestras> <modo>
modo = hoja:N[:planos] (un cuadro por plano, al N% del plano) · tramo:i/n[:planos] (cuadros reales repartidos)."""
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/../../motor')
from rodaje import *; from canicas import *
VOZ, OUT, AN, MU, MODO = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; V = Voz(AQ + '/tiempos.json', VOZ); os.makedirs(OUT, exist_ok=True); R = Rodaje(V, AN, AN*16//9, MU); FPS = 30
DENTRO = dict(sol=2.6, csol='#FFE3BC', cielo='#BFE0F7', amb=.60, camb='#FFEBD2', fr=230, cfr='#FFE9D0'); NOCHE = dict(sol=.45, csol='#8FA8E8', cielo='#1C2A55', amb=.60, camb='#6572B8', fr=300, cfr='#FFD9A0', bo=260, cbo='#FFC46B'); TARDE = dict(sol=3.0, csol='#FFC98F', cielo='#F6BE92', camb='#F9DCC0', amb=.60); ORO = dict(sol=2.4, csol='#FFE0A0', cielo='#4A2A0C', camb='#FFE2AE', amb=.62, fr=300, cfr='#FFE9C0', bo=300, cbo='#FFC24A'); GRIS = dict(sol=1.6, csol='#EDE9F2', cielo='#A9B4CC', amb=.64, camb='#CDD3E2', cfr='#FFF1DE', fr=420)
PO.update(mejilla=dict(hombroD=(-88, 0, 0), codoD=(-22, 0, 0), hombroI=(0, 7, 0)), carga=dict(hombroI=(-50, 0, 16), codoI=(-44, 0, 26), hombroD=(-50, 0, -16), codoD=(-44, 0, -26)), oreja=dict(hombroD=(-70, -30, 0), codoD=(-112, 0, 20), hombroI=(0, 8, 0)), muestra=dict(hombroD=(-78, 8, 0), codoD=(-62, 0, 0), hombroI=(0, 8, 0)), muestraI=dict(hombroI=(-78, -8, 0), codoI=(-62, 0, 0), hombroD=(0, -8, 0)))
R.lug = dict(calle=calle(0), plaza=plaza(200), fachadas=fachadas(600), coleccion=coleccion(800), sala=sala(1000), recuerdo=recuerdo(1200)); R.rota = vacio('nada', (0, 0, 0)); R.hay_rota = False; R.A['xeno'] = xeno()
def vec(n, *a, alto=1., **k): R.A[n] = vecino(n, *a, **k); R.A[n].alto = alto
vec('nina', '#EDBE96', '#FFC928', '#3F5DA8', '#D9403A', '#3B2418', 'impermeable', '#FFC928', '#FFFFFF', dict(rubor='#F2836F', cejas='#3B2418'), 'melena', alto=.74)
vec('tila', '#B97A50', '#E8695A', '#F1E4C8', '#7A3F22', '#4A2416', 'chaleco', '#FFFFFF', '#FFF4E6', dict(rubor='#E8795E', cejas='#3A1C10'), 'afro')
vec('tono', '#D79C70', '#F0EADC', '#5A6273', '#2A1A14', '#4A2A1A', 'delantal', '#FFFFFF', '#C8402F', dict(bigote='#4A2A1A'), 'gorro')
vec('alcalde', '#F3C9A8', '#27406E', '#1D2F54', '#17141C', '#D8D3CC', 'saco', '#E8B93A', '#FFFFFF', dict(bigote='#D8D3CC', cejas='#BDB6AE'), 'lados')
vec('vera', '#8E5A3C', '#3AA3A0', '#E9E2D0', '#8A4B2A', '#1F1712', 'chaleco', '#FFFFFF', '#F7C93C', dict(cejas='#1F1712'), 'corto')
vec('leo', '#F5CFAE', '#5B8DEF', '#4A4F63', '#FFFFFF', '#E7B94C', 'peto', '#34406B', '#FFFFFF', dict(cejas='#A87B22'), 'corto')
vec('abuela', '#E9BF9C', '#2E8FA3', '#F4E3CF', '#7A3F22', '#F4F1EE', 'chal', '#F0745E', '#FFE9C9', dict(rubor='#F08A78', cejas='#CFC8C2', arrugas=True), 'panoleta', alto=.88)
GO = gorrito(R.A['nina']); CO = ['roja', 'verde', 'azul', 'morada', 'naranja', 'celeste']
R.uti = dict(caja=caja(), llaves=llaves(), taza=taza(), salero=salero(), retrato=retrato(), torta=torta(), lampara=lampara(), cama=cama(), pano=pano(), ramo=ramo(), manta=manta('#5FA9E0'), gran=esfera_vidrio(), pX=puerta('#2F5C9E', '#4A7CC4'), pA=puerta('#C0504D', '#DE7A6E'), mar=Canicas('mar', 460, CO), oros=Canicas('oros', 90, ['oro']), fondo=Canicas('fondo', 36, ['#A5600C']), sal=Canicas('sal', 60, ['#FFFFFF']), cul=frasco(['roja'], 1, 'CUMPLEAÑOS'), **{f'tar{i}': frasco(['verde'], 1, 'TAREAS', '#1E7A35') for i in range(5)}, **{f'or{i}': frasco(['oro'], 1, 'TESORO', '#A86A00') for i in range(6)}, **{c + str(i): canica(c) for c, n in (('roja', 1), ('verde', 1), ('azul', 1), ('morada', 1), ('oro', 3)) for i in range(n)})
C, U, L = R.camara, R.util, R.luces
def A(n, *a, cabz=1, tumba=0, **k):
    o = R.actua(n, *a, **k); o.J['cabeza'].scale = (cabz,)*3
    if tumba: o.J['raiz'].rotation_euler[0] = math.radians(-tumba)
    return o
def suelta(n, x, y, z, t, dx=0, dy=-.5, k=.15, piso=0.):
    """La canica brota de la cabeza, cae y rebota."""
    if t < 0: return
    q = min(t, 1.6); u = min(1, t*9); U(n, (x + dx*(q - q*q*.2), y + dy*(q - q*q*.2), piso + k + bota(max(.05, z - piso - k), max(0, t - .10))), (t*400, t*260, 0), k*u)
def P_(n, x, ang, z=.2): U(n, (x - .81, 3.36, z), (0, 0, ang))
def mar(L_): R.lu['mar'] = 1; R.uti['mar'].pon(L_, R.ox)
def oros(L_): R.lu['oros'] = 1; R.uti['oros'].pon(L_, R.ox)
SUELO = lambda n, x0, x1, y0, y1, r=.13: [(x0 + (x1-x0)*rn(i*1.7 + 5), y0 + (y1-y0)*rn(i*2.3 + 9), r, r) for i in range(n)]
P = []
def plano(l, w=0, des=0.): return lambda f: P.append((l, w, des, f)) or f
# d = duración del plano, t = segundos dentro del plano, T = segundo del video
@plano('a1')
def _(t, d, T):
    R.lugar('calle'); L(); A('vera', t, (.1, 0, 0), 4, 'oreja', 'cara', reb(t, .30, .55), cab=(0, 0, 8*(t < .3)), boca='seria' if t < .3 else 'o', ojos='punto' if t < .3 else 'aro', mira=(sin(t*3), -.6)); suelta('morada0', .62, -.2, 2.5, t + .10, .5, -.9, .2); A('leo', t, (-1.75, 2.6, 0), 14, 'pecho', boca='o', ojos='aro'); suelta('verde0', -2.2, 2.4, 2.5, t - .75, -.1, -.8, .2); A('xeno', t, (1.85, 2.4, 0), -18, 'senala' if t > .9 else 'jarras', boca='risa', ojos='feliz'); C(t/d, (.1, -10.4, 1.5), (.1, 0, 1.75), (.1, -8.6, 1.3), (.1, 0, 1.6))
@plano('a1', 6)
def _(t, d, T): R.lugar('calle'); L(); q = t + .22; U('azul0', (.1 - .25*t, -4.2 - .5*t, .34 + bota(2.6, q, 9)), (300*t, 200*t, 0), .34); A('vera', t, (.35, 0, 0), 0, 'encoge', boca='o', ojos='aro'); A('tila', t, (-1.5, 1.6, 0), 10, 'encoge', boca='o', ojos='aro'); mar(SUELO(26, -2.4, 2.6, -2.6, 2.6, .14)); C(t/d, (0, -8.0, .55), (0, -2, 1.05), (0, -7.4, .5), (0, -2, .95))
@plano('a2')
def _(t, d, T): R.lugar('calle'); L(); g = 26*sin(t*9); A('tono', t, (-3.2, 3.2, 0), 0, 'quieto', 'pecho', .5 + .5*sin(t*13), cab=(6, 0, g), boca='triste', ojos='aro', inc=20); U('llaves', (-3.2 + .45*sin(math.radians(-g*.3)), 2.50, 3.30), (0, 9*sin(t*9), 0), .95); C(t/d, (-2.9, -4.4, 2.4), (-3.2, 3, 2.25), (-3.0, -2.6, 2.5), (-3.2, 3, 2.5))
@plano('a2', 6)
def _(t, d, T): R.lugar('calle'); L(); A('tono', t, (-3.2, 3.2, 0), 0, 'encoge', cab=(0, 0, -10), boca='o', ojos='aro', mira=(.8, .8)); suelta('azul0', -2.52, 2.3, 2.6, t - .05, .30, -.55, .2, 1.18); U('llaves', (-3.2, 2.50, 3.30), (0, 6*sin(t*7), 0), .95); C(t/d, (-1.7, -1.6, 2.2), (-2.95, 2.6, 2.2), (-1.9, -1.1, 2.1), (-2.9, 2.6, 2.1))
@plano('a3')
def _(t, d, T): R.lugar('plaza'); L(); U('caja', (0, 0, 0)); A('alcalde', t, (0, 0, .6), 0, 'pecho', 'alto', reb(t, .5, .8), boca='risa', ojos='feliz', cab=(-5, 0, 0)); [A(n, t+i, (x, y, 0), 180 - x*6, 'alto' if (t*3+i) % 2 < 1 else 'quieto') for i, (n, x, y) in enumerate([('leo', -1.55, -2.0), ('vera', 1.6, -2.1), ('tila', -2.6, .4), ('tono', 2.6, .4)])]; C(t/d, (0, -11.6, 4.2), (0, 0, 2.2), (0, -10.2, 3.8), (0, 0, 2.4))
def alud(t):
    S = []
    for i in range(340):
        b = t - 1.1*rn(i*3.1); a = 2*pi*rn(i*1.3 + 2); v = 1.2 + 3.4*rn(i*2.9 + 7); r = .12 + .05*rn(i)
        if b > 0: q = min(b, 1.7); S.append((.2*cos(a) + v*cos(a)*q, .2*sin(a) + v*sin(a)*q*.9, r + bota(2.5 + .5*rn(i+3), b, 10, .38), r))
        else: S.append((0, 300, 0, .1))
    return S
@plano('a3', 7)
def _(t, d, T):
    R.lugar('plaza'); L(); U('caja', (0, 0, 0)); A('alcalde', t, (0, 0, .6), 0, 'alto', 'encoge', sua(t, .2, .5), boca='o', ojos='aro', cab=(0, 0, 12*sin(t*16))); mar(alud(t + .35))
    for i, (n, x, y) in enumerate([('leo', -.98, -1.7), ('vera', 1.0, -1.9), ('tila', -1.55, 1.3), ('tono', 1.55, 1.3)]): k = sua(t, .22 + .1*i, .6 + .1*i); A(n, t+i, (x, y, .55*sin(pi*k) + .22*k), 180*(y < 0) - x*8, 'alto', boca='grito', ojos='aro', tumba=(84 if y > 0 else -84)*k)
    C(t/d, (.4, -9.0, 6.6), (0, 0, 1.2), (.1, -8.0, 6.0), (0, -.2, 1.1), 45)
@plano('b1')
def _(t, d, T):
    R.lugar('calle'); L(); mar(SUELO(40, -2.6, 2.6, -3.2, 3.4, .15)); U('roja0', (.35, -4.6, .3), (40, 20, 30), .3)
    A('tila', t, (-2.2 + 1.5*t, -.4, 0), 78, anda=1.5, boca='sonrisa'); A('leo', t + .4, (1.9 - 1.3*t, 1.3, 0), -78, anda=1.4, boca='sonrisa'); C(t/d, (0, -7.6, .45), (0, 0, 1.25), (.25, -7.3, .4), (.1, 0, 1.2))
@plano('b1', 4)
def _(t, d, T): R.lugar('calle'); L(); k = sua(t, .75, 1.05); A('tila', t, (0, 0, 0), 6, 'muestra', 'encoge', k, cab=(4*(1-k), 0, -10*(1-k)), boca='seria' if t < .75 else 'lado' if False else 'seria', ojos='aro' if t < .75 else 'punto', mira=(.5*(1-k), .3)); q = max(0, t - .82); U('verde0', (.62 + .9*q, -1.12 + 3*q, 2.10 + 3.6*q - 6*q*q), (300*t, 0, 0), .19); C(t/d, (.35, -6.0, 2.3), (.2, 0, 2.1), (.3, -5.3, 2.3), (.2, 0, 2.15))
@plano('b2')
def _(t, d, T): R.lugar('calle'); L(); A('xeno', t, (0, 0, 0), 0, 'muestra', cab=(0, 0, -5), boca='sonrisa', ojos='grande', cejas='arriba', mira=(.5, .2)); U('morada0', (.55, -1.32, 2.28), (20*t*8, 60*t, 0), .27); C(sua(t, 0, d), (.4, -6.4, 2.35), (.15, 0, 2.3), (.35, -4.1, 2.4), (.2, 0, 2.4))
@plano('b2', 3)
def _(t, d, T): R.lugar('coleccion'); L(**DENTRO); A('xeno', t, (0, -.6, 0), 0, 'quieto', 'alto', reb(t, .1, .45), boca='risa', ojos='feliz', cejas='arriba'); C(sua(t, 0, d), (0, -6.6, 2.2), (0, 0, 2.2), (0, -11.0, 2.7), (0, 0, 2.35), 42)
@plano('b3')
def _(t, d, T): R.lugar('coleccion'); L(**DENTRO); U('cul', (0, .7, 1.09 + .1*(1 - reb(t, 0, .25))), (0, 0, 6*math.exp(-t*5)*sin(t*20)), 1.5); A('xeno', t, (1.25, 2.5, 0), -12, 'pecho', boca='sonrisa', ojos='feliz'); C(t/d, (-.35, -4.0, 2.1), (.12, .7, 1.95), (-.2, -3.4, 2.1), (.12, .7, 1.95))
@plano('b3', 4)
def _(t, d, T):
    R.lugar('coleccion'); L(**DENTRO)
    for i, (x, y, k) in enumerate([(0, .4, 1.3), (-1.15, .9, 1.25), (1.15, .9, 1.25)]): U(f'tar{i}', (x, y, 1.09 + 1.6*(1 - reb(t, .1*i, .1*i + .3, 1.1))), (0, 0, x*4), k)
    C(t/d, (.3, -4.8, 2.3), (0, .7, 1.8), (.2, -4.2, 2.3), (0, .7, 1.8))
@plano('b3', 8)
def _(t, d, T):
    R.lugar('coleccion'); L(**DENTRO); A('xeno', t, (0, -1.2, 0), 0, 'encoge', cab=(4, 0, 0), boca='ondas', ojos='medio', cejas='triste')
    for i, (x, y, k) in enumerate([(-1.45, -2.1, 1.5), (1.45, -2.1, 1.5), (-.5, -2.9, 1.15), (.65, -2.8, 1.2), (-1.5, -.6, 1.7)]): U(f'tar{i}', (x, y, 0), (0, 0, x*6), k)
    C(t/d, (.1, -9.4, 2.7), (0, -1, 1.75), (0, -8.4, 2.6), (0, -1, 1.8))
@plano('c1')
def _(t, d, T): R.lugar('fachadas'); L(); P_('pX', 0, 0); u = 1 - math.exp(-t*3.2); U('oro0', (1.9 - 1.85*u, .9, .24 + .05*abs(sin(t*14))*(1-u)), (0, -420*u, 0), .24); oros([(1.9 - 1.85*u + .55*cos(a + t), .9 + .1*sin(a), .3 + .5*abs(sin(a*2 + t*3)), .022) for a in [i*.7 for i in range(9)]]); C(sua(t, 0, d), (.4, -4.8, .5), (.05, 1.5, .95), (.2, -2.2, .42), (.05, 1.2, .55))
@plano('c1', 6)
def _(t, d, T): R.lugar('fachadas'); L(); P_('pX', 0, 78*sua(t, 0, .3)); k = sua(t, .3, .7); A('xeno', t, (0, 2.9 - .4*k, .23), 0, 'quieto', 'cara', reb(t, .5, .8), torso=(12*k, 0, 0), cab=(3*k, 0, 0), boca='o' if t < .8 else 'risa', ojos='grande', cejas='arriba', mira=(0, .9*k)); U('oro0', (.05, .8, .24), (0, 0, 60*t), .24); C(t/d, (.5, -5.6, 1.7), (.05, 2, 1.6), (.3, -4.6, 1.5), (.05, 2, 1.55))
@plano('c2')
def _(t, d, T): R.lugar('fachadas'); L(); P_('pX', 0, 78); [U(f'oro{i}', (x + 2.6*math.exp(-max(0, t + .25 - .14*i)*3.4), y, .23), (0, -400*(1 - math.exp(-max(0, t + .25 - .14*i)*3.4)), 0), .23) for i, (x, y) in enumerate([(-.6, .5), (.1, .1), (.75, .6)])]; A('xeno', t, (0, 2.3, .23), 0, 'encoge', torso=(18, 0, 0), cab=(8, 0, 0), boca='o', ojos='grande', cejas='arriba', mira=(0, .8)); C(t/d, (.3, -3.6, 7.0), (0, 1.3, .6), (.1, -3.0, 6.6), (0, 1.3, .7))
@plano('c2', 5)
def _(t, d, T): R.lugar('fachadas'); L(); P_('pX', 0, 78); oros([(x, y, .17 + bota(2.2 + rn(i), t + .55 - .5*rn(i+2)), .17) for i, (x, y, _, _) in enumerate(SUELO(26, -2.0, 2.0, -2.6, 1.5))]); A('xeno', t, (0, 2.3, .23 + .35*abs(sin(t*7))), 0, 'alto', boca='risa', ojos='feliz', cejas='arriba'); C(t/d, (0, -8.6, 1.0), (0, 1.5, 1.75), (0, -7.6, .9), (0, 1.5, 1.8))
@plano('c3')
def _(t, d, T): R.lugar('fachadas'); L(); P_('pX', 0, 78); A('nina', t, (0, .2, 0), 4, 'muestra', T=T, habla='c3', cab=(0, 0, -6), ojos='punto', boca='seria', inc=14, mira=(.3, -.2)); U('oro0', (.42, -.83, 1.68), (0, 0, 60*t), .2); oros(SUELO(16, -2.0, 2.0, -.4, 1.5, .15)); C(t/d, (.3, -4.6, 1.7), (.1, .2, 1.65), (.25, -4.1, 1.7), (.1, .2, 1.68))
@plano('c4')
def _(t, d, T):
    R.lugar('fachadas'); L(); P_('pX', 0, 78); A('xeno', t, (-.35, .2, 0), 14*(t < .9), 'jarras', 'alto', reb(t, .85, 1.15), T=T, habla='c4', boca='risa', ojos='normal' if t < .9 else 'feliz', cejas='bravo' if t < .5 else 'arriba', mira=(.8, .4)); A('nina', t, (1.0, -.95, 0), -14, 'quieto', boca='seria', ojos='punto', inc=16, mira=(-.6, -.4))
    q = max(0, t - .95); piso = SUELO(16, -2, 2, -.4, 1.5, .14); oros(piso + [((-.35 + (rn(i) - .5)*4.4*(.45 + q)) if i % 3 else (i/3 - 5.5)*(.34 + .25*q), (.8 + rn(i+4)*1.0) if i % 3 else -1.4, .13 + max(0, (1.2 + 1.3*rn(i+6) if i % 3 else .2) + (3.0 + 3.4*rn(i+8))*q*(1 if i % 3 else .45) - 6*q*q), .13*min(1, q*9 + .05)) for i in range(34)] if q else piso); C(t/d, (.2, -8.0, 1.9), (.25, .2, 1.95), (.2, -7.0, 1.9), (.2, .2, 2.05))
@plano('c5')
def _(t, d, T):
    R.lugar('coleccion'); L(**DENTRO); A('xeno', t, (0, 2.45, 0), 0, 'quieto', 'jarras', reb(t, .2, .5), boca='risa', ojos='feliz' if t < d*.6 else 'grande', cejas='arriba', cab=(-4, 0, 0)); b = [0, V.ini('c5', 3) - V.ini('c5'), V.ini('c5', 5) - V.ini('c5')]
    for i, (x, q) in enumerate(zip((-1.25, 0, 1.25), b)): k = sua(t, q - .16, q + .04); U(f'or{i}', (x*.69, .5, 1.09 + 3.5*(1-k)), (0, 0, x*5), .98*(1 + .06*math.exp(-max(0, t-q)*9)*sin((t-q)*40)*(t > q))) if t > q - .16 else None
    C(t/d, (.2, -7.8, 3.2), (0, 1, 2.05), (0, -6.6, 3.1), (0, 1, 2.1))
@plano('d1')
def _(t, d, T): R.lugar('sala'); L(**DENTRO); U('lampara', (3.0, 2.6, 0)); A('abuela', t, (-.25, -.9, 0), 4, 'muestra', cab=(4, 0, -12 + 5*sin(t*2.4)), boca='seria', ojos='punto', inc=22, mira=(.8, .1)); U('retrato', (.55, -1.98, 1.72), (0, 4*sin(t*2.4), -6), .92); U('taza', (-.6, .6, 1.10), k=.9); C(t/d, (-.2, -11.2, 2.7), (.1, 0, 1.95), (.1, -8.8, 2.4), (.1, 0, 1.9), 46)
@plano('d2')
def _(t, d, T):
    R.lugar('sala'); L(**DENTRO); A('abuela', t, (0, 2.45, 0), 0, 'muestra', cab=(10, 0, 0), boca='sonrisa', ojos='feliz'); U('taza', (.35, .35, 1.12), (0, 0, -20), 1.25); s = sin(t*22); U('salero', (.38, .42 + .04*s, 2.62 + .07*s), (0, 158, 8*s), 1.15)
    R.lu['sal'] = 1; R.uti['sal'].pon([(.35 + .16*(rn(i*3 + int(t*3 + rn(i))) - .5), .36 + .14*(rn(i*5 + int(t*3 + rn(i))) - .5), 1.62 + .72*(1 - (t*3 + rn(i)) % 1), .016) for i in range(44)], R.ox); C(t/d, (-.5, -4.6, 2.7), (.25, .4, 1.95), (-.35, -3.9, 2.6), (.25, .4, 1.95))
@plano('d3')
def _(t, d, T): R.lugar('sala'); L(**NOCHE); A('abuela', t, (1.5, 1.0, 0), 42, 'mejilla', cab=(0, 0, 0), torso=(5, 0, 0), boca='sonrisa', ojos='cerrado' if t > .7 else 'feliz'); U('lampara', (2.75, .85, 0)); q = max(0, t - .35); suelta('oro0', 1.05, .5, 2.2, t - .35, -.75, -1.1, .16); C(t/d, (1.6, -8.6, 1.9), (1.9, 0, 1.75), (1.5, -8.0, 1.6), (1.7, 0, 1.55))
@plano('d4')
def _(t, d, T): R.lugar('sala'); L(**NOCHE); A('xeno', t, (-1.6, -.4, 0), 14, 'pecho', torso=(6 + 4*sin(t*16), 0, 0), cab=(-5, 0, 0), boca='risa', ojos='feliz', cejas='arriba'); x = .7 - 1.5*sua(t, 0, 1.0); U('oro0', (x, -1.8, .2), (0, -400*t, 0), .2); C(t/d, (-1.1, -7.2, 1.9), (-1.2, -.4, 1.65), (-1.1, -6.5, 1.8), (-1.2, -.4, 1.6))
@plano('e1')
def _(t, d, T): R.lugar('fachadas'); L(**TARDE); P_('pA', 14, 0); A('xeno', t, (14.0, -.6 + 1.5*sua(t, 0, 1.1), .0), 180, 'quieto', anda=1.6 if t < 1.1 else 0); U('ramo', (15.02, -1.15 + 1.5*sua(t, 0, 1.1), .62), (18, 0, 0), 1.0); C(t/d, (14.5, -9.6, 2.6), (14, 1, 2.2), (14.3, -8.2, 2.4), (14, 1, 2.1))
@plano('e1', 5)
def _(t, d, T): R.lugar('fachadas'); L(**TARDE); P_('pA', 14, 72 + 12*sua(t, 0, .4)); A('abuela', t, (14.05, 3.2 - .6*sua(t, .1, .7), .24), 0, 'quieto', 'pecho', sua(t, .5, .9), boca='sonrisa', ojos='punto'); A('xeno', t, (13.0, .35, 0), 200, 'quieto', 'saluda', reb(t, .3, .6)); U('ramo', (13.98, -.25, .62), (18, 0, 0), .9); C(t/d, (14.9, -4.6, 2.5), (14.0, 2, 1.95), (14.7, -3.9, 2.4), (14.0, 2, 2.0))
@plano('e2')
def _(t, d, T): R.lugar('fachadas'); L(**TARDE); P_('pA', 14, 82); A('abuela', t, (14.0, 2.6, .24), 0, 'pecho', T=T, habla='e2', cab=(0, 0, 7), boca='sonrisa', ojos='punto', inc=12); C(t/d, (14.25, -2.0, 2.35), (14.0, 2.6, 2.3), (14.2, -1.4, 2.35), (14.0, 2.6, 2.33))
@plano('e2', 3)
def _(t, d, T): R.lugar('fachadas'); L(**TARDE); k = sua(t, .35, .9); A('xeno', t, (14, -1.0, 0), 0, 'carga', cab=(6*k, 0, 0), boca='risa' if t < .35 else 'sonrisa' if t < .7 else 'seria', ojos='feliz' if t < .35 else 'normal', cejas='arriba' if t < .7 else 'triste', vivo=1 - .8*k); U('ramo', (14.0, -1.85, 1.25 - .15*k), (10, 0, 0), 1.); C(t/d, (14.2, -6.0, 2.3), (14, -1, 2.25), (14.1, -4.8, 2.4), (14, -1, 2.4))
@plano('e3')
def _(t, d, T): R.lugar('fachadas'); L(**TARDE); P_('pA', 14, 82); A('abuela', t, (14.0, 2.6, .24), 0, 'pecho', cab=(0, 0, 7), boca='sonrisa', ojos='punto', inc=12, vivo=.4); q = t*.62; U('oro0', (14.5 - .06*q, 1.95 - .5*q, 2.55 - 2.3*q*q + .25*q), (0, 90*t, 60*t), .17*min(1, t*7)); C(t/d, (14.5, -1.7, 2.2), (14.2, 2.6, 2.2), (14.5, -1.5, 1.6), (14.25, 2.6, 1.42))
@plano('e4')
def _(t, d, T): R.lugar('fachadas'); L(**{**TARDE, 'sol': 2.2}); q = t + .30; U('ramo', (14.95, -.9, .3), (78, 0, 40), 1.); U('oro0', (13.8, -3.0 - .25*min(t, 1), .3 + bota(1.0, q)), (-160*min(t, 1.2), 0, 20), .3); A('xeno', t, (13.95, .2, 0), 0, 'tieso', cab=(16, 0, 0), boca='seria', cejas='triste', mira=(0, 1), vivo=.2); C(sua(t, 0, d), (13.9, -6.4, .5), (13.85, -2, .95), (13.85, -5.4, .42), (13.85, -2, .75))
REGUERO = []
for x, y, _, _ in SUELO(90, -1.5, 1.5, -3.4, 7): # carril libre para los pies y sin canicas encimadas
    x = (1 if x > 0 else -1)*(.62 + abs(x)*(.30 + .07*abs(y)))
    if len(REGUERO) < 34 and all(math.hypot(x - a, y - b) > .34 for a, b, _, _ in REGUERO): REGUERO.append((x, y, .15, .15))
@plano('f1')
def _(t, d, T): R.lugar('calle'); L(**TARDE); u = t/d; oros(REGUERO); A('xeno', t, (.3*sin(t*6), 5.4 - 7.4*u, 0), 0, 'alto' if False else 'quieto', anda=3.0, torso=(16, 0, 0), cab=(-10, 0, 0), boca='grito', ojos='chico', cejas='arriba'); A('tila', t, (-2.2, 1.8, 0), 50, 'cara', boca='o', ojos='aro'); C(u, (.1, -8.6, 1.3), (0, 0, 1.9), (0, -8.2, 1.2), (0, -1, 1.85))
@plano('f2')
def _(t, d, T): R.lugar('coleccion'); L(**{**NOCHE, 'fr': 480, 'cfr': '#FFC85A'}); [U(f'or{i}', (x, .55, 1.09), (0, 0, x*5), 1.0) for i, x in enumerate((-1.05, 0, 1.05))]; A('xeno', t, (0, 2.1, 0), 0, 'carga', torso=(5, 0, 0), cab=(-6, 0, 0), boca='o', ojos='grande', cejas='triste', mira=(0, .8), vivo=.5); C(sua(t, 0, d), (0, -5.6, 3.1), (0, 1, 1.85), (0, -3.8, 3.2), (0, 1, 1.82))
def esfera(t, z=1.72): R.lugar('recuerdo'); L(**ORO); U('gran', (0, 0, z)); oros([(2.6*rn(i)*cos(i*2.4 + t*.2), 1.2 + .8*rn(i+5), .5 + 3.2*((rn(i+9) + t*.06) % 1), .03) for i in range(28)]); R.lu['fondo'] = 1; R.uti['fondo'].pon([(-12.5 + 5*(i % 6) + 2.4*(i // 6 % 2), 11 + 3*rn(i), -9 + 4.3*(i // 6), 2.45) for i in range(36)], R.ox)
@plano('f2', 2, .4)
def _(t, d, T): esfera(t); A('xeno', t, (0, 0, .05), 0, 'saluda', boca='risa', ojos='feliz', esc=.62, cabz=1.3); C(sua(t, 0, d), (.4, -26, 2.2), (0, 0, 1.7), (.1, -11.5, 1.9), (0, 0, 1.7))
@plano('f3')
def _(t, d, T): esfera(t); A('abuela', t, (1.35, .1, .05), -72, 'ofrece', torso=(26, 0, 0), cab=(-14, 0, 0), boca='risa', ojos='feliz'); u = min(1, t/d); A('xeno', t, (-1.35 + 1.1*u, -.1, .05), 48, 'ofrece', anda=1.3, torso=(0, 9*sin(t*7), 0), boca='risa', ojos='grande', cejas='arriba', esc=.46, cabz=1.45); C(t/d, (.5, -13.2, 2.3), (0, 0, 1.5), (.1, -11.8, 2.1), (0, 0, 1.7))
@plano('f3', 4)
def _(t, d, T): esfera(t); U('cama', (0, -.3, .05), k=1.15); A('xeno', t, (.42, -.35, 1.06), 90, 'tieso', tumba=76, cab=(0, 0, -68), boca='ondas', ojos='medio', cejas='triste', esc=.70, cabz=1.25, vivo=.2); U('manta', (.66, -.32, 1.24), (0, 0, 90), .88); A('abuela', t, (.25, 1.15, .05), -22, 'quieto', 'mejilla', .9, torso=(12, 0, 0), cab=(8, 0, 0), boca='seria', ojos='punto', inc=20, mira=(0, .8)); U('pano', (-.80, -.50, 1.80 + .015*sin(t*4)), (30, 0, 0), 1.2); C(t/d, (-.6, -12.8, 3.2), (0, 0, 1.6), (-.3, -11.6, 3.1), (0, 0, 1.6))
@plano('f3', 7)
def _(t, d, T): esfera(t); s = 5*sin(t*1.8); A('abuela', t, (0, .2, .05), s*.6, 'carga', torso=(4, s*.6, 0), cab=(14, 0, 10), boca='sonrisa', ojos='cerrado'); A('xeno', t, (.66 + .02*s, -.66, 1.18 + .02*sin(t*1.8)), 90 + s*.6, 'tieso', tumba=76, cab=(0, 0, -72), boca='sonrisa', ojos='cerrado', esc=.54, cabz=1.35, vivo=.1); C(t/d, (.1, -11.0, 2.3), (0, 0, 1.65), (0, -9.0, 2.2), (0, 0, 1.75))
@plano('f4')
def _(t, d, T): R.lugar('coleccion'); L(**{**NOCHE, 'fr': 480, 'cfr': '#FFC85A'}); A('xeno', t, (0, -.4, 0), 0, 'carga', cab=(10, 0, 0), boca='triste', cejas='triste', ojos='normal', extra='lagrima', mira=(0, .9), vivo=.5); U('or0', (0, -1.22, .98), k=.95); C(t/d, (.3, -6.4, 2.4), (0, -.4, 1.72), (.2, -5.6, 2.4), (0, -.4, 1.74))
@plano('f4', 4)
def _(t, d, T):
    R.lugar('coleccion'); L(**{**NOCHE, 'fr': 420, 'cfr': '#FFC85A'}); A('xeno', t, (0, -1.0, 0), 180, 'tieso', cab=(4, 0, 0), vivo=.5); [U(f'or{i}', (x, y, 1.09), (0, 0, x*5), k) for i, (x, y, k) in enumerate([(-1.55, .7, 1.2), (-.5, 1.1, 1.3), (.62, 1.1, 1.3), (1.65, .7, 1.2), (0, .1, .9)])]; oros([(3*(rn(i) - .5)*2, -.5 + 3*rn(i+3), .4 + 5*((rn(i+7) + t*.05) % 1), .035) for i in range(50)]); C(sua(t, 0, d), (0, -6.4, 2.3), (0, 0, 2.1), (0, -12.4, 3.2), (0, 0, 2.6), 42)
@plano('g1')
def _(t, d, T): R.lugar('fachadas'); L(**TARDE); P_('pA', 14, 82); A('abuela', t, (14.45, 2.65, .24), 0, 'quieto', 'pecho', reb(t, .4, .7), boca='o', ojos='aro'); s = 2*sin(t*7); A('xeno', t, (13.0, -.9 + .7*sua(t, 0, .9), 0), 158, 'carga', anda=1.5 if t < .9 else 0, torso=(-6, 0, 0)); [U(f'or{i}', (13.45 + .02*s*i, -.05 + .7*sua(t, 0, .9), 1.42 + .92*i), (0, s*.5*i, 0), .82) for i in range(3)]; C(t/d, (14.9, -9.6, 2.6), (13.9, 1, 2.05), (14.7, -8.6, 2.5), (13.9, 1, 2.1))
def mesa(t, n=14): U('lampara', (3.0, 2.6, 0)); U('or0', (-1.22, .75, 1.09), k=.85); U('or1', (1.22, .75, 1.09), k=.85); oros([(-.75 + .25*(i % 7), .15 + .27*(i // 7), 1.18, .1) for i in range(n)])
@plano('g1', 5)
def _(t, d, T): R.lugar('sala'); L(**{**NOCHE, 'amb': .7}); mesa(t); A('xeno', t, (-.72, 2.3, 0), 16, 'muestraI', 'jarras', .25 + .25*sin(t*5), boca='risa' if int(t*7) % 2 else 'e', ojos='feliz', cejas='arriba'); A('abuela', t, (.85, 2.3, 0), -14, 'cara', boca='risa', ojos='feliz' if t > .8 else 'punto', mira=(-.6, 0)); C(t/d, (.3, -8.4, 3.5), (0, 1.6, 1.85), (.1, -7.6, 3.3), (0, 1.6, 1.9))
@plano('g2')
def _(t, d, T): R.lugar('sala'); k = sua(t, .7, d*.95); L(**{**NOCHE, 'fr': 300 + 420*k, 'cfr': '#FFD27A', 'amb': .6 + .14*k}); A('abuela', t, (0, -.4, 0), -8 + 8*k, 'cara', 'pecho', sua(t, .2, .7), cab=(8*(1-k), 0, 7*(1-k)), boca='seria' if t < d*.72 else 'sonrisa', ojos='punto' if t < d*.55 else 'aro' if t < d*.8 else 'punto', inc=16, mira=(-.7*(1-k), 0)); C(sua(t, 0, d), (.2, -5.6, 2.1), (0, -.4, 2.0), (.05, -3.9, 2.15), (0, -.4, 2.12))
@plano('g3')
def _(t, d, T): R.lugar('sala'); L(**{**NOCHE, 'fr': 980, 'cfr': '#FFDCA0', 'amb': .95, 'camb': '#A89AB8'}); U('lampara', (3.0, 2.6, 0)); A('abuela', t, (-.78, -.6, 0), 60, 'quieto', 'mejilla', sua(t, 0, .45), T=T, habla='g3', boca='sonrisa', ojos='feliz', cab=(-6, 0, 0)); A('xeno', t, (.74, -.2, 0), -30, 'tieso', cab=(8, 0, -8*sua(t, .3, .7)), boca='triste' if t < d*.6 else 'sonrisa', ojos='normal' if t < d*.6 else 'cerrado', cejas='triste', extra='lagrima', mira=(-.6, .2), vivo=.5); C(t/d, (0, -9.0, 2.2), (0, -.4, 2.0), (0, -8.0, 2.2), (0, -.4, 2.05))
@plano('g4')
def _(t, d, T): R.lugar('sala'); L(**{**DENTRO, 'sol': 1.7}); U('lampara', (3.0, 2.6, 0)); A('abuela', t, (.25, .0, 0), 150, 'quieto', 'pecho', .35 + .3*sin(t*5), torso=(3, 0, 5*sin(t*3)), cab=(4, 5*sin(t*3), 0)); [suelta(f'oro{i}', .3 + .3*i, -.55, 2.3, t - .05 - .40*i, .35 - .4*i, -1.1, .2) for i in range(3)]; C(t/d, (0, -6.6, .6), (.1, 0, 1.3), (0, -6.9, .5), (.1, 0, 1.15))
@plano('g5')
def _(t, d, T): R.lugar('sala'); L(**{**TARDE, 'sol': 2.4}); U('lampara', (3.0, 2.6, 0)); U('or0', (-.95, .3, 1.09), k=.7); oros([(.5 + .24*i, .3, 1.18, .1) for i in range(4)]); A('xeno', t, (-.78, 2.3, 0), 20, 'muestra', boca='e' if int(t*8) % 2 else 'sonrisa', ojos='normal', mira=(.6, .2), cejas='arriba'); U('oro0', (.10, 1.25, 2.12), (0, 0, 70*t), .2); A('abuela', t, (1.0, 2.3, 0), -22, 'pecho', cab=(0, 0, 10), boca='sonrisa', ojos='punto', mira=(-.7, 0)); C(t/d, (0, -6.4, 2.75), (-.05, 1.6, 2.0), (0, -7.6, 2.9), (.05, 1.6, 2.0))
@plano('h1')
def _(t, d, T): R.lugar('fachadas'); L(); P_('pX', 0, 0); A('xeno', t, (0, -.4, 0), 0, 'quieto', 'muestraI', reb(t, d*.42 + .72, d*.42 + 1.04), T=T, habla='h1', boca='sonrisa', ojos='normal', cejas='arriba', mira=(0, 0) if t < d*.55 else (-.7, .5)); q = t - d*.42; u = min(1, max(0, q - .765)/.30); suelta('roja0', -.5, -.75, 2.65, q, -.3, -.9, .22) if q < .765 else U('roja0', (-.694 + .274*u, -1.333 - .387*u, .22 + 2.0*(1 - (1-u)**2)), (0, 0, 90*t), .22); C(t/d, (.3, -7.4, 1.9), (0, -.4, 1.75), (.25, -6.6, 1.9), (0, -.4, 1.8))
@plano('h2')
def _(t, d, T): R.lugar('fachadas'); L(); P_('pX', 0, 78); k = sua(t, .7, 1.0); A('xeno', t, (-.45, -.6, 0), 0, 'muestraI', cab=(0, 0, 9*k), T=T, habla='h2', boca='lado', ojos='normal' if t < .8 else 'medio', cejas='duda', mira=(-.6*(1-k), .3*(1-k))); U('roja0', (-.85, -1.92, 2.22), (0, 0, 90*t), .22); GO.hide_render = False; A('nina', t, (1.72, 1.5, 0), -6, 'carga', boca='seria', ojos='punto', inc=-20, vivo=.3); U('torta', (1.68, .66, .74), k=.72); C(t/d, (-.1, -10.6, 2.2), (.32, 0, 1.85), (-.1, -9.8, 2.2), (.32, 0, 1.87))
@plano('h2', 99)
def _(t, d, T): R.lugar('fachadas'); L(); P_('pX', 0, 78); GO.hide_render = False; A('nina', t, (.74, -.55, 0), -4, 'carga', cab=(4, 0, 0), boca='seria' if t < .5 else 'triste', ojos='bravo', inc=-26, vivo=.3); U('torta', (.70, -1.38, .72), k=.80); q = t < .55; A('xeno', t, (-.55, .1, 0), 10*sua(t, .4, .6), 'muestraI', cab=(0, 0, 16*sua(t, .4, .6)), boca='lado' if q else 'grito', ojos='medio' if q else 'chico', cejas='duda' if q else 'arriba', mira=(.9, .4)); U('roja0', (-.90, -1.22, 2.22), k=.22); C(sua(t, 0, .4), (.10, -8.6, 1.95), (.04, -.4, 1.72), (.07, -7.7, 1.95), (.04, -.4, 1.75))
# tiempos de cada plano
TT = [(V.fin('h2') + .15 if w == 99 else V.ini(l, w) + des) for l, w, des, f in P]; TT[0] = 0; FIN = V.T['dur']; B = [round(x*FPS) for x in TT] + [round(FIN*FPS)]
if os.environ.get('LISTA'): print(len(P), 'planos', FIN, [(i, P[i][0], P[i][1], round((B[i+1]-B[i])/FPS, 2)) for i in range(len(P))])
def cuadro(i, n): t = (n - B[i])/FPS; d = (B[i+1] - B[i])/FPS; R.empieza(); GO.hide_render = True; P[i][3](t, d, n/FPS); R.cierra()
R.aligera()
if MODO.startswith('hoja'):
    _, pc, *cu = MODO.split(':'); cu = [int(x) for x in cu[0].split(',')] if cu else range(len(P))
    for i in cu: n = B[i] + int((B[i+1]-B[i])*int(pc)/100); cuadro(i, n); foto(f'{OUT}/p{i:02d}_{pc}.jpg'); print('.', end='', flush=True)
elif MODO.startswith('tramo'):
    _, q, *cu = MODO.split(':'); a, b = map(int, q.split('/')); cu = [int(x) for x in cu[0].split(',')] if cu else range(len(P)); lista = [n for i in cu for n in range(B[i], B[i+1])]; tot = len(lista)
    for n in lista[tot*a//b:tot*(a+1)//b]:
        r = f'{OUT}/f{n:05d}.jpg'
        if os.path.exists(r) and os.path.getsize(r) > 5000: continue
        cuadro(max(k for k in range(len(P)) if B[k] <= n), n); foto(r)
    print('tramo', a, 'listo', flush=True)
