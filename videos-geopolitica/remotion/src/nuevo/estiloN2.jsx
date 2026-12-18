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

const CARA = '#2A1D1F', CARA_L = '#46333A', MANO = '#2A1D1F';
const PAL = {
  X: { pelo: '#7A4A2A', peloL: '#B07A4E', gorra: '#2F2D3A', visera: '#F7C531', ropa: '#2DB35C', ropaS: '#1E8A45', pant: '#2B2F4A' },
  S: { pelo: '#7B4A2C', peloL: '#B9824F', ropa: '#B497EA', ropaS: '#8C6FC9', blusa: '#FFFFFF', pant: '#33345A', broche: '#FFD23F' },
};

// Filtro sticker: borde claro + sombra suave (como en MasterBlox).
const Filtros = () => <defs>
  <filter id="sticker" x="-20%" y="-20%" width="140%" height="140%">
    <feMorphology in="SourceAlpha" operator="dilate" radius="5" result="d" />
    <feFlood floodColor="#FFF6EC" floodOpacity="0.95" /><feComposite in2="d" operator="in" result="borde" />
    <feGaussianBlur in="d" stdDeviation="10" result="sb" /><feOffset in="sb" dx="0" dy="10" result="so" />
    <feFlood floodColor="#000" floodOpacity="0.28" /><feComposite in2="so" operator="in" result="sombra" />
    <feMerge><feMergeNode in="sombra" /><feMergeNode in="borde" /><feMergeNode in="SourceGraphic" /></feMerge>
  </filter>
  <filter id="bloom" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="22" />
    <feComponentTransfer><feFuncR type="linear" slope="1.5" intercept="-0.45" /><feFuncG type="linear" slope="1.5" intercept="-0.45" /><feFuncB type="linear" slope="1.5" intercept="-0.45" /></feComponentTransfer></filter>
  <filter id="dof"><feGaussianBlur stdDeviation="4" /></filter>
  <radialGradient id="caraG" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stopColor={CARA_L} /><stop offset="0.7" stopColor={CARA} /></radialGradient>
</defs>;

// ---------- Cara: ojos blancos enormes ----------
const Ojos = ({ exp, look = 0, t, who }) => {
  const blink = (t + (who === 'S' ? 1.1 : 0)) % 3.6 > 3.48;
  const lx = look * 9;
  if (blink || exp === 'feliz') return <g fill="none" stroke="#FFFFFF" strokeWidth="11" strokeLinecap="round">
    {exp === 'feliz' ? <><path d="M-62 4 Q-42 -22 -22 4" /><path d="M22 4 Q42 -22 62 4" /></> : <><path d="M-62 0 Q-42 8 -22 0" /><path d="M22 0 Q42 8 62 0" /></>}</g>;
  const R = exp === 'sorprendido' ? 33 : 29, p = exp === 'sorprendido' ? 10 : 15;
  return <g>{[-42, 42].map((x) => <g key={x} transform={`translate(${x} 0)`}>
    <circle r={R} fill="#FFFFFF" />
    {exp === 'enamorado'
      ? <path transform={`translate(${lx} 3) scale(1.05)`} d="M0 14 C-22 -2 -16 -20 0 -10 C16 -20 22 -2 0 14Z" fill="#FF4F8B" />
      : <circle cx={lx} cy={3} r={p} fill="#14090C" />}
    <circle cx={lx - 6} cy={-6} r={exp === 'sorprendido' ? 4 : 6} fill="#FFFFFF" />
    {exp === 'nervioso' && <path d={`M${-R + 4} -4 Q0 ${-R - 6} ${R - 4} -4`} fill="none" stroke={CARA} strokeWidth="10" />}
  </g>)}</g>;
};
const Boca = ({ exp, habla, t }) => {
  const a = habla ? Math.max(0, Math.sin(t * 21) * Math.sin(t * 6.7)) : 0;
  if (exp === 'sorprendido') return <ellipse cx="0" cy="58" rx="13" ry="17" fill="#5A1020" />;
  if (exp === 'feliz' || exp === 'enamorado' || a > 0.3) {
    const k = exp === 'feliz' || exp === 'enamorado' ? 1 : 0.6 + a * 0.5;
    return <g transform={`translate(0 48) scale(1 ${k})`}><path d="M-30 0 Q0 4 30 0 Q24 36 0 38 Q-24 36 -30 0Z" fill="#5A1020" /><ellipse cx="0" cy="28" rx="14" ry="8" fill="#FF7E93" /><path d="M-26 2 L26 2" stroke="#FFFFFF" strokeWidth="6" strokeLinecap="round" /></g>;
  }
  if (exp === 'nervioso') return <path d="M-26 60 q6.5 -8 13 0 t13 0 t13 0 t13 0" fill="none" stroke="#F3D9DE" strokeWidth="6" strokeLinecap="round" />;
  return <path d="M-18 56 Q0 66 18 56" fill="none" stroke="#F3D9DE" strokeWidth="6" strokeLinecap="round" />;
};

