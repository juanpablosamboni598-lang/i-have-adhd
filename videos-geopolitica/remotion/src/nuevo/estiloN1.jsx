// Estilo nuevo N1 (18 dic 2026): motor hecho desde cero según estilo-nuevo/FICHA_COMPETENCIA.md.
// Nada de este archivo sale de los motores viejos (indexV**, piezas, kit2d, chars*.json).
// Se mantiene solo la ropa, los accesorios y el estilo de los personajes (Xeno: gorra negra con visera
// amarilla y "?", buzo verde con "?"; Sofía: pelo largo castaño, broche de estrella, blusa blanca y chaqueta lila).
// Reglas del estilo: una luz por escena, decorado completo en perspectiva, el personaje actúa con algo,
// primeros planos con ojos grandes y brillantes, insertos en vacío morado, rótulo de tiempo y palabra grande.
import React from 'react';
import { registerRoot, Composition, useCurrentFrame, AbsoluteFill } from 'remotion';

const W = 1920, H = 1080, FPS = 60;
const FONT = "'Inter Display', Inter, Arial, sans-serif";
const INK = '#1A1527';
const ez = (t) => (t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t));
const rnd = (k) => { const x = Math.sin(k * 91.7 + 17.3) * 43758.5453; return x - Math.floor(x); };
const pop = (t, d = 0.35) => { if (t <= 0) return 0; if (t >= d) return 1; const u = t / d; return 1 + 2.2 * Math.pow(u - 1, 3) + 1.2 * Math.pow(u - 1, 2); };

// ---------- Paletas de personajes ----------
const PIEL = { base: '#F1EEF7', sombra: '#C9C2DC', rubor: '#FF7FA6' };
const PAL = {
  X: { pelo: '#6A3F22', peloL: '#A06A42', gorra: '#1E1C27', gorraL: '#3B3848', visera: '#F5C21B', viseraS: '#C38F07',
    ropa: '#22A54E', ropaS: '#14783A', ropaL: '#5BD585', iris: ['#9A7BFF', '#3A2290'] },
  S: { pelo: '#6B3B22', peloL: '#A8693F', ropa: '#A486DE', ropaS: '#7559B6', ropaL: '#C9B4F2', blusa: '#FBFAFF',
    iris: ['#E2A75C', '#7A4313'], broche: '#FFD23F' },
};

// ---------- Ojos grandes con brillo ----------
const Ojo = ({ x, y, exp, iris, look = 0, blink, id, lado, pestana }) => {
  const g = `${id}ir${lado}`;
  if (blink || exp === 'feliz') {
    const d = exp === 'feliz' ? 'M-30 8 Q0 -30 30 8' : 'M-30 0 Q0 10 30 0';
    return <g transform={`translate(${x} ${y})`}><path d={d} fill="none" stroke={INK} strokeWidth="9" strokeLinecap="round" /></g>;
  }
  const sorp = exp === 'sorprendido';
  const ry = sorp ? 46 : 40, rx = sorp ? 33 : 31;
  const ir = sorp ? [15, 20] : [23, 30];
  const lx = look * 7;
  return (
    <g transform={`translate(${x} ${y})`}>
      <defs><linearGradient id={g} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={iris[1]} /><stop offset="1" stopColor={iris[0]} /></linearGradient></defs>
      <ellipse rx={rx} ry={ry} fill="#FFFFFF" stroke={INK} strokeWidth="6" />
      {exp === 'enamorado'
        ? <path transform={`translate(${lx} 6) scale(1.25)`} d="M0 14 C-22 -2 -16 -20 0 -10 C16 -20 22 -2 0 14Z" fill="#FF4F8B" stroke="#B3164F" strokeWidth="3" />
        : <g>
          <ellipse cx={lx} cy={6} rx={ir[0]} ry={ir[1]} fill={`url(#${g})`} />
          <ellipse cx={lx} cy={8} rx={ir[0] * 0.45} ry={ir[1] * 0.5} fill={INK} />
        </g>}
      <circle cx={lx - 9} cy={-12} r={sorp ? 6 : 9.5} fill="#FFFFFF" />
      <circle cx={lx + 9} cy={16} r={sorp ? 2.5 : 4} fill="#FFFFFF" opacity="0.9" />
      <path d={`M${-rx - 3} -6 Q0 ${-ry - 14} ${rx + 3} -6`} fill="none" stroke={INK} strokeWidth="8" strokeLinecap="round" />
      {pestana && <path d={`M${lado * (rx - 2)} -16 l${lado * 14} -10`} stroke={INK} strokeWidth="6" strokeLinecap="round" />}
    </g>
  );
};

