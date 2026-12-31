// Cara: ojos, cejas y bocas por separado, todo con números para poder mezclar entre estados.
import React from 'react';
import { recta, suave, lerp, lim, mezcla, cinta, circ } from './geo.js';
import { Linea, Plano, Recorte, useLuz } from './luz.jsx';

/* ---------- Ojo ----------
abierto 0..1 (párpado de arriba), inf 0..1 (sube el de abajo), incl = inclinación del párpado, feliz 0..1 = ojo en arco */
export const Ojo = ({ x, y, w = 17, h = 23, sx = 1, lado = 1, abierto = 1, inf = 0, incl = 0, feliz = 0, mira = [0, 0], iris = 1, color = '#4C9A5B', pupila = '#1B1430', raya = 5, pestana = 0, blanco = '#FBF7F4', parpado, orla = 1, tapa, agua = 0 }) => {
  const l = useLuz(), W = w * sx, N = 26, arr = [], aba = [];
  if (sx < 0.06) return null;
  const cierra = lim(abierto, 0, 1), cy = h * 0.16;
  for (let i = 0; i <= N; i++) {
    const u = -1 + (2 * i) / N, e = h * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(u), 2.35)), 1 / 2.1);
    const cur = 1 - u * u, pa = lerp(h * 0.55, -h * 1.12, cierra) - cur * h * 0.2 * cierra + (1 - cierra) * cur * h * 0.26 + lado * u * incl * h * 0.36;
    let t = Math.max(-e, Math.min(pa, e)), b = Math.min(e, lerp(h * 1.1, h * 0.12, inf) - cur * h * 0.24 * inf);
    if (feliz > 0) { const arco = cy - cur * h * 0.62; t = lerp(t, arco, feliz); b = lerp(b, arco + 0.5, feliz); }
    if (b < t) b = t;
    arr.push([x + u * W, y + t]); aba.push([x + u * W, y + b]);
  }
  const forma = recta([...arr, ...[...aba].reverse()]), alto = Math.max(...aba.map((p, i) => p[1] - arr[i][1]));
  const g = (i) => { const u = (i / N) * 2 - 1, f = lado * u; return raya * (0.45 + 0.55 * Math.pow(1 - u * u, 0.4)) * (1 + 0.28 * f) * orla; };
  const cresta = recta([...arr.map((p, i) => [p[0], p[1] - g(i) * 0.72]), ...[...arr].reverse().map((p, i) => [p[0], p[1] + g(N - i) * 0.34])]);
  const ix = x + mira[0] * W * 0.42 + sx * 0, iy = y + mira[1] * h * 0.34 + h * 0.04, R = w * 0.71 * iris, rx = R * lerp(1, sx, 0.8), ry = R * 1.16;
  const ext = lado > 0 ? N : 0, pe = arr[ext];
  // párpado macizo (muñeco): se ve la madera entre el borde del ojo y el corte
  const cuenca = tapa && circ(x, y, W, h);
  return <g>
    {tapa && feliz < 0.5 && <g><Recorte d={cuenca}><Plano d={cuenca} fill={tapa} /><Linea d={`M${x - W * 0.8} ${y - h * 0.3}q${W * 0.8} ${-h * 0.35} ${W * 1.6} 0`} w={1.6} op={0.35} /></Recorte><Linea d={cuenca} w={raya * 0.5} /></g>}
    {alto > 1.2 && <Recorte d={forma}>
      <Plano d={forma} fill={blanco} />
      <Plano d={circ(ix, iy, rx, ry)} fill={pupila} />
      <Plano d={circ(ix, iy + ry * 0.05, rx * 0.86, ry * 0.88)} fill={color} />
      <Recorte d={circ(ix, iy, rx, ry)}><Plano d={`M${ix - rx} ${iy - ry}H${ix + rx}V${iy - ry * 0.12}Q${ix} ${iy + ry * 0.12} ${ix - rx} ${iy - ry * 0.12}Z`} fill="#1B1430" op={0.38} /></Recorte>
      <Plano d={circ(ix, iy, rx * 0.5, ry * 0.52)} fill={pupila} />
      <Plano d={recta([...arr, ...[...arr].reverse().map(([a, b]) => [a, b + h * 0.24])])} mult />
      <path d={circ(ix - rx * 0.34, iy - ry * 0.4, rx * 0.3, ry * 0.3)} fill="#fff" />
      <path d={circ(ix + rx * 0.36, iy + ry * 0.42, rx * 0.15, ry * 0.14)} fill="#fff" opacity=".8" />
      {agua > 0 && <g><path d={circ(ix - rx * 0.3, iy - ry * 0.36, rx * lerp(0.3, 0.44, agua), ry * lerp(0.3, 0.42, agua))} fill="#fff" /><path d={circ(ix + rx * 0.4, iy + ry * 0.4, rx * 0.24 * agua, ry * 0.22 * agua)} fill="#fff" /><path d={circ(ix - rx * 0.28, iy + ry * 0.52, rx * 0.13 * agua, ry * 0.12 * agua)} fill="#fff" />
        <path d={recta([...aba, ...[...aba].reverse().map(([a, b], i) => [a, b - h * agua * (0.2 + 0.07 * Math.sin(i * 0.9))])])} fill="#BFE6F7" opacity=".9" /></g>}
    </Recorte>}
    <Linea d={recta(aba.slice(5, -4), false)} w={raya * 0.4} op={feliz > 0.5 || alto < 1.5 ? 0 : 0.75} />
    <path d={cresta} fill={l.linea} />
    {pestana > 0 && cierra > 0.25 && <path d={cinta([[pe[0] - lado * 3, pe[1] - 3], [pe[0] + lado * 3, pe[1] - 4], [pe[0] + lado * 7 * sx, pe[1] - 8]], [2.4, 1.8, 0.4])} fill={l.linea} />}
    {parpado && cierra > 0.3 && !(feliz > 0.5) && <Linea d={recta(arr.slice(4, -4).map(([a, b]) => [a, b - raya * 1.5 - h * 0.1]), false)} w={1.8} op={0.55} />}
  </g>;
};

