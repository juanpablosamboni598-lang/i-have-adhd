#!/usr/bin/env python3
"""Biblioteca visual: búsqueda y descarga legal de Pixabay y Pexels, organizada por escena.

Solo usa las API oficiales:
  Pixabay  https://pixabay.com/api/docs/   (clave en PIXABAY_KEY / PIXABAY_API_KEY, va en la URL)
  Pexels   https://www.pexels.com/api/documentation/  (clave en PEXELS_API_KEY, cabecera Authorization)
Licencias: Pixabay Content License / Pexels License (uso libre, sin atribución obligatoria; se registra igual).

CLI:
  python3 stock.py buscar "lluvia ventana noche" --tipo video --fuente todas --n 8
  python3 stock.py bajar pixabay:video:12345 --proyecto frio29 --escena 1 --cat VIDEOS
  python3 stock.py escenas guion.txt
  python3 stock.py resumen frio29
"""
import csv, hashlib, json, math, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(os.environ.get('PROYECTOS_DIR', '/home/user/tiktok-marcas/PROYECTOS'))
CATS = ('FONDOS', 'IMAGENES', 'VIDEOS', 'OVERLAYS')
UA = 'stock-library/1.0'
LIC = {'pixabay': ('Pixabay Content License', 'https://pixabay.com/service/license-summary/'),
       'pexels': ('Pexels License', 'https://www.pexels.com/license/')}


class StockError(Exception):
    pass


def _get(url, headers=None, timeout=30):
    req = urllib.request.Request(url, headers={'User-Agent': UA, **(headers or {})})
    host = urllib.parse.urlparse(url).hostname
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        if e.code in (401, 403):
            raise StockError(f'{host}: clave inválida o ausente ({e.code})')
        if e.code == 429:
            raise StockError(f'{host}: límite de peticiones alcanzado, espera y reintenta')
        raise StockError(f'{host}: HTTP {e.code}')
    except urllib.error.URLError as e:
        raise StockError(f'{host}: sin conexión ({e.reason})')


# ---------------- Pixabay ----------------
def _pixabay_key():
    k = os.environ.get('PIXABAY_KEY') or os.environ.get('PIXABAY_API_KEY')
    if not k:
        raise StockError('Falta PIXABAY_KEY')
    return k


def _norm_pixabay(h, kind):
    base = dict(source='pixabay', id=str(h['id']), page_url=h.get('pageURL'), author=h.get('user'),
                author_url=f"https://pixabay.com/users/{h.get('user')}-{h.get('user_id')}/",
                tags=h.get('tags', ''), likes=h.get('likes', 0), downloads=h.get('downloads', 0))
    if kind == 'video':
        vs = h.get('videos', {})
        files = [dict(quality=q, url=v['url'], width=v.get('width', 0), height=v.get('height', 0), ext='mp4')
                 for q, v in vs.items() if v.get('url')]
        best = max(files, key=lambda f: f['width'] * f['height'], default=None)
        if not best:
            return None
        return dict(base, kind='video', duration=h.get('duration'), width=best['width'], height=best['height'],
                    preview=vs.get('tiny', {}).get('thumbnail') or vs.get('small', {}).get('thumbnail'),
                    download_url=best['url'], ext='mp4', files=files)
    url_ = h.get('largeImageURL') or h.get('webformatURL')
    return dict(base, kind='photo', width=h.get('imageWidth'), height=h.get('imageHeight'),
                preview=h.get('previewURL'), download_url=url_,
                ext=os.path.splitext(urllib.parse.urlparse(url_).path)[1].lstrip('.') or 'jpg',
                note='Por API Pixabay entrega hasta 1280 px (largeImageURL); el original completo requiere acceso aprobado.')


def pixabay(query, kind='photo', orientation='vertical', n=20):
    p = {'key': _pixabay_key(), 'q': query[:100], 'per_page': max(3, min(n, 200)), 'safesearch': 'true'}
    if kind == 'video':
        url = 'https://pixabay.com/api/videos/?' + urllib.parse.urlencode(p)
    else:
        p.update(image_type='photo' if kind == 'photo' else kind, orientation=orientation)
        url = 'https://pixabay.com/api/?' + urllib.parse.urlencode(p)
    return [x for x in (_norm_pixabay(h, kind) for h in _get(url).get('hits', [])) if x]