const Boca = ({ exp, habla, t }) => {
  const abre = habla ? 0.5 + 0.5 * Math.sin(t * 22) * Math.sin(t * 7.3) : 0;
  if (exp === 'nervioso' && abre < 0.35) return <path d="M-26 60 q6.5 -9 13 0 t13 0 t13 0 t13 0" fill="none" stroke={INK} strokeWidth="6" strokeLinecap="round" />;
  if (exp === 'sorprendido' || abre >= 0.35) {
    const k = exp === 'sorprendido' ? 1 : 0.55 + abre * 0.5;
    return <g transform={`translate(0 ${52}) scale(1 ${k})`}>
      <path d="M-18 0 Q0 -6 18 0 Q15 34 0 36 Q-15 34 -18 0Z" fill="#6B1F35" stroke={INK} strokeWidth="5" strokeLinejoin="round" />
      <ellipse cx="0" cy="26" rx="9" ry="6" fill="#FF7E93" />
    </g>;
  }
  if (exp === 'feliz' || exp === 'enamorado' || exp === 'sonrisa') return <path d="M-26 50 Q0 78 26 50" fill="none" stroke={INK} strokeWidth="7" strokeLinecap="round" />;
  if (exp === 'avergonzado') return <path d="M-14 60 Q0 54 14 60" fill="none" stroke={INK} strokeWidth="6" strokeLinecap="round" />;
  return <path d="M-14 58 L14 58" stroke={INK} strokeWidth="6" strokeLinecap="round" />;
};

const CEJA = {
  normal: [-6, 0], sorprendido: [-22, 0], nervioso: [-4, 10], avergonzado: [-4, 10], feliz: [-10, 0], enamorado: [-12, 0], sonrisa: [-8, 0], enojado: [4, -12],
};

