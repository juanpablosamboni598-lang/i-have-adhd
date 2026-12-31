// Geometría: curvas suaves, claves de giro interpolables y la extremidad de tela en una sola forma.
export const lerp = (a, b, t) => a + (b - a) * t;
export const lim = (v, a, b) => Math.max(a, Math.min(b, v));
export const rad = (g) => (g * Math.PI) / 180;
const f = (n) => Math.round(n * 100) / 100;

export const mezcla = (a, b, t) => {
  if (t <= 0 || b === undefined) return a;
  if (a === undefined || t >= 1) return b;
  if (typeof a === 'number' && typeof b === 'number') return lerp(a, b, t);
  if (Array.isArray(a) && Array.isArray(b)) return a.map((v, i) => mezcla(v, b[i], t));
  if (a && b && typeof a === 'object' && typeof b === 'object') {
    const o = {};
    for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) o[k] = mezcla(a[k], b[k], t);
    return o;
  }
  return t < 0.5 ? a : b;
};
// K(giro, [frente, tresCuartos, perfil, tresCuartosEspalda, espalda]) cada 45 grados
export const K = (g, claves) => {
  const u = lim(g / 45, 0, claves.length - 1), i = Math.min(Math.floor(u), claves.length - 2);
  return i < 0 ? claves[0] : mezcla(claves[i], claves[i + 1], u - i);
};
export const espejo = (pts) => pts.map(([x, y, e]) => [-x, y, e || 0]);
// contorno simétrico a partir de la mitad derecha (de arriba abajo)
export const simetrico = (der) => [...der, ...espejo([...der].reverse()).filter(([x]) => Math.abs(x) > 0.01)];

// curva suave; punto = [x, y, esquina?]
export const suave = (pts, cerrado = true, k = 0.36) => {
  const n = pts.length, P = (i) => (cerrado ? pts[(i + n) % n] : pts[lim(i, 0, n - 1)]);
  const tan = (i) => {
    const a = P(i - 1), b = P(i + 1), d = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1;
    return [(b[0] - a[0]) / d, (b[1] - a[1]) / d];
  };
  let s = `M${f(pts[0][0])} ${f(pts[0][1])}`;
  for (let i = 0; i < (cerrado ? n : n - 1); i++) {
    const a = P(i), b = P(i + 1), L = Math.hypot(b[0] - a[0], b[1] - a[1]) * k, r = [(b[0] - a[0]) * k, (b[1] - a[1]) * k];
    const ta = tan(i), tb = tan(i + 1), ea = lim(a[2] || 0, 0, 1), eb = lim(b[2] || 0, 0, 1);
    const c1 = [a[0] + lerp(ta[0] * L, r[0], ea), a[1] + lerp(ta[1] * L, r[1], ea)];
    const c2 = [b[0] - lerp(tb[0] * L, r[0], eb), b[1] - lerp(tb[1] * L, r[1], eb)];
    s += `C${f(c1[0])} ${f(c1[1])} ${f(c2[0])} ${f(c2[1])} ${f(b[0])} ${f(b[1])}`;
  }
  return s + (cerrado ? 'Z' : '');
};
export const recta = (pts, cerrado = true) => 'M' + pts.map((p) => `${f(p[0])} ${f(p[1])}`).join('L') + (cerrado ? 'Z' : '');
export const circ = (x, y, r, ry = r) => `M${f(x - r)} ${f(y)}A${f(r)} ${f(ry)} 0 1 1 ${f(x + r)} ${f(y)}A${f(r)} ${f(ry)} 0 1 1 ${f(x - r)} ${f(y)}Z`;

const suma = (p, d, k) => [p[0] + d[0] * k, p[1] + d[1] * k];
const uni = (a, b) => { const x = b[0] - a[0], y = b[1] - a[1], d = Math.hypot(x, y) || 1; return [x / d, y / d, d]; };

// Trazo con grosor variable (mechones, cejas, arrugas en cuña)
export const cinta = (pts, w, punta = true) => {
  const n = pts.length, iz = [], de = [];
  pts.forEach((p, i) => {
    const u = uni(pts[Math.max(0, i - 1)], pts[Math.min(n - 1, i + 1)]), m = [-u[1], u[0]], g = typeof w === 'function' ? w(i / (n - 1)) : w[i];
    iz.push(suma(p, m, g)); de.push(suma(p, m, -g));
  });
  return suave([...iz, ...de.reverse()], true);
};

