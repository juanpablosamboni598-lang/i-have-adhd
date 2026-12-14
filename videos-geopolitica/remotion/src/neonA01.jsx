// Short a01 "La lámpara de la reina", estilo NEÓN: stickmen con resplandor en un cuarto oscuro, conos de luz, HUD arriba
// y franja de peligro (estilo inspirado en un Short viral de acertijos). Todo dibujo propio en SVG.
// 1080x1920 a 60 fps. Cámara con resorte, parallax de 3 capas, desenfoque de movimiento, partículas y texto cinético.
// Datos: dataA01n.json (líneas con tiempos y palabras). Sin audio: la mezcla va después con ffmpeg.
import React from 'react';
import { registerRoot, Composition, useCurrentFrame, Easing, spring, staticFile, delayRender, continueRender } from 'remotion';
import D from './dataA01n.json';

const FPS = 60, W = 1080, H = 1920, FLOOR = 1180, CEIL = 470;
if (typeof document !== 'undefined' && !window.__fuentesNeon) {
  window.__fuentesNeon = true;
  const h = delayRender('fuentes');
  Promise.all([['Anton', 'fonts/anton.woff2', '400'], ['Oswald', 'fonts/oswald700.woff2', '700']].map(([n, f, w]) =>
    new FontFace(n, `url(${staticFile(f)})`, { weight: w }).load().then((ff) => document.fonts.add(ff)))).then(() => continueRender(h));
}

// ---------- utilidades ----------
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const EIO = Easing.bezier(0.65, 0, 0.35, 1), EOUT = Easing.bezier(0.16, 1, 0.3, 1), EIN = Easing.bezier(0.7, 0, 0.84, 0);
const tw = (t, t0, t1, a, b, e = EIO) => a + (b - a) * e(clamp((t - t0) / Math.max(1e-6, t1 - t0)));
const sp = (t, t0, config = { damping: 13, stiffness: 140, mass: 1 }) => (t < t0 ? 0 : spring({ frame: (t - t0) * FPS, fps: FPS, config }));
const rnd = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const nz = (t, s = 1, o = 0) => Math.sin(t * 1.7 * s + 1.3 + o) * 0.5 + Math.sin(t * 2.9 * s + 4.1 + o * 2) * 0.3 + Math.sin(t * 5.3 * s + o * 3) * 0.2;
const mix = (a, b, k) => a + (b - a) * k;
const L = D.lineas;
const A = (i, fr = 0) => L[i].ini + fr * (L[i].fin - L[i].ini);
const WS = (i, s, fb = 0.5) => { const p = L[i].palabras.find((w) => w.w.toLowerCase().replace(/[^a-záéíóúñü]/g, '').startsWith(s)); return p ? p.ini : A(i, fb); };
const pulso = (t, t0, d = 0.35) => (t < t0 || t > t0 + d ? 0 : Math.pow(1 - (t - t0) / d, 2));

const C = { bg: '#141319', bg2: '#1C1B23', pared: '#121117', borde: '#2E2B38', heroe: '#46F5B4', p1: '#FFA42B', p2: '#4CB8FF', reina: '#FF4FA8',
  corte: '#8A8FA0', luz: '#FFE066', rojo: '#FF3B4E', verde: '#3DFF8A', hielo: '#9EE7FF', blanco: '#F4F6FF' };

// ---------- esqueleto ----------
const P = {
  stand: { tl: 0, hd: 0, ab: [-8, 12], af: [8, 12], lb: [-5, 3], lf: [5, 3] },
  sad: { tl: 10, hd: 24, ab: [-3, 4], af: [3, 4], lb: [-4, 4], lf: [4, 4] },
  point: { tl: 4, hd: -6, ab: [-16, 20], af: [100, -6], lb: [-9, 3], lf: [11, 5] },
  open: { tl: -4, hd: -8, ab: [-70, -30], af: [75, 30], lb: [-10, 3], lf: [10, 3] },
  cheer: { tl: -6, hd: -14, ab: [-150, -20], af: [155, 20], lb: [-10, 3], lf: [10, 3] },
  laugh: { tl: -16, hd: -24, ab: [15, -80], af: [25, -85], lb: [-9, 12], lf: [9, 12] },
  think: { tl: 4, hd: 14, ab: [20, -100], af: [40, 128], lb: [-5, 3], lf: [6, 3] },
  pullUp: { tl: 4, hd: -16, ab: [-22, 30], af: [158, 6], lb: [-8, 4], lf: [12, 6] },
  pullDown: { tl: 20, hd: 8, ab: [-32, 40], af: [70, 20], lb: [-14, 34], lf: [28, 48] },
  sit: { tl: 4, hd: 6, ab: [26, 34], af: [34, 30], lb: [82, 172], lf: [92, 172], seat: true },
  throne: { tl: -4, hd: 0, ab: [22, 60], af: [28, 62], lb: [80, 82], lf: [88, 84], seat: true },
  throneSmug: { tl: -8, hd: -8, ab: [20, -100], af: [28, -108], lb: [80, 82], lf: [88, 84], seat: true },
  cross: { tl: -5, hd: -6, ab: [20, -100], af: [28, -108], lb: [-7, 3], lf: [7, 3] },
  fall: { tl: -10, hd: -26, ab: [-150, 40], af: [150, -30], lb: [32, 70], lf: [-26, 60] },
  scared: { tl: -12, hd: -12, ab: [-130, -95], af: [130, 95], lb: [-14, 26], lf: [16, 30] },
  shrug: { tl: 0, hd: 18, ab: [-38, -80], af: [40, 82], lb: [-6, 3], lf: [6, 3] },
  touch: { tl: 10, hd: -20, ab: [-12, 22], af: [128, 4], lb: [-10, 5], lf: [17, 9] },
  recoil: { tl: -16, hd: -14, ab: [-24, 30], af: [-20, 150], lb: [-18, 22], lf: [10, 26] },
  carry: { tl: 2, hd: -6, ab: [-10, 12], af: [22, -96], lb: [-5, 3], lf: [5, 3] },
  proud: { tl: -6, hd: -12, ab: [-20, -110], af: [22, 110], lb: [-9, 3], lf: [9, 3] },
};
const blend = (a, b, k) => ({ tl: mix(a.tl, b.tl, k), hd: mix(a.hd, b.hd, k), ab: [mix(a.ab[0], b.ab[0], k), mix(a.ab[1], b.ab[1], k)],
  af: [mix(a.af[0], b.af[0], k), mix(a.af[1], b.af[1], k)], lb: [mix(a.lb[0], b.lb[0], k), mix(a.lb[1], b.lb[1], k)],
  lf: [mix(a.lf[0], b.lf[0], k), mix(a.lf[1], b.lf[1], k)], seat: k < 0.5 ? a.seat : b.seat });
const gait = (ph, run, carry) => {
  const s = Math.sin(ph), c = Math.cos(ph), aL = run ? 48 : 26, aA = run ? 55 : 22;
  return { tl: run ? 16 : 4, hd: run ? -8 : -2, ab: [aA * s, run ? 88 : 16], af: carry ? [22, -96] : [-aA * s, run ? 88 : 16],
    lb: [-aL * s, 8 + (run ? 80 : 40) * Math.max(0, -c)], lf: [aL * s, 8 + (run ? 80 : 40) * Math.max(0, c)] };
};
const R = Math.PI / 180, TOR = 118, UA = 66, FA = 62, TH = 82, SH = 80, HR = 36;

