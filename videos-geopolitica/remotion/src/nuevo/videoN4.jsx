// videoN4 (19 dic 2026): motor de video largo = piezas de estiloN4.jsx (copiadas, ese archivo no se toca) + Mateo (MT),
// Bruno (K), expresiones nuevas, 7 decorados nuevos y planos leídos de un timeline (v52tl.json). Ficha: STYLE_GUIDE.md.
// Estilo nuevo N4 (18 dic 2026): N3 con personajes redibujados al detalle copiando el diseño de MasterBlox (video de Navidad).
// Pedido del dueño: "los personajes son mejores ilustrados revisa el personaje entero y mira copia su diseño".
// Base: los personajes de N1 (piel clara con contorno) + cuerpo entero, guantes blancos, brillo de plástico, cortes rápidos.
// Nada de este archivo sale de los motores viejos (indexV**, piezas, kit2d, chars*.json).
// Se mantiene solo la ropa, los accesorios y el estilo de los personajes (Xeno: gorra negra con visera
// amarilla y "?", buzo verde con "?"; Sofía: pelo largo castaño, broche de estrella, blusa blanca y chaqueta lila).
// Reglas del estilo: una luz por escena, decorado completo en perspectiva, el personaje actúa con algo,
// primeros planos con ojos grandes y brillantes, insertos en vacío morado, rótulo de tiempo y palabra grande.
import React from 'react';
import { registerRoot, Composition, useCurrentFrame, AbsoluteFill, staticFile, delayRender, continueRender } from 'remotion';
import { CuerpoE, DefsElenco } from './elenco.jsx';
const TIT3 = "'Lilita One', 'Fredoka', sans-serif", TXT3 = "'Fredoka', sans-serif";
if (typeof document !== 'undefined') {
  const hf = delayRender('fuentes');
  Promise.all([['Lilita One', 'fonts/lilita400.woff2', '400'], ['Fredoka', 'fonts/fredoka700.woff2', '700']]
    .map(([n, f, w]) => new FontFace(n, `url(${staticFile(f)})`, { weight: w }).load().then((ff) => document.fonts.add(ff))))
    .then(() => continueRender(hf)).catch(() => continueRender(hf));
}

const W = 1920, H = 1080, FPS = 60;
const FONT = "'Inter Display', Inter, Arial, sans-serif";
const INK = '#1A1527';
const ez = (t) => (t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t));
const rnd = (k) => { const x = Math.sin(k * 91.7 + 17.3) * 43758.5453; return x - Math.floor(x); };
const pop = (t, d = 0.35) => { if (t <= 0) return 0; if (t >= d) return 1; const u = t / d; return 1 + 2.2 * Math.pow(u - 1, 3) + 1.2 * Math.pow(u - 1, 2); };

// ---------- Paletas de personajes ----------
const PIEL = { base: '#EEF4FA', sombra: '#C3CFDF', rubor: '#FF8DB0' };
const PAL = {
  X: { pelo: '#6A3F22', peloL: '#A06A42', gorra: '#1E1C27', gorraL: '#3B3848', visera: '#F5C21B', viseraS: '#C38F07',
    ropa: '#22A54E', ropaS: '#14783A', ropaL: '#5BD585', iris: ['#9A7BFF', '#3A2290'] },
  S: { pelo: '#6B3B22', peloL: '#A8693F', ropa: '#A486DE', ropaS: '#7559B6', ropaL: '#C9B4F2', blusa: '#FBFAFF',
    iris: ['#E2A75C', '#7A4313'], broche: '#FFD23F' },
};