# ---------------- Pexels ----------------
def _pexels_headers():
    k = os.environ.get('PEXELS_API_KEY')
    return {'Authorization': k} if k else {}       # sin variable: el proxy del entorno puede inyectar la clave


def _norm_pexels_video(v):
    files = [dict(quality=f.get('quality'), url=f['link'], width=f.get('width') or 0, height=f.get('height') or 0,
                  ext=(f.get('file_type') or 'video/mp4').split('/')[-1]) for f in v.get('video_files', [])]
    files = [f for f in files if f['ext'] in ('mp4', 'quicktime', 'webm')]
    ok = [f for f in files if max(f['width'], f['height']) <= 3840] or files       # sin pasar de 4K
    best = max(ok, key=lambda f: f['width'] * f['height'], default=None)
    if not best:
        return None
    return dict(source='pexels', id=str(v['id']), kind='video', page_url=v.get('url'),
                author=v.get('user', {}).get('name'), author_url=v.get('user', {}).get('url'),
                duration=v.get('duration'), width=best['width'], height=best['height'], preview=v.get('image'),
                download_url=best['url'], ext='mp4', files=files, tags='', likes=0, downloads=0)


def _norm_pexels_photo(ph):
    src = ph.get('src', {})
    return dict(source='pexels', id=str(ph['id']), kind='photo', page_url=ph.get('url'),
                author=ph.get('photographer'), author_url=ph.get('photographer_url'),
                width=ph.get('width'), height=ph.get('height'), preview=src.get('tiny') or src.get('small'),
                download_url=src.get('original'), ext='jpg', tags=ph.get('alt', ''),
                avg_color=ph.get('avg_color'), likes=0, downloads=0)


def pexels(query, kind='photo', orientation='vertical', n=20):
    ori = {'vertical': 'portrait', 'horizontal': 'landscape'}.get(orientation, orientation)
    p = {'query': query, 'per_page': max(1, min(n, 80))}
    if ori in ('portrait', 'landscape', 'square'):
        p['orientation'] = ori
    if kind == 'video':
        data = _get('https://api.pexels.com/videos/search?' + urllib.parse.urlencode(p), _pexels_headers())
        return [x for x in map(_norm_pexels_video, data.get('videos', [])) if x]
    data = _get('https://api.pexels.com/v1/search?' + urllib.parse.urlencode(p), _pexels_headers())
    return [_norm_pexels_photo(ph) for ph in data.get('photos', [])]


# ---------------- ranking ----------------
def _score(it, want_vertical=True, mood=None):
    w, h = it.get('width') or 1, it.get('height') or 1
    s = min(math.log2(max(w * h, 1)) - 18, 5)                          # resolución (1080p ≈ 3)
    ratio = h / w
    if want_vertical:
        s += 2.0 if ratio >= 1.2 else (0.8 if ratio >= 0.9 else 0)      # recortar horizontal a 9:16 pierde calidad
    if it['kind'] == 'video':
        d = it.get('duration') or 0
        s += 1.0 if 5 <= d <= 25 else (0.3 if d > 25 else -1)
    pop = (it.get('likes') or 0) + (it.get('downloads') or 0) / 50
    s += min(math.log10(pop + 1), 2) * 0.6
    if mood == 'oscuro' and it.get('avg_color'):                       # Pexels da el color medio
        c = it['avg_color'].lstrip('#')
        s += (0.5 - sum(int(c[i:i + 2], 16) for i in (0, 2, 4)) / 765) * 3
    return round(s, 2)


def search(query, kind='photo', source='todas', orientation='vertical', n=10, mood=None):
    """Busca en las fuentes, puntúa por calidad/encaje y reparte autores (no devuelve sin más los primeros)."""
    res, errors = [], {}
    for s in (['pixabay', 'pexels'] if source in ('todas', 'all') else [source]):
        try:
            res += (pixabay if s == 'pixabay' else pexels)(query, kind, orientation, n=min(max(n * 3, 30), 80))
        except StockError as e:
            errors[s] = str(e)
    for it in res:
        it['score'] = _score(it, orientation == 'vertical', mood)
        it['ref'] = f"{it['source']}:{it['kind']}:{it['id']}"
        it['license'], it['license_url'] = LIC[it['source']]
    res.sort(key=lambda x: -x['score'])
    picked, authors = [], {}
    for it in res:                                                     # máx. 2 por autor
        a = (it['source'], it.get('author'))
        if authors.get(a, 0) >= 2:
            continue
        authors[a] = authors.get(a, 0) + 1
        picked.append({k: v for k, v in it.items() if k != 'files'})
        if len(picked) >= n:
            break
    return {'query': query, 'kind': kind, 'found': len(res), 'results': picked, 'errors': errors}


