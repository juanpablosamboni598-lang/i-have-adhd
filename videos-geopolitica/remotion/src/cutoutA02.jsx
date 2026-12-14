// Short a02 "Nudo doble": estilo CUTOUT 2D (personajes de cabeza grande, contorno grueso, fondos detallados, subtítulos por palabra
// y tarjeta de reloj que rebota), inspirado en un Short viral de animación 2D. Todo dibujo propio en SVG.
// 1080x1920 a 60 fps. Cámara con resorte y parallax de 5 capas, desenfoque de movimiento, partículas y texto cinético.
import React from 'react';
import { registerRoot, Composition, useCurrentFrame, Easing, spring, staticFile, delayRender, continueRender } from 'remotion';
import D from './dataA02.json';

const FPS = 60, W = 1080, H = 1920, SUELO = 1250;
if (typeof document !== 'undefined' && !window.__fuentesA02) {
  window.__fuentesA02 = true;
  const h = delayRender('fuentes');
  Promise.all([['Montserrat', 'fonts/montserrat900.woff2', '900'], ['Montserrat', 'fonts/montserrat800.woff2', '800']].map(([n, f, w]) =>
    new FontFace(n, `url(${staticFile(f)})`, { weight: w }).load().then((ff) => document.fonts.add(ff)))).then(() => continueRender(h));
}
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const EIO = Easing.bezier(0.65, 0, 0.35, 1), EOUT = Easing.bezier(0.16, 1, 0.3, 1), EIN = Easing.bezier(0.7, 0, 0.84, 0);
const tw = (t, t0, t1, a, b, e = EIO) => a + (b - a) * e(clamp((t - t0) / Math.max(1e-6, t1 - t0)));
const sp = (t, t0, config = { damping: 12, stiffness: 150, mass: 1 }) => (t < t0 ? 0 : spring({ frame: (t - t0) * FPS, fps: FPS, config }));
const rnd = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const nz = (t, s = 1, o = 0) => Math.sin(t * 1.7 * s + 1.3 + o) * 0.5 + Math.sin(t * 2.9 * s + 4.1 + o * 2) * 0.3 + Math.sin(t * 5.3 * s + o * 3) * 0.2;
const mix = (a, b, k) => a + (b - a) * k;
const pulso = (t, t0, d = 0.35) => (t < t0 || t > t0 + d ? 0 : Math.pow(1 - (t - t0) / d, 2));
const L = D.lineas;
const A = (i, fr = 0) => L[i].ini + fr * (L[i].fin - L[i].ini);
const WS = (i, s, fb = 0.5) => { const p = L[i].palabras.find((w) => w.w.toLowerCase().replace(/[^a-záéíóúñü]/g, '').startsWith(s)); return p ? p.ini : A(i, fb); };
const DENTRO = (t, i, j = i) => t >= A(i) && t < (j + 1 < L.length ? A(j + 1) : D.dur + 1);

const K = '#1E1A2B'; // contorno
const C = { piel: '#F7E6D8', pielS: '#E9CDBB', tomas: '#21A89B', estrella: '#FFD23F', lu: '#FF7AA8', mama: '#E8A93A', papa: '#5C9A4E', abuela: '#A98BD6', elias: '#8C5A3C',
  pelo: '#4A2C21', amarillo: '#FFD23F', blanco: '#FFFFFF', noche1: '#141A3E', noche2: '#3A2672', luna: '#FFF3C9' };

// ---------- personaje cutout (de frente / tres cuartos) ----------
const TIPOS = {
  tomas: { r: 74, bw: 116, bh: 140, leg: 92, arm: [52, 48], ropa: C.tomas, pant: '#2E3A66', pelo: 'tomas', logo: true },
  lu: { r: 66, bw: 92, bh: 104, leg: 66, arm: [40, 38], ropa: C.lu, pant: C.lu, pelo: 'lu' },
  mama: { r: 64, bw: 128, bh: 190, leg: 120, arm: [66, 60], ropa: C.mama, pant: '#6B3F2A', pelo: 'mama' },
  papa: { r: 66, bw: 138, bh: 196, leg: 124, arm: [68, 62], ropa: C.papa, pant: '#3A3A52', pelo: 'papa' },
  abuela: { r: 62, bw: 124, bh: 170, leg: 100, arm: [60, 54], ropa: C.abuela, pant: '#5B4A7A', pelo: 'abuela' },
  elias: { r: 66, bw: 140, bh: 180, leg: 110, arm: [64, 58], ropa: C.elias, pant: '#3F3A2E', pelo: 'elias' },
};
const POSE = {
  idle: { la: [12, 8], ra: [12, 8], ll: 6, rl: 6, tilt: 0, hd: 0 },
  wave: { la: [12, 8], ra: [150, 30], ll: 6, rl: 6, tilt: -3, hd: -6 },
  arms: { la: [100, 40], ra: [100, 40], ll: 10, rl: 10, tilt: 0, hd: 0 },
  cheer: { la: [150, -10], ra: [150, -10], ll: 12, rl: 12, tilt: 0, hd: -4 },
  point: { la: [12, 8], ra: [95, 0], ll: 6, rl: 8, tilt: 3, hd: 4 },
  thumb: { la: [12, 8], ra: [60, 110], ll: 6, rl: 6, tilt: -4, hd: -8 },
  hips: { la: [40, -100], ra: [40, -100], ll: 8, rl: 8, tilt: 0, hd: 6 },
  block: { la: [80, 10], ra: [80, 10], ll: 16, rl: 16, tilt: 0, hd: -4 },
  cry: { la: [30, 140], ra: [30, 140], ll: 4, rl: 4, tilt: 6, hd: 14 },
  hug: { la: [55, 95], ra: [55, 95], ll: 5, rl: 5, tilt: 0, hd: 8 },
  yell: { la: [70, 70], ra: [60, 130], ll: 8, rl: 8, tilt: -6, hd: -10 },
  scared: { la: [120, 110], ra: [120, 110], ll: 14, rl: 14, tilt: -4, hd: -6 },
  tie: { la: [40, 70], ra: [40, 70], ll: 18, rl: 18, tilt: 8, hd: 18 },
  climb: { la: [165, 10], ra: [150, 30], ll: 30, rl: -10, tilt: 0, hd: -10 },
  jump: { la: [140, 20], ra: [140, 20], ll: 40, rl: 30, tilt: -6, hd: -6 },
  stretch: { la: [165, -20], ra: [165, -20], ll: 6, rl: 6, tilt: -4, hd: -14 },
  telescope: { la: [70, 90], ra: [85, 85], ll: 8, rl: 8, tilt: 0, hd: -12 },
  sleep: { la: [20, 60], ra: [20, 60], ll: 4, rl: 4, tilt: 0, hd: 18 },
  grab: { la: [12, 8], ra: [60, 30], ll: 6, rl: 6, tilt: 6, hd: 10 },
};
const mixPose = (a, b, k) => ({ la: [mix(a.la[0], b.la[0], k), mix(a.la[1], b.la[1], k)], ra: [mix(a.ra[0], b.ra[0], k), mix(a.ra[1], b.ra[1], k)],
  ll: mix(a.ll, b.ll, k), rl: mix(a.rl, b.rl, k), tilt: mix(a.tilt, b.tilt, k), hd: mix(a.hd, b.hd, k) });
const caminar = (ph) => { const s = Math.sin(ph); return { la: [10 - 22 * s, 14], ra: [10 + 22 * s, 14], ll: 4 + 22 * s, rl: 4 - 22 * s, tilt: 2, hd: 0, bob: Math.abs(Math.cos(ph)) * 10 }; };

