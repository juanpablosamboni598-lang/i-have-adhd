"""Planos de 003. Uso: planos.py <carpeta voces> <salida> <ancho> <muestras> <modo>
modo = hoja:N[:planos] (un cuadro por plano, al N% del plano) · tramo:i/n[:planos] (cuadros reales repartidos)."""
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/../../motor')
from rodaje import *; from dobles import *
VOZ, OUT, AN, MU, MODO = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; V = Voz(AQ + '/tiempos.json', VOZ); os.makedirs(OUT, exist_ok=True); R = Rodaje(V, AN, AN*16//9, MU); FPS = 30
CASA = dict(sol=2.3, csol='#FFDDB0', cielo='#1C2A55', amb=.56, camb='#F2D9C0', fr=230, cfr='#FFE3BE'); NOCHE = dict(sol=.75, csol='#9DB2F0', cielo='#1E2D5C', amb=.78, camb='#7785CC', fr=430, cfr='#FFDDAE', bo=420, cbo='#FFC46B'); TARDE = dict(sol=3.0, csol='#FFC98F', cielo='#F6BE92', camb='#F9DCC0', amb=.60); MEMO = dict(sol=3.2, csol='#FFE9C8', cielo='#BFD3EA', amb=.70, camb='#E6DFF2')
PO.update(da=dict(hombroD=(-82, 0, 0), codoD=(-10, 0, 0), hombroI=(0, 5, 0)), daI=dict(hombroI=(-82, 0, 0), codoI=(-10, 0, 0), hombroD=(0, -5, 0)), toca=dict(hombroD=(-78, 0, 0), codoD=(-50, 0, 0), hombroI=(0, 5, 0)), come=dict(hombroD=(-50, 6, 0), codoD=(-84, 0, 26), hombroI=(0, 6, 0)), risita=dict(hombroD=(-66, 0, 0), codoD=(-92, 0, -45), hombroI=(0, 8, 0)),
  sienta=dict(piernaI=(-86, 0, -6), piernaD=(-86, 0, 6), hombroI=(-10, 14, 0), hombroD=(-10, -14, 0)), banca=dict(piernaI=(-86, 0, 0), piernaD=(-86, 0, 0), rodillaI=(84, 0, 0), rodillaD=(84, 0, 0), hombroI=(-50, 4, 0), codoI=(-70, 0, 14), hombroD=(-50, -4, 0), codoD=(-70, 0, -14)), bancaI=dict(piernaI=(-86, 0, 0), piernaD=(-86, 0, 0), rodillaI=(84, 0, 0), rodillaD=(84, 0, 0), hombroI=(-42, -4, 0), codoI=(-84, 0, -30), hombroD=(-16, -3, 0)), bancaD=dict(piernaI=(-86, 0, 0), piernaD=(-86, 0, 0), rodillaI=(84, 0, 0), rodillaD=(84, 0, 0), hombroD=(-42, 4, 0), codoD=(-84, 0, 30), hombroI=(-16, 3, 0)))
R.lug = dict(calle=calle(0), plaza=plaza(200), fachadas=fachadas(600), cuarto=cuarto(400, '#22336B')); R.rota = vacio('nada', (0, 0, 0)); R.hay_rota = False
R.A = dict(xeno=xeno(), curita=xeno_curita(), quemado=xeno_quemado(), patito=xeno_pato(), encamado=xeno_cama(), viejo=xeno_viejo(), nico=nico(), nicov=nico_viejo())
[rodillas(R.A[n], c) for n, c in (('xeno', '#2A3E8C'), ('viejo', '#5B6690'), ('nico', '#3F6FB5'), ('nicov', '#3F6FB5'))]
SI = PO['sienta']; CO = dict(hombroD=(-46, 0, 0), codoD=(-80, 0, -50)); PO['come'] = {**CO, 'hombroI': (0, 6, 0)}
PO['sientacome'] = {**SI, **CO}; PO['sientarecibe'] = {**SI, 'hombroD': (-52, 0, 0), 'codoD': (-26, 0, 0)}; PO['sientada'] = {**SI, **CO, 'hombroI': (-52, 0, 0), 'codoI': (-26, 0, 0)}
PO['bancaI'].update(hombroI=(-40, 0, 0), codoI=(-80, 0, 50), hombroD=(-22, 0, 0), codoD=(-40, 0, -20)); PO['bancaD'].update(hombroD=(-40, 0, 0), codoD=(-80, 0, -50), hombroI=(-22, 0, 0), codoI=(-40, 0, 20))
def mano_(n, l='D', b=.84): bpy.context.view_layer.update(); v = R.A[n].J['codo'+l].matrix_world @ Vector((0, -.06, -b)); return (v.x - R.ox, v.y, v.z)
def vec(n, *a, alto=1., **k): R.A[n] = vecino(n, *a, **k); R.A[n].alto = alto
vec('tila', '#B97A50', '#E8695A', '#F1E4C8', '#7A3F22', '#4A2416', 'chaleco', '#FFFFFF', '#FFF4E6', dict(rubor='#E8795E', cejas='#3A1C10'), 'afro')
vec('tono', '#D79C70', '#F0EADC', '#5A6273', '#2A1A14', '#4A2A1A', 'delantal', '#FFFFFF', '#C8402F', dict(bigote='#4A2A1A'), 'gorro')
vec('alcalde', '#F3C9A8', '#27406E', '#1D2F54', '#17141C', '#D8D3CC', 'saco', '#E8B93A', '#FFFFFF', dict(bigote='#D8D3CC', cejas='#BDB6AE'), 'lados')
def cama_alta(): return grupo([bloque('b', (0, 0, 1.0), (3.1, 1.5, .26), mat('#8A5A34', .7, .1), .05), bloque('c', (0, 0, 1.24), (3.0, 1.44, .26), mat('#FFFFFF', .9, .05), .08), bloque('m', (.35, 0, 1.36), (2.3, 1.54, .14), mat('#F2917F', .95, .15), .05), bloque('a', (-1.1, 0, 1.44), (.6, 1.0, .22), mat('#CFE4FF', .9, .05), .08)] + [bloque('p', (x, y, .45), (.16, .16, .9), mat('#6E4526', .7, .1), .03) for x in (-1.42, 1.42) for y in (-.62, .62)])
R.uti = dict(pX=puerta('#2F5C9E', '#4A7CC4'), pan=pan(), mi=medio_pan(1), md=medio_pan(-1), mi2=medio_pan(1), md2=medio_pan(-1), can0=canasto(), can1=canasto(), can2=canasto(), torta=torta(), pato=pato_p()[0], camalta=cama_alta(), luzf=farolito(), bancaA=grupo([bloque('t', (0, yy, z), (3.5, .24 if z < .6 else .09, .10 if z < .6 else .22), mat('#A9683A', .7, .1), .02) for z, yy in ((.55, 0), (.55, -.28), (.95, .28), (1.2, .30))] + [bloque('p', (q*1.5, -.05, .28), (.12, .62, .56), mat('#3B4A63', .6, .2), .02) for q in (-1, 1)]), humo=Canicas('humo', 30, ['#B9B4C0']), fru=Canicas('fru', 46, ['#FF9A2E', '#E5484D', '#6CCB62']), mig=Canicas('mig', 40, ['#F3CE8C']), polvo=Canicas('polvo', 24, ['#EFE3D2']))
R.uti['humo'].o.data.materials[0] = mat('#8B8792', .98, .1)
C, U, L = R.camara, R.util, R.luces
def A(n, *a, cabz=1, tumba=None, **k):
    o = R.actua(n, *a, **k); o.J['cabeza'].scale = (cabz,)*3
    if tumba is not None: o.J['raiz'].rotation_euler[0] = math.radians(tumba)
    return o
def muchas(n, L_): R.lu[n] = 1; R.uti[n].pon(L_, R.ox)
def P_(ang=0, z=.2): U('pX', (-.81, 3.36, z), (0, 0, ang))
def golpe(t, N=3, paso=.16, t0=.05): # cuánto avanza el puño
    return max([math.exp(-((t - t0 - paso*i)/.045)**2) for i in range(N)])
def humo(x, y, z, t, n=10, r=.13): # bolitas que suben y se encogen
    muchas('humo', [(x + .20*sin(i*2.1 + b*5), y + .1*cos(i*1.7), z + 1.1*b, r*(.5 + .9*b)*(1 - b)**.5 + .004) for i in range(n) for b in [(t*.75 + i/n) % 1]])
def migas(x, y, z, t, n=18): muchas('mig', [(x + (rn(i) - .5)*.9, y + (rn(i+5) - .5)*.5, z, .022 + .016*rn(i+2)) for i in range(n)])
def polvo(x, y, t, k=1.): muchas('polvo', [(x + cos(i*.8)*(.6 + 1.9*(1 - math.exp(-t*4)))*k, y + .5*sin(i*.8)*(.6 + 1.9*(1 - math.exp(-t*4))), .15 + .35*t*rn(i), max(.002, .17*(1 - t*1.5))) for i in range(16)] if 0 < t < .66 else [])
no = lambda t, v=9, a=16: a*sin(t*v)   # decir que no con la cabeza
P = []
def plano(l, w=0, des=0.): return lambda f: P.append((l, w, des, f)) or f
def noche(casa=True): L(**NOCHE)
# d = duración del plano, t = segundos dentro del plano, T = segundo del video
# ---- a: el primero
@plano('a1')
def _(t, d, T):
    R.lugar('fachadas'); noche(); P_(80); U('luzf', (2.15, 2.9, 0), k=.92); s = .16*math.exp(-((t - .30)/.10)**2)
    A('xeno', t, (-.90 - .16*sua(t, .2, .4), .9, s), 74, 'quieto', 'encoge', reb(t, .2, .45), cab=(0, 0, 0), boca='seria' if t < .2 else 'o', ojos='normal' if t < .2 else 'grande', cejas='arriba'); A('curita', t, (.90 + .16*sua(t, .2, .4), .9, s), -74, 'quieto', 'encoge', reb(t, .2, .45), boca='seria' if t < .2 else 'o', ojos='normal' if t < .2 else 'grande', cejas='arriba'); C(sua(t, 0, d), (0, -9.4, 2.0), (0, .9, 1.85), (0, -8.3, 2.05), (0, .9, 1.95))
@plano('a1', 5)
def _(t, d, T): R.lugar('fachadas'); noche(); P_(80); A('xeno', t, (0, 2.3, .23), 0, 'quieto', 'pecho', reb(t, .25, .5), boca='seria' if t < .2 else 'o', ojos='normal' if t < .2 else 'grande', cejas='arriba', cab=(0, 0, 7*sin(t*2))); C(sua(t, 0, .5), (.2, -3.6, 2.5), (0, 2.3, 2.45), (.15, -2.5, 2.6), (0, 2.3, 2.6))
@plano('a2')
def _(t, d, T): R.lugar('calle'); noche(); k = sua(t, d*.45, d*.75); A('curita', t, (0, 0, 0), 0, 'quieto', 'saluda', reb(t, .15, .45)*(1 - sua(t, 1.1, 1.4)), boca='risa' if t < 1.2 else 'lado', ojos='normal', cejas='arriba' if t < 1.2 else 'triste', mira=(0, 0) if t < 1.5 else (0, .8)); C(k, (.2, -7.0, 2.1), (0, 0, 1.9), (.12, -3.7, 2.55), (0, 0, 2.38))
@plano('a3')
def _(t, d, T): R.lugar('calle'); noche(); h = T > V.ini('a3', 2); A('curita', t, (.62, .2, 0), -12, 'quieto', 'palma', sua(t, .4, .7), cab=(0, 0, no(t) if t > .6 else 0), T=T, habla='a3' if h else None, boca='seria', ojos='grande', cejas='triste'); A('xeno', t, (-.72, -2.3, 0), 196, 'quieto', cab=(0, 0, 0)); C(t/d, (.55, -6.9, 2.5), (.2, 0, 2.05), (.5, -6.2, 2.5), (.25, 0, 2.15))
def huida(t, d, foco):
    R.lugar('plaza'); L(**MEMO); u = t/d
    A('tono', t, (-2.6, 3.6, 0), 20, 'pecho', 'alto', .5 + .5*sin(t*12), boca='risa', ojos='feliz'); A('tila', t, (-1.3, 4.9, 0), 6, 'senala', boca='risa', ojos='feliz'); A('nico', t, (1.42, 2.4, 0), -10, 'da', boca='triste', ojos='punto', inc=18); U('can1', (-.5, 3.2, .3), (80, 0, 40)); muchas('fru', [(-1.6 + 3.2*rn(i), 1.6 + 2.2*rn(i+4), .13, .13) for i in range(12)])
@plano('a4')
def _(t, d, T):
    huida(t, d, 0); u = t/d
    if T < V.ini('a4', 5): A('curita', t, (-.3, .6, .32), 0, 'alto', tumba=82, cab=(-76, 0, 0), boca='grito', ojos='apretado', cejas='triste'); polvo(-.3, -.6, t); C(t/1.4, (.4, -7.8, 2.9), (0, 1.2, 1.3), (.3, -7.0, 2.7), (0, 1.2, 1.35))
    else: q = T - V.ini('a4', 5); A('curita', t, (-.35 - .25*q, .2 - 3.0*q, 0), 0, 'cara', anda=2.6, torso=(12, 0, 0), cab=(6, 0, 0), boca='ondas', ojos='apretado', cejas='triste'); C(0, (.4, -8.4, 2.1), (.38, 1, 1.7))
# ---- b: la gorra quemada
@plano('b1')
def _(t, d, T): R.lugar('cuarto'); L(**CASA); q = T > V.ini('b1', 1); A('xeno', t, (0, .2, 0), 0, 'quieto', 'jarras', reb(t, .1, .4), cab=(-5, 0, -6*sua(t, .6, .9)), boca='lado' if not q else 'sonrisa', ojos='medio' if not q else 'feliz', cejas='arriba'); C(t/d, (.3, -6.6, 2.2), (0, .2, 2.05), (.2, -5.0, 2.35), (0, .2, 2.2))
@plano('b2')
def _(t, d, T): R.lugar('fachadas'); noche(); P_(0, .2 + .02*golpe(t)); U('luzf', (2.15, 2.9, 0), k=.92); A('quemado', t, (.1, 2.1 - .0, .23), 180, 'toca', 'da', golpe(t, 3, .17, .25)); humo(.1, 2.1, 3.2, t + 2); C(t/d, (.9, -5.6, 2.5), (.05, 2.5, 2.05), (.8, -4.8, 2.5), (.05, 2.5, 2.1))
@plano('b3')
def _(t, d, T): R.lugar('calle'); noche(); A('quemado', t, (0, 0, 0), 0, 'quieto', 'saluda', .5*reb(t, .3, .6), boca='ondas', ojos='medio', cejas='triste', cab=(0, 0, 4*sin(t*3))); humo(0, 0, 3.0, t + 3); C(sua(t, 0, d), (.2, -7.4, 2.3), (0, 0, 2.15), (.1, -5.6, 2.5), (0, 0, 2.4))
@plano('b4')
def _(t, d, T): R.lugar('calle'); noche(); q = T > V.ini('b4', 3); A('quemado', t, (0, 0, 0), 0, 'quieto', 'encoge', reb(t, V.ini('b4', 3) - V.ini('b4'), V.ini('b4', 3) - V.ini('b4') + .3), cab=(0, 0, no(t, 10, 14)*(not q)) if not q else (7, 0, 6), T=T, habla='b4', boca='seria', ojos='normal', cejas='triste', mira=(0, 0) if not q else (.7, .8)); humo(0, 0, 3.0, t + 1.7); C(t/d, (.15, -4.4, 2.6), (0, 0, 2.42), (.1, -3.7, 2.62), (0, 0, 2.48))
# ---- c: el pato
@plano('c1')
def _(t, d, T): R.lugar('cuarto'); L(**CASA); A('xeno', t, (0, -1.2, 0), 14, 'quieto', 'senala', reb(t, .45, .75), T=T, habla='c1', boca='risa', ojos='normal', cejas='arriba', mira=(.5, 0)); A('curita', t, (-1.15, 1.5, 0), 10, 'jarras', cab=(0, 0, no(t, 8, 18)*(t > .8)), boca='seria', ojos='medio', cejas='normal'); A('quemado', t, (1.2, 1.5, 0), -10, 'quieto', cab=(0, 0, no(t + .2, 8, 18)*(t > .8)), boca='seria', ojos='medio', cejas='normal'); humo(1.2, 1.5, 3.0, t); C(t/d, (.1, -8.8, 2.9), (0, 0, 1.95), (.05, -8.0, 2.9), (0, 0, 2.0))
@plano('c2')
def _(t, d, T): R.lugar('fachadas'); noche(); g = golpe(t, 3, .15, .06); P_(-1.6*g); C(t/d, (.5, -2.4, 1.9 + .04*g), (.1, 3.3, 1.95), (.45, -1.8, 1.9 + .04*g), (.1, 3.3, 1.95))
def gira_pato(a, b=0): R.A['patito'].pato_k.rotation_euler = (math.radians(b), 0, math.radians(a))
@plano('c2', 1)
def _(t, d, T): R.lugar('calle'); noche(); k = sua(t, .45, 1.0); gira_pato(38*sin(t*3.2)); A('patito', t, (0, 0, 0), 0, 'tieso', boca='seria', ojos='medio', cejas='normal', vivo=.3); C(k, (.1, -3.2, 3.65), (0, 0, 3.45), (.15, -5.0, 2.7), (0, 0, 2.55))
@plano('c3')
def _(t, d, T): R.lugar('calle'); noche(); q = V.ini('c3', 3) - V.ini('c3'); gira_pato(-70*(1 - sua(t, q + .1, q + .35)), 12*(t > q + .5)*abs(sin(t*9))); A('patito', t, (0, 0, 0), 0, 'tieso', cab=(0, 0, no(t, 8, 10)*(t < q)), T=T, habla='c3', boca='seria', ojos='medio', cejas='normal', vivo=.3); C(t/d, (.1, -4.6, 2.85), (0, 0, 2.72), (.05, -4.0, 2.9), (0, 0, 2.80))
# ---- d: la cama
def bajo(t, d, y, **k): R.lugar('cuarto'); L(**CASA); U('camalta', (0, -1.6, 0)); A('xeno', t, (0, .05 + y, .36), 0, 'alto', tumba=90, **k)
@plano('d1')
def _(t, d, T): k = sua(t, d*.45, d*.8); bajo(t, d, .0 + .75*k, cab=(-80 - 4*k, 0, 10*sin(t*6)*(1-k)), boca='grito' if t < .45 else 'ondas', ojos='grande', cejas='triste', mira=(.7*sin(t*7), 0)); C(t/d, (.4, -8.4, 1.25), (0, -2.0, 1.15), (.25, -7.2, 1.1), (0, -2.0, 1.05))
@plano('d2')
def _(t, d, T): g = golpe(t, 3, .14, .02); bajo(t, d, .55, cab=(-84 - 5*g, 0, 0), boca='seria', ojos='chico', cejas='triste', mira=(0, -.3), vivo=.2); C(t/d, (.1, -5.9, .95 + .05*g), (0, -2.0, .95), (.1, -5.5, .95 + .05*g), (0, -2.0, .97))
@plano('d3')
def _(t, d, T): R.lugar('calle'); noche(); w = 7*sin(t*4)*math.exp(-t*.5); A('encamado', t, (0, 0, 0), 0, 'tieso', torso=(6, w, 0), cab=(-4, -w*.6, 0), boca='ondas', ojos='medio', cejas='triste', vivo=.5); C(sua(t, 0, .5), (.1, -4.6, 2.5), (0, 0, 2.35), (.2, -8.6, 2.5), (0, 0, 2.0))
# ---- e: cinco en casa
def mesa5(t, come=True):
    R.lugar('cuarto'); L(**CASA); U('mi', (-3.5, .8, 1.25), (0, 0, 20)); migas(-2.9, .9, 1.09, t); R.foco = 2.5
@plano('e1')
def _(t, d, T):
    mesa5(t); U('pan', (-2.7, .75, 1.26), (0, 0, -15)); m = lambda i: 'm' if int(t*6 + i) % 2 else 'e'; gira_pato(30*sin(t*3))
    A('encamado', t, (-3.0, 3.1, 0), 0, 'come', boca=m(0), ojos='normal', cejas='normal', mira=(0, .7)); A('quemado', t, (-4.55, 2.0, 0), 38, 'come', boca=m(1), ojos='medio', cejas='triste'); A('patito', t, (-1.45, 2.0, 0), -38, 'come', boca='seria', ojos='medio', cejas='normal'); A('curita', t, (-4.55, .0, 0), 60, 'come', boca=m(1), ojos='normal', cejas='bravo'); A('xeno', t, (-1.45, .0, 0), -46, 'jarras', boca='seria', ojos='medio', cejas='bravo', cab=(0, 0, 14)); humo(-4.5, 2.0, 3.0, t); C(t/d, (-3, -8.6, 4.5), (-3, 1.0, 1.55), (-3, -7.9, 4.3), (-3, 1.0, 1.6), 36)
@plano('e2')
def _(t, d, T):
    mesa5(t); q = t/d; gira_pato(0, 0); g = abs(sin(t*8)); gira_pato(0, 46*g); m = lambda i: 'a' if int(t*7 + i) % 2 else 'm'
    A('quemado', t, (-3.45, 2.3, 0), 12, 'come', boca=m(0), ojos='feliz', cejas='normal'); A('patito', t, (-1.0, 2.3, 0), -10, 'come', boca=m(1), ojos='medio', cejas='normal'); U('md', mano_('patito'), (0, 0, 10), .8); U('mi2', mano_('quemado'), (0, 0, 10), .8); humo(-3.45, 2.3, 3.0, t); C(sua(t, .3, d - .2), (-3.3, -4.4, 2.9), (-3.3, 2.2, 2.05), (-1.1, -4.4, 2.9), (-1.05, 2.2, 2.15))
def pelea(t, a, b, l, sa=1):
    R.lugar('cuarto'); L(**CASA); R.foco = 2; k = .5 + .5*sin(t*14)
@plano('e3')
def _(t, d, T): pelea(t, 0, 0, 0); A('curita', t, (-1.12 + .1*sin(t*9), -.2, 0), 62, 'quieto', 'senala', reb(t, 0, .2), T=T, habla='e3', torso=(8, 0, 0), boca='grito', ojos='normal', cejas='bravo'); A('quemado', t, (1.2, -.2, 0), -62, 'encoge', boca='o', ojos='grande', cejas='arriba'); humo(1.2, -.2, 3.0, t); C(t/d, (0, -9.2, 2.5), (0, 0, 2.05), (0, -8.6, 2.5), (0, 0, 2.1))
@plano('e3b')
def _(t, d, T): pelea(t, 0, 0, 0); gira_pato(0, 20*abs(sin(t*14))); A('patito', t, (-1.15, -.2, 0), 60, 'encoge', boca='o', ojos='grande', cejas='arriba'); A('encamado', t, (1.2 - .1*sin(t*9), .2, 0), -50, 'quieto', 'senala', reb(t, 0, .2), T=T, habla='e3b', torso=(6, 0, 0), boca='grito', ojos='normal', cejas='bravo'); C(t/d, (0, -9.4, 2.7), (0, 0, 2.2), (0, -8.8, 2.7), (0, 0, 2.25))
def fila(t, **k):
    R.lugar('cuarto'); L(**CASA); R.foco = 2.5
    for i, (n, x, y) in enumerate((('curita', -1.5, 1.0), ('quemado', -.62, 2.5), ('patito', .95, 2.1), ('encamado', 1.75, .4))): A(n, t + i*.3, (x, y, 0), -x*7, 'quieto', **{q: (v(i, t) if callable(v) else v) for q, v in k.items()})
    humo(-.62, 2.5, 3.0, t)
@plano('e4')
def _(t, d, T): fila(t, cab=lambda i, t: (14*max(0, sin((t - .35)*9)), 0, 0), boca='seria', ojos='medio', cejas='normal'); A('xeno', t, (0, -1.8, 0), 0, 'quieto', 'encoge', reb(t, .25, .5), boca='seria', ojos='medio', cejas='triste', cab=(3, 0, -5)); C(t/d, (0, -10.4, 3.5), (0, 0, 2.05), (0, -9.4, 3.4), (0, 0, 2.1))
# ---- f: el viejito
@plano('f1')
def _(t, d, T): q = V.ini('f1', 1) - V.ini('f1') + .1; k = sua(t, q, q + .35); fila(t, cab=lambda i, t: (0, 0, 52*sua(t, q + .05*i, q + .35 + .05*i)), boca='seria' if t < q else 'o', ojos='normal' if t < q else 'grande', cejas='arriba'); A('xeno', t, (0, -1.8, 0), 0, 'quieto', cab=(0, 0, 52*k), boca='seria' if t < q else 'o', ojos='grande', cejas='arriba', mira=(.5*k, 0)); C(sua(t, 0, d), (0, -9.6, 3.2), (0, 0, 2.1), (0, -7.6, 3.0), (0, -.6, 2.3))
@plano('f2')
def _(t, d, T): R.lugar('calle'); noche(); U('luzf', (1.75, .9, 0), k=1.05); A('viejo', t, (0, .2, 0), 0, 'quieto', torso=(7, 0, 0), cab=(-4, 0, 0), boca='sonrisa', ojos='normal', cejas='normal', vivo=.6); C(sua(t, 0, d), (.1, -6.4, 2.3), (.1, 0, 2.15), (.1, -4.6, 2.5), (.05, 0, 2.35))
def viejos(t, pan_=True, **kn): R.lugar('calle'); noche(); U('luzf', (2.35, 1.8, 0), k=1.05); A('nicov', t, (1.15, .45, 0), -8, kn.pop('pose', 'come'), **{**dict(boca='m' if int(t*5) % 2 else 'sonrisa', ojos='feliz'), **kn}); U('md', mano_('nicov'), (0, 0, 8), .72) if pan_ else None
@plano('f3')
def _(t, d, T): viejos(t); A('viejo', t, (-1.15, .2, 0), 8, 'come', torso=(5, 0, 0), boca='m' if int(t*5 + 1) % 2 else 'sonrisa', ojos='normal', cejas='normal', mira=(0, 0)); U('mi', mano_('viejo'), (0, 0, 8), .72); C(sua(t, 0, .9), (-.5, -6.2, 2.4), (-.7, 0, 2.15), (0, -9.2, 2.5), (0, 0, 1.95))
@plano('f4')
def _(t, d, T):
    R.lugar('fachadas'); noche(); P_(82); R.foco = 2.5
    for n, x, y, z in (('patito', .34, 3.95, .15),): A(n, t, (x, y, z), 0, 'quieto', cab=(0, 0, -x*20), boca='o', ojos='grande', cejas='arriba')
    gira_pato(0); A('xeno', t, (-.62, 2.2, .23), 6, 'quieto', 'ofrece', .5*reb(t, .4, .7), T=T, habla='f4', boca='triste', ojos='normal', cejas='triste'); C(t/d, (.2, -5.4, 2.6), (-.15, 2.5, 2.3), (.1, -4.5, 2.65), (-.15, 2.5, 2.4))
@plano('f5')
def _(t, d, T): R.lugar('calle'); noche(); U('luzf', (1.75, 1.4, 0), k=1.05); q = V.ini('f5', 2) - V.ini('f5'); A('viejo', t, (0, .2, 0), 0, 'quieto', 'palma', reb(t, q, q + .3), torso=(6, 0, 0), cab=(-3 + 5*sua(t, q, q + .3), 0, 4), T=T, habla='f5', boca='sonrisa', ojos='normal', cejas='normal'); C(sua(t, 0, d), (.15, -5.0, 2.4), (0, 0, 2.2), (.1, -3.3, 2.5), (0, 0, 2.42))
@plano('f6')
def _(t, d, T): R.lugar('fachadas'); noche(); P_(82); A('xeno', t, (0, 2.2, .23), 0, 'quieto', 'pecho', .8, T=T, habla='f6', boca='sonrisa', ojos='grande', cejas='arriba', cab=(-3, 0, 6)); C(t/d, (.2, -2.8, 2.65), (0, 2.3, 2.5), (.15, -2.1, 2.7), (0, 2.3, 2.6))
@plano('f7')
def _(t, d, T): viejos(t, False, pose='risita', torso=(6*abs(sin(t*9)), 0, 0), boca='risa', ojos='feliz'); A('viejo', t, (-1.05, .2, 0), 8, 'quieto', torso=(5, 0, 0), cab=(0, 0, no(t, 7, 12)), T=T, habla='f7', boca='risa', ojos='feliz', cejas='arriba'); C(t/d, (0, -8.4, 2.5), (0, 0, 2.05), (0, -7.8, 2.5), (0, 0, 2.1))
@plano('f8')
def _(t, d, T): R.lugar('fachadas'); noche(); P_(80); U('luzf', (2.15, 2.9, 0), k=.92); A('xeno', t, (-1.02, .9, 0), 66, 'quieto', cab=(-3, 0, 0), boca='seria', ojos='normal', cejas='triste', mira=(.3, 0)); A('viejo', t, (1.12, .9, 0), -66, 'quieto', 'daI', .92*sua(t, .1, .5), torso=(6, 0, 0), T=T, habla='f8', boca='sonrisa', ojos='normal', cejas='normal', mira=(-.3, 0)); C(t/d, (0, -8.2, 2.1), (0, .9, 1.95), (0, -6.6, 2.25), (0, .9, 2.15))
# ---- g: la caída
@plano('g1')
def _(t, d, T): R.lugar('plaza'); L(); A('xeno', t, (-3.0 - .1*t, .6 - 1.5*t, 0), -4, 'quieto', anda=1.5, cab=(-4, 0, 0), boca='lado', ojos='normal', cejas='bravo'); A('nico', t, (-6.0 + .85, 3.15, -.02), 8, 'bancaD', cab=(8, 0, 10), boca='seria', ojos='punto'); U('pan', mano_('nico'), (0, 0, 6), .6); [setattr(o, 'hide_render', False) for o in R.A['nico'].rod]; A('tono', t, (-1.0, 4.4, 0), 12, 'ofrece', boca='sonrisa'); U('torta', (-.85, 3.35, 1.36), k=.6); C(t/d, (-3.7, -8.6, 2.3), (-3.7, 1, 1.75), (-3.6, -8.8, 2.3), (-3.6, 1, 1.75))
@plano('g2')
def _(t, d, T):
    R.lugar('plaza'); L(); k = sua(t, .05, .42); a = 88*k; z = .85*sin(pi*k) + .32*k; A('xeno', t, (-.1, 1.7 - 1.0*k, z), 0, 'quieto', 'alto', k, tumba=a, cab=(-76*k, 0, 0), boca='grito' if t < .75 else 'ondas', ojos='grande' if t < .45 else 'apretado', cejas='triste', vivo=.3)
    A('tono', t, (-2.1, 3.9, 0), 18, 'ofrece', 'alto', sua(t, .4, .6), boca='sonrisa' if t < .4 else 'o', ojos='punto' if t < .4 else 'aro'); A('tila', t, (2.1, 3.9, 0), -18, 'quieto', 'cara', sua(t, .4, .6), boca='sonrisa' if t < .4 else 'o', ojos='punto' if t < .4 else 'aro'); polvo(-.1, -.9, t - .40); s = .10*math.exp(-max(0, t - .42)*8)*sin(t*60)*(t > .42); C(t/d, (.5, -7.6, 1.3 + s), (0, 0, 1.35 + s), (.4, -7.2, 1.25 + s), (0, 0, 1.1 + s))
@plano('g3')
def _(t, d, T):
    R.lugar('plaza'); L(); y = lambda v, t0=0, h=1.3: h + v*(t - t0) - 5.2*(t - t0)**2
    A('tono', t, (-.9, 2.4, 0), 8, 'alto', cab=(-16, 0, 0), boca='grito', ojos='aro'); A('tila', t, (1.2, 2.9, 0), -8, 'encoge', cab=(-14, 0, 0), boca='o', ojos='aro'); U('torta', (-.35 + .5*t, .5, y(5.4, 0, 2.0)), (160*t, 60*t, 0), .85)
    for i, (x, v, h) in enumerate(((-1.25, 4.2, 1.5), (1.15, 5.0, 1.2), (.25, 3.2, .9))): U(f'can{i}', (x*(1 + .25*t), -.2, max(.3, y(v, 0, h))), (150*t*(1 - 2*(i % 2)), 70*t, 50*i), .9)
    muchas('fru', [(x0 + 1.6*(rn(i) - .5)*(.3 + t), -.3 + .8*(rn(i+3) - .5), max(.13, 1.6 + (2.2 + 4.4*rn(i+7))*t - 5.2*t*t), .13) for i in range(30) for x0 in [(-1.25, 1.15, .25)[i % 3]]]); C(t/d, (.2, -8.0, 1.5), (0, 1, 2.2), (.1, -7.6, 1.5), (0, 1, 2.3))
PISO = [(-2.1 + 4.2*rn(i), -.9 + 3.6*rn(i+4), .13, .13) for i in range(26)]
def regado(): # lo que quedó en el suelo
    muchas('fru', [(x if abs(x) > .95 or y > 1.6 else (1.3 if x > 0 else -1.3) + x*.5, y, z, r) for x, y, z, r in PISO]); U('can0', (-1.75, .9, .36), (86, 0, 30), .9); U('can1', (1.8, 1.0, .36), (80, 0, -40), .9); U('can2', (1.35, -.9, .36), (84, 0, 70), .8)
@plano('g3', 5)
def _(t, d, T): R.lugar('plaza'); L(); regado(); h = V.ini('g3', 7) - V.ini('g3', 5) + .1; z = max(1.98, 4.6 - 2.6*(t/h)**2); A('alcalde', t, (0, 1.0, -.76), 0, 'sienta', cab=(5*math.exp(-max(0, t - h)*7)*(t > h), 0, 0), boca='grito' if t < h else 'seria', ojos='aro'); U('torta', (0, .95, z + .55), (180, 0, 0), .86); C(t/d, (.2, -6.6, 2.1), (0, 1, 1.5), (.15, -5.8, 2.1), (0, 1, 1.5))
def risas(t, y=3.3, xt=0, x0=1.9): [A(n, t + i*.2, (x, y + .5*(i % 2), 0), -x*9, p, q, .5 + .5*sin(t*11 + i*2), torso=(5*sin(t*11 + i), 0, 0), boca='risa', ojos='feliz') for i, (n, x, p, q) in enumerate((('tono', -x0, 'pecho', 'encoge'), ('tila', xt, 'senala', 'senala'), ('alcalde', x0, 'encoge', 'pecho')))]
@plano('g4')
def _(t, d, T): R.lugar('plaza'); L(); risas(t, 2.0, x0=2.75); U('torta', (2.80, 1.9, 3.28), (180, 0, 0), .7); C(t/d, (0, -15.4, 2.1), (0, 2, 1.95), (0, -14.6, 2.1), (0, 2, 2.0))
def sentado(t, **k): return A('xeno', t, (0, .2, -.76), 0, 'sienta', **k)
@plano('g4', 3)
def _(t, d, T): R.lugar('plaza'); L(); regado(); risas(t, xt=.95); sentado(t, cab=(4, 0, 22*sin(t*5)), boca='ondas', ojos='chico', cejas='triste', mira=(.9*sin(t*5), 0)); R.foco = 1.2; C(t/d, (.1, -5.4, 1.6), (0, .2, 1.5), (.05, -4.6, 1.65), (0, .2, 1.6))
@plano('g5')
def _(t, d, T): R.lugar('plaza'); L(**TARDE); regado(); sentado(t, cab=(10 - 8*sua(t, .2, .7), 0, 0), boca='seria', ojos='cerrado' if t < .45 else 'normal', cejas='triste' if t < .45 else 'bravo', vivo=.3); C(sua(t, 0, d), (.1, -5.6, 1.7), (0, .2, 1.45), (.15, -9.0, 2.2), (0, .4, 1.35))
# ---- h: la mano
@plano('h1')
def _(t, d, T): R.lugar('plaza'); L(**TARDE); k = sua(t, .05, .55); A('nico', t, (-.62, 1.5 - .7*k, 0), 0, 'quieto', 'da', k, torso=(14, 0, 0), boca='seria', ojos='punto', vivo=.5); R.foco = .9; C(t/d, (.24, -2.9, 1.55), (.20, .2, 1.22), (.22, -2.6, 1.5), (.19, .2, 1.22))
@plano('h2')
def _(t, d, T): R.lugar('plaza'); L(**TARDE); k = sua(t, 0, .35); A('nico', t, (-.62, .8, 0), 0, 'da', torso=(14, 0, 0), T=T, habla='h2', boca='sonrisa', ojos='punto', inc=16, cab=(0, 0, 8)); C(k, (.22, -2.6, 1.5), (.19, .2, 1.22), (-.1, -5.0, 1.9), (-.30, .5, 1.80))
def dos(t, kx, kn): R.lugar('plaza'); L(**TARDE); regado(); U('can2', (2.75, -.2, .36), (84, 0, 70), .8); A('xeno', t, (-1.28, .4, -.76), 16, 'sienta', **kx); A('nico', t, (1.28, .4, -.62), -16, 'sienta', **kn)
@plano('h3')
def _(t, d, T): dos(t, dict(T=T, habla='h3', boca='lado', ojos='normal', cejas='triste', mira=(.6, .4), cab=(6, 0, 12)), dict(boca='sonrisa', ojos='punto', mira=(-.5, 0), cab=(0, 0, -14), a='sientacome', k=1)); U('pan', mano_('nico'), (0, 0, 4), .65); C(t/d, (.1, -9.3, 2.0), (0, .3, 1.25), (.05, -8.8, 2.0), (0, .3, 1.28))
@plano('h4')
def _(t, d, T):
    q = V.ini('h4', 1) - V.ini('h4'); k = sua(t, q + .15, q + .75); e = .22*sua(t, 0, .25); dos(t, dict(boca='seria' if t < q + .3 else 'sonrisa', ojos='grande', cejas='arriba', mira=(.6, .4), cab=(4, 0, 12), a='sientarecibe', k=k), dict(T=T, habla='h4', boca='sonrisa', ojos='punto', mira=(-.5, 0), cab=(0, 0, -14), a='sientada', k=1)); U('mi', mano_('nico'), (0, 0, 4), .7); U('md', mez(mano_('nico', 'I'), mano_('xeno'), k), (0, 0, 4), .7); C(t/d, (.05, -9.2, 2.1), (0, .2, 1.3), (0, -8.5, 2.1), (0, .2, 1.35))
# ---- i: el gorro
@plano('i1')
def _(t, d, T):
    q = V.ini('i1', 2) - V.ini('i1')
    if t < q: R.lugar('plaza'); L(**TARDE); A('xeno', t, (0, .4, -.76), 14, 'sienta', boca='o', ojos='grande', cejas='arriba', mira=(.5, -.6), cab=(-8, 0, 12)); C(0, (.15, -3.6, 1.75), (0, .3, 1.68))
    else: R.lugar('plaza'); L(**TARDE); regado(); A('nico', t, (0, .4, -.62), 0, 'sientacome', boca='m' if int(t*5) % 2 else 'sonrisa', ojos='feliz'); U('mi', mano_('nico'), (0, 0, 8), .66); C(sua(t, q, d), (.1, -5.0, 1.6), (0, .3, 1.45), (.05, -3.5, 1.8), (0, .3, 1.70))
@plano('i2')
def _(t, d, T): R.lugar('calle'); noche(); U('luzf', (1.55, 1.6, 0), k=1.05); A('nicov', t, (0, .4, 0), 0, 'come', boca='m' if int(t*5) % 2 else 'sonrisa', ojos='feliz'); U('mi', mano_('nicov'), (0, 0, 8), .72); C(sua(t, 0, d), (.05, -3.9, 2.75), (0, .3, 2.62), (.05, -5.4, 2.55), (0, .3, 2.35))
@plano('i3')
def _(t, d, T): huida(t, d, 1); q = V.ini('i3', 4) - V.ini('i3'); v = max(0, t - q*.95); A('curita', t, (.05 - 2.6*v, .2 - .9*t - 2.2*v, 0), 0 - 30*sua(v, 0, .2), 'quieto', anda=2.6, torso=(10, 0, 0), cab=(4, 0, 0), boca='ondas', ojos='normal', cejas='triste'); R.foco = .8; C(sua(t, q*.7, d), (.35, -6.2, 2.3), (.35, 1.0, 1.85), (1.75, -3.2, 1.9), (1.72, 2.4, 1.62))
def enbanca(t, a, b, ka, kb):
    U('bancaA', (-6.0, 3.4, 0))
    R.lugar('plaza'); L(**TARDE); ha, hb = getattr(R.A[a], 'alto', 1), R.A[b].alto
    sx = .10 if a == 'viejo' else 0
    for n, x, h, g, p, q, u, kk in ((a, -6.95 - sx, ha, 7, 'bancaI', -1, 'mi', ka), (b, -5.05 + sx, hb, -7, 'bancaD', 1, 'md', kb)):
        A(n, t, (x, 3.12, .78 - .98*h), g, p, **kk); U(u, mano_(n, 'I' if q < 0 else 'D'), (0, 0, -q*20), .62*h)
        for o in R.A[n].rod: o.hide_render = False
mas = lambda t, i: 'm' if int(t*5 + i) % 2 else 'sonrisa'
@plano('i4')
def _(t, d, T):
    q = V.ini('i4', 6) - V.ini('i4')
    if t < q: enbanca(t, 'xeno', 'nico', dict(boca=mas(t, 0), ojos='feliz', cejas='arriba', cab=(0, 0, 8)), dict(boca=mas(t, 1), ojos='feliz', cab=(0, 0, -8)))
    else: enbanca(t, 'viejo', 'nicov', dict(boca='risa', ojos='feliz', cejas='arriba', cab=(0, 0, 8)), dict(boca='risa', ojos='feliz', cab=(0, 0, -8)))
    C(t/d, (-6.0, -7.8, 2.4), (-6.0, 3, 1.62), (-6.0, -6.6, 2.3), (-6.0, 3, 1.70))
@plano('j1')
def _(t, d, T): # al final le cae el pato: "y no preguntes"
    e = T - V.fin('j1') - .45; c = e > .28; enbanca(t, 'xeno', 'nico', dict(T=T, habla='j1', boca='sonrisa' if not c else 'seria', ojos='normal' if not c else 'medio', cejas='arriba' if not c else 'normal', cab=(6*math.exp(-max(0, e - .28)*9)*c, 0, -4*(not c)), vivo=.4), dict(boca=mas(t, 1) if not c else 'risa', ojos='punto' if not c else 'feliz', cab=(0, 0, -6 if not c else 10)))
    if e > 0: U('pato', (-6.95, 3.12, 2.72 + max(0, 2.4*(1 - (e/.28)**2))), (0, 0, 12*sin(t*3)*c))
    C(sua(t, 0, d), (-6.05, -7.0, 2.3), (-6.0, 3, 1.72), (-6.15, -5.8, 2.3), (-6.1, 3, 1.85))
# tiempos de cada plano
TT = [V.ini(l, w) + des for l, w, des, f in P]; TT[0] = 0; FIN = V.T['dur']; B = [round(x*FPS) for x in TT] + [round(FIN*FPS)]
if os.environ.get('LISTA'): print(len(P), 'planos', FIN, [(i, P[i][0], P[i][1], round((B[i+1]-B[i])/FPS, 2)) for i in range(len(P))])
def cuadro(i, n):
    t = (n - B[i])/FPS; d = (B[i+1] - B[i])/FPS; R.empieza(); R.foco = 1.4; [setattr(o, 'hide_render', True) for a in R.A.values() for o in getattr(a, 'rod', [])]
    P[i][3](t, d, n/FPS); R.cierra()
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