def get_item(ref):
    try:
        src, kind, id_ = ref.split(':')
    except ValueError:
        raise StockError(f'ref inválida: {ref} (formato fuente:tipo:id)')
    if src == 'pixabay':
        url = ('https://pixabay.com/api/videos/?' if kind == 'video' else 'https://pixabay.com/api/?') + \
              urllib.parse.urlencode({'key': _pixabay_key(), 'id': id_})
        hits = _get(url).get('hits', [])
        it = _norm_pixabay(hits[0], kind) if hits else None
    elif src == 'pexels':
        if kind == 'video':
            it = _norm_pexels_video(_get(f'https://api.pexels.com/videos/videos/{id_}', _pexels_headers()))
        else:
            it = _norm_pexels_photo(_get(f'https://api.pexels.com/v1/photos/{id_}', _pexels_headers()))
    else:
        raise StockError(f'fuente desconocida: {src}')
    if not it:
        raise StockError(f'{ref} no existe')
    return it


# ---------------- proyecto / descarga ----------------
def ensure_project(project, scenes=1):
    if not re.fullmatch(r'[\w.-]+', project):
        raise StockError('nombre de proyecto inválido (solo letras, números, - _ .)')
    pr = ROOT / project
    for i in range(1, int(scenes) + 1):
        for c in CATS:
            (pr / f'ESCENA_{i:02d}' / c).mkdir(parents=True, exist_ok=True)
    (pr / 'FUENTES_Y_LICENCIAS').mkdir(parents=True, exist_ok=True)
    return pr


def _index(pr):
    f = pr / 'FUENTES_Y_LICENCIAS' / 'indice.json'
    return (json.loads(f.read_text()) if f.exists() else {'items': {}, 'sha1': {}}), f


def _sha1(path):
    h = hashlib.sha1()
    with open(path, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def thumbnail(path, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    for ss in ((['-ss', '1'] if path.suffix.lower() in ('.mp4', '.mov', '.webm') else []), []):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *ss, '-i', str(path), '-frames:v', '1', '-vf', 'scale=270:-2',
                        '-update', '1', str(out)], stdin=subprocess.DEVNULL, capture_output=True)
        if out.exists():
            return out
    return None


