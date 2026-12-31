// Manos con dedos. Muñeca en (0,0), dedos hacia +y, pulgar hacia +x. Largo aprox. 100.
import React from 'react';
import { suave, rad, lerp, circ } from './geo.js';
import { Vol, Linea, Contorno, Plano, Giro, Recorte, useLuz } from './luz.jsx';

// dedo: base, ángulos acumulados por falange (0 = +y, + = hacia +x), largos, radios
const dedo = (b, angs, lens, r0, r1) => {
  let a = 0, p = b; const P = [p], U = [], T = [];
  angs.forEach((g, i) => { a += g; const u = [Math.sin(rad(a)), Math.cos(rad(a))]; U.push(u); p = [p[0] + u[0] * lens[i], p[1] + u[1] * lens[i]]; P.push(p); });
  const n = P.length - 1, L = [], R = [];
  P.forEach((q, i) => {
    const u = i === 0 ? U[0] : i === n ? U[n - 1] : [(U[i - 1][0] + U[i][0]) / 2, (U[i - 1][1] + U[i][1]) / 2], k = Math.hypot(...u) || 1, m = [-u[1] / k, u[0] / k], r = lerp(r0, r1, i / n);
    L.push([q[0] + m[0] * r, q[1] + m[1] * r]); R.push([q[0] - m[0] * r, q[1] - m[1] * r]);
    if (i < n) { const w = lerp(r0, r1, (i + 0.5) / n) * 0.95, v = U[i], h = lens[i] / 2, c = [q[0] + v[0] * h, q[1] + v[1] * h]; L.push([c[0] - v[1] * w, c[1] + v[0] * w]); R.push([c[0] + v[1] * w, c[1] - v[0] * w]); }
  });
  const u = U[n - 1], e = P[n], punta = [e[0] + u[0] * r1, e[1] + u[1] * r1], q = 0.72 * r1;
  const o1 = [e[0] + (u[0] - u[1]) * q, e[1] + (u[1] + u[0]) * q], o2 = [e[0] + (u[0] + u[1]) * q, e[1] + (u[1] - u[0]) * q];
  return { d: suave([...L, o1, punta, o2, ...R.reverse()]), P, U, r0, r1 };
};
const D = (id, b, a, l, r0 = 8.6, r1 = 6.8, x = {}) => ({ id, ...dedo(b, a, l, r0, r1), ...x });

