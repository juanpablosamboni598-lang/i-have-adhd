// Cámara de un punto de fuga en METROS: un personaje a 10 m se dibuja de verdad a 10 m.
export const W = 1080, H = 1920;
export const camara = ({ x = 0, h = 1.5, z = 0, f = 1500, cx = 540, vy = 800 } = {}) => {
  const p = (X, Y, Z) => { const d = Math.max(0.35, Z - z); return [cx + (f * (X - x)) / d, vy + (f * (h - Y)) / d]; };
  return { x, h, z, f, cx, vy, p, esc: (Z) => f / Math.max(0.35, Z - z) };
};
const hex = (c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
export const mezcla = (a, b, t) => { const A = hex(a), B = hex(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * Math.min(1, Math.max(0, t))).toString(16).padStart(2, '0')).join(''); };
// Altura real de cada personaje y su escala (1010 unidades de alto). Devuelve props x,y,escala con los pies en el suelo.
const ALTO = { nico: 1.55, ramiro: 1.78, manolo: 1.8 };
export const enSuelo = (cam, quien, X, Z) => { const [x, y] = cam.p(X, 0, Z); const e = (cam.esc(Z) * ALTO[quien]) / 1010; return { x, y: y - 870 * e, escala: e }; };
export const azar = (n) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
