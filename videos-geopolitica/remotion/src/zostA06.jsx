// Short a06: motor a05 + movimiento copiado del análisis de Gemini (fondos nítidos, cara clara, pelo plano, abrigo largo, menos tinte): copia del estilo cutout de la referencia (ver shorts-virales/estilos/FICHA_ESTILO_CUTOUT_ZOST.md).
// Todo dibujado a mano en SVG (sin IA): cabezas enormes lila con degradado, contorno ciruela, pelo en festón, cuerpo cápsula con logo,
// fondos detallados con luz cálida, desenfoque de primer plano, viñeta, grano y bloom. Personajes animados a 12 fps aparentes, cámara a 60.
import React from 'react';
import { registerRoot, Composition, useCurrentFrame, Easing, spring, staticFile, delayRender, continueRender } from 'remotion';
import D from './dataA06.json';

const FPS = 60, W = 1080, H = 1920;
if (typeof document !== 'undefined' && !window.__fuentesA06) {
  window.__fuentesA06 = true;
  const h = delayRender('fuentes');
  Promise.all([['Montserrat', 'fonts/montserrat900.woff2', '900'], ['Montserrat', 'fonts/montserrat800.woff2', '800']].map(([n, f, w]) =>
    new FontFace(n, `url(${staticFile(f)})`, { weight: w }).load().then((ff) => document.fonts.add(ff)))).then(() => continueRender(h));
}
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const EIO = Easing.bezier(0.65, 0, 0.35, 1), EOUT = Easing.bezier(0.16, 1, 0.3, 1), EIN = Easing.bezier(0.7, 0, 0.84, 0);
const tw = (t, t0, t1, a, b, e = EIO) => a + (b - a) * e(clamp((t - t0) / Math.max(1e-6, t1 - t0)));
const sp = (t, t0, config = { damping: 10, stiffness: 180, mass: 1 }) => (t < t0 ? 0 : spring({ frame: (t - t0) * FPS, fps: FPS, config }));
const rnd = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const mix = (a, b, k) => a + (b - a) * k;
const q12 = (t) => Math.floor(t * 12) / 12; // animación de personajes a 12 fps aparentes, como la referencia
const L = D.lineas;
const A = (i, fr = 0) => L[i].ini + fr * (L[i].fin - L[i].ini);
const WS = (i, s, fb = 0.5) => { const p = L[i].palabras.find((w) => w.w.toLowerCase().replace(/[^a-záéíóúñü0-9]/g, '').startsWith(s)); return p ? p.ini : A(i, fb); };
const hablando = (t) => L.some((l) => l.palabras.some((p) => t >= p.ini && t < p.fin));

const K = '#1B1020'; // contorno ciruela casi negro
const SW = 14;       // grosor de contorno a escala 1
const AM = '#F6C531';

// ---------- definiciones globales (degradados, filtros) ----------
const Defs = () => <defs>
  <radialGradient id="piel" cx="0.4" cy="0.36" r="0.72"><stop offset="0" stopColor="#F2F1FC" /><stop offset="0.5" stopColor="#E2E1F6" /><stop offset="0.8" stopColor="#CBC9EE" /><stop offset="1" stopColor="#A9A5DA" /></radialGradient>
  <radialGradient id="vin" cx="0.5" cy="0.47" r="0.75"><stop offset="0.42" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#0A0414" stopOpacity="0.5" /></radialGradient>
  <radialGradient id="glowC" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#FFE2A0" stopOpacity="0.85" /><stop offset="1" stopColor="#FFB040" stopOpacity="0" /></radialGradient>
  <radialGradient id="glowB" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#A8D4FF" stopOpacity="0.8" /><stop offset="1" stopColor="#5A8CFF" stopOpacity="0" /></radialGradient>
  <radialGradient id="sombraSuelo" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#000" stopOpacity="0.35" /><stop offset="1" stopColor="#000" stopOpacity="0" /></radialGradient>
  <radialGradient id="luzCalida" cx="0.25" cy="0.3" r="0.8"><stop offset="0" stopColor="#FF9A50" stopOpacity="0.14" /><stop offset="1" stopColor="#FF9A50" stopOpacity="0" /></radialGradient>
  <linearGradient id="cieloNoche" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#24184E" /><stop offset="1" stopColor="#4A2E86" /></linearGradient>
  <linearGradient id="cieloTarde" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#5B3C8E" /><stop offset="0.6" stopColor="#E0705A" /><stop offset="1" stopColor="#F6B15A" /></linearGradient>
  <linearGradient id="cieloAlba" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2B2D6E" /><stop offset="0.65" stopColor="#B4628A" /><stop offset="1" stopColor="#F3A66B" /></linearGradient>
  <linearGradient id="cieloDia" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#5DB5F0" /><stop offset="1" stopColor="#BFE6FA" /></linearGradient>
  <clipPath id="cabezaClip"><circle r={330} /></clipPath>
  <filter id="dof" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="0" /></filter>
  <filter id="dof2" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="0" /></filter>
  <filter id="dofFondo" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="16" /></filter>
  <filter id="bloom" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22" /></filter>
  <filter id="sombra" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="10" floodColor="#000" floodOpacity="0.35" /></filter>
  <filter id="sombraTxt" x="-20%" y="-40%" width="140%" height="180%"><feDropShadow dx="0" dy="6" stdDeviation="5" floodColor="#000" floodOpacity="0.55" /></filter>
  <filter id="whip" x="-20%" y="-5%" width="140%" height="110%"><feGaussianBlur stdDeviation="46 0" /></filter>
  <filter id="zoomB" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="9" /></filter>
</defs>;

// colores de ropa con su sombra
const ROPA = {
  mateo: { c: '#2F7BE0', d: '#163F8C', logo: 'estrella' },
  rosa: { c: '#3E8E7A', d: '#276656', logo: null, abrigo: 1 },
  s1: { c: '#2E9E62', d: '#1D6B42', logo: 'corazon' },
  s2: { c: '#E3862B', d: '#A85A14', logo: 'flor' },
  s3: { c: '#D9362B', d: '#9C1F18', logo: 'corazon' },
  lucia: { c: '#7A3F9E', d: '#55277A', logo: null, abrigo: 1 },
  beto: { c: '#E0A82E', d: '#A0731A', logo: 'estrella' },
  ernesto: { c: '#D2452E', d: '#932A18', logo: 'luna' },
  tito: { c: '#9A6A44', d: '#6A4426', logo: null, tirantes: 1 },
};
const PELO = { mateo: ['#4A2A1A', '#4A2A1A'], rosa: ['#D3D0E2', '#D3D0E2'], s1: ['#B8482E', '#7E2C18'], s2: ['#2B2236', '#16111D'], s3: ['#E8C36A', '#B8923E'], lucia: ['#9A4A2A', '#9A4A2A'], beto: ['#6A6470', '#433E48'], ernesto: ['#2B2236', '#2B2236'], tito: ['#ECEAF4', '#ECEAF4'] };
function GradRopa({ id, c, d }) {
  return <radialGradient id={id} cx="0.42" cy="0.32" r="0.8"><stop offset="0" stopColor={c} /><stop offset="0.72" stopColor={c} /><stop offset="1" stopColor={d} /></radialGradient>;
}
function GradPelo({ id, c, d }) {
  return <linearGradient id={id} x1="0.2" y1="0" x2="0.8" y2="1"><stop offset="0" stopColor={c} /><stop offset="1" stopColor={d} /></linearGradient>;
}
const DefsRopa = () => <defs>{Object.entries(ROPA).map(([k, v]) => <GradRopa key={k} id={'r_' + k} c={v.c} d={v.d} />)}
  {Object.entries(PELO).map(([k, v]) => <GradPelo key={k} id={'p_' + k} c={v[0]} d={v[1]} />)}</defs>;