const Cabeza = ({ who, exp = 'normal', t, look, habla }) => {
  const p = PAL[who];
  const rub = exp === 'avergonzado' || exp === 'enamorado' ? 0.85 : 0.5;
  return <g>
    {who === 'S' && <path d="M-122 -20 Q-150 -150 0 -150 Q150 -150 122 -20 L140 210 Q100 236 76 200 L60 60 L-60 60 L-76 200 Q-100 236 -140 210Z" fill={p.pelo} />}
    <circle r="110" fill="url(#caraG)" />
    <ellipse cx="-66" cy="40" rx="22" ry="12" fill="#FF6FA0" opacity={rub} />
    <ellipse cx="66" cy="40" rx="22" ry="12" fill="#FF6FA0" opacity={rub} />
    {exp === 'avergonzado' && [-76, -64, -52, 52, 64, 76].map((x, i) => <path key={i} d={`M${x} 32 l-7 14`} stroke="#FF8FB4" strokeWidth="4" strokeLinecap="round" />)}
    <Ojos exp={exp === 'avergonzado' ? 'nervioso' : exp} look={look} t={t} who={who} />
    <Boca exp={exp} habla={habla} t={t} />
    {exp === 'nervioso' && <path transform={`translate(104 ${-44 + (t * 36) % 26})`} d="M0 -18 Q12 4 0 12 Q-12 4 0 -18Z" fill="#8FD8FF" />}
    {who === 'X' && <g>
      <path d="M-104 -46 Q-80 -20 -64 -48 Q-46 -16 -26 -50 Q-6 -18 14 -50 Q34 -18 54 -50 Q74 -20 92 -48 Q104 -36 106 -60 L-106 -60Z" fill={p.pelo} />
      <path d="M-108 -54 Q-104 -150 0 -154 Q104 -150 108 -54Z" fill={p.gorra} />
      <path d="M-60 -130 Q-30 -146 10 -144" fill="none" stroke="#4A4858" strokeWidth="10" strokeLinecap="round" />
      <path d="M-120 -56 Q0 -26 120 -56 Q124 -40 108 -34 Q0 -4 -108 -34 Q-124 -40 -120 -56Z" fill={p.visera} />
      <circle cx="0" cy="-100" r="26" fill={p.visera} /><text x="0" y="-86" textAnchor="middle" fontFamily={TIT} fontSize="40" fill={p.gorra}>?</text>
    </g>}
    {who === 'S' && <g>
      <path d="M-112 -24 Q-108 -134 0 -136 Q108 -134 112 -24 Q90 -70 52 -66 Q36 -40 14 -68 Q-14 -40 -36 -70 Q-78 -76 -112 -24Z" fill={p.pelo} />
      <path d="M-60 -108 Q-24 -126 20 -124" fill="none" stroke={p.peloL} strokeWidth="9" strokeLinecap="round" />
      <path transform="translate(78 -94) rotate(14)" d="M0 -24 L7 -8 L24 -7 L11 4 L15 21 L0 12 L-15 21 L-11 4 L-24 -7 L-7 -8Z" fill={p.broche} />
    </g>}
  </g>;
};

