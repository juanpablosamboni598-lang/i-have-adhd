# Hornea los decorados: python hornear.py CAMARA… [--ensayo] [--salida dir] · sin nombres = todas. --ensayo = a 960 px y una sola imagen armada
import sys, os, json, time, subprocess, numpy as np, cv2
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.dont_write_bytecode = True
from pintor import *; from pintor import _tr; import lugares as LU; from camaras import CAMARAS, DEN
TMP = os.environ.get('MUSEO_TMP', '/tmp/museo_tex')
def texturas():
    f = TMP + '/tex.png'
    if not os.path.exists(f): os.makedirs(TMP, exist_ok=True); subprocess.run(['node', os.path.join(AQUI, 'foto.mjs'), os.path.join(AQUI, 'texturas.jsx'), f], check=True)
    I = np.array(Image.open(f).convert('RGB')); return {k: I[y:y + h, x:x + w] for k, (x, y, w, h) in json.load(open(f + '.json')).items()}
CIELO = lambda E, h, w: np.linspace(0, 1, h)[:, None, None] * (hx(E.cielo[1]) - hx(E.cielo[0])) + hx(E.cielo[0]) * np.ones((h, w, 3), np.float32)
def grupos(E, nombre, ocultas):
    fuera = nombre[0] == 'C'; cs = [c for c in E.capas if c not in ocultas]; o = []
    if 'calle' in cs and not fuera: o.append(('calle', [c for c in DEN if c in cs])); cs = [c for c in cs if c not in DEN]
    if 'mesa' in cs and 'lampara' in cs: cs.remove('lampara'); cs = [c if c != 'mesa' else ('mesa', 'lampara') for c in cs]
    o += [(c, [c]) if isinstance(c, str) else (c[0], list(c)) for c in cs]; return o
def orden(res, nombre):
    fuera = nombre[0] == 'C'; pri = {'calle': 0, 'fondo': 1, 'pared_der': 1.1, 'pared_cerca': 1.2, 'suelo': 2, 'fachada': 5, 'acera': 6, 'gradas': 7, 'farol': 8} if fuera else {'calle': 0, 'fondo': 1, 'pared_der': 1.1, 'pared_cerca': 1.2, 'suelo': 2}
    def k(n): return (pri[n], 0) if n in pri else (4 if n == 'puerta' and fuera else 3, -res[n][1]['z'])
    return sorted(res, key=k)