// Cabeza: origen en el centro de la cara. Radio ~118.
const Cabeza = ({ who, exp = 'normal', t, look = 0, habla, id, rim = '#9FD3FF' }) => {
  const p = PAL[who];
  const blink = (t + (who === 'S' ? 1.3 : 0)) % 3.7 > 3.58;
  const [cy, inc] = CEJA[exp] || CEJA.normal;
  const rub = exp === 'avergonzado' || exp === 'enamorado' ? 0.85 : 0.4;
  return (
    <g>
      <defs>
        <radialGradient id={`${id}sk`} cx="0.36" cy="0.3" r="0.85"><stop offset="0" stopColor="#FFFFFF" /><stop offset="0.6" stopColor={PIEL.base} /><stop offset="1" stopColor={PIEL.sombra} /></radialGradient>
        <linearGradient id={`${id}rim`} x1="0" y1="0" x2="1" y2="0"><stop offset="0.55" stopColor={rim} stopOpacity="0" /><stop offset="1" stopColor={rim} stopOpacity="0.95" /></linearGradient>
      </defs>
      {who === 'S' && <path d="M-150 -30 Q-178 -176 0 -180 Q178 -176 150 -30 L178 250 Q130 300 92 246 L62 70 L-62 70 L-92 246 Q-130 300 -178 250Z" fill={p.pelo} stroke={INK} strokeWidth="6" />}
      <ellipse cx="-120" cy="14" rx="17" ry="24" fill={PIEL.base} stroke={INK} strokeWidth="5" />
      <ellipse cx="120" cy="14" rx="17" ry="24" fill={PIEL.sombra} stroke={INK} strokeWidth="5" />
      <path d="M-122 -10 Q-124 -112 0 -116 Q124 -112 122 -10 Q118 82 0 104 Q-118 82 -122 -10Z" fill={`url(#${id}sk)`} stroke={INK} strokeWidth="7" />
      <path d="M-122 -10 Q-124 -112 0 -116 Q124 -112 122 -10 Q118 82 0 104 Q-118 82 -122 -10Z" fill="none" stroke={`url(#${id}rim)`} strokeWidth="9" />
      <ellipse cx="-70" cy="46" rx="26" ry="14" fill={PIEL.rubor} opacity={rub} />
      <ellipse cx="70" cy="46" rx="26" ry="14" fill={PIEL.rubor} opacity={rub} />
      {exp === 'avergonzado' && [-82, -70, -58, 58, 70, 82].map((x, i) => <path key={i} d={`M${x} 38 l-8 16`} stroke="#E0457A" strokeWidth="4" strokeLinecap="round" />)}
      <Ojo x={-46} y={8} exp={exp} iris={p.iris} look={look} blink={blink} id={id} lado={-1} pestana={who === 'S'} />
      <Ojo x={46} y={8} exp={exp} iris={p.iris} look={look} blink={blink} id={id} lado={1} pestana={who === 'S'} />
      <path d={`M-74 ${-40 + cy + inc} Q-48 ${-52 + cy} -22 ${-42 + cy}`} fill="none" stroke={INK} strokeWidth="9" strokeLinecap="round" />
      <path d={`M22 ${-42 + cy} Q48 ${-52 + cy} 74 ${-40 + cy + inc}`} fill="none" stroke={INK} strokeWidth="9" strokeLinecap="round" />
      <Boca exp={exp} habla={habla} t={t} />
      {exp === 'nervioso' && <path transform={`translate(112 ${-56 + (t * 40) % 30})`} d="M0 -18 Q12 4 0 12 Q-12 4 0 -18Z" fill="#8FD8FF" stroke={INK} strokeWidth="4" />}
      {who === 'X' && <g>
        <path d="M-118 -34 L-96 -2 L-84 -40 L-60 -6 L-44 -46 L-20 -10 L0 -48 L22 -12 L42 -48 L64 -10 L84 -44 L100 -4 L120 -36 L120 -66 L-120 -66Z" fill={p.pelo} stroke={INK} strokeWidth="6" strokeLinejoin="round" />
        <path d="M-60 -40 L-52 -18 M20 -42 L28 -22" stroke={p.peloL} strokeWidth="6" strokeLinecap="round" />
        <path d="M-128 -52 Q-126 -168 0 -172 Q126 -168 128 -52Z" fill={p.gorra} stroke={INK} strokeWidth="7" />
        <path d="M-70 -150 Q-40 -168 10 -166" fill="none" stroke={p.gorraL} strokeWidth="10" strokeLinecap="round" />
        <path d="M0 -172 L0 -60" stroke={p.gorraL} strokeWidth="4" opacity="0.6" />
        <path d="M-140 -54 Q0 -18 140 -54 Q146 -36 128 -28 Q0 6 -128 -28 Q-146 -36 -140 -54Z" fill={p.visera} stroke={INK} strokeWidth="6" strokeLinejoin="round" />
        <path d="M-120 -32 Q0 0 120 -32" fill="none" stroke={p.viseraS} strokeWidth="6" />
        <circle cx="0" cy="-108" r="30" fill={p.visera} stroke={INK} strokeWidth="6" />
        <text x="0" y="-92" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="46" fill={INK}>?</text>
      </g>}
      {who === 'S' && <g>
        <path d="M-124 -14 Q-118 -150 0 -156 Q118 -150 124 -14 Q100 -76 58 -70 Q40 -40 16 -74 Q-14 -42 -38 -76 Q-84 -82 -124 -14Z" fill={p.pelo} stroke={INK} strokeWidth="6" strokeLinejoin="round" />
        <path d="M-70 -120 Q-30 -142 20 -140" fill="none" stroke={p.peloL} strokeWidth="9" strokeLinecap="round" />
        <path transform="translate(84 -104) rotate(14)" d="M0 -24 L7 -8 L24 -7 L11 4 L15 21 L0 12 L-15 21 L-11 4 L-24 -7 L-7 -8Z" fill={p.broche} stroke={INK} strokeWidth="4" strokeLinejoin="round" />
      </g>}
    </g>
  );
};