// Hueso -> posiciones. lado = 1 derecha de pantalla, -1 izquierda. hombro: 0 cuelga, + se abre. codo: + sube hacia fuera, - hacia dentro.
export const huesos = (A, lado, { hombro = 8, codo = -10, esc = [1, 1] }, L1, L2) => {
  const h = rad(hombro), c = rad(hombro + codo);
  const B = [A[0] + lado * Math.sin(h) * L1 * esc[0], A[1] + Math.cos(h) * L1 * esc[0]];
  const C = [B[0] + lado * Math.sin(c) * L2 * esc[1], B[1] + Math.cos(c) * L2 * esc[1]];
  return { A, B, C, ang: -lado * (hombro + codo) };
};

// Manga o pernera: UNA forma continua que se dobla. w = anchos [inicio, medio1, codo, medio2, fin]
export const miembro = (A, B, C, w, pliega) => {
  const u1 = uni(A, B), u2 = uni(B, C), n1 = [-u1[1], u1[0]], n2 = [-u2[1], u2[0]];
  let phi = Math.atan2(u1[0] * u2[1] - u1[1] * u2[0], u1[0] * u2[0] + u1[1] * u2[1]);
  const m = uni([0, 0], [n1[0] + n2[0], n1[1] + n2[1]]), dob = Math.abs(phi), q = lim(dob / 1.6, 0, 1);
  const lados = [1, -1].map((s) => {
    const interior = s * phi > 0; // el lado cóncavo
    const wb = w[2], a = suma(A, n1, s * w[0]), m1 = suma(suma(A, u1, u1[2] * 0.5), n1, s * w[1]);
    const m2 = suma(suma(B, u2, u2[2] * 0.52), n2, s * w[3]), c = suma(C, n2, s * w[4]);
    if (interior) {
      const cerr = lim((dob - 1.9) / 0.45, 0, 1); // muy doblado: el antebrazo tapa al brazo
      const d = lerp(Math.min(wb / Math.max(0.3, Math.cos(dob / 2)), Math.min(u1[2], u2[2]) * 0.56), wb * 1.1, cerr);
      const X = suma(B, m, s * d);
      const abo = 1 + q * 0.16; // la tela se abulta junto al pliegue
      const lejos = Math.min(Math.max(wb * 0.75, d * Math.sin(dob / 2) + wb * 0.5), Math.min(u1[2], u2[2]) * 0.8);
      const e1 = suma(suma(B, u1, -lejos), n1, s * wb * abo), e2 = suma(suma(B, u2, lejos), n2, s * wb * abo);
      const mm1 = lejos > u1[2] * 0.38 ? [(a[0] + e1[0]) / 2, (a[1] + e1[1]) / 2] : m1, mm2 = lejos > u2[2] * 0.36 ? [(c[0] + e2[0]) / 2, (c[1] + e2[1]) / 2] : m2;
      return { pts: [a, mm1, e1, [...X, lim(dob * 1.1, 0, 1)], e2, mm2, c], X, interior, cerr };
    }
    const e1 = suma(suma(B, u1, -wb * (0.75 - q * 0.25)), n1, s * wb), e2 = suma(suma(B, u2, wb * (0.75 - q * 0.25)), n2, s * wb);
    const X = suma(B, m, s * wb * (1 + q * 0.12));
    return { pts: [a, m1, e1, X, e2, m2, c], X, interior };
  });
  const [p, r] = lados, d = suave([suma(A, u1, -w[0] * 0.85), ...p.pts.map((v, i) => (i === 6 ? [v[0], v[1], 1] : v)), ...[...r.pts].reverse().map((v, i) => (i === 0 ? [v[0], v[1], 1] : v))]);
  const dentro = p.interior ? p : r, haciaFuera = [Math.sign(1) * (B[0] - dentro.X[0]), B[1] - dentro.X[1]];
  const hf = uni([0, 0], haciaFuera), rot = (v, g) => [v[0] * Math.cos(g) - v[1] * Math.sin(g), v[0] * Math.sin(g) + v[1] * Math.cos(g)];
  // pliegues que nacen en el doblez y crecen con él
  const pl = [];
  if (dob > 0.25 && dob < 2.2) [[-1, -0.55, 1.05], [0.12, 0.1, 1.25], [1.05, 0.62, 0.95]].forEach(([ab, g, l], i) => {
    const e = ab < 0 ? u1 : u2, o = suma(suma(dentro.X, e, w[2] * 0.62 * ab), hf, w[2] * (0.1 + 0.12 * i)), largo = w[2] * l * (0.3 + 0.7 * q), v = rot(hf, g * Math.sign(phi) * 0.9);
    const k = rot(v, 0.35 * Math.sign(phi) * (ab < 0 ? -1 : 1));
    pl.push([o, suma(o, v, largo * 0.5), suma(suma(o, v, largo * 0.5), k, largo * 0.5)]);
  });
  if (pliega && dob > 1.7) { // muy cerrado: dos piezas de tela, la de abajo pasa por encima de la de arriba
    const r2 = w[2], h1 = Math.min(0.5, 0.5 * u1[2] / 60), pz = (s) => suma(suma(A, u1, u1[2] * h1), n1, s * w[1]), fin = suma(B, u1, r2 * 0.94), ini = suma(B, u2, -r2 * 0.94);
    const L1 = [suma(A, n1, w[0]), pz(1), suma(B, n1, r2)], R1 = [suma(B, n1, -r2), pz(-1), suma(A, n1, -w[0])];
    const L2 = [suma(B, n2, r2), suma(suma(B, u2, u2[2] * 0.52), n2, w[3]), suma(C, n2, w[4])], R2 = [suma(C, n2, -w[4]), suma(suma(B, u2, u2[2] * 0.52), n2, -w[3]), suma(B, n2, -r2)];
    const d1 = suave([suma(A, u1, -w[0] * 0.85), ...L1, fin, ...R1]), d2 = suave([ini, ...L2.slice(0, 2), [...L2[2], 1], [...R2[0], 1], ...R2.slice(1)]);
    const g = Math.sign(phi), dentro1 = (t, k) => suma(suma(B, u1, -t), n1, g * r2 * k), dentro2 = (t, k) => suma(suma(B, u2, t), n2, g * r2 * k);
    const pl2 = [[dentro2(r2 * 0.75, 0.92), dentro2(r2 * 0.5, 0.45), dentro2(r2 * 0.05, 0.1)], [dentro2(r2 * 1.25, 0.95), dentro2(r2 * 1.1, 0.5), dentro2(r2 * 0.8, 0.12)]], pl1 = [[dentro1(r2 * 1.5, 0.2), dentro1(r2 * 0.9, -0.15), dentro1(r2 * 0.25, -0.35)]];
    return { d: d1 + d2, dos: { d1, d2, l1: suave([...L1.slice(1), fin, ...R1.slice(0, 2)], false), l2: suave([...R2.slice(0, 3), ini, ...L2.slice(0, 3)], false), pl1, pl2 }, tapa: [0, 0], izq: L1, der: R1, u1, u2, n1, n2, A, B, C, phi, q, pliegues: [], X: dentro.X, hf };
  }
  return { d, tapa: dentro.cerr > 0.4 ? (dentro === p ? [3, 0] : [0, 3]) : [0, 0], izq: p.pts, der: r.pts, u1, u2, n1, n2, A, B, C, phi, q, pliegues: pl, X: dentro.X, hf };
};
// punto sobre el segmento final (o inicial) de un miembro: s = -1..1 a lo ancho, t = distancia desde C hacia el codo
export const enFin = (m, w, s, t) => [m.C[0] - m.u2[0] * t + m.n2[0] * s * w, m.C[1] - m.u2[1] * t + m.n2[1] * s * w];
export const enIni = (m, w, s, t) => [m.A[0] + m.u1[0] * t + m.n1[0] * s * w, m.A[1] + m.u1[1] * t + m.n1[1] * s * w];
