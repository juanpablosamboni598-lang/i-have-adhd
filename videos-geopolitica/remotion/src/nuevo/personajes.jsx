// Personajes Xeno y Sofía (versión profesional, 19 dic 2026). FUENTE ÚNICA: todas las escenas los dibujan desde aquí,
// así se ven idénticos entre escenas (forma de ojos, color, cara, pelo, proporciones, ropa, colores, accesorios).
// Se conserva la identidad original:
//   Xeno: pelo claro, ojos grandes morados, piel gris clara, sudadera verde con cordones blancos, gorra negra con "?".
//   Sofía: pelo largo liso castaño oscuro con mechón lateral, estrella amarilla en el pelo, ojos miel,
//          chaqueta morada sobre camiseta blanca, piel gris clara.
// Mejoras: expresiones con párpados y cejas (feliz, sorprendido, avergonzado, triste, confundido, enojado, nervioso,
// enamorado), caras distintas para cada uno, pelo con volumen y movimiento, brazos en dos tramos con hombro y puño,
// manos con dedos separados, piernas con rodilla, pliegues y luz coherente (arriba a la izquierda), borde fino.
import React from 'react';

export const OL = '#2B2A38';
const FUENTE = "'Lilita One', 'Fredoka', sans-serif";
const SK = '#EDEDF2', SKS = '#C6C7D4';
export const PJ = {
  X: { pelo: '#C38E5C', peloL: '#E8BC88', peloS: '#8C5C34', iris: ['#2E1A73', '#9C7AFF'], ropa: '#2FAE5A', ropaL: '#5ACF82', ropaS: '#1D8443', ropaD: '#14612F', jean: '#34446E', jeanL: '#506497', zap: '#FFFFFF', zapS: '#C9CEDC' },
  S: { pelo: '#5A3220', peloL: '#97633E', peloS: '#331A0C', iris: ['#6A3A10', '#E7AC57'], ropa: '#A386DF', ropaL: '#C4ADF2', ropaS: '#7A5DBE', ropaD: '#5B409B', blusa: '#FFFFFF', blusaS: '#D8D9E4', jean: '#3B4F80', jeanL: '#5A70A6', zap: '#3A2E3E', zapS: '#1E1620' },
};