// Busto: cabeza + hombros. Origen en el centro de la cara.
const Busto = ({ who, exp, t, look, habla, id, rim, celu, respira = true }) => {
  const p = PAL[who];
  const b = respira ? Math.sin(t * 2.1) * 3 : 0;
  return (
    <g>
      <g transform={`translate(0 ${b * 0.4})`}>
        <path d="M-40 92 L-40 130 L40 130 L40 92Z" fill={PIEL.sombra} stroke={INK} strokeWidth="5" />
        {who === 'X' ? <g>
          <path d="M-70 112 Q-210 128 -250 230 L-276 440 L276 440 L250 230 Q210 128 70 112Z" fill={p.ropa} stroke={INK} strokeWidth="7" strokeLinejoin="round" />
          <path d="M150 150 Q240 190 250 260 L268 440 L190 440Z" fill={p.ropaS} opacity="0.7" />
          <path d="M-200 170 Q-226 220 -236 300" fill="none" stroke={p.ropaL} strokeWidth="10" strokeLinecap="round" opacity="0.6" />
          <path d="M-96 108 Q0 176 96 108 Q78 160 0 172 Q-78 160 -96 108Z" fill={p.ropaS} stroke={INK} strokeWidth="6" />
          <path d="M-30 166 L-38 250 M30 166 L38 250" stroke="#F4F4F8" strokeWidth="7" strokeLinecap="round" />
          <circle cx="-38" cy="254" r="7" fill="#F4F4F8" stroke={INK} strokeWidth="3" /><circle cx="38" cy="254" r="7" fill="#F4F4F8" stroke={INK} strokeWidth="3" />
          <text x="0" y="372" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="110" fill={p.ropaS}>?</text>
        </g> : <g>
          <path d="M-60 116 Q-200 130 -244 232 L-270 440 L270 440 L244 232 Q200 130 60 116Z" fill={p.ropa} stroke={INK} strokeWidth="7" strokeLinejoin="round" />
          <path d="M150 150 Q236 190 246 260 L262 440 L190 440Z" fill={p.ropaS} opacity="0.7" />
          <path d="M-64 118 L-96 440 L96 440 L64 118 Q0 190 -64 118Z" fill={p.blusa} stroke={INK} strokeWidth="6" strokeLinejoin="round" />
          <path d="M-64 118 L-30 210 M64 118 L30 210" stroke={p.ropaS} strokeWidth="6" />
        </g>}
      </g>
      <g transform={`translate(0 ${b * -0.3})`}><Cabeza who={who} exp={exp} t={t} look={look} habla={habla} id={id} rim={rim} /></g>
      {celu && <g transform={`translate(${celu.x} ${celu.y}) rotate(${celu.r || -10})`}>
        <rect x="-58" y="-104" width="116" height="208" rx="20" fill="#20222D" stroke={INK} strokeWidth="6" />
        <rect x="-48" y="-92" width="96" height="184" rx="12" fill={celu.pantalla || '#9AD8FF'} />
        <ellipse cx="-58" cy="40" rx="30" ry="26" fill={PIEL.base} stroke={INK} strokeWidth="6" />
        <ellipse cx="58" cy="40" rx="30" ry="26" fill={PIEL.base} stroke={INK} strokeWidth="6" />
      </g>}
    </g>
  );
};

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
const Rotulo = ({ txt, t }) => { const a = ez(t / 0.3); return <g opacity={a} transform={`translate(${44 - (1 - a) * 30} 40)`}>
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

// ---------- Tomas de la demo ----------
const Camara = ({ f, dur, z0 = 1, z1 = 1.06, cx = 960, cy = 540, children }) => {
  const k = ez(f / dur), z = z0 + (z1 - z0) * k;
  return <g transform={`translate(${cx} ${cy}) scale(${z}) translate(${-cx} ${-cy})`}>{children}</g>;
};

const Toma1 = ({ f }) => { const t = f / FPS; return <g>
  <Camara f={f} dur={180} z0={1.0} z1={1.07} cx={1300} cy={640}>
    <Cuarto t={t} noche />
    <path d="M1230 560 Q1370 520 1510 560 Q1530 640 1370 650 Q1210 640 1230 560Z" fill="#F4F1FA" stroke={INK} strokeWidth="6" />
    <g transform="translate(1370 560) scale(0.62)"><Busto who="X" exp="nervioso" t={t} look={-0.6} id="t1x" rim="#8FB4FF" celu={{ x: 150, y: 210, r: -12, pantalla: '#BFE6FF' }} /></g>
    <path d="M1110 690 Q1370 640 1640 690 L1870 960 L1050 960Z" fill="#2FA79A" stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <path d="M1150 760 Q1400 720 1700 770 M1100 860 Q1400 820 1800 870" fill="none" stroke="#1F7F75" strokeWidth="8" strokeLinecap="round" />
  </Camara>
  <Luz tinte="#24357E" op={0.55} glows={[{ x: 1085, y: 430, r: 330, c: '#FFC46B', o: 0.75 }, { x: 1455, y: 700, r: 170, c: '#8FD3FF', o: 0.7 }, { x: 720, y: 300, r: 380, c: '#A8C4FF', o: 0.35 }]} />
  <Particulas t={t} n={26} c="#CFE0FF" sube={14} />
  <Vineta o={0.75} /><Rotulo txt="LUNES · 11:47 P. M." t={t} />
  <Sub txt="Son casi las doce. Y no dejas de pensar en ella." clave={['ella.']} />
</g>; };

const Toma2 = ({ f }) => { const t = f / FPS; return <g>
  <g style={{ filter: 'blur(9px)' }}><g transform="translate(-700 -300) scale(1.6)"><Cuarto t={t} noche /></g></g>
  <Luz tinte="#24357E" op={0.55} glows={[{ x: 300, y: 200, r: 500, c: '#FFC46B', o: 0.45 }]} />
  <Camara f={f} dur={180} z0={1.0} z1={1.05} cx={960} cy={480}>
    <g transform="translate(960 470) scale(2.05)"><Busto who="X" exp="avergonzado" t={t} look={0.4} habla id="t2x" rim="#9FC0FF" /></g>
  </Camara>
  <Luz glows={[{ x: 960, y: 1080, r: 520, c: '#8FD3FF', o: 0.45 }]} />
  <Particulas t={t} n={24} c="#CFE0FF" sube={14} />
  <Vineta o={0.7} />
  <Sub txt="Ella no está aquí. Pero siente que te oyó." clave={['oyó.']} />
</g>; };

const Toma3 = ({ f }) => { const t = f / FPS; const burb = [
  { at: 0.4, yo: false, txt: '¿Me estabas pensando?' }, { at: 1.3, yo: true, txt: '¿¿QUÉ?? no' }, { at: 2.2, yo: false, txt: 'Te escuché. Clarito.' },
]; return <g>
  <defs><radialGradient id="void" cx="0.5" cy="0.45" r="0.8"><stop offset="0" stopColor="#4A2A8C" /><stop offset="1" stopColor="#120A28" /></radialGradient></defs>
  <rect width={W} height={H} fill="url(#void)" />
  <Particulas t={t} n={70} c="#D9C8FF" sube={22} />
  <Camara f={f} dur={180} z0={1.0} z1={1.08}>
    <g transform={`translate(960 ${560 + Math.sin(t * 1.6) * 10}) rotate(${-4 + Math.sin(t) * 1.5})`}>
      <rect x="-250" y="-470" width="500" height="940" rx="60" fill="#000" opacity="0.35" transform="translate(30 30)" />
      <rect x="-250" y="-470" width="500" height="940" rx="60" fill="#22202C" stroke={INK} strokeWidth="8" />
      <rect x="-226" y="-446" width="452" height="892" rx="42" fill="#F2EEF9" />
      <rect x="-226" y="-446" width="452" height="120" rx="42" fill="#7C5BD6" /><rect x="-226" y="-370" width="452" height="44" fill="#7C5BD6" />
      <g transform="translate(-160 -372) scale(0.22)"><Cabeza who="S" exp="sonrisa" t={t} id="t3s" /></g>
      <text x="-110" y="-384" fontFamily={FONT} fontWeight="800" fontSize="34" fill="#FFF">Sofía</text>
      <text x="-110" y="-350" fontFamily={FONT} fontWeight="600" fontSize="22" fill="#E6DCFF">en línea</text>
      {burb.map((b, i) => { const a = pop(t - b.at, 0.3); if (a <= 0) return null; const w = b.txt.length * 17 + 50, x = b.yo ? 200 - w : -200;
        return <g key={i} transform={`translate(${x + (b.yo ? w : 0)} ${-240 + i * 120}) scale(${a}) translate(${b.yo ? -w : 0} 0)`}>
          <rect width={w} height="84" rx="26" fill={b.yo ? '#5FD38D' : '#FFFFFF'} stroke={INK} strokeWidth="4" />
          <text x="25" y="54" fontFamily={FONT} fontWeight="700" fontSize="30" fill={INK}>{b.txt}</text></g>; })}
    </g>
  </Camara>
  <Vineta o={0.55} /><Rotulo txt="11:48 P. M." t={t} />
</g>; };

const Toma4 = ({ f }) => { const t = f / FPS; return <g>
  <Camara f={f} dur={180} z0={1.04} z1={1.0} cx={960} cy={600}>
    <Salon t={t} />
    <g transform="translate(640 560) scale(0.78)"><Busto who="X" exp="nervioso" t={t} look={0.8} id="t4x" rim="#FFE29A" /></g>
    <Pupitre x={640} y={760} s={0.9} />
    <g transform="translate(1270 560) scale(0.78)"><Busto who="S" exp="sorprendido" t={t} look={-0.9} id="t4s" rim="#FFE29A" /></g>
    <Pupitre x={1270} y={760} s={0.9} />
  </Camara>
  <Rayos t={t} x={1560} />
  <Luz glows={[{ x: 1700, y: 200, r: 600, c: '#FFE08A', o: 0.35 }]} />
  <Particulas t={t} n={30} c="#FFF2C4" sube={8} />
  <Vineta o={0.45} /><Rotulo txt="MARTES · CLASE DE MATE" t={t} />
  <Palabra txt="¡TE ESCUCHÓ!" t={t - 0.6} y={960} />
</g>; };

const TOMAS = [Toma1, Toma2, Toma3, Toma4];
const DUR = 180, FUND = 12;
const Demo = () => {
  const f = useCurrentFrame();
  const i = Math.min(TOMAS.length - 1, Math.floor(f / DUR));
  const T = TOMAS[i], local = f - i * DUR;
  const Prev = i > 0 && local < FUND ? TOMAS[i - 1] : null;
  return <AbsoluteFill style={{ background: '#000' }}>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
      {Prev && <Prev f={DUR + local} />}
      <g id="esc" opacity={Prev ? ez(local / FUND) : 1}><T f={local} /></g>
      <defs><filter id="bloom" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="18" /><feComponentTransfer><feFuncR type="linear" slope="1.4" intercept="-0.35" /><feFuncG type="linear" slope="1.4" intercept="-0.35" /><feFuncB type="linear" slope="1.4" intercept="-0.35" /></feComponentTransfer></filter></defs>
      <use href="#esc" filter="url(#bloom)" opacity="0.35" style={{ mixBlendMode: 'screen' }} />
      <Grano f={f} />
    </svg>
  </AbsoluteFill>;
};

const Root = () => <>
  <Composition id="DEMO-N1" component={Demo} durationInFrames={DUR * TOMAS.length} fps={FPS} width={W} height={H} />
</>;
registerRoot(Root);
