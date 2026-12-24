import os, sys, unittest
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from compositor import Compositor


def cuadro(k, fx, rgb=(60, 90, 120), W=108, H=192, w=1.0):
    g = {'tipo': 'grupo', 't0': 0, 't1': 1, 'fx': fx, 'capas': [{'tipo': 'color', 't0': 0, 't1': 1, 'rgb': list(rgb), 'w': w, 'h': 1.0}], 'fondo': [0, 0, 0]}
    c = Compositor(W, H, [g], fps=30, K=0.1, fondo=[0, 0, 0]); o = c.render(k / 30).astype(int); c.cerrar(); return o


class Efectos(unittest.TestCase):
    def test_destello_quema_y_vuelve(self):
        fx = [{'tipo': 'destello', 't': 0}]
        lum = [cuadro(k, fx).mean() for k in range(9)]
        self.assertGreater(lum[0], 230)
        self.assertTrue(all(a >= b for a, b in zip(lum, lum[1:])))
        self.assertTrue(np.array_equal(cuadro(7, fx), cuadro(7, [])))
    def test_negativo_un_cuadro(self):
        fx = [{'tipo': 'negativo', 't': 2 / 30}]
        self.assertEqual(cuadro(2, fx)[90, 50].tolist(), [195, 165, 135])
        for k in (1, 3): self.assertEqual(cuadro(k, fx)[90, 50].tolist(), [60, 90, 120])
    def test_barrido_solo_horizontal(self):
        a = cuadro(0, [{'tipo': 'barrido', 'px': 300}], (255, 255, 255), w=0.5)
        fila = a[90, :, 0]
        self.assertGreater(((fila > 10) & (fila < 245)).sum(), 20)      # borde ancho y suave
        self.assertLess(np.ptp(a[:, 30, 0]), 2)                         # nada cambia en vertical
    def test_golpe_radial_y_termina(self):
        fx = [{'tipo': 'golpe', 't': 0}]
        a = cuadro(0, fx, (255, 255, 255), w=0.5); b = cuadro(6, fx, (255, 255, 255), w=0.5)
        self.assertGreater(((a[90, :, 0] > 10) & (a[90, :, 0] < 245)).sum(), 4)
        self.assertTrue(np.array_equal(b, cuadro(6, [], (255, 255, 255), w=0.5)))


if __name__ == '__main__': unittest.main()
