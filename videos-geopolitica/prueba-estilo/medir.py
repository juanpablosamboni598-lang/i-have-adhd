# python medir.py a.png [b.png …] -> % de ventanas 24x24 sin línea que son lisas (objetivo < 35 en planos generales; el aula de la referencia da 14)
# Sin línea: rango de luminosidad L* (p2–p98) < 5. Lisa: desviación < 0,2.
# Umbrales ajustados con los tres valores de la guía sobre la prueba 1 (P1 9, P3 20, P8a 71).
# «Sin degradado» repite la cuenta quitando a cada ventana su plano: así un degradado limpio también cuenta como liso.
import sys, cv2, numpy as np
RANGO, U, N = 5.0, 0.2, 24
Y, X = np.mgrid[:N, :N].astype(np.float32); A = np.c_[X.ravel(), Y.ravel(), np.ones(N * N)]; P = np.eye(N * N) - A @ np.linalg.pinv(A)
def mide(ruta):
    L = cv2.cvtColor(cv2.imread(ruta).astype(np.float32) / 255, cv2.COLOR_BGR2LAB)[..., 0]; h, w = L.shape
    v = L[:h // N * N, :w // N * N].reshape(h // N, N, w // N, N).swapaxes(1, 2).reshape(-1, N * N)
    m = np.percentile(v, 98, axis=1) - np.percentile(v, 2, axis=1) < RANGO; v = v[m]
    return 100 * (v.std(axis=1) < U).mean(), 100 * ((v @ P).std(axis=1) < U).mean(), 100 * m.mean()
if __name__ == '__main__':
    for a in sys.argv[1:]:
        l, d, m = mide(a); print(f'{a.split("/")[-1]:12s} lisas {l:4.0f} %   sin degradado {d:4.0f} %   (ventanas sin línea {m:.0f} %)')