// ---------- piezas del personaje (coordenadas locales: cabeza r=330 centrada en 0,0) ----------
const R = 330;
const ABRIGO = 'M0,185 C-210,185 -265,380 -280,620 C-295,820 -320,1050 -330,1235 Q0,1265 330,1235 C320,1050 295,820 280,620 C265,380 210,185 0,185 Z';
const festón = (y0, n, x0 = -R - 30, x1 = R + 30, amp = 46) => {
  const w = (x1 - x0) / n; let d = `M${x0},${y0}`;
  for (let i = 0; i < n; i++) d += ` Q${x0 + w * (i + 0.5)},${y0 + amp} ${x0 + w * (i + 1)},${y0}`;
  return d;
};
function Pelo({ tipo }) {
  const f = `url(#p_${tipo})`;
  if (tipo === 'mateo' || tipo === 'ernesto') {
    const borde = festón(-150, 5, -300, 330, 50);
    return <g>
      <g clipPath="url(#cabezaClip)">
        <path d={`${borde} L360,-420 L-360,-420 L-360,60 L-300,60 L-300,-150 Z`} fill={f} />
        <path d={`M-360,-150 L-300,-150 L-300,40 Q-320,60 -360,60 Z`} fill={f} />
        <path d={borde} fill="none" stroke={K} strokeWidth={SW} strokeLinejoin="round" />
        <path d="M-300,-150 L-300,40" stroke={K} strokeWidth={SW} strokeLinecap="round" />
      </g>
    </g>;
  }
  if (tipo === 'beto' || tipo === 'tito') { // calvo con laterales en festón y tres pelos arriba
    return <g>
      <g clipPath="url(#cabezaClip)">
        <path d={`M-360,-80 Q-330,-40 -300,-90 Q-280,-40 -250,-80 L-270,170 L-360,170 Z`} fill={f} stroke={K} strokeWidth={SW} strokeLinejoin="round" />
        <path d={`M360,-80 Q330,-40 300,-90 Q280,-40 250,-80 L270,170 L360,170 Z`} fill={f} stroke={K} strokeWidth={SW} strokeLinejoin="round" />
        <path d="M-180,-250 Q0,-310 170,-260" fill="none" stroke="#FFFFFF" strokeWidth={18} strokeLinecap="round" opacity={0.45} />
      </g>
      <path d="M-40,-326 Q-60,-400 -10,-420 M10,-330 Q20,-410 70,-410 M50,-322 Q100,-380 140,-360" fill="none" stroke={K} strokeWidth={9} strokeLinecap="round" />
    </g>;
  }
  // señoras, abuela y mamá: casco con festón + moño
  const borde = festón(-120, 6, -340, 340, 42);
  return <g>
    {tipo !== 's1' && <circle cx={tipo === 's3' ? 150 : 0} cy={tipo === 's3' ? -330 : -360} r={tipo === 'rosa' ? 118 : 95} fill={f} stroke={K} strokeWidth={SW} />}
    {tipo === 's1' && [-220, -80, 80, 220].map((x, i) => <circle key={i} cx={x} cy={-300 + Math.abs(x) * 0.25} r={95} fill={f} stroke={K} strokeWidth={SW} />)}
    <g clipPath="url(#cabezaClip)">
      <path d={`${borde} L360,-420 L-360,-420 Z`} fill={f} />
      <path d={`M-360,-130 L-312,-120 Q-330,60 -290,150 L-360,150 Z`} fill={f} />
      <path d={`M360,-130 L312,-120 Q330,60 290,150 L360,150 Z`} fill={f} />
      <path d={borde} fill="none" stroke={K} strokeWidth={SW} strokeLinejoin="round" />
      <path d="M-312,-120 Q-330,60 -290,150 M312,-120 Q330,60 290,150" fill="none" stroke={K} strokeWidth={SW} />
    </g>
  </g>;
}
const EX = 98; // separación de ojos
function Ojos({ e, look = [0, 0], blink }) {
  const [lx, ly] = look; const xs = [-EX + lx, EX + lx + 8], y = 18 + ly;
  if (blink || e === 'closed') return <g>{xs.map((x, i) => <path key={i} d={`M${x - 44},${y + 4} Q${x},${y + 30} ${x + 44},${y + 4}`} fill="none" stroke={K} strokeWidth={15} strokeLinecap="round" />)}</g>;
  if (e === 'happy') return <g>{xs.map((x, i) => <path key={i} d={`M${x - 44},${y + 18} Q${x},${y - 40} ${x + 44},${y + 18}`} fill="none" stroke={K} strokeWidth={15} strokeLinecap="round" />)}</g>;
  if (e === 'half') return <g>{xs.map((x, i) => <g key={i}><ellipse cx={x} cy={y + 18} rx={42} ry={36} fill={K} /><path d={`M${x - 56},${y + 2} L${x + 56},${y + 2}`} stroke={K} strokeWidth={14} strokeLinecap="round" /></g>)}</g>;
  const big = e === 'wide' ? 1.14 : 1;
  const ojos = xs.map((x, i) => <ellipse key={i} cx={x} cy={y} rx={42 * big} ry={62 * big} fill={K} />);
  let cejas = null;
  if (e === 'wide_') cejas = xs.map((x, i) => <path key={i} d={`M${x - 46},${y - 112} Q${x},${y - 138} ${x + 46},${y - 112}`} fill="none" stroke={K} strokeWidth={14} strokeLinecap="round" />);
  if (e === 'angry') cejas = xs.map((x, i) => <path key={i} d={i ? `M${x - 50},${y - 70} L${x + 46},${y - 100}` : `M${x - 46},${y - 100} L${x + 50},${y - 70}`} stroke={K} strokeWidth={16} strokeLinecap="round" />);
  if (e === 'worried') cejas = xs.map((x, i) => <path key={i} d={i ? `M${x - 46},${y - 104} L${x + 46},${y - 84}` : `M${x - 46},${y - 84} L${x + 46},${y - 104}`} stroke={K} strokeWidth={14} strokeLinecap="round" />);
  if (e === 'confused') cejas = xs.map((x, i) => <path key={i} d={i ? `M${x - 46},${y - 112} Q${x},${y - 130} ${x + 46},${y - 106}` : `M${x - 46},${y - 86} L${x + 46},${y - 92}`} fill="none" stroke={K} strokeWidth={14} strokeLinecap="round" />);
  return <g>{ojos}{cejas}</g>;
}
const BOCA_Y = 158;
function Boca({ m, x = 12 }) {
  const y = BOCA_Y;
  if (m === 'closed') return <path d={`M${x - 26},${y} Q${x},${y + 10} ${x + 26},${y}`} fill="none" stroke={K} strokeWidth={10} strokeLinecap="round" />;
  if (m === 'flat') return <path d={`M${x - 34},${y} L${x + 34},${y}`} stroke={K} strokeWidth={10} strokeLinecap="round" />;
  if (m === 'smile') return <path d={`M${x - 58},${y - 10} Q${x},${y + 46} ${x + 58},${y - 10}`} fill="none" stroke={K} strokeWidth={11} strokeLinecap="round" />;
  if (m === 'smug') return <path d={`M${x - 50},${y + 6} Q${x + 10},${y + 26} ${x + 58},${y - 20}`} fill="none" stroke={K} strokeWidth={11} strokeLinecap="round" />;
  if (m === 'o') return <ellipse cx={x} cy={y + 6} rx={34} ry={44} fill="#5A0A14" stroke={K} strokeWidth={9} />;
  if (m === 'small') return <ellipse cx={x} cy={y + 4} rx={22} ry={26} fill="#5A0A14" stroke={K} strokeWidth={9} />;
  if (m === 'teeth') return <g><rect x={x - 70} y={y - 22} width={140} height={58} rx={22} fill="#FFFFFF" stroke={K} strokeWidth={10} />
    <path d={`M${x - 66},${y + 7} L${x + 66},${y + 7} M${x - 35},${y - 22} L${x - 35},${y + 36} M${x},${y - 22} L${x},${y + 36} M${x + 35},${y - 22} L${x + 35},${y + 36}`} stroke={K} strokeWidth={5} /></g>;
  if (m === 'sad') return <path d={`M${x - 46},${y + 22} Q${x},${y - 20} ${x + 46},${y + 22}`} fill="none" stroke={K} strokeWidth={11} strokeLinecap="round" />;
  // open: sonrisa abierta
  return <g><path d={`M${x - 62},${y - 14} Q${x},${y - 6} ${x + 62},${y - 14} Q${x + 50},${y + 70} ${x},${y + 72} Q${x - 50},${y + 70} ${x - 62},${y - 14} Z`} fill="#5A0A14" stroke={K} strokeWidth={10} strokeLinejoin="round" />
    <path d={`M${x - 30},${y + 52} Q${x},${y + 30} ${x + 30},${y + 52} Q${x},${y + 70} ${x - 30},${y + 52}`} fill="#C8455A" /></g>;
}
function Logo({ tipo, x = 40, y = 520 }) {
  if (tipo === 'luna') return <g><circle cx={x} cy={y} r={128} fill="#F2C230" stroke={K} strokeWidth={9} /><path d={`M${x + 30},${y - 80} A90,90 0 1 0 ${x + 30},${y + 80} A70,70 0 1 1 ${x + 30},${y - 80} Z`} fill="#FFFFFF" stroke={K} strokeWidth={8} /></g>;
  if (tipo === 'estrella') { const p = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 50 : 112; p.push(`${x + Math.cos(a) * r},${y + Math.sin(a) * r}`); }
    return <g><circle cx={x} cy={y} r={128} fill="#F2C230" stroke={K} strokeWidth={9} /><polygon points={p.join(' ')} fill="#FFFFFF" stroke={K} strokeWidth={8} strokeLinejoin="round" transform={`translate(${x} ${y}) scale(0.72) translate(${-x} ${-y})`} /></g>; }
  if (tipo === 'corazon') return <path d={`M${x},${y + 70} C${x - 150},${y - 20} ${x - 70},${y - 120} ${x},${y - 40} C${x + 70},${y - 120} ${x + 150},${y - 20} ${x},${y + 70} Z`} fill="#FFD6E2" stroke={K} strokeWidth={9} strokeLinejoin="round" />;
  return <g>{[0, 1, 2, 3, 4].map((i) => { const a = i * 1.2566; return <circle key={i} cx={x + Math.cos(a) * 52} cy={y + Math.sin(a) * 52} r={46} fill="#FFE07A" stroke={K} strokeWidth={8} />; })}<circle cx={x} cy={y} r={36} fill="#E5533D" stroke={K} strokeWidth={8} /></g>;
}
// brazo: tubo del hombro a la mano, codo con curva; mano = bolita oscura
const BR = {
  down: [-310, 760], downR: [310, 760], cel: [70, 500], oreja: [-250, 90], boca: [-10, 330], señala: [-470, 160], cadera: [-330, 640],
  arriba: [-360, -260], celR: [190, 520], pecho: [-60, 560], puntero: [-520, -60], lupaR: [300, 330],
};
function Brazo({ lado, mano, col, colD, t, prop, s }) {
  const sx = lado * 228, sy = 400; const [hx, hy] = mano;
  const ex = (sx + hx) / 2 + lado * 60, ey = (sy + hy) / 2 + 60;
  const d = `M${sx},${sy} Q${ex},${ey} ${hx},${hy}`;
  return <g>
    <path d={d} fill="none" stroke={K} strokeWidth={66} strokeLinecap="round" />
    <path d={d} fill="none" stroke={colD} strokeWidth={44} strokeLinecap="round" />
    <path d={d} fill="none" stroke={col} strokeWidth={22} strokeLinecap="round" opacity={0.55} transform="translate(-6 -6)" />
    {prop === 'cel' && <Cel x={hx + 18} y={hy - 70} rot={-12} t={t} />}
    {prop === 'lupa' && <g><path d={`M${hx},${hy} L${hx - 90},${hy - 130}`} stroke="#5A3420" strokeWidth={30} strokeLinecap="round" /><circle cx={hx - 170} cy={hy - 250} r={140} fill="#BFE7F0" fillOpacity={0.45} stroke={K} strokeWidth={22} /><circle cx={hx - 170} cy={hy - 250} r={124} fill="none" stroke="#E0A82E" strokeWidth={12} /><path d={`M${hx - 240},${hy - 300} Q${hx - 210},${hy - 340} ${hx - 160},${hy - 350}`} stroke="#FFF" strokeWidth={14} fill="none" strokeLinecap="round" opacity={0.8} /></g>}
    {prop === 'sarten' && <g><path d={`M${hx},${hy} L${hx + 170},${hy - 40}`} stroke="#3A3A3A" strokeWidth={34} strokeLinecap="round" /><ellipse cx={hx + 330} cy={hy - 70} rx={170} ry={70} fill="#3A3A44" stroke={K} strokeWidth={14} /><ellipse cx={hx + 330} cy={hy - 80} rx={140} ry={50} fill="#55555F" />{[[-50, 0], [50, -10]].map(([dx, dy], i) => <g key={i}><ellipse cx={hx + 330 + dx} cy={hy - 80 + dy} rx={56} ry={26} fill="#FFFFFF" stroke={K} strokeWidth={6} /><circle cx={hx + 330 + dx} cy={hy - 84 + dy} r={18} fill="#F6C531" stroke={K} strokeWidth={5} /></g>)}</g>}
    {prop === 'puntero' && <path d={`M${hx},${hy} L${hx + 260},${hy - 200}`} stroke="#8A5A3C" strokeWidth={22} strokeLinecap="round" />}
    <circle cx={hx} cy={hy} r={54} fill={K} />
    <circle cx={hx - 14} cy={hy - 16} r={16} fill="#4A3555" opacity={0.6} />
  </g>;
}
function Cel({ x, y, rot = 0, t, s = 1, luz }) {
  return <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    {luz && <circle r={260} fill="url(#glowB)" opacity={0.7} filter="url(#bloom)" />}
    <rect x={-72} y={-130} width={144} height={260} rx={26} fill="#262236" stroke={K} strokeWidth={10} />
    <rect x={-58} y={-112} width={116} height={224} rx={14} fill={luz ? '#BFE3FF' : '#6FA8E8'} />
    <path d="M-58,-60 L40,-112 L58,-112 L-58,-20 Z" fill="#FFFFFF" opacity={0.28} />
  </g>;
}
// personaje completo
function Muneco({ tipo, x, y, s = 1, ojos = 'open', boca = 'closed', talk = 0, t, tilt = 0, look, brazos = ['down', 'downR'], prop = [null, null], gafas, piernas = 1, corre = 0, sombraCel, cuerpoRot = 0, sombrero, sorpresa, entra }) {
  // movimiento según el análisis de Gemini (20 dic): boca cada 0,125 s, parpadeo de 2–3 cuadros, saltito en sílabas fuertes,
  // salto de 10 px y pupilas que tiemblan en la sorpresa, entrada deslizando de lado en 5 cuadros a 12 fps
  const tq = q12(t); const ropa = ROPA[tipo];
  const blink = (tq + rnd(tipo.length) * 3) % 3.6 < 0.09;
  const fr = Math.floor(t * 12); const fb = Math.floor(t * 8);
  let m = boca; if (talk && hablando(t)) m = ['open', 'o', 'small', 'open', 'closed', 'o'][Math.floor(rnd(fb + tipo.length * 7) * 6)];
  const pal = talk ? L.some((l) => l.palabras.some((p) => p.w.length > 3 && tq >= p.ini && tq < p.ini + 0.12)) : false;
  const sal = sorpresa != null && t >= sorpresa && t < sorpresa + 0.17 ? -10 / s * 1.6 : 0;
  if (sorpresa != null && t >= sorpresa && t < sorpresa + 0.45) look = [(look ? look[0] : 0) + (Math.floor(t * 24) % 2 ? 3 : -3), look ? look[1] : 0];
  const dx = entra != null ? (t < entra ? -700 : (1 - clamp(Math.floor((t - entra) * 24) / 5)) * -700) : 0;
  x = x + dx;
  const bob = (pal ? -5 : 0) + sal + (corre ? Math.abs(Math.sin(tq * 14)) * -30 : 0);
  const tl = tilt + Math.sin(tq * 1.7 + tipo.length) * 2.2 + (talk && hablando(t) ? Math.sin(fr * 1.9) * 1.6 : 0);
  const pierna = (lado) => { const a = corre ? Math.sin(tq * 14 + (lado > 0 ? Math.PI : 0)) * 32 : 0;
    return <g transform={`rotate(${a} ${lado * 80} 920)`}><path d={`M${lado * 80},920 L${lado * 80},1330`} stroke={K} strokeWidth={42} strokeLinecap="round" /><path d={`M${lado * 80},920 L${lado * 80},1330`} stroke="#2C3266" strokeWidth={22} strokeLinecap="round" />
      <ellipse cx={lado * 80 + lado * 30} cy={1340} rx={62} ry={32} fill={K} /></g>; };
  return <g transform={`translate(${x} ${y + bob * s}) scale(${s}) rotate(${cuerpoRot} 0 900)`}>
    {piernas ? <g>{pierna(-1)}{pierna(1)}</g> : null}
    {ropa.abrigo ? <g>{/* abrigo largo con botones, como la madre de la referencia */}
      <clipPath id={`cuerpo_${tipo}`}><path d={ABRIGO} /></clipPath>
      <path d={ABRIGO} fill={`url(#r_${tipo})`} />
      <g clipPath={`url(#cuerpo_${tipo})`}>
        <ellipse cx={20} cy={250} rx={300} ry={110} fill="#000" opacity={0.28} />
        <path d="M-300,560 C-310,800 -320,1000 -300,1240" fill="none" stroke="#000" strokeWidth={80} opacity={0.14} />
        <path d="M0,300 L0,1250" stroke={K} strokeWidth={8} />
        {[420, 560, 700, 840].map((y) => <circle key={y} cx={36} cy={y} r={16} fill={ropa.d} stroke={K} strokeWidth={6} />)}
        <path d="M-150,960 L-40,960 M150,960 L60,960" stroke={K} strokeWidth={8} strokeLinecap="round" />
      </g>
      <path d={ABRIGO} fill="none" stroke={K} strokeWidth={SW} strokeLinejoin="round" />
      <path d="M-120,215 L0,330 L120,215" fill="none" stroke={K} strokeWidth={9} strokeLinejoin="round" />
    </g> :
    <g>
      <clipPath id={`cuerpo_${tipo}`}><path d="M0,185 C-235,185 -290,420 -290,620 C-290,860 -205,955 0,955 C205,955 290,860 290,620 C290,420 235,185 0,185 Z" /></clipPath>
      <path d="M0,185 C-235,185 -290,420 -290,620 C-290,860 -205,955 0,955 C205,955 290,860 290,620 C290,420 235,185 0,185 Z" fill={`url(#r_${tipo})`} />
      <g clipPath={`url(#cuerpo_${tipo})`}>
        <path d="M-320,790 Q0,830 320,790 L320,1000 L-320,1000 Z" fill="#2C3266" />
        <path d="M-320,790 Q0,830 320,790" fill="none" stroke={K} strokeWidth={9} />
        <path d="M-230,870 Q0,905 230,870" fill="none" stroke="#4B54A0" strokeWidth={10} />
        <ellipse cx={20} cy={250} rx={300} ry={120} fill="#000" opacity={0.3} />
        <path d="M-290,560 C-290,760 -240,900 -120,955" fill="none" stroke="#000" strokeWidth={70} opacity={0.14} />
        {ropa.logo && <Logo tipo={ropa.logo} />}
        {ropa.tirantes && <g><path d="M-120,200 L-150,800 M120,200 L150,800" stroke="#3A2A20" strokeWidth={34} /><circle cx={-150} cy={760} r={16} fill="#E9C46A" stroke={K} strokeWidth={5} /><circle cx={150} cy={760} r={16} fill="#E9C46A" stroke={K} strokeWidth={5} /></g>}
      </g>
      <path d="M0,185 C-235,185 -290,420 -290,620 C-290,860 -205,955 0,955 C205,955 290,860 290,620 C290,420 235,185 0,185 Z" fill="none" stroke={K} strokeWidth={SW} />
    </g>}
    {/* cabeza */}
    <g transform={`rotate(${tl} 0 260)`}>
      <clipPath id="cabezaClip"><circle r={R} /></clipPath>
      <circle r={R} fill="url(#piel)" />
      {sombraCel && <circle cx={60} cy={140} r={R} fill="#9FD2FF" opacity={0.32 * sombraCel} clipPath="url(#cabezaClip)" />}
      <Pelo tipo={tipo} />
      <circle r={R} fill="none" stroke={K} strokeWidth={SW + 1} />
      <Ojos e={ojos} look={look} blink={blink && ojos !== 'closed' && ojos !== 'happy'} />
      {gafas && <g fill="none" stroke={K} strokeWidth={8}>{[-EX, EX + 8].map((xx, i) => <circle key={i} cx={xx + (look ? look[0] : 0)} cy={18} r={78} fill="#FFFFFF" fillOpacity={0.12} />)}
        <path d="M-20,10 Q4,-6 28,10" /><path d="M-176,10 L-320,-10 M184,10 L322,-10" /></g>}
      <Boca m={m} />
      {(tipo === 'beto' || tipo === 'tito') && <path fill={tipo === 'tito' ? '#ECEAF4' : '#433E48'} d="M-90,118 Q-40,90 12,112 Q64,90 114,118 Q100,150 60,140 Q30,134 12,126 Q-6,134 -36,140 Q-76,150 -90,118 Z" stroke={K} strokeWidth={8} strokeLinejoin="round" />}
      {sombrero && <g><path d="M-300,-180 Q-280,-420 0,-430 Q280,-420 300,-180 Q0,-230 -300,-180 Z" fill="#B08A5A" stroke={K} strokeWidth={SW} strokeLinejoin="round" />
        <path d="M-330,-170 Q0,-250 330,-170 Q340,-130 300,-120 Q0,-190 -300,-120 Q-340,-130 -330,-170 Z" fill="#8A6A40" stroke={K} strokeWidth={SW} strokeLinejoin="round" />
        <path d="M-200,-330 L200,-330 M-240,-260 L240,-260" stroke="#6A4E2C" strokeWidth={10} /></g>}
      {tipo === 'lucia' && <g><circle cx={-322} cy={120} r={20} fill="#F6C531" stroke={K} strokeWidth={7} /><circle cx={322} cy={120} r={20} fill="#F6C531" stroke={K} strokeWidth={7} /></g>}
      {tipo === 'rosa' && <g><circle cx={-322} cy={120} r={22} fill="#FFFFFF" stroke={K} strokeWidth={7} /><circle cx={322} cy={120} r={22} fill="#FFFFFF" stroke={K} strokeWidth={7} /></g>}
    </g>
    <Brazo lado={-1} mano={BR[brazos[0]] || brazos[0]} col={ropa.c} colD={ropa.d} t={t} prop={prop[0]} />
    <Brazo lado={1} mano={BR[brazos[1]] || brazos[1]} col={ropa.c} colD={ropa.d} t={t} prop={prop[1]} />
  </g>;
}