function Ojos({ cx, cy, r, f, face, t, blink, look = [0, 0] }) {
  const ex = r * 0.36, ey = cy - r * 0.05, rx = r * 0.2, ry = r * 0.27; const dx = f * r * 0.08 + look[0] * r * 0.06, dy = look[1] * r * 0.05;
  if (face.eyes === 'happy' || face.eyes === 'closed') return <g>{[-1, 1].map((k) => <path key={k} d={face.eyes === 'happy' ? `M${cx + k * ex + dx - rx},${ey + 4} Q${cx + k * ex + dx},${ey - ry} ${cx + k * ex + dx + rx},${ey + 4}` : `M${cx + k * ex + dx - rx},${ey} Q${cx + k * ex + dx},${ey + ry * 0.6} ${cx + k * ex + dx + rx},${ey}`} stroke={K} strokeWidth={7} fill="none" strokeLinecap="round" />)}</g>;
  if (face.eyes === 'squint') return <g>{[-1, 1].map((k) => [0, 1, 2].map((j) => <line key={k + '' + j} x1={cx + k * ex + dx - rx} x2={cx + k * ex + dx + rx} y1={ey - 8 + j * 8} y2={ey - 8 + j * 8} stroke={K} strokeWidth={5} strokeLinecap="round" />))}</g>;
  const wide = face.eyes === 'wide' ? 1.25 : 1, op = Math.max(0.08, 1 - blink);
  return (<g>{[-1, 1].map((k) => { const wink = face.eyes === 'wink' && k === 1;
    if (wink) return <path key={k} d={`M${cx + k * ex + dx - rx},${ey} Q${cx + k * ex + dx},${ey - ry * 0.8} ${cx + k * ex + dx + rx},${ey}`} stroke={K} strokeWidth={7} fill="none" strokeLinecap="round" />;
    return <g key={k}><ellipse cx={cx + k * ex + dx} cy={ey + dy} rx={rx * wide} ry={ry * wide * op} fill={K} />
      {op > 0.5 && <><circle cx={cx + k * ex + dx + rx * 0.35} cy={ey + dy - ry * 0.35} r={rx * 0.34} fill="#FFF" /><circle cx={cx + k * ex + dx - rx * 0.3} cy={ey + dy + ry * 0.3} r={rx * 0.15} fill="#FFF" /></>}</g>; })}
    {face.cry && [-1, 1].map((k) => { const ph = (t * 1.6 + k * 0.3) % 1; return <path key={'l' + k} d={`M${cx + k * ex * 1.2},${ey + ry + ph * 90} q-8,14 0,22 q8,-8 0,-22`} fill="#7FD3FF" stroke={K} strokeWidth={3} opacity={1 - ph} />; })}
  </g>);
}
function Boca({ cx, cy, r, face, t, talk }) {
  const my = cy + r * 0.42; const m = face.mouth;
  if (talk > 0 || m === 'talk') { const o = 0.3 + 0.7 * Math.abs(Math.sin(t * 19)) * (talk || 1); return <ellipse cx={cx} cy={my} rx={r * 0.16} ry={r * 0.06 + r * 0.14 * o} fill="#6B1F2A" stroke={K} strokeWidth={5} />; }
  if (m === 'O') return <ellipse cx={cx} cy={my + 4} rx={r * 0.11} ry={r * 0.15} fill="#6B1F2A" stroke={K} strokeWidth={5} />;
  if (m === 'grin' || m === 'open') return <path d={`M${cx - r * 0.26},${my - 6} Q${cx},${my + r * 0.36} ${cx + r * 0.26},${my - 6} Z`} fill="#6B1F2A" stroke={K} strokeWidth={5} strokeLinejoin="round" />;
  if (m === 'wail') return <path d={`M${cx - r * 0.24},${my + 14} Q${cx},${my - r * 0.2} ${cx + r * 0.24},${my + 14} Z`} fill="#6B1F2A" stroke={K} strokeWidth={5} strokeLinejoin="round" />;
  if (m === 'frown') return <path d={`M${cx - r * 0.18},${my + 10} Q${cx},${my - 6} ${cx + r * 0.18},${my + 10}`} stroke={K} strokeWidth={6} fill="none" strokeLinecap="round" />;
  if (m === 'flat') return <line x1={cx - r * 0.14} x2={cx + r * 0.14} y1={my + 4} y2={my + 4} stroke={K} strokeWidth={6} strokeLinecap="round" />;
  return <path d={`M${cx - r * 0.2},${my - 2} Q${cx},${my + r * 0.2} ${cx + r * 0.2},${my - 2}`} stroke={K} strokeWidth={6} fill="none" strokeLinecap="round" />;
}
function Pelo({ tipo, cx, cy, r, f }) {
  const s = { stroke: K, strokeWidth: 7, strokeLinejoin: 'round' };
  if (tipo === 'tomas') return <path d={`M${cx - r * 0.98},${cy - r * 0.05} Q${cx - r},${cy - r * 1.15} ${cx - r * 0.2},${cy - r * 1.02} L${cx - r * 0.05},${cy - r * 1.32} L${cx + r * 0.25},${cy - r * 1.0} L${cx + r * 0.55},${cy - r * 1.2} L${cx + r * 0.6},${cy - r * 0.9} Q${cx + r * 1.05},${cy - r * 0.7} ${cx + r * 0.98},${cy - r * 0.05} Q${cx + r * 0.6},${cy - r * 0.62} ${cx},${cy - r * 0.55} Q${cx - r * 0.6},${cy - r * 0.62} ${cx - r * 0.98},${cy - r * 0.05} Z`} fill={C.pelo} {...s} />;
  if (tipo === 'lu') return <g>{[-1, 1].map((k) => <g key={k}><circle cx={cx + k * r * 1.02} cy={cy - r * 0.1} r={r * 0.36} fill="#3B2218" {...s} /><path d={`M${cx + k * r * 0.86},${cy - r * 0.62} l${k * 26},-22 l${k * 6},30 z`} fill="#FF4F8B" {...s} /></g>)}
    <path d={`M${cx - r},${cy - r * 0.1} Q${cx - r * 0.95},${cy - r * 1.1} ${cx},${cy - r * 1.04} Q${cx + r * 0.95},${cy - r * 1.1} ${cx + r},${cy - r * 0.1} Q${cx + r * 0.3},${cy - r * 0.75} ${cx - r},${cy - r * 0.1} Z`} fill="#3B2218" {...s} /></g>;
  if (tipo === 'mama') return <g><circle cx={cx} cy={cy - r * 1.12} r={r * 0.42} fill="#7A3B22" {...s} /><path d={`M${cx - r * 1.02},${cy + r * 0.1} Q${cx - r * 1.1},${cy - r * 1.1} ${cx},${cy - r * 1.02} Q${cx + r * 1.1},${cy - r * 1.1} ${cx + r * 1.02},${cy + r * 0.1} Q${cx + r * 0.5},${cy - r * 0.6} ${cx - r * 0.2},${cy - r * 0.58} Q${cx - r * 0.8},${cy - r * 0.5} ${cx - r * 1.02},${cy + r * 0.1} Z`} fill="#7A3B22" {...s} /></g>;
  if (tipo === 'papa') return <g><path d={`M${cx - r * 0.96},${cy - r * 0.2} Q${cx - r * 0.9},${cy - r * 1.08} ${cx},${cy - r * 1.04} Q${cx + r * 0.9},${cy - r * 1.08} ${cx + r * 0.96},${cy - r * 0.2} Q${cx + r * 0.4},${cy - r * 0.72} ${cx - r * 0.96},${cy - r * 0.2} Z`} fill="#2C2018" {...s} />
    <path d={`M${cx - r * 0.34},${cy + r * 0.3} Q${cx},${cy + r * 0.12} ${cx + r * 0.34},${cy + r * 0.3} Q${cx},${cy + r * 0.42} ${cx - r * 0.34},${cy + r * 0.3} Z`} fill="#2C2018" {...s} strokeWidth={4} /></g>;
  if (tipo === 'abuela') return <g>{[-0.8, -0.4, 0, 0.4, 0.8].map((k, i) => <circle key={i} cx={cx + k * r} cy={cy - r * (0.92 - Math.abs(k) * 0.35)} r={r * 0.32} fill="#D9D6E6" {...s} strokeWidth={5} />)}
    {[-1, 1].map((k) => <circle key={'g' + k} cx={cx + k * r * 0.36} cy={cy - r * 0.05} r={r * 0.26} fill="none" stroke={K} strokeWidth={5} />)}</g>;
  if (tipo === 'elias') return <g><path d={`M${cx - r * 0.9},${cy + r * 0.2} Q${cx - r * 0.7},${cy + r * 1.4} ${cx},${cy + r * 1.3} Q${cx + r * 0.7},${cy + r * 1.4} ${cx + r * 0.9},${cy + r * 0.2} Q${cx},${cy + r * 0.62} ${cx - r * 0.9},${cy + r * 0.2} Z`} fill="#F0F0F4" {...s} />
    <path d={`M${cx - r * 1.1},${cy - r * 0.62} L${cx + r * 1.1},${cy - r * 0.62} L${cx + r * 0.7},${cy - r * 0.8} L${cx + r * 0.6},${cy - r * 1.35} L${cx - r * 0.6},${cy - r * 1.35} L${cx - r * 0.7},${cy - r * 0.8} Z`} fill="#6E5A3A" {...s} /></g>;
  return null;
}
function Persona({ tipo, x, y, s = 1, f = 1, pose, face = {}, t, talk = 0, look, blink = 0, conejo, sinPiernas, rot = 0 }) {
  const T = TIPOS[tipo]; const P = pose || POSE.idle;
  const bob = P.bob || 0; const breathe = Math.sin(t * 2.4 + x) * 2.5;
  const hipY = -T.leg + bob * 0.4, bh = T.bh + breathe, bw = T.bw;
  const top = hipY - bh; const neck = top + 6;
  const hr = T.r, hcx = Math.sin((P.tilt + P.hd) * Math.PI / 180) * hr * 0.6, hcy = neck - hr * 0.88;
  const limb = (x0, y0, a1, a2, l1, l2, side) => { const d = (a, l) => [Math.sin(a * Math.PI / 180) * l * side, Math.cos(a * Math.PI / 180) * l];
    const e = d(a1, l1), h = d(a1 + a2, l2); return [[x0 + e[0], y0 + e[1]], [x0 + e[0] + h[0], y0 + e[1] + h[1]]]; };
  const shY = top + 26, shX = bw * 0.44;
  const [eL, hL] = limb(-shX, shY, P.la[0], P.la[1], T.arm[0], T.arm[1], -1), [eR, hR] = limb(shX, shY, P.ra[0], P.ra[1], T.arm[0], T.arm[1], 1);
  const legL = limb(-bw * 0.22, hipY - 4, P.ll, 0, T.leg * 0.98, 0, -1)[0], legR = limb(bw * 0.22, hipY - 4, P.rl, 0, T.leg * 0.98, 0, 1)[0];
  const brazo = (e, h, x0, key) => <g key={key}><path d={`M${x0},${shY} L${e[0]},${e[1]} L${h[0]},${h[1]}`} stroke={K} strokeWidth={26} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    <path d={`M${x0},${shY} L${e[0]},${e[1]} L${h[0]},${h[1]}`} stroke={T.ropa} strokeWidth={16} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    <circle cx={h[0]} cy={h[1]} r={15} fill={C.piel} stroke={K} strokeWidth={6} /></g>;
  const pierna = (x0, p, key) => <g key={key}><path d={`M${x0},${hipY - 4} L${p[0]},${p[1]}`} stroke={K} strokeWidth={28} strokeLinecap="round" />
    <path d={`M${x0},${hipY - 4} L${p[0]},${p[1]}`} stroke={T.pant} strokeWidth={18} strokeLinecap="round" />
    <ellipse cx={p[0] + f * 8} cy={p[1] + 2} rx={24} ry={13} fill="#2A2438" stroke={K} strokeWidth={5} /></g>;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
      <ellipse cx={0} cy={4} rx={bw * 0.75} ry={14} fill="#000" opacity={0.22} />
      <g transform={`rotate(${P.tilt} 0 ${hipY})`}>
        {!sinPiernas && [pierna(-bw * 0.22, legL, 'l'), pierna(bw * 0.22, legR, 'r')]}
        {brazo(eL, hL, -shX, 'bl')}
        <path d={`M${-bw / 2},${hipY - 10} Q${-bw / 2 - 6},${top + 10} ${-bw * 0.3},${top} L${bw * 0.3},${top} Q${bw / 2 + 6},${top + 10} ${bw / 2},${hipY - 10} Q${bw / 2},${hipY + 6} ${bw * 0.35},${hipY + 6} L${-bw * 0.35},${hipY + 6} Q${-bw / 2},${hipY + 6} ${-bw / 2},${hipY - 10} Z`} fill={T.ropa} stroke={K} strokeWidth={7} strokeLinejoin="round" />
        <path d={`M${-bw * 0.42},${top + bh * 0.55} Q0,${top + bh * 0.62} ${bw * 0.42},${top + bh * 0.55}`} stroke="#000" strokeOpacity={0.15} strokeWidth={12} fill="none" />
        {T.logo && <path d="M0,-16 L5,-5 L17,-4 L8,4 L11,16 L0,9 L-11,16 L-8,4 L-17,-4 L-5,-5 Z" transform={`translate(0 ${top + bh * 0.42}) scale(1.4)`} fill={C.estrella} stroke={K} strokeWidth={3} />}
        {tipo === 'mama' && <path d={`M${-bw * 0.08},${top + 4} V${hipY}`} stroke={K} strokeWidth={4} />}
        <g transform={`rotate(${P.hd} 0 ${neck})`}>
          <circle cx={hcx} cy={hcy} r={hr} fill={C.piel} stroke={K} strokeWidth={7} />
          <ellipse cx={hcx - hr * 0.55} cy={hcy + hr * 0.3} rx={hr * 0.16} ry={hr * 0.09} fill="#FF8FA3" opacity={0.55} />
          <ellipse cx={hcx + hr * 0.55} cy={hcy + hr * 0.3} rx={hr * 0.16} ry={hr * 0.09} fill="#FF8FA3" opacity={0.55} />
          <Pelo tipo={T.pelo} cx={hcx} cy={hcy} r={hr} f={f} />
          <Ojos cx={hcx} cy={hcy} r={hr} f={f} face={face} t={t} blink={blink} look={look} />
          {T.pelo !== 'elias' && <Boca cx={hcx + f * hr * 0.06} cy={hcy} r={hr} face={face} t={t} talk={talk} />}
          {T.pelo === 'elias' && (talk > 0 || face.mouth === 'grin' || face.mouth === 'O') && <ellipse cx={hcx} cy={hcy + hr * 0.5} rx={hr * 0.18} ry={hr * (0.08 + 0.12 * Math.abs(Math.sin(t * 18)))} fill="#6B1F2A" stroke={K} strokeWidth={4} />}
        </g>
        {brazo(eR, hR, shX, 'br')}
        {conejo && <g transform={`translate(${(conejo === 'l' ? hL : hR)[0]} ${(conejo === 'l' ? hL : hR)[1] - 30}) rotate(${Math.sin(t * 3) * 6})`}><Conejo s={0.8} /></g>}
      </g>
    </g>);
}
function Conejo({ s = 1, x = 0, y = 0, rot = 0 }) {
  return <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    {[-1, 1].map((k) => <ellipse key={k} cx={k * 16} cy={-72} rx={12} ry={34} fill="#FFFFFF" stroke={K} strokeWidth={5} transform={`rotate(${k * 12} ${k * 16} -50)`} />)}
    <ellipse cx={0} cy={0} rx={36} ry={42} fill="#FFFFFF" stroke={K} strokeWidth={5} /><circle cx={0} cy={-38} r={30} fill="#FFFFFF" stroke={K} strokeWidth={5} />
    <circle cx={-10} cy={-42} r={4} fill={K} /><circle cx={10} cy={-42} r={4} fill={K} /><path d="M-6,-30 L0,-26 L6,-30" stroke={K} strokeWidth={3} fill="none" />
    <path d="M-24,-10 h48" stroke="#FF7AA8" strokeWidth={8} strokeLinecap="round" /></g>;
}