// cada mano: atras (dedos bajo la palma), palma, delante (dedos encima), lineas
const abierta = () => ({
  atras: [D('me', [-24, 44], [-20, 4], [17, 14], 7.4, 6), D('an', [-10, 51], [-7, 3], [22, 19], 8.2, 6.6), D('co', [5, 53], [2, 0], [24, 21], 8.6, 6.8), D('in', [20, 49], [13, -2], [21, 18], 8.6, 6.8)],
  palma: [[-15, -8], [-19, 8], [-30, 26], [-32, 44], [-22, 53], [-4, 59], [14, 58], [27, 51], [30, 36], [26, 14], [17, 2], [15, -8]],
  delante: [D('pu', [19, 20], [58, -16], [23, 19], 11, 7.6, { funde: true })],
  lineas: [[[17, 12], [10, 24], [12, 40]], [[-24, 38], [-8, 42], [8, 38]]],
});
const relajada = () => ({
  atras: [D('me', [-18, 45], [-2, 14, 16], [13, 10, 8], 7.2, 5.6), D('an', [-8, 50], [0, 14, 16], [16, 13, 9], 7.8, 6), D('co', [4, 51], [3, 12, 14], [17, 14, 10], 8.2, 6.2), D('in', [16, 47], [5, 9, 10], [17, 13, 9], 8.4, 6.2)],
  palma: [[-14, -8], [-17, 8], [-25, 26], [-26, 44], [-17, 52], [0, 57], [15, 55], [25, 46], [25, 28], [19, 10], [14, -8]],
  delante: [D('pu', [17, 17], [30, -22, -6], [18, 15, 8], 9.6, 6.6, { funde: true })],
  lineas: [[[-7, 32], [-8, 42]], [[4, 32], [5, 43]]],
});
const punno = (indice, pulgar) => ({
  atras: [indice === 'fuera' && D('in', [19, 40], [3, 0, 0], [22, 20, 14], 9.2, 7), pulgar === 'arriba' && D('pu', [20, 26], [84, 10], [26, 17], 11, 8)].filter(Boolean),
  palma: [[-15, -8], [-19, 8], [-28, 24], [-31, 46], [-22, 59], [-2, 63], [18, 62], [30, 50], [30, 26], [20, 8], [15, -8]],
  delante: [D('me', [-22, 52], [178], [17], 8, 7.4), D('an', [-8, 55], [180], [20], 8.6, 7.8), D('co', [7, 56], [180], [21], 8.8, 8), indice !== 'fuera' && D('in', [21.5, 53], [182], [19], 8.6, 7.8),
    pulgar !== 'arriba' && D('pu', [24, 20], [-52, -32], [18, 17], 10, 7.6, { funde: true })].filter(Boolean),
  lineas: [],
});
const sostener = () => ({ // cuna en C: el objeto va entre palma y dedos
  atras: [D('me', [-20, 36], [24, 48, 34], [15, 14, 10], 7.6, 6), D('an', [-14, 44], [26, 48, 30], [17, 16, 11], 8.2, 6.4)],
  palma: [[-14, -8], [-19, 8], [-26, 26], [-25, 44], [-14, 55], [0, 56], [12, 48], [18, 30], [19, 12], [14, -8]],
  delante: [D('co', [-8, 48], [30, 46, 30], [18, 17, 11], 8.6, 6.6), D('in', [2, 48], [36, 40, 28], [18, 16, 11], 8.6, 6.6), D('pu', [14, 13], [64, -8], [20, 18], 10, 7.4, { funde: true })],
  lineas: [[[14, 20], [4, 28], [0, 40]]],
});
const cadera = () => ({ // dorso, dedos juntos que se meten tras la cintura
  atras: [D('me', [-18, 42], [6, 6], [14, 11], 7.4, 6.2), D('an', [-7, 47], [4, 5], [16, 13], 8, 6.6), D('co', [5, 48], [3, 4], [17, 13], 8.3, 6.8), D('in', [16, 44], [2, 5], [16, 13], 8.4, 6.8)],
  palma: [[-14, -8], [-18, 8], [-25, 26], [-26, 42], [-17, 49], [0, 53], [15, 52], [25, 43], [25, 26], [19, 8], [14, -8]],
  delante: [D('pu', [18, 14], [62, 18], [17, 13], 9.4, 6.8, { funde: true })],
  lineas: [[[-7, 30], [-8, 41]], [[5, 30], [6, 42]]],
});
export const MANOS = { relajada, abierta, punno: () => punno(), senalar: () => punno('fuera'), agarrar: () => punno(), sostener, pulgar: () => punno(null, 'arriba'), cadera };
export const NOMBRES_MANOS = ['relajada', 'abierta', 'punno', 'senalar', 'agarrar', 'sostener', 'pulgar', 'cadera'];

export const Mano = ({ tipo = 'relajada', x = 0, y = 0, rot = 0, esc = 0.7, voltea = false, piel = '#EFC3A0', unna, madera = false, objeto, trazo = 5, fino = 2, marcas }) => {
  const m = (MANOS[tipo] || relajada)(), palma = suave(m.palma), l = useLuz(), w = trazo / esc, f = fino / esc;
  const dorso = tipo === 'relajada' || tipo === 'cadera' || tipo === 'senalar';
  const Dedo = (q) => madera ? <Madera key={q.id} q={q} piel={piel} f={f} /> : <g key={q.id}>
    <Vol d={q.d} fill={piel} s={5} borde={2.2} fino={f} />
    {q.funde && <Recorte d={palma}><Plano d={circ(q.P[0][0], q.P[0][1], q.r0 * 0.98)} fill={piel} /></Recorte>}
    {(dorso && !q.funde && q.U.length > 1) && <Unna q={q} color={unna} f={f} />}
  </g>;
  return <Giro x={x} y={y} rot={rot} esc={esc} voltea={voltea}>
    <Contorno w={w} ds={[palma, ...m.atras.map((q) => q.d), ...m.delante.map((q) => q.d)]} />
    {m.atras.map(Dedo)}
    {m.objeto === 'debajo' && objeto}
    <Vol d={palma} fill={piel} s={7} borde={2.4} quieta={[l.dir[0], l.dir[1] * 0.35]} />
    {madera && <Linea d={suave([[-24, 32], [0, 37], [23, 32]], false)} w={f * 0.7} op={0.5} />}
    {!madera && m.lineas.map((p, i) => <Linea key={i} d={suave(p, false)} w={f * 0.75} op={0.55} />)}
    {m.objeto && m.objeto !== 'debajo' && objeto}
    {tipo === 'agarrar' && objeto}
    {tipo === 'sostener' && objeto}
    {m.delante.map(Dedo)}
    {marcas}
  </Giro>;
};
const Unna = ({ q, color, f }) => { const n = q.P.length - 1, e = q.P[n], u = q.U[n - 1], r = q.r1; return <g transform={`translate(${e[0]} ${e[1]}) rotate(${(-Math.atan2(u[0], u[1]) * 180) / Math.PI})`}><Plano d={`M${-r * 0.5} ${-r * 0.35}Q${-r * 0.55} ${r * 0.72} 0 ${r * 0.74}Q${r * 0.55} ${r * 0.72} ${r * 0.5} ${-r * 0.35}Q0 ${-r * 0.75} ${-r * 0.5} ${-r * 0.35}Z`} fill={color || '#F9DCC6'} op={0.85} /></g>; };
const Madera = ({ q, piel, f }) => <g>
  <Vol d={q.d} fill={piel} s={5} borde={2.2} fino={f} />
  {q.P.slice(1, -1).map((p, i) => { const u = q.U[i], r = lerp(q.r0, q.r1, (i + 1) / (q.P.length - 1)) * 0.98, n = [-u[1], u[0]]; return <g key={i}>{[-2.6, 2.6].map((k) => <Linea key={k} d={`M${p[0] + n[0] * r + u[0] * k} ${p[1] + n[1] * r + u[1] * k}Q${p[0] + u[0] * k * 2} ${p[1] + u[1] * k * 2} ${p[0] - n[0] * r + u[0] * k} ${p[1] - n[1] * r + u[1] * k}`} w={f * 0.8} />)}</g>; })}
  {q.funde && <Linea d={circ(q.P[0][0], q.P[0][1], q.r0 * 0.62)} w={f * 0.8} />}
