"""Pruebas reales de keyframes, capas y compositor (valores de píxel esperados)."""
import os, sys, tempfile, subprocess, unittest
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import kf
from compositor import Compositor

W, H = 200, 300


def color(rgb, **k):
    c = {'tipo': 'color', 't0': 0, 't1': 10, 'rgb': rgb}; c.update(k); return c


class TestKeyframes(unittest.TestCase):
    def test_fijo(self): self.assertEqual(kf.val(3.5, 2), 3.5)
    def test_lineal(self):
        v = [[0, 0, 'lin'], [2, 10]]
        self.assertAlmostEqual(kf.val(v, 0.5), 2.5); self.assertAlmostEqual(kf.val(v, -1), 0); self.assertAlmostEqual(kf.val(v, 5), 10)
    def test_ease_mitad_y_extremos(self):
        v = [[1, 0, 'ease'], [3, 100]]
        self.assertAlmostEqual(kf.val(v, 2), 50); self.assertLess(kf.val(v, 1.2), 2.5)    # arranque lento
    def test_hold(self):
        v = [[0, 1, 'hold'], [1, 5]]
        self.assertEqual(kf.val(v, 0.99), 1); self.assertEqual(kf.val(v, 1), 5)
    def test_vector_y_tramos(self):
        v = [[0, [0, 0], 'lin'], [1, [10, 20], 'lin'], [2, [10, 0]]]
        self.assertEqual(kf.val(v, 0.5), [5, 10]); self.assertEqual(kf.val(v, 1.5), [10, 10])
    def test_back_sobrepasa(self):
        v = [[0, 0, 'back'], [1, 1]]
        self.assertGreater(max(kf.val(v, i / 50) for i in range(51)), 1.05)


