// Estilo nuevo N2 (18 dic 2026): siluetas tipo MasterBlox, elegido por el dueño ("Otro estilo" → "Siluetas tipo MasterBlox").
// Hecho desde cero; no importa nada de los motores viejos ni de N1.
// Rasgos: cara oscura redonda con ojos blancos enormes y brillantes, rubor rosa, cuerpo simple con piernas finas
// y tenis blancos, borde blanco tipo sticker con sombra suave, fondos pintados SIN contorno y desenfocados,
// mucha luz (rayos, brillo, partículas), letras redondas gruesas (Lilita One / Fredoka, licencia OFL).
// Se mantiene la ropa y los accesorios: Xeno gorra con visera amarilla y "?", buzo verde con "?";
// Sofía pelo largo castaño, broche de estrella, blusa blanca y chaqueta lila.
import React from 'react';
import { registerRoot, Composition, useCurrentFrame, AbsoluteFill, staticFile, delayRender, continueRender } from 'remotion';

const W = 1920, H = 1080, FPS = 60;
const TIT = "'Lilita One', 'Fredoka', sans-serif";
const TXT = "'Fredoka', sans-serif";
if (typeof document !== 'undefined') {
  const h = delayRender('fuentes');
  Promise.all([['Lilita One', 'fonts/lilita400.woff2', '400'], ['Fredoka', 'fonts/fredoka700.woff2', '700'], ['Fredoka', 'fonts/fredoka400.woff2', '400']]
    .map(([n, f, w]) => new FontFace(n, `url(${staticFile(f)})`, { weight: w }).load().then((ff) => document.fonts.add(ff))))
    .then(() => continueRender(h)).catch(() => continueRender(h));
}
const ez = (t) => (t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t));
const rnd = (k) => { const x = Math.sin(k * 91.7 + 17.3) * 43758.5453; return x - Math.floor(x); };
const pop = (t, d = 0.35) => { if (t <= 0) return 0; if (t >= d) return 1; const u = t / d; return 1 + 2.2 * Math.pow(u - 1, 3) + 1.2 * Math.pow(u - 1, 2); };

const CARA = '#1E1B33', MANO = '#1E1B33';
const PAL = {
  X: { pelo: '#6E4128', peloL: '#B47A4C', peloS: '#4A2A18', gorra: '#2B2A38', gorraL: '#4B4A5E', visera: '#F6C230', viseraS: '#C9930F', ropa: '#36B865', ropaS: '#1F8A48', pant: '#2A2E4C', pantS: '#1B1E36' },
  S: { pelo: '#7A4529', peloL: '#C08550', peloS: '#4E2A16', ropa: '#B79AEE', ropaS: '#8668C8', blusa: '#FFFFFF', blusaS: '#DCD8EC', pant: '#323559', pantS: '#20223D', broche: '#FFD23F' },
};

