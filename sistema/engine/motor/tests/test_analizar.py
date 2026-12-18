"""Prueba real del analizador: genera un video con respuestas conocidas y verifica lo que detecta."""
import os, sys, subprocess, tempfile, unittest
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import analizar

FPS, W, H = 30, 360, 640


def textura(seed, tint, w=W, h=H):
    rng = np.random.default_rng(seed)
    base = rng.random((h // 8, w // 8, 3)) * 255
    im = Image.fromarray(base.astype(np.uint8)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2))
    a = np.asarray(im).astype(np.float32) * 0.6 + np.array(tint, np.float32) * 0.4
    return np.clip(a, 0, 255).astype(np.uint8)


def construir(path):
    fr = []
    a = textura(1, (200, 40, 40));   fr += [a] * 15                                     # A 0.5 s quieto corto
    big = textura(2, (40, 200, 60), w=W * 2)
    fr += [big[:, 4 * k:4 * k + W] for k in range(24)]                                   # B 0.8 s paneo 4 px/cuadro
    c = textura(3, (40, 60, 220));   fr += [c] * 60                                     # C 2.0 s quieto largo
    dimg = Image.fromarray(textura(4, (220, 200, 40)))
    for k in range(36):                                                                  # D 1.2 s zoom
        s = 1 + 0.008 * k; cw, ch = W / s, H / s
        fr.append(np.asarray(dimg.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))))
    e = textura(5, (200, 60, 200)); seg = [e] * 30; seg[15] = np.full_like(e, 255); fr += seg   # E 1.0 s con flash
    f = textura(6, (60, 200, 200)); g = f.copy(); g[200:440, 60:300] = (250, 250, 250)
    fr += [f] * 15 + [g] * 15                                                            # F 1.0 s, aparece un elemento
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    p.stdin.write(np.stack(fr).tobytes()); p.stdin.close(); p.wait()


class TestAnalizador(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dir = tempfile.mkdtemp(); cls.path = os.path.join(cls.dir, 'sintetico.mp4')
        construir(cls.path); cls.res, cls.fr, cls.fps = analizar.analizar(cls.path)
        analizar.hoja(cls.res, cls.fr, cls.fps, os.path.join(os.path.dirname(__file__), 'hoja_sintetico.png'))

    def test_cortes(self):
        esperado = [0.5, 1.3, 3.3, 4.5, 5.5]
        got = self.res['cortes_s']
        self.assertEqual(len(got), len(esperado), got)
        for g, e in zip(got, esperado): self.assertLessEqual(abs(g - e), 1 / FPS + 1e-6, (got, esperado))

    def test_flash_no_es_corte(self):
        self.assertEqual(len(self.res['flashes_s']), 1, self.res['flashes_s'])
        self.assertAlmostEqual(self.res['flashes_s'][0], 5.0, delta=2 / FPS)

    def test_quieto_largo(self):
        pl = self.res['planos']
        self.assertTrue(pl[2]['quieto'] and pl[2]['dur'] > 1.5, pl[2])
        self.assertEqual(self.res['resumen']['quietos_mas_1_5s'], 1)

    def test_paneo(self):
        b = self.res['planos'][1]                                  # 4 px/cuadro *30 / 360 px = 0.333 anchos/s
        self.assertAlmostEqual(b['pan'], 4 * FPS / W, delta=0.05, msg=b)
        self.assertFalse(b['quieto'])

    def test_zoom(self):
        d = self.res['planos'][3]                                  # log(1.008)*30 ≈ 0.239 por s
        self.assertGreater(d['zoom'], 0.12, d); self.assertFalse(d['quieto'])

    def test_evento_sin_corte(self):
        f = self.res['planos'][5]
        self.assertEqual(f['eventos'], 1, (f, self.res['eventos_s']))
        self.assertTrue(any(abs(e - 6.0) <= 1 / FPS + 1e-6 for e in self.res['eventos_s']), self.res['eventos_s'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