// ---------- fondos (dibujados con el mismo contorno, luz cálida) ----------
const sw = 7;
function Ciudad({ cielo = 'cieloNoche', t }) {
  const ed = [[-60, 520, 260], [180, 600, 180], [340, 470, 240], [560, 560, 200], [740, 440, 260], [980, 540, 220]];
  return <g>
    <rect x={-200} y={0} width={1480} height={1100} fill={`url(#${cielo})`} />
    {cielo !== 'cieloDia' && Array.from({ length: 40 }, (_, i) => <circle key={i} cx={-150 + rnd(i) * 1400} cy={40 + rnd(i + 50) * 380} r={2 + rnd(i + 9) * 3} fill="#FFFFFF" opacity={0.4 + 0.5 * Math.abs(Math.sin(q12(t) * 1.3 + i))} />)}
    {ed.map(([x, y, w], i) => <g key={i}><rect x={x} y={y} width={w} height={700} fill={i % 2 ? '#2A2150' : '#332862'} stroke={K} strokeWidth={5} />
      {Array.from({ length: 24 }, (_, j) => { const cx = x + 24 + (j % 4) * (w / 4.4), cy = y + 30 + Math.floor(j / 4) * 70; const on = rnd(i * 31 + j) > 0.35;
        return <rect key={j} x={cx} y={cy} width={26} height={34} fill={on ? (rnd(j + i) > 0.75 ? '#8EC5F0' : '#F2C14E') : '#1F1840'} />; })}</g>)}
  </g>;
}
function Ventanal({ cielo, t, x = -60, y = -40, w = 1200, h = 1020 }) {
  return <g>
    <clipPath id="vent"><rect x={x} y={y} width={w} height={h} /></clipPath>
    <g clipPath="url(#vent)"><Ciudad cielo={cielo} t={t} /></g>
    <g fill="none" stroke="#E9D9B6" strokeWidth={34}><rect x={x} y={y} width={w} height={h} /><path d={`M${x + w * 0.52},${y} L${x + w * 0.52},${y + h} M${x},${y + h * 0.3} L${x + w},${y + h * 0.3}`} /></g>
    <g fill="none" stroke={K} strokeWidth={sw}><rect x={x - 17} y={y - 17} width={w + 34} height={h + 34} /><rect x={x + 17} y={y + 17} width={w - 34} height={h - 34} /></g>
  </g>;
}
function Sofa({ col = '#E0442A', colD = '#A82A18' }) {
  return <g stroke={K} strokeWidth={sw} strokeLinejoin="round">
    <rect x={-160} y={900} width={1400} height={420} rx={50} fill={col} />
    <rect x={-160} y={900} width={1400} height={420} rx={50} fill="url(#sombraSuelo)" opacity={0.4} stroke="none" />
    {[[-140, 520], [400, 520]].map(([x, w], i) => <rect key={i} x={x} y={960} width={w} height={330} rx={40} fill={i ? '#E8513A' : '#E24A33'} />)}
    <rect x={-200} y={1290} width={1480} height={330} rx={40} fill={colD} />
    <rect x={-160} y={1260} width={1400} height={110} rx={30} fill="#E85A40" />
  </g>;
}
function Lampara({ x, y, t, s = 1 }) {
  return <g transform={`translate(${x} ${y}) scale(${s})`}>
    <circle cx={0} cy={0} r={300} fill="url(#glowC)" opacity={0.9} />
    <path d="M-110,40 L-70,-120 L70,-120 L110,40 Z" fill="#F7D58A" stroke={K} strokeWidth={sw} strokeLinejoin="round" />
    <path d="M0,40 L0,700" stroke={K} strokeWidth={16} /><path d="M0,40 L0,700" stroke="#8A6A50" strokeWidth={6} />
  </g>;
}
function Planta({ x, y, s = 1 }) {
  return <g transform={`translate(${x} ${y}) scale(${s})`} stroke={K} strokeWidth={sw} strokeLinejoin="round">
    {[-70, -30, 10, 50, 85].map((a, i) => <path key={i} d={`M0,0 Q${a * 2.4},${-200 - i * 20} ${a * 3.4},${-340 + (i % 2) * 60} Q${a * 1.2},${-180} 0,0`} fill={i % 2 ? '#2F8F5B' : '#3FAA6C'} />)}
    <path d="M-110,0 L110,0 L80,190 L-80,190 Z" fill="#C8643A" />
  </g>;
}
function MesaCentro({ y = 1640 }) {
  return <g filter="url(#dof)"><ellipse cx={540} cy={y + 120} rx={700} ry={180} fill="#C98B4E" stroke={K} strokeWidth={sw} />
    <ellipse cx={330} cy={y + 90} rx={220} ry={70} fill="#2C6FB0" stroke={K} strokeWidth={sw} />
    {[[260, 70], [340, 60], [400, 85], [300, 110], [380, 115]].map(([x, yy], i) => <ellipse key={i} cx={x} cy={y + yy} rx={48} ry={22} fill="#F0B24A" stroke={K} strokeWidth={5} />)}
    <rect x={900} y={y - 40} width={120} height={160} rx={16} fill="#F2C45A" stroke={K} strokeWidth={sw} /></g>;
}
function Sala({ t, cielo = 'cieloNoche', sofa = 1 }) {
  return <g>
    <g filter="url(#dof2)"><rect x={-200} y={-200} width={1480} height={2400} fill="#3A2458" />
    <Ventanal cielo={cielo} t={t} />
    {sofa ? <Sofa /> : null}</g>
    <g filter="url(#dof)"><Lampara x={-40} y={760} t={t} s={1.2} /><Planta x={1060} y={1500} s={1.3} /></g>
  </g>;
}
function Cocina({ t }) {
  const novela = Math.floor(q12(t) * 2) % 2;
  return <g filter="url(#dof2)" stroke={K} strokeWidth={sw} strokeLinejoin="round">
    <rect x={-200} y={-200} width={1480} height={2400} fill="#F0B04A" stroke="none" />
    <rect x={-200} y={-200} width={1480} height={2400} fill="url(#vin)" opacity={0.35} stroke="none" />
    {/* alacenas */}
    {[-150, 170, 490, 810].map((x, i) => <g key={i}><rect x={x} y={-40} width={300} height={380} rx={14} fill="#C8463A" /><rect x={x + 26} y={-14} width={248} height={328} rx={10} fill="#D8574A" /><circle cx={x + 150} cy={290} r={12} fill="#F4D28A" /></g>)}
    {/* azulejos */}
    <g>{Array.from({ length: 9 }, (_, r) => Array.from({ length: 10 }, (_, c) => <rect key={r + '_' + c} x={-150 + c * 140} y={420 + r * 110} width={140} height={110} fill={(r + c) % 2 ? '#FFF4DC' : '#F7E6BE'} strokeWidth={4} />))}</g>
    {/* ventana con luz */}
    <rect x={330} y={430} width={420} height={330} fill="url(#cieloTarde)" /><path d="M540,430 L540,760 M330,595 L750,595" stroke="#FFF4DC" strokeWidth={22} /><rect x={330} y={430} width={420} height={330} fill="none" />
    <circle cx={540} cy={600} r={340} fill="url(#glowC)" opacity={0.55} stroke="none" />
    {/* nevera */}
    <rect x={850} y={380} width={330} height={1150} rx={40} fill="#E6E2F0" /><path d="M850,760 L1180,760" /><rect x={880} y={560} width={24} height={150} rx={10} fill="#A9A6C2" />
    {/* encimera, licuadora y tele */}
    <rect x={-200} y={1240} width={1480} height={80} fill="#7A4A30" />
    <rect x={-200} y={1320} width={1480} height={700} fill="#A8583A" />
    {[-150, 170, 490].map((x, i) => <rect key={i} x={x} y={1360} width={300} height={500} rx={12} fill="#B8654A" />)}
    <g transform="translate(-20 1240)"><rect x={-90} y={-330} width={180} height={250} rx={30} fill="#BFE7F0" opacity={0.9} /><rect x={-110} y={-80} width={220} height={80} rx={16} fill="#E0442A" />
      <path d="M-60,-200 L60,-260 M-60,-140 L60,-200" stroke="#FFFFFF" strokeWidth={8} opacity={0.6} /></g>
    <g transform="translate(730 1240)"><rect x={-170} y={-250} width={300} height={250} rx={30} fill="#7A5A44" /><rect x={-145} y={-225} width={210} height={190} rx={22} fill={novela ? '#F07AA0' : '#F59AB8'} />
      <circle cx={-80} cy={-150} r={34} fill="#FFFFFF" opacity={0.7} /><circle cx={0} cy={-150} r={34} fill="#FFFFFF" opacity={0.7} />
      <path d="M-40,-90 C-70,-110 -60,-140 -40,-120 C-20,-140 -10,-110 -40,-90" fill="#D61F4A" /><circle cx={100} cy={-170} r={12} fill="#E9D9B6" /><circle cx={100} cy={-120} r={12} fill="#E9D9B6" /></g>
  </g>;
}
function Cuarto({ t, luz = 1 }) {
  return <g><g filter="url(#dof2)" stroke={K} strokeWidth={sw} strokeLinejoin="round">
    <rect x={-200} y={-200} width={1480} height={2400} fill="#1E2452" stroke="none" />
    <rect x={560} y={120} width={460} height={560} fill="url(#cieloAlba)" /><circle cx={880} cy={260} r={50} fill="#F7F1D2" /><path d="M790,120 L790,680 M560,400 L1020,400" stroke="#C9C3E6" strokeWidth={22} /><rect x={560} y={120} width={460} height={560} fill="none" />
    {[90, 260, 400].map((x, i) => <rect key={i} x={x} y={160 + i * 40} width={110} height={140} rx={8} fill={['#7A5AA6', '#5A6AB8', '#3E8A8A'][i]} />)}
    <rect x={-160} y={820} width={1400} height={260} rx={40} fill="#3A3F86" />
    <rect x={-200} y={1120} width={1480} height={900} rx={50} fill="#2E9AA0" /><path d="M-200,1250 Q540,1180 1280,1250" fill="none" stroke="#1F7176" strokeWidth={14} />
    {Array.from({ length: 8 }, (_, i) => <circle key={i} cx={-80 + i * 170} cy={1450 + (i % 2) * 120} r={26} fill="#53C0C4" stroke="none" />)}
    </g><g transform="translate(980 1060)" filter="url(#dof)"><rect x={-200} y={-80} width={360} height={260} rx={20} fill="#6B4A70" /><rect x={-150} y={-210} width={250} height={130} rx={24} fill="#2A2236" />
      <text x={-25} y={-118} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={84} fill="#FF4A4A" stroke="none">5:00</text></g>
    <circle cx={950} cy={870} r={220} fill="#FF4A4A" opacity={0.25} filter="url(#bloom)" stroke="none" />
  </g>;
}
function SalaRosa({ t, alba }) {
  return <g filter="url(#dof2)" stroke={K} strokeWidth={sw} strokeLinejoin="round">
    <rect x={-200} y={-200} width={1480} height={2400} fill="#7B4A8E" stroke="none" />
    {Array.from({ length: 12 }, (_, i) => <path key={i} d={`M${-180 + i * 120},-200 L${-180 + i * 120},1300`} stroke="#8C5AA0" strokeWidth={36} />)}
    <rect x={-200} y={1150} width={1480} height={60} fill="#5A3070" />
    <rect x={620} y={160} width={420} height={520} fill={alba ? 'url(#cieloAlba)' : 'url(#cieloDia)'} />{alba ? <circle cx={830} cy={600} r={90} fill="#FFD27A" stroke="none" /> : null}
    <path d="M830,160 L830,680 M620,420 L1040,420" stroke="#F3E3C4" strokeWidth={22} /><rect x={620} y={160} width={420} height={520} fill="none" />
    <path d="M580,120 Q600,420 560,760 L640,760 Q660,420 640,120 Z" fill="#E08A4A" /><path d="M1080,120 Q1060,420 1100,760 L1020,760 Q1000,420 1020,120 Z" fill="#E08A4A" />
    {[[60, 200, '#F2C45A'], [260, 320, '#EAA0B8'], [80, 460, '#8FD0C8']].map(([x, y, c], i) => <g key={i}><rect x={x} y={y} width={150} height={120} rx={6} fill="#D9A55A" /><rect x={x + 18} y={y + 18} width={114} height={84} fill={c} /><circle cx={x + 75} cy={y + 55} r={20} fill="#FFFFFF" opacity={0.6} /></g>)}
    <circle cx={830} cy={420} r={420} fill="url(#glowC)" opacity={0.45} stroke="none" />
  </g>;
}
function Comedor({ t }) {
  return <g filter="url(#dof2)" stroke={K} strokeWidth={sw} strokeLinejoin="round">
    <rect x={-200} y={-200} width={1480} height={2400} fill="#B9604A" stroke="none" />
    {Array.from({ length: 14 }, (_, i) => <path key={i} d={`M${-180 + i * 100},-200 L${-180 + i * 100},1300`} stroke="#C8705A" strokeWidth={30} />)}
    <rect x={380} y={200} width={330} height={260} rx={8} fill="#D9A55A" /><rect x={402} y={222} width={286} height={216} fill="#7FB3D9" /><path d="M402,380 L500,300 L580,360 L640,320 L688,380 L688,438 L402,438 Z" fill="#4E9A5A" />
    <path d="M540,-200 L540,140" stroke={K} strokeWidth={10} />
    <circle cx={540} cy={240} r={420} fill="url(#glowC)" opacity={0.75} stroke="none" />
    <path d="M400,180 Q540,60 680,180 Z" fill="#F7D58A" />
    <rect x={-200} y={1180} width={1480} height={900} fill="#8A5A3C" />
    <path d="M-200,1180 L1280,1180 L1280,1300 Q1100,1360 900,1300 Q700,1360 540,1300 Q380,1360 180,1300 Q0,1360 -200,1300 Z" fill="#F4EBDD" />
    {Array.from({ length: 8 }, (_, i) => <path key={i} d={`M${-150 + i * 190},1180 L${-150 + i * 190},1310`} stroke="#E5533D" strokeWidth={10} />)}
  </g>;
}
function Calle({ t, dx = 0 }) {
  const casas = [[-260, '#E86A8A'], [80, '#F2C14E'], [400, '#3FB3A8'], [720, '#E0703A'], [1040, '#8A6AC8'], [1360, '#E86A8A']];
  return <g filter="url(#dof2)" stroke={K} strokeWidth={sw} strokeLinejoin="round">
    <rect x={-400} y={-200} width={2000} height={1200} fill="url(#cieloDia)" stroke="none" />
    {[[100, 160], [620, 260], [900, 120]].map(([x, y], i) => <g key={i} fill="#FFFFFF"><circle cx={x} cy={y} r={60} /><circle cx={x + 70} cy={y - 20} r={70} /><circle cx={x + 140} cy={y + 5} r={55} /></g>)}
    <g transform={`translate(${dx} 0)`}>{casas.map(([x, c], i) => <g key={i}>
      <rect x={x} y={360} width={320} height={900} fill={c} />
      <path d={`M${x - 20},360 L${x + 340},360 L${x + 320},300 L${x},300 Z`} fill="#8A4A3A" />
      {[0, 1].map((r) => [0, 1].map((cc) => <g key={r + '' + cc}><rect x={x + 40 + cc * 150} y={430 + r * 280} width={90} height={150} rx={40} fill="#5A9AD0" /><path d={`M${x + 85 + cc * 150},430 L${x + 85 + cc * 150},${580 + r * 280}`} stroke="#FFFFFF" strokeWidth={8} opacity={0.5} />
        <rect x={x + 25 + cc * 150} y={575 + r * 280} width={120} height={18} fill="#2A2236" /></g>))}
      <rect x={x + 110} y={1060} width={100} height={200} rx={50} fill="#6B4430" /></g>)}</g>
    <rect x={-400} y={1260} width={2000} height={120} fill="#C9C3D6" />
    <rect x={-400} y={1380} width={2000} height={800} fill="#5A5470" />
    {Array.from({ length: 8 }, (_, i) => <rect key={i} x={-300 + i * 300 + dx * 1.3} y={1620} width={160} height={26} rx={10} fill="#F2E6B8" stroke="none" />)}
  </g>;
}
function Clase({ t }) {
  return <g stroke={K} strokeWidth={sw} strokeLinejoin="round">
    <SalaRosa t={t} />
    <rect x={-20} y={120} width={600} height={440} rx={14} fill="#F7F7F2" /><rect x={-20} y={120} width={600} height={440} rx={14} fill="none" stroke="#C9A06A" strokeWidth={22} />
    <text x={280} y={250} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={78} fill="#2C3266" stroke="none">AUDIOS 101</text>
    <text x={280} y={340} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={40} fill="#E5533D" stroke="none">1. MANTÉN APRETADO</text>
    <text x={280} y={400} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={40} fill="#E5533D" stroke="none">2. HABLA</text>
    <text x={280} y={460} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={40} fill="#E5533D" stroke="none">3. NO SUELTES NUNCA</text>
    <g transform="translate(500 500)"><rect x={-26} y={-60} width={52} height={90} rx={26} fill="#E5533D" /><path d="M-44,0 Q0,70 44,0" fill="none" strokeWidth={8} /></g>
  </g>;
}