class TestCompositor(unittest.TestCase):
    def px(self, comp, x, y, t=0.0): return comp.render(t)[y, x].astype(int)

    def test_fondo(self):
        c = Compositor(W, H, [], fondo=[10, 20, 30]); self.assertEqual(list(self.px(c, 5, 5)), [10, 20, 30])

    def test_opacidad_y_orden_z(self):
        capas = [color([255, 0, 0]), color([0, 0, 255], w=0.5, h=0.5, opacidad=0.5)]
        c = Compositor(W, H, capas)
        for v, e in zip(self.px(c, 100, 150), [128, 0, 128]): self.assertAlmostEqual(int(v), e, delta=1)   # azul 50 % sobre rojo
        self.assertEqual(list(self.px(c, 5, 5)), [255, 0, 0])                # fuera del rectángulo azul
        capas2 = [color([255, 0, 0], z=2), color([0, 0, 255], w=0.5, h=0.5, z=1)]
        self.assertEqual(list(self.px(Compositor(W, H, capas2), 100, 150)), [255, 0, 0])   # el rojo va encima

    def test_escala_y_posicion(self):
        # cuadrado 40x40 en x=0.25 (50 px), y=0.5 con escala 2 → 80x80: ocupa x 10..90, y 110..190
        c = Compositor(W, H, [color([255, 255, 255], w=0.2, h=40 / H, x=0.25, escala=2)])
        f = c.render(0)
        self.assertEqual(f[150, 50, 0], 255); self.assertEqual(f[150, 12, 0], 255); self.assertEqual(f[150, 88, 0], 255)
        self.assertEqual(f[150, 8, 0], 0); self.assertEqual(f[150, 92, 0], 0); self.assertEqual(f[107, 50, 0], 0); self.assertEqual(f[112, 50, 0], 255)

    def test_rotacion(self):
        # cuadrado 60x60 al centro girado 45°: la esquina del cuadro original queda vacía, el centro lleno,
        # y el vértice superior sube hasta ~42 px sobre el centro (60/√2)
        c = Compositor(W, H, [color([255, 255, 255], w=0.3, h=60 / H, rot=45)]); f = c.render(0)
        self.assertEqual(f[150, 100, 0], 255); self.assertEqual(f[150 - 28, 100 - 28, 0], 0)
        self.assertGreater(f[150 - 38, 100, 0], 200); self.assertEqual(f[150 - 46, 100, 0], 0)

    def test_subpixel_suave(self):
        # mover 0.5 px reparte la intensidad del borde (no salta de golpe)
        a = Compositor(W, H, [color([255, 255, 255], w=0.2, h=0.2, x=0.5)]).render(0)
        b = Compositor(W, H, [color([255, 255, 255], w=0.2, h=0.2, x=0.5 + 0.5 / W)]).render(0)
        borde = 80
        self.assertEqual(a[150, borde, 0], 255); self.assertTrue(100 < b[150, borde, 0] < 160, b[150, borde - 1:borde + 2, 0])

    def test_animacion_keyframes(self):
        capa = color([255, 255, 255], w=0.1, h=0.1, x=[[0, 0.2, 'lin'], [1, 0.8]])
        c = Compositor(W, H, [capa])
        for t, cx in ((0, 40), (0.5, 100), (1.0, 160)):
            f = c.render(t); self.assertEqual(f[150, cx, 0], 255, t); self.assertEqual(f[150, cx - 15, 0], 0, t)

    def test_ventana_de_tiempo(self):
        c = Compositor(W, H, [color([255, 0, 0], t0=1, t1=2)])
        self.assertEqual(self.px(c, 9, 9, 0.5)[0], 0); self.assertEqual(self.px(c, 9, 9, 1.5)[0], 255); self.assertEqual(self.px(c, 9, 9, 2.0)[0], 0)

    def test_mezclas(self):
        base = color([100, 100, 100])
        for modo, esp in (('suma', 150), ('pantalla', 100 + 50 - round(100 * 50 / 255)), ('multiplicar', round(100 * 50 / 255))):
            c = Compositor(W, H, [base, color([50, 50, 50], mezcla=modo)])
            self.assertAlmostEqual(int(self.px(c, 9, 9)[0]), esp, delta=1, msg=modo)

    def test_grupo_mueve_hijos(self):
        hijo = color([0, 255, 0], w=0.1, h=0.1, x=0.5, y=0.5)
        g = {'tipo': 'grupo', 't0': 0, 't1': 10, 'capas': [hijo], 'x': [[0, 0.5, 'lin'], [1, 0.7]]}
        c = Compositor(W, H, [g])
        self.assertEqual(self.px(c, 100, 150, 0)[1], 255)
        self.assertEqual(self.px(c, 140, 150, 1)[1], 255); self.assertEqual(self.px(c, 100, 150, 1)[1], 0)

    def test_sombra(self):
        c = Compositor(W, H, [color([255, 255, 255], w=0.3, h=0.2)], fondo=[128, 128, 128])
        s = Compositor(W, H, [color([255, 255, 255], w=0.3, h=0.2, sombra={'blur': 6, 'opacidad': 0.8, 'dy': 20})], fondo=[128, 128, 128])
        y = 150 + 30 + 10                                      # debajo del rectángulo
        self.assertEqual(self.px(c, 100, y)[0], 128); self.assertLess(self.px(s, 100, y)[0], 100)

    def test_imagen_y_texto(self):
        d = tempfile.mkdtemp(); p = os.path.join(d, 'a.png')
        arr = np.zeros((50, 100, 4), np.uint8); arr[..., 0] = 255; arr[..., 3] = 255; arr[:, 50:, 3] = 0   # mitad transparente
        Image.fromarray(arr).save(p)
        c = Compositor(W, H, [{'tipo': 'imagen', 'src': p, 't0': 0, 't1': 5, 'ancho': 0.5}])
        f = c.render(0)                                         # ocupa x 50..150; mitad izq roja, der transparente
        self.assertEqual(list(f[150, 70]), [255, 0, 0]); self.assertEqual(list(f[150, 130]), [0, 0, 0])
        t = Compositor(W, H, [{'tipo': 'texto', 'texto': 'HOLA', 't0': 0, 't1': 5, 'tam': 200}]).render(0)
        self.assertGreater((t[..., 0] > 200).sum(), 200)

    def test_video_cuadro_correcto(self):
        d = tempfile.mkdtemp(); p = os.path.join(d, 'v.mp4')
        fr = np.zeros((30, 64, 64, 3), np.uint8)
        for i in range(30): fr[i] = i * 8                       # brillo = número de cuadro × 8
        pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '64x64', '-r', '30', '-i', '-',
                               '-c:v', 'libx264', '-qp', '0', '-pix_fmt', 'yuv444p', p], stdin=subprocess.PIPE)
        pr.stdin.write(fr.tobytes()); pr.stdin.close(); pr.wait()
        cap = {'tipo': 'video', 'src': p, 't0': 1.0, 't1': 2.0, 'desde': 0.2, 'velocidad': 2.0, 'ajuste': 'cubrir'}
        c = Compositor(W, H, [cap], fps=30)
        # t=1.0 → fuente 0.2 s (cuadro 6); t=1.1 → 0.2 + 0.1×2 = 0.4 s (cuadro 12)
        self.assertAlmostEqual(int(c.render(1.0)[150, 100, 0]), 6 * 8, delta=4)
        self.assertAlmostEqual(int(c.render(1.1)[150, 100, 0]), 12 * 8, delta=4)
        c.cerrar()


