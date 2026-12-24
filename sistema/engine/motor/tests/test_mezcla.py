"""Prueba real de la mezcla: ducking, posición de efectos y sonoridad final."""
import os, sys, tempfile, subprocess, unittest
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import mezcla

def wav(path, x):
    np.stack([x, x], 1).astype(np.float32).tofile(path + '.f32')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', '44100', '-ac', '2', '-i', path + '.f32', path], check=True)

class TestMezcla(unittest.TestCase):
    def test_mezcla(self):
        d = tempfile.mkdtemp(); SR = 44100; t = np.arange(SR * 6) / SR
        voz = np.where((t > 2) & (t < 4), 0.3 * np.sin(2 * np.pi * 220 * t), 0)          # voz sólo entre 2 y 4 s
        mus = 0.3 * np.sin(2 * np.pi * 60 * t)                                            # música continua
        wav(d + '/v.wav', voz); wav(d + '/m.wav', mus)
        out = mezcla.mezclar({'dur': 6, 'voz': {'file': d + '/v.wav'}, 'musica': {'file': d + '/m.wav', 'vol': 0.5, 'segs': [[0, 6, 0]], 'duck': 0.6},
                              'sfx': [['boom', 5.0, 0.8]]}, d + '/o.wav')
        x = mezcla.cargar(out)[:, 0]
        def banda(a, b, f):                                         # amplitud de la componente f en [a, b)
            s = x[int(a * SR):int(b * SR)]; tt = np.arange(len(s)) / SR
            return 2 * abs(np.mean(s * np.exp(-2j * np.pi * f * tt)))
        self.assertLess(banda(2.6, 3.8, 60), banda(0.3, 1.5, 60) * 0.6)                 # la música baja bajo la voz
        self.assertGreater(np.abs(x[int(5.02 * SR):int(5.3 * SR)]).max(), np.abs(x[int(4.6 * SR):int(4.95 * SR)]).max() * 1.5)   # golpe en 5 s
        r = subprocess.run(['ffmpeg', '-i', out, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
        lufs = float([l for l in r[r.rfind('Summary'):].splitlines() if l.strip().startswith('I:')][0].split(':')[1].split()[0])
        self.assertAlmostEqual(lufs, -14, delta=1.0)

    def test_sube(self):
        """`sube` levanta la música sólo en el hueco; duración que no es múltiplo del bloque."""
        d = tempfile.mkdtemp(); SR = 44100; t = np.arange(int(SR * 6.013)) / SR
        wav(d + '/v.wav', 0 * t); wav(d + '/m.wav', 0.2 * np.sin(2 * np.pi * 60 * t))
        x = mezcla.cargar(mezcla.mezclar({'dur': 6.013, 'voz': {'file': d + '/v.wav'}, 'musica': {'file': d + '/m.wav', 'vol': 0.2,
                          'segs': [[0, 6.013, 0]], 'sube': [[2, 4, 4]]}}, d + '/o.wav'))[:, 0]
        rms = lambda a, b: np.sqrt((x[int(a * SR):int(b * SR)] ** 2).mean())
        self.assertAlmostEqual(rms(2.5, 3.5) / rms(0.5, 1.5), 4, delta=0.4)


if __name__ == '__main__':
    unittest.main(verbosity=2)
