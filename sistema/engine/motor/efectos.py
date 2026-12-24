"""Efectos por cuadro del estilo documental (GUIA_DOCUMENTAL.md, sección 7).

Se declaran en cualquier capa (también en grupos, que hacen de "plano"):
  "fx": [{"tipo": "destello", "t": 0, "n": 7}, {"tipo": "negativo", "t": 1.2}, ...]
t = segundos locales a la capa en que empieza; n = cuadros que dura.

  destello  entra quemado con franja de color y vuelve a normal en n cuadros (7)
  negativo  imagen invertida (1 cuadro)
  barrido   desenfoque horizontal; `px` ancho inicial (120), decrece; `sale`: true → crece
  golpe     desenfoque radial de zoom; `fuerza` 0.25, decrece en n cuadros (6)
"""
import numpy as np
from PIL import Image
from scipy.ndimage import uniform_filter1d

DEF = {'destello': 7, 'negativo': 1, 'barrido': 4, 'golpe': 6}


def _u8(a): return np.clip(a * 255 + 0.5, 0, 255).astype(np.uint8)


def destello(a, k, n):
    f = (1 - k / n) ** 2
    rgb, al = a[..., :3], a[..., 3:]
    d = int(round(a.shape[1] * 0.012 * f))                       # borde de color: rojo y azul se separan
    if d: rgb = np.stack([np.roll(rgb[..., 0], d, 1), rgb[..., 1], np.roll(rgb[..., 2], -d, 1)], -1)
    return np.concatenate([np.clip(rgb * (1 + 3.5 * f) + 0.25 * f * al, 0, al), al], -1)


def negativo(a, k, n):
    return np.concatenate([a[..., 3:] - a[..., :3], a[..., 3:]], -1)


def barrido(a, px):
    px = int(px)
    return a if px < 2 else uniform_filter1d(a, px, axis=1, mode='constant' if a[..., 3].min() < 1 else 'nearest')


def golpe(img, k, n, fuerza):
    s = fuerza * (1 - k / n) ** 1.5; w, h = img.size; acc = None
    for i in range(8):
        z = 1 + s * i / 7; bw, bh = w / z, h / z
        q = np.asarray(img.transform((w, h), Image.AFFINE, (1 / z, 0, (w - bw) / 2, 0, 1 / z, (h - bh) / 2), resample=Image.BILINEAR), np.float32)
        acc = q if acc is None else acc + q
    return Image.fromarray((acc / 8 + 0.5).astype(np.uint8), 'RGBa')


def activos(c, tl, fps):
    out = []
    for e in c.get('fx', ()):
        n = e.get('n', DEF[e['tipo']]); k = int(round((tl - e.get('t', 0)) * fps))
        if 0 <= k < n: out.append((e, k, n))
    return out


def aplicar(img, lista, esc_px):
    """img PIL 'RGBa'; esc_px = píxeles de raster por píxel de 1080. Devuelve otra imagen 'RGBa'."""
    for e, k, n in lista:
        t = e['tipo']
        if t == 'golpe': img = golpe(img, k, n, e.get('fuerza', 0.25)); continue
        if t == 'barrido':
            u = (k + 1) / n if e.get('sale') else 1 - k / n
            px = e.get('px', 120) * esc_px * u
            m = int(px / 2) + 1
            if e.get('margen'):                                  # texto: sitio para que el desenfoque no se corte
                g = Image.new('RGBa', (img.size[0] + 2 * m, img.size[1]), (0, 0, 0, 0)); g.paste(img, (m, 0)); img = g
        a = np.asarray(img, np.float32) / 255
        a = destello(a, k, n) if t == 'destello' else negativo(a, k, n) if t == 'negativo' else barrido(a, px)
        img = Image.fromarray(_u8(a), 'RGBa')
    return img