// ---------- pantalla del celular (chat genérico) ----------
const HDR = '#26685E', CHAT = '#EAE2D6', BUR = '#FFFFFF', BURY = '#D8F5C6';
function Onda({ x, y, w, t0, t, n = 26, col = '#4A6A64' }) {
  return <g>{Array.from({ length: n }, (_, i) => { const h = 10 + rnd(i * 3.3 + w) * 40; return <rect key={i} x={x + i * (w / n)} y={y - h / 2} width={w / n * 0.55} height={h} rx={3} fill={col} />; })}</g>;
}
function Audio({ x, y, w = 560, dur, t, t0, mio, avatar = 'rosa', resalta = 0, etiqueta }) {
  const k = sp(t, t0, { damping: 11, stiffness: 260 }); if (t < t0) return null;
  return <g transform={`translate(${x} ${y}) scale(${0.6 + 0.4 * k})`} opacity={clamp(k * 2)}>
    <rect x={0} y={-62} width={w} height={124} rx={30} fill={mio ? BURY : BUR} stroke={K} strokeWidth={6} />
    {resalta ? <rect x={-10} y={-72} width={w + 20} height={144} rx={36} fill="none" stroke={AM} strokeWidth={12} /> : null}
    <circle cx={60} cy={0} r={40} fill="#CFE6E0" stroke={K} strokeWidth={5} /><path d="M48,-20 L78,0 L48,20 Z" fill={HDR} />
    <Onda x={120} y={-6} w={w - 260} t={t} t0={t0} />
    <text x={120} y={46} fontFamily="Montserrat" fontWeight={800} fontSize={28} fill="#5A6A6A">{dur}</text>
    {etiqueta && <text x={w - 190} y={46} fontFamily="Montserrat" fontWeight={800} fontSize={26} fill="#E5533D">{etiqueta}</text>}
    <g transform={`translate(${w - 64} 0) scale(0.13)`}><circle r={R} fill="url(#piel)" stroke={K} strokeWidth={40} /><Pelo tipo={avatar} /><circle r={R} fill="none" stroke={K} strokeWidth={40} /><Ojos e="open" /></g>
  </g>;
}
function Pildora({ y, txt, t, t0, col = '#FFF6D8' }) {
  const k = sp(t, t0, { damping: 10, stiffness: 240 }); if (t < t0) return null;
  const w = txt.length * 21 + 60;
  return <g transform={`translate(540 ${y}) scale(${k})`}><rect x={-w / 2} y={-34} width={w} height={68} rx={34} fill={col} stroke={K} strokeWidth={6} />
    <text y={12} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={34} fill="#3A3A3A">{txt}</text></g>;
}
function Celular({ t, children, titulo, sub, avatar = 'rosa', fondo }) {
  return <g>
    {fondo}
    <g filter="url(#sombra)">
      <rect x={95} y={150} width={890} height={1680} rx={96} fill="#22202E" stroke={K} strokeWidth={14} />
      <clipPath id="pant"><rect x={125} y={180} width={830} height={1620} rx={70} /></clipPath>
      <g clipPath="url(#pant)">
        <rect x={125} y={180} width={830} height={1620} fill={CHAT} />
        {Array.from({ length: 30 }, (_, i) => <circle key={i} cx={140 + rnd(i) * 800} cy={360 + rnd(i + 7) * 1400} r={10 + rnd(i + 3) * 14} fill="#DCD2C2" />)}
        {children}
        <rect x={125} y={180} width={830} height={190} fill={HDR} />
        <path d="M170,300 L150,280 L170,260" fill="none" stroke="#FFFFFF" strokeWidth={8} strokeLinecap="round" />
        <g transform="translate(250 280) scale(0.2)"><circle r={R} fill="url(#piel)" stroke={K} strokeWidth={30} /><Pelo tipo={avatar} /><circle r={R} fill="none" stroke={K} strokeWidth={30} /><Ojos e="open" /></g>
        <text x={330} y={276} fontFamily="Montserrat" fontWeight={900} fontSize={42} fill="#FFFFFF">{titulo}</text>
        <text x={330} y={324} fontFamily="Montserrat" fontWeight={800} fontSize={28} fill="#CFE6E0">{sub}</text>
        <path d="M150,180 L930,180" stroke="none" />
      </g>
      <rect x={440} y={196} width={200} height={34} rx={17} fill="#22202E" />
      <path d="M200,230 L360,540" stroke="#FFFFFF" strokeWidth={40} opacity={0.06} />
    </g>
    {/* mano: bolitas oscuras sujetando */}
    <circle cx={92} cy={1280} r={70} fill={K} /><circle cx={985} cy={1180} r={66} fill={K} /><circle cx={990} cy={1330} r={60} fill={K} />
  </g>;
}