</g>;

/* ---------- Manos añadidas para «El museo cuenta tres» (no salen en la hoja aprobada) ---------- */
// palma arriba: la mano se ve de canto, un poco desde arriba. El objeto se apoya en la palma.
MANOS.palma = () => ({
  atras: [D('in', [13, 52], [-4, 8, 10], [19, 14, 10], 7.6, 5.8), D('co', [7, 56], [-3, 8, 10], [21, 16, 11], 7.8, 6), D('an', [0, 56], [-2, 9, 11], [19, 15, 10], 7.6, 5.8)],
  palma: [[-13, -8], [-17, 8], [-21, 26], [-18, 46], [-8, 57], [6, 61], [17, 56], [20, 42], [18, 24], [15, 8], [13, -8]],
  delante: [D('me', [-11, 49], [0, 10, 12], [15, 12, 8], 7.2, 5.6, { funde: true }), D('pu', [15, 18], [62, -30], [19, 16], 9, 6.6, { funde: true })],
  lineas: [[[8, 14], [2, 30], [6, 48]], [[-10, 36], [-3, 44], [6, 52]]], objeto: 'encima',
});
// pinza: índice y pulgar sujetan un papel; los otros dedos cerrados
MANOS.pinza = () => ({
  atras: [D('in', [16, 46], [16, 12, 22], [19, 17, 11], 8.8, 6.6)],
  palma: [[-15, -8], [-19, 8], [-27, 24], [-29, 45], [-20, 57], [-2, 61], [16, 58], [27, 46], [27, 24], [20, 8], [15, -8]],
  delante: [D('me', [-20, 51], [172], [16], 7.8, 7.2), D('an', [-7, 54], [176], [19], 8.4, 7.6), D('co', [6, 55], [178], [20], 8.6, 7.8), D('pu', [21, 22], [42, -24, -8], [21, 18, 10], 9.6, 6.8, { funde: true })],
  lineas: [], objeto: 'debajo',
});
// alcanza: dedos muy separados y tensos
MANOS.alcanza = () => ({
  atras: [D('me', [-24, 43], [-32, 6], [19, 16], 7.4, 5.8), D('an', [-11, 51], [-12, 4], [24, 21], 8.2, 6.2), D('co', [5, 53], [3, 0], [27, 23], 8.6, 6.4), D('in', [20, 48], [20, -3], [24, 20], 8.6, 6.4)],
  palma: [[-15, -8], [-19, 8], [-30, 26], [-32, 43], [-22, 53], [-4, 59], [14, 58], [27, 50], [30, 36], [26, 14], [17, 2], [15, -8]],
  delante: [D('pu', [19, 20], [74, -14], [25, 21], 11, 7.2, { funde: true })],
  lineas: [[[17, 12], [10, 24], [12, 40]], [[-24, 38], [-8, 42], [8, 38]], [[-14, 26], [-17, 42]], [[1, 28], [2, 46]]],
});
export const NOMBRES_MANOS_EXTRA = ['palma', 'pinza', 'alcanza'];