/* Ojo simple del protagonista: óvalo oscuro con media luna de color y brillo; mismos parámetros que Ojo */
export const OjoSimple = ({ x, y, w = 13, h = 21, sx = 1, lado = 1, abierto = 1, inf = 0, incl = 0, feliz = 0, mira = [0, 0], iris = 1, color = '#5FC078', raya = 5, agua = 0 }) => {
  const l = useLuz(), N = 26, arr = [], aba = [], susto = lim((abierto - 1) / 0.15, 0, 1);
  if (sx < 0.06) return null;
  const W = w * sx * (1 + susto * 0.25), H = h * (1 + susto * 0.18), c = lim(abierto * 1.13, 0, 1), X = x + mira[0] * 7, Y = y + mira[1] * 5;
  for (let i = 0; i <= N; i++) {
    const u = -1 + (2 * i) / N, e = H * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(u), 2.1)), 0.5), cur = 1 - u * u;
    const pa = lerp(H * 0.45, -H * 1.15, c) + lado * u * incl * H * 0.42 + (1 - c) * cur * H * 0.18;
    let t = lim(pa, -e, e), b = Math.min(e, lerp(H * 1.2, H * 0.3, inf) - cur * H * 0.2 * inf);
    if (feliz > 0) { const a = H * 0.2 - cur * H * 0.72; t = lerp(t, a, feliz); b = lerp(b, a + 0.4, feliz); }
    if (c < 0.35) b = lerp(t, b, c / 0.35);
    if (b < t) b = t; arr.push([X + u * W, Y + t]); aba.push([X + u * W, Y + b]);
  }
  const d = recta([...arr, ...[...aba].reverse()]), alto = Math.max(...aba.map((p, i) => p[1] - arr[i][1])), ext = lado > 0 ? arr[N] : arr[0], k = c < 0.8 || feliz > 0.4;
  const linea = recta(feliz > 0.4 || c < 0.12 ? arr : arr.map((p) => p), false);
  return <g>
    <path d={d} fill={l.linea} stroke={l.linea} strokeWidth={feliz > 0.4 ? raya : 1} strokeLinejoin="round" strokeLinecap="round" />
    {alto > 6 && <Recorte d={d}>
      <Plano d={circ(X, Y + H * 0.34, W * 0.8 * iris, H * 0.56)} fill={color} />
      <Plano d={circ(X, Y - H * 0.02, W * 0.86, H * 0.62)} fill="#1F1733" />
      <path d={circ(X - W * 0.22, Y - H * 0.42 + (1 - c) * H * 0.35, W * 0.34, H * 0.25)} fill="#fff" />
      <path d={circ(X + W * 0.34, Y + H * 0.5, W * 0.15, H * 0.09)} fill="#fff" opacity=".85" />
      {agua > 0 && <g><path d={circ(X - W * 0.2, Y - H * 0.34 + (1 - c) * H * 0.35, W * lerp(0.34, 0.46, agua), H * lerp(0.25, 0.32, agua))} fill="#fff" /><path d={circ(X + W * 0.36, Y + H * 0.24, W * 0.24 * agua, H * 0.15 * agua)} fill="#fff" />
        <path d={recta([...aba, ...[...aba].reverse().map(([a, b], i) => [a, b - H * agua * (0.24 + 0.07 * Math.sin(i * 0.9))])])} fill="#BFE6F7" opacity=".9" /></g>}
    </Recorte>}
    {(k || incl) && <path d={linea} fill="none" stroke={l.linea} strokeWidth={raya * 0.95} strokeLinecap="round" strokeLinejoin="round" />}
    {k && feliz < 0.4 && <Linea d={`M${ext[0]} ${ext[1]}l${lado * 5 * sx} -2`} w={raya * 0.9} />}
  </g>;
};