// ---------- calendario "DÍA N" ----------
const DIAS = []; L.forEach((l, i) => { if (!DIAS.length || DIAS[DIAS.length - 1][1] !== l.dia) DIAS.push([i ? A(i) - 0.15 : 0.0, l.dia]); });
function Calendario({ t, fin }) {
  let cur = null, t0 = 0; for (const [tt, d] of DIAS) if (t >= tt) { cur = d; t0 = tt; }
  if (cur == null || t > fin) return null;
  const k = sp(t, t0, { damping: 7, stiffness: 230 }); const sc = 0.5 + 0.5 * k;
  return <g transform={`translate(785 352) rotate(${4 + (1 - clamp(k)) * 10}) scale(${sc})`} filter="url(#sombra)">
    <rect x={-165} y={-105} width={330} height={210} rx={22} fill="#FBF3E6" stroke={K} strokeWidth={7} />
    <path d="M-165,-60 L-165,-83 Q-165,-105 -143,-105 L143,-105 Q165,-105 165,-83 L165,-60 Z" fill="#E5533D" stroke={K} strokeWidth={7} strokeLinejoin="round" />
    {[-82, 82].map((x) => <rect key={x} x={x - 9} y={-130} width={18} height={50} rx={9} fill="#FFFFFF" stroke={K} strokeWidth={5} />)}
    <text y={50} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={88} fill="#2A1E2E">DÍA {cur}</text>
  </g>;
}

// ---------- subtítulos: 1–3 palabras, blancos, palabra clave amarilla, pop elástico ----------
const BLOQ = []; L.forEach((l, li) => { let cur = []; const push = () => { if (cur.length) BLOQ.push({ li, w: cur }); cur = []; };
  l.palabras.forEach((p) => { const len = cur.reduce((s, q) => s + q.w.length + 1, 0); if (cur.length >= 3 || len + p.w.length > 15) push(); cur.push(p); if (/[.,;:?!…]$/.test(p.w)) push(); }); push(); });
const SY = 1430;
function Subs({ t }) {
  let b = null; for (let i = 0; i < BLOQ.length; i++) { const nx = BLOQ[i + 1]; const fin = nx && nx.li === BLOQ[i].li ? nx.w[0].ini : L[BLOQ[i].li].fin + 0.15; if (t >= BLOQ[i].w[0].ini - 0.04 && t < fin) b = BLOQ[i]; }
  if (!b) return null;
  const words = b.w.map((p) => p.w.replace(/[.,;:…]+$/, '')); const tot = words.join(' ').length; const fs = tot > 12 ? 88 : 100;
  const lines = [[]]; let acc = 0; words.forEach((w, i) => { if (acc + w.length > 15 && lines[lines.length - 1].length) { lines.push([]); acc = 0; } lines[lines.length - 1].push(i); acc += w.length + 1; });
  const k0 = sp(t, b.w[0].ini - 0.05, { damping: 9, stiffness: 320 });
  return <g filter="url(#sombraTxt)" transform={`translate(540 ${SY}) scale(${0.55 + 0.45 * k0}) translate(-540 ${-SY})`}>{lines.map((ln, li) => { const y = SY + 34 + li * (fs + 8) - (lines.length - 1) * (fs + 8) / 2;
    return <text key={li} x={540} y={y} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={fs} stroke="#000" strokeWidth={14} paintOrder="stroke" strokeLinejoin="round">
      {ln.map((i, n) => <tspan key={i} fill={b.w[i].kw ? AM : '#FFFFFF'}>{(n ? ' ' : '') + words[i]}</tspan>)}</text>; })}</g>;
}

// ---------- planos (como la referencia: cortes, zooms de 0,2 s al celular, whip, fundidos) ----------
// ---------- mensajes de texto en el chat (cadenas) ----------
function Msg({ x, y, w = 640, lines, t, t0, mio, fs = 34, col, borde, autor, colAutor = '#C0397A' }) {
  const k = sp(t, t0, { damping: 11, stiffness: 260 }); if (t < t0) return null;
  const h = lines.length * (fs + 12) + 50 + (autor ? 44 : 0);
  return <g transform={`translate(${x} ${y}) scale(${0.6 + 0.4 * k})`} opacity={clamp(k * 2)}>
    <rect x={0} y={0} width={w} height={h} rx={30} fill={col || (mio ? BURY : BUR)} stroke={K} strokeWidth={6} />
    {borde && <rect x={-10} y={-10} width={w + 20} height={h + 20} rx={36} fill="none" stroke={borde} strokeWidth={12} />}
    {autor && <text x={32} y={52} fontFamily="Montserrat" fontWeight={900} fontSize={30} fill={colAutor}>{autor}</text>}
    {lines.map((ln, i) => <text key={i} x={32} y={(autor ? 44 : 0) + 58 + i * (fs + 12)} fontFamily="Montserrat" fontWeight={800} fontSize={fs} fill="#2A2A2A">{ln}</text>)}
    <text x={w - 24} y={h - 16} textAnchor="end" fontFamily="Montserrat" fontWeight={800} fontSize={22} fill="#7A8A8A">{mio ? '✓✓' : ''}</text>
  </g>;
}
function Reenviado({ x, y, t, t0, n }) {
  const k = sp(t, t0, { damping: 6, stiffness: 300 }); if (t < t0) return null;
  return <g transform={`translate(${x} ${y}) scale(${k}) rotate(-6)`} filter="url(#sombra)">
    <rect x={-250} y={-70} width={500} height={140} rx={40} fill="#E5533D" stroke={K} strokeWidth={9} />
    <path d="M-200,10 L-140,-30 L-140,-8 Q-100,-10 -80,30 Q-110,8 -140,10 L-140,34 Z" fill="#FFF" stroke={K} strokeWidth={5} strokeLinejoin="round" />
    <text x={40} y={26} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={68} fill="#FFF">×{n}</text></g>;
}
function Nevera({ t, t0 }) {
  const u = tw(t, t0, t0 + 0.35, 0, 1, EOUT); const fr = Math.floor(t * 12);
  const items = [['#E5533D', 120, 60], ['#F6C531', 90, 80], ['#2F7BE0', 140, 50], ['#2E9E62', 80, 90], ['#FFFFFF', 110, 70], ['#E3862B', 130, 60]];
  return <g transform="translate(560 420)">
    <rect x={0} y={0} width={470} height={1120} rx={40} fill="#E6E2F0" stroke={K} strokeWidth={sw} />
    <rect x={20} y={20} width={430} height={1080} rx={26} fill="#FFF8E8" stroke={K} strokeWidth={5} />
    {[0, 1, 2, 3].map((r) => <g key={r}><path d={`M20,${260 + r * 230} L450,${260 + r * 230}`} stroke={K} strokeWidth={6} />
      {items.map(([c, w, h], i) => { const xx = 30 + ((i * 77 + r * 51) % 320); const hh = h + r * 10; return <rect key={i} x={xx} y={260 + r * 230 - hh - 4 - (i % 2) * 30} width={w * 0.8} height={hh} rx={12} fill={c} stroke={K} strokeWidth={5} transform={`rotate(${(rnd(i + r * 9) - 0.5) * 14} ${xx} ${260 + r * 230})`} />; })}</g>)}
    {/* puerta abierta */}
    <g transform={`translate(0 0) scale(${mix(1, -0.35, u)} 1)`}><rect x={0} y={0} width={470} height={1120} rx={40} fill="#D8D4E8" stroke={K} strokeWidth={sw} /><rect x={40} y={420} width={26} height={200} rx={12} fill="#A9A6C2" /></g>
    {u > 0.9 && [0, 1, 2].map((i) => <rect key={i} x={120 + i * 110} y={1090 + (fr % 2) * 8} width={90} height={70} rx={10} fill={items[i][0]} stroke={K} strokeWidth={5} transform={`rotate(${(i - 1) * 18} ${160 + i * 110} 1120)`} />)}
  </g>;
}