def download(ref, project, scene, category=None, note=''):
    """Descarga a PROYECTOS/<project>/ESCENA_xx/<cat>/, sin duplicados (ref y sha1), y registra fuente/autor/licencia."""
    scene = int(scene)
    it = get_item(ref)
    category = (category or ('VIDEOS' if it['kind'] == 'video' else 'IMAGENES')).upper()
    if category not in CATS:
        raise StockError(f'categoría inválida: {category} (usa {", ".join(CATS)})')
    pr = ensure_project(project, scene)
    idx, idx_f = _index(pr)
    if ref in idx['items']:
        return dict(idx['items'][ref], duplicate=True)
    dest = pr / f'ESCENA_{scene:02d}' / category / f"{it['source']}_{it['kind']}_{it['id']}.{it['ext']}"
    tmp = dest.with_name(dest.name + '.part')
    req = urllib.request.Request(it['download_url'], headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=180) as r, open(tmp, 'wb') as fh:
        for b in iter(lambda: r.read(1 << 20), b''):
            fh.write(b)
    sha = _sha1(tmp)
    if sha in idx['sha1']:                                             # mismo archivo bajo otra ref
        tmp.unlink()
        return dict(idx['items'][idx['sha1'][sha]], duplicate=True)
    tmp.rename(dest)
    th = thumbnail(dest, pr / f'ESCENA_{scene:02d}' / '_miniaturas' / (dest.stem + '.jpg'))
    if it['kind'] == 'photo':                                         # resolución real del archivo bajado
        try:
            from PIL import Image
            with Image.open(dest) as im:
                it['width'], it['height'] = im.size
        except Exception:
            pass
    rec = dict(ref=ref, file=str(dest.relative_to(pr)), thumbnail=str(th.relative_to(pr)) if th else None,
               source=it['source'], kind=it['kind'], id=it['id'], author=it.get('author'), author_url=it.get('author_url'),
               page_url=it.get('page_url'), license=LIC[it['source']][0], license_url=LIC[it['source']][1],
               width=it.get('width'), height=it.get('height'), duration=it.get('duration'), scene=scene,
               category=category, sha1=sha, bytes=dest.stat().st_size, downloaded=time.strftime('%Y-%m-%d %H:%M'),
               note=note)
    idx['items'][ref] = rec; idx['sha1'][sha] = ref
    idx_f.write_text(json.dumps(idx, ensure_ascii=False, indent=1))
    csv_f = pr / 'FUENTES_Y_LICENCIAS' / 'fuentes.csv'
    new = not csv_f.exists()
    with open(csv_f, 'a', newline='') as fh:
        wr = csv.writer(fh)
        if new:
            wr.writerow(['escena', 'categoria', 'archivo', 'fuente', 'autor', 'url_autor', 'pagina_original',
                         'licencia', 'url_licencia', 'resolucion', 'fecha'])
        wr.writerow([scene, category, rec['file'], it['source'], rec['author'], rec['author_url'], rec['page_url'],
                     rec['license'], rec['license_url'], f"{rec['width']}x{rec['height']}", rec['downloaded']])
    lines = ['# Fuentes y licencias', '']
    for r in sorted(idx['items'].values(), key=lambda r: (r['scene'], r['file'])):
        lines.append(f"- Escena {r['scene']:02d} · {r['file']} — {r['author']} en {r['source'].capitalize()} "
                     f"({r['page_url']}) · {r['license']}")
    (pr / 'FUENTES_Y_LICENCIAS' / 'CREDITOS.md').write_text('\n'.join(lines) + '\n')
    return rec


def project_summary(project):
    pr = ROOT / project
    if not pr.exists():
        raise StockError(f'no existe el proyecto {project}')
    idx, _ = _index(pr)
    by = {}
    for r in idx['items'].values():
        by.setdefault(f"ESCENA_{r['scene']:02d}", {}).setdefault(r['category'], []).append(r['file'])
    return {'project': project, 'path': str(pr), 'total': len(idx['items']), 'scenes': by}


def split_scenes(script, max_words=28):
    """Divide un guion en escenas por párrafos y, si son largos, por frases."""
    out = []
    for para in [p.strip() for p in re.split(r'\n\s*\n', script) if p.strip()]:
        cur = []
        for s in re.split(r'(?<=[.!?…])\s+', para):
            if cur and len(' '.join(cur + [s]).split()) > max_words:
                out.append(' '.join(cur)); cur = []
            cur.append(s)
        if cur:
            out.append(' '.join(cur))
    return [{'scene': i + 1, 'text': t, 'words': len(t.split()), 'approx_seconds': round(len(t.split()) / 2.6, 1)}
            for i, t in enumerate(out)]


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest='cmd', required=True)
    b = sp.add_parser('buscar'); b.add_argument('q'); b.add_argument('--tipo', default='photo')
    b.add_argument('--fuente', default='todas'); b.add_argument('--n', type=int, default=8)
    b.add_argument('--mood'); b.add_argument('--orientacion', default='vertical')
    d = sp.add_parser('bajar'); d.add_argument('ref'); d.add_argument('--proyecto', required=True)
    d.add_argument('--escena', type=int, required=True); d.add_argument('--cat')
    e = sp.add_parser('escenas'); e.add_argument('archivo')
    r = sp.add_parser('resumen'); r.add_argument('proyecto')
    a = ap.parse_args()
    try:
        if a.cmd == 'buscar':
            out = search(a.q, a.tipo, a.fuente, a.orientacion, a.n, a.mood)
        elif a.cmd == 'bajar':
            out = download(a.ref, a.proyecto, a.escena, a.cat)
        elif a.cmd == 'escenas':
            out = split_scenes(open(a.archivo).read())
        else:
            out = project_summary(a.proyecto)
        print(json.dumps(out, ensure_ascii=False, indent=1))
    except StockError as ex:
        print('ERROR:', ex, file=sys.stderr); sys.exit(1)