// Personajes v2 (pedido del dueño: "Los personajes" no gustaban). Copian a MasterBlox:
// cabeza azul oscuro con volumen, ojos blancos ovalados grandes con pupila negra grande y brillo,
// sin cejas ni párpados gruesos, pelo con volumen y rizos, ropa con sombra suave y borde fino.
const Filtros = () => <defs>
  <filter id="sticker" x="-25%" y="-25%" width="150%" height="150%">
    <feMorphology in="SourceAlpha" operator="dilate" radius="2.5" result="d" />
    <feFlood floodColor="#FFFFFF" floodOpacity="0.6" /><feComposite in2="d" operator="in" result="borde" />
    <feGaussianBlur in="d" stdDeviation="7" result="gl" /><feFlood floodColor="#FFFFFF" floodOpacity="0.22" /><feComposite in2="gl" operator="in" result="halo" />
    <feGaussianBlur in="SourceAlpha" stdDeviation="9" result="sb" /><feOffset in="sb" dx="0" dy="12" result="so" />
    <feFlood floodColor="#000" floodOpacity="0.3" /><feComposite in2="so" operator="in" result="sombra" />
    <feMerge><feMergeNode in="sombra" /><feMergeNode in="halo" /><feMergeNode in="borde" /><feMergeNode in="SourceGraphic" /></feMerge>
  </filter>
  <filter id="bloom" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="22" />
    <feComponentTransfer><feFuncR type="linear" slope="1.5" intercept="-0.45" /><feFuncG type="linear" slope="1.5" intercept="-0.45" /><feFuncB type="linear" slope="1.5" intercept="-0.45" /></feComponentTransfer></filter>
  <filter id="dof"><feGaussianBlur stdDeviation="4" /></filter>
  <radialGradient id="caraG" cx="0.36" cy="0.28" r="0.85"><stop offset="0" stopColor="#4C4870" /><stop offset="0.55" stopColor="#25223D" /><stop offset="1" stopColor="#13112A" /></radialGradient>
  <linearGradient id="ojoG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFFFFF" /><stop offset="0.7" stopColor="#F4F6FB" /><stop offset="1" stopColor="#CFD6E8" /></linearGradient>
  {Object.entries(PAL).map(([k, p]) => <g key={k}>
    <linearGradient id={`ropa${k}`} x1="0" y1="0" x2="0.25" y2="1"><stop offset="0" stopColor={p.ropa} /><stop offset="1" stopColor={p.ropaS} /></linearGradient>
    <linearGradient id={`pant${k}`} x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor={p.pant} /><stop offset="1" stopColor={p.pantS} /></linearGradient>
    <linearGradient id={`pelo${k}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={p.peloL} /><stop offset="0.45" stopColor={p.pelo} /><stop offset="1" stopColor={p.peloS} /></linearGradient>
  </g>)}
  <linearGradient id="gorraG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#4B4A5E" /><stop offset="1" stopColor="#24232F" /></linearGradient>
</defs>;

const Ojos = ({ exp, look = 0, t, who }) => {
  const blink = (t + (who === 'S' ? 1.1 : 0)) % 3.6 > 3.48;
  const lx = look * 8 + (exp === 'nervioso' ? Math.sin(t * 40) * 1.5 : 0);
  if (blink || exp === 'feliz') return <g fill="none" stroke="#F4F6FB" strokeWidth="9" strokeLinecap="round">
    {exp === 'feliz' ? <><path d="M-62 8 Q-40 -18 -18 8" /><path d="M18 8 Q40 -18 62 8" /></> : <><path d="M-64 6 Q-40 14 -16 6" /><path d="M16 6 Q40 14 64 6" /></>}</g>;
  const big = exp === 'sorprendido';
  const rx = big ? 32 : 29, ry = big ? 38 : 34, pr = big ? 10 : exp === 'nervioso' ? 12 : 16;
  return <g>{[-40, 40].map((x) => <g key={x} transform={`translate(${x} 4)`}>
    <ellipse rx={rx} ry={ry} fill="url(#ojoG)" />
    {exp === 'enamorado'
      ? <path transform={`translate(${lx} 3)`} d="M0 15 C-24 -2 -17 -21 0 -10 C17 -21 24 -2 0 15Z" fill="#FF4F8B" />
      : <circle cx={lx} cy={4} r={pr} fill="#0B0A14" />}
    <circle cx={lx - 7} cy={-4} r={big ? 4 : 6.5} fill="#FFFFFF" />
    <circle cx={lx + 6} cy={12} r="2.5" fill="#FFFFFF" opacity="0.85" />
  </g>)}</g>;
};
const Boca = ({ exp, habla, t }) => {
  const a = habla ? Math.max(0, Math.sin(t * 21) * Math.sin(t * 6.7)) : 0;
  if (exp === 'sorprendido') return <ellipse cx="0" cy="58" rx="9" ry="12" fill="#3B0E1C" />;
  if (exp === 'feliz' || exp === 'enamorado' || a > 0.25) {
    const k = exp === 'feliz' || exp === 'enamorado' ? 1 : 0.5 + a * 0.6;
    return <g transform={`translate(0 50) scale(1 ${k})`}><path d="M-24 0 Q0 4 24 0 Q20 30 0 32 Q-20 30 -24 0Z" fill="#3B0E1C" /><ellipse cx="0" cy="23" rx="11" ry="6" fill="#FF7E98" /><path d="M-20 2 L20 2" stroke="#FFFFFF" strokeWidth="5" strokeLinecap="round" /></g>;
  }
  if (exp === 'nervioso') return <path d="M-18 60 q4.5 -6 9 0 t9 0 t9 0 t9 0" fill="none" stroke="#E8E2F2" strokeWidth="4.5" strokeLinecap="round" />;
  if (exp === 'avergonzado') return <path d="M-10 60 Q0 56 10 60" fill="none" stroke="#E8E2F2" strokeWidth="4.5" strokeLinecap="round" />;
  return <path d="M-14 56 Q0 63 14 56" fill="none" stroke="#E8E2F2" strokeWidth="4.5" strokeLinecap="round" />;
};

const Rizos = ({ pts, r = 17, k }) => <g>{pts.map(([x, y], i) => <g key={i}>
  <circle cx={x} cy={y} r={r} fill={`url(#pelo${k})`} />
  <path d={`M${x - r * 0.55} ${y - r * 0.2} Q${x - r * 0.1} ${y - r * 0.8} ${x + r * 0.5} ${y - r * 0.35}`} fill="none" stroke={PAL[k].peloL} strokeWidth="3.5" strokeLinecap="round" opacity="0.8" />
</g>)}</g>;

const Cabeza = ({ who, exp = 'normal', t, look, habla }) => {
  const p = PAL[who];
  const rub = exp === 'avergonzado' || exp === 'enamorado' ? 0.8 : 0.42;
  return <g>
    {who === 'S' && <g>
      <path d="M-104 -30 Q-130 -130 0 -136 Q130 -130 104 -30 Q124 60 118 150 Q126 200 100 236 Q84 210 70 220 L56 70 L-56 70 L-70 220 Q-84 210 -100 236 Q-126 200 -118 150 Q-124 60 -104 -30Z" fill={`url(#peloS)`} />
      {[-96, -80, 80, 96].map((x, i) => <path key={i} d={`M${x} 40 Q${x + (x < 0 ? -10 : 10)} 120 ${x} 200`} fill="none" stroke={p.peloL} strokeWidth="4" opacity="0.5" strokeLinecap="round" />)}
    </g>}
    {who === 'X' && <Rizos k="X" pts={[[-92, -22], [-98, 8], [92, -22], [98, 8]]} r={20} />}
    <circle r="100" fill="url(#caraG)" />
    <ellipse cx="-34" cy="-52" rx="38" ry="20" fill="#FFFFFF" opacity="0.07" transform="rotate(-20 -34 -52)" />
    <ellipse cx="-58" cy="38" rx="18" ry="10" fill="#FF7AA8" opacity={rub} />
    <ellipse cx="58" cy="38" rx="18" ry="10" fill="#FF7AA8" opacity={rub} />
    {exp === 'avergonzado' && [-66, -56, -46, 46, 56, 66].map((x, i) => <path key={i} d={`M${x} 30 l-6 12`} stroke="#FF8FB4" strokeWidth="3.5" strokeLinecap="round" />)}
    <Ojos exp={exp === 'avergonzado' ? 'normal' : exp} look={exp === 'avergonzado' ? -0.6 : look} t={t} who={who} />
    <Boca exp={exp} habla={habla} t={t} />
    {exp === 'nervioso' && <path transform={`translate(92 ${-30 + (t * 30) % 22})`} d="M0 -16 Q11 4 0 11 Q-11 4 0 -16Z" fill="#9EDCFF" />}
    {who === 'X' && <g>
      <Rizos k="X" pts={[[-74, -50], [-50, -58], [-24, -62], [2, -63], [28, -62], [54, -58], [78, -50]]} r={18} />
      <path d="M-90 -62 Q-88 -150 0 -154 Q88 -150 90 -62Z" fill="url(#gorraG)" />
      <path d="M-50 -132 Q-24 -146 12 -144" fill="none" stroke="#6A6982" strokeWidth="8" strokeLinecap="round" opacity="0.7" />
      <path d="M-102 -64 Q0 -42 102 -64 Q106 -52 94 -46 Q0 -26 -94 -46 Q-106 -52 -102 -64Z" fill={p.visera} />
      <path d="M-90 -48 Q0 -30 90 -48" fill="none" stroke={p.viseraS} strokeWidth="5" opacity="0.8" />
      <circle cx="0" cy="-104" r="21" fill={p.visera} /><text x="0" y="-93" textAnchor="middle" fontFamily={TIT} fontSize="32" fill="#24232F">?</text>
    </g>}
    {who === 'S' && <g>
      <path d="M-100 -26 Q-100 -118 0 -122 Q100 -118 100 -26 Q88 -58 62 -62 Q52 -40 32 -62 Q14 -38 -6 -64 Q-26 -38 -44 -64 Q-76 -64 -100 -26Z" fill={`url(#peloS)`} />
      <path d="M-56 -96 Q-22 -112 22 -110" fill="none" stroke={p.peloL} strokeWidth="7" strokeLinecap="round" opacity="0.85" />
      <path transform="translate(70 -84) rotate(14)" d="M0 -20 L6 -7 L20 -6 L9 3 L12 18 L0 10 L-12 18 L-9 3 L-20 -6 L-6 -7Z" fill={p.broche} stroke="#E0A800" strokeWidth="2" />
    </g>}
  </g>;
};

// Cuerpo entero (origen entre los pies; alto ~660; cabeza en y -560).
const MANOS = {
  abajo: [[-96, -228], [96, -228]], arriba: [[-150, -540], [150, -540]], cara: [[-72, -482], [72, -482]],
  senala: [[-96, -228], [210, -430]], celu: [[-30, -300], [30, -300]],
};
const Mano = ({ x, y }) => <g><circle cx={x} cy={y} r="17" fill={MANO} /><circle cx={x - 6} cy={y - 5} r="5" fill="#FFFFFF" opacity="0.08" /></g>;
const Cuerpo = ({ who, exp, t, look, habla, brazos = 'abajo', paso = 0 }) => {
  const p = PAL[who];
  const resp = Math.sin(t * 2.2) * 3;
  const sway = Math.sin(t * 1.3) * 3 + (brazos === 'arriba' ? Math.sin(t * 9) * 12 : 0);
  const manos = MANOS[brazos].map(([x, y], i) => [x, y + (i ? sway : -sway)]);
  const pierna = (s) => { const a = paso ? Math.sin(t * 9 + (s > 0 ? Math.PI : 0)) * 20 : 0; return <g transform={`translate(${s * 30} -210) rotate(${a})`}>
    <rect x="-16" y="0" width="32" height="196" rx="15" fill={`url(#pant${who})`} />
    <path d={`M-22 186 Q-24 214 ${s * 6 + 26} 214 Q${s * 6 + 40} 200 16 182Z`} fill="#FFFFFF" />
    <path d={`M-22 207 L${s * 6 + 32} 207`} stroke="#CDD2E0" strokeWidth="5" /></g>; };
  const brazo = ([x1, y1], i) => { const sx = i ? 74 : -74, sy = -388 + resp * 0.3; const mx = (sx + x1) / 2 + (i ? 26 : -26), my = (sy + y1) / 2 + 18;
    return <path key={i} d={`M${sx} ${sy} Q${mx} ${my} ${x1} ${y1}`} fill="none" stroke={`url(#ropa${who})`} strokeWidth="30" strokeLinecap="round" />; };
  return <g><ellipse cx="0" cy="6" rx="96" ry="16" fill="#000" opacity="0.22" /><g filter="url(#sticker)">
    {pierna(-1)}{pierna(1)}
    {manos.map(brazo)}
    <g transform={`translate(0 ${resp * 0.3})`}>
      <rect x="-14" y="-420" width="28" height="22" fill={MANO} />
      <path d="M-58 -404 Q-84 -402 -86 -374 L-84 -204 Q0 -192 84 -204 L86 -374 Q84 -402 58 -404Z" fill={`url(#ropa${who})`} />
      {who === 'X' ? <g>
        <path d="M-50 -404 Q0 -366 50 -404 Q42 -376 0 -370 Q-42 -376 -50 -404Z" fill={p.ropaS} />
        <path d="M-56 -406 Q-64 -436 -30 -446 M56 -406 Q64 -436 30 -446" fill="none" stroke={p.ropaS} strokeWidth="14" strokeLinecap="round" />
        <path d="M-14 -378 L-18 -330 M14 -378 L18 -330" stroke="#FFFFFF" strokeWidth="5" strokeLinecap="round" />
        <text x="0" y="-298" textAnchor="middle" fontFamily={TIT} fontSize="60" fill={p.ropaS} opacity="0.95">?</text>
        <path d="M-48 -268 L48 -268 L56 -226 L-56 -226Z" fill="none" stroke={p.ropaS} strokeWidth="4" opacity="0.6" />
        <rect x="-84" y="-218" width="168" height="16" rx="8" fill={p.ropaS} />
      </g> : <g>
        <path d="M-34 -404 L-44 -200 L44 -200 L34 -404 Q0 -368 -34 -404Z" fill={p.blusa} />
        <path d="M-34 -404 L-44 -200" stroke={p.blusaS} strokeWidth="6" /><path d="M34 -404 L44 -200" stroke={p.blusaS} strokeWidth="6" />
      </g>}
      {brazos === 'celu' && <g transform="translate(0 -308) rotate(-6)"><rect x="-32" y="-56" width="64" height="112" rx="12" fill="#22242E" /><rect x="-25" y="-48" width="50" height="96" rx="7" fill="#BFE6FF" /></g>}
    </g>
    <g transform={`translate(0 ${-512 + resp * -0.2})`}><Cabeza who={who} exp={exp} t={t} look={look} habla={habla} /></g>
    {manos.map(([x, y], i) => <Mano key={i} x={x} y={y} />)}
  </g></g>;
};
const Busto = (props) => <g transform="translate(0 512)"><Cuerpo {...props} brazos={props.brazos || 'abajo'} /></g>;
// ---------- Luz y post ----------
const Glow = ({ x, y, r, c, o = 0.7, k }) => <g><defs><radialGradient id={`g${k}`}><stop offset="0" stopColor={c} stopOpacity={o} /><stop offset="1" stopColor={c} stopOpacity="0" /></radialGradient></defs>
  <circle cx={x} cy={y} r={r} fill={`url(#g${k})`} style={{ mixBlendMode: 'screen' }} /></g>;
const Rayos = ({ t, x = 1700, c = '#FFF1B8', o = 0.2 }) => <g style={{ mixBlendMode: 'screen' }}>{[0, 1, 2, 3, 4].map((i) =>
  <path key={i} d={`M${x + i * 110} -40 L${x + 70 + i * 110} -40 L${x - 760 + i * 150} ${H + 40} L${x - 920 + i * 150} ${H + 40}Z`} fill={c} opacity={o + 0.06 * Math.sin(t * 0.9 + i)} />)}</g>;
const Vineta = ({ o = 0.55 }) => <g><defs><radialGradient id="vin" cx="0.5" cy="0.5" r="0.78"><stop offset="0.6" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#060312" stopOpacity={o} /></radialGradient></defs><rect width={W} height={H} fill="url(#vin)" /></g>;
const Particulas = ({ t, n = 40, c = '#FFFFFF', sube = 20 }) => <g>{Array.from({ length: n }).map((_, i) => {
  const x = rnd(i) * W + Math.sin(t * 0.6 + i) * 20, y = ((rnd(i + 50) * H - t * sube * (0.4 + rnd(i + 9))) % H + H) % H;
  return <circle key={i} cx={x} cy={y} r={1.5 + rnd(i + 7) * 4} fill={c} opacity={(0.3 + 0.6 * Math.abs(Math.sin(t * 1.5 + i))) * 0.8} />;
})}</g>;
const Rotulo = ({ txt, t }) => { const a = ez(t / 0.3); return <g opacity={a} transform="translate(40 36)">
  <rect width={txt.length * 15 + 36} height="48" rx="10" fill="#16121E" opacity="0.85" />
  <text x="18" y="33" fontFamily={TIT} fontSize="28" letterSpacing="1" fill="#FFFFFF">{txt}</text></g>; };
const Palabra = ({ txt, t, y = 960, c = '#FFD23F' }) => { const s = pop(t); return <g transform={`translate(960 ${y}) scale(${s})`}>
  <text textAnchor="middle" y="10" fontFamily={TIT} fontSize="150" fill="#000" opacity="0.35">{txt}</text>
  <text textAnchor="middle" fontFamily={TIT} fontSize="150" fill={c} stroke="#1B1420" strokeWidth="16" paintOrder="stroke" strokeLinejoin="round">{txt}</text></g>; };
const Sub = ({ txt, clave = [] }) => <text x="960" y="1036" textAnchor="middle" fontFamily={TXT} fontWeight="700" fontSize="46" stroke="#140F1C" strokeWidth="10" paintOrder="stroke" strokeLinejoin="round">
  {txt.split(' ').map((w, i) => <tspan key={i} fill={clave.includes(w) ? '#FFD23F' : '#FFFFFF'}>{w + ' '}</tspan>)}</text>;

// ---------- Fondos pintados (sin contorno) ----------
const CuartoNoche = ({ t }) => <g>
  <defs><linearGradient id="pn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2B3FA8" /><stop offset="1" stopColor="#1B2A7A" /></linearGradient></defs>
  <rect width={W} height={H} fill="url(#pn)" />
  {Array.from({ length: 24 }).map((_, i) => <rect key={i} x={i * 80} y="0" width="3" height="900" fill="#3A50C0" opacity="0.5" />)}
  <rect x="0" y="880" width={W} height="200" fill="#16205E" />
  <g transform="translate(200 120)"><rect width="360" height="330" rx="14" fill="#0E1648" /><circle cx="260" cy="90" r="46" fill="#FFF4D2" /><circle cx="280" cy="78" r="42" fill="#0E1648" opacity="0.25" />
    {Array.from({ length: 14 }).map((_, i) => <circle key={i} cx={20 + rnd(i) * 320} cy={20 + rnd(i + 30) * 290} r={1.5 + rnd(i + 4) * 2.5} fill="#FFF" opacity={0.4 + 0.6 * Math.abs(Math.sin(t * 2 + i))} />)}
    <rect x="172" y="0" width="14" height="330" fill="#E9E6F7" opacity="0.9" /><rect x="0" y="158" width="360" height="14" fill="#E9E6F7" opacity="0.9" />
    <rect x="-8" y="-8" width="376" height="346" rx="18" fill="none" stroke="#E9E6F7" strokeWidth="16" /></g>
  {[-1, 1].map((s) => <path key={s} d={s < 0 ? `M110 70 L250 70 Q${220 + Math.sin(t) * 8} 300 240 500 L110 500Z` : `M650 70 L510 70 Q${540 + Math.sin(t + 1) * 8} 300 520 500 L650 500Z`} fill="#3956C9" />)}
  <rect x="90" y="56" width="580" height="18" rx="9" fill="#C59A62" />
  <g transform="translate(820 170)"><rect width="150" height="200" rx="8" fill="#1E2A6E" /><path d="M75 40 Q102 84 94 136 L56 136 Q48 84 75 40Z" fill="#FF7A55" /><circle cx="75" cy="92" r="12" fill="#9AD8FF" /><path d="M62 136 L75 168 L88 136Z" fill="#FFD23F" /></g>
  <g transform="translate(1060 300)"><rect width="320" height="18" rx="6" fill="#7E5434" />{[0, 1, 2, 3, 4].map((i) => <rect key={i} x={16 + i * 30} y={-74 + (i % 2) * 10} width="26" height={74 - (i % 2) * 10} rx="4" fill={['#E8574A', '#3FA9F5', '#FFC83D', '#9B7BFF', '#2BBF7A'][i]} />)}<circle cx="260" cy="-28" r="26" fill="#EDEAF7" /></g>
  <g transform="translate(1450 520)"><rect width="200" height="240" rx="14" fill="#5C3C28" /><rect x="20" y="40" width="160" height="70" rx="8" fill="#6E4A30" /><circle cx="100" cy="74" r="8" fill="#E6C08A" />
    <rect x="84" y="-120" width="32" height="120" fill="#3D6FD9" /><path d="M20 -120 L180 -120 L150 -230 L50 -230Z" fill="#FFE2A0" />
    <rect x="120" y="-34" width="70" height="32" rx="6" fill="#15151C" /><text x="155" y="-10" textAnchor="middle" fontFamily={TIT} fontSize="24" fill="#FF5A5A">23:47</text></g>
</g>;

const Patio = ({ t }) => <g>
  <defs><linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#9FD4FF" /><stop offset="1" stopColor="#DDF1FF" /></linearGradient></defs>
  <rect width={W} height={H} fill="url(#cielo)" />
  {[[300, 150, 1], [1350, 110, 0.8]].map(([x, y, s], i) => <g key={i} transform={`translate(${x + Math.sin(t * 0.2 + i) * 30} ${y}) scale(${s})`} opacity="0.9"><ellipse cx="0" cy="0" rx="120" ry="40" fill="#FFF" /><ellipse cx="-50" cy="-24" rx="60" ry="44" fill="#FFF" /><ellipse cx="40" cy="-30" rx="70" ry="52" fill="#FFF" /></g>)}
  <path d="M0 600 Q300 520 640 590 Q1000 500 1360 580 Q1660 520 1920 580 L1920 760 L0 760Z" fill="#9AD67E" />
  <rect x="0" y="700" width={W} height="400" fill="#7CC35F" />
  <path d="M0 840 Q960 800 1920 840 L1920 1080 L0 1080Z" fill="#E8D6B4" />
  {[[200, 700, 1.15], [700, 690, 0.95], [1280, 690, 0.95], [1760, 700, 1.2]].map(([x, y, s], i) => <g key={i} transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(t * 1.1 + i) * 1.2})`}>
    <rect x="-16" y="-120" width="32" height="140" rx="10" fill="#8A5A36" />
    <circle cx="0" cy="-200" r="92" fill="#4FB24A" /><circle cx="-62" cy="-150" r="68" fill="#43A33F" /><circle cx="64" cy="-148" r="70" fill="#5BC155" /><circle cx="-20" cy="-250" r="60" fill="#6ACB62" />
    <circle cx="-30" cy="-226" r="14" fill="#FFF" opacity="0.35" /></g>)}
  {[[420, 820], [1500, 820]].map(([x, y], i) => <g key={i} transform={`translate(${x} ${y})`}><circle cx="-40" cy="0" r="44" fill="#3E9D3B" /><circle cx="20" cy="-14" r="54" fill="#4FB24A" /><circle cx="70" cy="4" r="40" fill="#3E9D3B" /></g>)}
</g>;

const Vacio = ({ t }) => <g>
  <defs><radialGradient id="void" cx="0.5" cy="0.45" r="0.8"><stop offset="0" stopColor="#4B2C93" /><stop offset="1" stopColor="#140B2E" /></radialGradient></defs>
  <rect width={W} height={H} fill="url(#void)" /><Particulas t={t} n={80} c="#E2D4FF" sube={22} />
</g>;

// ---------- Tomas ----------
const Cam = ({ f, dur = 180, z0 = 1, z1 = 1.06, cx = 960, cy = 540, children }) => { const z = z0 + (z1 - z0) * ez(f / dur);
  return <g transform={`translate(${cx} ${cy}) scale(${z}) translate(${-cx} ${-cy})`}>{children}</g>; };

const T1 = ({ f }) => { const t = f / FPS; return <g>
  <Cam f={f} z1={1.07} cx={1100} cy={700}>
    <g filter="url(#dof)"><CuartoNoche t={t} /></g>
    <g transform="translate(1120 740) scale(1.1)" filter="url(#sticker)">
      <rect x="-420" y="-330" width="840" height="310" rx="40" fill="#6E4A30" /><rect x="-380" y="-300" width="760" height="40" rx="20" fill="#86593A" />
      <ellipse cx="0" cy="-150" rx="250" ry="80" fill="#F2F0FA" />
    </g>
    <g transform="translate(1120 590) scale(0.9)"><Cabeza who="X" exp="nervioso" t={t} look={0.5} /></g>
    <g transform="translate(1120 740) scale(1.1)">
      <path d="M-440 0 Q0 -90 440 0 L470 320 L-470 320Z" fill="#2E9CA0" />
      <path d="M-380 60 Q0 0 380 60 M-400 160 Q0 100 400 160" fill="none" stroke="#237E83" strokeWidth="12" strokeLinecap="round" />
      <g transform="translate(110 -30) rotate(-8)"><rect x="-44" y="-74" width="88" height="148" rx="16" fill="#22242E" /><rect x="-35" y="-63" width="70" height="126" rx="9" fill="#CDEBFF" />
        <circle cx="-48" cy="20" r="24" fill={MANO} /><circle cx="48" cy="20" r="24" fill={MANO} /></g>
    </g>
  </Cam>
  <Glow x={1640} y={380} r={420} c="#FFC46B" o={0.6} k="a" /><Glow x={1240} y={720} r={260} c="#9FDCFF" o={0.6} k="b" /><Glow x={380} y={260} r={360} c="#A9C2FF" o={0.35} k="c" />
  <Particulas t={t} n={30} c="#D5E2FF" sube={12} /><Vineta o={0.7} />
  <Rotulo txt="LUNES · 11:47 P. M." t={t} /><Sub txt="Son casi las doce. Y no dejas de pensar en ella." clave={['ella.']} />
</g>; };

const T2 = ({ f }) => { const t = f / FPS; return <g>
  <g filter="url(#dof)" transform="translate(-500 -260) scale(1.5)"><CuartoNoche t={t} /></g>
  <g filter="url(#dof)"><Glow x={300} y={200} r={600} c="#FFC46B" o={0.4} k="d" /></g>
  <Cam f={f} z1={1.05} cy={460}><g transform="translate(960 500) scale(2.4)"><Busto who="X" exp="avergonzado" t={t} look={0.3} habla /></g></Cam>
  <Glow x={960} y={1080} r={560} c="#9FDCFF" o={0.4} k="e" /><Particulas t={t} n={26} c="#D5E2FF" sube={12} /><Vineta o={0.65} />
  <Sub txt="Ella no está aquí. Pero siente que te oyó." clave={['oyó.']} />
</g>; };

const T3 = ({ f }) => { const t = f / FPS; const bb = [{ at: 0.4, yo: false, txt: '¿Me estabas pensando?' }, { at: 1.3, yo: true, txt: '¿¿QUÉ?? no' }, { at: 2.2, yo: false, txt: 'Te escuché. Clarito.' }];
  return <g><Vacio t={t} />
    <Cam f={f} z1={1.08}><g transform={`translate(960 ${560 + Math.sin(t * 1.6) * 10}) rotate(${-4 + Math.sin(t) * 1.5})`} filter="url(#sticker)">
      <rect x="-250" y="-470" width="500" height="940" rx="60" fill="#22202C" />
      <rect x="-226" y="-446" width="452" height="892" rx="42" fill="#F2EEF9" />
      <path d="M-226 -404 Q-226 -446 -184 -446 L184 -446 Q226 -446 226 -404 L226 -326 L-226 -326Z" fill="#7C5BD6" />
      <g transform="translate(-160 -386) scale(0.24)"><Cabeza who="S" exp="feliz" t={t} /></g>
      <text x="-110" y="-392" fontFamily={TIT} fontSize="36" fill="#FFF">Sofía</text><text x="-110" y="-356" fontFamily={TXT} fontWeight="400" fontSize="22" fill="#E6DCFF">en línea</text>
      {bb.map((b, i) => { const a = pop(t - b.at, 0.3); if (a <= 0) return null; const w = b.txt.length * 17 + 50, x = b.yo ? 200 - w : -200;
        return <g key={i} transform={`translate(${x + (b.yo ? w : 0)} ${-250 + i * 124}) scale(${a}) translate(${b.yo ? -w : 0} 0)`}>
          <rect width={w} height="86" rx="28" fill={b.yo ? '#5FD38D' : '#FFFFFF'} stroke="#E2DAF2" strokeWidth="3" />
          <text x="25" y="56" fontFamily={TXT} fontWeight="700" fontSize="31" fill="#1E1828">{b.txt}</text></g>; })}
    </g></Cam>
    <Vineta o={0.5} /><Rotulo txt="11:48 P. M." t={t} /></g>; };

const T4 = ({ f }) => { const t = f / FPS; return <g>
  <Cam f={f} z0={1.04} z1={1} cy={700}>
    <g filter="url(#dof)"><Patio t={t} /></g>
    <g transform="translate(760 960) scale(1.0)"><Cuerpo who="X" exp="sorprendido" t={t} look={0.8} brazos="cara" /></g>
    <g transform="translate(1160 960) scale(1.0)"><Cuerpo who="S" exp="feliz" t={t} look={-0.8} brazos="arriba" /></g>
  </Cam>
  <Rayos t={t} x={1750} /><Glow x={1750} y={60} r={700} c="#FFF1B8" o={0.45} k="f" />
  <Particulas t={t} n={36} c="#FFFFFF" sube={10} /><Vineta o={0.35} />
  <Rotulo txt="MARTES · RECREO" t={t} /><Palabra txt="¡TE ESCUCHÓ!" t={t - 0.6} y={180} />
</g>; };

const TOMAS = [T1, T2, T3, T4];
const DUR = 180, FUND = 12;
const Demo = () => {
  const f = useCurrentFrame();
  const i = Math.min(TOMAS.length - 1, Math.floor(f / DUR));
  const T = TOMAS[i], local = f - i * DUR;
  const Prev = i > 0 && local < FUND ? TOMAS[i - 1] : null;
  return <AbsoluteFill style={{ background: '#000' }}>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
      <Filtros />
      {Prev && <Prev f={DUR + local} />}
      <g id="esc" opacity={Prev ? ez(local / FUND) : 1}><T f={local} /></g>
      <use href="#esc" filter="url(#bloom)" opacity="0.4" style={{ mixBlendMode: 'screen' }} />
    </svg>
  </AbsoluteFill>;
};

registerRoot(() => <Composition id="DEMO-N2" component={Demo} durationInFrames={DUR * TOMAS.length} fps={FPS} width={W} height={H} />);