// ---------- Personajes N4: dibujo detallado copiado del video de Navidad de MasterBlox ----------
// Cabeza grande (1/3 del alto), piel blanca con sombra suave, contorno fino, ojos con iris en degradado,
// pestañas y dos brillos, cejas finas, rubor con rayitas, pelo en mechones, ropa con costuras, puños
// acanalados, bolsillo pespunteado, jean con dobladillo, tenis con suela, manos con dedos, codos.
const OL = '#5A4446', SK = '#FDFBF9', SKS = '#E4D9DA';
const FEM = (w) => w === 'S' || w === 'MA';   // cuerpo de chica (Sofía y la mamá de Xeno)
const PJ = {
  X: { pelo: '#7A4A2B', peloL: '#B07A4E', peloS: '#4E2C18', iris: ['#2E1A73', '#8E6CF2'], ropa: '#2FAE5A', ropaL: '#55CC7C', ropaS: '#1D8443', jean: '#34446E', jeanL: '#4C5F92', zap: '#FFFFFF' },
  S: { pelo: '#6E3E24', peloL: '#A9693E', peloS: '#42220F', iris: ['#6A3A10', '#E0A453'], ropa: '#AE90E6', ropaL: '#C9B2F3', ropaS: '#8467C4', blusa: '#FFFFFF', jean: '#3D5488', jeanL: '#5A72A8', zap: '#3A2E3E' },
  MT: { pelo: '#2A1E1C', peloL: '#5A4440', peloS: '#140C0B', iris: ['#4A2A12', '#B9783E'], ropa: '#F28A2E', ropaL: '#FFB060', ropaS: '#C2621A', jean: '#3B3F52', jeanL: '#565B72', zap: '#E8E2D8' },
  MA: { pelo: '#4A2A1E', peloL: '#7A4A34', peloS: '#2A160E', iris: ['#3A2210', '#A8703E'], ropa: '#C8303C', ropaL: '#EE5A62', ropaS: '#8E1A26', blusa: '#FFF6E8', jean: '#5A4A6A', jeanL: '#76668A', zap: '#5A3A2A' },
  K: { pelo: '#E8B83A', peloL: '#FFE07A', peloS: '#A87A12', iris: ['#1E5A2E', '#6FD18A'], ropa: '#D7303C', ropaL: '#F2606A', ropaS: '#9E1A28', jean: '#2C2C38', jeanL: '#44445A', zap: '#1E1E26' },
};
const DefsPJ = () => <defs>
  <radialGradient id="pielG" cx="0.4" cy="0.32" r="0.8"><stop offset="0" stopColor="#FFFFFF" /><stop offset="0.6" stopColor={SK} /><stop offset="1" stopColor={SKS} /></radialGradient>
  <radialGradient id="volCara" cx="0.3" cy="0.22" r="1"><stop offset="0" stopColor="#FFFFFF" stopOpacity="0.75" /><stop offset="0.38" stopColor="#FFFFFF" stopOpacity="0" /><stop offset="0.72" stopColor="#5E6F94" stopOpacity="0.12" /><stop offset="1" stopColor="#4A5A80" stopOpacity="0.5" /></radialGradient>
  <linearGradient id="cil" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#000" stopOpacity="0.12" /><stop offset="0.22" stopColor="#FFFFFF" stopOpacity="0.32" /><stop offset="0.45" stopColor="#FFFFFF" stopOpacity="0" /><stop offset="0.75" stopColor="#000" stopOpacity="0.1" /><stop offset="1" stopColor="#000" stopOpacity="0.38" /></linearGradient>
  <linearGradient id="caidaV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#000" stopOpacity="0" /><stop offset="0.7" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity="0.22" /></linearGradient>
  <filter id="suave" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5" /></filter>
  <linearGradient id="santaG" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stopColor="#FF6A6A" /><stop offset="0.5" stopColor="#D9192F" /><stop offset="1" stopColor="#8E0B20" /></linearGradient>
  <radialGradient id="pielBlanca" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stopColor="#FFFFFF" /><stop offset="1" stopColor="#D8E2F0" /></radialGradient>
  <linearGradient id="gorraG4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#4A4958" /><stop offset="1" stopColor="#1B1A25" /></linearGradient>
  <linearGradient id="viseraG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFD84A" /><stop offset="1" stopColor="#E0A90F" /></linearGradient>
  {Object.entries(PJ).map(([k, p]) => <g key={k}>
    <linearGradient id={`ir${k}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={p.iris[0]} /><stop offset="1" stopColor={p.iris[1]} /></linearGradient>
    <linearGradient id={`ro${k}`} x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stopColor={p.ropaL} /><stop offset="0.5" stopColor={p.ropa} /><stop offset="1" stopColor={p.ropaS} /></linearGradient>
    <linearGradient id={`je${k}`} x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor={p.jeanL} /><stop offset="1" stopColor={p.jean} /></linearGradient>
    <linearGradient id={`pe${k}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={p.peloL} /><stop offset="0.4" stopColor={p.pelo} /><stop offset="1" stopColor={p.peloS} /></linearGradient>
  </g>)}
</defs>;

const OjoD = ({ x, s, exp, who, look, blink }) => {
  const lx = look * 6;
  const pest = FEM(who);
  if (blink || exp === 'feliz') return <g transform={`translate(${x} 0)`}>
    <path d={exp === 'feliz' ? 'M-28 6 Q0 -24 28 6' : 'M-28 2 Q0 12 28 2'} fill="none" stroke={OL} strokeWidth="6.5" strokeLinecap="round" />
    {pest && <path d={`M${s * 26} ${exp === 'feliz' ? 2 : 2} l${s * 10} -8`} stroke={OL} strokeWidth="3.6" strokeLinecap="round" />}</g>;
  const big = exp === 'sorprendido' || exp === 'asustado';
  const ry = big ? 33 : 29, rx = big ? 26 : 24, ir = big ? [12, 15] : exp === 'nervioso' ? [14, 17] : [18, 22];
  return <g transform={`translate(${x} 0)`}>
    <ellipse rx={rx} ry={ry} fill="#FFFFFF" stroke={OL} strokeWidth="3.5" />
    <path d={`M${-rx + 3} ${-ry * 0.35} Q0 ${-ry - 2} ${rx - 3} ${-ry * 0.35}`} fill="#E6ECF5" opacity="0.7" />
    {exp === 'enamorado'
      ? <path transform={`translate(${lx} 4)`} d="M0 13 C-20 -2 -14 -18 0 -9 C14 -18 20 -2 0 13Z" fill="#FF4F8B" stroke="#B3164F" strokeWidth="2.5" />
      : <g><ellipse cx={lx} cy={4} rx={ir[0]} ry={ir[1]} fill={`url(#ir${who})`} stroke={OL} strokeWidth="2.5" />
        <ellipse cx={lx} cy={5} rx={ir[0] * 0.45} ry={ir[1] * 0.48} fill="#14101E" /></g>}
    <circle cx={lx - 6} cy={-5} r={big ? 3.5 : 5.5} fill="#FFFFFF" /><circle cx={lx + 6} cy={11} r="2.4" fill="#FFFFFF" opacity="0.9" />
    <path d={`M${-rx - 3} -4 Q${-rx * 0.6} ${-ry - 6} 0 ${-ry - 4} Q${rx * 0.7} ${-ry - 5} ${rx + 4} ${-ry * 0.25}`} fill="none" stroke={OL} strokeWidth={pest ? 7.5 : 6} strokeLinecap="round" />
    {pest && <><path d={`M${s * (rx + 2)} ${-ry * 0.3} l${s * 11} -9`} stroke={OL} strokeWidth="3.6" strokeLinecap="round" /><path d={`M${s * (rx - 4)} ${-ry * 0.62} l${s * 9} -11`} stroke={OL} strokeWidth="4" strokeLinecap="round" /></>}
    <path d={`M${s * rx * 0.4} ${ry + 1} Q${s * rx * 0.85} ${ry * 0.75} ${s * (rx + 1)} ${ry * 0.35}`} fill="none" stroke={OL} strokeWidth="2.5" strokeLinecap="round" opacity="0.8" />
  </g>;
};
const CEJAS = { enojado: [4, -14], triste: [-6, 12], asustado: [-14, 4], picaro: [-6, -6], pensando: [-2, 6], decidido: [2, -8], normal: [-6, 0], sorprendido: [-12, 0], nervioso: [2, 8], avergonzado: [2, 8], feliz: [-6, 0], enamorado: [-8, 0], sonrisa: [-4, 0] };
const BocaD = ({ exp, habla, t, who }) => {
  const a = habla ? Math.max(0, Math.sin(t * 21) * Math.sin(t * 6.7)) : 0;
  if (exp === 'enojado' && a <= 0.25) return <path d="M-15 64 Q0 55 15 64" fill="none" stroke={OL} strokeWidth="3.8" strokeLinecap="round" />;
  if (exp === 'triste' && a <= 0.25) return <path d="M-13 65 Q0 57 13 65" fill="none" stroke={OL} strokeWidth="3.5" strokeLinecap="round" />;
  if (exp === 'picaro' && a <= 0.25) return <path d="M-14 58 Q4 70 18 54" fill="none" stroke={OL} strokeWidth="3.6" strokeLinecap="round" />;
  if (exp === 'pensando' && a <= 0.25) return <path d="M-4 63 L12 59" fill="none" stroke={OL} strokeWidth="3.5" strokeLinecap="round" />;
  if (exp === 'sorprendido' || exp === 'feliz' || exp === 'asustado' || a > 0.25) {
    const k = exp === 'feliz' ? 1 : exp === 'sorprendido' || exp === 'asustado' ? 1.1 : 0.6 + a * 0.6, w = exp === 'feliz' ? 26 : 19;
    return <g transform={`translate(0 58) scale(1 ${k})`}>
      <path d={`M${-w} 0 Q0 -4 ${w} 0 Q${w * 0.8} 28 0 30 Q${-w * 0.8} 28 ${-w} 0Z`} fill="#6B1A2E" stroke={OL} strokeWidth="3.5" strokeLinejoin="round" />
      <path d={`M${-w * 0.8} 2 Q0 0 ${w * 0.8} 2 L${w * 0.7} 7 Q0 6 ${-w * 0.7} 7Z`} fill="#FFFFFF" />
      <ellipse cx="0" cy="22" rx={w * 0.5} ry="6" fill="#FF8095" /></g>;
  }
  if (exp === 'nervioso') return <path d="M-16 62 q4 -6 8 0 t8 0 t8 0 t8 0" fill="none" stroke={OL} strokeWidth="3.5" strokeLinecap="round" />;
  if (FEM(who)) return <g><path d="M-12 60 Q0 68 12 60" fill="none" stroke={OL} strokeWidth="3.5" strokeLinecap="round" /><path d="M-6 66 Q0 69 6 66" fill="none" stroke="#FF7FA0" strokeWidth="3" strokeLinecap="round" /></g>;
  if (exp === 'avergonzado') return <path d="M-8 62 Q0 59 8 62" fill="none" stroke={OL} strokeWidth="3.5" strokeLinecap="round" />;
  return <path d="M-12 60 Q0 67 12 60" fill="none" stroke={OL} strokeWidth="3.5" strokeLinecap="round" />;
};

// Cabeza: origen en el centro. Radio ~120.
const Cabeza = ({ who, exp = 'normal', t, look = 0, habla, capa }) => {
  const p = PJ[who];
  const blink = (t + (who === 'S' ? 1.2 : 0)) % 3.7 > 3.58;
  const [cy, inc] = CEJAS[exp] || CEJAS.normal;
  const rub = exp === 'avergonzado' || exp === 'enamorado' ? 1 : exp === 'enojado' || exp === 'asustado' ? 0.25 : 0.55;
  const lk = exp === 'avergonzado' ? -0.7 : look;
  const atras = who === 'S' && capa !== 'frente' ? <g>
      <path d="M-126 -40 Q-142 -156 0 -160 Q142 -156 126 -40 Q150 60 140 170 Q150 230 128 268 Q118 240 104 262 Q92 236 78 262 L-78 262 Q-92 236 -104 262 Q-118 240 -128 268 Q-150 230 -140 170 Q-150 60 -126 -40Z" fill={`url(#pe${who})`} stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
      {[-128, -112, -94, 94, 112, 128].map((x, i) => <path key={i} d={`M${x} ${0 + (i % 3) * 14} Q${x + (x < 0 ? -8 : 8)} 130 ${x + (x < 0 ? 4 : -4)} ${236 + (i % 2) * 14}`} fill="none" stroke={p.peloS} strokeWidth="2.6" opacity="0.6" />)}
      {[-104, 104].map((x, i) => <path key={i} d={`M${x} 20 Q${x + (x < 0 ? -6 : 6)} 110 ${x} 190`} fill="none" stroke="#FFFFFF" strokeWidth="6" opacity="0.22" strokeLinecap="round" filter="url(#suave)" />)}
    </g> : null;
  if (capa === 'atras') return atras;
  return <g>
    {atras}
    {who === 'X' && <g>
      <path d="M-100 -64 Q-152 -54 -166 -14 Q-142 -26 -128 -20 Q-154 4 -152 30 Q-132 10 -118 12 Q-126 34 -118 52 Q-100 28 -94 0Z" fill={`url(#pe${who})`} stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
      <path d="M100 -64 Q148 -58 160 -22 Q138 -30 126 -24 Q146 -2 142 20 Q124 4 112 8 Q116 26 108 40 Q96 20 94 0Z" fill={`url(#pe${who})`} stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
      <path d="M-120 -40 Q-140 -30 -150 -16 M-118 -6 Q-134 8 -140 20 M120 -40 Q136 -32 146 -22" fill="none" stroke={p.peloL} strokeWidth="3" strokeLinecap="round" opacity="0.9" />
    </g>}
    <path d="M-122 0 A122 120 0 1 1 122 0 A122 120 0 1 1 -122 0Z" fill="url(#pielG)" />
    <path d="M-122 0 A122 120 0 1 1 122 0 A122 120 0 1 1 -122 0Z" fill="url(#volCara)" />
    <ellipse cx="-50" cy="-62" rx="34" ry="20" fill="#FFFFFF" opacity="0.55" filter="url(#suave)" transform="rotate(-25 -50 -62)" />
    <path d="M96 -64 Q124 0 98 70" fill="none" stroke="#FFFFFF" strokeWidth="6" opacity="0.5" strokeLinecap="round" filter="url(#suave)" />
    <path d="M-122 0 A122 120 0 1 1 122 0 A122 120 0 1 1 -122 0Z" fill="none" stroke={OL} strokeWidth="3.8" />
    {who === 'X' && <path d="M-118 -40 Q0 -4 118 -40 Q104 -14 0 6 Q-104 -14 -118 -40Z" fill="#8FA2C0" opacity="0.38" />}
    <ellipse cx="-62" cy="46" rx="30" ry="16" fill="#FF9DB4" opacity={0.7 * rub} filter="url(#suave)" />
    <ellipse cx="62" cy="46" rx="30" ry="16" fill="#FF9DB4" opacity={0.7 * rub} filter="url(#suave)" />
    {[-72, -62, -52, 52, 62, 72].map((x, i) => <path key={i} d={`M${x + 4} 36 l-7 15`} stroke="#E8577F" strokeWidth="2.8" strokeLinecap="round" opacity={rub} />)}
    <g transform="translate(0 22) scale(0.88)">
      <OjoD x={-54} s={-1} exp={exp === 'avergonzado' ? 'normal' : exp} who={who} look={lk} blink={blink} />
      <OjoD x={54} s={1} exp={exp === 'avergonzado' ? 'normal' : exp} who={who} look={lk} blink={blink} />
    </g>
    <path d={`M-70 ${-34 + cy + inc} Q-46 ${-46 + cy} -22 ${-38 + cy}`} fill="none" stroke={OL} strokeWidth="4" strokeLinecap="round" />
    <path d={`M22 ${-38 + cy} Q46 ${-46 + cy} 70 ${-34 + cy + inc}`} fill="none" stroke={OL} strokeWidth="4" strokeLinecap="round" />
    <g transform="translate(0 4)"><BocaD exp={exp} habla={habla} t={t} who={who} /></g>
    {(exp === 'nervioso' || exp === 'asustado') && <path transform={`translate(106 ${-14 + (t * 30) % 24})`} d="M0 -16 Q11 4 0 11 Q-11 4 0 -16Z" fill="#A7DDFF" stroke={OL} strokeWidth="3" />}
    {who === 'X' && <g>
      <path d="M-104 -56 Q-96 -24 -78 -16 Q-82 -38 -68 -52 Q-62 -18 -42 -10 Q-48 -36 -32 -56 Q-22 -20 0 -14 Q-8 -38 6 -58 Q20 -24 42 -18 Q34 -40 50 -56 Q60 -26 80 -22 Q74 -42 98 -56 L100 -80 L-100 -80Z" fill={`url(#pe${who})`} stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
      <path d="M-62 -48 Q-58 -30 -48 -20 M2 -50 Q4 -32 14 -22 M54 -48 Q60 -34 70 -28" fill="none" stroke={p.peloL} strokeWidth="2.8" strokeLinecap="round" />
      <path d="M-130 -62 Q-140 -176 -20 -200 Q96 -218 164 -132 Q190 -96 198 -42 Q172 -66 150 -60 Q138 -112 96 -130 Q124 -98 130 -62Z" fill="url(#santaG)" stroke={OL} strokeWidth="3.8" strokeLinejoin="round" />
      <path d="M-62 -174 Q-34 -126 -44 -74 M28 -196 Q60 -146 50 -84 M112 -152 Q134 -120 146 -86" fill="none" stroke="#7E0A1C" strokeWidth="3" opacity="0.7" strokeLinecap="round" />
      <path d="M-84 -176 L-58 -186 L-100 -72 L-120 -68Z M-32 -194 L-20 -196 L-58 -70 L-70 -68Z M120 -150 L132 -146 L160 -84 L150 -82Z" fill="#FFFFFF" opacity="0.45" />
      <path d="M-104 -120 Q-80 -180 -10 -192" fill="none" stroke="#FFFFFF" strokeWidth="9" strokeLinecap="round" opacity="0.55" />
      {Array.from({ length: 12 }).map((_, i) => { const x = -132 + i * 24, y = -48 + 26 * (1 - (x / 142) ** 2); return <circle key={i} cx={x} cy={y} r="16" fill="#FFFFFF" stroke={OL} strokeWidth="3.4" />; })}
      <path d="M-144 -88 Q0 -58 144 -88 L146 -48 Q0 -18 -146 -48Z" fill="url(#pielBlanca)" stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
      {Array.from({ length: 12 }).map((_, i) => { const x = -132 + i * 24, y = -48 + 26 * (1 - (x / 142) ** 2); return <circle key={i} cx={x} cy={y - 4} r="13" fill="#FFFFFF" />; })}
      {[-110, -70, -30, 10, 50, 90, 126].map((x, i) => <path key={i} d={`M${x} ${-70 + 18 * (1 - (x / 142) ** 2)} q6 -6 12 0`} fill="none" stroke="#B9C8DE" strokeWidth="3" strokeLinecap="round" />)}
      <circle cx="200" cy="-38" r="30" fill="url(#pielBlanca)" stroke={OL} strokeWidth="3.6" />
      <path d="M186 -54 q6 -6 12 0 M196 -30 q6 -6 12 0 M184 -36 q5 -5 10 0" fill="none" stroke="#B9C8DE" strokeWidth="3" strokeLinecap="round" />
      <ellipse cx="190" cy="-50" rx="9" ry="6" fill="#FFFFFF" opacity="0.9" />
    </g>}
    {who === 'MT' && <g>
      {[[-118, -30, 34], [-104, -78, 38], [-70, -112, 40], [-26, -130, 42], [22, -130, 42], [66, -112, 40], [102, -80, 38], [118, -34, 34], [-44, -86, 30], [8, -96, 32], [56, -84, 30]].map(([x, y, r], i) =>
        <circle key={i} cx={x} cy={y} r={r} fill={`url(#pe${who})`} stroke={OL} strokeWidth="3.6" />)}
      {[[-70, -120], [-20, -140], [30, -138], [76, -118]].map(([x, y], i) => <path key={i} d={`M${x - 14} ${y + 6} q14 -14 28 0`} fill="none" stroke={p.peloL} strokeWidth="4" strokeLinecap="round" />)}
      <path d="M-76 -16 Q-60 -40 -30 -44 L-30 -8Z M76 -16 Q60 -40 30 -44 L30 -8Z" fill="none" />
    </g>}
    {who === 'MA' && <g>
      <circle cx="0" cy="-168" r="52" fill={`url(#pe${who})`} stroke={OL} strokeWidth="3.6" />
      <path d="M-30 -186 Q0 -206 30 -186" fill="none" stroke={p.peloL} strokeWidth="4" strokeLinecap="round" />
      <path d="M-128 10 Q-138 -136 0 -146 Q138 -136 128 10 Q118 -50 96 -70 Q60 -96 0 -98 Q-60 -96 -96 -70 Q-118 -50 -128 10Z" fill={`url(#pe${who})`} stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
      <path d="M-96 -70 Q-40 -60 -6 -100 Q30 -62 96 -70" fill="none" stroke={p.peloS} strokeWidth="3" opacity="0.7" />
      <path d="M-70 -118 Q-20 -138 40 -130" fill="none" stroke="#FFFFFF" strokeWidth="9" strokeLinecap="round" opacity="0.35" filter="url(#suave)" />
      <circle cx="-124" cy="40" r="7" fill="#FFD84A" stroke={OL} strokeWidth="2" /><circle cx="124" cy="40" r="7" fill="#FFD84A" stroke={OL} strokeWidth="2" />
    </g>}
    {who === 'K' && <g>
      <path d="M-128 -10 Q-132 -70 -116 -96 L-150 -128 L-96 -128 L-104 -178 L-54 -144 L-34 -206 L0 -150 L34 -210 L54 -146 L106 -182 L98 -128 L152 -126 L118 -94 Q132 -66 128 -10 Q112 -60 84 -70 Q86 -44 70 -30 Q62 -64 36 -76 Q30 -44 10 -34 Q8 -66 -14 -80 Q-26 -48 -48 -38 Q-46 -66 -62 -78 Q-96 -60 -110 -28Z" fill={`url(#pe${who})`} stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
      <path d="M-90 -120 L-60 -138 M-20 -160 L0 -140 M40 -168 L50 -140 M96 -150 L80 -126" stroke={p.peloL} strokeWidth="4.5" strokeLinecap="round" />
      <path d="M-70 -110 Q-30 -128 20 -124" fill="none" stroke="#FFFFFF" strokeWidth="9" strokeLinecap="round" opacity="0.45" filter="url(#suave)" />
    </g>}
    {who === 'S' && <g>
      <path d="M-124 -12 Q-126 -146 0 -152 Q126 -146 124 -12 Q116 -60 92 -74 Q98 -40 84 -22 Q76 -62 52 -80 Q50 -46 32 -30 Q32 -66 14 -86 Q4 -50 -16 -34 Q-12 -70 -26 -88 Q-44 -52 -66 -40 Q-60 -70 -70 -88 Q-100 -62 -110 -30Z" fill={`url(#pe${who})`} stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
      <path d="M-86 -122 Q-36 -146 26 -142" fill="none" stroke="#FFFFFF" strokeWidth="10" strokeLinecap="round" opacity="0.4" filter="url(#suave)" />
      <path d="M-104 -70 Q-80 -114 -30 -132 M-56 -60 Q-58 -96 -40 -124 M22 -74 Q30 -110 20 -138 M70 -60 Q80 -96 64 -128" fill="none" stroke={p.peloS} strokeWidth="2.5" opacity="0.7" strokeLinecap="round" />
      <path d="M-90 -100 Q-70 -126 -40 -136" fill="none" stroke={p.peloL} strokeWidth="3.5" strokeLinecap="round" opacity="0.9" />
      <path transform="translate(86 -100) rotate(14)" d="M0 -24 L7 -8 L24 -7 L11 4 L15 21 L0 12 L-15 21 L-11 4 L-24 -7 L-7 -8Z" fill="#FFD84A" stroke={OL} strokeWidth="3.5" strokeLinejoin="round" />
      <path transform="translate(86 -100) rotate(14)" d="M-4 -14 L0 -18 L3 -10Z M-12 -4 L-6 -5 L-8 0Z" fill="#FFFFFF" opacity="0.8" />
    </g>}
  </g>;
};

// Mano con dedos (piel), apuntando en el ángulo del antebrazo.
// Mano tipo referencia: puño redondo blanco con pulgar y nudillos; abierta con dedos para saludar.
const Mano = ({ x, y, ang = 90, abierta, sc = 1 }) => <g transform={`translate(${x} ${y}) rotate(${ang - 90}) scale(${sc})`}>
  {abierta
    ? <path d="M-20 -6 Q-28 14 -18 28 L-20 50 Q-20 58 -13 58 Q-6 58 -6 50 L-5 34 L-3 58 Q-3 66 4 66 Q11 66 11 58 L10 34 L14 54 Q15 61 21 61 Q28 60 26 52 L22 26 Q30 12 25 -4 Q34 -2 36 -13 Q30 -24 19 -16 Q0 -22 -20 -6Z" fill="url(#pielG)" stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
    : <g><path d="M-24 -4 Q-30 22 -14 36 Q2 46 18 36 Q30 24 26 0 Q36 0 37 -12 Q30 -24 17 -16 Q0 -22 -24 -4Z" fill="url(#pielG)" stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
      <path d="M-12 22 Q-6 30 2 26 M2 28 Q10 34 16 26" fill="none" stroke={OL} strokeWidth="2.6" strokeLinecap="round" /></g>}
</g>;

// Proporciones de la referencia: torso casi del ancho de la cabeza, mangas gruesas que cuelgan rectas
// pegadas al cuerpo, manos a la altura de la cadera, piernas gruesas casi juntas, zapatos redondos.
const POSE = {
  abajo: [[-124, -318, -120, -228], [124, -318, 120, -228]],
  cadera: [[-178, -326, -128, -268], [124, -318, 120, -228]],
  saluda: [[-124, -318, -120, -228], [178, -432, 198, -544]],
  arriba: [[-170, -482, -178, -594], [170, -482, 178, -594]],
  cara: [[-150, -424, -84, -500], [150, -424, 84, -500]],
  celu: [[-132, -332, -42, -334], [132, -332, 42, -334]],
  senala: [[-124, -318, -120, -228], [192, -412, 272, -442]],
};
const Brazo = ({ s, sh, el, ha, who, rot }) => {
  const p = PJ[who]; const w = FEM(who) ? 0.66 : 1;
  const d = `M${sh[0]} ${sh[1]} L${el[0]} ${el[1]} L${ha[0]} ${ha[1]}`;
  const c0 = [el[0] + (ha[0] - el[0]) * 0.72, el[1] + (ha[1] - el[1]) * 0.72], c1 = [el[0] + (ha[0] - el[0]) * 0.88, el[1] + (ha[1] - el[1]) * 0.88];
  const ang = Math.atan2(ha[1] - el[1], ha[0] - el[0]) * 57.3;
  return <g>
    <path d={d} fill="none" stroke={OL} strokeWidth={62 * w} strokeLinecap="round" strokeLinejoin="round" />
    <path d={d} fill="none" stroke={`url(#ro${who})`} strokeWidth={54 * w} strokeLinecap="round" strokeLinejoin="round" />
    <path d={d} transform={`translate(${s * 9} 4)`} fill="none" stroke="#000" strokeOpacity="0.16" strokeWidth={16 * w} strokeLinecap="round" strokeLinejoin="round" />
    <path d={d} transform={`translate(${-s * 12} -2)`} fill="none" stroke="#FFFFFF" strokeOpacity="0.28" strokeWidth={8 * w} strokeLinecap="round" strokeLinejoin="round" />
    <path d={`M${el[0] - 14} ${el[1] - 4} q14 10 28 2`} fill="none" stroke={p.ropaS} strokeWidth="3" opacity="0.8" />
    <path d={`M${c0[0]} ${c0[1]} L${c1[0]} ${c1[1]}`} stroke={OL} strokeWidth={64 * w} strokeLinecap="butt" />
    <path d={`M${c0[0]} ${c0[1]} L${c1[0]} ${c1[1]}`} stroke={p.ropaS} strokeWidth={56 * w} strokeLinecap="butt" />
    <Mano x={ha[0]} y={ha[1]} ang={ang} abierta={rot} sc={FEM(who) ? 0.8 : 1} />
  </g>;
};

const TORS = 'M-58 -432 Q-112 -430 -120 -396 Q-118 -344 -62 -294 Q-54 -262 -86 -228 Q-96 -206 -80 -202 L80 -202 Q96 -206 86 -228 Q54 -262 62 -294 Q118 -344 120 -396 Q112 -430 58 -432Z';
const TOR = 'M-58 -432 Q-112 -430 -122 -396 L-126 -224 Q-126 -204 -106 -202 L106 -202 Q126 -204 126 -224 L122 -396 Q112 -430 58 -432Z';
const Cuerpo = ({ who, exp, t, look, habla, pose = 'abajo', poseB, k = 0 }) => {
  const p = PJ[who];
  const resp = Math.sin(t * 2.2) * 3;
  const TT = FEM(who) ? TORS : TOR;
  const tilt = Math.sin(t * 1.7 + (who === 'S' ? 1 : 0)) * 1.6 + (habla ? Math.sin(t * 7.5) * 1.4 : 0);
  const pfin = poseB || pose;
  const wave = pfin === 'saluda' ? Math.sin(t * 10) * 16 : pfin === 'arriba' ? Math.sin(t * 9) * 10 : Math.sin(t * 1.3) * 3;
  const A = POSE[pose], B = POSE[poseB || pose], kk = k * k * (3 - 2 * k);
  const bz = A.map((a, i) => { const [ex, ey, hx, hy] = a.map((v, j) => v + (B[i][j] - v) * kk); const fx = FEM(who) ? 0.88 : 1; return { el: [ex * fx, ey + resp * 0.3], ha: [fx * hx + (i ? wave * 0.4 * kk : 0), hy + (i ? wave * (poseB ? kk : 1) : 0) + resp * 0.3] }; });
  const pf = kk > 0.5 ? (poseB || pose) : pose;
  const abierta = pf === 'saluda' || pf === 'arriba' || pf === 'cara';
  return <g><ellipse cx="0" cy="8" rx="118" ry="17" fill="#000" opacity="0.24" /><g filter="url(#rim3)">
    <g transform={FEM(who) ? 'scale(0.72 1)' : undefined}>{[-1, 1].map((s) => <g key={s}>
      <path d={`M${s * 66} -210 Q${s * 68} -120 ${s * 60} -40 L${s * 4} -40 Q${s * 2} -120 ${s * 3} -210Z`} fill={`url(#je${who})`} stroke={OL} strokeWidth="3.8" strokeLinejoin="round" />
      <path d={`M${s * 66} -210 Q${s * 68} -120 ${s * 60} -40 L${s * 4} -40 Q${s * 2} -120 ${s * 3} -210Z`} fill="url(#cil)" />
      <path d={`M${s * 40} -196 Q${s * 42} -120 ${s * 38} -58`} fill="none" stroke={p.jean} strokeWidth="2.6" opacity="0.8" />
      <path d={`M${s * 18} -150 Q${s * 30} -144 ${s * 46} -150`} fill="none" stroke={p.jean} strokeWidth="2.4" opacity="0.7" />
      <path d={`M${s * 3} -60 L${s * 62} -60 L${s * 61} -40 L${s * 4} -40Z`} fill={p.jeanL} stroke={OL} strokeWidth="3.4" />
      <path d={`M${s * -2} -44 Q${s * -6} 8 ${s * 40} 8 Q${s * 80} 8 ${s * 78} -14 Q${s * 74} -46 ${s * 40} -48 Q${s * 10} -50 ${s * -2} -44Z`} fill={p.zap} stroke={OL} strokeWidth="3.8" strokeLinejoin="round" />
      <path d={`M${s * -3} -6 Q${s * 40} 2 ${s * 78} -8`} fill="none" stroke={!FEM(who) ? '#C9CEDC' : '#1E1620'} strokeWidth="5" />
      <path d={`M${s * 14} -40 Q${s * 30} -46 ${s * 50} -40`} fill="none" stroke="#FFFFFF" strokeWidth="4" strokeLinecap="round" opacity="0.6" />
    </g>)}</g>
    <g transform={`translate(0 ${-560 + resp * -0.2}) scale(1.2) rotate(${tilt} 0 100)`}><Cabeza who={who} capa="atras" t={t} /></g>
    <g transform={`translate(0 ${resp * 0.3})${FEM(who) ? ' scale(0.72 1)' : ''}`}>
      {!FEM(who) && <path d="M-92 -426 Q-100 -472 -42 -478 L42 -478 Q100 -472 92 -426 Q48 -444 0 -444 Q-48 -444 -92 -426Z" fill={p.ropaS} stroke={OL} strokeWidth="3.8" strokeLinejoin="round" />}
      <path d="M-17 -452 L-17 -424 L17 -424 L17 -452Z" fill="url(#pielG)" stroke={OL} strokeWidth="3.4" />
      <path d={TT} fill={!FEM(who) ? `url(#ro${who})` : p.blusa} stroke={OL} strokeWidth="4" strokeLinejoin="round" />
      {!FEM(who) ? <g>
        <path d="M-30 -432 Q0 -414 30 -432 L28 -420 Q0 -402 -28 -420Z" fill={p.ropaS} stroke={OL} strokeWidth="3.2" strokeLinejoin="round" />
        <path d="M-14 -414 L-18 -352 M14 -414 L18 -352" stroke="#FFFFFF" strokeWidth="5.5" strokeLinecap="round" />
        <rect x="-23" y="-356" width="9" height="13" rx="2" fill="#B7BCCB" stroke={OL} strokeWidth="2.2" /><rect x="14" y="-356" width="9" height="13" rx="2" fill="#B7BCCB" stroke={OL} strokeWidth="2.2" />
        {who === 'X' ? <text x="0" y="-306" textAnchor="middle" fontFamily={TIT3} fontSize="62" fill="#1C7A3D" stroke={OL} strokeWidth="2.2">?</text>
          : who === 'K' ? <path d="M-34 -352 L34 -352 L34 -320 L-34 -320Z" fill="#FFFFFF" opacity="0.9" stroke={OL} strokeWidth="2.4" />
          : <path transform="translate(0 -330)" d="M0 -22 L6 -7 L22 -7 L9 3 L14 19 L0 9 L-14 19 L-9 3 L-22 -7 L-6 -7Z" fill="#FFE07A" stroke={OL} strokeWidth="2.4" />}
        <path d="M-72 -296 Q0 -302 72 -296 L84 -236 Q0 -230 -84 -236Z" fill={p.ropa} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
        <path d="M-64 -290 Q0 -296 64 -290 L74 -242 Q0 -236 -74 -242Z" fill="none" stroke="#E9FFF0" strokeWidth="2.4" strokeDasharray="8 6" opacity="0.8" />
        <path d="M-72 -296 Q-58 -270 -84 -236 M72 -296 Q58 -270 84 -236" fill="none" stroke={p.ropaS} strokeWidth="3.2" />
        <path d="M-108 -380 Q-96 -360 -92 -330 M108 -380 Q96 -360 92 -330 M-40 -260 Q-20 -250 0 -256" fill="none" stroke={p.ropaS} strokeWidth="2.6" opacity="0.7" />
      </g> : <g>
        <path d="M-30 -432 Q0 -404 30 -432" fill="none" stroke={OL} strokeWidth="3.2" />
        <path d="M-58 -432 Q-112 -430 -120 -396 Q-118 -344 -62 -294 Q-54 -262 -86 -228 Q-96 -206 -80 -202 L-44 -202 L-34 -330 L-46 -426Z" fill={`url(#ro${who})`} stroke={OL} strokeWidth="3.8" strokeLinejoin="round" />
        <path d="M58 -432 Q112 -430 120 -396 Q118 -344 62 -294 Q54 -262 86 -228 Q96 -206 80 -202 L44 -202 L34 -330 L46 -426Z" fill={`url(#ro${who})`} stroke={OL} strokeWidth="3.8" strokeLinejoin="round" />
        <path d="M-46 -426 L-28 -384 L-42 -374 M46 -426 L28 -384 L42 -374" fill="none" stroke={OL} strokeWidth="3.2" strokeLinejoin="round" />
        <path d="M-64 -300 L-50 -298 M50 -298 L64 -300" stroke={p.ropaS} strokeWidth="3.4" />
        <circle cx="-38" cy="-296" r="5.5" fill="#F4E9FF" stroke={OL} strokeWidth="2.2" /><circle cx="-39" cy="-260" r="5.5" fill="#F4E9FF" stroke={OL} strokeWidth="2.2" />
      </g>}
      <path d={TT} fill="url(#cil)" opacity="0.85" /><path d={TT} fill="url(#caidaV)" />
      {FEM(who) ? <path d="M-82 -232 L82 -232 L90 -220 Q94 -202 80 -202 L-80 -202 Q-94 -202 -90 -220Z" fill={p.ropaS} stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
      : <path d="M-126 -230 L126 -230 L126 -222 Q126 -202 106 -202 L-106 -202 Q-126 -202 -126 -222Z" fill={p.ropaS} stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />}
      {Array.from({ length: 21 }).map((_, i) => { const r0 = FEM(who) ? -80 : -114, st = FEM(who) ? 8 : 11.4; return <path key={i} d={`M${r0 + i * st} -226 L${r0 + i * st} -206`} stroke={!FEM(who) ? p.ropaS : '#6A50AA'} strokeWidth="2" opacity="0.7" />; })}
      {pose === 'celu' && <g transform="translate(0 -350) rotate(-4)"><rect x="-40" y="-70" width="80" height="140" rx="14" fill="#23252F" stroke={OL} strokeWidth="4" /><rect x="-31" y="-58" width="62" height="116" rx="8" fill="#BFE6FF" /><path d="M-24 -52 L-6 -52 L-24 -12Z" fill="#FFF" opacity="0.4" /></g>}
    </g>
    {bz.map((b, i) => <Brazo key={i} s={i ? 1 : -1} sh={[(i ? 104 : -104) * (FEM(who) ? 0.72 : 1), -402]} el={b.el} ha={b.ha} who={who} rot={abierta} />)}
    <g transform={`translate(0 ${-560 + resp * -0.2}) scale(1.2) rotate(${tilt} 0 100)`}><Cabeza who={who} exp={exp} t={t} look={look} habla={habla} capa="frente" /></g>
    <Gloss x={-80} y={-780} w={170} h={320} o={0.22} />
    {pf === 'cara' && bz.map((b, i) => <Mano key={i} x={b.ha[0]} y={b.ha[1]} ang={i ? -60 : -120} abierta sc={FEM(who) ? 0.8 : 1} />)}
  </g></g>;
};

// Brillo de plástico en diagonal (el sello del estilo nuevo de MasterBlox).
const Gloss = ({ x, y, w = 160, h = 160, o = 0.32 }) => <g transform={`translate(${x} ${y})`} opacity={o} style={{ mixBlendMode: 'screen' }}>
  <path d={`M${w * 0.15} 0 L${w * 0.32} 0 L${w * -0.05} ${h} L${w * -0.22} ${h}Z`} fill="#FFFFFF" />
  <path d={`M${w * 0.42} 0 L${w * 0.5} 0 L${w * 0.13} ${h} L${w * 0.05} ${h}Z`} fill="#FFFFFF" />
</g>;
const Destellos = ({ t }) => <g style={{ mixBlendMode: 'screen' }}>{[0, 1].map((i) => { const x = ((t * 60 + i * 900) % 2600) - 400;
  return <path key={i} d={`M${x} -40 L${x + 160} -40 L${x - 340} ${H + 40} L${x - 500} ${H + 40}Z`} fill="#FFFFFF" opacity="0.07" />; })}</g>;
const Etiqueta = ({ txt, x, y, t, fx, fy }) => { const s = pop(t); const w = txt.length * 16 + 44; return <g transform={`translate(${x} ${y}) scale(${s})`}>
  {fx !== undefined && <path d={`M0 30 Q${fx * 0.2} ${fy * 0.6} ${fx} ${fy}`} fill="none" stroke={INK} strokeWidth="13" strokeLinecap="round" />}
  {fx !== undefined && <path d={`M0 30 Q${fx * 0.2} ${fy * 0.6} ${fx} ${fy}`} fill="none" stroke="#FFD23F" strokeWidth="6" strokeLinecap="round" />}
  {fx !== undefined && <path transform={`translate(${fx} ${fy}) rotate(${Math.atan2(fy - fy * 0.6, fx - fx * 0.2) * 57.3})`} d="M4 0 L-26 -16 L-26 16Z" fill="#FFD23F" stroke={INK} strokeWidth="5" strokeLinejoin="round" />}
  <rect x={-w / 2} y="-32" width={w} height="64" rx="14" fill="#FFD23F" stroke={INK} strokeWidth="6" />
  <text textAnchor="middle" y="12" fontFamily={TIT3} fontSize="34" fill={INK}>{txt}</text></g>; };
const Titulo = ({ txt, t, y = 160, c = '#86F25E' }) => { const s = pop(t); return <g transform={`translate(960 ${y}) scale(${s}) rotate(-3)`}>
  <text textAnchor="middle" fontFamily={TIT3} fontSize="140" fill={c} stroke={INK} strokeWidth="18" paintOrder="stroke" strokeLinejoin="round">{txt}</text></g>; };
const Defs3 = () => <defs><filter id="rim3" x="-20%" y="-20%" width="140%" height="140%">
  <feMorphology in="SourceAlpha" operator="dilate" radius="4" result="d" /><feGaussianBlur in="d" stdDeviation="2" result="ds" />
  <feFlood floodColor="#FFF1E8" floodOpacity="0.92" /><feComposite in2="ds" operator="in" result="b" />
  <feGaussianBlur in="d" stdDeviation="11" result="g" /><feFlood floodColor="#FFE3D6" floodOpacity="0.4" /><feComposite in2="g" operator="in" result="h" />
  <feMerge><feMergeNode in="h" /><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter></defs>;

// ---------- Post: luz de escena, viñeta y grano ----------
const Luz = ({ tinte, op = 0.5, glows = [] }) => (
  <g>
    {tinte && <rect width={W} height={H} fill={tinte} opacity={op} style={{ mixBlendMode: 'multiply' }} />}
    {glows.map((g, i) => <g key={i}>
      <defs><radialGradient id={`gl${i}${g.c.slice(1)}`}><stop offset="0" stopColor={g.c} stopOpacity={g.o || 0.8} /><stop offset="1" stopColor={g.c} stopOpacity="0" /></radialGradient></defs>
      <circle cx={g.x} cy={g.y} r={g.r} fill={`url(#gl${i}${g.c.slice(1)})`} style={{ mixBlendMode: 'screen' }} />
    </g>)}
  </g>
);
const Vineta = ({ o = 0.6 }) => <g><defs><radialGradient id="vin" cx="0.5" cy="0.5" r="0.75"><stop offset="0.55" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#05030D" stopOpacity={o} /></radialGradient></defs><rect width={W} height={H} fill="url(#vin)" /></g>;
const Grano = ({ f }) => <g><defs><filter id="grn"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed={f % 7} /><feColorMatrix values="0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0.06 0" /></filter></defs><rect width={W} height={H} filter="url(#grn)" /></g>;
const Particulas = ({ t, n = 40, c = '#FFFFFF', y0 = 0, y1 = H, sube = 30 }) => <g>{Array.from({ length: n }).map((_, i) => {
  const x = rnd(i) * W, y = y0 + ((rnd(i + 50) * (y1 - y0) - t * sube * (0.4 + rnd(i + 9))) % (y1 - y0) + (y1 - y0)) % (y1 - y0);
  const tw = 0.35 + 0.65 * Math.abs(Math.sin(t * (1 + rnd(i + 3) * 2) + i));
  return <circle key={i} cx={x} cy={y} r={1.5 + rnd(i + 7) * 3.5} fill={c} opacity={tw * 0.7} />;
})}</g>;

// ---------- Textos ----------
const Rotulo = ({ txt, t }) => { const a = ez(t / 0.3); return <g opacity={a} transform={`translate(${44 - (1 - a) * 30} ${H - 110})`}>
  <rect width={txt.length * 17 + 44} height="54" rx="12" fill="#0C0A16" opacity="0.72" />
  <rect x="14" y="17" width="6" height="20" rx="3" fill="#FFD23F" />
  <text x="32" y="36" fontFamily={FONT} fontWeight="800" fontSize="26" letterSpacing="2" fill="#FFFFFF">{txt}</text></g>; };
const Palabra = ({ txt, t, y = 900, c = '#FFD23F' }) => { const s = pop(t); return <g transform={`translate(960 ${y}) scale(${s})`}>
  <text textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="128" fill={c} stroke={INK} strokeWidth="18" paintOrder="stroke" strokeLinejoin="round">{txt}</text></g>; };
const Sub = ({ txt, clave = [] }) => <text x="960" y="1030" textAnchor="middle" fontFamily={FONT} fontWeight="800" fontSize="44" fill="#FFFFFF" stroke="#0C0A16" strokeWidth="9" paintOrder="stroke" strokeLinejoin="round">
  {txt.split(' ').map((w, i) => <tspan key={i} fill={clave.includes(w) ? '#FFD23F' : '#FFFFFF'}>{w + ' '}</tspan>)}</text>;

// ---------- Decorados (en perspectiva, de borde a borde) ----------
const PF = 720; // línea del piso en la pared del fondo
const Cuarto = ({ t, noche }) => {
  const pared = noche ? '#5C6FB8' : '#A9C3EE', lado = noche ? '#4A5CA3' : '#93B0E2', piso = noche ? '#6B4E3A' : '#B58A62';
  return (
    <g>
      <rect x="0" y="-20" width={W} height={H + 40} fill={pared} />
      <path d={`M0 -20 L360 -20 L360 ${PF} L0 ${H + 20}Z`} fill={lado} />
      <path d={`M1920 -20 L1560 -20 L1560 ${PF} L1920 ${H + 20}Z`} fill={lado} />
      <path d={`M0 ${H + 20} L360 ${PF} L1560 ${PF} L1920 ${H + 20}Z`} fill={piso} />
      {Array.from({ length: 11 }).map((_, i) => { const xb = 360 + i * 120, xf = -300 + i * 252; return <path key={i} d={`M${xb} ${PF} L${xf} ${H + 20}`} stroke="#000" strokeOpacity="0.14" strokeWidth="3" />; })}
      <path d={`M360 ${PF} L1560 ${PF}`} stroke="#000" strokeOpacity="0.25" strokeWidth="6" />
      <path d={`M360 -20 L360 ${PF} M1560 -20 L1560 ${PF}`} stroke="#000" strokeOpacity="0.18" strokeWidth="4" />
      <g transform="translate(560 150)">
        <rect width="320" height="300" rx="8" fill={noche ? '#1B2552' : '#CDEBFF'} stroke="#F6F2EA" strokeWidth="16" />
        {noche ? <g><circle cx="230" cy="80" r="40" fill="#FFF6D6" /><circle cx="246" cy="70" r="36" fill="#1B2552" opacity="0.25" />
          {Array.from({ length: 12 }).map((_, i) => <circle key={i} cx={20 + rnd(i) * 280} cy={20 + rnd(i + 30) * 260} r={1.5 + rnd(i + 4) * 2} fill="#FFF" opacity={0.4 + 0.6 * Math.abs(Math.sin(t * 2 + i))} />)}</g>
          : <g><circle cx="240" cy="70" r="44" fill="#FFF3B0" /><path d="M0 230 Q80 190 160 220 Q240 190 320 230 L320 300 L0 300Z" fill="#7CC97A" /></g>}
        <path d="M160 0 L160 300 M0 150 L320 150" stroke="#F6F2EA" strokeWidth="10" />
        {[-1, 1].map((s) => { const sw = Math.sin(t * 1.4 + s) * 6; return <path key={s} d={s < 0 ? `M-50 -30 L70 -30 Q${40 + sw} 150 ${60 + sw} 340 L-50 340Z` : `M370 -30 L250 -30 Q${280 + sw} 150 ${260 + sw} 340 L370 340Z`} fill="#3E5FA8" stroke={INK} strokeWidth="5" />; })}
        <rect x="-70" y="-46" width="460" height="20" rx="10" fill="#C9A36A" stroke={INK} strokeWidth="4" />
      </g>
      <g transform="translate(980 150)"><rect width="140" height="190" rx="6" fill="#26326E" stroke="#F6F2EA" strokeWidth="8" />
        <path d="M70 40 Q96 80 88 130 L52 130 Q44 80 70 40Z" fill="#FF6B4A" /><path d="M58 130 L70 160 L82 130Z" fill="#FFD23F" /><circle cx="70" cy="90" r="11" fill="#9AD8FF" /></g>
      <g transform="translate(1200 300)"><rect width="300" height="16" fill="#8A5A36" />
        {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={14 + i * 26} y={-70 + (i % 3) * 8} width="22" height={70 - (i % 3) * 8} fill={['#E8574A', '#3FA9F5', '#FFC83D', '#7B61FF', '#2BBF7A', '#FF8AB0'][i]} stroke={INK} strokeWidth="3" />)}
        <circle cx="240" cy="-26" r="24" fill="#F6F2EA" stroke={INK} strokeWidth="4" /></g>
      <g transform="translate(1010 560)"><rect width="150" height="190" rx="8" fill="#7A4E30" stroke={INK} strokeWidth="6" />
        <rect x="16" y="40" width="118" height="56" rx="6" fill="#8E603C" stroke={INK} strokeWidth="4" /><circle cx="75" cy="68" r="6" fill="#E6C08A" />
        <rect x="58" y="-90" width="34" height="90" fill="#3D6FD9" stroke={INK} strokeWidth="5" />
        <path d="M18 -90 L132 -90 L110 -170 L40 -170Z" fill="#FFE3A8" stroke={INK} strokeWidth="5" />
        <rect x="96" y="-24" width="54" height="26" rx="4" fill="#1A1A22" /><text x="123" y="-4" textAnchor="middle" fontFamily={FONT} fontWeight="800" fontSize="18" fill="#FF5A5A">23:47</text></g>
      <g>
        <path d={`M1180 440 L1560 440 L1560 ${PF + 10} L1180 ${PF + 10}Z`} fill="#7A4E30" stroke={INK} strokeWidth="7" />
        <path d="M1200 462 L1540 462" stroke="#8E603C" strokeWidth="10" />
        <path d={`M1150 ${PF - 70} L1590 ${PF - 70} L1880 960 L1060 960Z`} fill="#F4F1FA" stroke={INK} strokeWidth="7" strokeLinejoin="round" />
        <path d="M1060 960 L1880 960 L1880 1000 L1060 1000Z" fill="#6E4A2E" stroke={INK} strokeWidth="6" />
      </g>
      <path d="M420 1000 L560 800 L960 800 L900 1000Z" fill="#D9D1EE" stroke={INK} strokeWidth="5" strokeLinejoin="round" />
      {[1, 2, 3].map((i) => <path key={i} d={`M${420 + i * 120} 1000 L${560 + i * 100} 800`} stroke="#6F86CF" strokeWidth="16" />)}
    </g>
  );
};

