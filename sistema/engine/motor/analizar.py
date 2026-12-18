#!/usr/bin/env python3
"""M1 · Analizador de referencias audiovisuales (numpy + ffmpeg, sin OpenCV).

Uso:
  python3 analizar.py video.mp4 [-o salida.json] [--hoja hoja.png]
  python3 analizar.py --tabla a.json b.json ...      # compara varios análisis

Mide por video: cortes, duración de planos, flashes, eventos visuales dentro de
un plano (elementos que aparecen sin corte), movimiento de cámara (paneo y zoom),
movimiento interno, planos quietos, área activa del cuadro y audio (LUFS, LRA).
"""
import json, math, subprocess, sys, argparse
import numpy as np

AW = 180                                     # ancho de análisis
CUT_T = 0.30                                 # umbral absoluto de corte
EV_T = 0.07                                  # umbral de evento visual (sin corte)


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                          'stream=width,height,r_frame_rate:format=duration', '-of', 'json', path],
                         capture_output=True, text=True, check=True).stdout
    j = json.loads(out); s = j['streams'][0]; n, d = s['r_frame_rate'].split('/')
    return s['width'], s['height'], float(n) / float(d), float(j['format']['duration'])


def leer(path, w, h, fps_max=30):
    ah = int(round(AW * h / w / 2)) * 2
    _, _, fps, _ = probe(path); fps = min(fps, fps_max)
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'fps={fps},scale={AW}:{ah}:flags=area',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    fr = np.frombuffer(p, np.uint8).reshape(-1, ah, AW, 3)
    return fr, fps


def hist(f):
    q = (f >> 6).astype(np.int32)                        # 4 niveles por canal → 64 bins
    idx = q[..., 0] * 16 + q[..., 1] * 4 + q[..., 2]
    hh = np.bincount(idx.ravel(), minlength=64).astype(np.float32)
    return hh / hh.sum()


def dist(a, b, ha, hb):
    """Distancia 0..1 entre dos cuadros: mitad histograma, mitad diferencia de píxel."""
    dh = 0.5 * np.abs(ha - hb).sum()
    dp = np.abs(a.astype(np.float32) - b.astype(np.float32)).mean() / 255.0
    return 0.5 * dh + 0.5 * min(dp * 2.5, 1.0)


_WIN = {}
def fase(a, b):
    """Desplazamiento (dx, dy) entre dos grises por correlación de fase."""
    h, w = a.shape
    if (h, w) not in _WIN: _WIN[(h, w)] = np.outer(np.hanning(h), np.hanning(w)).astype(np.float32)
    win = _WIN[(h, w)]
    A = np.fft.rfft2(a * win); B = np.fft.rfft2(b * win)
    R = A * np.conj(B); R /= np.abs(R) + 1e-6
    r = np.fft.irfft2(R, s=(h, w)); i = np.unravel_index(np.argmax(r), r.shape)
    dy, dx = i[0], i[1]
    if dy > h // 2: dy -= h
    if dx > w // 2: dx -= w
    return float(dx), float(dy), float(r.max())


def escala(a, b):
    """Zoom de b respecto de a (centro). >1 = acercamiento. Bilineal, rejilla fina."""
    from scipy.ndimage import map_coordinates
    h, w = a.shape; best = (1e9, 1.0)
    ch, cw = int(h * 0.7), int(w * 0.7); y0, x0 = (h - ch) // 2, (w - cw) // 2
    ref = a[y0:y0 + ch, x0:x0 + cw]
    gy, gx = np.mgrid[0:ch, 0:cw].astype(np.float32); gy -= ch / 2; gx -= cw / 2
    for s in np.arange(0.90, 1.1001, 0.005):
        smp = map_coordinates(b, [gy * s + h / 2, gx * s + w / 2], order=1, mode='nearest')
        e = np.abs(smp - ref).mean()
        if e < best[0]: best = (e, float(s))
    return best[1], best[0]


def frac_cambio(a, b):
    """Fracción del área con contenido que cambia fuerte (>28 niveles) entre a y b."""
    fa = a.astype(np.float32); fb = b.astype(np.float32)
    ga = fa.mean(2); gb = fb.mean(2)
    ch = np.abs(fa - fb).max(2) > 28                          # por canal: rojo→verde cuenta aunque el gris sea igual
    act = (np.abs(ga - np.median(ga[:3])) > 8) | (np.abs(gb - np.median(gb[:3])) > 8)
    rows = np.where(act.any(1))[0]; cols = np.where(act.any(0))[0]
    if len(rows) == 0: return float(ch.mean())
    box = ch[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]
    return float(box.mean())


