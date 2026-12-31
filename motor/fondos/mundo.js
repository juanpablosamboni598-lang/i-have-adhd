// Cámara, suelo y luz de los decorados, en metros. Todo en píxeles del cuadro (1920×1080, o 1080×1920 en las cámaras que acaban en «v»).
import { CAMARAS, MUNDO } from './pintura/index.js';
export { CAMARAS, MUNDO };
export const U = 540.6; // unidades del elenco por metro con ESCALA ya aplicada: Nico mide 1,60 m
export const ESCALA = { nico: 0.93, ramiro: 1.06, manolo: 1.1 };
export const cam = (n) => { const c = CAMARAS[n]; if (!c) throw new Error(`Cámara ${n} no existe. Hay: ${Object.keys(CAMARAS).join(', ')}`); return c; };
// mov = { x, y, z } metros que se desplaza la cámara: derecha, arriba, adelante
const ojo = (c, m = {}) => { const R = c.R, a = [m.x || 0, -(m.y || 0), m.z || 0]; return [0, 1, 2].map((i) => c.ojo[i] + R[i] * a[0] + R[3 + i] * a[1] + R[6 + i] * a[2]); };
/** Punto del mundo [x, y, z] → { x, y, z: profundidad, pxm: píxeles por metro } */
export const proyecta = (c, P, m) => { const o = ojo(c, m), R = c.R, d = [P[0] - o[0], P[1] - o[1], P[2] - o[2]], q = [0, 1, 2].map((k) => R[3 * k] * d[0] + R[3 * k + 1] * d[1] + R[3 * k + 2] * d[2]), z = q[2]; return { x: c.w / 2 + (c.f * q[0]) / z, y: c.cy + (c.f * q[1]) / z, z, pxm: c.f / z }; };
/** Dónde va el pie de un personaje parado en (x, z): { x, y, esc, z, pxm }. esc ya es el valor final para <Nico esc> / <Ramiro esc> / <Manolo esc>. */
export const pie = (camara, x, z, quien = 'nico', m, y = 0) => { const p = proyecta(typeof camara === 'string' ? cam(camara) : camara, [x, y, z], m); return { ...p, esc: ((ESCALA[quien] || 1) * p.pxm) / U }; };
/** Al revés: qué punto del suelo hay en el píxel (x, y) */
export const suelo = (camara, x, y, alto = 0) => { const c = typeof camara === 'string' ? cam(camara) : camara, R = c.R, a = (x - c.w / 2) / c.f, b = (y - c.cy) / c.f, d = [0, 1, 2].map((i) => R[i] * a + R[3 + i] * b + R[6 + i]), t = (alto - c.ojo[1]) / d[1]; return t > 0 ? { x: c.ojo[0] + d[0] * t, z: c.ojo[2] + d[2] * t, prof: t } : null; };
export const horizonte = (camara) => { const c = cam(camara), R = c.R; return c.cy + (c.f * (R[3] * R[6] + R[5] * R[8])) / (R[6] * R[6] + R[8] * R[8]); };
/** Movimiento de una lámina a profundidad D, como transformación CSS en píxeles del cuadro */
export const lamina = (c, D, m = {}) => { const k = D / Math.max(0.15, D - (m.z || 0)), X = c.w / 2, Y = c.cy, tx = X - k * X - (k * c.f * (m.x || 0)) / D, ty = Y - k * Y + (k * c.f * (m.y || 0)) / D; return { k, tx, ty }; };
// homografía: cuatro puntos → cuatro puntos, como matrix3d
const adj = (m) => [m[4] * m[8] - m[5] * m[7], m[2] * m[7] - m[1] * m[8], m[1] * m[5] - m[2] * m[4], m[5] * m[6] - m[3] * m[8], m[0] * m[8] - m[2] * m[6], m[2] * m[3] - m[0] * m[5], m[3] * m[7] - m[4] * m[6], m[1] * m[6] - m[0] * m[7], m[0] * m[4] - m[1] * m[3]];
const mm = (a, b) => [0, 1, 2].flatMap((i) => [0, 1, 2].map((j) => a[3 * i] * b[j] + a[3 * i + 1] * b[3 + j] + a[3 * i + 2] * b[6 + j]));
const base = (P) => { const m = [P[0][0], P[1][0], P[2][0], P[0][1], P[1][1], P[2][1], 1, 1, 1], a = adj(m), v = [0, 1, 2].map((i) => a[3 * i] * P[3][0] + a[3 * i + 1] * P[3][1] + a[3 * i + 2]); return mm(m, [v[0], 0, 0, 0, v[1], 0, 0, 0, v[2]]); };
export const matriz = (de, a) => { const t = mm(base(a), adj(base(de))), k = t[8]; const q = t.map((v) => +(v / k).toFixed(9)); return `matrix3d(${q[0]},${q[3]},0,${q[6]},${q[1]},${q[4]},0,${q[7]},0,0,1,0,${q[2]},${q[5]},0,1)`; };
/** El suelo se mueve como un plano de verdad: los pies no patinan */
export const matrizSuelo = (c, m) => { const h = c.h, Y = [h * 0.99, h * 0.99, h * 0.8, h * 0.8], X = [0, c.w, c.w, 0], P = X.map((x, i) => [x, Y[i]]), S = P.map(([x, y]) => suelo(c, x, y)); if (S.some((s) => !s)) return null; return matriz(P, S.map((s) => { const q = proyecta(c, [s.x, 0, s.z], m); return [q.x, q.y]; })); };
const hex = (v) => '#' + v.map((q) => Math.round(Math.max(0, Math.min(1, q)) * 255).toString(16).padStart(2, '0')).join('');
/** Luz media (r, g, b) que le llega a alguien parado en (x, z) */
export const luzEn = (lugar, luz, x, z) => { const g = MUNDO[lugar].rejilla, T = g.luz[luz]; if (!T) return [1, 1, 1]; const a = Math.max(0, Math.min(g.nx - 1.001, (x - g.x0) / g.paso)), b = Math.max(0, Math.min(g.nz - 1.001, (z - g.z0) / g.paso)), i = Math.floor(a), j = Math.floor(b), u = a - i, v = b - j, q = (p, r) => T[r * g.nx + p]; return [0, 1, 2].map((k) => ((q(i, j)[k] * (1 - u) + q(i + 1, j)[k] * u) * (1 - v) + (q(i, j + 1)[k] * (1 - u) + q(i + 1, j + 1)[k] * u) * v) / 200); };
export const tinteDe = (c, piso = 0.5) => { const M = Math.max(...c, 0.01), k = Math.max(piso, Math.min(1, M * 1.12)) / M; return hex(c.map((v) => v * k * 0.7 + 0.3 * Math.max(piso, Math.min(1, M)))); };
/** Encuadre que centra un ancla con un ancho dado en píxeles: { zoom, cx, cy } */
export const encuadra = (camara, ancla, ancho, dx = 0, dy = 0) => { const c = cam(camara), P = MUNDO[c.lugar].anclas[ancla]; if (!P) throw new Error('Ancla ' + ancla + ' no existe en ' + c.lugar); const q = P.map((p) => proyecta(c, p)), x = q.map((p) => p.x), y = q.map((p) => p.y), w = Math.max(...x) - Math.min(...x); return { zoom: P.length > 1 ? ancho / w : 1, cx: (Math.max(...x) + Math.min(...x)) / 2 + dx, cy: (Math.max(...y) + Math.min(...y)) / 2 + dy }; };