const Salon = ({ t }) => (
  <g>
    <rect x="0" y="-20" width={W} height="560" fill="#F4E6C6" />
    <rect x="0" y="540" width={W} height="200" fill="#5FB3A8" />
    <path d="M0 540 L1920 540" stroke="#3E8F86" strokeWidth="12" />
    <path d={`M0 740 L1920 740 L1920 ${H + 20} L0 ${H + 20}Z`} fill="#C8B39A" />
    {Array.from({ length: 13 }).map((_, i) => <path key={i} d={`M${i * 160} 740 L${(i - 6) * 300 + 960} ${H + 20}`} stroke="#000" strokeOpacity="0.1" strokeWidth="3" />)}
    <path d="M0 860 L1920 860 M0 990 L1920 990" stroke="#000" strokeOpacity="0.08" strokeWidth="3" />
    <g transform="translate(330 120)"><rect width="900" height="380" rx="10" fill="#2F5D46" stroke="#7A4E30" strokeWidth="22" />
      <text x="70" y="110" fontFamily={FONT} fontStyle="italic" fontWeight="500" fontSize="56" fill="#EAF2E6" opacity="0.92">Matemáticas</text>
      <text x="90" y="210" fontFamily={FONT} fontStyle="italic" fontWeight="500" fontSize="64" fill="#EAF2E6" opacity="0.85">x² + y² = r²</text>
      <circle cx="720" cy="210" r="90" fill="none" stroke="#EAF2E6" strokeWidth="5" opacity="0.7" />
      <rect x="60" y="356" width="160" height="16" rx="6" fill="#B9A07E" /><rect x="90" y="346" width="36" height="12" fill="#FFF" /></g>
    <g transform="translate(60 160)"><rect width="200" height="150" rx="6" fill="#C9965E" stroke="#7A4E30" strokeWidth="10" />
      <rect x="20" y="18" width="60" height="70" fill="#FFF3A8" transform="rotate(-5 50 50)" /><rect x="100" y="30" width="70" height="56" fill="#A8E1FF" transform="rotate(4 130 60)" /><circle cx="50" cy="22" r="6" fill="#E8574A" /></g>
    <g transform="translate(160 540)"><path d="M-40 0 L40 0 L30 70 L-30 70Z" fill="#E07A4A" stroke={INK} strokeWidth="5" />
      {[-50, -20, 10, 40].map((a, i) => <path key={i} d={`M0 0 Q${a} -60 ${a * 1.6} -110`} fill="none" stroke="#3FA65A" strokeWidth="16" strokeLinecap="round" />)}</g>
    {[0, 1].map((i) => <g key={i} transform={`translate(${1360 + i * 270} 120)`}><rect width="220" height="320" rx="6" fill="#BFE7FF" stroke="#F8F4EA" strokeWidth="14" />
      <path d="M0 250 Q60 210 110 236 Q170 200 220 240 L220 320 L0 320Z" fill="#88CF7E" /><path d="M110 0 L110 320 M0 160 L220 160" stroke="#F8F4EA" strokeWidth="8" /></g>)}
    <g transform="translate(1250 70)"><circle r="50" fill="#FFFFFF" stroke="#2A2A33" strokeWidth="8" /><path d={`M0 0 L0 -32 M0 0 L${22 * Math.cos(t * 0.3)} ${22 * Math.sin(t * 0.3)}`} stroke="#2A2A33" strokeWidth="6" strokeLinecap="round" /></g>
  </g>
);

const Pupitre = ({ x, y, s = 1 }) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <path d="M-230 0 L230 0 L260 40 L-260 40Z" fill="#D9A766" stroke={INK} strokeWidth="6" strokeLinejoin="round" />
  <rect x="-250" y="40" width="500" height="150" fill="#9C6B3E" stroke={INK} strokeWidth="6" />
  <path d="M-230 70 L230 70" stroke="#000" strokeOpacity="0.15" strokeWidth="6" />
  <rect x="-120" y="-14" width="150" height="16" rx="3" fill="#FFFFFF" stroke={INK} strokeWidth="3" transform="rotate(-4)" />
</g>;

const Rayos = ({ t, x = 1500 }) => <g style={{ mixBlendMode: 'screen' }}>{[0, 1, 2, 3].map((i) => {
  const o = 0.16 + 0.06 * Math.sin(t * 0.8 + i);
  return <path key={i} d={`M${x + i * 140} -40 L${x + 90 + i * 140} -40 L${x - 700 + i * 160} ${H + 40} L${x - 900 + i * 160} ${H + 40}Z`} fill="#FFE9A8" opacity={o} />;
})}</g>;

// ---------- Tomas N3 (cortes rápidos: 6 tomas de 2 s, cada una con golpe de zoom al entrar) ----------
const DUR3 = 120;
const Cam3 = ({ f, cx = 960, cy = 540, z = 1.04, children }) => { const k = f < 8 ? 1.1 - 0.1 * ez(f / 8) : 1 + (z - 1) * ez((f - 8) / (DUR3 - 8));
  return <g transform={`translate(${cx} ${cy}) scale(${k}) translate(${-cx} ${-cy})`}>{children}</g>; };
const A1 = ({ f }) => { const t = f / FPS; return <g><Cam3 f={f} cx={1000} cy={600}>
  <Cuarto t={t} noche />
  <path d="M1150 650 Q1370 610 1590 650 L1600 700 L1140 700Z" fill="#F4F1FA" stroke={INK} strokeWidth="6" />
  <path d="M1120 720 Q1380 680 1640 720 L1880 960 L1060 960Z" fill="#2FA79A" stroke={INK} strokeWidth="7" strokeLinejoin="round" />
  <path d="M1140 800 Q1400 760 1720 810" fill="none" stroke="#1F7F75" strokeWidth="8" strokeLinecap="round" />
  <g transform="translate(860 960) scale(0.92)"><Cuerpo who="X" exp="nervioso" t={t} look={0.5} pose="celu" id="a1x" rim="#9FC0FF" /></g>
  <Gloss x={820} y={330} w={170} h={150} />
</Cam3>
  <Luz tinte="#2A3C8C" op={0.42} glows={[{ x: 1085, y: 430, r: 330, c: '#FFC46B', o: 0.6 }, { x: 860, y: 640, r: 160, c: '#9FDCFF', o: 0.6 }]} />
  <Destellos t={t} /><Vineta o={0.6} /><Rotulo txt="CUARTO DE XENO · 11:47 P. M." t={t} /></g>; };
const A2 = ({ f }) => { const t = f / FPS; return <g>
  <g style={{ filter: 'blur(6px)' }}><g transform="translate(-600 -260) scale(1.6)"><Cuarto t={t} noche /></g></g>
  <Luz tinte="#2A3C8C" op={0.42} />
  <Cam3 f={f} cy={420}><g transform="translate(960 2060) scale(2.45)"><Cuerpo who="X" exp="sorprendido" t={t} look={0.2} habla id="a2x" rim="#9FC0FF" /></g>
    <Gloss x={880} y={20} w={260} h={260} o={0.28} /></Cam3>
  <Destellos t={t} /><Vineta o={0.55} /><Sub txt="Y entonces su mensaje llegó." clave={['mensaje']} /></g>; };
const A3 = ({ f }) => { const t = f / FPS; const bb = [{ at: 0.15, yo: false, txt: '¿Me estabas pensando?' }, { at: 0.7, yo: true, txt: '¿¿QUÉ?? no' }, { at: 1.25, yo: false, txt: 'Te escuché. Clarito.' }];
  return <g><defs><radialGradient id="void3" cx="0.5" cy="0.45" r="0.8"><stop offset="0" stopColor="#2F6FB8" /><stop offset="1" stopColor="#0E1D44" /></radialGradient></defs>
  <rect width={W} height={H} fill="url(#void3)" /><Particulas t={t} n={60} c="#FFFFFF" sube={-40} />
  <Cam3 f={f}><g transform={`translate(960 560) rotate(-4)`}>
    <rect x="-250" y="-470" width="500" height="940" rx="60" fill="#22202C" stroke={INK} strokeWidth="8" />
    <rect x="-226" y="-446" width="452" height="892" rx="42" fill="#F2EEF9" />
    <path d="M-226 -404 Q-226 -446 -184 -446 L184 -446 Q226 -446 226 -404 L226 -326 L-226 -326Z" fill="#7C5BD6" />
    <g transform="translate(-160 -386) scale(0.22)"><Cabeza who="S" exp="sonrisa" t={t} id="a3s" /></g>
    <text x="-110" y="-392" fontFamily={TIT3} fontSize="36" fill="#FFF">Sofía</text>
    {bb.map((b, i) => { const a = pop(t - b.at, 0.25); if (a <= 0) return null; const w = b.txt.length * 17 + 50, x = b.yo ? 200 - w : -200;
      return <g key={i} transform={`translate(${x + (b.yo ? w : 0)} ${-250 + i * 124}) scale(${a}) translate(${b.yo ? -w : 0} 0)`}>
        <rect width={w} height="86" rx="28" fill={b.yo ? '#5FD38D' : '#FFFFFF'} stroke={INK} strokeWidth="4" />
        <text x="25" y="56" fontFamily={TXT3} fontWeight="700" fontSize="31" fill={INK}>{b.txt}</text></g>; })}
    <Gloss x={-200} y={-460} w={420} h={900} o={0.18} />
  </g></Cam3><Vineta o={0.5} /></g>; };
const A4 = ({ f }) => { const t = f / FPS; return <g><Cam3 f={f} cy={620}>
  <Salon t={t} />
  <g transform="translate(740 1130) scale(1.15)"><Cuerpo who="X" exp="nervioso" t={t} look={0.9} id="a4x" rim="#FFE29A" /></g>
  <g transform="translate(1180 1130) scale(1.15)"><Cuerpo who="S" exp="sonrisa" t={t} look={-0.9} pose="saluda" id="a4s" rim="#FFE29A" /></g>
</Cam3><Rayos t={t} x={1600} /><Destellos t={t} /><Vineta o={0.4} />
  <Etiqueta txt="TU CRUSH" x={1520} y={250} t={t - 0.25} fx={-190} fy={120} />
  <Rotulo txt="MARTES · CLASE DE MATE" t={t} /></g>; };
const A5 = ({ f }) => { const t = f / FPS; return <g>
  <g style={{ filter: 'blur(6px)' }}><g transform="translate(-900 -300) scale(1.7)"><Salon t={t} /></g></g>
  <Cam3 f={f} cy={420}><g transform="translate(960 1900) scale(2.6)"><Cuerpo who="S" exp="enamorado" t={t} look={-0.3} id="a5s" rim="#FFE29A" /></g>
    <Gloss x={860} y={10} w={280} h={300} o={0.25} /></Cam3>
  <Rayos t={t} x={1700} /><Vineta o={0.45} /><Sub txt="Ella también lo pensaba." clave={['también']} /></g>; };
const A6 = ({ f }) => { const t = f / FPS; return <g><Cam3 f={f} cy={560} z={1.06}>
  <Salon t={t} />
  <g transform="translate(760 1250) scale(1.3)"><Cuerpo who="X" exp="avergonzado" t={t} look={0.8} pose="cara" id="a6x" rim="#FFE29A" /></g>
  <g transform="translate(1160 1250) scale(1.3)"><Cuerpo who="S" exp="feliz" t={t} look={-0.8} pose="arriba" id="a6s" rim="#FFE29A" /></g>
</Cam3><Rayos t={t} x={1600} /><Destellos t={t} /><Vineta o={0.4} /><Titulo txt="¡TE ESCUCHÓ!" t={t - 0.2} y={130} /></g>; };

const TOMAS3 = [A1, A2, A3, A4, A5, A6];
const Demo3 = () => {
  const f = useCurrentFrame();
  const i = Math.min(TOMAS3.length - 1, Math.floor(f / DUR3));
  const T = TOMAS3[i];
  return <AbsoluteFill style={{ background: '#000' }}>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}><Defs3 /><DefsPJ />
      <g id="esc3"><T f={f - i * DUR3} /></g>
      <defs><filter id="bloom3" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="16" /><feComponentTransfer><feFuncR type="linear" slope="1.4" intercept="-0.4" /><feFuncG type="linear" slope="1.4" intercept="-0.4" /><feFuncB type="linear" slope="1.4" intercept="-0.4" /></feComponentTransfer></filter></defs>
      <use href="#esc3" filter="url(#bloom3)" opacity="0.3" style={{ mixBlendMode: 'screen' }} />
      <Grano f={f} />
    </svg>
  </AbsoluteFill>;
};

// ---------- Sala navideña (ficha de estilo de la referencia, 19 dic) ----------
const Regalo = ({ x, y, w, h, c, cs, cinta = '#F2E6C9', moño = '#F2E6C9' }) => <g transform={`translate(${x} ${y})`}>
  <rect x={-w / 2} y={-h} width={w} height={h} rx="6" fill={c} stroke={OL} strokeWidth="3.5" />
  <rect x={w * 0.12} y={-h} width={w * 0.38} height={h} fill={cs} opacity="0.35" />
  <rect x={-w / 2 - 6} y={-h - 16} width={w + 12} height="24" rx="5" fill={c} stroke={OL} strokeWidth="3.5" />
  <rect x="-10" y={-h - 16} width="20" height={h + 16} fill={cinta} stroke={OL} strokeWidth="2.5" />
  <path d={`M0 ${-h - 16} Q-44 ${-h - 60} -30 ${-h - 22} Z M0 ${-h - 16} Q44 ${-h - 60} 30 ${-h - 22} Z`} fill={moño} stroke={OL} strokeWidth="3" strokeLinejoin="round" />
  <circle cx="0" cy={-h - 18} r="8" fill={moño} stroke={OL} strokeWidth="3" />
  <path d={`M${-w / 2 + 8} ${-h + 10} L${-w / 2 + 22} ${-h + 10}`} stroke="#FFFFFF" strokeWidth="5" strokeLinecap="round" opacity="0.5" />