/* ---------- Ceja ---------- ang + = enojo (baja hacia la nariz) */
export const Ceja = ({ x, y, largo = 34, grueso = 5, sx = 1, lado = 1, alto = 0, ang = 0, curva = 1, color, borde = false }) => {
  if (sx < 0.08) return null;
  const l = useLuz(), L = largo * sx, P = [-1, -0.35, 0.35, 1].map((u) => [x + (lado * u * L) / 2, y - alto + -u * ang * 9 - (1 - u * u) * 7 * curva]);
  const d = cinta(P, [grueso * 0.72, grueso, grueso * 0.86, grueso * 0.28]);
  return <g>{borde && <path d={d} fill="none" stroke={l.linea} strokeWidth={borde * 2} strokeLinejoin="round" />}<path d={d} fill={color ? l.c(color) : l.linea} /></g>;
};

/* ---------- Boca ----------
w ancho, a = subida del labio de arriba, b = bajada del de abajo, com = comisuras (+ sonríe), p = redondez, di = dientes arriba, db = abajo, len = lengua, lx = ladeo */
const B = (w, a, b, com, p, di = 0, db = 0, len = 0, lx = 0) => ({ w, a, b, com, p, di, db, len, lx });
export const BOCAS = {
  neutra: B(13, 0, 0, 1, 2, 0), M: B(12, 0, 0, -1, 2), A: B(17, 5, 24, 1, 2.4, 6, 0, 1), E: B(20, 4, 13, 2, 2.6, 6, 0, 0.8), I: B(22, 3, 8, 4, 2.6, 6, 0, 0.3),
  O: B(11.5, 10, 15, 0, 2.05, 0, 0, 0.6), U: B(6.5, 5, 7, 0, 2, 0, 0, 0), F: B(15, 3, 5, 0, 2.4, 6.5, 0, 0), L: B(17, 4, 14, 1, 2.4, 5, 0, 2), S: B(18, 4, 6, 2, 3, 6, 5, 0),
  sonrisaHabla: B(25, 2, 20, 8, 2.2, 7, 0, 1), sonrisa: B(20, 0, 0, 6, 2), risa: B(29, 3, 27, 9, 2.1, 8, 0, 1.1), triste: B(14, 0, 0, -6, 2), susto: B(12, 9, 18, -2, 2.1, 0, 0, 0.7),
  enojo: B(16, 4, 5, -6, 3, 5, 4, 0), mueca: B(16, 0, 0, 3, 2, 0, 0, 0, 6), pucheros: B(9, 0, 0, -4, 2), asombro: B(8, 6, 9, 0, 2, 0, 0, 0.4), llanto: B(24, 8, 14, -7, 2.4, 6, 0, 0.8),
  carcajada: B(31, 5, 25, 10, 2.1, 9, 0, 1.2), apretada: B(12, 0, 0, 2.5, 2, 0, 0, 0, 3), temblor: B(10, 0, 0, -2.5, 2, 0, 0, 0, -2), morro: B(10, 0, 0, -5.5, 2), dientes: B(19, 6, 8, -1, 3.2, 7, 7, 0), susurro: B(8.5, 3, 5, 0, 2, 0, 0, 0), tensa: B(15, 2.4, 3.4, 2, 3, 3, 3, 0),
};
export const VISEMAS = ['M', 'A', 'E', 'I', 'O', 'U', 'F', 'L', 'S', 'sonrisaHabla'];
export const Boca = ({ x, y, sx = 1, esc = 1, forma = 'neutra', raya = 4, giroLado = 0, fondo = '#4A1830', lengua = '#D9768A' }) => {
  const m = typeof forma === 'string' ? BOCAS[forma] || BOCAS.neutra : forma, l = useLuz(), N = 26, arr = [], aba = [];
  for (let i = 0; i <= N; i++) {
    const u = -1 + (2 * i) / N, c = Math.pow(1 - Math.pow(Math.abs(u), m.p), 1 / m.p), cc = 1 - u * u, X = x + u * m.w * esc * sx;
    const base = y - m.com * esc * (Math.abs(u) ** 2) + m.com * 0.4 * esc + u * -m.lx * esc * 0.6;
    arr.push([X, base - m.a * c * esc]); aba.push([X, base + m.b * c * esc]);
  }
  const abierta = m.a + m.b > 1.4, forma2 = recta([...arr, ...[...aba].reverse()]), f = esc;
  if (!abierta) return <g><Linea d={recta(arr, false)} w={raya} />{Math.abs(m.com) > 4.5 && <Linea d={`M${arr[N][0] - 1} ${arr[N][1] - 4}q4 2 ${m.com > 0 ? 3 : 2} 6`} w={raya * 0.6} op={m.lx ? 0.8 : 0} />}</g>;
  const sube = (v) => recta([...arr, ...[...arr].reverse().map(([a, b]) => [a, b + v * f])]);
  return <g>
    <Recorte d={forma2}>
      <Plano d={forma2} fill={fondo} />
      {m.len > 0 && <Plano d={circ(x + 1, y + (m.b + (m.len > 1.5 ? -m.b * 0.45 : 3)) * f, m.w * 0.72 * sx * f, (m.len > 1.5 ? 6.5 : 8) * f * Math.min(1, m.len))} fill={lengua} />}
      {m.di > 0 && <Plano d={sube(m.di)} fill="#FBF6EF" />}
      {m.db > 0 && <Plano d={recta([...aba, ...[...aba].reverse().map(([a, b]) => [a, b - m.db * f])])} fill="#EFE6E4" />}
    </Recorte>
    <path d={forma2} fill="none" stroke={l.linea} strokeWidth={raya * 0.85} strokeLinejoin="round" />
  </g>;
};

