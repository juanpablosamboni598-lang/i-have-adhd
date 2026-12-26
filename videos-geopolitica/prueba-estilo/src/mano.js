// Trazo a mano con semilla fija: no tiembla entre cuadros, el defecto pertenece al objeto.
import { azar } from './mundo';
export const ruido1 = (s, t) => { const i = Math.floor(t), f = t - i, u = f * f * (3 - 2 * f); return azar(s * 13.7 + i) * (1 - u) + azar(s * 13.7 + i + 1) * u - 0.5; };
// pts = polilínea; g = grosor; devuelve un contorno relleno: desvío ±amp, grosor ×0,7–1,2, puntas afinadas
export const trazo = (pts, g, s = 1, { amp = 1.5, paso = 70, punta = 14 } = {}) => {
  const L = [0]; for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  const T = L[L.length - 1]; if (T < 1) return ''; const n = Math.max(4, Math.ceil(T / 14)), A = [], B = []; let j = 0;
  for (let k = 0; k <= n; k++) {
    const t = (T * k) / n; while (j < L.length - 2 && L[j + 1] < t) j++;
    const u = (t - L[j]) / Math.max(1e-6, L[j + 1] - L[j]), a = pts[j], b = pts[j + 1], dx = (b[0] - a[0]) / Math.max(1e-6, L[j + 1] - L[j]), dy = (b[1] - a[1]) / Math.max(1e-6, L[j + 1] - L[j]);
    const o = ruido1(s, t / paso) * 2 * amp, w = (g / 2) * (0.95 + ruido1(s + 5, t / paso) * 0.5) * (0.45 + 0.55 * Math.min(1, Math.min(t, T - t) / punta)), x = a[0] + dx * (t - L[j]) - dy * o, y = a[1] + dy * (t - L[j]) + dx * o;
    A.push(`${(x - dy * w).toFixed(1)} ${(y + dx * w).toFixed(1)}`); B.push(`${(x + dy * w).toFixed(1)} ${(y - dx * w).toFixed(1)}`);
  }
  return `M${A.join('L')}L${B.reverse().join('L')}Z`;
};