</g>;
const Arbol = ({ t }) => { const capas = [[260, 360, 420], [300, 270, 330], [340, 190, 240], [380, 110, 150]];
  return <g transform="translate(330 0)">
    <rect x="-22" y="700" width="44" height="70" fill="#6B3A22" stroke={OL} strokeWidth="3" />
    <defs><linearGradient id="arbG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#5CAE62" /><stop offset="0.6" stopColor="#3C8A48" /><stop offset="1" stopColor="#286636" /></linearGradient></defs>
    {[0, 1, 2, 3].map((i) => { const yb = 715 - i * 135, w = 470 - i * 95, h = 250; return <path key={i} d={`M0 ${yb - h} Q${w * 0.18} ${yb - h * 0.5} ${w / 2} ${yb} Q0 ${yb + 22} ${-w / 2} ${yb} Q${-w * 0.18} ${yb - h * 0.5} 0 ${yb - h}Z`} fill="url(#arbG)" stroke={OL} strokeWidth="3" strokeLinejoin="round" />; })}
    {[[-60, 640], [70, 620], [0, 560], [-90, 520], [90, 500], [-30, 450], [40, 400], [-50, 340], [30, 300], [0, 230], [-110, 660], [110, 650]].map(([x, y], i) => { const c = ['#E23043', '#F2C23C', '#4BA3E8', '#E86AC0', '#7ED957'][i % 5];
      return <g key={i}><circle cx={x} cy={y} r="15" fill={c} stroke={OL} strokeWidth="2.5" /><circle cx={x - 5} cy={y - 5} r="5" fill="#FFFFFF" opacity="0.8" /></g>; })}
    {[[690, 150], [540, 110], [390, 70]].map(([y, a], i) => <path key={i} d={`M${-a} ${y - 30} Q0 ${y + 10} ${a} ${y - 40}`} fill="none" stroke="#E9C254" strokeWidth="5" />)}
    {Array.from({ length: 16 }).map((_, i) => { const x = (rnd(i) - 0.5) * 230, y = 260 + rnd(i + 9) * 420, o = 0.5 + 0.5 * Math.sin(t * 3 + i * 1.7);
      return <g key={i}><circle cx={x} cy={y} r="20" fill="#FFE9A8" opacity={0.35 * o} style={{ mixBlendMode: 'screen' }} /><circle cx={x} cy={y} r="5" fill="#FFF6D0" /></g>; })}
    <path d="M0 168 L12 196 L42 198 L18 216 L26 246 L0 228 L-26 246 L-18 216 L-42 198 L-12 196Z" fill="#FFD84A" stroke={OL} strokeWidth="3" />
    <circle cx="0" cy="210" r="60" fill="#FFE58A" opacity="0.35" style={{ mixBlendMode: 'screen' }} />
  </g>; };
const SalaFondo = ({ t }) => <g>
  <defs><linearGradient id="salaP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#CC7442" /><stop offset="1" stopColor="#A2522F" /></linearGradient>
    <linearGradient id="salaPiso" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#8E4434" /><stop offset="1" stopColor="#5E2524" /></linearGradient>
    <linearGradient id="noche" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1A1F4E" /><stop offset="1" stopColor="#3A3F7A" /></linearGradient></defs>
  <rect width={W} height={H} fill="url(#salaP)" />
  {Array.from({ length: 42 }).map((_, i) => <rect key={i} x={i * 46} y="0" width="20" height="780" fill="#DE8A55" opacity="0.32" />)}
  <rect x="0" y="770" width={W} height="20" fill="#5A2A1E" />
  <rect x="0" y="780" width={W} height="300" fill="url(#salaPiso)" />
  {[820, 880, 960, 1060].map((y, i) => <path key={i} d={`M0 ${y} L1920 ${y}`} stroke="#3A1214" strokeWidth="3" opacity="0.6" />)}
  {Array.from({ length: 12 }).map((_, i) => <path key={i} d={`M${i * 180 + (i % 2) * 90} ${820 + (i % 3) * 60} l0 60`} stroke="#3A1214" strokeWidth="3" opacity="0.5" />)}
  <g transform="translate(760 0)">
    <rect width="420" height="270" fill="url(#noche)" stroke="#F4EEE6" strokeWidth="14" />
    {[[20, 150, 60], [90, 120, 50], [150, 170, 70], [230, 110, 60], [300, 150, 80], [370, 130, 50]].map(([x, y, w], i) => <g key={i}><rect x={x} y={y} width={w} height={270 - y} fill="#232861" />
      {Array.from({ length: 6 }).map((_, j) => <rect key={j} x={x + 8 + (j % 2) * (w / 2)} y={y + 14 + Math.floor(j / 2) * 30} width="10" height="12" fill="#F7D46A" opacity={0.6 + 0.4 * rnd(i * 7 + j)} />)}</g>)}
    {[[60, 50], [250, 40], [340, 70]].map(([x, y], i) => <g key={i} opacity="0.9"><ellipse cx={x} cy={y} rx="40" ry="12" fill="#C9CCF0" /><ellipse cx={x + 20} cy={y - 8} rx="24" ry="12" fill="#C9CCF0" /></g>)}
    {Array.from({ length: 20 }).map((_, i) => <circle key={i} cx={rnd(i) * 420} cy={(rnd(i + 3) * 270 + t * 30) % 270} r="2.5" fill="#FFFFFF" />)}
    <rect x="-10" y="250" width="440" height="26" rx="6" fill="#F4EEE6" stroke={OL} strokeWidth="3" />
    <path d="M0 255 Q100 240 210 256 Q320 238 420 255" fill="#FFFFFF" />
    <rect x="203" y="0" width="14" height="260" fill="#F4EEE6" />
  </g>
  {[-1, 1].map((sd) => <g key={sd}>
    <path d={sd < 0 ? `M700 0 L800 0 Q790 150 810 300 L700 300Z` : `M1240 0 L1140 0 Q1150 150 1130 300 L1240 300Z`} fill="#DF6657" stroke={OL} strokeWidth="3" />
    <path d={sd < 0 ? `M730 10 Q740 150 735 290` : `M1210 10 Q1200 150 1205 290`} fill="none" stroke="#B84A3F" strokeWidth="5" />
    <rect x={sd < 0 ? 710 : 1150} y="140" width="90" height="16" rx="8" fill="#E8B23C" stroke={OL} strokeWidth="2.5" />
  </g>)}
  <g transform="translate(1500 70)"><rect width="300" height="710" rx="6" fill="#2F4A3A" stroke={OL} strokeWidth="4" />
    <rect x="34" y="40" width="232" height="280" rx="6" fill="none" stroke="#25392D" strokeWidth="10" /><rect x="34" y="370" width="232" height="300" rx="6" fill="none" stroke="#25392D" strokeWidth="10" />
    <circle cx="150" cy="190" r="70" fill="none" stroke="#3E8A4A" strokeWidth="26" /><circle cx="150" cy="190" r="70" fill="none" stroke="#2A6A38" strokeWidth="26" strokeDasharray="6 14" />
    {[0, 1, 2, 3, 4, 5].map((i) => <circle key={i} cx={150 + 70 * Math.cos(i)} cy={190 + 70 * Math.sin(i)} r="9" fill={i % 2 ? '#E23043' : '#F2C23C'} />)}
    <path d="M150 260 Q120 290 110 270 Q130 252 150 260 Q170 252 190 270 Q180 290 150 260Z" fill="#E23043" stroke={OL} strokeWidth="3" />
    <rect x="40" y="420" width="20" height="50" rx="8" fill="#D9A441" stroke={OL} strokeWidth="2.5" /></g>
  <Arbol t={t} />
</g>;
const Sofa = () => <g>
  <defs><linearGradient id="sofaG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#5DA585" /><stop offset="1" stopColor="#3F7A60" /></linearGradient></defs>
  <rect x="560" y="440" width="800" height="300" rx="60" fill="url(#sofaG)" stroke={OL} strokeWidth="4" />
  <path d="M600 470 Q960 440 1320 470" fill="none" stroke="#7CC2A2" strokeWidth="10" strokeLinecap="round" opacity="0.6" />
  <rect x="600" y="640" width="720" height="150" rx="34" fill="#4E9075" stroke={OL} strokeWidth="4" />
  {[-1, 1].map((sd) => <g key={sd}><rect x={sd < 0 ? 500 : 1300} y="560" width="120" height="250" rx="50" fill="url(#sofaG)" stroke={OL} strokeWidth="4" />
    <path d={sd < 0 ? 'M520 590 Q540 570 600 580' : 'M1320 590 Q1340 570 1400 580'} fill="none" stroke="#7CC2A2" strokeWidth="8" strokeLinecap="round" opacity="0.6" /></g>)}
  <rect x="600" y="800" width="30" height="30" fill="#3A1A12" /><rect x="1290" y="800" width="30" height="30" fill="#3A1A12" />
</g>;
const PruebaXeno = () => { const f = useCurrentFrame(), t = f / FPS; return <AbsoluteFill style={{ background: '#000' }}>
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}><Defs3 /><DefsPJ />
    <g style={{ filter: 'blur(2.5px)' }}><SalaFondo t={t} /></g>
    <g style={{ filter: 'blur(1px)' }}><Sofa /></g>
    <defs><radialGradient id="calida" cx="0.45" cy="0.4" r="0.7"><stop offset="0" stopColor="#FFC27A" stopOpacity="0.38" /><stop offset="1" stopColor="#FFC27A" stopOpacity="0" /></radialGradient></defs>
    <rect width={W} height={H} fill="url(#calida)" style={{ mixBlendMode: 'screen' }} />
    <g transform="translate(980 1030) scale(1.12)"><Cuerpo who="X" exp="sonrisa" t={t} look={0.3} pose="cadera" /></g>
    <g filter="url(#rim3)"><Regalo x={330} y={1050} w={230} h={180} c="#3E8A4A" cs="#2A6A38" cinta="#F2E6C9" moño="#F2D8DA" />
    <Regalo x={560} y={1060} w={170} h={130} c="#4B6FC4" cs="#334E94" moño="#E9EDF7" />
    <Regalo x={1480} y={1055} w={240} h={190} c="#D62839" cs="#9E1A28" cinta="#F2C23C" moño="#F2C23C" /></g>
    {Array.from({ length: 14 }).map((_, i) => <circle key={i} cx={rnd(i + 40) * W} cy={rnd(i + 70) * H * 0.9} r={10 + rnd(i) * 26} fill="#FFE2C8" opacity={0.12 + 0.1 * Math.sin(t * 2 + i)} style={{ mixBlendMode: 'screen' }} />)}
    <defs><radialGradient id="vinC" cx="0.5" cy="0.5" r="0.75"><stop offset="0.6" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#2A0E08" stopOpacity="0.6" /></radialGradient></defs>
    <rect width={W} height={H} fill="url(#vinC)" />
    <Grano f={f} />
  </svg></AbsoluteFill>; };

// ---------- Escena 1 de prueba (ficha de movimiento): 8 s en la sala navideña ----------
const sm = (x) => (x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x));
const enRango = (t, rs) => rs.some(([a, b]) => t >= a && t < b);
const expEn = (t, lst) => { let e = lst[0][1]; for (const [a, v] of lst) if (t >= a) e = v; return e; };
const TextoReac = ({ txt, x, y, t }) => { const s2 = pop(t, 0.22); if (s2 <= 0) return null; return <g transform={`translate(${x} ${y}) scale(${s2}) rotate(-6)`}>
  <text textAnchor="middle" fontFamily={TIT3} fontSize="92" fill="#FF4F6E" stroke="#FFFFFF" strokeWidth="18" paintOrder="stroke" strokeLinejoin="round">{txt}</text>
  <text textAnchor="middle" fontFamily={TIT3} fontSize="92" fill="#FF4F6E" stroke={OL} strokeWidth="5" paintOrder="stroke" strokeLinejoin="round">{txt}</text></g>; };
const Circulo = ({ x, y, r, t }) => { const k = sm(t / 0.35); if (k <= 0) return null; const L = 2 * Math.PI * r;
  return <circle cx={x} cy={y} r={r} fill="none" stroke="#FFD23F" strokeWidth="12" strokeDasharray={`${L * k} ${L}`} strokeLinecap="round" transform={`rotate(-90 ${x} ${y})`} />; };
const PJx = ({ c, t }) => { const g = c.gesto; const k = g ? sm((t - g[0]) / 0.35) : 0;
  return <g transform={`translate(${c.x} ${c.y}) scale(${c.s})`}><Cuerpo who={c.who} t={t + (c.who === 'S' ? 0.7 : 0)} exp={expEn(t, c.exp)} look={c.look || 0} habla={enRango(t, c.habla || [])} pose={c.pose || 'abajo'} poseB={g ? g[1] : undefined} k={k} /></g>; };
const PLANOS1 = [
  { a: 0, b: 2.4, z: [1, 1.1], c: [960, 600], rot: 'SALA · 24 DIC · 11:58 P. M.', pj: [
    { who: 'X', x: 760, y: 1040, s: 0.98, exp: [[0, 'sonrisa']], look: 0.8, habla: [[0.2, 1.7]], gesto: [0.35, 'saluda'] },
    { who: 'S', x: 1180, y: 1040, s: 0.98, exp: [[0, 'normal'], [1.4, 'sonrisa']], look: -0.8, pose: 'abajo', gesto: [1.6, 'cadera'] }] },
  { a: 2.4, b: 3.7, z: [1, 1.12], c: [960, 420], pj: [
    { who: 'S', x: 960, y: 1640, s: 1.85, exp: [[0, 'sonrisa'], [3.25, 'feliz']], look: -0.4, habla: [[2.5, 3.5]] }] },
  { a: 3.7, b: 4.5, z: [1.12, 1.0], punch: true, c: [960, 420], txt: ['¡¿A MÍ?!', 470, 330, 3.8], pj: [
    { who: 'X', x: 960, y: 1700, s: 1.85, exp: [[0, 'sorprendido']], look: 0.3 }] },
  { a: 4.5, b: 5.7, z: [1, 1.1], c: [960, 470], circ: [960, 790, 250, 4.95], pj: [
    { who: 'X', x: 960, y: 1700, s: 1.7, exp: [[0, 'avergonzado']], look: 0.6, gesto: [4.65, 'cara'] }] },
  { a: 5.7, b: 8.0, z: [1, 1.2], c: [960, 560], pj: [
    { who: 'X', x: 740, y: 1270, s: 1.32, exp: [[0, 'avergonzado'], [7.0, 'feliz']], look: 0.8, gesto: [5.8, 'cara'], pose: 'cara' },
    { who: 'S', x: 1190, y: 1270, s: 1.32, exp: [[0, 'feliz']], look: -0.8, habla: [[5.9, 6.9]], gesto: [6.0, 'senala'] }] },
];
const Escena1 = () => { const f = useCurrentFrame(), t = f / FPS;
  const P = PLANOS1.find((p) => t >= p.a && t < p.b) || PLANOS1[PLANOS1.length - 1];
  const u = (t - P.a) / (P.b - P.a);
  const z = P.punch ? (t - P.a < 0.15 ? 1.0 + 0.12 * sm((t - P.a) / 0.15) : 1.12 - 0.06 * sm((t - P.a - 0.15) / 0.65)) : P.z[0] + (P.z[1] - P.z[0]) * sm(u);
  const zf = 1 + (z - 1) * 0.6;
  const flash = t > 7.7 ? sm((t - 7.7) / 0.3) : t < 0.25 ? 1 - sm(t / 0.25) : 0;
  const [cx, cy] = P.c;
  return <AbsoluteFill style={{ background: '#000' }}>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}><Defs3 /><DefsPJ />
      <g transform={`translate(${cx} ${cy}) scale(${zf * (P.pj[0].s > 1.8 ? 1.4 : P.pj[0].s > 1.5 ? 1.25 : P.pj[0].s > 1.2 ? 1.12 : 1)}) translate(${-cx} ${-cy})`}>
        <g style={{ filter: `blur(${P.pj[0].s > 1.5 ? 4 : 2.5}px)` }}><SalaFondo t={t} /></g>
        <g style={{ filter: `blur(${P.pj[0].s > 1.5 ? 3 : 1}px)` }}><Sofa /></g>
      </g>
      <defs><radialGradient id="calida1" cx="0.45" cy="0.4" r="0.7"><stop offset="0" stopColor="#FFC27A" stopOpacity="0.38" /><stop offset="1" stopColor="#FFC27A" stopOpacity="0" /></radialGradient></defs>
      <rect width={W} height={H} fill="url(#calida1)" style={{ mixBlendMode: 'screen' }} />
      <g transform={`translate(${cx} ${cy}) scale(${z}) translate(${-cx} ${-cy})`}>
        {P.pj.map((c, i) => <PJx key={i} c={c} t={t} />)}
        {P.circ && <Circulo x={P.circ[0]} y={P.circ[1]} r={P.circ[2]} t={t - P.circ[3]} />}
      </g>
      {P.pj[0].s < 1.2 && <g filter="url(#rim3)"><Regalo x={330} y={1050} w={230} h={180} c="#3E8A4A" cs="#2A6A38" moño="#F2D8DA" /><Regalo x={1600} y={1055} w={240} h={190} c="#D62839" cs="#9E1A28" cinta="#F2C23C" moño="#F2C23C" /></g>}
      {P.txt && <TextoReac txt={P.txt[0]} x={P.txt[1]} y={P.txt[2]} t={t - P.txt[3]} />}
      {Array.from({ length: 14 }).map((_, i) => <circle key={i} cx={(rnd(i + 40) * W + t * 12 * (i % 3)) % W} cy={rnd(i + 70) * H * 0.9 - t * 8} r={10 + rnd(i) * 26} fill="#FFE2C8" opacity={0.12 + 0.1 * Math.sin(t * 2 + i)} style={{ mixBlendMode: 'screen' }} />)}
      <defs><radialGradient id="vinC1" cx="0.5" cy="0.5" r="0.75"><stop offset="0.6" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#2A0E08" stopOpacity="0.6" /></radialGradient></defs>
      <rect width={W} height={H} fill="url(#vinC1)" />
      {P.rot && <Rotulo txt={P.rot} t={t - P.a} />}
      <rect width={W} height={H} fill="#FFFFFF" opacity={flash} />
      <Grano f={f} />
    </svg></AbsoluteFill>; };
// ---------- PRUEBA-5S (STYLE_GUIDE.md, 19 dic): Escena 1 corregida contra la referencia lado a lado ----------
// Cambios: fondo más oscuro y saturado, viñeta fuerte, rótulo con máquina de escribir, señalador amarillo,
// corazones, palabra de impacto roja grande con borde blanco y sacudida de cámara en el susto.
const Rotulo2 = ({ txt, t }) => { if (t <= 0) return null; const n = Math.min(txt.length, Math.floor(t / 0.8 * txt.length)); const a = ez(t / 0.2);
  return <g opacity={a} transform={`translate(60 ${H - 140})`}><rect width={txt.length * 24 + 84} height="74" rx="37" fill="#1C2238" opacity="0.85" />
    <circle cx="38" cy="37" r="8" fill="#FFFFFF" /><text x="62" y="50" fontFamily={TIT3} fontSize="38" letterSpacing="1.5" fill="#FFFFFF">{txt.slice(0, n)}</text></g>; };
const Impacto = ({ txt, x, y, t }) => { const s = pop(t, 0.18) * Math.min(1, 1250 / (txt.length * 96)); if (s <= 0) return null; return <g transform={`translate(${x} ${y}) scale(${s}) rotate(-8)`}>
  <text textAnchor="middle" fontFamily={TIT3} fontSize="170" fill="#F2506E" stroke="#2B1B24" strokeWidth="30" paintOrder="stroke" strokeLinejoin="round">{txt}</text>
  <text textAnchor="middle" fontFamily={TIT3} fontSize="170" fill="#F2506E" stroke="#F2506E" strokeWidth="2" paintOrder="stroke" strokeLinejoin="round">{txt}</text></g>; };
const Corazones = ({ t, n = 9 }) => <g>{Array.from({ length: n }).map((_, i) => { const y = H - ((t * (60 + rnd(i) * 50) + rnd(i + 9) * H) % (H + 100)); const x = 200 + rnd(i + 3) * 1500 + 30 * Math.sin(t * 2 + i); const s = 0.6 + rnd(i + 5) * 0.8;
  return <path key={i} transform={`translate(${x} ${y}) scale(${s})`} d="M0 10 C-14 -4 -26 6 -14 18 L0 30 L14 18 C26 6 14 -4 0 10Z" fill="#FF7A9A" opacity={0.55 + 0.3 * Math.sin(t * 3 + i)} />; })}</g>;
const Lineas = ({ x, y, t }) => { if (t < 0 || t > 0.8) return null; const o = 1 - t / 0.8; return <g stroke={OL} strokeWidth="9" strokeLinecap="round" fill="none" opacity={o}>
  {[-1, 1].map((sd) => <g key={sd}><path d={`M${x + sd * 330} ${y - 60} q${sd * 26} 60 0 120`} /><path d={`M${x + sd * 375} ${y - 40} q${sd * 22} 40 0 80`} /></g>)}</g>; };
const PLANOS5 = PLANOS1.map((p, i) => i === 1 ? { ...p, etq: ['TU CRUSH', 520, 290, 2.6, 160, 110], amor: true } : i === 2 ? { ...p, txt: null, imp: ['¡¿A MÍ?!', 560, 330, 3.78], susto: 3.72 } : p);
const Escena5 = () => { const f = useCurrentFrame(), t = f / FPS;
  const P = PLANOS5.find((p) => t >= p.a && t < p.b) || PLANOS5[PLANOS5.length - 1];
  const u = (t - P.a) / (P.b - P.a);
  const z = P.punch ? (t - P.a < 0.15 ? 1.0 + 0.12 * sm((t - P.a) / 0.15) : 1.12 - 0.06 * sm((t - P.a - 0.15) / 0.65)) : P.z[0] + (P.z[1] - P.z[0]) * sm(u);
  const zf = 1 + (z - 1) * 0.6;
  const ts = P.susto !== undefined ? t - P.susto : -1; const sh = ts >= 0 && ts < 0.2 ? 8 * (1 - ts / 0.2) * Math.sin(ts * 2 * Math.PI * 12) : 0;
  const flash = t < 0.25 ? 1 - sm(t / 0.25) : 0;
  const [cx, cy] = P.c; const big = P.pj[0].s;
  return <AbsoluteFill style={{ background: '#000' }}>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}><Defs3 /><DefsPJ />
      <g transform={`translate(${sh} 0)`}>
      <g transform={`translate(${cx} ${cy}) scale(${zf * (big > 1.8 ? 1.4 : big > 1.5 ? 1.25 : big > 1.2 ? 1.12 : 1)}) translate(${-cx} ${-cy})`}>
        <g style={{ filter: `blur(${big > 1.5 ? 2 : 1}px)` }}><SalaFondo t={t} /></g>
        <g style={{ filter: `blur(${big > 1.5 ? 1.5 : 0.5}px)` }}><Sofa /></g>
      </g>
      <rect width={W} height={H} fill="#6A2A18" opacity="0.28" style={{ mixBlendMode: 'multiply' }} />
      <defs><radialGradient id="calida5" cx="0.45" cy="0.4" r="0.7"><stop offset="0" stopColor="#FFB36A" stopOpacity="0.34" /><stop offset="1" stopColor="#FFB36A" stopOpacity="0" /></radialGradient></defs>
      <rect width={W} height={H} fill="url(#calida5)" style={{ mixBlendMode: 'screen' }} />
      {P.amor && <Corazones t={t} />}
      <g transform={`translate(${cx} ${cy}) scale(${z}) translate(${-cx} ${-cy})`}>
        {P.pj.map((c, i) => <PJx key={i} c={c} t={t} />)}
        {P.circ && <Circulo x={P.circ[0]} y={P.circ[1]} r={P.circ[2]} t={t - P.circ[3]} />}
      </g>
      {P.susto !== undefined && <Lineas x={960} y={620} t={ts} />}
      {big < 1.2 && <g filter="url(#rim3)"><Regalo x={330} y={1050} w={230} h={180} c="#3E8A4A" cs="#2A6A38" moño="#F2D8DA" /><Regalo x={1600} y={1055} w={240} h={190} c="#D62839" cs="#9E1A28" cinta="#F2C23C" moño="#F2C23C" /></g>}
      {Array.from({ length: 14 }).map((_, i) => <circle key={i} cx={(rnd(i + 40) * W + t * 12 * (i % 3)) % W} cy={rnd(i + 70) * H * 0.9 - t * 8} r={10 + rnd(i) * 26} fill="#FFE2C8" opacity={0.12 + 0.1 * Math.sin(t * 2 + i)} style={{ mixBlendMode: 'screen' }} />)}
      </g>
      <defs><radialGradient id="vinC5" cx="0.5" cy="0.48" r="0.72"><stop offset="0.5" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#1E0806" stopOpacity="0.78" /></radialGradient></defs>
      <rect width={W} height={H} fill="url(#vinC5)" />
      {P.etq && <g transform={`translate(${P.etq[1]} ${P.etq[2]}) scale(1.45) translate(${-P.etq[1]} ${-P.etq[2]})`}><Etiqueta txt={P.etq[0]} x={P.etq[1]} y={P.etq[2]} t={t - P.etq[3]} fx={P.etq[4]} fy={P.etq[5]} /></g>}
      {P.imp && <Impacto txt={P.imp[0]} x={P.imp[1]} y={P.imp[2]} t={t - P.imp[3]} />}
      {P.rot && <Rotulo2 txt={P.rot.toUpperCase()} t={t - P.a} />}
      <rect width={W} height={H} fill="#FFFFFF" opacity={flash} />
      <Grano f={f} />
    </svg></AbsoluteFill>; };