export const DefsPJ = () => <defs>
  <radialGradient id="pjPiel" cx="0.38" cy="0.3" r="0.82"><stop offset="0" stopColor="#FAFAFC" /><stop offset="0.6" stopColor={SK} /><stop offset="1" stopColor={SKS} /></radialGradient>
  <radialGradient id="pjVol" cx="0.3" cy="0.22" r="1"><stop offset="0" stopColor="#FFFFFF" stopOpacity="0.6" /><stop offset="0.38" stopColor="#FFFFFF" stopOpacity="0" /><stop offset="0.75" stopColor="#5A5D78" stopOpacity="0.1" /><stop offset="1" stopColor="#474A66" stopOpacity="0.42" /></radialGradient>
  <linearGradient id="pjCil" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#000" stopOpacity="0.1" /><stop offset="0.22" stopColor="#FFFFFF" stopOpacity="0.28" /><stop offset="0.45" stopColor="#FFFFFF" stopOpacity="0" /><stop offset="0.75" stopColor="#000" stopOpacity="0.1" /><stop offset="1" stopColor="#000" stopOpacity="0.34" /></linearGradient>
  <linearGradient id="pjCaida" x1="0" y1="0" x2="0" y2="1"><stop offset="0.65" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity="0.2" /></linearGradient>
  <filter id="pjSuave" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5" /></filter>
  <filter id="pjBorde" x="-15%" y="-15%" width="130%" height="130%">
    <feMorphology in="SourceAlpha" operator="dilate" radius="3" result="d" /><feFlood floodColor="#FFFFFF" floodOpacity="0.9" /><feComposite in2="d" operator="in" result="b" />
    <feGaussianBlur in="d" stdDeviation="6" result="g" /><feFlood floodColor="#FFFFFF" floodOpacity="0.16" /><feComposite in2="g" operator="in" result="h" />
    <feMerge><feMergeNode in="h" /><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
  <linearGradient id="pjGorra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#4A4958" /><stop offset="1" stopColor="#1B1A25" /></linearGradient>
  <linearGradient id="pjVisera" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFD84A" /><stop offset="1" stopColor="#E0A90F" /></linearGradient>
  <linearGradient id="pjSanta" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stopColor="#FF6A6A" /><stop offset="0.5" stopColor="#D9192F" /><stop offset="1" stopColor="#8E0B20" /></linearGradient>
  <radialGradient id="pjBlanco" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stopColor="#FFFFFF" /><stop offset="1" stopColor="#D8DCE8" /></radialGradient>
  {Object.entries(PJ).map(([k, p]) => <g key={k}>
    <linearGradient id={`pjIr${k}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={p.iris[0]} /><stop offset="1" stopColor={p.iris[1]} /></linearGradient>
    <linearGradient id={`pjRo${k}`} x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stopColor={p.ropaL} /><stop offset="0.5" stopColor={p.ropa} /><stop offset="1" stopColor={p.ropaS} /></linearGradient>
    <linearGradient id={`pjJe${k}`} x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor={p.jeanL} /><stop offset="1" stopColor={p.jean} /></linearGradient>
    <linearGradient id={`pjPe${k}`} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={p.peloL} /><stop offset="0.45" stopColor={p.pelo} /><stop offset="1" stopColor={p.peloS} /></linearGradient>
  </g>)}
</defs>;

// ---------- Expresiones ----------
// ojo: a = apertura; sup = párpado superior [interior, exterior] (0 abierto, 1 cerrado); inf = párpado inferior;
// pup = tamaño de pupila; mira = dirección; asim = el ojo derecho entrecerrado (confusión).
// ceja: [interior, exterior, arco] por lado (negativo = sube). boca: forma. extras: rubor, rayas, sudor, lagrima, vena, signo.
export const EXPR = {
  normal: { ojo: { a: 1 }, ceja: [[0, 0, 5]], boca: 'neutra' },
  sonrisa: { ojo: { a: 1, inf: 0.18 }, ceja: [[-3, -1, 6]], boca: 'sonrisa', rubor: 0.6 },
  feliz: { ojo: { cerrado: 'feliz' }, ceja: [[-9, -5, 8]], boca: 'risa', rubor: 0.8 },
  sorprendido: { ojo: { a: 1.15, pup: 0.55 }, ceja: [[-20, -16, 10]], boca: 'o' },
  avergonzado: { ojo: { a: 0.9, sup: [0.28, 0.22], mira: -0.8 }, ceja: [[-7, 5, 3]], boca: 'ondulada', rubor: 1, rayas: true, sudor: true },
  triste: { ojo: { a: 0.95, sup: [0.05, 0.5], mira: 0, pup: 0.95 }, ceja: [[-14, 7, -2]], boca: 'triste', lagrima: true },
  confundido: { ojo: { a: 1, asim: true, mira: 0.5 }, ceja: [[-15, -9, 9], [7, 2, 0]], boca: 'torcida', signo: true },
  enojado: { ojo: { a: 0.92, sup: [0.55, 0.08], pup: 0.8 }, ceja: [[12, -8, -1]], boca: 'dientes', vena: true },
  nervioso: { ojo: { a: 1.02, pup: 0.65, tiembla: true }, ceja: [[-9, 4, 2]], boca: 'ondulada', sudor: true },
  enamorado: { ojo: { corazon: true }, ceja: [[-9, -4, 8]], boca: 'sonrisa', rubor: 1 },
};

let UID = 0;
const Ojo = ({ x, side, who, e, look, blink, t, uid }) => {
  const S = who === 'S';
  const rx = S ? 27 : 25, ry = S ? 26 : 30;
  const o = e.ojo;
  const a = (o.asim && side === 1 ? 0.78 : 1) * (o.a || 1);
  const lx = (o.mira !== undefined ? o.mira : look) * 6 + (o.tiembla ? Math.sin(t * 40) * 1.4 : 0);
  const lineaC = S ? 7 : 6;
  if (blink || o.cerrado) {
    const d = o.cerrado === 'feliz' ? `M${-rx} 6 Q0 ${-ry * 0.8} ${rx} 6` : `M${-rx} 2 Q0 10 ${rx} 2`;
    return <g transform={`translate(${x} 0)`}><path d={d} fill="none" stroke={OL} strokeWidth={lineaC} strokeLinecap="round" />
      {S && <path d={`M${side * rx} ${o.cerrado ? 4 : 2} l${side * 9} -7`} stroke={OL} strokeWidth="4" strokeLinecap="round" />}</g>;
  }
  const RY = ry * a;
  const forma = S
    ? `M${-rx} 2 Q${-rx * 0.75} ${-RY} 0 ${-RY} Q${rx * 0.8} ${-RY} ${rx} -4 Q${rx * 0.75} ${RY} 0 ${RY} Q${-rx * 0.75} ${RY} ${-rx} 2Z`
    : `M${-rx} 0 A${rx} ${RY} 0 1 1 ${rx} 0 A${rx} ${RY} 0 1 1 ${-rx} 0Z`;
  const sup = o.sup || (o.asim && side === 1 ? [0.3, 0.3] : null);
  const inX = -side * (rx + 4), outX = side * (rx + 4);
  const yIn = sup ? -RY + 2 * RY * sup[0] : null, yOut = sup ? -RY + 2 * RY * sup[1] : null;
  const ir = [18 * (S ? 1 : 1.05), 22 * (S ? 0.95 : 1.05)];
  const pup = o.pup || 1;
  const cid = `${uid}o${side}`;
  return <g transform={`translate(${x} 0)`}>
    <defs><clipPath id={cid}><path d={forma} /></clipPath></defs>
    <path d={forma} fill="#FFFFFF" />
    <g clipPath={`url(#${cid})`}>
      <path d={`M${-rx} ${-RY} L${rx} ${-RY} L${rx} ${-RY * 0.4} Q0 ${-RY * 0.9} ${-rx} ${-RY * 0.4}Z`} fill="#DDE2EE" opacity="0.8" />
      {o.corazon
        ? <path transform={`translate(${lx} 4)`} d="M0 13 C-20 -2 -14 -18 0 -9 C14 -18 20 -2 0 13Z" fill="#FF4F8B" stroke="#B3164F" strokeWidth="2.5" />
        : <g><ellipse cx={lx} cy={4} rx={ir[0] * (pup < 0.7 ? 0.85 : 1)} ry={ir[1] * (pup < 0.7 ? 0.85 : 1)} fill={`url(#pjIr${who})`} stroke={OL} strokeWidth="2.4" />
          <ellipse cx={lx} cy={5} rx={ir[0] * 0.44 * pup} ry={ir[1] * 0.46 * pup} fill="#14101E" />
          <circle cx={lx - 6} cy={-5} r={5.5 * Math.min(1, pup + 0.2)} fill="#FFFFFF" /><circle cx={lx + 6} cy={11} r="2.4" fill="#FFFFFF" opacity="0.9" /></g>}
      {sup && <path d={`M${inX} ${-RY - 30} L${outX} ${-RY - 30} L${outX} ${yOut} L${inX} ${yIn}Z`} fill={SK} />}
      {o.inf && <path d={`M${-rx - 4} ${RY + 30} L${rx + 4} ${RY + 30} L${rx + 4} ${RY * (1 - 2 * o.inf)} Q0 ${RY * (1 - 2 * o.inf) - 8} ${-rx - 4} ${RY * (1 - 2 * o.inf)}Z`} fill={SK} />}
    </g>
    <path d={forma} fill="none" stroke={OL} strokeWidth="3" />
    {sup
      ? <path d={`M${inX} ${yIn} L${outX} ${yOut}`} stroke={OL} strokeWidth={lineaC} strokeLinecap="round" />
      : <path d={`M${-rx - 3} -3 Q${-rx * 0.6} ${-RY - 6} 0 ${-RY - 4} Q${rx * 0.7} ${-RY - 5} ${rx + 4} ${-RY * 0.25}`} fill="none" stroke={OL} strokeWidth={lineaC} strokeLinecap="round" />}
    {S && <><path d={`M${outX - side * 2} ${sup ? yOut : -RY * 0.3} l${side * 11} -9`} stroke={OL} strokeWidth="4.5" strokeLinecap="round" />
      <path d={`M${outX - side * 8} ${sup ? yOut - 2 : -RY * 0.62} l${side * 9} -11`} stroke={OL} strokeWidth="4" strokeLinecap="round" /></>}
    <path d={`M${side * rx * 0.35} ${RY + 1} Q${side * rx * 0.85} ${RY * 0.78} ${side * (rx + 1)} ${RY * 0.35}`} fill="none" stroke={OL} strokeWidth="2.4" strokeLinecap="round" opacity="0.75" />
  </g>;
};

const Ceja = ({ side, who, par }) => {
  const [inY, outY, arco] = par;
  const S = who === 'S';
  const xi = side * (S ? 20 : 24), xo = side * (S ? 72 : 66), y0 = S ? -44 : -20;
  const yi = y0 + inY, yo = y0 + outY + (S ? 2 : 0);
  return <path d={`M${xi} ${yi} Q${(xi + xo) / 2} ${Math.min(yi, yo) - arco} ${xo} ${yo}`} fill="none" stroke={OL} strokeWidth={S ? 3.8 : 5} strokeLinecap="round" />;
};

const Boca = ({ tipo, habla, t, who }) => {
  const a = habla ? Math.max(0, Math.sin(t * 21) * Math.sin(t * 6.7)) : 0;
  const S = who === 'S';
  const abierta = (k, w) => <g transform={`translate(0 58) scale(1 ${k})`}>
    <path d={`M${-w} 0 Q0 -4 ${w} 0 Q${w * 0.8} 28 0 30 Q${-w * 0.8} 28 ${-w} 0Z`} fill="#6B1A2E" stroke={OL} strokeWidth="3.2" strokeLinejoin="round" />
    <path d={`M${-w * 0.8} 2 Q0 0 ${w * 0.8} 2 L${w * 0.7} 7 Q0 6 ${-w * 0.7} 7Z`} fill="#FFFFFF" />
    <ellipse cx="0" cy="22" rx={w * 0.5} ry="6" fill="#FF8095" /></g>;
  if (habla && a > 0.25 && tipo !== 'risa' && tipo !== 'o') return abierta(0.55 + a * 0.6, 17);
  switch (tipo) {
    case 'risa': return abierta(1, 25);
    case 'o': return <g transform="translate(0 62)"><ellipse rx="12" ry="15" fill="#6B1A2E" stroke={OL} strokeWidth="3.2" /><ellipse cy="8" rx="7" ry="4" fill="#FF8095" /></g>;
    case 'sonrisa': return <g><path d="M-22 56 Q0 74 22 56" fill="none" stroke={OL} strokeWidth="3.8" strokeLinecap="round" />{S && <path d="M-8 69 Q0 72 8 69" fill="none" stroke="#FF7FA0" strokeWidth="3" strokeLinecap="round" />}</g>;
    case 'triste': return <path d="M-18 68 Q0 54 18 68" fill="none" stroke={OL} strokeWidth="3.8" strokeLinecap="round" />;
    case 'ondulada': return <path d="M-20 62 q5 -6 10 0 t10 0 t10 0 t10 0" fill="none" stroke={OL} strokeWidth="3.6" strokeLinecap="round" />;
    case 'torcida': return <path d="M-18 64 Q-2 62 8 58 Q16 54 20 56" fill="none" stroke={OL} strokeWidth="3.8" strokeLinecap="round" />;
    case 'dientes': return <g transform="translate(0 62)"><path d="M-22 -6 Q0 -10 22 -6 L20 10 Q0 6 -20 10Z" fill="#FFFFFF" stroke={OL} strokeWidth="3.2" strokeLinejoin="round" /><path d="M-10 -8 L-10 8 M0 -9 L0 7 M10 -8 L10 8 M-20 2 L20 2" stroke={OL} strokeWidth="1.8" /></g>;
    default: return S ? <g><path d="M-12 60 Q0 67 12 60" fill="none" stroke={OL} strokeWidth="3.4" strokeLinecap="round" /><path d="M-6 66 Q0 69 6 66" fill="none" stroke="#FF7FA0" strokeWidth="3" strokeLinecap="round" /></g>
      : <path d="M-13 60 Q0 66 13 60" fill="none" stroke={OL} strokeWidth="3.6" strokeLinecap="round" />;
  }
};

const CARA = {
  X: 'M-122 0 A122 120 0 1 1 122 0 A122 120 0 1 1 -122 0Z',
  S: 'M-118 -4 Q-120 -122 0 -124 Q120 -122 118 -4 Q114 82 0 118 Q-114 82 -118 -4Z',
};

// Cabeza: origen en el centro. capa: 'atras' (pelo de atrás), 'frente' (todo lo demás) o nada (todo).
export const Cabeza = ({ who, exp = 'normal', t = 0, look = 0, habla, capa, gorro = 'gorra' }) => {
  const uid = React.useMemo(() => `pj${UID++}`, []);
  const p = PJ[who], e = EXPR[exp] || EXPR.normal, S = who === 'S';
  const blink = !e.ojo.cerrado && (t + (S ? 1.2 : 0)) % 3.7 > 3.58;
  const sway = Math.sin(t * 1.6 + (S ? 0.8 : 0)) * 2.2;
  const rub = e.rubor || 0.45;
  const atras = S && capa !== 'frente' ? <g transform={`rotate(${sway * 0.5} 0 -60)`}>
    <path d="M-126 -40 Q-142 -156 0 -160 Q142 -156 126 -40 Q150 60 140 170 Q150 230 128 268 Q118 240 104 262 Q92 236 78 262 L-78 262 Q-92 236 -104 262 Q-118 240 -128 268 Q-150 230 -140 170 Q-150 60 -126 -40Z" fill={`url(#pjPe${who})`} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
    {[-128, -112, -94, 94, 112, 128].map((x, i) => <path key={i} d={`M${x} ${(i % 3) * 14} Q${x + (x < 0 ? -8 : 8)} 130 ${x + (x < 0 ? 4 : -4)} ${236 + (i % 2) * 14}`} fill="none" stroke={p.peloS} strokeWidth="2.4" opacity="0.6" />)}
    <path d="M-110 20 Q-118 110 -110 190" fill="none" stroke="#FFFFFF" strokeWidth="6" opacity="0.22" strokeLinecap="round" filter="url(#pjSuave)" />
  </g> : null;
  if (capa === 'atras') return atras;
  const ceja = e.ceja.length > 1 ? e.ceja : [e.ceja[0], e.ceja[0]];
  return <g>
    {atras}
    {!S && <g transform={`rotate(${sway * 0.6} 0 -40)`}>
      <path d="M-100 -64 Q-152 -54 -166 -14 Q-142 -26 -128 -20 Q-154 4 -152 30 Q-132 10 -118 12 Q-126 34 -118 52 Q-100 28 -94 0Z" fill={`url(#pjPe${who})`} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
      <path d="M100 -64 Q148 -58 160 -22 Q138 -30 126 -24 Q146 -2 142 20 Q124 4 112 8 Q116 26 108 40 Q96 20 94 0Z" fill={`url(#pjPe${who})`} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
      <path d="M-120 -40 Q-140 -30 -150 -16 M-118 -6 Q-134 8 -140 20" fill="none" stroke={p.peloL} strokeWidth="3" strokeLinecap="round" />
    </g>}
    <path d={CARA[who]} fill="url(#pjPiel)" />
    <path d={CARA[who]} fill="url(#pjVol)" />
    <ellipse cx="-50" cy="-62" rx="34" ry="20" fill="#FFFFFF" opacity="0.5" filter="url(#pjSuave)" transform="rotate(-25 -50 -62)" />
    <path d={CARA[who]} fill="none" stroke={OL} strokeWidth="3.6" />
    {!S && <path d="M-118 -56 Q0 -22 118 -56 Q104 -32 0 -14 Q-104 -32 -118 -56Z" fill="#8E92AC" opacity="0.3" />}
    <ellipse cx="-62" cy="44" rx="22" ry="12" fill="#FF8DB0" opacity={0.55 * rub} />
    <ellipse cx="62" cy="44" rx="22" ry="12" fill="#FF8DB0" opacity={0.55 * rub} />
    {(e.rayas || rub >= 0.8) && [-72, -62, -52, 52, 62, 72].map((x, i) => <path key={i} d={`M${x + 4} 36 l-7 15`} stroke="#E8577F" strokeWidth="2.6" strokeLinecap="round" opacity={rub} />)}
    <g transform="translate(0 20) scale(0.9)">
      <Ojo x={-54} side={-1} who={who} e={e} look={look} blink={blink} t={t} uid={uid} />
      <Ojo x={54} side={1} who={who} e={e} look={look} blink={blink} t={t} uid={uid} />
    </g>
    {S && <><Ceja side={-1} who={who} par={ceja[0]} /><Ceja side={1} who={who} par={ceja[1]} /></>}
    <g transform="translate(0 4)"><Boca tipo={e.boca} habla={habla} t={t} who={who} /></g>
    {e.sudor && <path transform={`translate(106 ${-14 + (t * 30) % 24})`} d="M0 -16 Q11 4 0 11 Q-11 4 0 -16Z" fill="#A7DDFF" stroke={OL} strokeWidth="2.8" />}
    {e.lagrima && [-1, 1].map((s) => <path key={s} transform={`translate(${s * 82} ${46 + (t * 40) % 30})`} d="M0 -12 Q9 3 0 9 Q-9 3 0 -12Z" fill="#9FD8FF" stroke={OL} strokeWidth="2.4" />)}
    {e.vena && <g transform="translate(88 -44)" stroke="#E2384D" strokeWidth="5" strokeLinecap="round" fill="none"><path d="M-14 -4 Q-6 -6 -4 -14" /><path d="M4 -14 Q6 -6 14 -4" /><path d="M14 4 Q6 6 4 14" /><path d="M-4 14 Q-6 6 -14 4" /></g>}
    {e.signo && <text x="150" y={-60 + Math.sin(t * 3) * 4} fontFamily={FUENTE} fontSize="64" fill="#FFD23F" stroke={OL} strokeWidth="4" paintOrder="stroke">?</text>}
    {!S && gorro === 'gorra' && <g transform="translate(0 -16)">
      <path d="M-104 -56 Q-96 -24 -78 -16 Q-82 -38 -68 -52 Q-62 -18 -42 -10 Q-48 -36 -32 -56 Q-22 -20 0 -14 Q-8 -38 6 -58 Q20 -24 42 -18 Q34 -40 50 -56 Q60 -26 80 -22 Q74 -42 98 -56 L100 -80 L-100 -80Z" fill={`url(#pjPe${who})`} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
      <path d="M-62 -48 Q-58 -30 -48 -20 M2 -50 Q4 -32 14 -22" fill="none" stroke={p.peloL} strokeWidth="2.6" strokeLinecap="round" />
      <path d="M-118 -66 Q-116 -182 0 -186 Q116 -182 118 -66Z" fill="url(#pjGorra)" stroke={OL} strokeWidth="3.6" />
      <path d="M0 -186 L0 -70 M-62 -174 Q-80 -124 -84 -68 M62 -174 Q80 -124 84 -68" fill="none" stroke="#5A596C" strokeWidth="2.6" opacity="0.7" />
      <ellipse cx="0" cy="-186" rx="12" ry="6" fill="#3A3948" stroke={OL} strokeWidth="2.8" />
      <path d="M-76 -168 L-56 -174 L-98 -74 L-114 -70Z M-40 -178 L-30 -180 L-66 -72 L-76 -70Z" fill="#FFFFFF" opacity="0.2" />
      <path d="M-134 -66 Q0 -36 134 -66 Q140 -50 122 -42 Q0 -14 -122 -42 Q-140 -50 -134 -66Z" fill="url(#pjVisera)" stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
      <path d="M-116 -50 Q0 -24 116 -50" fill="none" stroke="#B9840A" strokeWidth="2.6" opacity="0.8" />
      <circle cx="0" cy="-118" r="27" fill="url(#pjVisera)" stroke={OL} strokeWidth="3.4" />
      <text x="0" y="-104" textAnchor="middle" fontFamily={FUENTE} fontSize="40" fill="#1E1D29">?</text>
    </g>}
    {!S && gorro === 'navidad' && <g transform="translate(0 -16)">
      <path d="M-104 -56 Q-96 -24 -78 -16 Q-82 -38 -68 -52 Q-62 -18 -42 -10 Q-48 -36 -32 -56 Q-22 -20 0 -14 Q-8 -38 6 -58 Q20 -24 42 -18 Q34 -40 50 -56 Q60 -26 80 -22 Q74 -42 98 -56 L100 -80 L-100 -80Z" fill={`url(#pjPe${who})`} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
      <path d="M-130 -62 Q-140 -176 -20 -200 Q96 -218 164 -132 Q190 -96 198 -42 Q172 -66 150 -60 Q138 -112 96 -130 Q124 -98 130 -62Z" fill="url(#pjSanta)" stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
      <path d="M-62 -174 Q-34 -126 -44 -74 M28 -196 Q60 -146 50 -84" fill="none" stroke="#7E0A1C" strokeWidth="2.8" opacity="0.7" />
      {Array.from({ length: 12 }).map((_, i) => { const x = -132 + i * 24, y = -48 + 26 * (1 - (x / 142) ** 2); return <circle key={i} cx={x} cy={y} r="16" fill="#FFFFFF" stroke={OL} strokeWidth="3.2" />; })}
      <path d="M-144 -88 Q0 -58 144 -88 L146 -48 Q0 -18 -146 -48Z" fill="url(#pjBlanco)" stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
      {Array.from({ length: 12 }).map((_, i) => { const x = -132 + i * 24, y = -48 + 26 * (1 - (x / 142) ** 2); return <circle key={i} cx={x} cy={y - 4} r="13" fill="#FFFFFF" />; })}
      <circle cx="200" cy="-38" r="30" fill="url(#pjBlanco)" stroke={OL} strokeWidth="3.4" />
    </g>}
    {S && <g>
      <path d="M-124 -12 Q-126 -146 0 -152 Q126 -146 124 -12 Q116 -60 92 -74 Q98 -40 84 -22 Q76 -62 52 -80 Q50 -46 32 -30 Q32 -66 14 -86 Q4 -50 -16 -34 Q-12 -70 -26 -88 Q-44 -52 -66 -40 Q-60 -70 -70 -88 Q-100 -62 -110 -30Z" fill={`url(#pjPe${who})`} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
      <path d="M-86 -122 Q-36 -146 26 -142" fill="none" stroke="#FFFFFF" strokeWidth="10" strokeLinecap="round" opacity="0.32" filter="url(#pjSuave)" />
      <path d="M-104 -70 Q-80 -114 -30 -132 M-56 -60 Q-58 -96 -40 -124 M22 -74 Q30 -110 20 -138 M70 -60 Q80 -96 64 -128" fill="none" stroke={p.peloS} strokeWidth="2.4" opacity="0.7" strokeLinecap="round" />
      <path d="M-90 -100 Q-70 -126 -40 -136" fill="none" stroke={p.peloL} strokeWidth="3.4" strokeLinecap="round" />
      <g transform={`rotate(${sway} -112 -20)`}>
        <path d="M-96 -8 Q-104 40 -100 92 Q-110 70 -116 40" fill="none" stroke="#9A9BB0" strokeWidth="7" opacity="0.35" strokeLinecap="round" />
        <path d="M-124 -44 Q-138 40 -134 120 Q-132 180 -118 216 Q-110 188 -110 152 Q-100 188 -90 198 Q-92 120 -88 40 Q-90 -4 -96 -34Z" fill={`url(#pjPe${who})`} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
        <path d="M-116 -6 Q-124 80 -120 172 M-102 20 Q-102 110 -100 184" fill="none" stroke={p.peloS} strokeWidth="2.2" opacity="0.7" />
        <path d="M-112 -20 Q-122 50 -118 130" fill="none" stroke="#C98E5E" strokeWidth="4" strokeLinecap="round" opacity="0.85" />
      </g>
      <path transform="translate(86 -100) rotate(14)" d="M0 -24 L7 -8 L24 -7 L11 4 L15 21 L0 12 L-15 21 L-11 4 L-24 -7 L-7 -8Z" fill="#FFD84A" stroke={OL} strokeWidth="3.2" strokeLinejoin="round" />
      <path transform="translate(86 -100) rotate(14)" d="M-4 -14 L0 -18 L3 -10Z M-12 -4 L-6 -5 L-8 0Z" fill="#FFFFFF" opacity="0.8" />
      <path d="M70 -92 Q80 -80 96 -82" fill="none" stroke={p.pelo} strokeWidth="5" strokeLinecap="round" />
    </g>}
    {!S && <g><Ceja side={-1} who={who} par={ceja[0]} /><Ceja side={1} who={who} par={ceja[1]} /></g>}
  </g>;
};

// ---------- Manos con dedos separados ----------
export const Mano = ({ x, y, ang = 90, abierta }) => <g transform={`translate(${x} ${y}) rotate(${ang - 90}) scale(0.86)`}>
  {abierta ? <g fill="url(#pjPiel)" stroke={OL} strokeWidth="3.2" strokeLinejoin="round">
    {[[-11, 6, -6], [-3, 9, -2], [6, 9, 2], [14, 6, 7]].map(([fx, fl, r], i) => <rect key={i} x={fx - 4.5} y={14} width="9" height={22 + fl} rx="4.5" transform={`rotate(${r} ${fx} 14)`} />)}
    <path d="M-16 -8 Q-20 8 -14 20 L16 20 Q22 8 18 -6 Q8 -16 -4 -14 Q-12 -14 -16 -8Z" />
    <rect x="16" y="-6" width="9" height="22" rx="4.5" transform="rotate(-38 18 -2)" />
  </g> : <g fill="url(#pjPiel)" stroke={OL} strokeWidth="3.2" strokeLinejoin="round">
    <path d="M-16 -8 Q-21 10 -14 24 Q-4 34 8 30 Q18 24 18 8 Q18 -8 6 -14 Q-8 -16 -16 -8Z" />
    <path d="M-12 20 Q-6 26 0 22 M-2 24 Q4 30 10 24" fill="none" />
    <rect x="12" y="-4" width="9" height="20" rx="4.5" transform="rotate(-25 16 0)" />
  </g>}
</g>;

// ---------- Cuerpo entero (origen entre los pies; cabeza en y -590 a escala 1.2) ----------
export const POSE = {
  abajo: [[-96, -326, -88, -244], [96, -326, 88, -244]],
  cadera: [[-132, -322, -96, -270], [96, -326, 88, -244]],
  saluda: [[-96, -326, -88, -244], [150, -432, 174, -540]],
  arriba: [[-140, -470, -150, -584], [140, -470, 150, -584]],
  cara: [[-112, -420, -72, -506], [112, -420, 72, -506]],
  celu: [[-102, -332, -30, -330], [102, -332, 30, -330]],
  senala: [[-96, -326, -88, -244], [170, -412, 252, -442]],
  piensa: [[-96, -326, -88, -244], [110, -360, 52, -470]],
};
const Brazo = ({ s, sh, el, ha, who, abierta }) => {
  const p = PJ[who];
  const cuf0 = [el[0] + (ha[0] - el[0]) * 0.74, el[1] + (ha[1] - el[1]) * 0.74], cuf1 = [el[0] + (ha[0] - el[0]) * 0.9, el[1] + (ha[1] - el[1]) * 0.9];
  const sup = `M${sh[0]} ${sh[1]} L${el[0]} ${el[1]}`, inf = `M${el[0]} ${el[1]} L${cuf1[0]} ${cuf1[1]}`;
  const ang = Math.atan2(ha[1] - el[1], ha[0] - el[0]) * 57.3;
  return <g>
    <path d={sup} stroke={OL} strokeWidth="34" strokeLinecap="round" /><path d={inf} stroke={OL} strokeWidth="30" strokeLinecap="round" />
    <path d={sup} stroke={`url(#pjRo${who})`} strokeWidth="27.5" strokeLinecap="round" /><path d={inf} stroke={`url(#pjRo${who})`} strokeWidth="23.5" strokeLinecap="round" />
    <path d={sup} transform={`translate(${s * 5} 3)`} stroke="#000" strokeOpacity="0.16" strokeWidth="9" strokeLinecap="round" />
    <path d={inf} transform={`translate(${s * 4} 3)`} stroke="#000" strokeOpacity="0.16" strokeWidth="8" strokeLinecap="round" />
    <path d={sup} transform={`translate(${-s * 6} -3)`} stroke="#FFFFFF" strokeOpacity="0.28" strokeWidth="5" strokeLinecap="round" />
    <circle cx={sh[0]} cy={sh[1]} r="16" fill={`url(#pjRo${who})`} />
    <path d={`M${el[0] - 8} ${el[1] - 2} q8 7 16 2`} fill="none" stroke={p.ropaD} strokeWidth="2.6" opacity="0.8" />
    <path d={`M${cuf0[0]} ${cuf0[1]} L${cuf1[0]} ${cuf1[1]}`} stroke={OL} strokeWidth="32" strokeLinecap="butt" />
    <path d={`M${cuf0[0]} ${cuf0[1]} L${cuf1[0]} ${cuf1[1]}`} stroke={p.ropaS} strokeWidth="25.5" strokeLinecap="butt" />
    <Mano x={ha[0]} y={ha[1]} ang={ang} abierta={abierta} />
  </g>;
};

const TORSO = 'M-20 -442 Q-58 -436 -82 -414 Q-96 -400 -97 -372 L-101 -246 Q0 -232 101 -246 L97 -372 Q96 -400 82 -414 Q58 -436 20 -442Z';
export const Cuerpo = ({ who, exp, t = 0, look, habla, pose = 'abajo', gorro }) => {
  const p = PJ[who], S = who === 'S';
  const resp = Math.sin(t * 2.2) * 3;
  const wave = pose === 'saluda' ? Math.sin(t * 10) * 16 : pose === 'arriba' ? Math.sin(t * 9) * 10 : Math.sin(t * 1.3) * 3;
  const bz = POSE[pose].map(([ex, ey, hx, hy], i) => ({ el: [ex, ey + resp * 0.3], ha: [hx + (i ? wave * 0.4 : 0), hy + (i ? wave : 0) + resp * 0.3] }));
  const abierta = ['saluda', 'arriba', 'cara'].includes(pose);
  const pierna = (s) => <g key={s}>
    <path d={`M${s * 3} -238 L${s * 47} -238 Q${s * 46} -150 ${s * 42} -124 Q${s * 44} -80 ${s * 44} -34 L${s * 8} -34 Q${s * 6} -90 ${s * 8} -126 Q${s * 4} -170 ${s * 3} -238Z`} fill={`url(#pjJe${who})`} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
    <path d={`M${s * 3} -238 L${s * 47} -238 Q${s * 46} -150 ${s * 42} -124 Q${s * 44} -80 ${s * 44} -34 L${s * 8} -34 Q${s * 6} -90 ${s * 8} -126 Q${s * 4} -170 ${s * 3} -238Z`} fill="url(#pjCil)" />
    <path d={`M${s * 14} -128 Q${s * 25} -122 ${s * 36} -128`} fill="none" stroke={p.jean} strokeWidth="2.4" opacity="0.9" />
    <path d={`M${s * 27} -226 L${s * 26} -46`} stroke={p.jean} strokeWidth="2.2" opacity="0.7" />
    <path d={`M${s * 6} -48 L${s * 46} -48 L${s * 47} -32 L${s * 6} -32Z`} fill={p.jeanL} stroke={OL} strokeWidth="3" />
    <path d={`M${s * 2} -32 Q${s * 0} 6 ${s * 30} 8 Q${s * 64} 8 ${s * 64} -6 Q${s * 62} -24 ${s * 46} -32Z`} fill={p.zap} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
    <path d={`M${s * 2} -3 Q${s * 32} 3 ${s * 64} -5`} fill="none" stroke={p.zapS} strokeWidth="5" />
    {!S ? <path d={`M${s * 16} -24 l${s * 14} 4 M${s * 18} -16 l${s * 14} 4`} stroke="#9AA3B8" strokeWidth="2.4" strokeLinecap="round" />
      : <path d={`M${s * 20} -26 Q${s * 34} -24 ${s * 44} -20`} fill="none" stroke="#FFFFFF" strokeWidth="2.5" opacity="0.4" strokeLinecap="round" />}
  </g>;
  return <g><ellipse cx="0" cy="8" rx="96" ry="15" fill="#000" opacity="0.22" /><g filter="url(#pjBorde)">
    <g transform={`translate(0 ${-590 + resp * -0.2}) scale(1.2)`}><Cabeza who={who} capa="atras" t={t} /></g>
    {pierna(-1)}{pierna(1)}
    <g transform={`translate(0 ${resp * 0.3})`}>
      {!S && <path d="M-74 -420 Q-80 -462 -34 -470 L34 -470 Q80 -462 74 -420 Q40 -436 0 -436 Q-40 -436 -74 -420Z" fill={p.ropaS} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />}
      <path d="M-15 -466 L-15 -432 L15 -432 L15 -466Z" fill="url(#pjPiel)" stroke={OL} strokeWidth="3.2" />
      <path d="M-14 -464 L14 -464 L14 -450 Q0 -446 -14 -450Z" fill="#6E7192" opacity="0.4" />
      <path d={TORSO} fill={S ? p.blusa : `url(#pjRo${who})`} stroke={OL} strokeWidth="3.6" strokeLinejoin="round" />
      {!S ? <g>
        <path d="M-24 -442 Q0 -426 24 -442 L22 -432 Q0 -416 -22 -432Z" fill={p.ropaS} stroke={OL} strokeWidth="2.8" strokeLinejoin="round" />
        <path d="M-12 -426 L-15 -372 M12 -426 L15 -372" stroke="#FFFFFF" strokeWidth="4.5" strokeLinecap="round" />
        <rect x="-19" y="-376" width="7" height="11" rx="2" fill="#B7BCCB" stroke={OL} strokeWidth="2" /><rect x="12" y="-376" width="7" height="11" rx="2" fill="#B7BCCB" stroke={OL} strokeWidth="2" />
        <text x="0" y="-318" textAnchor="middle" fontFamily={FUENTE} fontSize="46" fill={p.ropaD} stroke={OL} strokeWidth="1.6">?</text>
        <path d="M-50 -300 Q0 -306 50 -300 L58 -262 Q0 -256 -58 -262Z" fill={p.ropa} stroke={OL} strokeWidth="2.8" strokeLinejoin="round" />
        <path d="M-44 -295 Q0 -300 44 -295 L50 -267 Q0 -262 -50 -267Z" fill="none" stroke="#E9FFF0" strokeWidth="2" strokeDasharray="6 5" opacity="0.8" />
        <path d="M-50 -300 Q-40 -282 -58 -262 M50 -300 Q40 -282 58 -262" fill="none" stroke={p.ropaS} strokeWidth="2.8" />
        <path d="M-84 -392 Q-74 -380 -70 -362 M84 -392 Q74 -380 70 -362 M-90 -300 Q-80 -296 -72 -286" fill="none" stroke={p.ropaD} strokeWidth="2.2" opacity="0.6" />
      </g> : <g>
        <path d="M-22 -442 Q0 -418 22 -442" fill="none" stroke={OL} strokeWidth="2.8" />
        <path d="M-60 -330 Q-52 -320 -46 -306 M56 -340 Q50 -326 44 -314" fill="none" stroke={p.blusaS} strokeWidth="2.4" />
        <path d="M-20 -442 Q-58 -436 -82 -414 Q-96 -400 -97 -372 L-101 -246 L-40 -240 L-30 -340 L-38 -428Z" fill={`url(#pjRo${who})`} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
        <path d="M20 -442 Q58 -436 82 -414 Q96 -400 97 -372 L101 -246 L40 -240 L30 -340 L38 -428Z" fill={`url(#pjRo${who})`} stroke={OL} strokeWidth="3.4" strokeLinejoin="round" />
        <path d="M-38 -428 L-22 -392 L-34 -384 M38 -428 L22 -392 L34 -384" fill="none" stroke={OL} strokeWidth="2.8" strokeLinejoin="round" />
        <path d="M-84 -296 L-52 -294 M52 -294 L84 -296" stroke={p.ropaD} strokeWidth="3" />
        <path d="M-86 -392 Q-76 -380 -72 -362 M86 -392 Q76 -380 72 -362" fill="none" stroke={p.ropaD} strokeWidth="2.2" opacity="0.6" />
        <circle cx="-33" cy="-300" r="4.5" fill="#F4E9FF" stroke={OL} strokeWidth="2" /><circle cx="-34" cy="-272" r="4.5" fill="#F4E9FF" stroke={OL} strokeWidth="2" />
      </g>}
      <path d={TORSO} fill="url(#pjCil)" opacity="0.85" /><path d={TORSO} fill="url(#pjCaida)" />
      <path d="M-101 -262 Q0 -248 101 -262 L101 -246 Q0 -232 -101 -246Z" fill={p.ropaS} stroke={OL} strokeWidth="3.2" strokeLinejoin="round" />
      {Array.from({ length: 17 }).map((_, i) => { const x = -92 + i * 11.5; return <path key={i} d={`M${x} -258 L${x} -246`} stroke={p.ropaD} strokeWidth="1.8" opacity="0.7" />; })}
      {pose === 'celu' && <g transform="translate(0 -340) rotate(-4)"><rect x="-34" y="-60" width="68" height="120" rx="12" fill="#23252F" stroke={OL} strokeWidth="3.6" /><rect x="-26" y="-50" width="52" height="100" rx="7" fill="#BFE6FF" /><path d="M-20 -44 L-4 -44 L-20 -10Z" fill="#FFF" opacity="0.4" /></g>}
    </g>
    {bz.map((b, i) => <Brazo key={i} s={i ? 1 : -1} sh={[i ? 78 : -78, -408]} el={b.el} ha={b.ha} who={who} abierta={abierta} />)}
    <g transform={`translate(0 ${-590 + resp * -0.2}) scale(1.2)`}><Cabeza who={who} exp={exp} t={t} look={look} habla={habla} capa="frente" gorro={gorro} /></g>
    {pose === 'cara' && bz.map((b, i) => <Mano key={i} x={b.ha[0]} y={b.ha[1]} ang={i ? -60 : -120} abierta />)}
    {pose === 'piensa' && <Mano x={bz[1].ha[0]} y={bz[1].ha[1]} ang={-100} />}
  </g></g>;
};