// ---------- Cuerpo entero: origen = entre los pies. Alto ~620 ----------
const BRAZOS = {
  abajo: [[-78, 0, -96, 160], [78, 0, 96, 160]],
  arriba: [[-78, 0, -190, -120], [78, 0, 190, -120]],
  celu: [[-78, 0, -40, 90], [78, 0, 40, 90]],
  senala: [[-78, 0, -96, 160], [78, 0, 210, -20]],
  cara: [[-78, 0, -100, -100], [78, 0, 100, -100]],
};
const Cuerpo = ({ who, exp, t, look, habla, brazos = 'abajo', paso = 0 }) => {
  const p = PAL[who];
  const resp = Math.sin(t * 2.2) * 4;
  const bz = BRAZOS[brazos];
  const sway = Math.sin(t * 1.3) * 3 + (brazos === 'arriba' ? Math.sin(t * 9) * 14 : 0);
  const pierna = (s) => { const a = paso ? Math.sin(t * 9 + (s > 0 ? Math.PI : 0)) * 22 : 0; return <g transform={`translate(${s * 34} -230) rotate(${a})`}>
    <rect x="-17" y="0" width="34" height="210" rx="16" fill={p.pant} />
    <path d={`M-26 200 Q-28 232 ${s * 8 + 30} 232 Q${s * 8 + 46} 214 18 196Z`} fill="#FFFFFF" /><path d={`M-24 222 L${s * 8 + 36} 222`} stroke="#D9DCE6" strokeWidth="6" /></g>; };
  return <g filter="url(#sticker)">
    {pierna(-1)}{pierna(1)}
    <g transform={`translate(0 ${-430 + resp * 0.3})`}>
      {bz.map(([x0, y0, x1, y1], i) => { const ys = y1 + (i ? sway : -sway); return <g key={i}>
        <path d={`M${x0} ${y0 + 20} Q${(x0 + x1) / 2 + (i ? 30 : -30)} ${(y0 + ys) / 2 + 30} ${x1} ${ys}`} fill="none" stroke={p.ropa} strokeWidth="40" strokeLinecap="round" />
        </g>; })}
      <path d="M-86 -10 Q-92 -26 -60 -30 L60 -30 Q92 -26 86 -10 L98 200 Q0 214 -98 200Z" fill={p.ropa} />
      {who === 'X' ? <g>
        <path d="M-60 -30 Q0 30 60 -30 Q46 14 0 22 Q-46 14 -60 -30Z" fill={p.ropaS} />
        <path d="M-20 10 L-26 80 M20 10 L26 80" stroke="#FFFFFF" strokeWidth="7" strokeLinecap="round" />
        <text x="0" y="160" textAnchor="middle" fontFamily={TIT} fontSize="96" fill={p.ropaS}>?</text>
        <rect x="-98" y="182" width="196" height="22" rx="10" fill={p.ropaS} />
      </g> : <g>
        <path d="M-40 -30 L-56 204 L56 204 L40 -30 Q0 40 -40 -30Z" fill={p.blusa} />
        <path d="M-40 -30 L-12 70 M40 -30 L12 70" stroke={p.ropaS} strokeWidth="7" />
      </g>}
      {brazos === 'celu' && <g transform="translate(0 92) rotate(-6)"><rect x="-38" y="-66" width="76" height="132" rx="14" fill="#22242E" /><rect x="-30" y="-56" width="60" height="112" rx="8" fill="#BFE6FF" /></g>}
    </g>
    <g transform={`translate(0 ${-590 + resp * -0.2})`}><Cabeza who={who} exp={exp} t={t} look={look} habla={habla} /></g>
    <g transform={`translate(0 ${-430 + resp * 0.3})`}>{bz.map(([, , x1, y1], i) => <circle key={i} cx={x1} cy={y1 + (i ? sway : -sway)} r="23" fill={MANO} />)}</g>
  </g>;
};

const Busto = (props) => <g filter="url(#sticker)"><g transform="translate(0 160)">
  <path d="M-150 20 Q-160 -10 -100 -14 L100 -14 Q160 -10 150 20 L176 340 L-176 340Z" fill={PAL[props.who].ropa} />
  {props.who === 'X' ? <g><path d="M-80 -14 Q0 60 80 -14 Q60 40 0 48 Q-60 40 -80 -14Z" fill={PAL.X.ropaS} /><path d="M-26 30 L-32 120 M26 30 L32 120" stroke="#FFF" strokeWidth="9" strokeLinecap="round" /><text x="0" y="250" textAnchor="middle" fontFamily={TIT} fontSize="130" fill={PAL.X.ropaS}>?</text></g>
    : <path d="M-54 -14 L-76 340 L76 340 L54 -14 Q0 80 -54 -14Z" fill="#FFF" />}
</g><Cabeza {...props} /></g>;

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
    <g transform="translate(1120 600) scale(0.82)"><Cabeza who="X" exp="nervioso" t={t} look={0.5} /></g>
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
  <Cam f={f} z1={1.05} cy={460}><g transform="translate(960 450) scale(2.3)"><Busto who="X" exp="avergonzado" t={t} look={0.3} habla /></g></Cam>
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
    <g transform="translate(760 930) scale(0.92)"><Cuerpo who="X" exp="sorprendido" t={t} look={0.8} brazos="cara" /></g>
    <g transform="translate(1160 930) scale(0.92)"><Cuerpo who="S" exp="feliz" t={t} look={-0.8} brazos="arriba" /></g>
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
