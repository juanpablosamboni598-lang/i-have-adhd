# Fondos ya desenfocados y pequeños (715 px): ahorran el filtro de desenfoque en cada cuadro. python borrosos.py [CAMARA…]  (después de hornear.py)
import sys, os, json, glob, numpy as np, cv2
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(A, '../fondos/pintura'); S = os.path.join(A, 'borrosos'); os.makedirs(S, exist_ok=True)
# mismo valor que TAM en camara.js; las de detalle no tienen personaje en foco: todo va borroso
B = dict(V5i=7, V5d=7, R5i=7, R5d=7, D4i=7, D4d=7, O3i=7, O3d=7, C4i=7, C4d=7, B3=6, V4=4.5, R3=2.5, O2=3, D7=3, C2=3, V8=6, R8=4, D6=5, B4=3); TODO = {'V8', 'R8', 'D6', 'B4'}; q = sys.argv[1:] or list(B); peso = 0
for c in q:
    J = json.load(open(f'{P}/{c}.json'))
    for l, d in J['luces'].items():
        for g in d['capas']:
            D = max(J['capas'][g]['z'], J['foco']) if g == 'suelo' else J['capas'][g]['z']; b = B[c] * (1 if c in TODO else min(1, abs(D - J['foco']) / max(1, J['foco']) * 1.3))
            if b <= .6: continue
            im = np.asarray(Image.open(f'{P}/{c}_{l}_{g}.webp').convert('RGBA')).astype(np.float32) / 255; w, h = 715, round(715 * im.shape[0] / im.shape[1]); im[..., :3] *= im[..., 3:]; r = 715 / (J['w'] * J['margen'])
            im = cv2.GaussianBlur(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA), (0, 0), max(.4, b * r), borderType=cv2.BORDER_REPLICATE); a = im[..., 3:]; im[..., :3] = np.where(a > .002, im[..., :3] / np.maximum(a, .002), 0)
            f = f'{S}/{c}_{l}_{g}.webp'; Image.fromarray((np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)).save(f, quality=88, method=5, alpha_quality=95); peso += os.path.getsize(f)
# haz de luz ya teñido y con transparencia: evita dos mezclas a pantalla completa
import re
AIRE = {k: v for k, v in re.findall(r"(\w+): \{ base: '\w+'.*?aire: '(#\w+)'", open(os.path.join(A, '../fondos/Fondo.jsx')).read())}
for f in glob.glob(P + '/*_haz.webp'):
    n = os.path.basename(f)[:-5]; l = '_'.join(n.split('_')[1:-1]); g = np.asarray(Image.open(f).convert('L')); c = [int(AIRE[l][i:i + 2], 16) for i in (1, 3, 5)]; o = np.dstack([np.full_like(g, v) for v in c] + [g]); Image.fromarray(o).save(f'{S}/{n}.webp', quality=80, method=5, alpha_quality=85, exact=True); peso += os.path.getsize(f'{S}/{n}.webp')
fs = sorted(glob.glob(S + '/*.webp')); open(S + '/index.js', 'w').write('// Lo escribe borrosos.py\n' + ''.join(f"import b{i} from './{os.path.basename(f)}';\n" for i, f in enumerate(fs)) + 'export const BORROSAS = {' + ', '.join(f"{os.path.basename(f)[:-5]}: [b{i}, {B.get(os.path.basename(f).split('_')[0], 0) if not f.endswith('_haz.webp') else 0}]" for i, f in enumerate(fs)) + '};\n'); print(len(fs), 'imágenes', round(peso / 1e6, 1), 'MB')