class TestFunciones2(unittest.TestCase):
    def test_escala_por_eje(self):
        # barra 40x20 con ex=2 anclada a la izquierda en x=50 → ocupa x 50..130 (crece hacia la derecha)
        c = Compositor(W, H, [color([255, 255, 0], w=0.2, h=20 / H, x=0.25, ancla=[0, 0.5], ex=2)])
        f = c.render(0)
        self.assertEqual(f[150, 52, 0], 255); self.assertEqual(f[150, 127, 0], 255); self.assertEqual(f[150, 134, 0], 0); self.assertEqual(f[150, 46, 0], 0)
        self.assertEqual(f[150 - 12, 90, 0], 0)                         # alto sin cambio
        anim = Compositor(W, H, [color([255, 255, 0], w=0.2, h=20 / H, x=0.25, ancla=[0, 0.5], ex=[[0, 0, 'lin'], [1, 1]])])
        self.assertEqual(anim.render(0.5)[150, 66, 0], 255); self.assertEqual(anim.render(0.5)[150, 74, 0], 0)   # a la mitad: 20 px

    def test_mascara_texto(self):
        d = tempfile.mkdtemp(); p = os.path.join(d, 'g.png')
        Image.fromarray(np.full((100, 100, 3), (0, 255, 0), np.uint8)).save(p)
        c = Compositor(W, H, [{'tipo': 'imagen', 'src': p, 't0': 0, 't1': 5, 'mascara': {'texto': 'I', 'tam': 200}}], fondo=[0, 0, 0])
        f = c.render(0)
        self.assertEqual(f[150, 100, 1], 255)                           # dentro de la "I": verde
        self.assertEqual(f[150, 60, 1], 0)                              # fuera de la letra: fondo

    def test_filtros_imagen(self):
        d = tempfile.mkdtemp(); p = os.path.join(d, 'r.png')
        Image.fromarray(np.full((50, 50, 3), (200, 0, 0), np.uint8)).save(p)
        f = Compositor(W, H, [{'tipo': 'imagen', 'src': p, 't0': 0, 't1': 5, 'ajuste': 'cubrir', 'bn': True, 'brillo': 0.5}]).render(0)
        px = f[150, 100].astype(int); self.assertTrue(abs(px[0] - px[1]) <= 1 and 25 < px[0] < 40, px)   # gris (≈60) × 0.5


if __name__ == '__main__':
    unittest.main(verbosity=2)