// ======================= videoN4: decorados nuevos (pintados, luz cálida, con profundidad) =======================
const G = ({ id, a, b, v = true }) => <linearGradient id={id} x1="0" y1="0" x2={v ? 0 : 1} y2={v ? 1 : 0}><stop offset="0" stopColor={a} /><stop offset="1" stopColor={b} /></linearGradient>;
const Luces = ({ t, y = 60, n = 22, x0 = 0, x1 = W, cae = 40 }) => <g>
  <path d={`M${x0} ${y} Q${(x0 + x1) / 2} ${y + cae} ${x1} ${y}`} fill="none" stroke="#2A3A2A" strokeWidth="3" />
  {Array.from({ length: n }).map((_, i) => { const u = (i + 0.5) / n, x = x0 + (x1 - x0) * u, yy = y + cae * 4 * u * (1 - u) + 10; const c = ['#FF5A5A', '#FFD84A', '#5AD1FF', '#7CFF8A', '#FF8AE0'][i % 5]; const o = 0.6 + 0.4 * Math.sin(t * 4 + i * 1.3);
    return <g key={i}><circle cx={x} cy={yy} r="16" fill={c} opacity={0.3 * o} style={{ mixBlendMode: 'screen' }} /><ellipse cx={x} cy={yy} rx="6" ry="9" fill={c} stroke="#2A1E1E" strokeWidth="1.5" /></g>; })}</g>;
const Pino = ({ x, y, s = 1, nieve = true }) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <rect x="-12" y="-30" width="24" height="40" fill="#5A3420" stroke={OL} strokeWidth="2.5" />
  {[0, 1, 2].map((i) => { const yb = -20 - i * 70, w = 170 - i * 45; return <g key={i}><path d={`M0 ${yb - 110} L${w / 2} ${yb} L${-w / 2} ${yb}Z`} fill="#2F7A4A" stroke={OL} strokeWidth="2.5" strokeLinejoin="round" />
    {nieve && <path d={`M${-w / 2 + 6} ${yb - 4} Q${-w / 4} ${yb - 22} 0 ${yb - 8} Q${w / 4} ${yb - 24} ${w / 2 - 6} ${yb - 4}`} fill="#F4F8FC" stroke={OL} strokeWidth="2" />}</g>; })}</g>;
const Farol = ({ x, y, t, h = 520 }) => <g>
  <circle cx={x} cy={y - h} r="120" fill="#FFC86A" opacity={0.22 + 0.03 * Math.sin(t * 3)} style={{ mixBlendMode: 'screen' }} filter="url(#suave)" />
  <rect x={x - 7} y={y - h} width="14" height={h} fill="#2A2634" stroke={OL} strokeWidth="2" />
  <path d={`M${x - 26} ${y - h - 40} L${x + 26} ${y - h - 40} L${x + 18} ${y - h + 6} L${x - 18} ${y - h + 6}Z`} fill="#FFE6A0" stroke="#2A2634" strokeWidth="4" />
  <path d={`M${x - 32} ${y - h - 40} L${x + 32} ${y - h - 40} L${x} ${y - h - 64}Z`} fill="#2A2634" /></g>;
const Casa = ({ x, y, w, h, c, t, k }) => <g transform={`translate(${x} ${y})`}>
  <rect x={-w / 2} y={-h} width={w} height={h} fill={c} stroke={OL} strokeWidth="3" />
  <path d={`M${-w / 2 - 20} ${-h} L0 ${-h - w * 0.42} L${w / 2 + 20} ${-h}Z`} fill="#5A3A44" stroke={OL} strokeWidth="3" strokeLinejoin="round" />
  <path d={`M${-w / 2 - 20} ${-h} L0 ${-h - w * 0.42} L${w / 2 + 20} ${-h} L${w / 2} ${-h + 14} L0 ${-h - w * 0.42 + 20} L${-w / 2} ${-h + 14}Z`} fill="#F4F8FC" stroke={OL} strokeWidth="2.5" />
  {[-1, 1].map((sd) => <g key={sd}><rect x={sd * w / 4 - 34} y={-h * 0.72} width="68" height="80" rx="4" fill="#FFD77A" opacity={0.85 + 0.15 * Math.sin(t * 2 + k + sd)} stroke={OL} strokeWidth="3" />
    <path d={`M${sd * w / 4} ${-h * 0.72} L${sd * w / 4} ${-h * 0.72 + 80} M${sd * w / 4 - 34} ${-h * 0.72 + 40} L${sd * w / 4 + 34} ${-h * 0.72 + 40}`} stroke={OL} strokeWidth="3" />
    <circle cx={sd * w / 4} cy={-h * 0.72 + 40} r="60" fill="#FFC86A" opacity="0.18" style={{ mixBlendMode: 'screen' }} /></g>)}
  <rect x="-34" y="-130" width="68" height="130" rx="6" fill="#7A3A2A" stroke={OL} strokeWidth="3" /></g>;
const SueloNieve = ({ y = 820 }) => <g><defs><G id="nievS" a="#F2F6FB" b="#C9D6EA" /></defs>
  <path d={`M0 ${y} Q480 ${y - 26} 960 ${y} Q1440 ${y + 22} 1920 ${y - 10} L1920 1080 L0 1080Z`} fill="url(#nievS)" stroke={OL} strokeWidth="3" />
  {[[200, 40], [700, 90], [1300, 60], [1700, 120]].map(([x, d], i) => <ellipse key={i} cx={x} cy={y + d + 40} rx="150" ry="16" fill="#AFC0DA" opacity="0.5" />)}</g>;

const Pasillo = ({ t, carteles, festival }) => <g><defs><G id="pasP" a="#8EC3D2" b="#5E97AC" /><G id="pasS" a="#D9CDB8" b="#A8977C" /><G id="lock" a="#4A8BCB" b="#2E6499" v={false} /></defs>
  <rect width={W} height={H} fill="url(#pasP)" />
  {[0, 1, 2, 3].map((i) => <rect key={i} x={120 + i * 480} y="20" width="300" height="22" rx="8" fill="#FFF8E6" opacity="0.9" />)}
  <rect x="0" y="250" width={W} height="20" fill="#3E6E84" />
  {Array.from({ length: 16 }).map((_, i) => { const x = i * 124 - 20; return <g key={i}>
    <rect x={x} y="290" width="118" height="560" fill="url(#lock)" stroke={OL} strokeWidth="3" />
    {[0, 1, 2, 3].map((j) => <rect key={j} x={x + 30} y={320 + j * 14} width="58" height="6" rx="3" fill="#1F4A73" />)}
    <rect x={x + 92} y="560" width="12" height="44" rx="5" fill="#C9D2DE" stroke={OL} strokeWidth="2" />
    <text x={x + 59} y="420" textAnchor="middle" fontFamily={TIT3} fontSize="34" fill={i === 7 ? '#FFD84A' : '#BFD8F0'} stroke={OL} strokeWidth="1.5">{i}</text>
    <path d={`M${x + 8} 300 L${x + 30} 300 L${x + 8} 840Z`} fill="#FFFFFF" opacity="0.12" /></g>; })}
  <path d="M0 850 L1920 850 L1920 1080 L0 1080Z" fill="url(#pasS)" stroke={OL} strokeWidth="3" />
  {Array.from({ length: 12 }).map((_, i) => <path key={i} d={`M${i * 180 - 200} 1080 L${960 + (i - 6) * 60} 850`} stroke="#8E7E66" strokeWidth="2" opacity="0.6" />)}
  <path d="M0 930 L1920 930 M0 1010 L1920 1010" stroke="#8E7E66" strokeWidth="2" opacity="0.6" />
  <Luces t={t} y={150} n={26} cae={60} />
  <g transform="translate(960 205)"><rect x="-230" y="-34" width="460" height="68" rx="10" fill="#C8303C" stroke={OL} strokeWidth="3" /><text y="13" textAnchor="middle" fontFamily={TIT3} fontSize="38" fill="#FFF4D6">{festival ? '¡FESTIVAL: VIERNES!' : '¡FELIZ NAVIDAD!'}</text></g>
  {!festival && [300, 1620].map((x, i) => <g key={i} transform={`translate(${x} 170)`}><circle r="44" fill="none" stroke="#2F7A4A" strokeWidth="20" /><circle r="44" fill="none" stroke="#1F5A34" strokeWidth="20" strokeDasharray="5 12" /><path d="M-14 40 L0 54 L14 40" fill="#D7303C" stroke={OL} strokeWidth="2" /></g>)}
  {carteles && [380, 1000, 1500].map((x, i) => <g key={i} transform={`translate(${x} ${470 + (i % 2) * 40}) rotate(${(i - 1) * 4})`}><rect x="-70" y="-90" width="140" height="180" fill="#FFF8E6" stroke={OL} strokeWidth="3" /><circle cy="-20" r="40" fill="#EEF4FA" stroke={OL} strokeWidth="3" /><text y="70" textAnchor="middle" fontFamily={TIT3} fontSize="30" fill="#D7303C">¡CAÍSTE!</text></g>)}
</g>;
const Patio = ({ t }) => <g><defs><G id="patC" a="#9CC6EC" b="#EAF2FB" /><G id="patL" a="#C2694E" b="#9A4E38" /></defs>
  <rect width={W} height={H} fill="url(#patC)" />
  <circle cx="1560" cy="170" r="90" fill="#FFF6D6" opacity="0.9" /><circle cx="1560" cy="170" r="200" fill="#FFF0C0" opacity="0.3" />
  <rect x="140" y="230" width="1640" height="560" fill="url(#patL)" stroke={OL} strokeWidth="3" />
  <path d="M120 230 L1800 230 L1760 180 L160 180Z" fill="#F4F8FC" stroke={OL} strokeWidth="3" />
  {Array.from({ length: 7 }).map((_, i) => <g key={i}><rect x={210 + i * 225} y="300" width="130" height="150" rx="6" fill="#BFE3FF" stroke={OL} strokeWidth="3" /><path d={`M${275 + i * 225} 300 L${275 + i * 225} 450 M${210 + i * 225} 375 L${340 + i * 225} 375`} stroke={OL} strokeWidth="3" /><path d={`M${220 + i * 225} 310 L${250 + i * 225} 310 L${220 + i * 225} 400Z`} fill="#FFFFFF" opacity="0.5" /><rect x={204 + i * 225} y="446" width="142" height="14" fill="#F4F8FC" stroke={OL} strokeWidth="2" /></g>)}
  <rect x="860" y="560" width="200" height="230" fill="#7A3A2A" stroke={OL} strokeWidth="3" /><rect x="820" y="500" width="280" height="60" rx="8" fill="#2F5A8A" stroke={OL} strokeWidth="3" /><text x="960" y="542" textAnchor="middle" fontFamily={TIT3} fontSize="34" fill="#FFF">COLEGIO</text>
  <SueloNieve y={800} />
  <Pino x={120} y={900} s={1.5} /><Pino x={1800} y={920} s={1.7} /><Pino x={1600} y={860} s={1.1} />
  <g transform="translate(420 920)"><rect x="-130" y="-60" width="260" height="20" rx="6" fill="#8A5A3A" stroke={OL} strokeWidth="3" /><rect x="-130" y="-30" width="260" height="20" rx="6" fill="#8A5A3A" stroke={OL} strokeWidth="3" /><rect x="-110" y="-12" width="16" height="50" fill="#3A3A44" /><rect x="94" y="-12" width="16" height="50" fill="#3A3A44" /><path d="M-130 -62 Q0 -84 130 -62" fill="#F4F8FC" stroke={OL} strokeWidth="2" /></g>
</g>;
const Cafe = ({ t }) => <g><defs><G id="cafP" a="#F4CC8C" b="#E0A262" /><G id="cafS" a="#C98C5A" b="#8E5A36" /></defs>
  <rect width={W} height={H} fill="url(#cafP)" />
  <rect x="0" y="560" width={W} height="290" fill="#EBDCC4" stroke={OL} strokeWidth="3" />
  {Array.from({ length: 30 }).map((_, i) => <path key={i} d={`M${i * 66} 560 L${i * 66} 850`} stroke="#CFBDA0" strokeWidth="2" />)}
  {[0, 1, 2].map((i) => <g key={i}><rect x={150 + i * 600} y="120" width="320" height="300" rx="10" fill="#BFE3FF" stroke={OL} strokeWidth="4" /><path d={`M${310 + i * 600} 120 L${310 + i * 600} 420 M${150 + i * 600} 270 L${470 + i * 600} 270`} stroke={OL} strokeWidth="4" /><Pino x={230 + i * 600} y={410} s={0.55} /><Pino x={400 + i * 600} y={415} s={0.45} /><rect x={140 + i * 600} y="416" width="340" height="16" fill="#F4F8FC" stroke={OL} strokeWidth="2" /></g>)}
  <g transform="translate(1520 470)"><rect x="-150" y="-110" width="300" height="200" rx="10" fill="#2E3A34" stroke="#6A4A2A" strokeWidth="12" /><text y="-50" textAnchor="middle" fontFamily={TIT3} fontSize="34" fill="#FFF4D6">MENÚ</text><text y="0" textAnchor="middle" fontFamily={TXT3} fontWeight="700" fontSize="26" fill="#E8F0E8">Chocolate · Galletas</text><text y="40" textAnchor="middle" fontFamily={TXT3} fontWeight="700" fontSize="26" fill="#E8F0E8">Natilla · Buñuelos</text></g>
  <Luces t={t} y={60} n={24} cae={50} />
  <path d="M0 850 L1920 850 L1920 1080 L0 1080Z" fill="url(#cafS)" stroke={OL} strokeWidth="3" />
  <rect x="80" y="930" width="760" height="40" rx="10" fill="#D9824A" stroke={OL} strokeWidth="3" /><rect x="1080" y="930" width="760" height="40" rx="10" fill="#D9824A" stroke={OL} strokeWidth="3" />
  {[200, 520, 1200, 1560].map((x, i) => <g key={i}><rect x={x} y="905" width="90" height="28" rx="6" fill="#E9EEF4" stroke={OL} strokeWidth="2.5" /><circle cx={x + 45} cy="912" r="10" fill={['#E23043', '#F2C23C', '#7ED957', '#E86AC0'][i]} /></g>)}
</g>;
const Plaza = ({ t }) => <g><defs><G id="plzC" a="#141A44" b="#3E4A8C" /></defs>
  <rect width={W} height={H} fill="url(#plzC)" />
  {Array.from({ length: 40 }).map((_, i) => <circle key={i} cx={rnd(i) * W} cy={rnd(i + 5) * 380} r={1.5 + rnd(i + 2) * 2} fill="#FFFFFF" opacity={0.4 + 0.4 * Math.sin(t * 2 + i)} />)}
  {[[180, 760, 300, 300, '#A86A5A'], [520, 740, 260, 340, '#7A8AB0'], [1420, 740, 280, 330, '#B08A5A'], [1760, 760, 300, 300, '#8A6A9A']].map(([x, y, w, h, c], i) => <Casa key={i} x={x} y={y} w={w} h={h} c={c} t={t} k={i} />)}
  <g transform="translate(960 30) scale(1.55) translate(-330 0)"><Arbol t={t} /></g>
  <circle cx="960" cy="420" r="420" fill="#FFD27A" opacity="0.12" style={{ mixBlendMode: 'screen' }} />
  <Luces t={t} y={300} n={14} x0={0} x1={640} cae={70} /><Luces t={t} y={300} n={14} x0={1280} x1={1920} cae={70} />
  <SueloNieve y={820} />
  <Farol x={300} y={960} t={t} /><Farol x={1620} y={960} t={t} />
  <g transform="translate(960 830)"><ellipse rx="300" ry="40" fill="#C9A86A" stroke={OL} strokeWidth="3" /><ellipse cy="-8" rx="280" ry="30" fill="#E3C88A" /></g>
</g>;
const Calle = ({ t, carteles }) => <g><defs><G id="calC" a="#2A2460" b="#C27A8A" /></defs>
  <rect width={W} height={H} fill="url(#calC)" />
  {[[150, 800, 320, 380, '#9A5A4A'], [500, 790, 300, 420, '#6A7AA0'], [860, 800, 340, 360, '#A07A4A'], [1220, 790, 300, 420, '#7A5A8A'], [1580, 800, 340, 380, '#5A8A7A'], [1920, 800, 300, 360, '#9A6A5A']].map(([x, y, w, h, c], i) => <Casa key={i} x={x} y={y} w={w} h={h} c={c} t={t} k={i + 3} />)}
  {carteles && [320, 700, 1060, 1420].map((x, i) => <g key={i} transform={`translate(${x} ${640 + (i % 2) * 20}) rotate(${(i % 2 ? 1 : -1) * 4})`}><rect x="-55" y="-70" width="110" height="140" fill="#FFF8E6" stroke={OL} strokeWidth="3" /><circle cy="-14" r="30" fill="#EEF4FA" stroke={OL} strokeWidth="3" /><text y="54" textAnchor="middle" fontFamily={TIT3} fontSize="24" fill="#D7303C">¡CAÍSTE!</text></g>)}
  <rect x="0" y="800" width={W} height="60" fill="#B9C4D6" stroke={OL} strokeWidth="3" />
  <path d="M0 860 L1920 860 L1920 1080 L0 1080Z" fill="#E8EEF6" stroke={OL} strokeWidth="3" />
  {Array.from({ length: 8 }).map((_, i) => <ellipse key={i} cx={i * 280 + 60} cy="870" rx="120" ry="22" fill="#F8FBFF" stroke={OL} strokeWidth="2" />)}
  <Farol x={330} y={880} t={t} h={560} /><Farol x={1050} y={880} t={t} h={560} /><Farol x={1750} y={880} t={t} h={560} />
</g>;
const Biblio = ({ t }) => <g><defs><G id="bibP" a="#8A5A3A" b="#5E3A24" /><G id="bibS" a="#7A4A2E" b="#4E2E1C" /></defs>
  <rect width={W} height={H} fill="url(#bibP)" />
  {[0, 1, 2, 3].map((c) => <g key={c} transform={`translate(${60 + c * 470} 80)`}><rect width="420" height="720" fill="#4A2A18" stroke={OL} strokeWidth="4" />
    {[0, 1, 2, 3, 4].map((r) => <g key={r}><rect x="10" y={20 + r * 140} width="400" height="12" fill="#6A3E24" />
      {Array.from({ length: 13 }).map((_, b) => { const h = 90 + rnd(c * 50 + r * 13 + b) * 30, wb = 22 + rnd(b + r) * 10; const col = ['#C8303C', '#2F7A4A', '#2F5A8A', '#E0A030', '#7A4AA0', '#E8D8B8'][(b + r + c) % 6];
        return <rect key={b} x={18 + b * 30} y={152 + r * 140 - h - 10} width={wb} height={h} rx="3" fill={col} stroke={OL} strokeWidth="2" />; })}</g>)}</g>)}
  <g transform="translate(960 300)"><rect x="-170" y="-170" width="340" height="300" rx="10" fill="#CFE6FF" stroke={OL} strokeWidth="6" /><Pino x={-60} y={110} s={0.6} /><Pino x={70} y={115} s={0.5} /><path d="M0 -170 L0 130 M-170 -20 L170 -20" stroke={OL} strokeWidth="6" /></g>
  <circle cx="960" cy="300" r="300" fill="#FFE8B0" opacity="0.25" style={{ mixBlendMode: 'screen' }} />
  <path d="M0 860 L1920 860 L1920 1080 L0 1080Z" fill="url(#bibS)" stroke={OL} strokeWidth="3" />
  <rect x="1300" y="900" width="520" height="40" rx="8" fill="#9A6A42" stroke={OL} strokeWidth="3" /><g transform="translate(1700 900)"><path d="M-30 0 L-20 -80 L20 -80 L30 0Z" fill="#2F7A4A" stroke={OL} strokeWidth="3" /><circle cy="-100" r="70" fill="#FFE8A0" opacity="0.3" style={{ mixBlendMode: 'screen' }} /></g>
</g>;
const Entrada = ({ t }) => <g><defs><G id="entC" a="#7FA8D8" b="#D8E6F6" /><G id="entP" a="#E8C9A0" b="#C9A27A" /></defs>
  <rect width={W} height={H} fill="url(#entC)" />
  <rect x="160" y="160" width="1600" height="680" fill="url(#entP)" stroke={OL} strokeWidth="4" />
  {Array.from({ length: 16 }).map((_, i) => <path key={i} d={`M160 ${200 + i * 42} L1760 ${200 + i * 42}`} stroke="#B8926A" strokeWidth="2" opacity="0.6" />)}
  <path d="M120 170 L1800 170 L960 40Z" fill="#6A3A44" stroke={OL} strokeWidth="4" strokeLinejoin="round" /><path d="M120 170 L960 40 L1800 170 L1760 190 L960 70 L160 190Z" fill="#F4F8FC" stroke={OL} strokeWidth="3" />
  <rect x="820" y="420" width="280" height="420" rx="10" fill="#2F6A4A" stroke={OL} strokeWidth="4" /><rect x="850" y="450" width="220" height="160" rx="6" fill="none" stroke="#1F4A34" strokeWidth="8" /><rect x="850" y="640" width="220" height="170" rx="6" fill="none" stroke="#1F4A34" strokeWidth="8" /><circle cx="1070" cy="640" r="12" fill="#E0B040" stroke={OL} strokeWidth="2" />
  <g transform="translate(960 520)"><circle r="62" fill="none" stroke="#2F7A4A" strokeWidth="24" /><circle r="62" fill="none" stroke="#1F5A34" strokeWidth="24" strokeDasharray="6 14" /><path d="M-20 56 L0 76 L20 56" fill="#D7303C" stroke={OL} strokeWidth="2" /></g>
  {[-1, 1].map((sd) => <g key={sd}><rect x={960 + sd * 420 - 120} y="400" width="240" height="200" rx="8" fill="#FFD77A" stroke={OL} strokeWidth="4" /><path d={`M${960 + sd * 420} 400 L${960 + sd * 420} 600 M${960 + sd * 420 - 120} 500 L${960 + sd * 420 + 120} 500`} stroke={OL} strokeWidth="4" /><circle cx={960 + sd * 420} cy="500" r="140" fill="#FFC86A" opacity="0.2" style={{ mixBlendMode: 'screen' }} /></g>)}
  <Luces t={t} y={200} n={30} x0={160} x1={1760} cae={30} />
  <rect x="760" y="840" width="400" height="30" fill="#B9A08A" stroke={OL} strokeWidth="3" /><rect x="720" y="870" width="480" height="30" fill="#A89078" stroke={OL} strokeWidth="3" />
  <SueloNieve y={880} />
  <Pino x={300} y={960} s={1.4} /><Pino x={1640} y={960} s={1.4} />