// ---------- casas flotantes ----------
const CASAS = [
  { id: 'a', x: 160, alto: 430, w: 230, h: 200, col: '#F2B84B', techo: '#C94F4F' },
  { id: 'b', x: 900, alto: 520, w: 250, h: 230, col: '#8FCB6B', techo: '#3F6FB5' },
  { id: 'c', x: 1180, alto: 380, w: 210, h: 190, col: '#E48AB0', techo: '#5B3F8C' },
  { id: 'casa', x: 1520, alto: 400, w: 280, h: 250, col: '#6FB7C9', techo: '#D9503F' },
  { id: 'd', x: 2150, alto: 470, w: 230, h: 210, col: '#C9A26F', techo: '#2F7F6F' },
  { id: 'e', x: 2480, alto: 560, w: 200, h: 180, col: '#9E8BE0', techo: '#E07A3F' },
];
function Casa({ x, y, w, h, col, techo, t, ojos, look = [0, 0], ventanaLu, interior, puerta = 0, nombre, rot = 0, pan }) {
  const lit = 0.85 + 0.15 * nz(t * 2, 2, x);
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot})`}>
      <rect x={-w / 2} y={-h} width={w} height={h} rx={10} fill={col} stroke={K} strokeWidth={8} />
      {Array.from({ length: Math.floor(h / 34) }).map((_, i) => <line key={i} x1={-w / 2 + 8} x2={w / 2 - 8} y1={-h + 24 + i * 34} y2={-h + 24 + i * 34} stroke="#000" strokeOpacity={0.08} strokeWidth={4} />)}
      <path d={`M${-w / 2 - 26},${-h + 4} L0,${-h - h * 0.62} L${w / 2 + 26},${-h + 4} Z`} fill={techo} stroke={K} strokeWidth={8} strokeLinejoin="round" />
      <rect x={w * 0.18} y={-h - h * 0.55} width={34} height={70} fill="#7A5A48" stroke={K} strokeWidth={6} />
      {pan && [0, 1, 2].map((i) => { const ph = (t * 0.5 + i / 3) % 1; return <circle key={i} cx={w * 0.18 + 17 + Math.sin(ph * 6 + i) * 14} cy={-h - h * 0.55 - ph * 140} r={14 + ph * 22} fill="#FFFFFF" opacity={0.5 * (1 - ph)} />; })}
      {interior ? <g><rect x={-w / 2 + 14} y={-h + 14} width={w - 28} height={h - 28} fill="#3B3150" stroke={K} strokeWidth={5} />{interior}</g> : <g>
        {[-1, 1].map((k) => <g key={k}>
          <rect x={k * w * 0.26 - 32} y={-h * 0.72} width={64} height={64} rx={6} fill={ventanaLu && k === 1 ? '#FFE7A3' : `rgba(255,214,120,${lit})`} stroke={K} strokeWidth={6} />
          {ojos ? <g><ellipse cx={k * w * 0.26 + look[0] * 10} cy={-h * 0.72 + 32 + look[1] * 10} rx={13} ry={17} fill={K} /><circle cx={k * w * 0.26 + look[0] * 10 + 5} cy={-h * 0.72 + 25 + look[1] * 10} r={5} fill="#FFF" /></g>
            : <><line x1={k * w * 0.26} x2={k * w * 0.26} y1={-h * 0.72} y2={-h * 0.72 + 64} stroke={K} strokeWidth={4} /><line x1={k * w * 0.26 - 32} x2={k * w * 0.26 + 32} y1={-h * 0.72 + 32} y2={-h * 0.72 + 32} stroke={K} strokeWidth={4} /></>}
        </g>)}
        <g transform={`translate(${-28} ${-96})`}><rect width={56} height={96} fill="#7A4A36" stroke={K} strokeWidth={6} /><g transform={`scale(${1 - 0.85 * puerta} 1)`}><rect width={56} height={96} fill="#A0634A" stroke={K} strokeWidth={6} /><circle cx={44} cy={52} r={5} fill={C.amarillo} /></g>
          {puerta > 0 && <rect x={0} y={0} width={56} height={96} fill="#FFE7A3" opacity={puerta * 0.9} />}</g>
        {ventanaLu && <g transform={`translate(${w * 0.26} ${-h * 0.72 + 50}) scale(0.42)`}><circle cx={0} cy={-40} r={60} fill={C.piel} stroke={K} strokeWidth={10} /><circle cx={-20} cy={-46} r={9} fill={K} /><circle cx={20} cy={-46} r={9} fill={K} />
          <path d="M-18,-18 Q0,0 18,-18" stroke={K} strokeWidth={8} fill="none" /><circle cx={-66} cy={-60} r={26} fill="#3B2218" stroke={K} strokeWidth={8} /><circle cx={66} cy={-60} r={26} fill="#3B2218" stroke={K} strokeWidth={8} /></g>}
      </g>}
      {nombre && <g transform={`translate(0 ${-h - 6})`}><rect x={-60} y={-34} width={120} height={40} rx={8} fill="#FFF3D6" stroke={K} strokeWidth={5} /><text y={-4} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={26} fill="#C94F4F">{nombre}</text></g>}
    </g>);
}
const Cuerda = ({ x1, y1, x2, y2, t, flojo = 0, col = '#E8D3A8' }) => { const mx = (x1 + x2) / 2 + Math.sin(t * 1.4 + x1) * 14 + flojo * 60, my = (y1 + y2) / 2 + flojo * 120;
  return <g><path d={`M${x1},${y1} Q${mx},${my} ${x2},${y2}`} stroke={K} strokeWidth={13} fill="none" strokeLinecap="round" /><path d={`M${x1},${y1} Q${mx},${my} ${x2},${y2}`} stroke={col} strokeWidth={6} fill="none" strokeLinecap="round" strokeDasharray="10 6" /></g>; };
const Estaca = ({ x, nudo = 0 }) => <g transform={`translate(${x} ${SUELO})`}><rect x={-12} y={-46} width={24} height={60} rx={4} fill="#8A5A3C" stroke={K} strokeWidth={6} />
  {nudo > 0 && <g><circle cx={0} cy={-30} r={14 + 6 * nudo} fill="#E8D3A8" stroke={K} strokeWidth={6} />{nudo > 1 && <circle cx={0} cy={-30} r={9} fill="none" stroke={K} strokeWidth={4} />}</g>}</g>;
const Farola = ({ x, t }) => <g transform={`translate(${x} ${SUELO})`}><circle cx={0} cy={-330} r={160} fill="url(#haloF)" opacity={0.8 + 0.1 * Math.sin(t * 3 + x)} />
  <rect x={-8} y={-320} width={16} height={320} fill="#2E2A40" stroke={K} strokeWidth={5} /><path d="M-30,-320 h60 l-10,-40 h-40 z" fill="#3A3550" stroke={K} strokeWidth={5} /><rect x={-18} y={-356} width={36} height={32} fill="#FFE9A8" /></g>;
const Arbol = ({ x, s = 1, col = '#2F6B4F', grande }) => <g transform={`translate(${x} ${SUELO}) scale(${s})`}><path d="M-26,0 Q-18,-120 -10,-200 L10,-200 Q18,-120 26,0 Z" fill="#6B4430" stroke={K} strokeWidth={7} />
  {[[-70, -230, 90], [60, -240, 95], [0, -310, 110], [-40, -330, 70], [50, -330, 70]].map(([cx, cy, r], i) => <circle key={i} cx={cx} cy={cy} r={r} fill={col} stroke={K} strokeWidth={7} />)}
  {grande && <path d="M-26,-60 Q-60,-90 -90,-80" stroke="#6B4430" strokeWidth={22} fill="none" strokeLinecap="round" />}</g>;
const Carpa = ({ x, abierta = 0, luz = 1, t }) => <g transform={`translate(${x} ${SUELO})`}>
  <circle cx={0} cy={-90} r={170} fill="url(#haloF)" opacity={0.6 * luz} />
  <path d="M-170,0 L0,-230 L170,0 Z" fill="#E86A4A" stroke={K} strokeWidth={8} strokeLinejoin="round" /><path d="M-60,0 L0,-230 L60,0 Z" fill={`rgba(255,220,140,${0.6 * luz})`} stroke={K} strokeWidth={6} />
  <path d={`M0,-230 L${-60 - 90 * abierta},0 L0,0 Z`} fill="#C9523A" stroke={K} strokeWidth={6} strokeLinejoin="round" /><path d={`M0,-230 L${60 + 90 * abierta},0 L0,0 Z`} fill="#C9523A" stroke={K} strokeWidth={6} strokeLinejoin="round" opacity={abierta > 0.95 ? 0 : 1} />
  <line x1={-170} y1={0} x2={-230} y2={30} stroke={K} strokeWidth={4} /><line x1={170} y1={0} x2={230} y2={30} stroke={K} strokeWidth={4} /></g>;
const Bici = ({ x, y = SUELO, ang, s = 1 }) => { const sp2 = (cx, cy, r) => [0, 1, 2, 3].map((i) => <line key={i} x1={cx} y1={cy} x2={cx + Math.cos(ang + i * 0.785) * r} y2={cy + Math.sin(ang + i * 0.785) * r} stroke={K} strokeWidth={3} />);
  return <g transform={`translate(${x} ${y}) scale(${s})`}>{[-90, 90].map((wx) => <g key={wx}><circle cx={wx} cy={-58} r={58} fill="none" stroke={K} strokeWidth={12} /><circle cx={wx} cy={-58} r={58} fill="none" stroke="#3A3550" strokeWidth={5} />{sp2(wx, -58, 54)}</g>)}
    <path d="M-90,-58 L-20,-60 L40,-150 L-40,-150 Z M40,-150 L90,-58 M-20,-60 L-40,-160" stroke={K} strokeWidth={14} fill="none" strokeLinejoin="round" /><path d="M-90,-58 L-20,-60 L40,-150 L-40,-150 Z M40,-150 L90,-58 M-20,-60 L-40,-160" stroke="#E84A5F" strokeWidth={7} fill="none" strokeLinejoin="round" />
    <path d="M30,-175 L70,-180" stroke={K} strokeWidth={12} strokeLinecap="round" /><rect x={-66} y={-172} width={54} height={14} rx={7} fill="#2A2438" /></g>; };

// ---------- mundo ----------
const XE = { elias: 620, pan: 250, casa: 1520, carpa: 1930, cerro: 3300, puente: 4000, maiz: 4700, bosque: 5500, conejo: 6150, claro: 7100, arbol: 7550 };
const YCIELO = -1300; // altura del pueblo del cielo
// cámara: {t, x, y, z, k}
const CAM = [];
const camAt = (t) => {
  let i = 0; while (i + 1 < CAM.length && CAM[i + 1].t <= t) i++;
  const k = CAM[i]; const b = { x: k.fx ? k.fx(t) : k.x, y: k.fy ? k.fy(t) : k.y, z: k.z, r: k.r || 0 };
  if (!i) return b;
  const a = camAt(k.t - 1e-4);
  const cfg = k.k === 'latigo' ? { damping: 20, stiffness: 120 } : k.k === 'grua' ? { damping: 30, stiffness: 16, mass: 1.6 } : { damping: 28, stiffness: 34, mass: 1.3 };
  const p = k.k === 'corte' ? 1 : sp(t, k.t, cfg);
  const drift = 1 + Math.min((t - k.t) * 0.01, 0.05);
  return { x: mix(a.x, b.x, p), y: mix(a.y, b.y, p), z: mix(a.z, b.z, p) * drift, r: mix(a.r, b.r, p) };
};
const memo = new Map(); const cam = (t) => { const kk = Math.round(t * FPS); if (!memo.has(kk)) memo.set(kk, camAt(t)); return memo.get(kk); };
const cy = (z, foco = 950) => Math.max(foco, SUELO - 480 / z); // mantiene el suelo encima de los subtítulos
const k = (t, x, z, k2 = 'suave', y) => CAM.push({ t, x, z, y: y ?? cy(z), k: k2 });
const casaBaja = (t) => mix(YCIELO + 760, SUELO - 20, EIO(clamp((t - A(28)) / (0.7 * (L[28].fin - L[28].ini)))));
const vuelo = (t) => { const u = EIO(clamp((t - A(29)) / (L[29].fin - L[29].ini + 0.2))); return { x: mix(XE.arbol - 160, XE.casa + 600, u), y: SUELO - 520 - Math.sin(u * Math.PI) * 300 + Math.sin(t * 2.2) * 20 }; };
const panY = (t) => SUELO - 380 - tw(t, A(3, 0.2), A(4, 1), 0, 1, EIN) * 2200;
// Plano por plano (anclados a la voz)
k(0, XE.casa - 220, 2.5, 'corte', SUELO - 330); k(A(0, 0.5), XE.casa - 90, 0.95, 'grua', 700);
k(A(1), XE.casa - 60, 1.9, 'latigo', SUELO - 120); k(A(1, 0.55), XE.casa - 20, 1.3, 'suave', 900);
k(A(2), XE.elias, 1.25, 'latigo'); k(A(2, 0.6), XE.elias + 40, 1.5, 'suave');
k(A(3), XE.pan, 1.0, 'corte', 800); k(A(3, 0.4), XE.pan, 1.0, 'grua', 250);
CAM.push({ t: A(4), x: XE.pan + 60, z: 1.0, k: 'corte', fy: (t) => panY(t) - 160 }); CAM.push({ t: A(4, 0.62), x: XE.pan + 60, z: 0.75, k: 'suave', fy: (t) => panY(t) - 60 });
k(A(5), XE.casa - 60, 2.1, 'latigo', SUELO - 110); k(A(5, 0.5), XE.casa - 60, 1.6, 'suave', SUELO - 160);
k(A(6), XE.casa - 30, 1.05, 'corte', 760); k(A(6, 0.55), XE.casa + 40, 1.85, 'suave');
k(A(7), XE.casa - 150, 1.6, 'latigo'); k(A(7, 0.65), XE.casa - 120, 1.95, 'suave', 1010);
k(A(8), XE.carpa - 60, 1.5, 'latigo'); k(A(9), XE.carpa - 160, 1.8, 'suave'); k(A(10), XE.carpa - 240, 1.5, 'suave'); k(A(10, 0.7), XE.casa - 60, 1.8, 'latigo', SUELO - 110);
k(A(11), XE.casa - 100, 0.9, 'corte', 750); k(A(11, 0.5), XE.casa - 60, 0.8, 'grua', 300);
k(A(12), XE.carpa - 30, 1.9, 'corte'); k(A(12, 0.45), XE.casa - 40, 1.1, 'suave', 980);
k(A(13), XE.casa, 1.35, 'corte', -560); k(A(13, 0.5), XE.casa, 1.25, 'grua', -660);
k(A(14), XE.elias, 1.9, 'latigo', SUELO - 340); k(A(15), XE.casa + 200, 1.0, 'latigo'); k(A(15, 0.8), 2700, 1.15, 'suave');
k(A(16), XE.cerro, 1.0, 'latigo', 820); k(A(16, 0.6), XE.cerro, 1.6, 'suave', SUELO - 520); k(A(17), XE.cerro + 100, 1.0, 'corte', 760);
k(A(18), XE.puente, 1.05, 'latigo'); k(A(18, 0.33), XE.maiz, 1.05, 'latigo'); k(A(18, 0.66), XE.bosque, 1.05, 'latigo');
k(A(19), XE.conejo - 140, 1.3, 'latigo'); k(A(19, 0.55), XE.conejo, 2.0, 'suave', SUELO - 120);
k(A(20), XE.claro, 0.9, 'corte', 900); k(A(20, 0.25), XE.claro + 100, 0.62, 'grua', YCIELO + 500);
k(A(21), XE.claro - 150, 0.95, 'suave', YCIELO + 250); k(A(22), XE.claro + 350, 1.1, 'latigo', YCIELO + 380);
k(A(23), XE.arbol - 100, 0.9, 'latigo', YCIELO + 700); k(A(23, 0.55), XE.arbol - 60, 1.5, 'suave', YCIELO + 520);
k(A(24), XE.arbol - 360, 1.6, 'corte', SUELO - 200); k(A(24, 0.5), XE.arbol - 250, 1.05, 'suave', 500);
k(A(25), XE.claro + 150, 1.1, 'latigo', 760); k(A(26), XE.arbol - 80, 1.1, 'latigo', 700); k(A(26, 0.6), XE.arbol - 40, 1.6, 'suave', SUELO - 160);
k(A(27), XE.arbol - 60, 0.6, 'corte', 60); k(A(27, 0.62), XE.arbol - 180, 1.7, 'latigo', SUELO - 210); CAM.push({ t: A(28), x: XE.arbol - 200, z: 0.85, k: 'latigo', fy: (t) => Math.min(casaBaja(t) - 150, 700) });
CAM.push({ t: A(29), x: 0, z: 0.8, k: 'suave', fx: (t) => vuelo(t).x, fy: (t) => vuelo(t).y - 260 });
k(A(30), XE.casa - 40, 1.6, 'corte'); k(A(31), XE.casa - 60, 1.9, 'corte', SUELO - 120); k(A(32), XE.casa - 60, 1.05, 'suave', 700); k(A(32, 0.4), XE.casa - 30, 0.72, 'grua', 520);
const SACU = [[A(11, 0.1), 16], [A(25, 0.2), 22], [A(25, 0.6), 20], [WS(12, 'no', 0.4), 6], [A(19, 0.5), 6], [WS(26, 'nudo', 0.75), 10]];

// ---------- personajes: claves {t, x, y?, p, f?, face, talk?, move?} ----------
function estado(keys, t, o = 0) {
  if (!keys.length || t < keys[0].t) return null;
  let i = 0; while (i + 1 < keys.length && keys[i + 1].t <= t) i++;
  const kk = keys[i], n = keys[i + 1], prev = keys[Math.max(0, i - 1)];
  if (kk.hide) return null;
  let x = kk.x, y = kk.y ?? SUELO, pose = POSE[kk.p] || POSE.idle, moving = false, f = kk.f ?? 1;
  if (n && n.move) { const u = EIO(clamp((t - kk.t) / (n.t - kk.t))); x = mix(kk.x, n.x, u); y = mix(kk.y ?? SUELO, n.y ?? SUELO, u); moving = u > 0 && u < 1 && Math.abs(n.x - kk.x) > 4; if (moving) f = Math.sign(n.x - kk.x); }
  if (moving && !kk.bici) pose = caminar(x / 60 * Math.PI);
  else if (!moving) { const pp = POSE[prev.p] || POSE.idle; pose = mixPose(i ? pp : pose, pose, clamp(sp(t, kk.t, { damping: 14, stiffness: 160 }), 0, 1.15)); }
  if (kk.p === 'cry' || kk.p === 'yell') pose = { ...pose, hd: pose.hd + Math.sin(t * 14) * 3 };
  const jumpY = kk.salto ? -Math.sin(clamp((t - kk.t) / kk.salto) * Math.PI) * 260 : 0;
  return { x, y: y + jumpY, pose, f, face: kk.face || {}, talk: kk.talk ? (t < kk.t + kk.talk ? 1 : 0) : 0, look: kk.look, conejo: kk.conejo, bici: kk.bici, moving, rot: kk.rot || 0, s: kk.s };
}
const F = (eyes, mouth, extra = {}) => ({ eyes, mouth, ...extra });
const TOMAS = [
  { t: 0, x: XE.casa - 220, p: 'idle', face: F('wide', 'O'), look: [0.6, -1] }, { t: A(0, 0.45), x: XE.casa - 220, p: 'point', face: F('wide', 'smile'), look: [1, -1] },
  { t: A(1, 0.3), x: XE.casa - 220, p: 'idle', face: F('open', 'smile') }, { t: A(1, 0.55), x: XE.casa - 120, move: 1, p: 'tie', face: F('happy', 'smile') }, { t: A(2), hide: 1 },
  { t: A(5), x: XE.casa - 120, p: 'tie', face: F('open', 'flat') }, { t: A(5, 0.5), x: XE.casa - 120, p: 'thumb', face: F('happy', 'grin') }, { t: A(6), hide: 1 },
  { t: A(6), x: XE.casa - 260, p: 'idle', face: F('open', 'smile'), f: 1, look: [1, -1] },
  { t: A(7), x: XE.casa - 150, p: 'thumb', face: F('wink', 'grin'), talk: 0 }, { t: WS(7, 'ya', 0.2), x: XE.casa - 150, p: 'thumb', face: F('wink', 'grin'), talk: 0.9 }, { t: WS(7, 'sin', 0.75), x: XE.casa - 150, p: 'hips', face: F('wink', 'smile') }, { t: A(8), hide: 1 },
  { t: A(8), x: XE.carpa - 260, p: 'idle', face: F('open', 'grin') }, { t: A(8, 0.6), x: XE.carpa - 80, move: 1, p: 'cheer', face: F('happy', 'grin') },
  { t: A(9, 0.5), x: XE.carpa - 80, p: 'block', face: F('open', 'flat'), f: -1, talk: 0 }, { t: WS(9, 'carpa', 0.8), x: XE.carpa - 80, p: 'block', face: F('open', 'smile'), f: -1, talk: 0.9 }, { t: A(10, 0.6), hide: 1 },
  { t: A(12), x: XE.carpa, p: 'idle', face: F('open', 'smile') }, { t: WS(12, 'no', 0.4), x: XE.carpa - 30, p: 'scared', face: F('wide', 'O') }, { t: A(13), hide: 1 },
  { t: A(15), x: XE.casa + 40, p: 'idle', bici: 1, face: F('open', 'flat') }, { t: A(15, 0.8), x: 2750, move: 1, bici: 1, p: 'idle', face: F('open', 'flat') }, { t: A(15, 0.82), x: 2750, bici: 1, p: 'idle', face: F('squint', 'frown') },
  { t: A(16), x: XE.cerro - 300, p: 'idle', y: SUELO - 40, face: F('open', 'flat') }, { t: A(16, 0.55), x: XE.cerro, y: SUELO - 260, move: 1, p: 'telescope', face: F('open', 'flat') }, { t: A(17), hide: 1 },
  { t: A(18), x: XE.puente - 600, bici: 1, p: 'idle', face: F('open', 'flat') }, { t: A(19), x: XE.conejo - 260, move: 1, bici: 1, p: 'idle', face: F('open', 'flat') },
  { t: A(19, 0.05), x: XE.conejo - 260, bici: 1, p: 'idle', face: F('wide', 'O') }, { t: A(19, 0.4), x: XE.conejo - 120, p: 'grab', face: F('wide', 'O') }, { t: A(19, 0.55), x: XE.conejo - 120, p: 'hug', face: F('happy', 'smile'), conejo: 'r' }, { t: A(20), hide: 1 },
  { t: A(20), x: XE.claro - 200, p: 'idle', face: F('wide', 'O'), look: [0, -1] }, { t: A(21), hide: 1 },
  { t: A(24), x: XE.arbol - 420, p: 'hips', face: F('open', 'flat', { brow: 1 }), look: [1, -1] }, { t: A(24, 0.5), x: XE.arbol - 420, p: 'idle', face: F('open', 'flat'), look: [1, -1] },
  { t: A(25), x: XE.claro - 100, p: 'idle', face: F('wide', 'O') }, { t: A(25, 0.15), x: XE.claro + 120, move: 1, p: 'jump', face: F('wide', 'O'), salto: 0.6 }, { t: A(25, 0.5), x: XE.claro + 320, move: 1, p: 'scared', face: F('wide', 'O') },
  { t: A(25, 0.62), x: XE.claro + 340, p: 'jump', face: F('wide', 'O'), salto: 0.5 }, { t: A(26), x: XE.arbol - 150, y: SUELO - 260, p: 'climb', face: F('open', 'flat') },
  { t: A(26, 0.45), x: XE.arbol - 120, y: SUELO, move: 1, p: 'tie', face: F('open', 'flat') }, { t: WS(26, 'nudo', 0.75), x: XE.arbol - 120, p: 'tie', face: F('happy', 'grin') },
  { t: A(27), x: XE.arbol - 180, p: 'idle', face: F('wide', 'flat'), look: [0, -1] }, { t: A(28, 0.5), x: XE.arbol - 360, p: 'idle', face: F('happy', 'smile'), look: [1, 0] }, { t: A(28, 0.8), x: XE.arbol - 360, p: 'cheer', face: F('happy', 'grin') }, { t: A(29), hide: 1 },
  { t: A(30), x: XE.casa + 140, p: 'idle', face: F('happy', 'smile'), conejo: 'r' }, { t: WS(30, 'lu', 0.75), x: XE.casa + 140, p: 'idle', face: F('wide', 'O') }, { t: A(31), hide: 1 },
  { t: A(31), x: XE.casa - 120, p: 'tie', face: F('open', 'flat') }, { t: A(31, 0.6), x: XE.casa - 120, p: 'thumb', face: F('happy', 'smile') }, { t: A(32), x: XE.casa - 120, p: 'idle', face: F('open', 'smile'), look: [0, -1] },
];
const LU = [
  { t: A(9), x: XE.carpa - 420, p: 'hug', face: F('open', 'smile'), conejo: 'r' }, { t: A(9, 0.45), x: XE.carpa - 240, move: 1, p: 'hug', face: F('open', 'grin'), conejo: 'r' },
  { t: WS(9, 'carpa', 0.8) + 0.3, x: XE.carpa - 240, p: 'cry', face: F('closed', 'wail', { cry: 1 }), conejo: 'r' }, { t: A(10), x: XE.carpa - 240, p: 'cry', face: F('closed', 'wail', { cry: 1 }), conejo: 'r' },
  { t: A(10, 0.6), x: XE.casa + 80, move: 1, p: 'cry', face: F('closed', 'wail', { cry: 1 }), conejo: 'r' }, { t: A(10, 0.62), hide: 1 },
];
const MAMA = [{ t: A(6, 0.35), x: XE.casa + 150, p: 'hips', face: F('open', 'flat'), f: -1 }, { t: WS(6, 'tomás', 0.65), x: XE.casa + 150, p: 'point', face: F('open', 'open'), f: -1, talk: 1.1 }, { t: A(7, 0.4), hide: 1 }];
const ELIAS = (t) => {
  if (DENTRO(t, 2)) return { x: XE.elias, y: SUELO - 170, pose: POSE.sleep, f: 1, face: F('closed', 'flat'), talk: 0 };
  if (DENTRO(t, 14)) return { x: XE.elias, y: SUELO - 170, pose: t > A(14, 0.3) ? POSE.yell : POSE.sleep, f: 1, face: t > A(14, 0.3) ? F('open', 'open') : F('closed', 'flat'), talk: t > A(14, 0.3) && t < A(14, 1) ? 1 : 0 };
  return null;
};
const PAPA = [{ t: A(30), x: XE.casa - 120, p: 'stretch', face: F('happy', 'open'), talk: 1.6 }, { t: A(30, 0.45), x: XE.casa - 120, p: 'cheer', face: F('happy', 'grin') }, { t: A(31), hide: 1 }];
const LU2 = [{ t: A(30), x: XE.casa + 330, p: 'idle', face: F('open', 'flat'), f: -1 }, { t: WS(30, 'lu', 0.75), x: XE.casa + 200, move: 1, p: 'hug', face: F('happy', 'grin'), f: -1, conejo: 'l' }, { t: A(31), hide: 1 }];

// ---------- tarjeta de reloj (arriba a la derecha, rebota al cambiar) ----------
const RELOJ = [[A(8), 'VIERNES', '21:30'], [A(11), 'VIERNES', '00:00'], [A(15), 'SÁBADO', '00:40'], [A(20), 'SÁBADO', '01:30'], [A(28), 'SÁBADO', '04:10'], [A(30), 'SÁBADO', '07:00'], [A(31), 'CADA', 'NOCHE']];
function Tarjeta({ t }) {
  let cur = null, t0 = 0; for (const [tt, a, b] of RELOJ) if (t >= tt) { cur = [a, b]; t0 = tt; }
  if (!cur) return null; const k = sp(t, t0, { damping: 8, stiffness: 220 });
  return <g transform={`translate(870 300) rotate(${6 - 6 * clamp(k)}) scale(${0.6 + 0.4 * k})`}>
    <rect x={-120} y={-80} width={240} height={170} rx={20} fill="#FFFFFF" stroke={K} strokeWidth={7} />
    <path d="M-120,-60 Q-120,-80 -100,-80 L100,-80 Q120,-80 120,-60 L120,-20 L-120,-20 Z" fill="#E84A5F" stroke={K} strokeWidth={7} />
    {[-60, 60].map((x) => <rect key={x} x={x - 9} y={-100} width={18} height={40} rx={9} fill="#C9C6D6" stroke={K} strokeWidth={5} />)}
    <text y={-34} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={30} fill="#FFF">{cur[0]}</text>
    <text y={52} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={cur[1].length > 5 ? 46 : 60} fill={K}>{cur[1]}</text></g>;
}
// ---------- subtítulos palabra por palabra ----------
let _cv = null; const medir = (txt, fs) => { if (typeof document === 'undefined') return txt.length * fs * 0.7; _cv = _cv || document.createElement('canvas').getContext('2d'); _cv.font = `900 ${fs}px Montserrat`; return _cv.measureText(txt).width; };
const BLOQ = []; L.forEach((l, li) => { let cur = []; const push = () => { if (cur.length) BLOQ.push({ li, w: cur }); cur = []; };
  l.palabras.forEach((p) => { const len = cur.reduce((s, q) => s + q.w.length + 1, 0); if (cur.length >= 3 || len + p.w.length > 16) push(); cur.push(p); if (/[.,;:?!…»]$/.test(p.w)) push(); }); push(); });
function Subs({ t }) {
  let b = null; for (let i = 0; i < BLOQ.length; i++) { const nx = BLOQ[i + 1]; const fin = nx && nx.li === BLOQ[i].li ? nx.w[0].ini : L[BLOQ[i].li].fin + 0.12; if (t >= BLOQ[i].w[0].ini - 0.05 && t < fin) b = BLOQ[i]; }
  if (!b) return null;
  const words = b.w.map((p) => p.w); const tot = words.join(' ').length; const fs = tot > 13 ? 70 : 84;
  const lines = [[]]; let acc = 0; words.forEach((w, i) => { if (acc + w.length > 13 && lines[lines.length - 1].length) { lines.push([]); acc = 0; } lines[lines.length - 1].push(i); acc += w.length + 1; });
  const k0 = sp(t, b.w[0].ini - 0.06, { damping: 11, stiffness: 260 });
  return <g transform={`translate(540 1545) scale(${0.75 + 0.25 * k0}) rotate(${(1 - clamp(k0)) * -4}) translate(-540 -1545)`}>{lines.map((ln, li) => { const y = 1545 + li * (fs + 10) - (lines.length - 1) * (fs + 10) / 2;
    return <text key={li} x={540} y={y} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={fs} stroke={K} strokeWidth={15} paintOrder="stroke" strokeLinejoin="round">
      {ln.map((i, n) => { const p = b.w[i]; const kk = sp(t, p.ini - 0.04, { damping: 9, stiffness: 300 }); const act = t >= p.ini && t < p.fin + 0.1;
        const col = p.kw ? C.amarillo : act ? '#FFFFFF' : '#E9E4F7';
        return <tspan key={i} fill={col} fillOpacity={clamp(0.15 + kk)} strokeOpacity={clamp(0.15 + kk)} fontSize={fs * (act ? 1.08 : 1) * (0.9 + 0.1 * clamp(kk))}>{(n ? ' ' : '') + words[i]}</tspan>; })}</text>; })}</g>;
}

// ---------- capas del mundo ----------
const amanecer = (t) => (t >= A(30) && t < A(31) ? 1 : 0);
function Cielo({ t, c }) {
  const dia = amanecer(t);
  return <g>
    <rect width={W} height={H} fill={dia ? 'url(#cieloDia)' : 'url(#cieloNoche)'} />
    {!dia && Array.from({ length: 90 }).map((_, i) => { const sx = ((rnd(i) * 2400 - c.x * 0.05) % 1400 + 1400) % 1400 - 160, sy = rnd(i + 99) * 1500 - 200 - (c.y - 900) * 0.05;
      return <circle key={i} cx={sx} cy={sy} r={1.5 + rnd(i + 5) * 3} fill="#FFFFFF" opacity={0.4 + 0.6 * Math.abs(Math.sin(t * (0.8 + rnd(i) * 2) + i))} />; })}
    {!dia && <g transform={`translate(${820 - c.x * 0.03} ${360 - (c.y - 900) * 0.08})`}><circle r={150} fill="url(#haloL)" /><circle r={78} fill={C.luna} stroke={K} strokeWidth={6} /><circle cx={-22} cy={-14} r={14} fill="#F0DFA8" /><circle cx={24} cy={18} r={10} fill="#F0DFA8" /></g>}
    {(DENTRO(t, 32) || DENTRO(t, 16)) && Array.from({ length: 16 }).map((_, i) => <g key={'lz' + i} transform={`translate(${660 + rnd(i) * 300 - c.x * 0.02 + 30} ${300 + rnd(i + 4) * 160 + Math.sin(t * 2 + i) * 6 - (c.y - 900) * 0.08})`}><circle r={18} fill="#FFE08A" opacity={0.25 + 0.15 * Math.sin(t * 3 + i)} /><rect x={-6} y={-6} width={12} height={12} fill="#FFE08A" /></g>)}
    {dia && <g transform={`translate(${780} ${520})`}><circle r={200} fill="url(#haloS)" /><circle r={90} fill="#FFD86B" stroke={K} strokeWidth={6} /></g>}
  </g>;
}
function Lejos({ t, c }) { // montañas y siluetas de la ciudad (parallax 0.3 / 0.55)
  const dia = amanecer(t);
  const capa = (d, el, key) => <g key={key} transform={`translate(${W / 2} 900) scale(${Math.pow(c.z, 0.5 + d * 0.5)}) translate(${-c.x * d} ${-(c.y) * (0.4 + d * 0.5)})`}>{el}</g>;
  return <g>
    {capa(0.3, <path d={`M-1500,${SUELO - 120} ${Array.from({ length: 26 }).map((_, i) => `L${-1500 + i * 300},${SUELO - 260 - rnd(i) * 260}`).join(' ')} L6300,${SUELO + 2000} L-1500,${SUELO + 2000} Z`} fill={dia ? '#9FB8E0' : '#28245A'} stroke={K} strokeWidth={5} />, 'm')}
    {capa(0.55, <g>{Array.from({ length: 40 }).map((_, i) => { const x = -900 + i * 120, h = 140 + rnd(i + 3) * 220; return <g key={i}><rect x={x} y={SUELO - h} width={110} height={h + 800} fill={dia ? '#7C95C4' : '#1F1C46'} stroke={K} strokeWidth={4} />
      {!dia && [0, 1, 2].map((j) => rnd(i * 3 + j) > 0.5 ? <rect key={j} x={x + 16 + j * 30} y={SUELO - h + 26 + (j % 2) * 40} width={16} height={20} fill="#FFD777" opacity={0.7} /> : null)}</g>; })}</g>, 'c')}
  </g>;
}
function Suelo({ t, c, dia }) {
  const x0 = c.x - 640 / c.z, x1 = c.x + 640 / c.z; const out = [];
  const ciudad = (x) => x < 2500;
  // banqueta + bordillo + calle empedrada (ciudad) / pasto + camino de tierra (afuera)
  out.push(<rect key="base" x={x0 - 100} y={SUELO} width={x1 - x0 + 200} height={1400} fill={dia ? '#6E8F5A' : '#1E2E3A'} />);
  if (x0 < 2500) { const xe = Math.min(x1, 2500) + 60;
    out.push(<rect key="ban" x={x0 - 60} y={SUELO} width={xe - x0 + 60} height={70} fill={dia ? '#C9B79A' : '#4E4870'} stroke={K} strokeWidth={6} />);
    for (let x = Math.floor(x0 / 90) * 90; x < xe; x += 90) out.push(<line key={'j' + x} x1={x} x2={x - 14} y1={SUELO + 4} y2={SUELO + 66} stroke={K} strokeOpacity={0.35} strokeWidth={4} />);
    out.push(<rect key="bord" x={x0 - 60} y={SUELO + 70} width={xe - x0 + 60} height={22} fill={dia ? '#9C8B70' : '#38325A'} stroke={K} strokeWidth={5} />);
    out.push(<rect key="calle" x={x0 - 60} y={SUELO + 92} width={xe - x0 + 60} height={1300} fill={dia ? '#8A7F78' : '#2C2944'} />);
    for (let r = 0; r < 14; r++) { const yy = SUELO + 104 + r * 38; for (let x = Math.floor(x0 / 64) * 64 - (r % 2) * 32; x < xe; x += 64) { const n = rnd(x * 0.37 + r * 11);
      out.push(<rect key={'p' + r + '_' + x} x={x + 3} y={yy} width={58} height={32} rx={12} fill={dia ? '#9A8F88' : n > 0.5 ? '#3A3658' : '#34304F'} stroke={K} strokeOpacity={0.55} strokeWidth={3} />); } }
    [60, 1050, 1780, 2320].forEach((lx) => { if (lx > x0 - 300 && lx < x1 + 300 && !dia) out.push(<ellipse key={'ch' + lx} cx={lx + 20} cy={SUELO + 260} rx={150} ry={36} fill="#FFD777" opacity={0.16 + 0.04 * Math.sin(t * 3 + lx)} />); });
    out.push(<g key="alc" transform={`translate(1250 ${SUELO + 300})`}><ellipse rx={70} ry={20} fill="#1A1830" stroke={K} strokeWidth={5} /><path d="M-50,0 h100 M-30,-12 v24 M0,-16 v32 M30,-12 v24" stroke="#4E4870" strokeWidth={4} /></g>);
  }
  if (x1 > 2400) { const xs = Math.max(2400, x0 - 60);
    out.push(<path key="cam" d={`M${xs},${SUELO + 40} L${x1 + 60},${SUELO + 40} L${x1 + 60},${SUELO + 170} L${xs},${SUELO + 170} Z`} fill={dia ? '#C9A26F' : '#4A3B3A'} stroke={K} strokeWidth={5} />);
    for (let x = Math.floor(xs / 70) * 70; x < x1 + 60; x += 70) { const n = rnd(x * 0.13);
      out.push(<path key={'h' + x} d={`M${x},${SUELO + 6} l8,-28 l6,24 l8,-34 l6,36`} stroke={dia ? '#3F7F3F' : '#2F5A4A'} strokeWidth={6} fill="none" strokeLinejoin="round" />);
      if (n > 0.7) out.push(<g key={'f' + x} transform={`translate(${x + 30} ${SUELO + 250 + n * 200}) rotate(${Math.sin(t * 2 + x) * 8})`}><line y2={-40} stroke="#2F5A4A" strokeWidth={5} />{[0, 72, 144, 216, 288].map((a) => <circle key={a} cx={Math.cos(a * Math.PI / 180) * 12} cy={-40 + Math.sin(a * Math.PI / 180) * 12} r={9} fill={n > 0.85 ? '#FF9FC0' : '#FFE07A'} stroke={K} strokeWidth={3} />)}<circle cy={-40} r={7} fill="#FF8A3D" stroke={K} strokeWidth={3} /></g>);
      if (n < 0.25) out.push(<ellipse key={'r' + x} cx={x + 20} cy={SUELO + 320 + n * 600} rx={34} ry={18} fill={dia ? '#8C8C8C' : '#3A3F55'} stroke={K} strokeWidth={4} />); }
  }
  // luciérnagas / polvo flotando (partículas)
  if (!dia) for (let i = 0; i < 14; i++) { const u = (t * 0.07 + rnd(i)) % 1; const px = x0 + rnd(i + 3) * (x1 - x0), py = SUELO - 80 - u * 700 + Math.sin(t * 2 + i) * 30;
    out.push(<circle key={'lu' + i} cx={px + Math.sin(t + i) * 40} cy={py} r={4 + rnd(i) * 3} fill="#FFF3A8" opacity={0.8 * Math.sin(u * Math.PI)} filter="url(#brillo)" />); }
  return <g>{out}</g>;
}
function Mundo({ t, c }) {
  const dia = amanecer(t);
  const casaUp = DENTRO(t, 11, 29) ? 1 : 0; // la casa de Tomás se fue (noche del viento) hasta que vuelve
  const vientoK = DENTRO(t, 11) ? tw(t, A(11, 0.35), A(11, 1), 0, 1, EIN) : 0;
  const blink = (o) => (Math.sin(t * 1.3 + o * 3) > 0.985 ? 1 : 0);
  const per = (tipo, e, o = 0, extra = {}) => e ? <Persona key={tipo + o} tipo={tipo} {...e} pose={e.pose} t={t} blink={blink(o)} s={(e.s || 1) * (extra.s || 1)} rot={e.rot} /> : null;
  const tomas = estado(TOMAS, t, 0.1);
  const bob = (i) => Math.sin(t * 1.2 + i * 1.7) * 14;
  // casa principal
  const casaY = (() => {
    const base = SUELO - CASAS[3].alto + bob(3);
    if (t < A(11)) return base;
    if (DENTRO(t, 11)) return base - vientoK * 900;
        if (DENTRO(t, 30, 32)) return base;
    return null;
  })();
  const ventanaLu = DENTRO(t, 20, 27);
  return <g>
    {/* suelo, calle y adoquines */}
<Suelo t={t} c={c} dia={dia} />
    {[60, 1050, 1780, 2320].map((x) => <Farola key={x} x={x} t={t} />)}
    {/* don Elías: hamaca y estaca con la cuerda cortada */}
    <g>
      <rect x={XE.elias - 170} y={SUELO - 300} width={22} height={300} fill="#8A5A3C" stroke={K} strokeWidth={6} /><rect x={XE.elias + 150} y={SUELO - 300} width={22} height={300} fill="#8A5A3C" stroke={K} strokeWidth={6} />
      <path d={`M${XE.elias - 160},${SUELO - 270} Q${XE.elias},${SUELO - 120 + Math.sin(t * 1.8) * 10} ${XE.elias + 160},${SUELO - 270}`} stroke={K} strokeWidth={34} fill="none" />
      <path d={`M${XE.elias - 160},${SUELO - 270} Q${XE.elias},${SUELO - 120 + Math.sin(t * 1.8) * 10} ${XE.elias + 160},${SUELO - 270}`} stroke="#E86A4A" strokeWidth={24} fill="none" strokeDasharray="20 10" />
      <Estaca x={XE.elias + 260} nudo={1} /><path d={`M${XE.elias + 260},${SUELO - 30} q40,-20 60,10 q10,20 -10,24`} stroke="#E8D3A8" strokeWidth={8} fill="none" />
      {ELIAS(t) && <g transform={`rotate(${-8} ${XE.elias} ${SUELO - 170})`}>{per('elias', ELIAS(t), 4, { s: 0.85 })}</g>}
      {ELIAS(t) && t < A(14, 0.3) && [0, 1, 2].map((i) => { const ph = (t * 0.7 + i / 3) % 1; return <text key={i} x={XE.elias + 40 + ph * 80} y={SUELO - 360 - ph * 120} fontFamily="Montserrat" fontWeight={900} fontSize={30 + ph * 26} fill="#FFFFFF" stroke={K} strokeWidth={5} paintOrder="stroke" opacity={Math.sin(ph * Math.PI)}>Z</text>; })}
    </g>
    {/* casas flotantes de la ciudad (cuando no están en el cielo) */}
    {CASAS.map((cs, i) => { if (cs.id === 'casa') return null; const y = SUELO - cs.alto + bob(i);
      return <g key={cs.id}><Cuerda x1={cs.x} y1={SUELO - 30} x2={cs.x} y2={y} t={t} /><Estaca x={cs.x} nudo={2} /><Casa {...cs} y={y} t={t} /></g>; })}
    {/* panadería (recuerdo) */}
    {DENTRO(t, 3, 4) && (() => { const y = panY(t);
      return <g><Estaca x={XE.pan} nudo={1} /><Casa x={XE.pan} y={y} w={260} h={220} col="#F4D7A1" techo="#8C4A3A" t={t} nombre="PAN" pan rot={Math.sin(t * 1.5) * 4} />
        <path d={`M${XE.pan},${y} q20,80 -10,160`} stroke="#E8D3A8" strokeWidth={8} fill="none" /></g>; })()}
    {/* la casa de Tomás */}
    <Estaca x={XE.casa} nudo={t < A(10, 0.7) ? (t < A(1, 0.8) ? 1 : 2) : DENTRO(t, 31, 32) ? (t > A(31, 0.5) ? 2 : 1) : DENTRO(t, 30) ? 2 : 0} />
    {casaY != null && !DENTRO(t, 13) && <g>
      {(t < A(10, 0.7) || DENTRO(t, 30, 32)) ? <Cuerda x1={XE.casa} y1={SUELO - 30} x2={XE.casa} y2={casaY} t={t} /> : <Cuerda x1={XE.casa + 10} y1={casaY + 260 - vientoK * 120} x2={XE.casa} y2={casaY} t={t} flojo={0.4} />}
      <Casa {...CASAS[3]} y={casaY} t={t} rot={DENTRO(t, 11) ? Math.sin(t * 6) * 6 * vientoK : 0} puerta={DENTRO(t, 28) ? tw(t, A(28, 0.75), A(28, 0.95), 0, 1) : 0} ojos={DENTRO(t, 32) && t > A(32, 0.35)} look={[0, -1]} />
    </g>}
    {DENTRO(t, 10) && t > A(10, 0.7) && <g transform={`translate(${XE.casa} ${SUELO - 30})`}><path d={`M0,0 Q${40 + Math.sin(t * 8) * 10},-40 20,-110`} stroke={K} strokeWidth={12} fill="none" /><path d={`M0,0 Q${40 + Math.sin(t * 8) * 10},-40 20,-110`} stroke="#E8D3A8" strokeWidth={6} fill="none" />
      <circle cx={0} cy={0} r={60 * pulso(t, A(10, 0.75), 0.8)} fill="none" stroke={C.amarillo} strokeWidth={6} opacity={pulso(t, A(10, 0.75), 0.8)} /></g>}
    {DENTRO(t, 12) && <g transform={`translate(${XE.casa} ${SUELO})`}><rect x={-90} y={-14} width={180} height={18} rx={6} fill="#C98A4A" stroke={K} strokeWidth={6} /><text y={0} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={14} fill={K}>BIENVENIDOS</text></g>}
    {/* patio: carpa */}
    {t < A(15) && <g><rect x={XE.carpa - 330} y={SUELO - 90} width={660} height={90} fill="none" />{Array.from({ length: 12 }).map((_, i) => <rect key={i} x={XE.carpa - 330 + i * 56} y={SUELO - 110} width={18} height={110} fill="#C98A4A" stroke={K} strokeWidth={5} />)}
      <Carpa x={XE.carpa} t={t} abierta={DENTRO(t, 12) ? tw(t, A(12), A(12, 0.3), 0, 1, EOUT) : 0} luz={DENTRO(t, 11) ? 0.5 : 1} /></g>}
    {/* ruta: cerro, puente, maizal, bosque */}
    <path d={`M${XE.cerro - 700},${SUELO} Q${XE.cerro - 200},${SUELO - 300} ${XE.cerro},${SUELO - 280} Q${XE.cerro + 300},${SUELO - 260} ${XE.cerro + 700},${SUELO} Z`} fill={dia ? '#7FAF6A' : '#2F4D4A'} stroke={K} strokeWidth={7} />
    <g><rect x={XE.puente - 450} y={SUELO - 20} width={900} height={1000} fill="#2F5FA0" />{Array.from({ length: 12 }).map((_, i) => <path key={i} d={`M${XE.puente - 440 + i * 80 + (t * 40) % 80},${SUELO + 60 + (i % 3) * 50} q20,-10 40,0`} stroke="#8FC4FF" strokeWidth={5} fill="none" opacity={0.6} />)}
      <path d={`M${XE.puente - 480},${SUELO} Q${XE.puente},${SUELO - 120} ${XE.puente + 480},${SUELO}`} stroke={K} strokeWidth={40} fill="none" /><path d={`M${XE.puente - 480},${SUELO} Q${XE.puente},${SUELO - 120} ${XE.puente + 480},${SUELO}`} stroke="#B07A50" strokeWidth={28} fill="none" />
      {Array.from({ length: 11 }).map((_, i) => { const u = i / 10, px = XE.puente - 480 + u * 960, py = SUELO - 120 * 4 * u * (1 - u) * 0.5 * 2 * 0.5 * 2; return <line key={i} x1={px} y1={py - 10} x2={px} y2={py - 90} stroke={K} strokeWidth={10} />; })}</g>
    {Array.from({ length: 30 }).map((_, i) => { const x = XE.maiz - 420 + i * 30 + (i % 2) * 8; return <g key={i}><path d={`M${x},${SUELO} Q${x + Math.sin(t * 2 + i) * 10},${SUELO - 140} ${x + Math.sin(t * 2 + i) * 18},${SUELO - 230 - rnd(i) * 40}`} stroke={K} strokeWidth={12} fill="none" /><path d={`M${x},${SUELO} Q${x + Math.sin(t * 2 + i) * 10},${SUELO - 140} ${x + Math.sin(t * 2 + i) * 18},${SUELO - 230 - rnd(i) * 40}`} stroke="#9CB84A" strokeWidth={6} fill="none" />
      <ellipse cx={x + 6} cy={SUELO - 150} rx={9} ry={22} fill="#F2C94C" stroke={K} strokeWidth={4} /></g>; })}
    {Array.from({ length: 9 }).map((_, i) => <Arbol key={i} x={XE.bosque - 480 + i * 120} s={0.9 + rnd(i) * 0.5} col={dia ? '#3F7F4F' : '#1E3B36'} />)}
    {DENTRO(t, 18, 19) && Array.from({ length: 4 }).map((_, i) => { const u = (t * 0.6 + i / 4) % 1; return <circle key={i} cx={XE.bosque - 300 + i * 200} cy={SUELO - 300 + Math.sin(t * 3 + i) * 30} r={7} fill="#FFF7A8" opacity={0.5 + 0.5 * Math.sin(u * Math.PI)} filter="url(#brillo)" />; })}
    {/* conejo de Lu en el camino */}
    {DENTRO(t, 18, 19) && !(DENTRO(t, 19) && t > A(19, 0.45)) && <Conejo x={XE.conejo} y={SUELO - 40} s={0.9} rot={-70} />}
    {/* claro con fogata y árbol grande */}
    <g transform={`translate(${XE.claro} ${SUELO})`}><path d="M-60,0 L60,0 L40,-20 L-40,-20 Z" fill="#6B4430" stroke={K} strokeWidth={6} />{[0, 1, 2].map((i) => <path key={i} d={`M${-30 + i * 30},-20 Q${-40 + i * 30 + Math.sin(t * 9 + i) * 10},-90 ${-10 + i * 20},-${140 + 40 * Math.abs(Math.sin(t * 7 + i))} Q${10 + i * 15},-80 ${-10 + i * 30},-20 Z`} fill={i === 1 ? '#FFD23F' : '#FF7A3F'} stroke={K} strokeWidth={5} />)}
      <circle cy={-80} r={260} fill="url(#haloF)" opacity={0.7} /></g>
    <Arbol x={XE.arbol} s={1.9} col={dia ? '#3F7F4F' : '#2A5A44'} grande />
    {DENTRO(t, 17, 28) && <g transform={`translate(${XE.claro + 80} ${YCIELO + 600 + Math.sin(t * 1.1) * 18})`}>
      <circle cy={-120} r={420} fill="url(#haloF)" opacity={0.9} />
      <path d="M-260,0 Q-200,40 -120,120 Q-40,260 0,330 Q40,250 120,130 Q200,40 260,0 Z" fill="#5A4A6A" stroke={K} strokeWidth={8} strokeLinejoin="round" />
      <path d="M-150,80 l40,60 M60,90 l-30,80 M-40,170 l30,50" stroke={K} strokeOpacity={0.4} strokeWidth={6} />
      <path d="M-275,0 Q0,-40 275,0 Q240,26 0,30 Q-240,26 -275,0 Z" fill="#4F8F4F" stroke={K} strokeWidth={8} />
      <path d="M-50,-10 L50,-10 L36,-28 L-36,-28 Z" fill="#6B4430" stroke={K} strokeWidth={6} />
      {[0, 1, 2].map((i) => <path key={i} d={`M${-30 + i * 30},-28 Q${-44 + i * 30 + Math.sin(t * 9 + i) * 12},-110 ${-10 + i * 20},-${170 + 50 * Math.abs(Math.sin(t * 7 + i))} Q${12 + i * 15},-96 ${-10 + i * 30},-28 Z`} fill={i === 1 ? '#FFD23F' : '#FF7A3F'} stroke={K} strokeWidth={5} />)}
      {Array.from({ length: 8 }).map((_, i) => { const u = (t * 0.9 + rnd(i)) % 1; return <circle key={i} cx={Math.sin(i * 3 + t * 2) * 40 * u} cy={-120 - u * 260} r={4} fill="#FFD777" opacity={1 - u} filter="url(#brillo)" />; })}
    </g>}
    {/* pueblo del cielo: casas bailando alrededor de la fogata, panadería repartiendo pan, cometa */}
    {DENTRO(t, 17, 29) && CASAS.filter((c) => c.id !== 'casa').concat([{ id: 'pan', x: 0, w: 260, h: 220, col: '#F4D7A1', techo: '#8C4A3A', nombre: 'PAN' }, { id: 'f', x: 0, w: 230, h: 200, col: '#7FD1C7', techo: '#C94F4F' }, { id: 'g', x: 0, w: 210, h: 190, col: '#F28C6B', techo: '#3F6FB5' }]).map((cs, i) => {
      const quieto = DENTRO(t, 27, 28); const baile = quieto ? 0 : 1; const ang = i * 0.8 + t * 0.35 * baile;
      const hx = XE.claro + 80 + Math.cos(ang) * 620, hy = YCIELO + 520 + Math.sin(ang) * 170 + Math.sin(t * 3 + i) * 26 * baile;
      const look = DENTRO(t, 27, 28) ? [clamp((XE.arbol - 180 - hx) / 600, -1, 1), 1] : [0, 0];
      return <g key={cs.id} transform={`translate(0 ${Math.sin(ang) * 0})`}><Casa {...cs} x={hx} y={hy} t={t} rot={Math.sin(t * 2.4 + i) * 10 * baile} ojos={DENTRO(t, 27, 28)} look={look} pan={cs.id === 'pan'} /></g>; })}
    {DENTRO(t, 21, 22) && <g transform={`translate(${XE.claro - 300 + Math.sin(t * 0.8) * 90} ${YCIELO + 80 + Math.cos(t * 1.1) * 50}) rotate(${Math.sin(t * 2) * 12})`}><path d="M0,-70 L50,0 L0,90 L-50,0 Z" fill="#FF5F7A" stroke={K} strokeWidth={6} /><path d="M0,90 q-30,60 10,110 q40,50 0,120" stroke={K} strokeWidth={4} fill="none" /></g>}
    {DENTRO(t, 22) && Array.from({ length: 6 }).map((_, i) => { const u = ((t - A(22)) * 0.7 + i / 6) % 1; const ang = i * 1.1; return <g key={i} transform={`translate(${XE.claro + 80 + Math.cos(ang) * 620 * u} ${YCIELO + 420 + Math.sin(ang) * 170 * u - Math.sin(u * Math.PI) * 120}) rotate(${u * 360})`}><ellipse rx={26} ry={16} fill="#E0A458" stroke={K} strokeWidth={5} /><path d="M-12,-4 l8,8 M2,-6 l8,8" stroke={K} strokeWidth={3} /></g>; })}
    {/* su casa en el cielo con la cuerda colgando (y Lu en la ventana) */}
    {DENTRO(t, 17, 28) && (() => { const quieto = DENTRO(t, 26, 28) && t > WS(26, 'nudo', 0.75); const hx = XE.arbol - 160, hy = DENTRO(t, 28) ? casaBaja(t) : YCIELO + 760 + (quieto ? 0 : Math.sin(t * 1.4) * 40);
      const empuje = DENTRO(t, 25) ? -Math.sin(clamp((t - A(25, 0.15)) / 0.8) * Math.PI) * 360 : 0;
      return <g><Cuerda x1={hx} y1={hy} x2={DENTRO(t, 26) && t > A(26, 0.5) ? XE.arbol - 40 : hx + 40} y2={DENTRO(t, 26) && t > A(26, 0.5) ? SUELO - 150 : SUELO - 340} t={t} />
        {DENTRO(t, 26) && t > WS(26, 'nudo', 0.75) && <circle cx={XE.arbol - 40} cy={SUELO - 150} r={22} fill="#E8D3A8" stroke={K} strokeWidth={6} />}
        <Casa {...CASAS[3]} x={hx} y={hy} t={t} ventanaLu={ventanaLu} ojos={DENTRO(t, 27)} look={[0, 1]} puerta={DENTRO(t, 28) ? tw(t, A(28, 0.72), A(28, 0.92), 0, 1) : 0} /></g>; })()}
    {DENTRO(t, 29) && (() => { const { x, y } = vuelo(t); return <g><Casa {...CASAS[3]} x={x} y={y} t={t} rot={Math.sin(t * 2) * 4} />
      <Persona tipo="tomas" x={x - 40} y={y - CASAS[3].h - 70} s={0.7} pose={POSE.wave} face={F('happy', 'grin')} t={t} rot={Math.sin(t * 2) * 4} conejo={null} />
      {Array.from({ length: 10 }).map((_, i) => <line key={i} x1={x - 300 - rnd(i) * 400} x2={x - 200 - rnd(i) * 300} y1={y - 300 + rnd(i + 2) * 400} y2={y - 300 + rnd(i + 2) * 400} stroke="#FFFFFF" strokeOpacity={0.4} strokeWidth={6} strokeLinecap="round" />)}</g>; })()}
    {/* casas que casi lo aplastan (clímax) */}
    {DENTRO(t, 25) && [[A(25, 0.08), XE.claro + 200, '#8FCB6B', '#3F6FB5'], [A(25, 0.5), XE.claro + 380, '#E48AB0', '#5B3F8C']].map(([t0, x, col, te], i) => { const u = clamp((t - t0) / 0.9); const y = SUELO - 900 + Math.sin(u * Math.PI) * 820;
      return t > t0 - 0.2 ? <Casa key={i} x={x + (i ? -Math.sin(u * Math.PI) * 120 : 0)} y={y} w={230} h={200} col={col} techo={te} t={t} rot={i ? -20 * Math.sin(u * Math.PI) : 6} /> : null; })}
    {/* la casa por dentro, subiendo (familia dormida) */}
    {DENTRO(t, 13) && (() => { const y = -380 - tw(t, A(13), A(13, 1), 0, 260); return <g><Cuerda x1={XE.casa} y1={y} x2={XE.casa + 30} y2={y + 260} t={t} flojo={0.4} />
      <Casa {...CASAS[3]} w={560} h={430} y={y} t={t} interior={<g>
        {[[-170, 'mama', 0], [-40, 'papa', 1], [90, 'abuela', 2]].map(([dx, tp, i]) => <g key={tp}><rect x={dx - 60} y={-150} width={120} height={60} rx={10} fill="#F4F0FF" stroke={K} strokeWidth={5} /><g transform={`translate(${dx} -120) scale(0.42)`}><Persona tipo={tp} x={0} y={0} pose={POSE.sleep} face={F('closed', 'flat')} t={t} sinPiernas /></g></g>)}
        <g><rect x={150} y={-130} width={90} height={50} rx={10} fill="#FFD6E6" stroke={K} strokeWidth={5} /><g transform="translate(195 -100) scale(0.38)"><Persona tipo="lu" x={0} y={0} pose={POSE.sleep} face={F('closed', 'smile')} t={t} sinPiernas /></g></g>
        {[0, 1, 2].map((i) => { const ph = (t * 0.6 + i / 3) % 1; return <text key={i} x={-120 + i * 130 + ph * 30} y={-260 - ph * 60} fontFamily="Montserrat" fontWeight={900} fontSize={26 + ph * 14} fill="#FFFFFF" opacity={Math.sin(ph * Math.PI)}>z</text>; })}
      </g>} /></g>; })()}
    {/* nubes del cielo */}
    {Array.from({ length: 8 }).map((_, i) => <g key={i} transform={`translate(${-400 + i * 1100 + (t * 12) % 300} ${-1700 + (i % 3) * 420}) scale(${1 + (i % 2) * 0.4})`} opacity={0.85}>{[[-80, 0, 70], [0, -30, 90], [90, 0, 70]].map(([x, y, r], j) => <circle key={j} cx={x} cy={y} r={r} fill={dia ? '#FFFFFF' : '#3B3A78'} stroke={K} strokeWidth={6} />)}</g>)}
    {/* personajes */}
    {(() => { const e = tomas; if (!e) return null; if (e.bici) { const ang = e.x / 40; return <g><Bici x={e.x} ang={ang} /><g transform={`translate(${e.x - 39} ${SUELO - 72})`}>
      <Persona tipo="tomas" x={0} y={0} f={e.f} pose={{ ...POSE.arms, la: [70, 20], ra: [75, 15], ll: 50 + Math.sin(ang) * 30, rl: 50 - Math.sin(ang) * 30, tilt: 10, hd: -4 }} face={e.face} t={t} blink={blink(0.1)} /></g></g>; }
      return per('tomas', e, 0.1); })()}
    {per('lu', estado(LU, t, 0.3), 0.3)}
    {per('lu', estado(LU2, t, 0.35), 0.35)}
    {per('mama', estado(MAMA, t, 0.5), 0.5)}
    {per('papa', estado(PAPA, t, 0.7), 0.7)}
    {/* globos de diálogo */}
    {[[A(14, 0.3), A(15), XE.elias + 40, SUELO - 520, '¡ESA YA NO VUELVE!'], [WS(6, 'tomás', 0.65), A(7), XE.casa + 150, SUELO - 640, '¡TOMÁS, EL NUDO!'], [WS(7, 'ya', 0.2), A(8), XE.casa - 150, SUELO - 560, '¡YA LO AMARRÉ!'],
      [WS(9, 'carpa', 0.8), A(10), XE.carpa - 80, SUELO - 560, 'CARPA DE GRANDES'], [A(30, 0.05), A(30, 0.6), XE.casa - 120, SUELO - 640, '¡NUNCA DORMÍ TAN BIEN!']].map(([t0, t1, x0, y, txt], i) => { let x = x0;
      if (t < t0 - 0.05 || t > t1) return null; const kk = sp(t, t0, { damping: 9, stiffness: 220 }); const w = txt.length * 24 + 50; const bs = clamp(1 / c.z, 0.8, 1.9); x = clamp(x, c.x - (440 - w * bs / 2) / c.z, c.x + (440 - w * bs / 2) / c.z);
      return <g key={i} transform={`translate(${x} ${y}) scale(${kk * bs})`}><path d={`M${-w / 2},-50 h${w} a20,20 0 0 1 20,20 v60 a20,20 0 0 1 -20,20 h${-w / 2 + 40} l-30,40 l0,-40 h${-w / 2 + 30 - 40 + 30 - 30 + 30 - 30} h${-30} a20,20 0 0 1 -20,-20 v-60 a20,20 0 0 1 20,-20 z`} fill="#FFFFFF" stroke={K} strokeWidth={7} strokeLinejoin="round" />
        <text y={12} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={34} fill={K}>{txt}</text></g>; })}
    {/* textos integrados */}
    {DENTRO(t, 2) && <g transform={`translate(${XE.elias + 190} ${SUELO - 540}) scale(${sp(t, A(2, 0.15), { damping: 9, stiffness: 200 })}) rotate(-6)`}><rect x={-110} y={-44} width={220} height={70} rx={10} fill="#FFF3D6" stroke={K} strokeWidth={6} /><text y={6} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={34} fill="#C94F4F">HACE 10 AÑOS</text></g>}
    {DENTRO(t, 4) && [0, 1, 2].map((i) => <text key={i} x={XE.pan - 200 + i * 200} y={panY(t) - 340 + i * 80 + Math.sin(t * 4 + i) * 20} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={120} fill="#FFFFFF" stroke={K} strokeWidth={8} paintOrder="stroke" opacity={clamp(sp(t, A(4, 0.05) + i * 0.15))} transform={`rotate(${(i - 1) * 12 + Math.sin(t * 3 + i) * 8} ${XE.pan - 200 + i * 200} ${panY(t) - 340 + i * 80})`}>?</text>)}
  </g>;
}
function Frente({ t, c }) { // hierba y ramas cercanas, desenfocadas (parallax 1.5)
  const d = 1.5, dia = amanecer(t);
  return <g transform={`translate(${W / 2} 900) scale(${Math.pow(c.z, 1.2)}) translate(${-c.x * d} ${-c.y})`} filter="url(#desF)">
    {Array.from({ length: 60 }).map((_, i) => { const x = -1500 + i * 220 + rnd(i) * 80; return <path key={i} d={`M${x},${SUELO + 260} q${10 + Math.sin(t * 2 + i) * 8},-90 ${4},-${150 + rnd(i + 2) * 80} q20,70 24,150 Z`} fill={dia ? '#4F7F3F' : '#121A2C'} />; })}
  </g>;
}
// mirilla del catalejo
function Catalejo({ t }) {
  if (!DENTRO(t, 17)) return null; const k = sp(t, A(17), { damping: 14, stiffness: 120 });
  const rx = 540 + Math.sin(t * 0.8) * 30, ry = 820 + Math.cos(t * 0.6) * 20;
  return <g><defs><mask id="mira"><rect width={W} height={H} fill="#fff" /><circle cx={rx} cy={ry} r={420 * k} fill="#000" /></mask></defs>
    <rect width={W} height={H} fill="#0B0A12" mask="url(#mira)" /><circle cx={rx} cy={ry} r={420 * k} fill="none" stroke={K} strokeWidth={24} /><circle cx={rx} cy={ry} r={420 * k} fill="none" stroke="#B9A06A" strokeWidth={10} />
    <line x1={rx - 40} x2={rx + 40} y1={ry} y2={ry} stroke="#fff" strokeOpacity={0.3} strokeWidth={3} /><line y1={ry - 40} y2={ry + 40} x1={rx} x2={rx} stroke="#fff" strokeOpacity={0.3} strokeWidth={3} /></g>;
}
// vista del catalejo: luces lejanas junto a la luna
function VistaLejos({ t }) {
  if (!DENTRO(t, 17)) return null;
  return <g><rect width={W} height={H} fill="url(#cieloNoche)" /><g transform="translate(700 600)"><circle r={260} fill="url(#haloL)" /><circle r={140} fill={C.luna} stroke={K} strokeWidth={8} /></g>
    {Array.from({ length: 14 }).map((_, i) => <g key={i} transform={`translate(${360 + rnd(i) * 420} ${760 + rnd(i + 4) * 200 + Math.sin(t * 2 + i) * 8})`}><circle r={26} fill="#FFE08A" opacity={0.3} /><rect x={-10} y={-10} width={20} height={20} fill="#FFE08A" stroke={K} strokeWidth={3} /></g>)}</g>;
}

function Video() {
  const f = useCurrentFrame(), t = f / FPS;
  const c = cam(t), cp = cam(Math.max(0, t - 1 / FPS));
  const vx = (c.x - cp.x) * c.z, vy = (c.y - cp.y) * c.z;
  let sh = 0; for (const [ts, a] of SACU) sh += a * pulso(t, ts, 0.5);
  const sx = nz(t * 12, 2) * sh + nz(t, 0.4) * 2.5, sy = nz(t * 12, 2, 4) * sh + nz(t, 0.35, 2) * 2.5;
  const fb = DENTRO(t, 29) ? 0.18 : 0.5; const bX = Math.min(Math.abs(vx) * fb, 44), bY = Math.min(Math.abs(vy) * fb * 0.4, 16);
  const recuerdo = DENTRO(t, 3) ? 1 : 0; // flashback de la panadería en sepia
  const vientoOp = DENTRO(t, 11) ? 1 : 0;
  const silencio = DENTRO(t, 27) ? 1 : 0;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
      <defs>
        <linearGradient id="cieloNoche" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={C.noche1} /><stop offset="0.7" stopColor={C.noche2} /><stop offset="1" stopColor="#6A3E8C" /></linearGradient>
        <linearGradient id="cieloDia" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#6FB8F2" /><stop offset="1" stopColor="#FFD8A8" /></linearGradient>
        <radialGradient id="haloF"><stop offset="0" stopColor="#FFD777" stopOpacity="0.55" /><stop offset="1" stopColor="#FFD777" stopOpacity="0" /></radialGradient>
        <radialGradient id="haloL"><stop offset="0" stopColor="#FFF3C9" stopOpacity="0.45" /><stop offset="1" stopColor="#FFF3C9" stopOpacity="0" /></radialGradient>
        <radialGradient id="haloS"><stop offset="0" stopColor="#FFE08A" stopOpacity="0.8" /><stop offset="1" stopColor="#FFE08A" stopOpacity="0" /></radialGradient>
        <radialGradient id="vin" cx="0.5" cy="0.5" r="0.75"><stop offset="0.6" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity="0.55" /></radialGradient>
        <filter id="desF"><feGaussianBlur stdDeviation="9" /></filter>
        <filter id="brillo" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="6" result="a" /><feMerge><feMergeNode in="a" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
        <filter id="mov" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation={`${bX.toFixed(1)} ${bY.toFixed(1)}`} /></filter>
        <filter id="sepia"><feColorMatrix type="matrix" values="0.39 0.77 0.19 0 0.05  0.35 0.69 0.17 0 0.03  0.27 0.53 0.13 0 0  0 0 0 1 0" /></filter>
        <filter id="grano"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={f % 7} /><feColorMatrix type="saturate" values="0" /><feComponentTransfer><feFuncA type="table" tableValues="0 0.06" /></feComponentTransfer><feComposite in2="SourceGraphic" operator="in" /></filter>
      </defs>
      <g filter={recuerdo ? 'url(#sepia)' : undefined}>
        <g transform={`translate(${sx} ${sy}) rotate(${c.r + nz(t, 0.3, 7) * 0.3} 540 900)`}>
          <g filter={bX > 1.5 || bY > 1.5 ? 'url(#mov)' : undefined}>
            <Cielo t={t} c={c} />
            <Lejos t={t} c={c} />
            <g transform={`translate(${W / 2} 900) scale(${c.z}) translate(${-c.x} ${-c.y})`}><Mundo t={t} c={c} /></g>
            <Frente t={t} c={c} />
          </g>
        </g>
        <VistaLejos t={t} />
        <Catalejo t={t} />
      </g>
      {vientoOp > 0 && Array.from({ length: 16 }).map((_, i) => { const u = (t * (1.2 + rnd(i)) + rnd(i + 7)) % 1; const y = 300 + rnd(i + 3) * 1200; return <path key={i} d={`M${-200 + u * 1500},${y} q60,-20 120,0 t120,0`} stroke="#FFFFFF" strokeWidth={5} fill="none" opacity={0.5 * Math.sin(u * Math.PI)} strokeLinecap="round" />; })}
      {(DENTRO(t, 19) || DENTRO(t, 12)) && (() => { const t0 = DENTRO(t, 19) ? A(19, 0.5) : WS(12, 'no', 0.4); const o = pulso(t, t0, 0.6); return o > 0 ? Array.from({ length: 28 }).map((_, i) => { const a = i / 28 * Math.PI * 2; return <line key={i} x1={540 + Math.cos(a) * 420} y1={900 + Math.sin(a) * 620} x2={540 + Math.cos(a) * 900} y2={900 + Math.sin(a) * 1200} stroke="#FFFFFF" strokeWidth={6} opacity={o * 0.8} />; }) : null; })()}
      {bX > 10 && Array.from({ length: 12 }).map((_, i) => <line key={i} x1={0} x2={W} y1={300 + rnd(i + Math.floor(t * 30)) * 1300} y2={300 + rnd(i + Math.floor(t * 30)) * 1300} stroke="#FFFFFF" strokeWidth={3} opacity={Math.min(0.3, bX / 120) * rnd(i + 4)} />)}
      <rect width={W} height={H} fill="url(#vin)" />
      {silencio > 0 && <rect width={W} height={H} fill="#000" opacity={0.15} />}
      <rect width={W} height={H} filter="url(#grano)" opacity={0.5} />
      {recuerdo > 0 && <g><rect x={40} y={40} width={W - 80} height={H - 80} fill="none" stroke="#F4E3C0" strokeWidth={6} strokeDasharray="30 18" opacity={0.6} /><text x={540} y={250} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={46} fill="#F4E3C0" stroke={K} strokeWidth={8} paintOrder="stroke">HACE TIEMPO…</text></g>}
      {(DENTRO(t, 5) || DENTRO(t, 31)) && (() => { const t0 = DENTRO(t, 5) ? WS(5, 'doble', 0.3) : A(31, 0.55); if (t < t0 - 0.05) return null; const kk = sp(t, t0, { damping: 7, stiffness: 240 });
        return <g transform={`translate(470 460) rotate(-9) scale(${(2 - kk) * 0.85})`} opacity={clamp(kk * 2)}><rect x={-250} y={-74} width={500} height={130} rx={16} fill="rgba(255,255,255,0.12)" stroke="#E84A5F" strokeWidth={12} />
          <text y={26} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={78} fill="#E84A5F" stroke="#FFF" strokeWidth={6} paintOrder="stroke">NUDO DOBLE</text></g>; })()}
      <Tarjeta t={t} />
      <Subs t={t} />
    </svg>);
}
registerRoot(() => <Composition id="CA02" component={Video} durationInFrames={Math.ceil(D.dur * FPS)} fps={FPS} width={W} height={H} />);