// ---------- cocina con la paleta de la referencia: pared beige, alacenas verdes, azulejo claro, nevera blanca con imanes ----------
function CocinaRef({ t }) {
  return <g stroke={K} strokeWidth={sw} strokeLinejoin="round">
    <rect x={-200} y={-200} width={1480} height={2400} fill="#F1DDB2" stroke="none" />
    {[-150, 200].map((x, i) => <g key={i}><rect x={x} y={-60} width={330} height={420} rx={10} fill="#2F8F7A" /><rect x={x + 22} y={-40} width={286} height={380} rx={8} fill="#38A08A" /><rect x={x + 150} y={250} width={30} height={70} rx={10} fill="#E9E4D8" /></g>)}
    <rect x={-150} y={380} width={720} height={60} fill="#C9C3B6" />
    <g>{Array.from({ length: 6 }, (_, r) => Array.from({ length: 6 }, (_, c) => <rect key={r + '_' + c} x={-150 + c * 120} y={440 + r * 110} width={120} height={110} fill={(r * 7 + c * 3) % 9 === 0 ? '#9CC6E0' : '#F6F2E8'} strokeWidth={4} />))}</g>
    <rect x={-200} y={1100} width={850} height={70} fill="#E9E4D8" />
    <rect x={-200} y={1170} width={850} height={900} fill="#2F8F7A" />
    {[-160, 160].map((x, i) => <g key={i}><rect x={x} y={1210} width={280} height={520} rx={10} fill="#38A08A" /><rect x={x + 110} y={1250} width={60} height={20} rx={8} fill="#E9E4D8" /></g>)}
    <g transform="translate(60 1100)"><rect x={-70} y={-150} width={140} height={150} rx={16} fill="#C0392B" /><rect x={-90} y={-170} width={180} height={30} rx={12} fill="#9A2A20" /></g>
    <g transform="translate(330 1100)"><rect x={-40} y={-110} width={80} height={110} rx={14} fill="#C0392B" /><rect x={50} y={-110} width={80} height={110} rx={14} fill="#2E9E62" /></g>
    {/* nevera con imanes propios */}
    <rect x={650} y={180} width={600} height={1600} rx={36} fill="#EDEDF4" />
    <path d="M650,820 L1250,820" /><rect x={690} y={400} width={26} height={300} rx={12} fill="#BDBCCD" /><rect x={690} y={900} width={26} height={360} rx={12} fill="#BDBCCD" />
    <path d="M860,330 C830,300 800,340 860,380 C920,340 890,300 860,330 Z" fill="#E5533D" />
    <rect x={960} y={300} width={120} height={150} fill="#F6C531" /><path d="M985,340 L1055,340 M985,370 L1055,370 M985,400 L1040,400" strokeWidth={6} />
    <circle cx={1150} cy={560} r={34} fill="#2F7BE0" /><rect x={820} y={520} width={160} height={110} fill="#FFFFFF" /><path d="M840,600 L880,560 L910,590 L940,550 L960,600" fill="none" strokeWidth={5} />
    <rect x={-200} y={1760} width={1480} height={400} fill="#D9CFC0" />
    {Array.from({ length: 8 }, (_, i) => <path key={i} d={`M${-200 + i * 200},1760 L${-260 + i * 200},2100`} strokeWidth={4} />)}
  </g>;
}
// pantalla de videollamada: el video llena la pantalla, mini cuadro propio, botón rojo
function VideoLlamada({ t, titulo, sub, avatar, children, fondo, propio = 1 }) {
  return <Celular t={t} titulo={titulo} sub={sub} avatar={avatar} fondo={fondo}>
    <rect x={125} y={180} width={830} height={1620} fill="#2A2238" />
    {children}
    {propio ? <g><rect x={700} y={1470} width={210} height={290} rx={26} fill="#3A2458" stroke="#FFFFFF" strokeWidth={8} />
      <g transform="translate(805 1625) scale(0.25)"><circle r={R} fill="url(#piel)" stroke={K} strokeWidth={30} /><Pelo tipo="mateo" /><circle r={R} fill="none" stroke={K} strokeWidth={30} /><Ojos e="half" /><Boca m="flat" /></g></g> : null}
    <g transform="translate(540 1700)"><circle r={62} fill="#E5333D" stroke={K} strokeWidth={6} /><path d="M-34,6 Q0,-24 34,6 L24,20 L10,10 L-10,10 L-24,20 Z" fill="#FFFFFF" /></g>
  </Celular>;
}
function Ventilador({ x, y, t, s = 1 }) {
  const a = (q12(t) * 900) % 360;
  return <g transform={`translate(${x} ${y}) scale(${s})`} stroke={K} strokeWidth={8} strokeLinejoin="round">
    <g transform={`rotate(${a})`}>{[0, 90, 180, 270].map((r) => <path key={r} transform={`rotate(${r})`} d="M0,0 C60,-30 230,-40 260,0 C230,40 60,30 0,0 Z" fill="#E9D9B6" />)}</g>
    <circle r={46} fill="#8A6A50" /><path d="M0,-46 L0,-300" strokeWidth={16} /></g>;
}
function Gato({ x = 0, y = 0, s = 1 }) {
  return <g transform={`translate(${x} ${y}) scale(${s})`} stroke={K} strokeWidth={12} strokeLinejoin="round">
    <path d="M-300,-170 L-250,-420 L-110,-300 Z" fill="#F59AB8" /><path d="M300,-170 L250,-420 L110,-300 Z" fill="#F59AB8" />
    <path d="M-250,-360 L-220,-250 M250,-360 L220,-250" stroke="#FFFFFF" strokeWidth={14} />
    <path d="M-60,120 L-260,90 M-60,140 L-260,160 M80,120 L280,90 M80,140 L280,160" strokeWidth={8} />
    <path d="M-10,96 L34,96 L12,126 Z" fill="#E5533D" /></g>;
}
function Cabeza({ tipo, x, y, s, ojos = 'open', boca = 'closed', gafas, gato, t }) {
  const fr = Math.floor(t * 12); const b = boca === 'talk' ? ['open', 'o', 'small', 'closed'][Math.floor(rnd(fr + x) * 4)] : boca;
  return <g transform={`translate(${x} ${y}) scale(${s})`}><circle r={R} fill="url(#piel)" /><Pelo tipo={tipo} /><circle r={R} fill="none" stroke={K} strokeWidth={SW + 4} /><Ojos e={ojos} />
    {gafas && <g fill="none" stroke={K} strokeWidth={12}>{[-EX, EX + 8].map((xx, i) => <circle key={i} cx={xx} cy={18} r={78} />)}<path d="M-20,10 Q4,-6 28,10" /></g>}<Boca m={b} />{gato && <Gato />}</g>;
}

// ---------- auto por dentro: parabrisas con la calle que avanza, tablero, volante y GPS en el soporte ----------
function Calle3D({ t, vel = 1, cartel }) {
  const off = (q12(t) * 420 * vel) % 420; const dash = (q12(t) * 900 * vel) % 180;
  return <g>
    <rect x={-200} y={-200} width={1480} height={1300} fill="url(#cieloDia)" />
    {[0, 1, 2].map((i) => <ellipse key={i} cx={((i * 520 - off * 0.3) % 1600) - 100} cy={260 + i * 60} rx={130} ry={40} fill="#FFFFFF" opacity={0.85} />)}
    {Array.from({ length: 7 }, (_, i) => { const x = -300 + i * 420 - off; const h = 220 + rnd(i * 3) * 160; return <g key={i} stroke={K} strokeWidth={6}><rect x={x} y={700 - h} width={300} height={h} fill={['#E9C48A', '#C9D6E8', '#E8A88A', '#B8D8B0'][i % 4]} />
      {Array.from({ length: 6 }, (_, j) => <rect key={j} x={x + 30 + (j % 3) * 90} y={700 - h + 30 + Math.floor(j / 3) * 80} width={50} height={50} fill="#FFFFFF" strokeWidth={4} />)}</g>; })}
    <path d="M-200,700 L1280,700 L1280,1300 L-200,1300 Z" fill="#7BC067" />
    <path d="M480,700 L600,700 L1250,1300 L-170,1300 Z" fill="#5A5A66" stroke={K} strokeWidth={6} />
    {[0, 1, 2, 3].map((i) => { const y = 720 + ((i * 180 + dash) % 720) * 0.8; const w = 6 + (y - 700) * 0.06; return <rect key={i} x={540 - w / 2} y={y} width={w} height={20 + (y - 700) * 0.12} fill="#FFFFFF" />; })}
    {cartel}
  </g>;
}
function Auto({ t, vel, cartel, children, gps = 'mapa', gpsTxt }) {
  return <g>
    <clipPath id="parabrisas"><path d="M-40,180 Q540,90 1120,180 L1180,1080 L-100,1080 Z" /></clipPath>
    <rect x={-200} y={-200} width={1480} height={2400} fill="#3A3448" />
    <g clipPath="url(#parabrisas)"><Calle3D t={t} vel={vel} cartel={cartel} /></g>
    <path d="M-40,180 Q540,90 1120,180 L1180,1080 L-100,1080 Z" fill="none" stroke={K} strokeWidth={16} />
    <path d="M-40,180 L-200,1100 L-200,-200 Z M1120,180 L1280,1100 L1280,-200 Z" fill="#2A2436" stroke={K} strokeWidth={10} />
    <rect x={430} y={150} width={220} height={70} rx={20} fill="#2A2436" stroke={K} strokeWidth={8} />
    {children}
    <path d="M-200,1250 Q540,1150 1280,1250 L1280,2200 L-200,2200 Z" fill="#2A2436" stroke={K} strokeWidth={12} />
    <path d="M-200,1320 Q540,1230 1280,1320" fill="none" stroke="#4A4258" strokeWidth={18} />
    <g transform="translate(860 1170) rotate(6)" filter="url(#sombra)"><rect x={-40} y={60} width={80} height={120} fill="#1E1A28" stroke={K} strokeWidth={6} />
      <rect x={-150} y={-120} width={300} height={200} rx={24} fill="#22202E" stroke={K} strokeWidth={10} />
      <rect x={-130} y={-102} width={260} height={164} rx={12} fill={gps === 'amor' ? '#FFD6E2' : '#E8F0E0'} />
      {gps === 'mapa' && <g><path d="M-130,-40 L130,-40 M-40,-102 L-40,62 M60,-102 L60,62" stroke="#FFFFFF" strokeWidth={14} /><path d="M-40,62 L-40,-40 L60,-40 L60,-102" fill="none" stroke="#2F7BE0" strokeWidth={10} /><path d="M-40,40 L-56,62 L-24,62 Z" fill="#E5533D" /></g>}
      {gps === 'amor' && <text y={0} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={70}>💐</text>}
      {gpsTxt && <g><rect x={-130} y={20} width={260} height={42} fill="#26685E" /><text y={50} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={26} fill="#FFFFFF">{gpsTxt}</text></g>}</g>
  </g>;
}
function Volante({ x = 430, y = 1300 }) {
  return <g stroke={K} strokeWidth={10}><circle cx={x} cy={y} r={230} fill="none" stroke={K} strokeWidth={66} /><circle cx={x} cy={y} r={230} fill="none" stroke="#3E3A4A" strokeWidth={44} />
    <path d={`M${x - 220},${y + 10} L${x + 220},${y + 10} M${x},${y + 10} L${x},${y + 220}`} stroke="#3E3A4A" strokeWidth={40} /><circle cx={x} cy={y + 10} r={70} fill="#4A4258" /></g>;
}
const MANOS_VOL = [[-204, 396], [204, 396]];
function Cartel({ txt, sub, t, t0 }) {
  if (t < t0) return null; const k = sp(t, t0, { damping: 9, stiffness: 200 });
  return <g transform={`translate(760 ${mix(900, 580, clamp(k))}) scale(${0.6 + 0.4 * k})`}><rect x={-14} y={60} width={28} height={300} fill="#8A8A96" stroke={K} strokeWidth={6} />
    <rect x={-240} y={-90} width={480} height={170} rx={16} fill="#2E8A4A" stroke={K} strokeWidth={8} /><rect x={-226} y={-76} width={452} height={142} rx={10} fill="none" stroke="#FFFFFF" strokeWidth={5} />
    <text y={-10} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={46} fill="#FFFFFF">{txt}</text><text y={46} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={34} fill="#FFFFFF">{sub}</text></g>;
}
function Rotonda({ t, t0, vueltas = 3, dur = 2.4 }) {
  const u = clamp((q12(t) - t0) / dur); const a = -Math.PI / 2 + u * vueltas * Math.PI * 2; const n = Math.min(vueltas, Math.floor(u * vueltas + 0.02) + (u > 0 ? 1 : 0));
  const cx = 540, cy = 900, r = 360; const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r; const rot = a * 180 / Math.PI + 90;
  return <g stroke={K} strokeWidth={8} strokeLinejoin="round">
    <rect x={-200} y={-200} width={1480} height={2400} fill="#86C46E" stroke="none" />
    {[[-200, 840, 1480, 120], [480, -200, 120, 2400]].map(([x0, y0, w, h], i) => <rect key={i} x={x0} y={y0} width={w} height={h} fill="#6A6A76" />)}
    <circle cx={cx} cy={cy} r={r + 80} fill="#6A6A76" /><circle cx={cx} cy={cy} r={r - 80} fill="#5FB04A" />
    <circle cx={cx} cy={cy} r={r} fill="none" stroke="#FFFFFF" strokeWidth={8} strokeDasharray="40 30" />
    {[[-160, 120], [120, -60], [40, 150]].map(([dx, dy], i) => <circle key={i} cx={cx + dx} cy={cy + dy} r={60} fill="#3F9A3A" />)}
    <g transform={`translate(${x} ${y}) rotate(${rot})`}><rect x={-60} y={-95} width={120} height={190} rx={36} fill="#E5533D" /><rect x={-44} y={-50} width={88} height={70} rx={14} fill="#BFE7F0" />
      {u > 0 && u < 1 && [0, 1, 2].map((i) => <path key={i} d={`M${-40 + i * 40},110 L${-40 + i * 40},${170 + i * 10}`} stroke="#FFFFFF" strokeWidth={10} strokeLinecap="round" opacity={0.7} />)}</g>
    <g transform="translate(540 1620)" filter="url(#sombra)"><rect x={-130} y={-70} width={260} height={140} rx={30} fill="#FFFFFF" /><text y={30} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={90} fill="#E5533D" stroke="none">×{Math.max(1, n)}</text></g>
  </g>;
}
function Mapa({ t, t0, dur }) {
  const u = clamp((t - t0) / dur);
  const rutas = ['M120,300 L420,300 L420,620 L780,620', 'M200,900 L200,600 L560,600 L560,380 L900,380', 'M140,1180 L520,1180 L520,860 L880,860 L880,1100', 'M300,200 L300,1250', 'M680,180 L680,1260'];
  return <g stroke={K} strokeWidth={8}>
    <rect x={-200} y={-200} width={1480} height={2400} fill="#F1DDB2" stroke="none" />
    <rect x={60} y={130} width={960} height={1220} rx={20} fill="#FBF3E2" />
    {Array.from({ length: 9 }, (_, i) => <path key={'h' + i} d={`M60,${200 + i * 130} L1020,${200 + i * 130}`} stroke="#E2D2B4" strokeWidth={22} />)}
    {Array.from({ length: 7 }, (_, i) => <path key={'v' + i} d={`M${120 + i * 140},130 L${120 + i * 140},1350`} stroke="#E2D2B4" strokeWidth={22} />)}
    {rutas.map((d, i) => { const k = clamp(u * rutas.length - i); return <path key={i} d={d} fill="none" stroke={['#E5533D', '#2F7BE0', '#2E9E62', '#C0397A', '#E3862B'][i]} strokeWidth={16} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - k} />; })}
    {[[420, 300, '🥖'], [900, 380, '💊'], [880, 1100, '⛪']].map(([x, y, e], i) => <text key={i} x={x} y={y + 20} textAnchor="middle" fontSize={60} stroke="none">{e}</text>)}
  </g>;
}