</g>;
// ---- v53: cocina, comedor y escenario del kínder ----
const Cocina = ({ t }) => <g><defs><G id="cocP" a="#F2D9A8" b="#DDB47A" /><G id="cocS" a="#B98A5E" b="#7E5636" /></defs>
  <rect width={W} height={H} fill="url(#cocP)" />
  {Array.from({ length: 12 }).map((_, r) => Array.from({ length: 24 }).map((_, c) => <rect key={r * 24 + c} x={c * 80} y={420 + r * 40} width="80" height="40" fill="none" stroke="#E8CFA0" strokeWidth="2" />))}
  {[0, 1, 2, 3].map((i) => <g key={i}><rect x={120 + i * 300} y="80" width="260" height="220" rx="8" fill="#8FB8A0" stroke={OL} strokeWidth="4" /><path d={`M${250 + i * 300} 80 L${250 + i * 300} 300`} stroke={OL} strokeWidth="3" /><circle cx={230 + i * 300} cy="190" r="8" fill="#E0B040" stroke={OL} strokeWidth="2" /><circle cx={270 + i * 300} cy="190" r="8" fill="#E0B040" stroke={OL} strokeWidth="2" /></g>)}
  <g transform="translate(1500 120)"><rect width="300" height="260" rx="10" fill="#CFE6FF" stroke={OL} strokeWidth="6" /><path d="M150 0 L150 260 M0 130 L300 130" stroke={OL} strokeWidth="6" /><Pino x={80} y={250} s={0.5} /><Pino x={220} y={250} s={0.45} /></g>
  <circle cx="1650" cy="250" r="260" fill="#FFF0C0" opacity="0.25" style={{ mixBlendMode: 'screen' }} />
  <rect x="0" y="640" width={W} height="40" fill="#E9E2D6" stroke={OL} strokeWidth="3" />
  <rect x="0" y="680" width={W} height="180" fill="#7FA890" stroke={OL} strokeWidth="3" />
  {Array.from({ length: 8 }).map((_, i) => <g key={i}><rect x={i * 240 + 20} y="700" width="200" height="140" rx="6" fill="none" stroke="#5E8A72" strokeWidth="4" /><rect x={i * 240 + 100} y="760" width="40" height="8" rx="4" fill="#E0B040" /></g>)}
  <g transform="translate(560 640)"><rect x="-90" y="-60" width="180" height="60" rx="10" fill="#C8303C" stroke={OL} strokeWidth="3" /><ellipse cy="-62" rx="70" ry="10" fill="#E9E2D6" stroke={OL} strokeWidth="2" /></g>
  <g transform="translate(1260 640)"><ellipse cy="-8" rx="120" ry="14" fill="#B0B8C8" stroke={OL} strokeWidth="3" />{[-60, -20, 20, 60].map((x) => <circle key={x} cx={x} cy="-22" r="16" fill="#D99A52" stroke={OL} strokeWidth="2" />)}</g>
  {Array.from({ length: 4 }).map((_, i) => { const y = 600 - ((t * 30 + i * 40) % 160); return <path key={i} d={`M${540 + i * 12} ${y} q10 -20 0 -40`} fill="none" stroke="#FFFFFF" strokeWidth="5" opacity={0.25} strokeLinecap="round" />; })}
  <path d="M0 860 L1920 860 L1920 1080 L0 1080Z" fill="url(#cocS)" stroke={OL} strokeWidth="3" />
  {Array.from({ length: 10 }).map((_, i) => <path key={i} d={`M${i * 220 - 100} 1080 L${960 + (i - 5) * 70} 860`} stroke="#6A4628" strokeWidth="2" opacity="0.5" />)}
</g>;
const Comedor = ({ t }) => <g><defs><G id="comP" a="#7A2E2A" b="#56201C" /><G id="comS" a="#6A3E24" b="#3E2414" /></defs>
  <rect width={W} height={H} fill="url(#comP)" />
  {Array.from({ length: 20 }).map((_, i) => <path key={i} d={`M${i * 100} 0 L${i * 100} 700`} stroke="#8E3A34" strokeWidth="14" opacity="0.4" />)}
  <rect x="0" y="560" width={W} height="140" fill="#4A1C18" stroke={OL} strokeWidth="3" />
  <g transform="translate(960 260)"><rect x="-200" y="-150" width="400" height="280" fill="#E8C88A" stroke="#C8A050" strokeWidth="14" /><rect x="-180" y="-130" width="360" height="240" fill="#5A7A9A" /><Pino x={-60} y={100} s={0.7} /><Pino x={80} y={100} s={0.6} /></g>
  {[380, 1540].map((x, i) => <g key={i}><Farol x={x} y={560} t={t} h={0} /><circle cx={x} cy="300" r="140" fill="#FFC86A" opacity="0.2" style={{ mixBlendMode: 'screen' }} /><path d={`M${x - 40} 360 L${x + 40} 360 L${x + 20} 300 L${x - 20} 300Z`} fill="#F2E6C9" stroke={OL} strokeWidth="3" /></g>)}
  <Luces t={t} y={40} n={20} cae={40} />
  <path d="M0 700 L1920 700 L1920 1080 L0 1080Z" fill="url(#comS)" stroke={OL} strokeWidth="3" />
  <g transform="translate(960 880)"><ellipse rx="760" ry="90" fill="#F4ECDE" stroke={OL} strokeWidth="4" /><path d="M-760 0 Q-760 60 -700 90 L700 90 Q760 60 760 0" fill="#E2D6C2" stroke={OL} strokeWidth="3" />
    {[-520, -260, 0, 260, 520].map((x, i) => <g key={i}><ellipse cx={x} cy="-10" rx="70" ry="22" fill="#FFFFFF" stroke={OL} strokeWidth="2.5" /><ellipse cx={x} cy="-14" rx="40" ry="11" fill={['#D99A52', '#7ED957', '#E23043', '#D99A52', '#F2C23C'][i]} /></g>)}
    {[-380, 380].map((x) => <g key={x}><rect x={x - 6} y="-90" width="12" height="70" fill="#F2E6C9" stroke={OL} strokeWidth="2" /><ellipse cx={x} cy="-100" rx="8" ry="14" fill="#FFD84A" opacity={0.8 + 0.2 * Math.sin(t * 8 + x)} /><circle cx={x} cy="-100" r="40" fill="#FFD27A" opacity="0.25" style={{ mixBlendMode: 'screen' }} /></g>)}</g>
</g>;
const Escenario = ({ t, festival }) => <g><defs><G id="escP" a="#2A1A3A" b="#120A1E" /><radialGradient id="foco" cx="0.5" cy="0.3" r="0.6"><stop offset="0" stopColor="#FFF2C0" stopOpacity="0.55" /><stop offset="1" stopColor="#FFF2C0" stopOpacity="0" /></radialGradient></defs>
  <rect width={W} height={H} fill="url(#escP)" />
  {[-1, 1].map((sd) => <g key={sd}><path d={sd < 0 ? 'M0 0 L420 0 Q360 400 300 1080 L0 1080Z' : 'M1920 0 L1500 0 Q1560 400 1620 1080 L1920 1080Z'} fill="#B0202C" stroke={OL} strokeWidth="4" />
    {[0, 1, 2, 3].map((i) => <path key={i} d={sd < 0 ? `M${80 + i * 80} 0 Q${60 + i * 70} 500 ${50 + i * 60} 1080` : `M${1840 - i * 80} 0 Q${1860 - i * 70} 500 ${1870 - i * 60} 1080`} stroke="#7E1420" strokeWidth="8" fill="none" opacity="0.7" />)}</g>)}
  <path d="M0 0 L1920 0 L1920 90 Q1440 140 960 110 Q480 140 0 90Z" fill="#B0202C" stroke={OL} strokeWidth="4" />
  <rect x="520" y="200" width="880" height="420" rx="20" fill="#3A5A8A" stroke="#E8C88A" strokeWidth="10" /><path d="M560 560 Q760 520 960 560 T1360 560 L1360 600 L560 600Z" fill="#7EC870" /><circle cx="1220" cy="300" r="50" fill="#FFE87A" />
  {[700, 860, 1080].map((x, i) => <g key={i}><path d={`M${x} 560 q30 -60 60 0`} fill="#F4F8FC" stroke={OL} strokeWidth="3" /></g>)}
  <text x="960" y="180" textAnchor="middle" fontFamily={TIT3} fontSize="54" fill="#FFE07A" stroke={OL} strokeWidth="2">{festival ? 'FESTIVAL DEL COLEGIO' : 'ACTO DE NAVIDAD'}</text>
  <rect width={W} height={H} fill="url(#foco)" style={{ mixBlendMode: 'screen' }} />
  <path d="M0 860 L1920 860 L1920 1080 L0 1080Z" fill="#8A5A34" stroke={OL} strokeWidth="3" />
  {Array.from({ length: 12 }).map((_, i) => <path key={i} d={`M${i * 180} 860 L${i * 180 - 40} 1080`} stroke="#6A4224" strokeWidth="3" />)}
  <rect width={W} height={H} fill="#E8C89A" opacity="0.12" />
</g>;
import { SETS_FERIA, TINTE_FERIA, OBJ_FERIA } from './feria.jsx';   // v55
// v56: cuarto de Sofía (lila, de noche) y pasillo con el cartel del festival en vez del de Navidad
const CuartoS = ({ t }) => <g style={{ filter: 'hue-rotate(50deg) saturate(0.62) brightness(1.18)' }}><Cuarto t={t} noche /></g>;
const SETS = { ...SETS_FERIA, cuartos: CuartoS, festival: ({ t }) => <Escenario t={t} festival />, pasillof: ({ t }) => <Pasillo t={t} festival />, manana: ({ t }) => <Cuarto t={t} />,
  sala: ({ t }) => <g><SalaFondo t={t} /><Sofa /></g>, cuarto: ({ t }) => <Cuarto t={t} noche />, salon: Salon,
  cocina: Cocina, comedor: Comedor, escenario: Escenario,
  pasillo: Pasillo, patio: Patio, cafe: Cafe, plaza: Plaza, calle: Calle, biblio: Biblio, entrada: Entrada,
  pationo: ({ t }) => <g><Patio t={t} /><rect width={W} height={H} fill="#0E1640" opacity="0.5" style={{ mixBlendMode: 'multiply' }} /></g>,   // v54: patio de noche (Año Nuevo)
};
// tinte de luz por decorado (una luz por escena: ficha de estilo)
const TINTE = { ...TINTE_FERIA, cocina: ['#FFE0B0', 0.06], comedor: ['#6A2A18', 0.2], escenario: ['#3A2A6A', 0.1], plaza: ['#1A2A6A', 0.22], calle: ['#3A2A6A', 0.18], cuarto: ['#2A3C8C', 0.3], cuartos: ['#5A3C8C', 0.12], festival: ['#3A2A6A', 0.06], pasillof: ['#FFE0B0', 0.08], patio: ['#FFFFFF', 0], pasillo: ['#FFE0B0', 0.08],
  cafe: ['#6A2A18', 0.12], biblio: ['#6A2A18', 0.18], sala: ['#6A2A18', 0.28], salon: ['#FFE0B0', 0.06], entrada: ['#FFE0B0', 0.06], pationo: ['#2A2A7A', 0.25] };

// ======================= objetos (planos "obj": el objeto grande sobre el decorado desenfocado) =======================
const Caja = ({ abierta, t }) => <g>
  <Regalo x={0} y={170} w={340} h={260} c="#D62839" cs="#9E1A28" cinta="#F2C23C" moño="#F2C23C" />
  {abierta && <g><rect x="-180" y="-150" width="360" height="40" rx="6" fill="#D62839" stroke={OL} strokeWidth="3.5" transform={`rotate(-24 -180 -110) translate(0 ${-30 * ez(t / 0.4)})`} />
    <ellipse cx="0" cy="-95" rx="150" ry="22" fill="#3A1218" /><circle cy="-120" r="140" fill="#FFF2B0" opacity={0.25 * ez(t / 0.4)} style={{ mixBlendMode: 'screen' }} /></g>}
</g>;
const Globo = ({ roto, t }) => <g>
  <path d="M-150 120 L150 120 L130 190 L-130 190Z" fill="#8A5A3A" stroke={OL} strokeWidth="4" strokeLinejoin="round" />
  {roto ? <g>{[[-120, 60, -30], [-40, 40, 20], [60, 50, -15], [120, 80, 40], [0, 90, 10]].map(([x, y, r], i) => <path key={i} transform={`translate(${x} ${y}) rotate(${r})`} d="M-30 0 L0 -40 L36 -6 L10 24Z" fill="#CFE8FF" stroke={OL} strokeWidth="3" opacity="0.85" />)}
    <ellipse cx="0" cy="118" rx="170" ry="16" fill="#9FD0FF" opacity="0.6" /><text x="150" y="-60" fontFamily={TIT3} fontSize="60" fill="#FFFFFF" stroke={OL} strokeWidth="3">💥</text></g>
  : <g><circle cy="-30" r="160" fill="#CFE8FF" opacity="0.55" stroke={OL} strokeWidth="4" />
    <Pino x={0} y={90} s={0.8} />
    <g transform="translate(-70 90) scale(0.55)"><circle cy="-40" r="40" fill="#F4F8FC" stroke={OL} strokeWidth="5" /><circle cy="-110" r="28" fill="#F4F8FC" stroke={OL} strokeWidth="5" /><path d="M-24 -132 L24 -132 L16 -170 L-16 -170Z" fill="#D7303C" stroke={OL} strokeWidth="4" /></g>
    <g transform="translate(70 90) scale(0.55)"><circle cy="-40" r="40" fill="#F4F8FC" stroke={OL} strokeWidth="5" /><circle cy="-110" r="28" fill="#F4F8FC" stroke={OL} strokeWidth="5" /><path d="M10 -150 L20 -128 L42 -127 L25 -114 L31 -92 L10 -104" fill="#FFD84A" stroke={OL} strokeWidth="3" /></g>
    {Array.from({ length: 18 }).map((_, i) => <circle key={i} cx={(rnd(i) - 0.5) * 240} cy={-150 + ((rnd(i + 3) * 260 + t * 30) % 260)} r="4" fill="#FFFFFF" />)}
    <path d="M-110 -120 Q-60 -175 10 -180" fill="none" stroke="#FFFFFF" strokeWidth="14" strokeLinecap="round" opacity="0.6" /></g>}
</g>;
const Bebe = () => <g><circle r="70" fill="url(#pielG)" stroke={OL} strokeWidth="4" /><circle cx="-24" cy="-6" r="9" fill="#2A1A10" /><circle cx="24" cy="-6" r="9" fill="#2A1A10" /><path d="M-18 26 Q0 40 18 26" fill="none" stroke={OL} strokeWidth="4" strokeLinecap="round" /><ellipse cx="-40" cy="16" rx="14" ry="8" fill="#FF9DB4" opacity="0.7" /><ellipse cx="40" cy="16" rx="14" ry="8" fill="#FF9DB4" opacity="0.7" /><path d="M-10 -66 q10 -20 20 0" fill="none" stroke="#7A4A2B" strokeWidth="6" strokeLinecap="round" /></g>;
const OBJ = { ...OBJ_FERIA,
  papa: () => <g><ellipse cy="70" rx="300" ry="110" fill="#E9EEF6" stroke={OL} strokeWidth="6" /><ellipse cy="60" rx="215" ry="70" fill="#FFFFFF" stroke="#C9D2E2" strokeWidth="4" />
    <g transform="translate(205 40) rotate(-24)"><rect x="-90" y="-24" width="180" height="46" rx="10" fill="#FFD25A" stroke={OL} strokeWidth="5" /><path d="M-76 -10 L70 -10" stroke="#FFEBA6" strokeWidth="8" strokeLinecap="round" /></g>
    <path d="M-120 70 q14 10 28 0 M-40 84 q10 8 20 0" stroke="#D9A94A" strokeWidth="5" fill="none" strokeLinecap="round" /></g>,
  caja: () => <g transform="rotate(-3)"><path d="M-260 -120 L260 -120 L260 170 L-260 170Z" fill="#C9A06A" stroke={OL} strokeWidth="6" /><path d="M-260 -120 L-200 -190 L320 -190 L260 -120Z" fill="#E0BC86" stroke={OL} strokeWidth="5" /><path d="M260 -120 L320 -190 L320 100 L260 170Z" fill="#A8804E" stroke={OL} strokeWidth="5" />
    <path d="M-60 -120 L-60 170 M60 -120 L60 170" stroke="#B08A54" strokeWidth="6" /><text y="40" textAnchor="middle" fontFamily={TIT3} fontSize="96" fill="#D7303C" stroke={OL} strokeWidth="3" transform="rotate(-6)">NO ABRIR</text></g>,
  sueter: () => <g><path d="M-120 -170 L-40 -190 Q0 -150 40 -190 L120 -170 L260 -60 L200 40 L150 0 L150 200 L-150 200 L-150 0 L-200 40 L-260 -60Z" fill="#2E8B4E" stroke={OL} strokeWidth="6" strokeLinejoin="round" />
    <path d="M-150 160 L150 160" stroke="#FFFFFF" strokeWidth="10" strokeDasharray="20 14" /><path d="M-150 -40 L150 -40" stroke="#D7303C" strokeWidth="12" />
    {[-110, 110].map((x) => <path key={x} transform={`translate(${x} 110) scale(0.8)`} d="M0 -20 L5 -6 L20 -6 L8 3 L12 18 L0 9 L-12 18 L-8 3 L-20 -6 L-5 -6Z" fill="#FFFFFF" />)}
    <g transform="translate(0 60) scale(0.8)"><Bebe /></g></g>,
  cinta: () => <g transform="rotate(-6)"><rect x="-240" y="-140" width="480" height="280" rx="18" fill="#2A2630" stroke={OL} strokeWidth="6" /><rect x="-200" y="-110" width="400" height="120" rx="8" fill="#F4ECDE" />
    <text y="-36" textAnchor="middle" fontFamily={TXT3} fontWeight="700" fontSize="40" fill="#3A2A6A">Kínder · Ovejas</text>
    {[-90, 90].map((x) => <g key={x}><circle cx={x} cy="70" r="46" fill="#14101E" stroke="#5A5462" strokeWidth="6" /><circle cx={x} cy="70" r="14" fill="#F4ECDE" /></g>)}</g>,
  tele: ({ t }) => <g><rect x="-330" y="-220" width="660" height="420" rx="30" fill="#3A3440" stroke={OL} strokeWidth="6" /><rect x="-290" y="-185" width="580" height="350" rx="16" fill="#9FC8F0" />
    <rect x="-290" y="-185" width="580" height="350" rx="16" fill="#FFFFFF" opacity={0.25 + 0.15 * Math.sin(t * 20)} /><path d="M-60 -40 L60 20 L-60 80Z" fill="#FFFFFF" stroke={OL} strokeWidth="4" />
    <rect x="-40" y="200" width="80" height="50" fill="#3A3440" stroke={OL} strokeWidth="4" /><rect x="-160" y="248" width="320" height="24" rx="10" fill="#3A3440" stroke={OL} strokeWidth="4" /></g>,
  galletas: () => <g><ellipse rx="300" ry="90" fill="#E9EEF4" stroke={OL} strokeWidth="6" />
    {[[-160, -20], [-60, -40], [50, -30], [150, -10], [-100, 30], [20, 30], [120, 40]].map(([x, y], i) => <g key={i} transform={`translate(${x} ${y})`}><circle r="46" fill="#D99A52" stroke={OL} strokeWidth="4" />{[[-14, -10], [12, -14], [0, 12], [16, 14]].map(([a, b], j) => <circle key={j} cx={a} cy={b} r="6" fill="#5A3020" />)}</g>)}</g>,
  regalo: ({ t }) => <Caja t={t} />, regaloabierto: ({ t }) => <Caja abierta t={t} />,
  globo: ({ t }) => <Globo t={t} />, globoroto: ({ t }) => <Globo roto t={t} />,
  gorro: () => <g><path d="M-170 80 Q-180 -150 0 -160 Q180 -150 170 80Z" fill="#2FAE5A" stroke={OL} strokeWidth="5" />
    {Array.from({ length: 9 }).map((_, i) => <path key={i} d={`M${-150 + i * 38} 60 Q${-160 + i * 40} -40 ${-120 + i * 30} -130`} fill="none" stroke="#1D8443" strokeWidth="4" />)}
    <rect x="-185" y="50" width="370" height="70" rx="20" fill="#1D8443" stroke={OL} strokeWidth="5" /><circle cy="-170" r="50" fill="#F4F8FC" stroke={OL} strokeWidth="5" /></g>,
  puntita: () => <g><circle r="140" fill="#FFE58A" opacity="0.35" style={{ mixBlendMode: 'screen' }} /><path d="M0 -110 L40 60 L-40 60Z" fill="#FFD84A" stroke={OL} strokeWidth="6" strokeLinejoin="round" /><path d="M-6 -70 L4 -80 L14 30 L0 34Z" fill="#FFFFFF" opacity="0.7" /><path d="M-200 120 Q0 70 200 120 L180 160 Q0 110 -180 160Z" fill="#F4E9FF" stroke={OL} strokeWidth="3" opacity="0.9" /></g>,
  celu: () => <g transform="rotate(-6)"><rect x="-130" y="-230" width="260" height="460" rx="36" fill="#23252F" stroke={OL} strokeWidth="6" /><rect x="-110" y="-200" width="220" height="400" rx="20" fill="#F2EEF9" />
    <rect x="-110" y="-200" width="220" height="60" rx="20" fill="#7C5BD6" /><text y="-160" textAnchor="middle" fontFamily={TIT3} fontSize="28" fill="#FFF">Para ti ♥</text>
    {[0, 1, 2, 3, 4].map((i) => <g key={i}><rect x="-94" y={-120 + i * 62} width="44" height="44" rx="8" fill={['#E23043', '#4BA3E8', '#7ED957', '#F2C23C', '#E86AC0'][i]} /><rect x="-38" y={-108 + i * 62} width={110 - i * 8} height="12" rx="6" fill="#B8B0CC" /></g>)}</g>,
  dibujo: () => <g transform="rotate(3)"><rect x="-260" y="-190" width="520" height="380" fill="#FFFDF4" stroke={OL} strokeWidth="5" />
    <path d="M-200 120 Q0 100 200 120" fill="none" stroke="#9FB8D8" strokeWidth="5" />
    {[[-80, 0], [80, 1]].map(([x, s]) => <g key={x} transform={`translate(${x} 60)`}><circle cy="0" r="48" fill="none" stroke="#3A3A5A" strokeWidth="5" /><circle cy="-80" r="34" fill="none" stroke="#3A3A5A" strokeWidth="5" /><circle cx="-10" cy="-86" r="4" fill="#3A3A5A" /><circle cx="10" cy="-86" r="4" fill="#3A3A5A" />
      {s ? <path d="M20 -126 L28 -108 L48 -108 L32 -96 L38 -76" fill="#FFD84A" stroke="#3A3A5A" strokeWidth="4" /> : <path d="M-30 -104 L30 -104 L18 -150 L-12 -150Z" fill="#E23043" stroke="#3A3A5A" strokeWidth="4" />}</g>)}
    <path d="M0 -40 C-22 -60 -40 -30 0 0 C40 -30 22 -60 0 -40Z" fill="#FF6F91" /></g>,
  mapa: () => <g transform="rotate(-3)"><rect x="-300" y="-200" width="600" height="400" fill="#F2E6C4" stroke={OL} strokeWidth="5" /><path d="M-300 -40 Q-100 -80 0 0 T300 40 M-120 -200 Q-80 0 -140 200 M100 -200 Q160 0 120 200" fill="none" stroke="#C9A86A" strokeWidth="10" />
    {[[-200, -120], [180, -130], [-210, 110], [200, 120]].map(([x, y], i) => <rect key={i} x={x - 30} y={y - 24} width="60" height="48" fill="#D8C39A" stroke={OL} strokeWidth="3" />)}
    <path d="M-30 -30 L30 30 M30 -30 L-30 30" stroke="#D7303C" strokeWidth="16" strokeLinecap="round" /><text y="90" textAnchor="middle" fontFamily={TIT3} fontSize="40" fill="#7A4A2A">PLAZA</text></g>,
  foto: () => <g transform="rotate(4)"><rect x="-240" y="-220" width="480" height="460" fill="#FFFFFF" stroke={OL} strokeWidth="5" /><rect x="-210" y="-190" width="420" height="340" fill="#D8E8F6" />
    <rect x="-210" y="60" width="420" height="90" fill="#F4F8FC" /><Pino x={150} y={60} s={0.6} />
    <g transform="translate(-90 70) scale(0.42)"><Cabeza who="X" exp="feliz" t={0} /></g><g transform="translate(70 70) scale(0.42)"><Cabeza who="S" exp="feliz" t={0} /></g>
    <rect x="-210" y="-190" width="420" height="340" fill="#E8C89A" opacity="0.25" /><text y="205" textAnchor="middle" fontFamily={TXT3} fontWeight="700" fontSize="30" fill="#5A4446">Kínder · 2020</text></g>,
  broche: () => <g><circle r="200" fill="#FFE58A" opacity="0.3" style={{ mixBlendMode: 'screen' }} /><path transform="scale(5)" d="M0 -24 L7 -8 L24 -7 L11 4 L15 21 L0 12 L-15 21 L-11 4 L-24 -7 L-7 -8Z" fill="#FFD84A" stroke={OL} strokeWidth="1.2" strokeLinejoin="round" /><path transform="scale(5)" d="M-4 -14 L0 -18 L3 -10Z" fill="#FFFFFF" opacity="0.8" /></g>,
  cartel: () => <g transform="rotate(-4)"><rect x="-220" y="-280" width="440" height="560" fill="#FFF8E6" stroke={OL} strokeWidth="6" /><g transform="translate(0 -60) scale(0.9)"><Cabeza who="X" exp="nervioso" t={0} /></g><text y="200" textAnchor="middle" fontFamily={TIT3} fontSize="92" fill="#D7303C" stroke={OL} strokeWidth="3">¡CAÍSTE!</text></g>,
};
// ======================= textos en pantalla (STYLE_GUIDE §9) =======================
const Contador = ({ n, t }) => { const s = pop(t, 0.3); return <g transform={`translate(1700 92) scale(${s})`}>
  <rect x="-170" y="-40" width="340" height="80" rx="40" fill="#1C2238" opacity="0.88" stroke="#FFD84A" strokeWidth="4" />
  <g transform="translate(-122 18) scale(0.22)"><Regalo x={0} y={0} w={150} h={120} c="#D62839" cs="#9E1A28" cinta="#F2C23C" moño="#F2C23C" /></g>
  <text x="20" y="14" textAnchor="middle" fontFamily={TIT3} fontSize="38" fill="#FFFFFF">REGALO <tspan fill="#FFD84A">{n}</tspan>/12</text></g>; };