def area_activa(f):
    """Fracción del cuadro con contenido (fuera de bordes lisos negros/blancos) y color de fondo."""
    g = f.astype(np.float32).mean(2)
    rs = g.std(1); cs = g.std(0)
    rows = np.where(rs > 6)[0]; cols = np.where(cs > 6)[0]
    if len(rows) == 0 or len(cols) == 0: return 0.0, float(g.mean())
    a = (rows[-1] - rows[0] + 1) * (cols[-1] - cols[0] + 1) / g.size
    borde = np.concatenate([g[:3].ravel(), g[-3:].ravel()]).mean()
    return float(a), float(borde)


def analizar(path):
    w, h, fps0, dur = probe(path)
    fr, fps = leer(path, w, h)
    n = len(fr); gray = fr.astype(np.float32).mean(3)
    H = [hist(f) for f in fr]
    d = np.array([dist(fr[i - 1], fr[i], H[i - 1], H[i]) for i in range(1, n)])   # d[i-1] = cambio entre i-1 e i
    # --- cortes con supresión de flashes ---
    cortes, flashes, eventos = [], [], []
    med = np.median(d) if len(d) else 0
    i = 1
    while i < n:
        s = d[i - 1]
        local = np.median(d[max(0, i - 8):i + 7]) if len(d) else 0
        es_corte = (s > CUT_T or (s > 0.16 and s > 5 * max(local, 0.01))) and frac_cambio(fr[i - 1], fr[i]) > 0.5
        if es_corte:
            # ¿vuelve al cuadro anterior en 1-2 cuadros? → flash, no corte
            fl = False
            for k in (1, 2):
                if i + k < n and dist(fr[i - 1], fr[i + k], H[i - 1], H[i + k]) < 0.12: fl = True; break
            if fl: flashes.append(round(i / fps, 3)); i += 3; continue
            if not cortes or i - cortes[-1] >= 3: cortes.append(i)
        elif s > max(EV_T, 3 * local) and (i == 1 or s >= d[i - 2]) and (i >= len(d) or s >= d[i]):
            eventos.append(i)
        i += 1
    bordes = [0] + cortes + [n]
    planos = []
    for a, b in zip(bordes[:-1], bordes[1:]):
        if b - a < 1: continue
        dxs, dys, zs, res = [], [], [], []
        for j in range(a + 1, b, 1):
            dx, dy, _ = fase(gray[j - 1], gray[j]); dxs.append(dx); dys.append(dy)
        st = 4                                                     # zoom medido cada 4 cuadros (zoom lento = sub-píxel por cuadro)
        for j in range(a, b - 1, st):
            k = min(j + st, b - 1)
            sc, e = escala(gray[j], gray[k]); zs.append(math.log(sc)); res.append(e / max(k - j, 1))
        T = (b - a) / fps
        pan = float(np.hypot(np.sum(dxs), np.sum(dys)) / AW / max(T, 1e-3)) if dxs else 0.0      # anchos de cuadro por segundo
        zoom = float(abs(np.sum(zs)) / max(T, 1e-3)) if zs else 0.0                               # log-escala por segundo
        resid = float(np.mean(res)) if res else 0.0                                               # cambio interno (0-255)
        ev = [e for e in eventos if a < e < b]
        aa, fondo = area_activa(fr[(a + b) // 2])
        quieto = pan < 0.02 and zoom < 0.015 and resid < 1.5 and not ev
        planos.append({'t0': round(a / fps, 3), 't1': round(b / fps, 3), 'dur': round(T, 3),
                       'pan': round(pan, 4), 'zoom': round(zoom, 4), 'interno': round(resid, 2),
                       'eventos': len(ev), 'area': round(aa, 3), 'fondo': round(fondo, 1), 'quieto': quieto})
    durs = np.array([p['dur'] for p in planos])
    # tramos sin cambio visible (ni corte ni evento ni movimiento) más largos que 1.5 s
    quietos = [p for p in planos if p['quieto'] and p['dur'] > 1.5]
    cambios = len(cortes) + len(eventos)
    au = audio(path)
    res = {
        'archivo': path, 'ancho': w, 'alto': h, 'fps': round(fps0, 3), 'dur': round(dur, 2),
        'resumen': {
            'planos': len(planos), 'cortes': len(cortes), 'cortes_por_s': round(len(cortes) / dur, 2),
            'plano_mediana': round(float(np.median(durs)), 2), 'plano_p10': round(float(np.percentile(durs, 10)), 2),
            'plano_p90': round(float(np.percentile(durs, 90)), 2),
            'eventos': len(eventos), 'cambios_por_s': round(cambios / dur, 2), 'flashes': len(flashes),
            'pct_con_movimiento': round(float(sum(p['dur'] for p in planos if not p['quieto']) / max(durs.sum(), 1e-3)), 2),
            'quietos_mas_1_5s': len(quietos),
            'pan_medio': round(float(np.average([p['pan'] for p in planos], weights=durs)), 3),
            'zoom_medio': round(float(np.average([p['zoom'] for p in planos], weights=durs)), 3),
            'area_activa_media': round(float(np.average([p['area'] for p in planos], weights=durs)), 2),
            **au},
        'cortes_s': [round(c / fps, 3) for c in cortes], 'eventos_s': [round(e / fps, 3) for e in eventos],
        'flashes_s': flashes, 'planos': planos}
    return res, fr, fps


def audio(path):
    r = subprocess.run(['ffmpeg', '-nostats', '-i', path, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    if 'Summary' not in r: return {'lufs': None, 'lra': None}
    s = r[r.rfind('Summary'):]
    def val(k):
        for line in s.splitlines():
            if line.strip().startswith(k + ':'): return float(line.split(':')[1].split()[0])
    return {'lufs': val('I'), 'lra': val('LRA')}


def hoja(res, fr, fps, out, cols=10):
    from PIL import Image, ImageDraw
    pl = res['planos']; th_w = 120; th_h = int(th_w * fr.shape[1] / fr.shape[2])
    rows = math.ceil(len(pl) / cols); head = 120
    W = cols * (th_w + 6) + 6; Hh = head + rows * (th_h + 34) + 6
    im = Image.new('RGB', (W, Hh), (24, 24, 26)); d = ImageDraw.Draw(im)
    r = res['resumen']
    d.text((8, 8), res['archivo'].split('/')[-1], fill=(255, 255, 255))
    lines = [f"planos {r['planos']}  mediana {r['plano_mediana']}s  p10 {r['plano_p10']}  p90 {r['plano_p90']}  cortes/s {r['cortes_por_s']}",
             f"eventos {r['eventos']}  cambios/s {r['cambios_por_s']}  flashes {r['flashes']}  con movimiento {int(r['pct_con_movimiento']*100)}%  quietos>1.5s {r['quietos_mas_1_5s']}",
             f"pan {r['pan_medio']}  zoom {r['zoom_medio']}  area activa {r['area_activa_media']}  LUFS {r['lufs']}  LRA {r['lra']}"]
    for k, t in enumerate(lines): d.text((8, 30 + k * 22), t, fill=(200, 210, 230))
    for k, p in enumerate(pl):
        x = 6 + (k % cols) * (th_w + 6); y = head + (k // cols) * (th_h + 34)
        f = fr[min(int((p['t0'] + p['t1']) / 2 * fps), len(fr) - 1)]
        im.paste(Image.fromarray(f).resize((th_w, th_h)), (x, y))
        mv = min(1.0, p['pan'] * 8 + p['zoom'] * 10 + p['interno'] / 12 + 0.25 * p['eventos'])
        col = (220, 70, 60) if p['quieto'] else (80, 200, 120)
        d.rectangle([x, y + th_h + 2, x + int(th_w * max(mv, 0.05)), y + th_h + 8], fill=col)
        d.text((x, y + th_h + 12), f"{p['t0']:.1f}s  {p['dur']:.2f}" + (f"  +{p['eventos']}" if p['eventos'] else ''), fill=(230, 230, 230))
    im.save(out)


def tabla(paths):
    keys = ['dur', 'planos', 'plano_mediana', 'plano_p10', 'plano_p90', 'cortes_por_s', 'cambios_por_s', 'eventos', 'flashes',
            'pct_con_movimiento', 'quietos_mas_1_5s', 'pan_medio', 'zoom_medio', 'area_activa_media', 'lufs', 'lra']
    J = [json.load(open(p)) for p in paths]
    names = [j['archivo'].split('/')[-1] for j in J]
    print('| métrica | ' + ' | '.join(names) + ' |'); print('|---' * (len(J) + 1) + '|')
    for k in keys:
        print(f'| {k} | ' + ' | '.join(str(j['dur'] if k == 'dur' else j['resumen'].get(k)) for j in J) + ' |')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('video', nargs='*'); ap.add_argument('-o'); ap.add_argument('--hoja')
    ap.add_argument('--tabla', nargs='+')
    a = ap.parse_args()
    if a.tabla: tabla(a.tabla); sys.exit()
    res, fr, fps = analizar(a.video[0])
    js = json.dumps(res, ensure_ascii=False, indent=1)
    if a.o: open(a.o, 'w').write(js)
    else: print(json.dumps(res['resumen'], ensure_ascii=False, indent=1))
    if a.hoja: hoja(res, fr, fps, a.hoja)
