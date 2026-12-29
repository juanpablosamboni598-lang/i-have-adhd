"""Actores, poses, cámara, luces y voz → boca. Lo usan los planos de cada video."""
import json, wave, numpy as np
from lugares import *
PO = dict(
 quieto=dict(hombroI=(0, 5, 0), hombroD=(0, -5, 0)),
 jarras=dict(hombroI=(0, 40, 0), codoI=(0, -86, 0), hombroD=(0, -40, 0), codoD=(0, 86, 0)),
 ofrece=dict(hombroI=(-58, -4, 0), codoI=(-26, 0, 0), hombroD=(-58, 4, 0), codoD=(-26, 0, 0)),
 cara=dict(hombroI=(-62, 14, 0), codoI=(-88, 0, 24), hombroD=(-62, -14, 0), codoD=(-88, 0, -24)),
 alto=dict(hombroI=(-166, 10, 0), hombroD=(-166, -10, 0), codoI=(-8, 0, 0), codoD=(-8, 0, 0)),
 senala=dict(hombroD=(-86, -4, 0), codoD=(-4, 0, 0), hombroI=(0, 34, 0), codoI=(0, -80, 0)),
 saluda=dict(hombroD=(0, -120, 0), codoD=(0, -46, 0), hombroI=(0, 6, 0)),
 saludaI=dict(hombroI=(0, 120, 0), codoI=(0, 46, 0), hombroD=(0, -6, 0)),
 pecho=dict(hombroD=(-46, 10, 0), codoD=(-100, 0, 42), hombroI=(0, 8, 0)),
 encoge=dict(hombroI=(-16, 26, 0), codoI=(-84, 0, -38), hombroD=(-16, -26, 0), codoD=(-84, 0, 38), cabeza=(0, 9, 0)),
 atras=dict(hombroI=(30, -3, 0), codoI=(-22, 0, 0), hombroD=(30, 3, 0), codoD=(-22, 0, 0)),
 palma=dict(hombroD=(-52, -10, 0), codoD=(-48, 0, 0), hombroI=(0, 6, 0)),
 sostiene=dict(hombroD=(-52, 0, 0), codoD=(-62, 0, 0), hombroI=(0, 7, 0)),
 abraza=dict(hombroI=(-74, 0, -16), codoI=(-30, 0, -24), hombroD=(-74, 0, 16), codoD=(-30, 0, 24)),
 tieso=dict(hombroI=(0, 3, 0), hombroD=(0, -3, 0)),
 mano=dict(hombroD=(0, -24, 0), hombroI=(0, 4, 0)), manoI=dict(hombroI=(0, 24, 0), hombroD=(0, -4, 0)),
)
k01 = lambda t, a, b: min(1, max(0, (t-a)/max(b-a, 1e-6)))
sua = lambda t, a, b: (lambda u: u*u*(3-2*u))(k01(t, a, b))
def reb(t, a, b, s=1.7): u = k01(t, a, b) - 1; return 1 + (s+1)*u**3 + s*u*u if t > a else 0
mez = lambda a, b, k: tuple(x + (y-x)*k for x, y in zip(a, b)) if isinstance(a, (tuple, list)) else a + (b-a)*k
class Voz:
    def __init__(s, ruta_t, carpeta): s.T = json.load(open(ruta_t)); s.L = s.T['lineas']; s.dir = carpeta; s.env = {}
    def ini(s, l, w=0): x = s.L[l]; return x['palabras'][w][0] if w and w < len(x['palabras']) else x['ini']
    def fin(s, l): return s.L[l]['fin']
    def boca(s, l, T):
        x = s.L[l]
        if not x['ini'] <= T <= x['fin']: return None
        if l not in s.env:
            w = wave.open(f'{s.dir}/{l}.wav'); a = np.frombuffer(w.readframes(w.getnframes()), np.int16)/32768; n = w.getframerate()//10; e = np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0, len(a), n)]); s.env[l] = e/(np.percentile(e, 92) + 1e-6)
        i = min(len(s.env[l])-1, int((T - x['ini'])*10)); v = s.env[l][i]; return 'm' if v < .16 else ('a', 'e', 'o', 'a', 'e')[i % 5] if v > .42 else 'e'