// ---------- planos ----------
const SH = [
  { li: 0, esc: 'sofa1', tr: 'none' },
  { li: 1, esc: 'celMapa', tr: 'punch' },
  { li: 2, esc: 'autoCiudad', tr: 'corte' },
  { li: 3, esc: 'autoDerecha', tr: 'whip' },
  { li: 4, esc: 'rotonda', tr: 'corte' },
  { li: 5, esc: 'autoDiscute', tr: 'fundido' },
  { li: 6, esc: 'autoGrita', tr: 'corte' },
  { li: 7, esc: 'celMargarita', tr: 'punch' },
  { li: 8, esc: 'autoBuenos', tr: 'corte' },
  { li: 9, esc: 'abuela', tr: 'corte' },
  { li: 10, esc: 'mesa', tr: 'fundido' },
  { li: 11, esc: 'perdido', tr: 'whip' },
  { li: 12, esc: 'sofa30', tr: 'corte' },
  { li: 13, esc: 'mapa', tr: 'corte' },
  { li: 14, esc: 'abueloTel', tr: 'whip' },
  { li: 15, esc: 'cierre', tr: 'corte' },
];
SH.forEach((s, i) => { s.t0 = i === 0 ? 0 : (s.fr ? A(s.li, s.fr) : L[s.li].ini - 0.12); });
SH.forEach((s, i) => { s.t1 = i + 1 < SH.length ? SH[i + 1].t0 : D.dur + 1; });
const PUNTO_CEL = { sofa1: [610, 1010], sofa30: [610, 1010], autoGrita: [860, 1150] };

function Escena({ esc, t, lt, s }) {
  const tl = t - s.t0; const dur = s.t1 - s.t0;
  const MAT = (o) => <Muneco tipo="mateo" t={t} talk={0} {...o} />;
  const fondoCel = (F) => <g filter="url(#dofFondo)">{F}</g>;
  const TITO = (o) => <Muneco tipo="tito" t={t} gafas {...o} />;
  const conducir = (o, autoProps = {}) => <Auto t={t} {...autoProps}>{TITO({ x: 430, y: 820, s: 0.8, piernas: 0, brazos: MANOS_VOL, ...o })}<Volante /></Auto>;
  switch (esc) {
    case 'sofa1': case 'sofa30': {
      const ojos = esc === 'sofa1' ? (t < A(0, 0.5) ? 'wide' : 'half') : 'open';
      return <g><Sala t={t} cielo={esc === 'sofa30' ? 'cieloTarde' : 'cieloNoche'} />{MAT({ x: 545, y: 660, ojos, boca: esc === 'sofa1' ? 'o' : 'smile', brazos: ['pecho', 'cel'], prop: [null, 'cel'], sombraCel: 0.6, look: [12, 6], sorpresa: esc === 'sofa1' ? 0.05 : null })}<MesaCentro /></g>;
    }
    case 'celMapa': {
      const tP = WS(1, 'panadería', 0.4), tD = WS(1, 'dos', 0.4);
      return <Celular t={t} titulo="GPS" sub="ruta más corta" avatar="tito" fondo={fondoCel(<Sala t={t} />)}>
        <rect x={125} y={370} width={830} height={1430} fill="#E8F0E0" />
        {Array.from({ length: 6 }, (_, i) => <path key={'h' + i} d={`M125,${520 + i * 220} L955,${520 + i * 220}`} stroke="#FFFFFF" strokeWidth={40} />)}
        {Array.from({ length: 4 }, (_, i) => <path key={'v' + i} d={`M${230 + i * 230},370 L${230 + i * 230},1800`} stroke="#FFFFFF" strokeWidth={40} />)}
        <text x={230} y={1420} textAnchor="middle" fontSize={90}>🏠</text>
        {t > tP && <g transform={`translate(690 1000) scale(${sp(t, tP, { damping: 7, stiffness: 260 })})`}><text textAnchor="middle" fontSize={90}>🥖</text></g>}
        <path d="M230,1380 L230,1180 L690,1180 L690,1000" fill="none" stroke="#2F7BE0" strokeWidth={22} strokeLinejoin="round" strokeLinecap="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - tw(t, s.t0 + 0.2, tP + 0.3, 0, 1)} />
        {t > tD && <Pildora y={1640} txt="🚗 2 cuadras · 1 min" t={t} t0={tD} />}
      </Celular>;
    }
    case 'autoCiudad': {
      const tC = WS(2, 'ciudad', 0.4);
      return conducir({ ojos: t < tC ? 'happy' : 'wide', boca: t < tC ? 'smile' : 'o', sorpresa: tC }, { vel: 2.2, cartel: <Cartel txt="SAN LEJOS" sub="340 km ➜" t={t} t0={tC - 0.25} /> });
    }
    case 'autoDerecha': {
      const tR = WS(3, 'derecha', 0.4);
      return conducir({ ojos: 'open', boca: 'flat', look: [20, 0] }, { vel: 1, gpsTxt: t > tR - 0.6 ? '➜ gire a la derecha' : null });
    }
    case 'rotonda': return <Rotonda t={t} t0={WS(4, 'giró', 0.3)} dur={Math.max(1.2, A(4, 1) - WS(4, 'giró', 0.3))} />;
    case 'autoDiscute': {
      const tD = WS(5, 'discutir', 0.4);
      return conducir({ ojos: t < tD ? 'open' : 'angry', boca: t < tD ? 'flat' : 'teeth', look: [24, 0] }, { vel: 1, gpsTxt: 'recalculando…' });
    }
    case 'autoGrita': {
      const tG = WS(6, 'recalcula', 0.6);
      return <g>{conducir({ ojos: t < tG ? 'angry' : 'angry', boca: t < tG ? 'flat' : 'open', brazos: t < tG ? MANOS_VOL : [MANOS_VOL[0], [420, 150]], tilt: t < tG ? 0 : 8, sorpresa: tG }, { vel: 1, gpsTxt: 'recalculando…' })}
        {t > tG && <Globo x={430} y={540} txt="¡Recalcula tu abuela!" t={t} t0={tG} />}</g>;
    }
    case 'celMargarita': {
      const tM = WS(7, 'margarita', 0.3);
      return <Celular t={t} titulo={t > tM ? 'Doña Margarita 💐' : 'GPS'} sub="en línea" avatar="tito" fondo={fondoCel(<Auto t={t} vel={0} />)}>
        <rect x={125} y={370} width={830} height={1430} fill="#FFE3EC" />
        {t > tM && <g transform={`translate(540 960) scale(${sp(t, tM, { damping: 7, stiffness: 220 })})`}><circle r={230} fill="#FFFFFF" stroke={K} strokeWidth={10} /><text y={60} textAnchor="middle" fontSize={200}>💐</text></g>}
        {t > tM && Array.from({ length: 8 }, (_, i) => { const u = ((t - tM) * 0.6 + i / 8) % 1; return <text key={i} x={200 + rnd(i) * 680} y={1700 - u * 1200} fontSize={70} opacity={1 - u}>❤️</text>; })}
        {t > tM + 0.3 && <Pildora y={1500} txt="Tito cambió el nombre a «Doña Margarita»" t={t} t0={tM + 0.3} />}
      </Celular>;
    }
    case 'autoBuenos': {
      const tB = WS(8, 'buenos', 0.3);
      return <g>{conducir({ ojos: 'happy', boca: 'smile', brazos: [MANOS_VOL[0], [330, 250]], look: [26, 6] }, { vel: 0, gps: 'amor' })}
        {t > tB && <Globo x={540} y={520} txt="¡Buenos días, Margarita!" t={t} t0={tB} />}</g>;
    }
    case 'abuela': {
      const tC = WS(9, 'celosa', 0.3);
      return <g><SalaRosa t={t} /><Muneco tipo="rosa" x={540} y={830} s={0.62} t={t} gafas ojos={t < tC ? 'open' : 'angry'} boca={t < tC ? 'flat' : 'sad'} brazos={t < tC ? ['down', 'downR'] : ['cadera', [330, 640]]} sorpresa={tC} entra={s.t0 + 0.05} />
        {t > tC && <Globo x={330} y={520} txt="¿¡Margarita!?" t={t} t0={tC} />}
        {t > tC + 0.2 && <Sticker ic="celos" x={830} y={620} t={t} t0={tC + 0.2} />}</g>;
    }
    case 'mesa': {
      const tQ = WS(10, 'quité', 0.4);
      return <g><Comedor t={t} />
        <Muneco tipo="mateo" x={300} y={900} s={0.62} t={t} ojos="open" boca="smug" brazos={t < tQ ? [[-420, 520], 'celR'] : [[-420, 520], [420, -60]]} prop={[null, 'cel']} look={[30, 0]} piernas={0} />
        <Muneco tipo="tito" x={790} y={880} s={0.62} t={t} gafas ojos={t < tQ ? 'open' : 'wide'} boca={t < tQ ? 'smile' : 'o'} brazos={['downR', [-300, 200]]} look={[-30, 0]} piernas={0} sorpresa={tQ} />
        {t > tQ && <g transform={`translate(540 540) rotate(-4) scale(${sp(t, tQ, { damping: 7, stiffness: 240 })})`} filter="url(#sombra)"><rect x={-210} y={-60} width={420} height={120} rx={26} fill="#FFFFFF" stroke={K} strokeWidth={8} /><text y={18} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={52} fill="#E5533D">SIN GPS 🚫</text></g>}
        <rect x={-200} y={1290} width={1480} height={800} fill="#8A5A3C" stroke={K} strokeWidth={sw} />
        <path d="M-200,1290 L1280,1290 L1280,1400 Q1100,1450 900,1400 Q700,1450 540,1400 Q380,1450 180,1400 Q0,1450 -200,1400 Z" fill="#F4EBDD" stroke={K} strokeWidth={sw} /></g>;
    }
    case 'perdido': {
      const tP = WS(11, 'perdón', 0.3);
      return <g><Calle t={t} dx={0} />
        {[[200, 520, '← ?'], [880, 480, '? →']].map(([x, y, txt], i) => <g key={i} transform={`translate(${x} ${y})`} stroke={K} strokeWidth={6}><rect x={-10} y={0} width={20} height={420} fill="#8A8A96" /><rect x={-130} y={-60} width={260} height={100} rx={12} fill="#2E8A4A" /><text y={8} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={50} fill="#FFF" stroke="none">{txt}</text></g>)}
        <Muneco tipo="tito" x={540} y={830} s={0.62} t={t} gafas ojos={t < tP ? 'confused' : 'worried'} boca={t < tP ? 'flat' : 'sad'} brazos={t < tP ? [[-420, 100], [420, 100]] : ['pecho', 'celR']} prop={[null, t < tP ? null : 'cel']} look={t < tP ? [Math.floor(t * 2) % 2 ? -30 : 30, 0] : [10, 10]} />
        {t > tP && <Globo x={540} y={520} txt="perdóname, Margarita" t={t} t0={tP} />}</g>;
    }
    case 'mapa': return <g><Mapa t={t} t0={s.t0 + 0.1} dur={Math.max(1, dur - 0.5)} />
      <Muneco tipo="tito" x={840} y={1330} s={0.5} t={t} gafas ojos="happy" boca="smug" brazos={['puntero', 'cadera']} prop={['puntero', null]} piernas={0} /></g>;
    case 'abueloTel': {
      const tL = WS(14, 'llaman', 0.3), tR = WS(14, 'recalculando', 0.2);
      return <g><SalaRosa t={t} /><Muneco tipo="tito" x={540} y={830} s={0.62} t={t} gafas ojos={t < tR ? 'open' : 'happy'} boca={t < tR ? 'flat' : 'smug'} brazos={['oreja', 'cadera']} sorpresa={tL} />
        <g transform="translate(430 760) scale(0.62)"><Cel x={0} y={0} rot={-20} t={t} /></g>
        <Pildora y={1180} txt="📞 Prima Ana: ¡me perdí!" t={t} t0={tL} />
        {t > tR && <Globo x={330} y={520} txt="Recalculando…" t={t} t0={tR} />}</g>;
    }
    case 'cierre': {
      const tc = Math.max(A(15, 0.55), D.dur - 2.4);
      return <g><Sala t={t} cielo="cieloTarde" />{MAT({ x: 545, y: 660, ojos: t > tc ? 'happy' : 'open', boca: 'smile', brazos: ['pecho', 'cel'], prop: [null, 'cel'] })}<MesaCentro />
        <Tarjeta t={t} t0={tc} /></g>;
    }
    default: return null;
  }
}