function Stick({ x, y, s = 1, f = 1, pose, color, face = 'normal', t, crown, lamp, ghost = 0, blink = 0, talk = 0 }) {
  const d = (a, l) => [Math.sin(a * R) * f * l, Math.cos(a * R) * l];
  const kneeB = d(pose.lb[0], TH), footB = [kneeB[0] + d(pose.lb[0] - pose.lb[1], SH)[0], kneeB[1] + d(pose.lb[0] - pose.lb[1], SH)[1]];
  const kneeF = d(pose.lf[0], TH), footF = [kneeF[0] + d(pose.lf[0] - pose.lf[1], SH)[0], kneeF[1] + d(pose.lf[0] - pose.lf[1], SH)[1]];
  const hipY = pose.seat ? -16 : -Math.max(footB[1], footF[1], 40);
  const hip = [0, hipY], tl = pose.tl * R;
  const neck = [hip[0] + Math.sin(tl) * f * TOR, hip[1] - Math.cos(tl) * TOR];
  const ha = (pose.tl + pose.hd) * R, head = [neck[0] + Math.sin(ha) * f * (HR + 8), neck[1] - Math.cos(ha) * (HR + 8)];
  const sh = [neck[0] - Math.sin(tl) * f * 12, neck[1] + Math.cos(tl) * 12];
  const arm = (a) => { const e = d(a[0], UA), hh = d(a[0] + a[1], FA); return [[sh[0] + e[0], sh[1] + e[1]], [sh[0] + e[0] + hh[0], sh[1] + e[1] + hh[1]]]; };
  const [eB, hB] = arm(pose.ab), [eF, hF] = arm(pose.af);
  const leg = (k, ft) => `M${hip[0]},${hip[1]} L${hip[0] + k[0]},${hip[1] + k[1]} L${hip[0] + ft[0]},${hip[1] + ft[1]}`;
  const limbs = [`M${sh[0]},${sh[1]} L${eB[0]},${eB[1]} L${hB[0]},${hB[1]}`, leg(kneeB, footB), `M${hip[0]},${hip[1]} L${neck[0]},${neck[1]}`,
    leg(kneeF, footF), `M${sh[0]},${sh[1]} L${eF[0]},${eF[1]} L${hF[0]},${hF[1]}`];
  const core = '#FFFFFF';
  const eyeX = head[0] + f * 12, eyeY = head[1] - 4, ojo = 1 - blink;
  let mouth = null; const mx = head[0] + f * 14, my = head[1] + 14;
  const talkO = talk > 0 ? 3 + 6 * Math.abs(Math.sin(t * 22)) * talk : 0;
  if (face === 'smile' || face === 'grin') mouth = <path d={`M${mx - 11},${my - 2} Q${mx},${my + (face === 'grin' ? 14 : 9)} ${mx + 11},${my - 2}`} stroke="#15141A" strokeWidth={5} fill={face === 'grin' ? '#15141A' : 'none'} strokeLinecap="round" />;
  else if (face === 'O' || face === 'laugh') mouth = <ellipse cx={mx} cy={my + 2} rx={face === 'laugh' ? 11 : 7} ry={face === 'laugh' ? 10 + 3 * Math.abs(Math.sin(t * 18)) : 9} fill="#15141A" />;
  else if (face === 'frown') mouth = <path d={`M${mx - 10},${my + 6} Q${mx},${my - 4} ${mx + 10},${my + 6}`} stroke="#15141A" strokeWidth={5} fill="none" strokeLinecap="round" />;
  else mouth = talkO > 0 ? <ellipse cx={mx} cy={my + 2} rx={8} ry={talkO} fill="#15141A" /> : <path d={`M${mx - 9},${my + 2} L${mx + 9},${my + 2}`} stroke="#15141A" strokeWidth={5} strokeLinecap="round" />;
  const eyes = face === 'laugh' ? [-1, 1].map((k) => <path key={k} d={`M${eyeX + k * 11 - 6},${eyeY + 2} Q${eyeX + k * 11},${eyeY - 7} ${eyeX + k * 11 + 6},${eyeY + 2}`} stroke="#15141A" strokeWidth={4.5} fill="none" strokeLinecap="round" />)
    : [-1, 1].map((k) => <ellipse key={k} cx={eyeX + k * 11} cy={eyeY} rx={face === 'O' || face === 'scared' ? 7.5 : 6.5} ry={(face === 'O' || face === 'scared' ? 10 : 9) * Math.max(0.12, ojo)} fill="#15141A" />);
  const brows = face === 'angry' ? [-1, 1].map((k) => <path key={k} d={`M${eyeX + k * 11 - 8 * k},${eyeY - 16 + 4} L${eyeX + k * 11 + 8 * k},${eyeY - 12 - 4}`} stroke="#15141A" strokeWidth={4.5} strokeLinecap="round" />) : null;
  const body = (
    <g>
      {limbs.map((p, i) => <path key={i} d={p} stroke={color} strokeWidth={15} fill="none" strokeLinecap="round" strokeLinejoin="round" />)}
      {limbs.map((p, i) => <path key={'c' + i} d={p} stroke={core} strokeOpacity={0.92} strokeWidth={5.5} fill="none" strokeLinecap="round" strokeLinejoin="round" />)}
      <circle cx={head[0]} cy={head[1]} r={HR} fill={C.blanco} stroke={color} strokeWidth={8} />
      {crown && <path d={`M${head[0] - 30},${head[1] - 28} L${head[0] - 34},${head[1] - 70} L${head[0] - 16},${head[1] - 48} L${head[0]},${head[1] - 78} L${head[0] + 16},${head[1] - 48} L${head[0] + 34},${head[1] - 70} L${head[0] + 30},${head[1] - 28} Z`} fill="none" stroke={C.luz} strokeWidth={7} strokeLinejoin="round" />}
    </g>);
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`} opacity={ghost ? ghost : 1}>
      <ellipse cx={0} cy={8} rx={110} ry={20} fill={color} opacity={0.42} filter="url(#blurS)" />
      <g filter="url(#glow)">{body}</g>
      {!ghost && <g>{eyes}{brows}{mouth}</g>}
      {lamp && <g transform={`translate(${hF[0] + f * 4} ${hF[1] - 30})`}><Bombilla estado="tibia" t={t} r={26} /></g>}
    </g>);
}

// Línea de tiempo de un personaje: claves {t, x, y?, p, f?, face?, run?} ; entre claves la posición se interpola con curva y la pose se funde con resorte.
function estado(keys, t, base = {}) {
  let i = 0; while (i + 1 < keys.length && keys[i + 1].t <= t) i++;
  const k = keys[i], n = keys[i + 1], prev = keys[Math.max(0, i - 1)];
  if (k.hide && t >= k.t) return null; if (t < keys[0].t) return null;
  const y = k.y ?? base.y ?? FLOOR;
  let x = k.x, yy = y, pose = P[k.p] || P.stand, moving = false;
  if (n && n.move) { const e = n.run ? Easing.bezier(0.4, 0, 0.6, 1) : EIO; const u = e(clamp((t - k.t) / (n.t - k.t))); x = mix(k.x, n.x, u); yy = mix(y, n.y ?? y, u); moving = Math.abs(n.x - k.x) > 4 && u > 0 && u < 1; }
  const fallK = k.fall ? clamp((t - k.t) / 0.9) : 0; if (k.fall) yy = y + 1400 * fallK * fallK;
  if (moving) { const ph = (x / (n.run ? 120 : 80)) * Math.PI; pose = gait(ph, n.run, k.carry || n.carry); }
  else { const pp = P[prev.p] || P.stand; const kk = sp(t, k.t, { damping: 16, stiffness: 170 }); pose = blend(i === 0 ? pose : pp, pose, clamp(kk, 0, 1.15)); }
  const f = (n && n.move && moving) ? Math.sign(n.x - k.x) : (k.f ?? 1);
  const sh = k.shake ? nz(t * 9, 3) * k.shake : 0;
  pose = { ...pose, tl: pose.tl + Math.sin(t * 2.2 + (base.o || 0)) * 1.6 + (k.p === 'laugh' ? Math.sin(t * 16) * 5 : 0), hd: pose.hd + nz(t, 0.8, base.o || 0) * 3 };
  return { x: x + sh, y: yy, pose, f, face: k.face || 'normal', run: moving && n.run, carry: k.carry || (n && n.carry), talk: k.talk || 0 };
}

// ---------- utilería ----------
function Bombilla({ estado: e, t, r = 34, x = 0, y = 0 }) {
  const on = e === 'on', hot = e === 'caliente' || e === 'tibia', cold = e === 'fria';
  const col = on ? C.luz : hot ? '#FF8A3D' : cold ? C.hielo : '#6B6878';
  const fl = on ? 0.92 + 0.08 * nz(t * 3, 4) : 1;
  return (
    <g transform={`translate(${x} ${y})`}>
      {on && <circle r={r * 3.2} fill="url(#halo)" opacity={0.9 * fl} />}
      {hot && <circle r={r * 2.2} fill="url(#haloC)" opacity={0.7 + 0.2 * Math.sin(t * 5)} />}
      <rect x={-r * 0.42} y={-r * 1.55} width={r * 0.84} height={r * 0.6} rx={4} fill="#3A3744" stroke="#8C88A0" strokeWidth={3} />
      <circle r={r} fill={on ? '#FFF6C8' : hot ? '#FFB27A' : cold ? '#D8F6FF' : '#2A2833'} stroke={col} strokeWidth={6} filter={on || hot || cold ? 'url(#glow)' : undefined} opacity={fl} />
      <path d={`M${-r * 0.3},${r * 0.1} Q0,${-r * 0.5} ${r * 0.3},${r * 0.1}`} stroke={on ? '#FFB000' : '#888'} strokeWidth={4} fill="none" />
    </g>);
}
function Palanca({ x, y, n, abajo, t, brillo }) {
  const a = mix(-38, 38, abajo);
  const col = abajo > 0.5 ? C.verde : '#C8C6D6';
  return (
    <g transform={`translate(${x} ${y})`}>
      <rect x={-34} y={-70} width={68} height={140} rx={10} fill="#25232E" stroke="#4A4658" strokeWidth={4} />
      <rect x={-8} y={-50} width={16} height={100} rx={8} fill="#0E0D12" />
      <g transform={`rotate(${a})`}><line x1={0} y1={0} x2={0} y2={-86} stroke="#B8B4C8" strokeWidth={12} strokeLinecap="round" />
        <circle cx={0} cy={-92} r={18} fill={col} filter="url(#glow)" /></g>
      <circle r={12} fill="#55516A" />
      <text x={0} y={-140} textAnchor="middle" fontFamily="Anton" fontSize={64} fill={C.blanco} stroke={abajo > 0.5 ? C.verde : C.luz} strokeWidth={brillo ? 3 : 0} filter="url(#glowS)" opacity={0.55 + 0.45 * (brillo || 0)}>{n}</text>
    </g>);
}
function Puerta({ x, abierta, t, luz = 0, sellada = 0 }) {
  const w = 210, h = 390, y = FLOOR - h;
  return (
    <g>
      <rect x={x - w / 2 - 16} y={y - 16} width={w + 32} height={h + 16} fill="#0C0B10" stroke="#4A4658" strokeWidth={6} />
      {luz > 0 && <path d={`M${x - w / 2},${FLOOR} L${x + w / 2},${FLOOR} L${x + w / 2 + 160},${FLOOR + 140} L${x - w / 2 - 160},${FLOOR + 140} Z`} fill={C.luz} opacity={0.18 * luz} filter="url(#blurM)" />}
      {luz > 0 && <rect x={x - w / 2} y={FLOOR - 6} width={w} height={6} fill={C.luz} opacity={luz} filter="url(#glow)" />}
      <g transform={`translate(${x - w / 2} 0) scale(${1 - 0.82 * abierta} 1)`}>
        <rect x={0} y={y} width={w} height={h} fill="#2B2836" stroke="#5B566C" strokeWidth={5} />
        <rect x={w * 0.25} y={y + 50} width={w * 0.5} height={80} fill="#0A090D" stroke="#5B566C" strokeWidth={4} />
        {[0.38, 0.5, 0.62].map((k) => <line key={k} x1={w * k} y1={y + 50} x2={w * k} y2={y + 130} stroke="#77728A" strokeWidth={5} />)}
        <circle cx={w * 0.82} cy={y + h * 0.55} r={9} fill={C.luz} filter="url(#glowS)" />
        {[0.22, 0.78].map((k, i) => <rect key={k} x={mix(-60, w * 0.04, sellada)} y={y + h * k - 10} width={60} height={20} rx={5} fill="#8C88A0" opacity={sellada > 0 ? 1 : 0} />)}
      </g>
    </g>);
}
function Trampilla({ x, ab, t }) {
  const w = 230;
  return (
    <g>
      {ab > 0 && <path d={`M${x - w / 2},${FLOOR} L${x + w / 2},${FLOOR} L${x + w / 2 - 30},${FLOOR + 420} L${x - w / 2 + 30},${FLOOR + 420} Z`} fill="url(#pozo)" opacity={clamp(ab * 1.5)} />}
      <g transform={`translate(${x - w / 2} ${FLOOR}) rotate(${80 * ab})`}><rect x={0} y={-8} width={w} height={16} fill="#3A3646" stroke={ab > 0 ? C.rojo : '#4A4658'} strokeWidth={4} /></g>
      <line x1={x - w / 2} y1={FLOOR + 1} x2={x + w / 2} y2={FLOOR + 1} stroke={C.rojo} strokeWidth={3} opacity={0.35 + 0.65 * ab} strokeDasharray="14 10" />
    </g>);
}
function Cono({ x, y, len = 650, ancho = 320, col = C.luz, op = 1, t }) {
  if (op <= 0.01) return null;
  return (
    <g opacity={op} style={{ mixBlendMode: 'screen' }}>
      <path d={`M${x - 16},${y} L${x + 16},${y} L${x + ancho / 2},${y + len} L${x - ancho / 2},${y + len} Z`} fill="url(#cono)" filter="url(#blurM)" />
      <ellipse cx={x} cy={y + len} rx={ancho / 2} ry={26} fill={col} opacity={0.22} filter="url(#blurM)" />
      {Array.from({ length: 26 }).map((_, i) => { const u = rnd(i), v = (rnd(i + 50) + t * 0.04 * (0.5 + rnd(i + 9))) % 1; const yy = y + 40 + v * (len - 60); const half = 16 + (ancho / 2 - 16) * (yy - y) / len;
        return <circle key={i} cx={x + (u * 2 - 1) * half * 0.85 + Math.sin(t * 0.7 + i) * 8} cy={yy} r={1.5 + rnd(i + 3) * 2.5} fill="#FFF7D6" opacity={0.35 + 0.4 * Math.sin(t * 2 + i) ** 2} />; })}
    </g>);
}
function Senal({ x, y, txt, col, on, t, size = 58 }) {
  const fl = on <= 0 ? 0 : on < 1 ? (rnd(Math.floor(t * 30)) > 0.45 ? on : 0.15) : 0.9 + 0.1 * nz(t * 4, 3);
  return <text x={x} y={y} textAnchor="middle" fontFamily="Anton" fontSize={size} letterSpacing={4} fill="#FFFFFF" stroke={col} strokeWidth={4} paintOrder="stroke" opacity={0.15 + 0.85 * fl} filter="url(#glow)">{txt}</text>;
}
function Burbuja({ x, y, txt, k, col = C.blanco, size = 44, w }) {
  if (k <= 0.01) return null; const ww = w || txt.length * size * 0.52 + 50;
  return (
    <g transform={`translate(${x} ${y}) scale(${k})`}>
      <path d={`M${-ww / 2},-44 h${ww} v76 h${-ww / 2 + 40} l-26,30 l-4,-30 h${-ww / 2 - 10} z`} fill="#0F0E14" stroke={col} strokeWidth={5} filter="url(#glowS)" />
      <text x={0} y={12} textAnchor="middle" fontFamily="Anton" fontSize={size} fill={col}>{txt}</text>
    </g>);
}
function Esquirlas({ x, y, t0, t, n = 26, col = C.luz }) {
  const dt = t - t0; if (dt < 0 || dt > 1.6) return null;
  return (<g>{Array.from({ length: n }).map((_, i) => {
    const a = -Math.PI * (0.1 + 0.8 * rnd(i)), v = 380 + 700 * rnd(i + 7); const vx = Math.cos(a) * v, vy = Math.sin(a) * v;
    const px = x + vx * dt, py = Math.min(y + vy * dt + 1300 * dt * dt, FLOOR - 4), op = clamp(1.4 - dt);
    if (i % 2) return <line key={i} x1={px} y1={py} x2={px - vx * 0.03} y2={py - (vy + 2600 * dt) * 0.03} stroke={col} strokeWidth={4} strokeLinecap="round" opacity={op} filter="url(#glowS)" />;
    return <polygon key={i} points="-9,-5 8,-8 4,9" transform={`translate(${px} ${py}) rotate(${dt * 900 * (rnd(i + 2) - 0.5)})`} fill="#E8F6FF" opacity={op * 0.9} />;
  })}</g>);
}
function Calor({ x, y, t, op = 1 }) {
  if (op <= 0) return null;
  return <g opacity={op}>{[0, 1, 2, 3].map((i) => { const ph = (t * 0.6 + i * 0.25) % 1;
    return <path key={i} d={`M${x - 36 + i * 24},${y - ph * 160} q12,-22 0,-44 q-12,-22 0,-44`} stroke="#FF8A3D" strokeWidth={5} fill="none" strokeLinecap="round" opacity={Math.sin(ph * Math.PI)} filter="url(#glowS)" />; })}</g>;
}

// ---------- mundo ----------
const X = { trono: 640, libertad: 170, torre: 1110, farol: 430, pal: 1950, reloj: 1680, puerta: 2300, muro: 2460, lampara: 2830, tramp: 2680, diag: [4060, 4460, 4860] };
const palIni = [0, 0, 0];
// eventos de palancas: [t, índice, abajo]
const EVP = [
  [A(4, 0.10), 0, 1], [A(4, 0.24), 0, 0], [A(4, 0.34), 1, 1], [A(4, 0.48), 2, 1], [A(4, 0.62), 1, 0], [A(4, 0.76), 2, 0],
  [A(6, 0.12), 2, 1], [A(7, 0.9), 2, 0],
  [A(8, 0.08), 1, 1], [A(8, 0.22), 0, 1], [A(9, 0.95), 0, 0], [A(9, 0.95), 1, 0],
  [WS(12, 'primera', 0.25), 0, 1], [WS(14, 'subió', 0.2), 0, 0], [WS(14, 'bajó', 0.45), 1, 1],
];
const palanca = (t, k) => { let v = palIni[k], tv = -9; for (const [te, i, a] of EVP) if (i === k && te <= t) { v = a; tv = te; } const pr = sp(t, tv, { damping: 9, stiffness: 260 }); return v ? clamp(pr, 0, 1.2) : 1 - clamp(pr, 0, 1.2); };
const lampEstado = (t) => {
  if (t >= A(15) && t < A(16)) return 'caliente';
  if (t >= A(8, 0.4) && t < A(10)) return 'on';
  if (t >= A(12) && t < A(14)) return 'on';
  return 'off';
};
const trampilla = (t) => Math.max(sp(t, A(7, 0.22), { damping: 8, stiffness: 200 }) * (t < A(8) ? 1 : 0), sp(t, WS(9, 'mal', 0.6), { damping: 8, stiffness: 200 }) * (t < A(10) ? 1 : 0));
const puerta = (t) => { const v = [[A(6, 0.4), A(6, 0.56)], [A(8, 0.33), A(8, 0.48)], [WS(14, 'entró', 0.75) - 0.25, A(15)]]; let k = 0; for (const [a, b] of v) if (t >= a - 0.3 && t < b + 0.3) k = Math.max(k, Math.min(tw(t, a - 0.3, a, 0, 1, EOUT), tw(t, b, b + 0.3, 1, 0))); return k; };

// cámara: claves {t, x, z, y?, r?, k: 'latigo'|'suave'|'corte'}
const yc = (z, foco = 860) => Math.max(foco, FLOOR - 370 / z);
const CAM = [
  { t: 0, x: 430, z: 1.55, y: 820, k: 'corte' },
  { t: A(0, 0.36), x: X.trono + 40, z: 1.45, y: 880, k: 'latigo' },
  { t: A(0, 0.64), x: 640, z: 0.92, k: 'suave' },
  { t: A(1), x: 600, z: 1.3, y: 880, k: 'suave' },
  { t: A(1, 0.5), x: 360, z: 1.2, k: 'suave' },
  { t: A(2), x: X.pal, z: 1.4, y: 830, k: 'latigo' },
  { t: A(3), x: 2390, z: 0.8, k: 'suave' },
  { t: A(4), x: X.pal - 40, z: 1.45, y: 860, k: 'latigo' },
  { t: A(5), x: X.puerta, z: 1.3, y: 880, k: 'suave' },
  { t: A(6), x: 2100, z: 1.0, k: 'corte' },
  { t: A(6, 0.58), x: 2720, z: 1.2, y: 880, k: 'corte' },
  { t: A(7, 0.2), x: X.tramp, z: 1.35, y: 1060, k: 'suave', r: -3 },
  { t: A(8), x: X.pal - 40, z: 1.35, y: 870, k: 'latigo' },
  { t: A(8, 0.46), x: 2720, z: 1.2, y: 880, k: 'corte' },
  { t: A(9), x: 2720, z: 1.45, y: 900, k: 'suave' },
  { t: WS(9, 'mal', 0.6), x: X.tramp, z: 1.3, y: 1060, k: 'suave', r: 3 },
  { t: A(10), x: 1660, z: 1.0, k: 'corte' },
  { t: A(11), x: X.trono + 60, z: 1.4, y: 880, k: 'latigo' },
  { t: A(11, 0.55), x: 760, z: 1.05, k: 'suave' },
  { t: A(12), x: X.pal - 60, z: 1.4, y: 860, k: 'latigo' },
  { t: WS(12, 'sentó', 0.7), x: 1840, z: 1.15, k: 'suave' },
  { t: A(13), x: 1700, z: 0.95, k: 'suave' },
  { t: A(14), x: X.pal, z: 1.7, y: 900, k: 'latigo' },
  { t: WS(14, 'entró', 0.75) - 0.2, x: X.puerta - 80, z: 1.15, k: 'latigo' },
  { t: A(15), x: X.lampara - 80, z: 1.55, y: 860, k: 'corte' },
  { t: A(16), x: X.diag[0], z: 1.35, y: 880, k: 'latigo' },
  { t: A(17), x: X.diag[1], z: 1.35, y: 880, k: 'latigo' },
  { t: A(18), x: X.diag[2], z: 1.35, y: 880, k: 'latigo' },
  { t: A(19), x: 520, z: 1.0, k: 'latigo' },
  { t: A(19, 0.55), x: 330, z: 1.2, k: 'suave' },
];
const CFG = { latigo: { damping: 20, stiffness: 120, mass: 1 }, suave: { damping: 30, stiffness: 28, mass: 1.4 } };
const camAt = (t) => {
  let i = 0; while (i + 1 < CAM.length && CAM[i + 1].t <= t) i++;
  const k = CAM[i], tgt = (c) => ({ x: c.x, z: c.z, y: c.y ?? yc(c.z), r: c.r || 0 });
  const b = tgt(k), a = i ? camAt(k.t - 1e-4) : b;
  const p = k.k === 'corte' ? 1 : sp(t, k.t, CFG[k.k]);
  const drift = (t - k.t) * 0.012; // empuje continuo dentro del plano
  return { x: mix(a.x, b.x, p), y: mix(a.y, b.y, p), z: mix(a.z, b.z, p) * (1 + Math.min(drift, 0.06)), r: mix(a.r, b.r, p) };
};
const memo = new Map();
const cam = (t) => { const kk = Math.round(t * FPS); if (!memo.has(kk)) memo.set(kk, camAt(t)); return memo.get(kk); };
const SACU = [[A(0, 0.17), 26], [A(7, 0.24), 22], [WS(9, 'mal', 0.6), 26], [WS(15, 'tocó', 0.6) + 0.15, 14], [A(11, 0.1), 8], [WS(12, 'primera', 0.25), 7], [WS(14, 'bajó', 0.45), 8]];

// ---------- escenas de personajes ----------
const tSh = A(0, 0.17);
const HEROE = [
  { t: 0, x: 120, p: 'stand' }, { t: A(0, 0.1), x: 375, move: 1, p: 'stand' }, { t: A(0, 0.11), x: 375, p: 'scared', face: 'O', f: 1 },
  { t: A(0, 0.4), x: 375, p: 'shrug', face: 'frown', f: 1 }, { t: A(1), x: 420, p: 'sad', face: 'frown' }, { t: A(2), hide: 1 },
  { t: A(10), x: 1430, p: 'stand' }, { t: A(10, 0.55), x: 1760, move: 1, p: 'proud', face: 'smile' }, { t: A(10, 0.8), x: 1760, p: 'think', face: 'smile' }, { t: A(11), hide: 1 },
  { t: A(12), x: 1880, p: 'pullUp', face: 'smile' }, { t: WS(12, 'primera', 0.25), x: 1880, p: 'pullDown' }, { t: WS(12, 'primera', 0.25) + 0.35, x: 1880, p: 'stand' },
  { t: WS(12, 'sentó', 0.7) - 0.25, x: 1760, move: 1, p: 'stand' }, { t: WS(12, 'sentó', 0.7), x: 1760, p: 'sit', face: 'smile', f: 1 }, { t: A(13, 0.5), x: 1760, p: 'sit', face: 'normal', f: -1 },
  { t: A(14), x: 1880, p: 'pullUp', face: 'normal' }, { t: WS(14, 'subió', 0.2), x: 1880, p: 'pullDown' }, { t: WS(14, 'bajó', 0.45) - 0.15, x: 1925, p: 'pullUp' },
  { t: WS(14, 'bajó', 0.45), x: 1925, p: 'pullDown' }, { t: WS(14, 'entró', 0.75) - 0.25, x: X.puerta, move: 1, run: 1, p: 'stand' }, { t: WS(14, 'entró', 0.75), hide: 1 },
  { t: A(15), x: 2580, p: 'stand' }, { t: A(15, 0.3), x: 2730, move: 1, p: 'stand', face: 'normal' }, { t: WS(15, 'tocó', 0.6) - 0.1, x: 2730, p: 'touch', face: 'normal' },
  { t: WS(15, 'tocó', 0.6) + 0.15, x: 2710, p: 'recoil', face: 'O', shake: 4 }, { t: WS(15, 'caliente', 0.85) + 0.1, x: 2710, p: 'proud', face: 'grin' }, { t: A(16), hide: 1 },
  { t: A(19), x: 920, p: 'carry', face: 'smile', carry: 1 }, { t: A(19, 0.75), x: X.libertad + 40, move: 1, carry: 1, p: 'carry', face: 'smile' }, { t: A(19, 0.76), x: X.libertad + 40, p: 'proud', face: 'grin', f: -1, lampX: 1 }, { t: A(19, 0.97), hide: 1 },
];
const P1 = [
  { t: A(1), x: 200, p: 'sad', face: 'frown' }, { t: A(2), hide: 1 },
  { t: A(4), x: 1880, p: 'pullUp', face: 'smile' }, ...[0.1, 0.24, 0.34, 0.48, 0.62, 0.76].map((fr, i) => ({ t: A(4, fr), x: 1880 + (i % 3) * 40 - 40, p: i % 2 ? 'pullUp' : 'pullDown', face: 'grin' })),
  { t: A(5), x: 2200, p: 'think', face: 'normal', f: 1 },
  { t: A(6), x: 1960, p: 'pullUp', face: 'grin' }, { t: A(6, 0.12), x: 1960, p: 'pullDown' }, { t: A(6, 0.5), x: X.puerta, move: 1, run: 1, p: 'stand' }, { t: A(6, 0.52), hide: 1 },
  { t: A(6, 0.6), x: 2570, p: 'stand' }, { t: A(6, 0.8), x: X.tramp, move: 1, run: 1, p: 'scared', face: 'O' }, { t: A(7, 0.22), x: X.tramp, p: 'fall', face: 'O', fall: 1 }, { t: A(8), hide: 1 },
];
const P2 = [
  { t: A(1), x: 300, p: 'sad', face: 'frown' }, { t: A(2), hide: 1 },
  { t: A(8), x: 1920, p: 'pullUp', face: 'normal' }, { t: A(8, 0.08), x: 1920, p: 'pullDown' }, { t: A(8, 0.15), x: 1880, p: 'pullUp' }, { t: A(8, 0.22), x: 1880, p: 'pullDown', face: 'grin' },
  { t: A(8, 0.4), x: X.puerta, move: 1, run: 1, p: 'stand' }, { t: A(8, 0.42), hide: 1 },
  { t: A(8, 0.5), x: 2570, p: 'stand' }, { t: A(8, 0.7), x: X.tramp, move: 1, p: 'shrug', face: 'O' }, { t: A(9), x: X.tramp, p: 'point', face: 'smile', f: 1 },
  { t: WS(9, 'mal', 0.6), x: X.tramp, p: 'fall', face: 'O', fall: 1 }, { t: A(10), hide: 1 },
];
const SEAT = FLOOR - 70;
const REINA = [
  { t: 0, x: X.trono, y: SEAT, p: 'throne', face: 'normal', f: -1 }, { t: tSh + 0.1, x: X.trono, y: SEAT, p: 'throne', face: 'angry', f: -1 },
  { t: A(0, 0.36), x: X.trono - 20, y: FLOOR - 60, p: 'point', face: 'angry', f: -1, talk: 1 }, { t: A(0, 0.62), x: X.trono - 20, y: FLOOR - 60, p: 'open', face: 'grin', f: -1 },
  { t: A(1), x: X.trono, y: SEAT, p: 'throneSmug', face: 'grin', f: -1 }, { t: A(2), hide: 1 },
  { t: A(11), x: X.trono, y: FLOOR - 60, p: 'laugh', face: 'laugh', f: -1 }, { t: A(11, 0.45), x: X.trono, y: FLOOR - 60, p: 'point', face: 'grin', f: -1, talk: 1 }, { t: A(12), hide: 1 },
  { t: A(19), x: X.trono, y: FLOOR - 60, p: 'cross', face: 'normal', f: -1 }, { t: A(19, 0.5), x: X.trono, y: FLOOR - 60, p: 'scared', face: 'O', f: -1 },
];
const corte = (x0, t0, t1, modo) => [0, 1, 2].map((j) => [{ t: t0, x: x0 + j * 90, p: modo, face: modo === 'laugh' ? 'laugh' : 'O', f: modo === 'laugh' ? -1 : 1 }, { t: t1, hide: 1 }]);
const CORTE = [...corte(830, A(11), A(12), 'laugh'), ...corte(1360, A(13), A(14), 'laugh'), ...corte(800, A(19, 0.4), A(20 - 1, 1) + 2, 'scared')];

// ---------- HUD ----------
function Hud({ t }) {
  const presos = t < A(7, 0.25) ? 3 : t < WS(9, 'mal', 0.6) ? 2 : 1;
  const lamp = lampEstado(t), est = t < A(6, 0.6) ? '?' : lamp === 'on' ? 'ENCENDIDA' : lamp === 'caliente' ? 'CALIENTE' : t >= A(16) ? '1 · 2 · 3' : 'APAGADA';
  const colL = lamp === 'on' ? C.luz : lamp === 'caliente' ? '#FF8A3D' : C.verde;
  const reloj = t >= A(13) && t < A(14) ? Math.floor(tw(t, A(13), A(13, 0.85), 0, 600, Easing.bezier(0.5, 0, 0.3, 1))) : null;
  const pop = (t0) => 1 + 0.25 * pulso(t, t0, 0.4);
  const barra = clamp(t / D.dur);
  return (
    <g>
      <rect x={0} y={0} width={W} height={430} fill="url(#hudG)" />
      <text x={540} y={128} textAnchor="middle" fontFamily="Anton" fontSize={64} letterSpacing={2} fill={C.blanco}>¿CUÁL <tspan fill={C.luz}>PALANCA</tspan>?</text>
      <g transform="translate(150 230)">
        <text textAnchor="middle" fontFamily="Oswald" fontWeight={700} fontSize={24} fill={C.p1} letterSpacing={2}>CONDENADOS</text>
        <text y={78} textAnchor="middle" fontFamily="Anton" fontSize={70} fill={C.p1} transform={`scale(${pop(A(7, 0.25)) * pop(WS(9, 'mal', 0.6))})`} filter="url(#glowS)">{presos}</text>
      </g>
      <g transform="translate(540 232)">
        <text y={86} textAnchor="middle" fontFamily="Anton" fontSize={112} fill={reloj != null ? C.rojo : C.blanco} filter="url(#glowS)">{reloj != null ? `${String(Math.floor(reloj / 60)).padStart(2, '0')}:${String(reloj % 60).padStart(2, '0')}` : '1'}</text>
        <text y={-6} textAnchor="middle" fontFamily="Oswald" fontWeight={700} fontSize={24} fill="#A9A6B8" letterSpacing={2}>{reloj != null ? 'MINUTOS' : 'ENTRADA'}</text>
        <rect x={-110} y={110} width={220} height={10} rx={5} fill="#2A2833" />
        <rect x={-110} y={110} width={220 * barra} height={10} rx={5} fill={C.rojo} filter="url(#glowS)" />
      </g>
      <g transform="translate(930 230)">
        <text textAnchor="middle" fontFamily="Oswald" fontWeight={700} fontSize={24} fill={C.verde} letterSpacing={2}>LÁMPARA</text>
        <text y={66} textAnchor="middle" fontFamily="Anton" fontSize={est.length > 6 ? 40 : 66} fill={colL} filter="url(#glowS)">{est}</text>
      </g>
    </g>);
}

// ---------- subtítulos (palabra por palabra) ----------
const BLOQ = []; L.forEach((l, li) => { let cur = []; const push = () => { if (cur.length) BLOQ.push({ li, w: cur }); cur = []; };
  l.palabras.forEach((p) => { const len = cur.reduce((s, q) => s + q.w.length + 1, 0); if (cur.length >= 3 || len + p.w.length > 15) push(); cur.push(p); if (/[.,;:?!…]$/.test(p.w)) push(); }); push(); });
function Subs({ t }) {
  if (t >= A(19, 0.55)) return null;
  let b = null; for (let i = 0; i < BLOQ.length; i++) { const nx = BLOQ[i + 1]; const fin = nx && nx.li === BLOQ[i].li ? nx.w[0].ini : L[BLOQ[i].li].fin + 0.15; if (t >= BLOQ[i].w[0].ini - 0.05 && t < fin) b = BLOQ[i]; }
  if (!b) return null;
  const words = b.w.map((p) => p.w.toUpperCase()); const tot = words.join(' ').length; const fs = tot > 13 ? 84 : 98;
  let xx = -(tot * fs * 0.5) / 2; const y = 1430;
  return (
    <g transform={`translate(540 ${y})`}>
      {b.w.map((p, i) => { const k = sp(t, p.ini - 0.04, { damping: 11, stiffness: 260 }); const act = t >= p.ini && t < p.fin + 0.08; const ww = words[i].length * fs * 0.5;
        const cx = xx + ww / 2; xx += ww + fs * 0.25; const col = p.kw ? C.luz : act ? '#FFFFFF' : '#E6E4F0';
        return <text key={i} x={cx} y={0} textAnchor="middle" fontFamily="Anton" fontSize={fs} fill={col} stroke="#0B0A0F" strokeWidth={12} paintOrder="stroke" letterSpacing={1}
          opacity={clamp(k * 1.5)} transform={`translate(${cx} ${(1 - clamp(k)) * 30}) scale(${0.55 + 0.45 * k}) translate(${-cx} 0)`} filter={p.kw || act ? 'url(#glowT)' : undefined}>{words[i]}</text>; })}
    </g>);
}

// ---------- escena completa ----------
function Fondo({ t, c }) {
  // capa lejana (parallax 0.5): paneles, tuberías y luces piloto
  const d = 0.5; const x0 = c.x * d;
  return (
    <g transform={`translate(${W / 2} ${900}) scale(${Math.pow(c.z, 0.6)}) translate(${-x0} ${-c.y + 30})`}>
      <rect x={-1200} y={CEIL - 40} width={5200} height={FLOOR - CEIL + 40} fill={C.pared} />
      {Array.from({ length: 34 }).map((_, i) => { const px = -900 + i * 150; return <g key={i}><rect x={px} y={CEIL + 30} width={136} height={FLOOR - CEIL - 70} fill="#15141B" stroke="#1F1D27" strokeWidth={3} />
        <rect x={px + 18} y={CEIL + 90} width={100} height={6} fill="#2E2B38" /><circle cx={px + 68} cy={CEIL + 60} r={5} fill={i % 4 === 0 ? C.rojo : '#3B3848'} opacity={i % 4 === 0 ? 0.5 + 0.5 * Math.sin(t * 3 + i) : 1} /></g>; })}
      <path d={`M-1200,${CEIL + 160} H4000`} stroke="#2F2C3A" strokeWidth={16} /><path d={`M-1200,${CEIL + 190} H4000`} stroke="#28252F" strokeWidth={8} />
      {/* ventanas con barrotes en el salón (luz de luna) */}
      {[60, 260].map((wx) => <g key={wx}><rect x={wx} y={CEIL + 230} width={120} height={170} fill="#22324A" opacity={0.7} />{[0.25, 0.5, 0.75].map((k) => <line key={k} x1={wx + 120 * k} y1={CEIL + 230} x2={wx + 120 * k} y2={CEIL + 400} stroke="#121118" strokeWidth={8} />)}</g>)}
    </g>);
}
function Mundo({ t, c }) {
  const lamp = lampEstado(t); const lampOn = lamp === 'on';
  const tFar = tSh; const farolK = t < tFar ? tw(t, A(0, 0.1), tFar, 0, 1, EIN) : 1;
  const balanceo = Math.sin(t * 2.4) * 4 * Math.exp(-Math.max(0, t - A(15, 0.5)) * 0.5) + (t > A(15) && t < A(16) ? Math.sin((t - WS(15, 'tocó', 0.6)) * 6) * 12 * Math.exp(-Math.max(0, t - WS(15, 'tocó', 0.6)) * 1.5) * (t > WS(15, 'tocó', 0.6) ? 1 : 0) : 0);
  const xr = t >= A(3, 0.15) && t < A(4) ? clamp(tw(t, A(3, 0.15), A(3, 0.4), 0, 1) - tw(t, A(4) - 0.3, A(4), 0, 1)) : 0;
  const oscuro = (t >= A(5, 0.55) && t < A(6)) ? tw(t, WS(5, 'puerta', 0.55), WS(5, 'puerta', 0.55) + 0.5, 0, 0.6) : 0;
  const hab = (t >= A(6, 0.58) && t < A(8)) || (t >= A(8, 0.46) && t < A(10)) || (t >= A(15) && t < A(16)); // dentro del cuarto oscuro
  const s = (keys, col, o, extra = {}) => { const e = estado(keys, t, { o }); if (!e) return null;
    const blink = (Math.sin(t * 1.3 + o * 3) > 0.985) ? 1 : 0;
    const ghosts = e.run ? [0.28, 0.14].map((g, i) => <Stick key={i} {...e} x={e.x - e.f * (i + 1) * 34} color={col} t={t} ghost={g} />) : null;
    return <g key={col + o}>{ghosts}<Stick {...e} color={col} t={t} blink={blink} {...extra} lamp={extra.lamp && e.carry} /></g>; };
  const pal = [0, 1, 2].map((k) => palanca(t, k));
  const cab = (k) => pal[k] > 0.5;
  return (
    <g>
      {/* paredes cercanas y techo */}
      <rect x={-600} y={CEIL - 400} width={5800} height={400} fill="#0E0D12" />
      <rect x={-600} y={CEIL - 34} width={5800} height={34} fill="url(#franja)" />
      <rect x={-600} y={FLOOR} width={5800} height={900} fill="url(#suelo)" />
      <line x1={-600} y1={FLOOR} x2={5200} y2={FLOOR} stroke="#4A4658" strokeWidth={5} />
      {/* focos cenitales */}
      {[[X.trono, 0], [430, 1], [X.pal, 2], [X.puerta, 3], [1680, 4]].map(([fx, i]) => <g key={'f' + i}>
        <rect x={fx - 40} y={CEIL - 4} width={80} height={14} rx={4} fill="#2A2833" /><ellipse cx={fx} cy={CEIL + 12} rx={30} ry={6} fill="#FFF3C4" filter="url(#glowS)" opacity={0.9} />
        <Cono x={fx} y={CEIL + 12} len={FLOOR - CEIL - 12} ancho={620} t={t} op={(hab ? 0 : 0.42) * (0.94 + 0.06 * nz(t * 2, 3, i))} /></g>)}
      {/* SALÓN */}
      <Puerta x={X.libertad} abierta={tw(t, A(19, 0.55), A(19, 0.7), 0, 1)} t={t} luz={t >= A(0, 0.62) ? 0.6 + 0.4 * tw(t, A(19, 0.55), A(19, 0.9), 0, 1) : 0} />
      <Puerta x={X.torre} abierta={0} t={t} />
      <Senal x={X.libertad} y={CEIL + 150} txt="LIBERTAD" col={C.verde} on={tw(t, A(0, 0.66), A(0, 0.74), 0, 1, (u) => u)} t={t} size={52} />
      <Senal x={X.torre} y={CEIL + 150} txt="TORRE" col={C.rojo} on={tw(t, A(0, 0.78), A(0, 0.86), 0, 1, (u) => u)} t={t} size={56} />
      <g>{/* trono */}
        <rect x={X.trono - 150} y={FLOOR - 60} width={300} height={60} fill="#1F1D27" stroke={C.reina} strokeWidth={4} filter="url(#glowS)" />
        <path d={`M${X.trono - 95},${FLOOR - 60} V${FLOOR - 330} Q${X.trono},${FLOOR - 420} ${X.trono + 95},${FLOOR - 330} V${FLOOR - 60}`} fill="#1A1820" stroke={C.reina} strokeWidth={6} filter="url(#glowS)" />
      </g>
      {/* farol de la reina: cae y se rompe en el gancho */}
      {t < tFar + 0.02 && <g transform={`translate(${X.farol} ${mix(780, FLOOR - 40, farolK)}) rotate(${farolK * 30 + Math.sin(t * 3) * 5})`}>
        <line x1={0} y1={-300 * (1 - farolK) - 10} x2={0} y2={-40} stroke="#6B6878" strokeWidth={4} opacity={1 - farolK} />
        <circle r={70} fill="url(#halo)" opacity={0.8} />
        <path d="M-26,-40 h52 l10,70 h-72 z" fill="#3A2F1A" stroke={C.luz} strokeWidth={5} filter="url(#glowS)" />
        <ellipse cx={0} cy={0} rx={9} ry={16 + 3 * Math.sin(t * 20)} fill="#FFD46B" filter="url(#glow)" />
      </g>}
      {t >= tFar && t < tFar + 1.6 && <g><circle cx={X.farol} cy={FLOOR - 20} r={200 * pulso(t, tFar, 0.5)} fill={C.luz} opacity={0.5 * pulso(t, tFar, 0.5)} filter="url(#blurM)" />
        <Esquirlas x={X.farol} y={FLOOR - 30} t0={tFar} t={t} /></g>}
      {s(REINA, C.reina, 0.7, { crown: true })}
      {CORTE.map((k, j) => s(k, C.corte, j * 1.7))}
      {/* PASILLO: palancas, cables, reloj y puerta */}
      <rect x={X.pal - 150} y={680} width={300} height={260} rx={16} fill="#1A1921" stroke="#3B3848" strokeWidth={5} />
      {[0, 1, 2].map((k) => <g key={k}>
        <path d={`M${X.pal - 90 + k * 90},${720} V${CEIL + 40 + k * 18} H${X.lampara + (k - 1) * 6}`} stroke={cab(k) ? C.verde : '#34313F'} strokeWidth={7} fill="none" opacity={hab ? 0 : 1} />
        {cab(k) && !hab && <path d={`M${X.pal - 90 + k * 90},${720} V${CEIL + 40 + k * 18} H${X.lampara + (k - 1) * 6}`} stroke="#DFFFEB" strokeWidth={4} fill="none" strokeDasharray="18 34" strokeDashoffset={-t * 400} filter="url(#glowS)" />}
        <Palanca x={X.pal - 90 + k * 90} y={850} n={k + 1} abajo={pal[k]} t={t} brillo={clamp(sp(t, WS(2, 'tres', 0.6) + k * 0.18) + (t > A(4) ? 1 : 0)) * (t > A(2) || t > A(4) ? 1 : 0) + (t >= A(16) ? 0 : 0)} />
      </g>)}
      <g transform={`translate(${X.reloj} 620)`}>
        <circle r={62} fill="#111016" stroke={t >= A(13) && t < A(14) ? C.rojo : '#4A4658'} strokeWidth={6} filter={t >= A(13) && t < A(14) ? 'url(#glowS)' : undefined} />
        <line x1={0} y1={0} x2={0} y2={-46} stroke={C.blanco} strokeWidth={5} strokeLinecap="round" transform={`rotate(${t >= A(13) ? tw(t, A(13), A(13, 0.85), 0, 3600, Easing.bezier(0.5, 0, 0.3, 1)) : 0})`} />
        <line x1={0} y1={0} x2={30} y2={0} stroke={C.blanco} strokeWidth={6} strokeLinecap="round" transform={`rotate(${t >= A(13) ? tw(t, A(13), A(13, 0.85), 0, 60, Easing.bezier(0.5, 0, 0.3, 1)) : 0})`} />
      </g>
      <Puerta x={X.puerta} abierta={puerta(t)} t={t} luz={t < A(5, 0.55) ? 0.7 : 0} sellada={t >= A(5) ? tw(t, WS(5, 'una', 0.25), WS(5, 'una', 0.25) + 0.35, 0, 1, EOUT) : 0} />
      {t >= A(5) && t < A(6) && <text x={X.puerta} y={640} textAnchor="middle" fontFamily="Anton" fontSize={150} fill="#FFFFFF" stroke={C.rojo} strokeWidth={6} paintOrder="stroke" filter="url(#glow)"
        transform={`translate(${X.puerta} 640) scale(${sp(t, WS(5, 'sola', 0.3), { damping: 9, stiffness: 220 })}) translate(${-X.puerta} -640)`}>1</text>}
      {/* MURO + rayos X */}
      <rect x={X.muro} y={CEIL} width={90} height={FLOOR - CEIL} fill="#17161D" stroke="#3B3848" strokeWidth={4} />
      <g opacity={hab ? 0 : 1 - xr * 0.9}><rect x={X.muro + 90} y={CEIL} width={1300} height={FLOOR - CEIL} fill="#121117" />
        {Array.from({ length: 30 }).map((_, i) => <rect key={i} x={X.muro + 100 + (i % 6) * 210 + ((Math.floor(i / 6) % 2) * 100)} y={CEIL + 20 + Math.floor(i / 6) * 140} width={190} height={120} fill="#18171E" stroke="#211F29" strokeWidth={3} />)}</g>
      {xr > 0 && <rect x={X.muro + 90} y={CEIL} width={1300} height={FLOOR - CEIL} fill="none" stroke={C.p2} strokeWidth={4} strokeDasharray="20 14" opacity={xr} />}
      {/* CUARTO de la lámpara (visible dentro o con rayos X) */}
      <g opacity={hab ? 1 : xr}>
        <line x1={X.lampara} y1={CEIL} x2={X.lampara + balanceo} y2={740} stroke="#77728A" strokeWidth={5} />
        {lampOn && <Cono x={X.lampara + balanceo} y={760} len={FLOOR - 760} ancho={520} t={t} op={1} />}
        <Bombilla estado={lamp} t={t} x={X.lampara + balanceo} y={780} r={38} />
        <Calor x={X.lampara + balanceo} y={720} t={t} op={lamp === 'caliente' ? clamp(tw(t, WS(15, 'tocó', 0.6), WS(15, 'tocó', 0.6) + 0.3, 0, 1)) : 0} />
        <Trampilla x={X.tramp} ab={trampilla(t)} t={t} />
        {xr > 0 && <g opacity={xr}><Burbuja x={X.lampara} y={630} txt="¿CUÁL?" k={sp(t, A(3, 0.4))} col={C.luz} size={46} /></g>}
      </g>
      {hab && <rect x={-600} y={CEIL - 40} width={X.muro + 600} height={FLOOR - CEIL + 900} fill="#050507" />}
      {/* rojo de alarma en las caídas */}
      {[A(7, 0.22), WS(9, 'mal', 0.6)].map((ta, i) => t >= ta && t < ta + 1.4 ? <Cono key={i} x={X.tramp} y={CEIL} len={FLOOR - CEIL} ancho={700} col={C.rojo} op={0.5 + 0.5 * Math.sin((t - ta) * 14)} t={t} /> : null)}
      {/* personajes */}
      {s(P1, C.p1, 1.3)}
      {s(P2, C.p2, 2.1)}
      {s(HEROE, C.heroe, 0.2, { lamp: true })}
      {/* globos y textos integrados */}
      <Burbuja x={X.trono} y={FLOOR - 480} txt="¿LIBERTAD O TORRE?" k={t >= A(0, 0.62) && t < A(1) ? sp(t, A(0, 0.64), { damping: 10, stiffness: 200 }) : 0} col={C.reina} size={42} />
      <Burbuja x={X.trono + 40} y={FLOOR - 480} txt="¡NADIE LO LOGRA!" k={t >= A(11, 0.45) && t < A(12) ? sp(t, A(11, 0.47), { damping: 10, stiffness: 200 }) : 0} col={C.reina} size={42} />
      <Burbuja x={X.tramp + 40} y={FLOOR - 450} txt="?" k={t >= A(8, 0.7) && t < A(9) ? sp(t, A(8, 0.7), { damping: 8, stiffness: 240 }) : 0} col={C.p2} size={60} w={90} />
      {[A(11), A(13)].map((ta, i) => t >= ta && t < ta + (L[11 + i * 2].fin - L[11 + i * 2].ini) ? [0, 1, 2].map((j) => { const k = sp(t, ta + 0.2 + j * 0.25, { damping: 8, stiffness: 260 }); const bx = (i ? 1360 : 830) + j * 90;
        return <text key={i + '' + j} x={bx} y={FLOOR - 400 - 20 * Math.sin(t * 10 + j)} textAnchor="middle" fontFamily="Anton" fontSize={44} fill={C.blanco} opacity={clamp(k)} transform={`rotate(${(j - 1) * 10} ${bx} ${FLOOR - 400})`}>JA</text>; }) : null)}
      {t >= A(10, 0.4) && t < A(11) && <g opacity={clamp(sp(t, A(10, 0.45)))}>
        <path d={`M1760,${FLOOR - 430} L1760,${FLOOR - 470} L1900,${FLOOR - 520}`} stroke={C.heroe} strokeWidth={4} fill="none" filter="url(#glowS)" />
        <text x={1910} y={FLOOR - 540} fontFamily="Anton" fontSize={40} fill={C.heroe} filter="url(#glowS)">EL DEL FAROL</text></g>}
      {t >= WS(15, 'caliente', 0.85) - 0.1 && t < A(16) && <text x={X.lampara} y={600} textAnchor="middle" fontFamily="Anton" fontSize={92} fill="#FFE2C8" stroke="#FF6A1F" strokeWidth={5} paintOrder="stroke" filter="url(#glow)"
        transform={`translate(${X.lampara} 600) scale(${sp(t, WS(15, 'caliente', 0.85) - 0.1, { damping: 8, stiffness: 240 })}) rotate(${Math.sin(t * 30) * 2}) translate(${-X.lampara} -600)`}>¡CALIENTE!</text>}
      {/* ZONA DIAGRAMA: tablero de neón */}
      <rect x={3800} y={CEIL} width={1400} height={FLOOR - CEIL} fill="#0F1016" />
      {Array.from({ length: 28 }).map((_, i) => <line key={i} x1={3800 + i * 50} y1={CEIL} x2={3800 + i * 50} y2={FLOOR} stroke="#1A2230" strokeWidth={2} />)}
      {Array.from({ length: 15 }).map((_, i) => <line key={'h' + i} x1={3800} y1={CEIL + i * 50} x2={5200} y2={CEIL + i * 50} stroke="#1A2230" strokeWidth={2} />)}
      {X.diag.map((dx, i) => { const t0 = A(16 + i), k = sp(t, t0 + 0.15, { damping: 12, stiffness: 160 }), k2 = sp(t, t0 + (L[16 + i].fin - L[16 + i].ini) * 0.55, { damping: 9, stiffness: 220 });
        const est = ['on', 'caliente', 'fria'][i], lab = ['ENCENDIDA', 'APAGADA + CALIENTE', 'APAGADA + FRÍA'][i], nro = [2, 1, 3][i], col = [C.luz, '#FF8A3D', C.hielo][i];
        if (t < t0 - 0.5) return null;
        return <g key={i} opacity={clamp(k * 1.4)}>
          <rect x={dx - 180} y={560} width={360} height={560} rx={24} fill="#12131B" stroke={col} strokeWidth={4} strokeDasharray="1400" strokeDashoffset={1400 * (1 - clamp(k))} filter="url(#glowS)" />
          <text x={dx} y={620} textAnchor="middle" fontFamily="Oswald" fontWeight={700} fontSize={i ? 26 : 34} letterSpacing={2} fill={col}>{lab}</text>
          <Bombilla estado={est} t={t} x={dx} y={740} r={44 * clamp(k)} />
          {i === 1 && <><Calor x={dx} y={680} t={t} op={1} /><text x={dx + 120} y={700} textAnchor="middle" fontFamily="Anton" fontSize={36} fill="#FF8A3D">10 MIN</text></>}
          {i === 2 && [0, 1, 2, 3, 4].map((j) => <path key={j} d="M0,-10 V10 M-10,0 H10 M-7,-7 L7,7 M7,-7 L-7,7" stroke={C.hielo} strokeWidth={3} transform={`translate(${dx + Math.cos(j * 1.3) * 80} ${740 + Math.sin(j * 1.7) * 70}) scale(${0.6 + 0.4 * Math.sin(t * 3 + j)})`} />)}
          <path d={`M${dx},${820} V${880}`} stroke={col} strokeWidth={6} markerEnd="url(#flecha)" opacity={clamp(k2 * 1.5)} />
          <g transform={`translate(${dx} 1010) scale(${clamp(k2, 0, 1.3)})`}>
            <text y={0} textAnchor="middle" fontFamily="Oswald" fontWeight={700} fontSize={30} fill="#B9B6C8" letterSpacing={2}>PALANCA</text>
            <text y={96} textAnchor="middle" fontFamily="Anton" fontSize={120} fill="#FFFFFF" stroke={col} strokeWidth={5} paintOrder="stroke" filter="url(#glow)">{nro}</text>
          </g>
        </g>; })}
      <text x={X.diag[0] - 20} y={CEIL + 70} fontFamily="Anton" fontSize={1} fill="none">.</text>
    </g>);
}
function Frente({ t, c }) {
  // capa cercana (parallax 1.6), oscura y desenfocada: cadenas y columnas
  const d = 1.6;
  const items = [[-220, 'col'], [40, 'cad'], [1000, 'cad'], [1180, 'col'], [2960, 'cad'], [3330, 'col'], [3480, 'cad'], [5300, 'col']];
  return (
    <g transform={`translate(${W / 2} 900) scale(${Math.pow(c.z, 1.25)}) translate(${-c.x * d} ${-c.y})`} filter="url(#blurF)">
      {items.map(([ix, ty], i) => { const x = ix * d; return ty === 'col'
        ? <g key={i}><rect x={x - 55} y={300} width={110} height={1400} fill="#08080B" /><rect x={x + 47} y={300} width={8} height={1400} fill={C.reina} opacity={0.35} /></g>
        : <g key={i}>{Array.from({ length: 9 }).map((_, j) => <ellipse key={j} cx={x + Math.sin(t * 0.8 + i) * 6 * j / 9} cy={330 + j * 44} rx={14} ry={24} fill="none" stroke="#0B0B0F" strokeWidth={9} />)}</g>; })}
    </g>);
}

function Video() {
  const f = useCurrentFrame(), t = f / FPS;
  const c = cam(t), cPrev = cam(Math.max(0, t - 1 / FPS));
  const vx = (c.x - cPrev.x) * c.z, vz = (c.z - cPrev.z) * 900;
  let shake = 0; for (const [ts, a] of SACU) shake += a * pulso(t, ts, 0.45);
  const sx = nz(t * 13, 2) * shake + nz(t, 0.5) * 3, sy = nz(t * 13, 2, 5) * shake + nz(t, 0.4, 2) * 3, rot = c.r + nz(t, 0.3, 7) * 0.35 + nz(t * 9, 3, 1) * shake * 0.03;
  const blurX = Math.min(Math.abs(vx) * 0.55, 46), blurY = Math.min(Math.abs(vz) * 0.4, 10);
  const flashB = Math.max(pulso(t, tSh, 0.22) * 0.45, pulso(t, WS(15, 'tocó', 0.6) + 0.15, 0.3) * 0.5);
  const flashR = Math.max(pulso(t, A(7, 0.22), 0.4), pulso(t, WS(9, 'mal', 0.6), 0.4)) * 0.5;
  const negro = Math.max(...[A(6, 0.58), A(8, 0.46), A(15), A(10)].map((tc) => (t >= tc - 0.07 && t < tc + 0.1 ? 1 - Math.abs(t - tc - 0.015) / 0.1 : 0)));
  const salida = t >= A(19, 0.55) ? tw(t, A(19, 0.75), A(19, 0.9), 0, 0.75) : 0;
  const q = A(19, 0.55);
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ background: C.bg }}>
      <defs>
        <filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur in="SourceGraphic" stdDeviation="5" result="a" /><feGaussianBlur in="SourceGraphic" stdDeviation="16" result="b" /><feGaussianBlur in="SourceGraphic" stdDeviation="34" result="c" /><feMerge><feMergeNode in="c" /><feMergeNode in="b" /><feMergeNode in="b" /><feMergeNode in="a" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
        <filter id="glowS" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur in="SourceGraphic" stdDeviation="5" result="a" /><feMerge><feMergeNode in="a" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
        <filter id="glowT" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur in="SourceGraphic" stdDeviation="9" result="a" /><feMerge><feMergeNode in="a" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
        <filter id="blurS"><feGaussianBlur stdDeviation="8" /></filter>
        <filter id="blurM" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22" /></filter>
        <filter id="blurF" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="10" /></filter>
        <filter id="mov" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation={`${blurX.toFixed(1)} ${blurY.toFixed(1)}`} /></filter>
        <radialGradient id="halo"><stop offset="0" stopColor={C.luz} stopOpacity="0.55" /><stop offset="1" stopColor={C.luz} stopOpacity="0" /></radialGradient>
        <radialGradient id="haloC"><stop offset="0" stopColor="#FF7A2A" stopOpacity="0.6" /><stop offset="1" stopColor="#FF7A2A" stopOpacity="0" /></radialGradient>
        <linearGradient id="cono" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={C.luz} stopOpacity="0.55" /><stop offset="1" stopColor={C.luz} stopOpacity="0.06" /></linearGradient>
        <linearGradient id="suelo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#24222D" /><stop offset="0.25" stopColor="#141319" /><stop offset="1" stopColor="#0B0A0E" /></linearGradient>
        <linearGradient id="pozo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#000" /><stop offset="0.6" stopColor="#1A0408" /><stop offset="1" stopColor={C.rojo} stopOpacity="0.35" /></linearGradient>
        <linearGradient id="hudG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#0E0D12" /><stop offset="0.8" stopColor="#0E0D12" stopOpacity="0.92" /><stop offset="1" stopColor="#0E0D12" stopOpacity="0" /></linearGradient>
        <pattern id="franja" width="56" height="34" patternUnits="userSpaceOnUse" patternTransform="skewX(-35)"><rect width="56" height="34" fill="#16151B" /><rect width="28" height="34" fill="#E8B923" /></pattern>
        <radialGradient id="vin" cx="0.5" cy="0.5" r="0.72"><stop offset="0.42" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity="0.9" /></radialGradient>
        <marker id="flecha" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#FFFFFF" /></marker>
      </defs>
      <g transform={`translate(${sx} ${sy}) rotate(${rot} 540 900)`}>
        <g filter={blurX > 1.5 || blurY > 1.5 ? 'url(#mov)' : undefined}>
          <Fondo t={t} c={c} />
          <g transform={`translate(${W / 2} 900) scale(${c.z}) translate(${-c.x} ${-c.y})`}><Mundo t={t} c={c} /></g>
          <g opacity={1 - Math.min(1, blurX / 30) * 0.4}><Frente t={t} c={c} /></g>
        </g>
      </g>
      {blurX > 8 && Array.from({ length: 14 }).map((_, i) => <line key={i} x1={0} x2={W} y1={520 + rnd(i + Math.floor(t * 30)) * 900} y2={520 + rnd(i + Math.floor(t * 30)) * 900} stroke="#FFFFFF" strokeWidth={2 + rnd(i) * 3} opacity={Math.min(0.35, blurX / 120) * rnd(i + 4)} />)}
      <rect width={W} height={H} fill="url(#vin)" />
      {oscuroOverlay(t)}
      <rect width={W} height={H} fill="#FFF6DA" opacity={flashB} />
      <rect width={W} height={H} fill={C.rojo} opacity={flashR} style={{ mixBlendMode: 'screen' }} />
      <rect width={W} height={H} fill={C.verde} opacity={salida * 0.35} style={{ mixBlendMode: 'screen' }} />
      <rect width={W} height={H} fill="#000" opacity={negro} />
      <Hud t={t} />
      <Subs t={t} />
      {t >= q && <g>{['¿TÚ HABRÍAS', 'SALIDO?'].map((ln, li) => <text key={li} x={540} y={1395 + li * 140} textAnchor="middle" fontFamily="Anton" fontSize={li ? 150 : 108} fill={li ? C.luz : '#FFFFFF'} stroke="#0B0A0F" strokeWidth={14} paintOrder="stroke" filter="url(#glowT)"
        transform={`translate(540 ${1350 + li * 140}) scale(${sp(t, q + li * 0.28, { damping: 9, stiffness: 180 })}) rotate(${li ? -3 : 2}) translate(-540 ${-1350 - li * 140})`}>{ln}</text>)}</g>}
    </svg>);
}
const oscuroOverlay = (t) => {
  const d = t >= A(5, 0.55) && t < A(6) ? tw(t, A(5, 0.6), A(5, 0.9), 0, 0.55) : 0;
  return d > 0 ? <rect width={W} height={H} fill="#000" opacity={d} /> : null;
};

registerRoot(() => <>
  <Composition id="NA01" component={Video} durationInFrames={Math.ceil(D.dur * FPS)} fps={FPS} width={W} height={H} />
</>);