class Rodaje:
    def __init__(s, voz, w, h, mu):
        s.s = escena(w, h, mu, '#7DBBF0', .62); s.V = voz; c = s.s.cycles; s.s.render.use_persistent_data = True; c.use_fast_gi = True; c.fast_gi_method = 'REPLACE'; c.ao_bounces_render = 1; c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 1; c.denoising_prefilter = 'FAST'; s.s.render.image_settings.file_format = 'JPEG'; s.s.render.image_settings.quality = 95
        s.sol = luz('sol', 'SUN', (-5, -8.5, 7.5), (0, 0, 1), 3.7, '#FFE2B8', .045); s.fr = luz('fr', 'AREA', (1.5, -9, 1.6), (0, 0, 2.2), 260, '#DCE6FF', 5); s.bo = luz('bo', 'AREA', (4, 3.5, 5), (0, 0, 2), 260, '#FFF0D8', 2); s.cam = camara((0, -9, 2), (0, 0, 1.6), 50); s.lu = {}; s.A = {}; s.usa = set(); s.lug = {}; s.ox = 0; s.uti = {}; s.foco = 1.1
    def lugar(s, n):
        for k, l in s.lug.items(): l.m.hide_render = k != n
        s.ox = s.lug[n].ox; s.rota.hide_render = not (n == 'plaza' and s.hay_rota)
    def luces(s, sol=3.7, csol='#FFE2B8', cielo='#7DBBF0', amb=.62, camb=None, fr=260, cfr='#DCE6FF', bo=260, cbo='#FFF0D8'):
        s.sol.data.energy = sol; s.sol.data.color = rgb(csol)[:3]; s.fr.data.energy = fr; s.fr.data.color = rgb(cfr)[:3]; s.bo.data.energy = bo; s.bo.data.color = rgb(cbo)[:3]; s.fr.location.x = 1.5 + s.ox; s.bo.location.x = 4 + s.ox
        N = [n for n in s.s.world.node_tree.nodes if n.type == 'BACKGROUND']; N[0].inputs[0].default_value = rgb(camb or cielo); N[0].inputs[1].default_value = amb; N[1].inputs[0].default_value = rgb(cielo)
    def camara(s, k, p0, m0, p1=None, m1=None, mm=50, rol=0):
        p1, m1 = p1 or p0, m1 or m0; p, m = mez(p0, p1, k), mez(m0, m1, k); s.cam.data.lens = mm; apunta(s.cam, (p[0]+s.ox, p[1], p[2]), (m[0]+s.ox, m[1], m[2]))
        q = s.cam.data.dof; q.use_dof = s.foco > 0; q.focus_distance = max(.5, (Vector(m) - Vector(p)).length); q.aperture_fstop = s.foco or 1
        if rol: s.cam.rotation_euler.rotate_axis('Z', math.radians(rol))
    def actua(s, n, t, p, g=0, pose='quieto', a=None, k=0, anda=0, torso=(0, 0, 0), cab=(0, 0, 0), acostado=0, sube=0, vivo=1, T=0, habla=None, esc=1, **cara):
        """pose → a según k (0-1). anda = pasos por segundo. habla = id de la línea que dice."""
        o = s.A[n]; s.usa.add(n); f = sum(map(ord, n)); P0, P1 = PO[pose], PO[a or pose]; J = {q: (0, 0, 0) for q in o.J}
        for q in J: J[q] = mez(P0.get(q, (0, 0, 0)), P1.get(q, (0, 0, 0)), k)
        ad = lambda q, v: J.__setitem__(q, tuple(x+y for x, y in zip(J[q], v))); su = 0
        if anda:
            w = t*anda*2*pi; c = sin(w)
            for q, l in ((1, 'I'), (-1, 'D')): ad('pierna'+l, (-34*c*q, 0, 0)); ad('rodilla'+l, (max(0, 30*cos(w)*q), 0, 0)); (ad('hombro'+l, (28*c*q, 0, 0)) if pose in ('quieto',) else None)
            su = .07*abs(cos(w)); ad('torso', (4, 1.6*c, 3*c))
        ad('torso', tuple(torso)); ad('torso', (0, 1.1*sin(t*2.3+f)*vivo, 1.3*sin(t*1.7+f)*vivo)); ad('cabeza', tuple(cab)); ad('cabeza', (1.6*sin(t*2.9+f)*vivo, 1.8*sin(t*2.1+f*2)*vivo, 2.2*sin(t*1.3+f)*vivo))
        for l in 'ID': ad('hombro'+l, (1.8*sin(t*2.5+f+ord(l))*vivo, 0, 0))
        b = s.V.boca(habla, T) if habla else None
        if b and cara.get('boca') == 'triste' and b in 'ae': b = 'o'
        if b: cara['boca'] = b; ad('cabeza', (3.2*sin(T*11), 0, 2*sin(T*6)))
        if (t + f*.37) % 2.7 < .1 and cara.get('ojos', 'x') in ('x', 'normal', 'punto') and vivo: cara['ojos'] = 'cerrado'
        J['raiz'] = (-90 if acostado else 0, 0, g); o.pose(pos=(p[0]+s.ox, p[1], p[2]), sube=su + sube + .012*sin(t*3+f)*vivo, **J); e = getattr(o, 'alto', 1)*esc; o.J['raiz'].scale = (e,)*3; o.cara(**cara); return o
    def util(s, n, p, r=(0, 0, 0), k=1): o = s.uti[n]; s.lu[n] = 1; o.location = (p[0]+s.ox, p[1], p[2]); o.rotation_euler = [math.radians(q) for q in r]; o.scale = (k,)*3; return o
    def nube(s, n, x, y, z, k, t, ll=1., **q): s.lu[n] = 1; s.uti[n].pon(x+s.ox, y, z, k, t, ll, **q)
    def empieza(s): s.usa = set(); s.lu = {}
    def cierra(s):
        for n, o in s.A.items():
            if n not in s.usa: o.J['raiz'].location = (0, 300, 0)
        for n, o in s.uti.items():
            if n not in s.lu: o.fuera() if hasattr(o, 'fuera') else setattr(o, 'location', (0, 300, 0))
    def aligera(s):
        """Materiales y luces más baratos: misma imagen, un tercio menos de tiempo."""
        for m in bpy.data.materials:
            if not m.node_tree: continue
            N = m.node_tree.nodes; [N.remove(n) for n in list(N) if n.type == 'BUMP']
            for n in list(N):
                if n.type == 'TEX_NOISE' and not n.outputs[0].links and not n.outputs[1].links: N.remove(n)
                elif n.type == 'TEX_NOISE': n.inputs['Detail'].default_value = 2
                elif n.type == 'BSDF_PRINCIPLED': n.inputs['Coat Weight'].default_value = 0
        c = s.s.cycles; c.transparent_max_bounces = 6; c.max_bounces = 2; c.use_light_tree = False