def hornea(nombre, T, E, L, salida, ancho=None, luces=None, armar=None):
    lug, cam, W, LZ, ocu = CAMARAS[nombre]; w = ancho or W; h = round(w * cam.H / cam.W); LZ = luces or LZ; t0 = time.time(); D = dict(lugar=lug, **cam.datos(), foco=round(cam.d, 3), margen=MARGEN, luces={}, capas=[]); res = {}
    for g, cs in grupos(E, nombre, ocu):
        sel = np.isin(E.la, [E.capas.index(c) for c in cs]); r = pinta(E, cam, f'{g}', sel, {k: L[k] for k in LZ}, w, h)
        if r is None: continue
        if g not in ('calle', 'fondo', 'pared_der', 'pared_cerca') and nombre[0] != 'C' or g == 'suelo':      # lo que tapa la pared no se pinta encima de ella
            v = velo(E, cam, sel, np.isin(E.la, [E.capas.index(c) for c in ('fondo', 'pared_der', 'pared_cerca') if c in E.capas and c not in ocu]), g, w, h, str(ocu))
            for k in r[0]: r[0][k][..., 3] *= v
        a = next(iter(r[0].values()))[..., 3]
        if a.mean() < .0006: continue
        res[g] = r
    O = orden(res, nombre); peso = 0
    for k in LZ:
        capas = [g for g in O if not (g == 'puerta' and k == 'puerta_luz')]
        if armar:
            I = CIELO(E, h, w)
            for g in capas: q = res[g][0][k]; I = I * (1 - q[..., 3:]) + q[..., :3] * q[..., 3:]
            H = halo(E, cam, L[k], k, w // 2, h // 2)
            if H is not None: H = cv2.resize(H, (w, h))[..., None] * .26; I = 1 - (1 - I) * (1 - H * hx(E.haces[k]['c']))
            Image.fromarray((np.clip(I, 0, 1) * 255).astype(np.uint8)).save(f'{armar}/{nombre}_{k}.jpg', quality=90)
        else:
            for i, g in enumerate(capas):
                q = res[g][0][k]; P = np.clip(q * 255 + .5, 0, 255).astype(np.uint8)
                if i == 0 and g in ('fondo', 'calle'): a = q[..., 3:]; P = np.clip((CIELO(E, h, w) * (1 - a) + q[..., :3] * a) * 255 + .5, 0, 255).astype(np.uint8)
                else: P[P[..., 3] == 0] = 0
                f = f'{nombre}_{k}_{g}.webp'; Image.fromarray(P).save(f'{salida}/{f}', quality=90 if w > 1500 else 84, method=5, alpha_quality=90); peso += os.path.getsize(f'{salida}/{f}')
            H = halo(E, cam, L[k], k, w // 4, h // 4)
            if H is not None and H.max() > .03: f = f'{nombre}_{k}_haz.webp'; Image.fromarray((np.clip(H, 0, 1) * 255).astype(np.uint8)).save(f'{salida}/{f}', quality=70); peso += os.path.getsize(f'{salida}/{f}'); hz = 1
            else: hz = 0
            D['luces'][k] = dict(capas=capas, haz=hz, tintes=tintes(E, L[k], cam))
    D['capas'] = {g: dict(z=round(res[g][1]['z'], 3), z0=round(res[g][1]['z0'], 3)) for g in O}
    if not armar: json.dump(D, open(f'{salida}/{nombre}.json', 'w'), separators=(',', ':'))
    print(f'{nombre} {w}x{h} {time.time() - t0:.0f}s {peso / 1e6:.2f} MB', O, flush=True)
def velo(E, cam, sel, pared, g, w, h, k):
    D = cam.rayos(w, h); a = lanza(E, g, sel, cam.o, D)[3]; b = lanza(E, 'paredes' + k, pared, cam.o, D)[3]
    if a is None or b is None: return 1.
    m = ((a < 1e5) & (b < a - .004 * a)).reshape(h, w).astype(np.uint8); n = (a < 1e5).reshape(h, w).astype(np.uint8); m = cv2.dilate(m, np.ones((3, 3), np.uint8)) * (1 - n * (1 - m)) if m.any() else m; return 1 - cv2.GaussianBlur(m.astype(np.float32), (0, 0), .6)
def halo(E, cam, L, k, w, h):
    q = getattr(E, 'haces', {}).get(k)
    if q is None: return None
    a = haz(E, cam, L, w, h, q, caja=getattr(E, 'aire', None)); m = np.percentile(a, 99.5); b = np.percentile(a, 12) * .8; return np.clip((a - b) / max(m - b, 1.2), 0, 1) * q.get('fuerza', 1.) if m > .05 else None
def tintes(E, L, cam):       # luz media que recibe cada ancla, para teñir lo que se dibuja encima
    o = {}
    for n, P in E.anclas.items():
        P = np.array(P)
        if len(P) == 4: s, t = [q.ravel() for q in np.meshgrid([.15, .5, .85], [.15, .5, .85])]; Q = P[0] + (P[1] - P[0]) * s[:, None] + (P[3] - P[0]) * t[:, None]; N = np.cross(P[1] - P[0], P[3] - P[0]); N = N / np.linalg.norm(N); N = N if N @ (np.array(cam.o) - P[0]) > 0 else -N
        else: Q = P; N = np.array([0, 0, -1.]) if len(P) == 1 else None
        if N is None: continue
        c = ilumina(E, L, (Q + N * .02).astype(np.float32), np.repeat(N[None], len(Q), 0).astype(np.float32), None, None, False).mean(0); o[n] = [round(float(v), 3) for v in np.clip(c, 0, 1.25)]
    return o
def comunes(T, salida):      # anclas en metros, luz sobre personajes en rejilla y hojas sueltas de puerta y reja
    J = {}
    for n, f in LU.LUGARES.items():
        E, L = f(T); X = np.arange(-8, 8.1, 1.); Z = np.arange(-4, 13.1, 1.); g = np.array([(x, 1.15, z) for z in Z for x in X], np.float32); R = {}
        for k, l in L.items(): c = (ilumina(E, l, g, np.repeat([[0, 0, -1.]], len(g), 0).astype(np.float32), None, None, False) + ilumina(E, {**l, 'luces': [dict(q, amplia=1) for q in l['luces'] if q['t'] != 'sol']}, g, np.repeat([[0, 0, 1.]], len(g), 0).astype(np.float32), None, None, False)) / 2; R[k] = [[int(np.clip(v, 0, 1.2) * 200) for v in q] for q in c]
        J[n] = dict(anclas=E.anclas, rejilla=dict(x0=-8, z0=-4, paso=1, nx=len(X), nz=len(Z), luz=R))
        if n == 'vestibulo':
            luz = dict(amb=('#ffffff', '#ffffff'), sombra='#8A7AA0', luces=[])
            for nom, capa, x0, x1, y1, eje in (('hoja_izq', 'puerta', -1.5, 0, 3.3, 'z'), ('hoja_der', 'puerta', 0, 1.5, 3.3, 'z'), ('reja', 'reja', 5.2, 7.1, 2.55, 'x')):
                w = x1 - x0; far = 400.; c = Camara((x0 + w / 2, y1 / 2, 8.1 - far) if eje == 'z' else (-5.06 + far, y1 / 2, x0 + w / 2), (x0 + w / 2, y1 / 2, 8.1) if eje == 'z' else (-5.06, y1 / 2, x0 + w / 2), 1.); c.W, c.H = 1920, 1920 * y1 / w; c.cy = c.H / 2; c.f = 1920 * far / w / MARGEN; pw = 620; ph = round(pw * y1 / w); q, _ = _hoja(E, c, capa, nom, luz, pw, ph); Image.fromarray(np.clip(q['n'] * 255 + .5, 0, 255).astype(np.uint8)).save(f'{salida}/{nom}.webp', quality=84)
    json.dump(J, open(f'{salida}/mundo.json', 'w'), separators=(',', ':'), ensure_ascii=False); print('mundo.json', os.path.getsize(f'{salida}/mundo.json'))
def _hoja(E, c, capa, nom, luz, w, h): return pinta(E, c, 'h' + nom, E.la == E.capas.index(capa), {'n': luz}, w, h)
def indice(sal):      # pintura/index.js: une los datos y las imágenes que haya
    fs = sorted(os.listdir(sal)); W = [f[:-5] for f in fs if f.endswith('.webp')]; C = {f[:-5]: json.load(open(f'{sal}/{f}')) for f in fs if f.endswith('.json') and f != 'mundo.json'}
    with open(f'{sal}/index.js', 'w') as o:
        o.write('// Lo escribe hornear.py\n' + ''.join(f"import i{i} from './{n}.webp';\n" for i, n in enumerate(W)) + "import MUNDO from './mundo.json';\n" + 'export const IMAGENES = {' + ', '.join(f'{n}: i{i}' for i, n in enumerate(W)) + '};\nexport const CAMARAS = ' + json.dumps(C, separators=(',', ':')) + ';\nexport { MUNDO };\n')
if __name__ == '__main__':
    a = sys.argv[1:]; op = lambda k, d=None: (a.pop(a.index(k) + 1), a.remove(k))[0] if k in a else d; sal = op('--salida', AQUI + '/pintura'); ens = op('--ensayo'); an = op('--ancho'); lz = op('--luces'); T = texturas(); os.makedirs(sal, exist_ok=True)
    if 'comunes' in a: comunes(T, sal); a.remove('comunes'); a or (indice(sal), sys.exit())
    if 'indice' in a: indice(sal); sys.exit()
    N = a or list(CAMARAS); hechas = {}
    for n in sorted(N, key=lambda q: CAMARAS[q][0]):
        l = CAMARAS[n][0]
        if l not in hechas: hechas = {l: LU.LUGARES[l](T)}; print(l, len(hechas[l][0].V), 'triángulos', flush=True)
        hornea(n, T, *hechas[l], sal, int(an) if an else (960 if ens and not n.endswith('v') else 600 if ens else None), lz.split(',') if lz else None, ens)
    if not ens: indice(sal)