// Contador de uvas (v54)
const ContadorUva = ({ n, t }) => { const s = pop(t, 0.3); return <g transform={`translate(1720 92) scale(${s})`}>
  <rect x="-150" y="-42" width="300" height="84" rx="42" fill="#1C2238" opacity="0.9" stroke="#FFD84A" strokeWidth="4" />
  <g transform="translate(-98 4)">{[[-13, -9], [13, -9], [0, -11], [-7, 6], [8, 6], [0, 20]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="10" fill="#8FC93A" stroke="#3E6B14" strokeWidth="2.6" />)}<path d="M0 -20 Q3 -30 12 -33" fill="none" stroke="#7A4A2A" strokeWidth="4.5" strokeLinecap="round" /></g>
  <text x="34" y="14" textAnchor="middle" fontFamily={TIT3} fontSize="40" fill="#FFFFFF">UVA <tspan fill="#FFD84A">{n}</tspan>/12</text></g>; };
const ContadorCita = ({ n, t }) => { const s = pop(t, 0.3); return <g transform={`translate(1690 92) scale(${s})`}>   {/* v55 */}
  <rect x="-180" y="-46" width="360" height="92" rx="20" fill="#3A2440" stroke="#FFE08A" strokeWidth="5" strokeDasharray="16 9" />
  <text y="17" textAnchor="middle" fontFamily={TIT3} fontSize="50" fill="#FFFFFF">CITA <tspan fill="#FFD84A">{n}</tspan>/12</text></g>; };
const Reloj = ({ h, t }) => { const s = pop(t, 0.3); return <g transform={`translate(1700 92) scale(${s})`}>
  <rect x="-180" y="-40" width="360" height="80" rx="40" fill="#1C2238" opacity="0.88" stroke="#FFD84A" strokeWidth="4" />
  <g transform="translate(-130 0)"><circle r="24" fill="#FFF6E0" stroke={OL} strokeWidth="3" /><path d="M0 0 L0 -15 M0 0 L11 6" stroke={OL} strokeWidth="4" strokeLinecap="round" /></g>
  <text x="20" y="14" textAnchor="middle" fontFamily={TIT3} fontSize="38" fill="#FFFFFF">24 DIC · <tspan fill="#FFD84A">{h}</tspan></text></g>; };
const Cartel = ({ txt, t }) => { const s = pop(t, 0.3); const w = txt.length * 26 + 90; return <g transform={`translate(960 960) scale(${s})`}>
  <rect x={-w / 2} y="-44" width={w} height="88" rx="18" fill="#1C2238" opacity="0.92" stroke="#BFD8F0" strokeWidth="5" />
  <text y="16" textAnchor="middle" fontFamily={TIT3} fontSize="46" fill="#FFFFFF">{txt}</text></g>; };
const Lista = ({ items, t }) => <g>{items.map(([n, txt], i) => { const ti = t - i * 0.9; if (ti <= 0) return null; const k = pop(ti, 0.35); const w = txt.length * 24 + 150;
  return <g key={i} transform={`translate(960 ${150 + i * 112 - (1 - k) * 160})`} opacity={Math.min(1, ti / 0.15)}>
    <rect x={-w / 2} y="-44" width={w} height="88" rx="12" fill="#7A4A2A" stroke={OL} strokeWidth="5" />
    <path d={`M${-w / 2 + 10} -30 L${w / 2 - 10} -30`} stroke="#9A6A42" strokeWidth="4" />
    <circle cx={-w / 2 + 50} cy="0" r="32" fill="#E8541E" stroke={OL} strokeWidth="4" /><text x={-w / 2 + 50} y="14" textAnchor="middle" fontFamily={TIT3} fontSize="40" fill="#FFF">{n}</text>
    <text x={-w / 2 + 96} y="15" fontFamily={TIT3} fontSize="42" fill="#FFFFFF">{txt}</text></g>; })}</g>;