/* ---------- Expresiones ---------- ceja: alto, ang, curva; ojo: abierto, inf, incl, feliz, iris */
const X = (ceja, ojo, boca, extra = {}) => ({ ceja: { alto: 0, ang: 0, curva: 1, asim: 0, ...ceja }, ojo: { abierto: 0.88, inf: 0, incl: 0, feliz: 0, iris: 1, ...ojo }, boca, rubor: 0, sudor: 0, lagrima: 0, arruga: 0, mira: [0, 0], barbilla: 0, bigote: 0, ...extra }); // mira = hacia dónde se va la vista; barbilla < 0 = la sube
export const EXPRESIONES = {
  neutra: X({}, {}, 'neutra'),
  feliz: X({ alto: 5 }, { inf: 0.28, abierto: 0.95 }, 'sonrisa', { rubor: 0.6 }),
  riendo: X({ alto: 9 }, { feliz: 1 }, 'risa', { rubor: 0.8 }),
  curioso: X({ alto: 6, asim: 8 }, { abierto: 1, iris: 1.06 }, 'mueca'),
  sorprendido: X({ alto: 14, curva: 1.4 }, { abierto: 1.15, iris: 0.8 }, 'asombro'),
  asustado: X({ alto: 11, ang: -1.1, curva: 0.6 }, { abierto: 1.15, iris: 0.6 }, 'susto', { sudor: 1 }),
  enojado: X({ alto: -7, ang: 1.25, curva: 0.3 }, { abierto: 0.74, incl: -0.75, inf: 0.2 }, 'enojo', { arruga: 1 }),
  triste: X({ alto: 3, ang: -1.15, curva: 0.4 }, { abierto: 0.66, incl: 0.6 }, 'triste', { lagrima: 0.6 }),
  pensativo: X({ alto: 2, asim: 7, ang: 0.3 }, { abierto: 0.62 }, 'pucheros'),
  cansado: X({ alto: -1, curva: 0.3 }, { abierto: 0.42 }, 'neutra'),
  tierno: X({ alto: 5, ang: -0.6 }, { abierto: 0.86, inf: 0.22, iris: 1.1 }, 'sonrisa', { rubor: 0.7 }),
  // añadidas para «El museo cuenta tres»
  brillantes: X({ alto: 7, ang: -0.75 }, { abierto: 1, iris: 1.15, agua: 1 }, 'temblor', { rubor: 0.4 }),
  ternura: X({ alto: 2, ang: -0.95, curva: 0.7 }, { abierto: 0.72, inf: 0.2, agua: 0.55 }, 'apretada', { rubor: 0.55 }),
  ofendido: X({ alto: 11, ang: 0.35, curva: 1.5 }, { abierto: 0.46 }, 'morro'),
  susurro: X({ alto: 5, ang: 0.15 }, { abierto: 0.8, iris: 0.95 }, 'susurro'),
  carcajada: X({ alto: 12, curva: 1.3 }, { feliz: 1 }, 'carcajada', { rubor: 1, lagrima: 0.7 }),
  // las de PLANOS.md
  conmovido: X({ alto: 6, ang: -1.05, curva: 0.6 }, { abierto: 0.94, iris: 1.12, agua: 0.9 }, 'M', { rubor: 0.35 }),
  culpable: X({ alto: -1, ang: -0.75, curva: 0.3 }, { abierto: 0.58 }, 'M', { mira: [-0.6, 0.75] }),
  esfuerzo: X({ alto: -6, ang: 1.05, curva: 0.4 }, { abierto: 0.1, inf: 0.5 }, 'dientes', { rubor: 0.9, sudor: 0.9, arruga: 1 }),
  orgulloso: X({ alto: 9, ang: 0.1, curva: 1.3 }, { abierto: 0.52 }, 'sonrisa', { barbilla: -7, bigote: 1 }),
  sonrisa_valiente: X({ alto: 4, ang: -1.05, curva: 0.5 }, { abierto: 0.84, agua: 0.5 }, 'sonrisa', { rubor: 0.3 }),
  verguenza: X({ alto: 4, ang: -0.95, curva: 0.5 }, { abierto: 0.62, inf: 0.12 }, 'tensa', { rubor: 1.5, sudor: 0.9 }),
};
export const ALIAS_EXPRESION = { ojos_brillantes: 'brillantes', ternura_contenida: 'ternura', orgullo_ofendido: 'ofendido', 'vergüenza': 'verguenza', 'sonrisa valiente': 'sonrisa_valiente' };
// 'feliz' | {de:'neutra', a:'susto', t:0..1} | objeto propio
export const expresion = (e = 'neutra') => {
  if (typeof e === 'string') { const r = EXPRESIONES[ALIAS_EXPRESION[e] || e] || EXPRESIONES.neutra; return { ...r, boca: BOCAS[r.boca] }; }
  if (e.de) return mezcla(expresion(e.de), expresion(e.a), lim(e.t, 0, 1));
  return { ...expresion('neutra'), ...e, ...(typeof e.boca === 'string' ? { boca: BOCAS[e.boca] } : {}) };
};
export const boca = (b, base) => (b === undefined || b === null ? base : typeof b === 'string' ? BOCAS[b] : 't' in b ? mezcla(boca(b.de, base), boca(b.a, base), lim(b.t, 0, 1)) : b);