function Globo({ x, y, txt, t, t0 }) {
  const k = sp(t, t0, { damping: 8, stiffness: 260 }); if (t < t0) return null; const w = txt.length * 30 + 70;
  return <g transform={`translate(${x} ${y}) scale(${k}) rotate(${-3 + rnd(x) * 6})`} filter="url(#sombra)"><rect x={-w / 2} y={-55} width={w} height={110} rx={50} fill="#FFFFFF" stroke={K} strokeWidth={8} />
    <path d="M-30,50 L-60,95 L10,52" fill="#FFFFFF" stroke={K} strokeWidth={8} strokeLinejoin="round" />
    <text y={18} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={50} fill="#2A1E2E">{txt}</text></g>;
}
function Sticker({ ic, x, y, t, t0 }) {
  const k = sp(t, t0, { damping: 7, stiffness: 260 }); if (t < t0) return null;
  const w = Math.sin(q12(t) * 10) * 4;
  return <g transform={`translate(${x} ${y}) scale(${k}) rotate(${w})`} filter="url(#sombra)"><circle r={115} fill="#FFFFFF" stroke={K} strokeWidth={9} />
    {ic === 'tele' && <g><rect x={-70} y={-52} width={140} height={104} rx={16} fill="#7A5A44" stroke={K} strokeWidth={7} /><rect x={-54} y={-38} width={90} height={76} rx={10} fill="#F59AB8" /><path d="M-10,22 C-36,4 -26,-20 -10,-6 C6,-20 16,4 -10,22" fill="#D61F4A" /></g>}
    {ic === 'licua' && <g><rect x={-40} y={-70} width={80} height={100} rx={18} fill="#BFE7F0" stroke={K} strokeWidth={7} /><rect x={-52} y={30} width={104} height={44} rx={10} fill="#E0442A" stroke={K} strokeWidth={7} /><path d="M-60,-80 L-80,-100 M60,-80 L80,-100 M0,-90 L0,-112" stroke={K} strokeWidth={7} strokeLinecap="round" /></g>}
    {ic === 'reloj6' && <g><circle r={78} fill="#FBF3E6" stroke={K} strokeWidth={7} /><path d="M0,0 L0,-56 M0,0 L0,40" stroke={K} strokeWidth={10} strokeLinecap="round" /><text y={-86} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={34} fill="#E5533D">6:00</text></g>}
    {ic === 'jefe' && <g transform="scale(0.25)"><circle r={R} fill="url(#piel)" /><Pelo tipo="s2" /><circle r={R} fill="none" stroke={K} strokeWidth={40} /><Ojos e="confused" /><Boca m="flat" /><path d="M-40,330 L40,330 L20,420 L0,450 L-20,420 Z" fill="#2F7BE0" stroke={K} strokeWidth={24} /></g>}
    {ic === 'alarma' && <g><path d="M-60,40 L-60,-10 Q-60,-70 0,-74 Q60,-70 60,-10 L60,40 L80,60 L-80,60 Z" fill="#E5333D" stroke={K} strokeWidth={7} /><circle cy={-20} r={20} fill="#FFF" opacity={0.6} /><path d="M-100,-80 L-80,-60 M100,-80 L80,-60 M0,-100 L0,-90" stroke={K} strokeWidth={8} strokeLinecap="round" /></g>}
    {ic === 'estrella' && <g><text y={26} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={44} fill="#2A1E2E">🔎 PRO</text></g>}
    {ic === 'pelo' && <g>{[-50, -20, 10, 40].map((x, i) => <path key={i} d={`M${x},60 Q${x + 30},0 ${x},-60`} fill="none" stroke="#2B2236" strokeWidth={12} strokeLinecap="round" />)}</g>}
    {ic === 'nariz' && <g><ellipse cx={-34} cy={0} rx={30} ry={22} fill={K} /><ellipse cx={34} cy={0} rx={30} ry={22} fill={K} /><path d="M-80,40 Q0,80 80,40" fill="none" stroke={K} strokeWidth={8} /></g>}
    {ic === 'ventilador' && <g transform="scale(0.32)"><Ventilador x={0} y={0} t={t} /></g>}
    {ic === 'celos' && <g><text y={30} textAnchor="middle" fontSize={110}>💔</text></g>}
    {ic === 'tia' && <g transform="scale(0.25)"><circle r={R} fill="url(#piel)" /><Pelo tipo="s2" /><circle r={R} fill="none" stroke={K} strokeWidth={40} /><Ojos e="angry" /><Boca m="teeth" /></g>}
  </g>;
}
function Tarjeta({ t, t0 }) {
  if (t < t0) return null; const k = sp(t, t0, { damping: 10, stiffness: 160 }); const y = mix(-300, 330, clamp(k));
  const clic = t0 + 0.9; const pc = t > clic && t < clic + 0.25; const kc = sp(t, clic, { damping: 8, stiffness: 300 });
  const tc = t - t0;
  return <g transform={`translate(540 ${y})`} filter="url(#sombra)">
    <rect x={-330} y={-90} width={660} height={180} rx={50} fill={t > clic ? '#E5533D' : '#FFFFFF'} stroke={K} strokeWidth={9} />
    <text y={30} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={74} fill={t > clic ? '#FFFFFF' : '#2A1E2E'}>{t > clic ? '¡COMPARTIDO!' : 'COMPÁRTELO ➜'}</text>
    <g transform={`translate(${mix(260, 120, clamp(tc / 0.8))} ${mix(160, 50, clamp(tc / 0.8))}) scale(${pc ? 0.85 : 1})`}>
      <path d="M0,0 L0,90 L22,70 L40,110 L58,102 L42,64 L72,62 Z" fill="#FFFFFF" stroke={K} strokeWidth={7} strokeLinejoin="round" />
      {t > clic && <circle r={20 + 60 * clamp(kc)} fill="none" stroke="#FFFFFF" strokeWidth={6} opacity={1 - clamp((t - clic) / 0.5)} />}</g>
  </g>;
}

// ---------- cámara por plano: deriva lenta, zoom punch al celular, whip, fundido, tilt, sacudida ----------
const SACU = [[WS(0, 'uno', 0.2), 8], [WS(2, 'ciudad', 0.4), 14], [WS(4, 'tres', 0.4), 12], [WS(6, 'recalcula', 0.6), 18], [WS(9, 'celosa', 0.3), 12], [WS(11, 'perdón', 0.3), 10], [WS(14, 'recalculando', 0.2), 14]];
function camara(t) {
  let i = 0; for (let j = 0; j < SH.length; j++) if (t >= SH[j].t0) i = j;
  const s = SH[i]; const lt = t - s.t0; const dur = s.t1 - s.t0;
  let z = 1 + 0.12 * EIO(clamp(lt / dur)), x = 540, y = 960, blur = null, op = 1, whipX = 0;
  if (s.esc === 'clase_') { const u = tw(t, s.t0 + 0.6, s.t0 + 1.3, 0, 1, EOUT); z = mix(2.0, 1.02, u) + 0.03 * clamp(lt / dur); x = mix(760, 540, u); y = mix(600, 960, u); }
  if (s.esc === 'sofa1') { const u = tw(t, 0, 0.9, 0, 1, EOUT); z = mix(1.5, 1.0, u) + 0.05 * clamp(lt / dur); y = mix(720, 960, u); }
  // entrada
  const tr = s.tr; const din = lt;
  if (tr === 'punch' && din < 0.25) { z *= 1 + 0.12 * (1 - EOUT(clamp(din / 0.25))); }
  if (tr === 'whip' && din < 0.16) { whipX = (1 - EOUT(clamp(din / 0.16))) * 520; blur = 'whip'; }
  if (tr === 'fundido' && din < 0.3) op = clamp(din / 0.3);
  // salida hacia el siguiente
  const nx = SH[i + 1]; const rest = s.t1 - t;
  if (nx && nx.tr === 'punch' && rest < 0.2) { const u = EIN(clamp(1 - rest / 0.2)); const [px, py] = PUNTO_CEL[s.esc] || [540, 960]; z *= mix(1, 3.2, u); x = mix(x, px, u); y = mix(y, py, u); if (u > 0.3) blur = 'zoomB'; }
  if (nx && nx.tr === 'whip' && rest < 0.14) { whipX = -EIN(clamp(1 - rest / 0.14)) * 620; blur = 'whip'; }
  if (nx && nx.tr === 'fundido' && rest < 0.15) op = Math.min(op, clamp(rest / 0.15));
  let sx = 0, sy = 0; for (const [t0, a] of SACU) { if (t > t0 && t < t0 + 0.4) { const d = Math.pow(1 - (t - t0) / 0.4, 2) * a; sx += Math.sin(t * 90) * d; sy += Math.cos(t * 77) * d; } }
  return { i, s, z, x: x - whipX / z, y, blur, op, sx, sy };
}

function Video() {
  const frame = useCurrentFrame(); const t = frame / FPS;
  const c = camara(t); const s = c.s;
  const finCal = SH[SH.length - 1].t0 + 0.2;
  return <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ background: '#000' }}>
    <Defs /><DefsRopa />
    <g opacity={c.op}>
      <g filter={c.blur ? `url(#${c.blur})` : undefined}>
        <g transform={`translate(${540 + c.sx} ${960 + c.sy}) scale(${c.z}) translate(${-c.x} ${-c.y})`}>
          <Escena esc={s.esc} t={t} s={s} />
        </g>
      </g>
    </g>
    {/* post: viñeta, grano, tinte cálido */}
    <rect width={W} height={H} fill="#2A1050" opacity={0.07} style={{ mixBlendMode: 'multiply' }} />
    <rect width={W} height={H} fill="url(#luzCalida)" style={{ mixBlendMode: 'screen' }} />
    <rect width={W} height={H} fill="url(#vin)" />
    <filter id="grano"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={Math.floor(frame / 2) % 50} /><feColorMatrix values="0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0.09 0" /></filter>
    <rect width={W} height={H} filter="url(#grano)" />
    <Calendario t={t} fin={finCal} />
    <Subs t={t} />
  </svg>;
}

registerRoot(() => <Composition id="ZA06" component={Video} durationInFrames={Math.ceil(D.dur * FPS)} fps={FPS} width={W} height={H} />);