const Nota = ({ txt, t, chica }) => { const k = ez(t / 0.35); const lin = txt.length > 26 ? [txt.slice(0, txt.lastIndexOf(' ', 26)), txt.slice(txt.lastIndexOf(' ', 26) + 1)] : [txt];
  return <g transform={`translate(960 ${(chica ? 870 : 560) + (1 - k) * 500}) rotate(-3) scale(${chica ? 0.55 : 1})`}>
    <rect x="-420" y="-200" width="840" height="400" rx="8" fill="#FFFDF2" stroke={OL} strokeWidth="5" />
    {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M-380 ${-110 + i * 70} L380 ${-110 + i * 70}`} stroke="#BFD6EE" strokeWidth="3" />)}
    <path d="M-330 -200 L-330 200" stroke="#F2A0A8" strokeWidth="3" />
    {lin.map((l, i) => <text key={i} y={-10 + i * 90 - (lin.length - 1) * 40} textAnchor="middle" fontFamily={TXT3} fontWeight="700" fontSize="62" fill="#3A2A6A">{l}</text>)}
    <rect x="-60" y="-226" width="120" height="44" fill="#F2E6A0" opacity="0.8" transform="rotate(4)" /></g>; };
const Nieve = ({ t, n = 70 }) => <g>{Array.from({ length: n }).map((_, i) => { const sp = 40 + rnd(i) * 70, x = (rnd(i + 1) * W + Math.sin(t * 0.8 + i) * 30) % W, y = (rnd(i + 2) * H + t * sp) % (H + 20) - 10; const r = 2 + rnd(i + 3) * 5;
  return <circle key={i} cx={x} cy={y} r={r} fill="#FFFFFF" opacity={0.55 + 0.35 * rnd(i + 4)} />; })}</g>;
const Gente = ({ t }) => <g opacity="0.95">{Array.from({ length: 16 }).map((_, i) => { const x = i * 130 - 30 + (i % 2) * 40, y = 1010 + (i % 3) * 30, b = Math.sin(t * 2 + i) * 5; const c = ['#2A2240', '#3A2A4A', '#24304A', '#3A2236'][i % 4];
  return <g key={i} transform={`translate(${x} ${y + b})`}><path d="M-90 120 Q-90 0 0 0 Q90 0 90 120Z" fill={c} /><circle cy="-50" r="58" fill={c} /><circle cx="-18" cy="-70" r="16" fill="#FFFFFF" opacity="0.06" /></g>; })}</g>;
const Brillo = ({ t }) => <g>{Array.from({ length: 50 }).map((_, i) => { const x = rnd(i) * W, y = rnd(i + 7) * H, o = Math.max(0, Math.sin(t * 6 + i * 2.1));
  return <path key={i} transform={`translate(${x} ${y}) scale(${0.6 + o})`} d="M0 -12 L3 -3 L12 0 L3 3 L0 12 L-3 3 L-12 0 L-3 -3Z" fill={['#FFD84A', '#FF8AE0', '#8AE0FF', '#FFFFFF'][i % 4]} opacity={o} />; })}</g>;

// ======================= piezas de la ficha Blox (23 dic): líneas de movimiento, sello, píldora, burbuja y cartel de regla =======================
const Mov = ({ t, y = -560, d = 250 }) => <g stroke={OL} strokeWidth="7" strokeLinecap="round" fill="none">{[-1, 1].map((sd) => [0, 1, 2].map((i) => { const j = Math.sin(t * 22 + i) * 6;
  return <path key={sd + '' + i} d={`M${sd * (d + i * 26 + j)} ${y - 40 + i * 6} Q${sd * (d + 18 + i * 26 + j)} ${y} ${sd * (d + i * 26 + j)} ${y + 40 - i * 6}`} />; }))}</g>;
const Sello = ({ txt, t, bajo }) => { if (t < 0) return null; const k = t < 0.12 ? 2.2 - 1.2 * (t / 0.12) : 1 + 0.04 * Math.max(0, 1 - (t - 0.12) / 0.2) * Math.sin((t - 0.12) * 40); const w = txt.length * (bajo ? 74 : 62) + (bajo ? 96 : 80);
  return <g transform={`translate(960 ${bajo ? 830 : 330}) rotate(-8) scale(${k})`} opacity={Math.min(1, t / 0.06)}>{bajo && <rect x={-w / 2} y="-66" width={w} height="132" rx="14" fill="#FFF6E8" opacity="0.93" />}
    <rect x={-w / 2} y="-66" width={w} height="132" rx="14" fill="none" stroke="#D8242E" strokeWidth="12" />
    <text textAnchor="middle" y="38" fontFamily={TIT3} fontSize="112" fill="#D8242E" letterSpacing="4">{txt}</text></g>; };
const Pildora = ({ txt, t, c = '#E0408A' }) => { const s = pop(t, 0.25); if (s <= 0) return null; const w = txt.length * 30 + 90;
  return <g transform={`translate(960 985) scale(${s})`}><rect x={-w / 2} y="-42" width={w} height="84" rx="42" fill={c} stroke="#FFFFFF" strokeWidth="5" />
    <text textAnchor="middle" y="16" fontFamily={TIT3} fontSize="48" fill="#FFFFFF">{txt}</text></g>; };
const Burbuja = ({ txt, x, y, t }) => { const s = pop(t, 0.3); if (s <= 0) return null; const w = txt.length * 26 + 80;
  return <g transform={`translate(${x} ${y}) scale(${s})`}><circle cx={-w / 2 + 30} cy="70" r="14" fill="#FFFFFF" stroke={OL} strokeWidth="4" /><circle cx={-w / 2 + 6} cy="102" r="8" fill="#FFFFFF" stroke={OL} strokeWidth="4" />
    <rect x={-w / 2} y="-46" width={w} height="92" rx="46" fill="#FFFFFF" stroke={OL} strokeWidth="5" />
    <text textAnchor="middle" y="14" fontFamily={TIT3} fontSize="42" fill="#2B1B24">{txt}</text></g>; };
const Regla = ({ n, txt, t }) => { const k = ez(t / 0.35); if (k <= 0) return null; const w = txt.length * 26 + 160;
  return <g transform={`translate(960 ${-60 + 150 * k})`}><rect x={-w / 2} y="-44" width={w} height="88" rx="12" fill="#7A4A2A" stroke={OL} strokeWidth="5" />
    <circle cx={-w / 2 + 54} r="32" fill="#D8242E" stroke={OL} strokeWidth="4" /><text x={-w / 2 + 54} y="14" textAnchor="middle" fontFamily={TIT3} fontSize="40" fill="#FFF">{n}</text>
    <text x={-w / 2 + 100} y="14" fontFamily={TIT3} fontSize="40" fill="#FFFFFF">{txt}</text></g>; };

// ======================= reproductor de planos (lee el timeline de v52) =======================
import TL from './v52tl.json';
import TL53 from './v53tl.json';
import TL54 from './v54tl.json';
import TLP from './pruebaBlox.json';
import TLS from './story55.json';
import TL56 from './v56tl.json';
// v56: celular que escribe y borra. m: B escribe y borra · W queda escrito · E se envía y falla · L le llega a ella. d = segundos de la línea.
const Chat = ({ m: m0, txt: tx0, t, d }) => { const cor = m0 === 'C' ? tx0.split('>') : null, m = cor ? 'B' : m0, txt = cor ? (t < d * 0.3 ? cor[0] : cor[1]) : tx0; const n = txt.length, te = cor ? Math.min(d * 0.24, n * 0.075 + 0.2) : Math.min(d * (m === 'B' ? 0.5 : 0.7), n * 0.075 + 0.25), db = Math.max(0.5, Math.min(1.1, n * 0.035)), tb = Math.max(te + 0.2, Math.min(d * 0.66, d - db - 0.15));
  let k = m === 'L' ? n : Math.floor(n * Math.max(0, Math.min(1, t / te))); if (m === 'B' && t > tb) k = Math.floor(n * Math.max(0, 1 - (t - tb) / db));
  const borra = m === 'B' && t > tb, env = m === 'E' && t > te + 0.2, ll = m === 'L' ? pop(t - 0.1, 0.3) : 1; const v = txt.slice(0, k); const lin = []; let w = '';
  for (const p of txt.split(' ')) { if ((w + ' ' + p).trim().length > 14 && w) { lin.push(w); w = p; } else w = (w + ' ' + p).trim(); } lin.push(w);
  let c = 0; const vis = lin.map((l) => { const a = v.slice(c, c + l.length); c += l.length + 1; return a; }); const ult = Math.max(0, vis.reduce((q, l, i) => (l ? i : q), 0));
  const alto = lin.length * 50 + 46, y0 = -60 - alto / 2, col = env ? '#FFE1E1' : m === 'L' ? '#FFD9EC' : borra ? '#FFE9C9' : '#E5DBFF';
  return <g transform="rotate(-4)"><rect x="-215" y="-330" width="430" height="660" rx="52" fill="#23252F" stroke={OL} strokeWidth="7" /><rect x="-192" y="-304" width="384" height="608" rx="34" fill="#FBF7FF" />
    <path d="M-192 -214 L-192 -270 Q-192 -304 -158 -304 L158 -304 Q192 -304 192 -270 L192 -214Z" fill={m === 'L' ? '#E0408A' : '#7C5BD6'} /><text y="-244" textAnchor="middle" fontFamily={TIT3} fontSize={m === 'D' ? 32 : 38} fill="#FFF">{m === 'L' ? '¿¿¿???' : m === 'D' ? 'Borrador 43 · Xeno' : 'Sofía ★'}</text>
    <g transform={`scale(${ll})`}><rect x="-176" y={y0} width="352" height={alto} rx="30" fill={col} stroke={env ? '#D62839' : OL} strokeWidth="4" />
      {vis.map((l, i) => <text key={i} x="-154" y={y0 + 60 + i * 50} fontFamily={TXT3} fontWeight="700" fontSize="42" fill="#2B2340">{l}{i === ult && !env && m !== 'L' && (borra || t < te || Math.sin(t * 9) > 0) ? '|' : ''}</text>)}</g>
    {cor && t > d * 0.3 && t < d * 0.62 && <g transform={`translate(0 ${y0 + alto + 44}) scale(${pop(t - d * 0.3, 0.2)})`}><rect x="-150" y="-28" width="300" height="56" rx="28" fill="#F2A33C" stroke={OL} strokeWidth="3" /><text y="12" textAnchor="middle" fontFamily={TIT3} fontSize="30" fill="#2B2340">CORRECTOR ✓</text></g>}
    {m === 'P' && <g transform="translate(0 100)" opacity={Math.sin(t * 9) > -0.3 ? 1 : 0.25}><rect x="-70" y="-30" width="126" height="60" rx="12" fill="#FFF" stroke="#D62839" strokeWidth="8" /><rect x="60" y="-13" width="12" height="26" fill="#D62839" /><rect x="-60" y="-20" width="18" height="40" fill="#D62839" /><text x="12" y="13" textAnchor="middle" fontFamily={TIT3} fontSize="34" fill="#D62839">1 %</text></g>}
    {env && <g transform={`translate(0 ${y0 + alto + 44}) scale(${pop(t - te - 0.2, 0.25)})`}><rect x="-150" y="-28" width="300" height="56" rx="28" fill="#D62839" /><text y="13" textAnchor="middle" fontFamily={TIT3} fontSize="32" fill="#FFF">✕ NO ENTREGADO</text></g>}
    {[0, 1, 2].map((f) => Array.from({ length: 8 }).map((_, i) => <rect key={f + '-' + i} x={-178 + i * 45 + (f % 2) * 6} y={150 + f * 46} width="36" height="36" rx="8" fill={!borra && k < n && m !== 'L' && (k * 5) % 24 === f * 8 + i ? '#7C5BD6' : '#DDD3EE'} />))}
    <g transform={`translate(150 260) scale(${borra ? 1.35 + 0.12 * Math.sin(t * 40) : 1})`}><rect x="-34" y="-26" width="68" height="52" rx="12" fill={borra ? '#D62839' : '#8E82A8'} stroke={OL} strokeWidth="3" /><path d="M-12 -11 L12 11 M12 -11 L-12 11" stroke="#FFF" strokeWidth="7" strokeLinecap="round" /></g></g>; };
const FPSV = 30;
const Oveja = ({ t }) => <g><ellipse cx="0" cy="-330" rx="190" ry="150" fill="#F4F4F8" stroke={OL} strokeWidth="5" />
  {Array.from({ length: 14 }).map((_, i) => { const a = (i / 14) * Math.PI * 2; return <circle key={i} cx={Math.cos(a) * 170} cy={-330 + Math.sin(a) * 135} r="46" fill="#FFFFFF" stroke={OL} strokeWidth="4" />; })}</g>;
const OvejaCapucha = ({ t }) => <g transform="translate(0 -560) scale(1.2)">
  <path d="M-200 -36 Q-214 -262 0 -272 Q214 -262 246 -24 Q160 -70 0 -74 Q-150 -70 -200 -36Z" fill="#FFFFFF" stroke={OL} strokeWidth="4" />
  {[-1, 1].map((sd) => <ellipse key={sd} cx={sd * 205} cy="-30" rx="56" ry="26" fill="#F2E6E0" stroke={OL} strokeWidth="4" transform={`rotate(${sd * (24 + 4 * Math.sin(t * 3))} ${sd * 205} -30)`} />)}
  {Array.from({ length: 13 }).map((_, i) => { const a = Math.PI * (0.96 + i * 1.1 / 12); return <circle key={i} cx={Math.cos(a) * 190} cy={-40 + Math.sin(a) * 220} r="46" fill="#FFFFFF" stroke={OL} strokeWidth="4" />; })}
  {Array.from({ length: 13 }).map((_, i) => { const a = Math.PI * (0.96 + i * 1.1 / 12); return <circle key={'b' + i} cx={Math.cos(a) * 184} cy={-44 + Math.sin(a) * 214} r="40" fill="#FFFFFF" />; })}</g>;
// elenco: usa los personajes propios (elenco.jsx); v52 y v53 siguen con los viejos. Al entrar caminan de perfil.
const PJv = ({ c, t, ta, elenco }) => { const g = c.gesto; const k = g ? sm((t - g[0]) / 0.35) : 0; const habla = (c.habla || []).some(([a, b]) => t >= a && t < b);
  const ent = c.entra ? 1 - ez((t - ta) / 0.9) : 0;   // entra caminando desde un lado en los planos abiertos
  const pasos = c.entra && ent > 0 ? Math.abs(Math.sin((t - ta) * 9)) * 14 : 0; const Cue = elenco ? CuerpoE : Cuerpo;
  return <g transform={`translate(${c.x + ent * (c.entra || 0) * 320} ${c.y - pasos}) scale(${c.s})`}>{c.oveja && <Oveja t={t} />}{elenco && c.entra && ent > 0.06 ? <CuerpoE who={c.who} t={t} exp={c.exp} habla={habla} vista="lado" anda dir={-Math.sign(c.entra)} /> : <Cue who={c.who} t={t + (c.who === 'S' ? 0.7 : c.who === 'K' ? 1.3 : c.who === 'MT' ? 2.1 : 0)} exp={c.exp} look={c.look || 0} habla={habla} pose={c.pose || 'abajo'} poseB={g ? g[1] : undefined} k={k} />}{c.oveja && <OvejaCapucha t={t} />}{c.mov && <Mov t={t} y={c.mov[0]} d={c.mov[1]} />}</g>; };
const VideoTL = ({ TL, elenco }) => { const f = useCurrentFrame(), t = f / FPSV;
  const P = TL.planos.find((p) => t >= p.a && t < p.b) || TL.planos[t < TL.planos[0].a ? 0 : TL.planos.length - 1];
  const u = (t - P.a) / (P.b - P.a), tl = t - P.a;
  let z = P.z0 + (P.z1 - P.z0) * sm(u); const panX = P.pan ? P.pan * (sm(u) - 0.5) : 0; const wb = P.barrido && tl < 0.28 ? 1 - ez(tl / 0.28) : 0;
  if (P.golpe !== undefined && t >= P.golpe) z += 0.08 * Math.max(0, 1 - (t - P.golpe) / 0.35) * Math.sin(Math.min(1, (t - P.golpe) / 0.12) * Math.PI / 2);
  const ts = P.susto !== undefined ? t - P.susto : -1; const sh = ts >= 0 && ts < 0.25 ? 9 * (1 - ts / 0.25) * Math.sin(ts * 2 * Math.PI * 12) : 0;
  const Set = SETS[P.set] || SETS.sala; const [tc, to] = TINTE[P.set] || ['#000', 0];
  const fx = P.fx || [];
  const esObj = P.view === 'obj';
  return <AbsoluteFill style={{ background: '#000' }}>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}><Defs3 /><DefsPJ />{elenco && <DefsElenco />}
      <g transform={`translate(${sh - panX - wb * 260} ${sh * 0.3})`} style={wb > 0 ? { filter: `blur(${wb * 16}px)` } : undefined}>
        <g transform={`translate(${P.cx} ${P.cy}) scale(${z * P.bgS * (elenco ? 1 + Math.abs(P.pan || 0) / 1500 + wb * 0.3 : 1)}) translate(${-P.cx} ${-P.cy})`}>
          {P.set2 && <defs><clipPath id="mitI"><rect x="-2000" y="-2000" width="2952" height="5000" /></clipPath><clipPath id="mitD"><rect x="968" y="-2000" width="3000" height="5000" /></clipPath></defs>}
          {P.set2 ? <g><g clipPath="url(#mitI)"><g transform="translate(-520 0)"><Set t={t} /></g></g><g clipPath="url(#mitD)"><g transform="translate(330 0)">{SETS[P.set2]({ t })}</g></g></g>
            : <g style={{ filter: `blur(${P.blur}px)` }}><Set t={t} carteles={P.carteles} /></g>}
        </g>
        <rect width={W} height={H} fill={tc} opacity={to} style={{ mixBlendMode: 'multiply' }} />
        {esObj && <rect width={W} height={H} fill="#140C1C" opacity="0.35" />}
        {fx.includes('corazones') && <Corazones t={t} n={11} />}
        <g transform={`translate(${P.cx} ${P.cy}) scale(${z}) translate(${-P.cx} ${-P.cy})`}>
          <g style={fx.includes('silueta') ? { filter: 'brightness(0.05)' } : undefined}>{P.pj.map((c, i) => <PJv key={i} c={c} t={t} ta={P.a} elenco={elenco} />)}</g>
          {esObj && P.obj && OBJ[P.obj] && <g transform={`translate(960 ${P.objY || 540}) scale(${P.objS || 1.25})`} filter="url(#rim3)">
            <circle r="330" fill="#FFE6B0" opacity="0.18" style={{ mixBlendMode: 'screen' }} />{OBJ[P.obj]({ t: tl })}</g>}
          {!esObj && P.obj && OBJ[P.obj] && <g transform={`translate(${P.objX || 1360} 760) scale(0.55)`} filter="url(#rim3)">{OBJ[P.obj]({ t: tl })}</g>}
        </g>
        {P.chat && <g transform={esObj ? `translate(960 545) scale(${1.32 * z * (P.objS > 1.3 ? 1.12 : 1)})` : 'translate(1390 560) scale(1.2)'} filter="url(#rim3)"><Chat m={P.chat[0]} txt={P.chat[1]} t={t - P.chat[2]} d={P.chat[3]} /></g>}
        {P.set2 && <g><rect x="951" y="-20" width="18" height="1120" fill="#FFF8E6" /><path d={`M960 0 ${Array.from({ length: 12 }).map((_, i) => `L${960 + (i % 2 ? 1 : -1) * (22 + 14 * Math.sin(t * 22 + i))} ${(i + 1) * 90}`).join(' ')}`} fill="none" stroke="#FFD84A" strokeWidth="12" strokeLinejoin="round" /></g>}
        {P.pizarra && <Pizarra txt={P.pizarra[0]} pie={P.pizarra[1]} t={t - P.pizarra[2]} />}
        {P.susto !== undefined && P.pj.length > 0 && <Lineas x={P.pj[0].x} y={P.pj[0].y - P.pj[0].s * 600} t={ts} />}
        {fx.includes('gente') && <g style={{ filter: 'blur(2px)' }}><Gente t={t} /></g>}
        {fx.includes('nieve') && <Nieve t={t} />}
        {fx.includes('brillo') && <Brillo t={t} />}
        {Array.from({ length: 12 }).map((_, i) => <circle key={i} cx={(rnd(i + 40) * W + t * 12 * (i % 3)) % W} cy={rnd(i + 70) * H * 0.9 - (t * 8) % 200} r={10 + rnd(i) * 24} fill="#FFE2C8" opacity={0.1 + 0.08 * Math.sin(t * 2 + i)} style={{ mixBlendMode: 'screen' }} />)}
      </g>
      <defs><radialGradient id="vinV" cx="0.5" cy="0.48" r="0.72"><stop offset="0.5" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#1E0806" stopOpacity="0.72" /></radialGradient></defs>
      <rect width={W} height={H} fill="url(#vinV)" />
      {P.nota && <Nota txt={P.nota} t={tl - 0.1} chica={!!P.obj} />}
      {P.lista && <g transform={!elenco ? undefined : P.pj.length ? 'translate(-448 120) scale(0.8)' : P.nota ? undefined : `translate(-192 ${440 - P.lista.length * 68}) scale(1.2)`}><Lista items={P.lista} t={t - (P.listaA !== undefined ? P.listaA : P.a) - 0.15} /></g>}
      {P.etq && <g transform={`translate(${P.etq[1]} ${P.etq[2]}) scale(1.45) translate(${-P.etq[1]} ${-P.etq[2]})`}><Etiqueta txt={P.etq[0]} x={P.etq[1]} y={P.etq[2]} t={t - P.etq[3]} fx={P.etq[4]} fy={P.etq[5]} /></g>}
      {P.kw && <Impacto txt={P.kw[0]} x={P.kw[1]} y={P.kw[2]} t={t - P.kw[3]} />}
      {P.cartel && <Cartel txt={P.cartel} t={tl - 0.2} />}
      {P.num && (elenco ? <ContadorUva n={P.num} t={P.numPop ? tl : 1} /> : <Contador n={P.num} t={P.numPop ? tl : 1} />)}
      {P.cita && <ContadorCita n={P.cita} t={P.citaPop ? tl : 1} />}
      {P.apagon !== undefined && t >= P.apagon && <rect width={W} height={H} fill="#05040E" opacity={0.86 * Math.min(1, (t - P.apagon) / 0.08)} />}
      {P.reloj && <Reloj h={P.reloj} t={P.relojPop ? tl : 1} />}
      {P.rot && <Rotulo2 txt={P.rot} t={P.rotA !== undefined ? t - P.rotA : tl} />}
      {P.piensa && <Burbuja txt={P.piensa[0]} x={P.piensa[1] + (elenco ? 290 : 0)} y={P.piensa[2]} t={t - P.piensa[3]} />}
      {P.pildora && <Pildora txt={P.pildora[0]} t={t - P.pildora[1]} c={P.pildora[2]} />}
      {P.regla && <Regla n={P.regla[0]} txt={P.regla[1]} t={tl} />}
      {P.sello && <Sello txt={P.sello[0]} t={t - P.sello[1]} bajo={elenco} />}
      {P.flash && <rect width={W} height={H} fill="#FFFFFF" opacity={Math.max(0, 1 - tl / 0.2)} />}
      {P.fadeIn && <rect width={W} height={H} fill="#000" opacity={Math.max(0, 1 - tl / 0.3)} />}
      <Grano f={f} />
    </svg></AbsoluteFill>; };
const VideoN4 = () => <VideoTL TL={TL} />;
const Video53 = () => <VideoTL TL={TL53} />;
const Video54 = () => <VideoTL TL={TL54} elenco />;
const Story55 = () => <VideoTL TL={TLS} elenco />;
const PruebaBlox = () => <VideoTL TL={TLP} elenco />;
// Miniatura v52 (regla 9 del 13 dic): el mismo dibujo del video, 2 personajes grandes, 2 etiquetas y 2 palabras.
const Thumb52 = () => { const t = 1.2; return <AbsoluteFill style={{ background: '#000' }}>
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}><Defs3 /><DefsPJ />
    <g transform="translate(960 540) scale(1.25) translate(-960 -540)" style={{ filter: 'blur(3px)' }}><Pasillo t={t} /></g>
    <rect width={W} height={H} fill="#1A1238" opacity="0.35" />
    <circle cx="1350" cy="430" r="520" fill="#FF7AB0" opacity="0.22" style={{ mixBlendMode: 'screen' }} />
    <circle cx="520" cy="480" r="460" fill="#7AC8FF" opacity="0.18" style={{ mixBlendMode: 'screen' }} />
    <g transform="translate(560 1560) scale(1.75)"><Cuerpo who="X" exp="sorprendido" t={t} look={0.6} pose="cara" /></g>
    <g transform="translate(1390 1560) scale(1.75)"><Cuerpo who="S" exp="sonrisa" t={t} look={-0.7} pose="cadera" /></g>
    <g transform="translate(960 790) scale(0.62)" filter="url(#rim3)"><Caja t={0} /></g>
    <Corazones t={1.7} n={10} />
    <defs><radialGradient id="vinT" cx="0.5" cy="0.5" r="0.72"><stop offset="0.55" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#120616" stopOpacity="0.75" /></radialGradient></defs>
    <rect width={W} height={H} fill="url(#vinT)" />
    {[['TÚ', 330, 150, '#5CE8FF'], ['TU CRUSH', 1580, 150, '#FF6FD8']].map(([txt, x, y, c]) => <g key={txt} transform={`translate(${x} ${y})`}>
      <text textAnchor="middle" fontFamily={TIT3} fontSize="96" fill={c} stroke="#14101E" strokeWidth="16" paintOrder="stroke" strokeLinejoin="round">{txt}</text></g>)}
    <g transform="translate(960 1010) rotate(-3)"><text textAnchor="middle" fontFamily={TIT3} fontSize="190" fill="#FFD84A" stroke="#2B1B24" strokeWidth="34" paintOrder="stroke" strokeLinejoin="round">12 REGALOS</text>
      <text textAnchor="middle" fontFamily={TIT3} fontSize="190" fill="#FFD84A" stroke="#FFD84A" strokeWidth="2">12 REGALOS</text></g>
  </svg></AbsoluteFill>; };
// Miniatura v53 (regla 9): mismo dibujo; Xeno en pánico, Sofía con su maleta en tu sala, TÚ / TU CRUSH, "¿EN MI CASA?".
const Thumb53 = () => { const t = 1.2; return <AbsoluteFill style={{ background: '#000' }}>
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}><Defs3 /><DefsPJ />
    <g transform="translate(960 540) scale(1.2) translate(-960 -540)" style={{ filter: 'blur(3px)' }}><SalaFondo t={t} /><Sofa /></g>
    <rect width={W} height={H} fill="#2A0E08" opacity="0.3" />
    <circle cx="1380" cy="430" r="520" fill="#FF7AB0" opacity="0.2" style={{ mixBlendMode: 'screen' }} />
    <circle cx="520" cy="480" r="460" fill="#FFC86A" opacity="0.2" style={{ mixBlendMode: 'screen' }} />
    <g transform="translate(560 1560) scale(1.75)"><Cuerpo who="X" exp="asustado" t={t} look={0.6} pose="cara" /></g>
    <g transform="translate(1400 1560) scale(1.75)"><Cuerpo who="S" exp="sonrisa" t={t} look={-0.7} pose="saluda" /></g>
    <g transform="translate(1690 900) rotate(6)" filter="url(#rim3)"><rect x="-110" y="-150" width="220" height="280" rx="24" fill="#7C5BD6" stroke={OL} strokeWidth="6" /><rect x="-50" y="-200" width="100" height="60" rx="20" fill="none" stroke={OL} strokeWidth="14" /><path d="M-110 -40 L110 -40" stroke="#5A3FAE" strokeWidth="10" /><circle cx="-60" cy="60" r="16" fill="#FFD84A" stroke={OL} strokeWidth="3" /></g>
    <Corazones t={1.7} n={8} /><Nieve t={2} n={40} />
    <defs><radialGradient id="vinT3" cx="0.5" cy="0.5" r="0.72"><stop offset="0.55" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#160608" stopOpacity="0.75" /></radialGradient></defs>
    <rect width={W} height={H} fill="url(#vinT3)" />
    {[['TÚ', 330, 150, '#5CE8FF'], ['TU CRUSH', 1580, 150, '#FF6FD8']].map(([txt, x, y, c]) => <g key={txt} transform={`translate(${x} ${y})`}>
      <text textAnchor="middle" fontFamily={TIT3} fontSize="96" fill={c} stroke="#14101E" strokeWidth="16" paintOrder="stroke" strokeLinejoin="round">{txt}</text></g>)}
    <g transform="translate(960 1010) rotate(-3)"><text textAnchor="middle" fontFamily={TIT3} fontSize="180" fill="#FFD84A" stroke="#2B1B24" strokeWidth="34" paintOrder="stroke" strokeLinejoin="round">¿EN MI CASA?</text>
      <text textAnchor="middle" fontFamily={TIT3} fontSize="180" fill="#FFD84A" stroke="#FFD84A" strokeWidth="2">¿EN MI CASA?</text></g>
  </svg></AbsoluteFill>; };
// Miniatura v54 (regla 9): mismo dibujo; patio de noche con fuegos, Xeno en shock, Sofía con su lista, TÚ / TU CRUSH, "DESEO #12".
const Thumb54 = () => { const t = 1.2; return <AbsoluteFill style={{ background: '#000' }}>
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}><Defs3 /><DefsPJ /><DefsElenco />
    <g transform="translate(960 540) scale(1.2) translate(-960 -540)" style={{ filter: 'blur(3px)' }}>{SETS.sala({ t })}</g>
    <rect width={W} height={H} fill="#1A0A30" opacity="0.28" />
    <circle cx="1380" cy="430" r="520" fill="#FF7AB0" opacity="0.22" style={{ mixBlendMode: 'screen' }} />
    <circle cx="520" cy="480" r="460" fill="#7AC8FF" opacity="0.2" style={{ mixBlendMode: 'screen' }} />
    <Brillo t={0.9} />
    <g transform="translate(560 1560) scale(1.75)"><CuerpoE who="X" exp="sorprendido" t={t} look={0.6} pose="cara" /></g>
    <g transform="translate(1440 1560) scale(1.75)"><CuerpoE who="S" exp="avergonzado" t={t} look={-0.7} pose="celu" /></g>
    <g transform="translate(1000 520) rotate(-6)" filter="url(#rim3)"><rect x="-190" y="-230" width="380" height="460" rx="10" fill="#FFFDF2" stroke={OL} strokeWidth="6" />
      {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M-160 ${-150 + i * 70} L160 ${-150 + i * 70}`} stroke="#BFD6EE" strokeWidth="4" />)}
      <text y="150" textAnchor="middle" fontFamily={TXT3} fontWeight="700" fontSize="64" fill="#D62839">12. Xeno</text>
      <path d="M-170 175 L170 175" stroke="#D62839" strokeWidth="6" /></g>
    <Corazones t={1.7} n={8} />
    <defs><radialGradient id="vinT4" cx="0.5" cy="0.5" r="0.72"><stop offset="0.55" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#060616" stopOpacity="0.75" /></radialGradient></defs>
    <rect width={W} height={H} fill="url(#vinT4)" />
    {[['TÚ', 170, 150, '#5CE8FF'], ['TU CRUSH', 1580, 150, '#FF6FD8']].map(([txt, x, y, c]) => <g key={txt} transform={`translate(${x} ${y})`}>
      <text textAnchor="middle" fontFamily={TIT3} fontSize="96" fill={c} stroke="#14101E" strokeWidth="16" paintOrder="stroke" strokeLinejoin="round">{txt}</text></g>)}
    <g transform="translate(960 1010) rotate(-3)"><text textAnchor="middle" fontFamily={TIT3} fontSize="190" fill="#FFD84A" stroke="#2B1B24" strokeWidth="34" paintOrder="stroke" strokeLinejoin="round">DESEO #12</text>
      <text textAnchor="middle" fontFamily={TIT3} fontSize="190" fill="#FFD84A" stroke="#FFD84A" strokeWidth="2">DESEO #12</text></g>
  </svg></AbsoluteFill>; };
// v56: letrero gigante para comparar «EN SERIO» y «ENSERIO» (y la tarea corregida en rojo)
const Pizarra = ({ txt, pie, t }) => { const hoja = pie.startsWith('TAREA'), k = pop(t, 0.3), n = Math.floor(txt.length * Math.min(1, Math.max(0, (t - 0.25) / 0.7)));
  return <g transform={`translate(960 520) scale(${k}) rotate(${hoja ? -3 : 0})`}><rect x="-640" y="-270" width="1280" height="540" rx="22" fill={hoja ? '#FFFDF4' : '#1F5A43'} stroke={hoja ? OL : '#8A5A34'} strokeWidth={hoja ? 6 : 26} />
    {hoja && [-150, -60, 30, 120, 210].map((y) => <path key={y} d={`M-600 ${y} L600 ${y}`} stroke="#BFD6EE" strokeWidth="4" />)}
    <text y={hoja ? 24 : 40} textAnchor="middle" fontFamily={TIT3} fontSize={hoja ? 170 : 220} fill={hoja ? '#2B2340' : '#FFFDF2'}>{txt.slice(0, n)}</text>
    {hoja && t > 1.1 && <ellipse cy="-35" rx="380" ry="135" fill="none" stroke="#D62839" strokeWidth="14" strokeDasharray="1750" strokeDashoffset={1750 * (1 - Math.min(1, (t - 1.1) / 0.5))} />}
    <g transform="translate(0 270)"><rect x={-pie.length * 17 - 50} y="-42" width={pie.length * 34 + 100} height="84" rx="42" fill={pie === 'BRUNO' ? '#A3174C' : '#1D8443'} stroke={OL} strokeWidth="5" /><text y="18" textAnchor="middle" fontFamily={TIT3} fontSize="50" fill="#FFF">{pie}</text></g></g>; };
const Video56 = () => <VideoTL TL={TL56} elenco />;
// Miniatura v56 (regla 9): mismo dibujo; Xeno en pánico, Sofía leyendo lo que él borró.
const Thumb56 = () => { const t = 1.2; return <AbsoluteFill style={{ background: '#000' }}>
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}><Defs3 /><DefsPJ /><DefsElenco />
    <g transform="translate(960 540) scale(1.2) translate(-960 -540)" style={{ filter: 'blur(3px)' }}>{SETS.pasillof({ t })}</g>
    <rect width={W} height={H} fill="#1A1238" opacity="0.4" />
    <circle cx="1400" cy="430" r="520" fill="#FF7AB0" opacity="0.25" style={{ mixBlendMode: 'screen' }} /><circle cx="500" cy="480" r="460" fill="#7AC8FF" opacity="0.2" style={{ mixBlendMode: 'screen' }} />
    <g transform="translate(470 1560) scale(1.75)"><CuerpoE who="X" exp="asustado" t={t} look={0.6} pose="cara" /></g>
    <g transform="translate(1490 1560) scale(1.75)"><CuerpoE who="S" exp="enamorado" t={t} look={-0.7} pose="celu" /></g>
    <g transform="translate(965 430) scale(1.0)" filter="url(#rim3)"><Chat m="W" txt="me gustas" t={1.5} d={2} /></g>
    <path d="M795 393 L1120 367" stroke="#D62839" strokeWidth="16" strokeLinecap="round" />
    <Corazones t={1.7} n={8} />
    <defs><radialGradient id="vinT6" cx="0.5" cy="0.5" r="0.72"><stop offset="0.55" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#060616" stopOpacity="0.7" /></radialGradient></defs><rect width={W} height={H} fill="url(#vinT6)" />
    {[['TÚ', 170, 150, '#5CE8FF'], ['TU CRUSH', 1640, 150, '#FF6FD8']].map(([txt, x, y, c]) => <g key={txt} transform={`translate(${x} ${y})`}><text textAnchor="middle" fontFamily={TIT3} fontSize="96" fill={c} stroke="#14101E" strokeWidth="16" paintOrder="stroke" strokeLinejoin="round">{txt}</text></g>)}
    <g transform="translate(960 1000) rotate(-3)"><text textAnchor="middle" fontFamily={TIT3} fontSize="185" fill="#FFD84A" stroke="#2B1B24" strokeWidth="34" paintOrder="stroke" strokeLinejoin="round">¡LO BORRÉ!</text></g>
  </svg></AbsoluteFill>; };
registerRoot(() => <>
  <Composition id="V56" component={Video56} durationInFrames={Math.ceil(TL56.dur * FPSV)} fps={FPSV} width={W} height={H} />
  <Composition id="THUMB56" component={Thumb56} durationInFrames={1} fps={FPSV} width={W} height={H} />
  <Composition id="THUMB54" component={Thumb54} durationInFrames={1} fps={FPSV} width={W} height={H} />
  <Composition id="THUMB53" component={Thumb53} durationInFrames={1} fps={FPSV} width={W} height={H} />
  <Composition id="THUMB52" component={Thumb52} durationInFrames={1} fps={FPSV} width={W} height={H} />
  <Composition id="V52" component={VideoN4} durationInFrames={Math.ceil(TL.dur * FPSV)} fps={FPSV} width={W} height={H} />
  <Composition id="V53" component={Video53} durationInFrames={Math.ceil(TL53.dur * FPSV)} fps={FPSV} width={W} height={H} />
  <Composition id="PRUEBA-BLOX" component={PruebaBlox} durationInFrames={Math.ceil(TLP.dur * FPSV)} fps={FPSV} width={W} height={H} />
  <Composition id="STORY55" component={Story55} durationInFrames={Math.ceil(TLS.dur * FPSV)} fps={FPSV} width={W} height={H} />
  <Composition id="V54" component={Video54} durationInFrames={Math.ceil(TL54.dur * FPSV)} fps={FPSV} width={W} height={H} />
</>);
