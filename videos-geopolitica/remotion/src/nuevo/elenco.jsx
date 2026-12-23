// elenco.jsx (23 dic 2026): elenco PROPIO de jxseng, dibujado desde cero con las reglas de trazo de la referencia de Blox:
// cabeza redonda enorme, piel de papel, pelo sin contorno con mechones en tono más oscuro, borde crema, sombra suave
// abajo a la izquierda, cejas gruesas en cuña, ojos ovalados juntos, nariz mínima, boca pequeña, cuerpo delgado, guantes.
// Ningún rasgo, peinado, prenda ni accesorio sale de los personajes de la referencia.
// Mismo esqueleto que videoN4 (pies en y=0, POSE con las mismas claves), para usarlo en los timelines.
import React from 'react';

export const PJE = {
  X: { nombre: 'XENO', w: 96, alto: 1, cara: 1, pelo: '#27477F', peloL: '#5E8BD0', peloS: '#152A52', ceja: '#1B3260', iris: '#D9932B', irisS: '#7A4A0E',
    ropa: '#EFB02E', ropaS: '#B87A12', manga: '#F6EBD6', mangaS: '#CDB894', pant: '#3C4152', pantS: '#262A38', zap: '#F4F1EA', suela: '#28C0B4', acc: '#28C0B4' },
  S: { nombre: 'SOFÍA', w: 82, alto: 0.95, cara: 1, fem: true, pelo: '#D9622B', peloL: '#FFA15E', peloS: '#97380F', ceja: '#7A2C0C', iris: '#3FAE6A', irisS: '#17603A',
    ropa: '#1F8F92', ropaS: '#12595F', manga: '#FFF3E2', mangaS: '#D8BFA2', raya: '#F0647A', pant: '#1F8F92', pantS: '#12595F', zap: '#FFD04A', suela: '#FFF6E0', acc: '#F0C030' },
  MT: { nombre: 'MATEO', w: 128, alto: 0.95, cara: 1.07, pelo: '#4A2C20', peloL: '#8A5A42', peloS: '#2B1710', ceja: '#3A2017', iris: '#8C5A34', irisS: '#4A2A12',
    ropa: '#6FC3EE', ropaS: '#3A86B8', manga: '#6FC3EE', mangaS: '#3A86B8', pant: '#C9A877', pantS: '#8F7146', zap: '#E4574C', suela: '#FFFFFF', acc: '#7E4FC0', accL: '#AE84E6', accS: '#512C88' },
  K: { nombre: 'BRUNO', w: 104, alto: 1.05, cara: 1, pelo: '#A3174C', peloL: '#F0558A', peloS: '#5E0A2B', ceja: '#4A0B24', iris: '#8FA3B5', irisS: '#46586A',
    ropa: '#33333F', ropaS: '#17171F', manga: '#33333F', mangaS: '#17171F', pant: '#5A6070', pantS: '#383D4A', zap: '#22222A', suela: '#8A8F9C', acc: '#D5DAE4' },
  MA: { nombre: 'MAMÁ', w: 92, alto: 1.04, cara: 0.98, fem: true, pelo: '#7A4A35', peloL: '#B98566', peloS: '#4B291B', ceja: '#5A3322', iris: '#7C8A3C', irisS: '#444E18',
    ropa: '#E58BA0', ropaS: '#B0566E', manga: '#E58BA0', mangaS: '#B0566E', pant: '#4F5F86', pantS: '#323E5E', zap: '#F3E3D0', suela: '#B0566E', acc: '#3E9C7A' },
};
const OL = '#46333D', OS = '#8A7480', SK = '#FCFAF9', SKS = '#D9CFD6';
const R = 122;
const TIT = "'Lilita One', 'Fredoka', sans-serif";

export const DefsElenco = () => <defs>
  {/* bisel: oscurece el borde de abajo a la izquierda y aclara el de arriba a la derecha, como en la referencia */}
  <filter id="bisel" x="-8%" y="-8%" width="116%" height="116%">
    <feOffset in="SourceAlpha" dx="13" dy="-12" result="o1" /><feGaussianBlur in="o1" stdDeviation="10" result="b1" />
    <feComposite in="SourceAlpha" in2="b1" operator="out" result="s1" /><feFlood floodColor="#140A1C" floodOpacity="0.62" /><feComposite in2="s1" operator="in" result="som" />
    <feOffset in="SourceAlpha" dx="-6" dy="6" result="o2" /><feGaussianBlur in="o2" stdDeviation="4" result="b2" />
    <feComposite in="SourceAlpha" in2="b2" operator="out" result="s2" /><feFlood floodColor="#FFF4EA" floodOpacity="0.5" /><feComposite in2="s2" operator="in" result="luz" />
    <feMerge><feMergeNode in="SourceGraphic" /><feMergeNode in="som" /><feMergeNode in="luz" /></feMerge></filter>
  <filter id="biselB" filterUnits="userSpaceOnUse" x="-360" y="-660" width="720" height="560">
    <feOffset in="SourceAlpha" dx="13" dy="-12" result="o1" /><feGaussianBlur in="o1" stdDeviation="10" result="b1" />
    <feComposite in="SourceAlpha" in2="b1" operator="out" result="s1" /><feFlood floodColor="#140A1C" floodOpacity="0.62" /><feComposite in2="s1" operator="in" result="som" />
    <feOffset in="SourceAlpha" dx="-6" dy="6" result="o2" /><feGaussianBlur in="o2" stdDeviation="4" result="b2" />
    <feComposite in="SourceAlpha" in2="b2" operator="out" result="s2" /><feFlood floodColor="#FFF4EA" floodOpacity="0.5" /><feComposite in2="s2" operator="in" result="luz" />
    <feMerge><feMergeNode in="SourceGraphic" /><feMergeNode in="som" /><feMergeNode in="luz" /></feMerge></filter>
  <filter id="blandoE" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="6" /></filter>
  <radialGradient id="caraE" cx="0.62" cy="0.36" r="0.72"><stop offset="0" stopColor="#FFFFFF" /><stop offset="0.72" stopColor={SK} /><stop offset="0.88" stopColor="#D8CFDB" /><stop offset="1" stopColor="#8E819B" /></radialGradient>
  <radialGradient id="manoE" cx="0.6" cy="0.35" r="0.8"><stop offset="0" stopColor="#FFFFFF" /><stop offset="0.7" stopColor={SK} /><stop offset="1" stopColor={SKS} /></radialGradient>
</defs>;

// ---------- Ojos, cejas y boca ----------
const Ojo = ({ x, s, who, exp, look, blink, esc = 1 }) => { const p = PJE[who];
  if (blink || exp === 'feliz') return <g transform={`translate(${x} 2)`}>
    <path d={exp === 'feliz' ? 'M-20 7 Q0 -19 20 7' : 'M-20 4 Q0 13 20 4'} fill="none" stroke={OL} strokeWidth="5.5" strokeLinecap="round" />
    {p.fem && <path d={`M${s * 19} 5 l${s * 11} ${exp === 'feliz' ? 4 : -5}`} stroke={OL} strokeWidth="4" strokeLinecap="round" />}</g>;
  const big = exp === 'sorprendido' || exp === 'asustado', rx = big ? 23 : 20.5, ry = big ? 31 : 27, ir = big ? 12.5 : 16.5;
  const lx = look * 5, ly = exp === 'pensando' ? -6 : 2;
  const cae = exp === 'picaro' ? 0.44 : who === 'K' && !big ? 0.3 : 0;   // párpado caído
  const id = `oj${who}${s}${exp}`;
  return <g transform={`translate(${x} 2) scale(${esc} 1)`}>
    <clipPath id={id}><ellipse rx={rx} ry={ry} /></clipPath>
    <ellipse rx={rx} ry={ry} fill="#FFFFFF" />
    <g clipPath={`url(#${id})`}>
      <ellipse cy={-ry} rx={rx * 1.2} ry={ry * 0.5} fill="#CFC6D6" opacity="0.75" />
      {exp === 'enamorado' ? <path transform={`translate(${lx} 5) scale(1.12)`} d="M0 14 C-20 -2 -14 -18 0 -9 C14 -18 20 -2 0 14Z" fill="#F0487C" stroke="#A3174C" strokeWidth="2.4" />
        : <g><circle cx={lx} cy={ly} r={ir} fill={p.irisS} /><circle cx={lx} cy={ly + 1} r={ir - 2.8} fill={p.iris} />
          <path d={`M${lx - ir + 5} ${ly + 5} Q${lx} ${ly + ir + 4} ${lx + ir - 5} ${ly + 5}Z`} fill="#FFFFFF" opacity="0.28" />
          <circle cx={lx} cy={ly} r={ir * 0.52} fill="#1B1220" />
          <circle cx={lx - 6} cy={ly - 7} r={big ? 4.4 : 6} fill="#FFFFFF" /><circle cx={lx + 6} cy={ly + 7} r="2.6" fill="#FFFFFF" /></g>}
      {cae > 0 && <><rect x={-rx - 2} y={-ry - 2} width={rx * 2 + 4} height={ry * 2 * cae + 2} fill="#EDE6EA" /><path d={`M${-rx} ${-ry + ry * 2 * cae} L${rx} ${-ry + ry * 2 * cae}`} stroke={OL} strokeWidth="5" /></>}
    </g>
    <ellipse rx={rx} ry={ry} fill="none" stroke={OL} strokeWidth="2.8" />
    <path d={`M${-rx - 4} ${-ry * 0.28} Q${-rx * 0.75} ${-ry - 7} 0 ${-ry - 6} Q${rx * 0.75} ${-ry - 7} ${rx + 4} ${-ry * 0.28}`} fill="none" stroke={OL} strokeWidth={p.fem ? 6 : 4.8} strokeLinecap="round" />
    {p.fem && <path d={`M${s * (rx + 2)} ${-ry * 0.34} l${s * 11} -5 M${s * (rx - 3)} ${-ry * 0.72} l${s * 9} -9`} stroke={OL} strokeWidth="3.8" strokeLinecap="round" />}
  </g>; };
// [subida, giro hacia dentro]
const CEJ = { normal: [0, 0], sonrisa: [-3, -4], feliz: [-8, -6], enamorado: [-9, -10], sorprendido: [-16, -4], asustado: [-12, -20], nervioso: [-4, -18], avergonzado: [-3, -18], triste: [-2, -22], enojado: [8, 20], decidido: [4, 13], picaro: [-2, 9], pensando: [-3, 4] };
const Ceja = ({ s, x = 41, who, exp }) => { const p = PJE[who], [dy, g] = CEJ[exp] || CEJ.normal; const gr = who === 'MT' ? 1.35 : who === 'K' ? 1.2 : p.fem ? 0.72 : 1;
  const alza = exp === 'picaro' || exp === 'pensando' ? (s > 0 ? -10 : 0) : 0;
  return <g transform={`translate(${s * x} ${-45 + dy + alza}) scale(${s} 1) rotate(${-g})`}>
    {who === 'K' ? <path d={`M-22 ${-5 * gr} L4 ${-9 * gr} L25 -1 L4 ${2 * gr} L-22 ${7 * gr}Z`} fill={p.ceja} />
      : <path d={`M-20 ${-6 * gr} Q4 ${-13 * gr} 25 1 Q4 ${-1 * gr} -20 ${6 * gr} Q-23 0 -20 ${-6 * gr}Z`} fill={p.ceja} />}
    {who === 'X' && s > 0 && <path d="M7 -14 L13 6" stroke={SK} strokeWidth="4.5" />}
  </g>; };
const Boca = ({ who, exp, habla, t }) => { const a = habla ? Math.max(0, Math.sin(t * 21) * Math.sin(t * 6.7)) : 0; const L = { fill: 'none', stroke: OL, strokeWidth: 4.2, strokeLinecap: 'round', strokeLinejoin: 'round' };
  if (['sorprendido', 'asustado'].includes(exp) && !habla) return <g><ellipse cy="60" rx="14" ry="18" fill="#6A1B2C" stroke={OL} strokeWidth="3.6" /><ellipse cy="70" rx="8" ry="6" fill="#F0808E" /></g>;
  if (exp === 'feliz' || a > 0.25 || ((exp === 'sorprendido' || exp === 'asustado') && habla)) { const k = exp === 'feliz' && !habla ? 1.05 : 0.55 + a * 0.6, w = exp === 'feliz' ? 27 : 21;
    return <g transform={`translate(0 48) scale(1 ${k})`}><path d={`M${-w} 0 Q0 5 ${w} 0 Q${w * 0.75} 27 0 28 Q${-w * 0.75} 27 ${-w} 0Z`} fill="#6A1B2C" stroke={OL} strokeWidth="3.8" strokeLinejoin="round" />
      <path d={`M${-w * 0.84} 3 Q0 7 ${w * 0.84} 3 L${w * 0.72} 10 Q0 13 ${-w * 0.72} 10Z`} fill="#FFFFFF" />
      {who === 'MT' && <path d="M0 5 L0 12" stroke={OL} strokeWidth="4" />}{who === 'K' && <path d={`M${w * 0.42} 9 L${w * 0.54} 17 L${w * 0.68} 9Z`} fill="#FFFFFF" />}
      <ellipse cy="23" rx={w * 0.46} ry="4.6" fill="#F0808E" /></g>; }
  switch (exp) {
    case 'enojado': return <path d="M-17 63 Q0 50 17 63" {...L} />;
    case 'triste': return <path d="M-13 63 Q0 54 13 63" {...L} />;
    case 'nervioso': case 'avergonzado': return <path d="M-17 58 L-10 52 L-4 62 L3 52 L9 62 L16 55" {...L} />;
    case 'picaro': return <g><path d="M-15 55 Q6 68 22 47" {...L} /><path d="M19 43 q6 2 6 8" {...L} strokeWidth="3" />{who === 'K' && <path d="M6 59 L11 67 L15 56Z" fill="#FFFFFF" stroke={OL} strokeWidth="2.4" strokeLinejoin="round" />}</g>;
    case 'pensando': return <path d="M-8 59 L12 54" {...L} />;
    case 'decidido': return <path d="M-14 57 Q2 60 15 55" {...L} />;
    default: return <g><path d="M-15 53 Q0 66 15 53" {...L} />{who === 'MT' && <path d="M-5 60 h10 v6 h-10Z M0 60 v6" fill="#FFFFFF" stroke={OL} strokeWidth="2" />}</g>;
  } };

// ---------- Pelo (detrás y delante) por personaje ----------
const Mech = ({ d, c, w = 5, o = 0.9 }) => <path d={d} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" opacity={o} />;
const rizos = (l) => l.map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r} />);
const Espi = ({ x, y, r, c, w = 4.5 }) => <path d={`M${x - r} ${y + r * 0.3} A${r} ${r} 0 1 1 ${x + r * 0.5} ${y + r * 0.8} A${r * 0.6} ${r * 0.6} 0 0 1 ${x - r * 0.3} ${y + r * 0.1}`} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" />;
const Borde = ({ d, w = 4 }) => <path d={d} fill="none" stroke={OL} strokeWidth={w} strokeLinejoin="round" strokeLinecap="round" />;
const Puntos = ({ l, c }) => <g fill={c}>{l.map(([x, y], i) => <circle key={i} cx={x} cy={y} r="5.5" />)}</g>;
const PeloAtras = ({ who }) => { const p = PJE[who];
  if (who === 'X') return <g filter="url(#bisel)"><path d="M-112 -96 C-152 -92 -166 -70 -176 -46 C-164 -52 -156 -50 -152 -44 C-164 -26 -166 -8 -164 10 C-156 0 -148 0 -142 6 C-146 20 -144 32 -138 44 C-124 34 -114 22 -108 6 L108 6 C114 22 124 34 138 44 C144 32 146 20 142 6 C148 0 156 0 164 10 C166 -8 164 -26 152 -44 C156 -50 164 -52 176 -46 C166 -70 152 -92 112 -96Z" fill={p.pelo} /></g>;
  if (who === 'S') return <g><g filter="url(#bisel)" fill={p.pelo}>{rizos([[-112, -70, 46], [-142, -26, 44], [-154, 24, 42], [-146, 72, 42], [-118, 108, 38], [112, -70, 46], [142, -26, 44], [154, 24, 42], [146, 72, 42], [118, 108, 38], [-74, 112, 34], [74, 112, 34], [-60, -112, 50], [0, -126, 52], [60, -112, 50]])}<rect x="-120" y="-90" width="240" height="200" /></g>
    {[[-152, 20, 19], [-142, 70, 18], [152, 20, 19], [142, 70, 18], [-138, -30, 18], [138, -30, 18]].map(([x, y, r], i) => <Espi key={i} x={x} y={y} r={r} c={p.peloS} />)}</g>;
  if (who === 'MT') return <g filter="url(#bisel)" fill={p.pelo}>{rizos([[-122, -22, 28], [-132, 14, 26], [-124, 44, 22], [122, -22, 28], [132, 14, 26], [124, 44, 22]])}</g>;
  if (who === 'MA') return <g><g filter="url(#bisel)"><path d="M-104 -92 C-160 -66 -158 -10 -146 22 C-168 52 -166 86 -146 104 C-158 126 -150 150 -122 156 C-104 172 -76 160 -72 140 L72 140 C76 160 104 172 122 156 C150 150 158 126 146 104 C166 86 168 52 146 22 C158 -10 160 -66 104 -92Z" fill={p.pelo} /></g>
    <Mech d="M-132 -20 C-144 30 -148 60 -130 92 C-140 120 -132 136 -116 142" c={p.peloS} /><Mech d="M132 -20 C144 30 148 60 130 92 C140 120 132 136 116 142" c={p.peloS} /><Mech d="M-112 40 C-122 76 -108 96 -110 128 M112 40 C122 76 108 96 110 128" c={p.peloL} o={0.55} w={6} /></g>;
  return null; };
const PeloFrente = ({ who }) => { const p = PJE[who];
  if (who === 'X') return <g>
    <g filter="url(#bisel)"><path d="M-124 26 C-150 0 -166 -52 -142 -94 C-142 -138 -92 -178 -42 -168 C-20 -194 40 -192 66 -168 C114 -166 152 -122 144 -78 C162 -44 150 4 124 26 C122 2 118 -10 110 -24 C94 -18 80 -32 74 -48 C54 -42 28 -62 16 -88 C8 -96 0 -100 -14 -106 C-18 -80 -36 -56 -58 -48 C-66 -30 -86 -16 -106 -22 C-116 -8 -122 6 -124 26Z" fill={p.pelo} />
      <path d="M-14 -106 C-4 -140 20 -164 60 -166 C38 -146 26 -116 30 -88 C40 -72 56 -58 74 -48 C54 -42 28 -62 16 -88 C8 -96 0 -100 -14 -106Z" fill={p.acc} /></g>
    <Mech d="M-20 -118 C-34 -88 -62 -72 -92 -64 M-30 -142 C-58 -118 -92 -108 -120 -76 M-126 -58 C-134 -36 -130 -16 -124 -4" c={p.peloS} /><Mech d="M46 -112 C58 -88 84 -76 108 -66 M70 -146 C92 -124 112 -108 126 -84 M130 -56 C136 -36 132 -18 126 -6" c={p.peloS} />
    <Mech d="M-104 -124 C-84 -146 -62 -154 -40 -152" c="#FFFFFF" w={9} o={0.32} /><Mech d="M22 -128 C28 -142 36 -150 44 -154" c="#FFFFFF" w={6} o={0.55} />
    <Borde d="M-124 26 C-122 6 -116 -8 -106 -22 C-86 -16 -66 -30 -58 -48 C-36 -56 -18 -80 -14 -106 C0 -100 8 -96 16 -88 C28 -62 54 -42 74 -48 C80 -32 94 -18 110 -24 C118 -10 122 2 124 26" /></g>;
  if (who === 'S') return <g>
    <g filter="url(#bisel)"><path d="M-122 22 C-142 -30 -138 -120 -70 -150 C-20 -176 60 -170 100 -132 C140 -98 140 -30 122 22 C116 -6 108 -26 96 -40 C86 -30 66 -34 56 -50 C44 -36 18 -40 8 -58 C-8 -40 -34 -42 -44 -58 C-54 -40 -78 -32 -94 -40 C-108 -24 -116 -4 -122 22Z" fill={p.pelo} /></g>
    {[[-70, -66, 17], [-20, -72, 18], [32, -70, 17], [76, -62, 15]].map(([x, y, r], i) => <Espi key={i} x={x} y={y} r={r} c={p.peloS} />)}
    <Borde d="M-122 22 C-116 -4 -108 -24 -94 -40 C-78 -32 -54 -40 -44 -58 C-34 -42 -8 -40 8 -58 C18 -40 44 -36 56 -50 C66 -34 86 -30 96 -40 C108 -26 116 -6 122 22" />
    <g filter="url(#bisel)"><path d="M-140 -46 C-120 -120 -60 -146 0 -146 C60 -146 120 -120 140 -46 L128 -78 C132 -70 122 -84 116 -88 C90 -108 50 -114 0 -114 C-50 -114 -90 -108 -116 -84 C-126 -74 -134 -60 -140 -46Z" fill={p.ropa} />
      <path d="M46 -140 C30 -190 58 -214 80 -196 C92 -184 84 -158 66 -138Z M66 -138 C92 -174 128 -178 134 -154 C136 -136 104 -124 70 -126Z" fill={p.ropa} /><circle cx="64" cy="-134" r="15" fill={p.ropaS} /></g>
    <Puntos c={p.manga} l={[[-104, -84], [-70, -114], [-28, -129], [16, -130], [104, -88], [64, -180], [110, -154]]} />
    <Mech d="M-92 -112 C-70 -134 -40 -140 -10 -140" c="#FFFFFF" w={6} o={0.35} /></g>;
  if (who === 'MT') return <g>
    <g filter="url(#bisel)" fill={p.pelo}>{rizos([[-100, -48, 24], [-64, -58, 25], [-24, -56, 24], [16, -60, 25], [56, -56, 24], [96, -48, 24]])}</g>
    {[[-64, -54, 12], [-22, -52, 12], [18, -56, 12], [58, -52, 12]].map(([x, y, r], i) => <Espi key={i} x={x} y={y} r={r} c={p.peloS} w={4} />)}
    <g filter="url(#bisel)"><path d="M-134 -70 C-138 -150 -84 -206 0 -208 C84 -206 138 -150 134 -70Z" fill={p.acc} /></g>
    <Mech d="M-84 -92 C-86 -136 -66 -170 -38 -192 M-30 -96 C-32 -140 -22 -178 -8 -202 M30 -96 C32 -140 24 -178 10 -202 M84 -92 C86 -136 66 -170 40 -192" c={p.accS} w={5} o={0.75} />
    <g filter="url(#bisel)"><path d="M-144 -98 Q0 -134 144 -98 Q152 -72 142 -52 Q0 -90 -142 -52 Q-152 -72 -144 -98Z" fill={p.accL} /></g>
    {Array.from({ length: 13 }).map((_, i) => { const x = -126 + i * 21, y = -90 - 20 * (1 - (x / 140) ** 2); return <path key={i} d={`M${x} ${y - 6} l${-x * 0.02} 26`} stroke={p.accS} strokeWidth="4" opacity="0.6" strokeLinecap="round" />; })}
    <g transform="translate(74 -92) rotate(12)"><rect x="-24" y="-17" width="48" height="34" rx="5" fill="#FFE07A" stroke={OL} strokeWidth="3" /><path d="M-10 9 L0 -11 L10 9Z" fill="#F08A3C" stroke={OL} strokeWidth="2.4" strokeLinejoin="round" /></g>
    <Borde d="M-142 -52 Q0 -90 142 -52" w={3.4} /></g>;
  if (who === 'K') return <g>
    <path d="M-122 12 C-132 -70 -92 -124 0 -126 C92 -124 132 -70 122 12 C114 -18 108 -40 98 -62 C60 -88 -60 -88 -98 -62 C-108 -40 -114 -18 -122 12Z" fill="#8F7484" /><Borde w={3.6} d="M-122 12 C-114 -18 -108 -40 -98 -62 C-60 -88 60 -88 98 -62 C108 -40 114 -18 122 12" />
    <Mech d="M-112 -44 L-90 -78 M-118 -20 L-104 -46 M112 -44 L90 -78 M118 -20 L104 -46" c="#6E5264" w={4} o={0.8} />
    <g filter="url(#bisel)"><path d="M-60 -70 C-76 -108 -78 -132 -98 -160 C-78 -158 -66 -164 -62 -196 C-46 -178 -34 -190 -26 -236 C-6 -204 10 -210 30 -244 C32 -208 46 -198 76 -210 C66 -180 74 -166 96 -160 C78 -138 74 -108 60 -70 C44 -60 34 -52 24 -34 C16 -52 6 -58 -4 -36 C-14 -56 -26 -58 -34 -44 C-42 -60 -50 -66 -60 -70Z" fill={p.pelo} />
      <path d="M-26 -236 C-6 -204 10 -210 30 -244 C32 -224 34 -212 42 -204 C22 -186 -14 -186 -36 -200 C-32 -210 -28 -222 -26 -236Z M-98 -160 C-78 -158 -66 -164 -62 -196 C-54 -186 -48 -184 -42 -188 C-48 -164 -62 -148 -84 -140Z M76 -210 C66 -180 74 -166 96 -160 C88 -150 84 -144 80 -134 C62 -150 54 -172 52 -200Z" fill={p.peloL} /></g>
    <Mech d="M-44 -92 C-52 -124 -50 -146 -40 -166 M-12 -84 C-18 -126 -12 -152 -4 -176 M22 -84 C28 -124 26 -150 24 -172 M46 -96 C56 -122 56 -140 54 -156" c={p.peloS} />
    <Borde d="M-60 -70 C-50 -66 -42 -60 -34 -44 C-26 -58 -14 -56 -4 -36 C6 -58 16 -52 24 -34 C34 -52 44 -60 60 -70" /></g>;
  return <g>
    <g filter="url(#bisel)"><path d="M-126 40 C-146 -10 -150 -104 -84 -142 C-30 -178 66 -176 108 -134 C146 -98 144 -10 126 40 C122 6 114 -26 94 -46 C66 -56 48 -78 42 -108 C10 -72 -40 -50 -92 -42 C-110 -22 -120 6 -126 40Z" fill={p.pelo} />
      <path d="M42 -108 C46 -132 54 -148 66 -158 C88 -140 110 -104 116 -20 C110 -32 104 -40 94 -46 C66 -56 48 -78 42 -108Z" fill="#D9CFCB" /></g>
    <Mech d="M22 -112 C-14 -80 -62 -68 -104 -52 M14 -136 C-30 -108 -84 -98 -118 -66 M-4 -156 C-46 -142 -84 -126 -112 -96" c={p.peloS} /><Mech d="M66 -120 C76 -96 90 -80 104 -66" c="#A89A98" w={4} />
    <Mech d="M-92 -122 C-66 -148 -34 -156 0 -158" c="#FFFFFF" w={9} o={0.3} />
    <Borde d="M-126 40 C-120 6 -110 -22 -92 -42 C-40 -50 10 -72 42 -108 C48 -78 66 -56 94 -46 C114 -26 122 6 126 40" /></g>; };

const SUBE = { X: 0, S: -13, MT: -20, K: -22, MA: -4 };   // sube el flequillo para que se vean las cejas
const Rubor = ({ x, exp }) => { const f = ['avergonzado', 'enamorado'].includes(exp), k = f ? 1 : exp === 'nervioso' ? 0.8 : 0.6;
  return <g><ellipse cx={x} cy="34" rx={f ? 27 : 21} ry={f ? 14 : 11} fill="#F98C98" opacity={k * 0.75} filter="url(#blandoE)" />{f && [-10, 0, 10].map((d) => <path key={d} d={`M${x + d + 4} 27 l-7 14`} stroke="#E0506C" strokeWidth="3.4" strokeLinecap="round" />)}</g>; };
const Gota = ({ t, x = 104 }) => <path transform={`translate(${x} ${-24 + (t * 30) % 26})`} d="M0 -17 Q12 4 0 12 Q-12 4 0 -17Z" fill="#9AD8FA" stroke="#4A8DB8" strokeWidth="2.6" />;
// Señas propias de cada cara: pecas (Sofía), curita (Bruno), lunar (mamá)
const Senas = ({ who }) => who === 'S' ? <g fill="#DE8A5E">{[[-72, 20], [-60, 27], [-78, 31], [72, 20], [60, 27], [78, 31], [-8, 33], [9, 34]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="3.1" />)}</g>
  : who === 'K' ? <g transform="translate(66 46) rotate(-24)"><rect x="-25" y="-9.5" width="50" height="19" rx="9" fill="#F2C9A4" stroke={OL} strokeWidth="2.8" /><rect x="-9" y="-9.5" width="18" height="19" fill="#E0A97C" /><path d="M-4 -3 v0.1 M4 -3 v0.1 M-4 3 v0.1 M4 3 v0.1" stroke={OL} strokeWidth="3" strokeLinecap="round" /></g>
  : who === 'MA' ? <circle cx="34" cy="50" r="3.8" fill="#6A3B2C" /> : null;
const Oreja = ({ s, who }) => { const p = PJE[who]; return <g transform={`translate(${s * 122} 12)`}><ellipse rx="17" ry="24" fill="#E6DEE4" stroke={OS} strokeWidth="3" /><path d={`M${s * 6} -10 Q${-s * 8} 0 ${s * 3} 11`} fill="none" stroke={OS} strokeWidth="3" strokeLinecap="round" />
  {who === 'MA' && <circle cy="38" r="13" fill="none" stroke="#E8B53A" strokeWidth="5.5" />}{who === 'S' && <path transform="translate(0 36)" d="M5 -12 A13 13 0 1 0 5 12 A9 11 0 1 1 5 -12Z" fill={p.acc} stroke={OL} strokeWidth="2.2" />}{who === 'K' && s < 0 && <circle cy="22" r="6.5" fill={p.acc} stroke={OL} strokeWidth="2.4" />}</g>; };

export const CabezaE = ({ who, exp = 'normal', t = 0, look = 0, habla, capa }) => { const p = PJE[who];
  const blink = (t + who.charCodeAt(0) * 0.37) % 3.7 > 3.58; const lk = exp === 'avergonzado' ? -0.9 : look;
  if (capa === 'atras') return <PeloAtras who={who} />;
  const mx = lk * 5;
  return <g>
    {[-1, 1].map((s) => <Oreja key={s} s={s} who={who} />)}
    <ellipse rx={R * p.cara} ry={R} fill="url(#caraE)" stroke={OS} strokeWidth="2.6" />
    <g transform={`translate(${mx} 11)`}>
      <Rubor x={-72} exp={exp} /><Rubor x={72} exp={exp} /><Senas who={who} />
      <Ojo x={-41} s={-1} who={who} exp={exp} look={lk} blink={blink} /><Ojo x={41} s={1} who={who} exp={exp} look={lk} blink={blink} />
      <path d={who === 'MT' ? 'M-10 28 Q0 38 10 28' : who === 'K' ? 'M-3 16 L6 29 L-5 31' : 'M-7 28 Q-1 35 7 29'} fill="none" stroke="#C99C8E" strokeWidth="4" strokeLinecap="round" strokeLinejoin="round" />
      <Boca who={who} exp={exp} habla={habla} t={t} />
    </g>
    <g transform={`translate(0 ${SUBE[who]})`}><PeloFrente who={who} /></g>
    <g transform={`translate(${mx} 11)`}><Ceja s={-1} who={who} exp={exp} /><Ceja s={1} who={who} exp={exp} /></g>
    {(exp === 'nervioso' || exp === 'asustado') && <Gota t={t} />}
  </g>; };

// ---------- Cabeza de lado (mira a la derecha) ----------
const PerfilPelo = ({ who }) => { const p = PJE[who];
  if (who === 'X') return <g><g filter="url(#bisel)"><path d="M118 -40 C130 -100 96 -170 30 -174 C-20 -196 -100 -172 -124 -118 C-150 -108 -166 -88 -172 -62 C-162 -66 -154 -62 -150 -56 C-160 -34 -164 -14 -160 6 C-152 0 -144 2 -140 8 C-144 26 -140 42 -130 56 C-120 48 -108 48 -96 56 C-84 40 -70 30 -44 30 C-40 6 -38 -8 -26 -18 C-10 -12 10 -26 18 -44 C34 -28 54 -30 64 -46 C82 -30 104 -30 118 -40Z" fill={p.pelo} /><path d="M118 -40 C126 -84 112 -122 84 -148 C74 -112 72 -74 64 -46 C82 -30 104 -30 118 -40Z" fill={p.acc} /></g>
    <Mech d="M20 -152 C-10 -120 -10 -80 10 -56 M-30 -156 C-70 -120 -74 -60 -50 -20 M-100 -118 C-126 -80 -124 -30 -108 14 M60 -150 C46 -116 46 -84 56 -62" c={p.peloS} /><Mech d="M-70 -150 C-46 -166 -14 -168 10 -160" c="#FFFFFF" w={9} o={0.3} /><Borde d="M-96 56 C-84 40 -70 30 -44 30 C-40 6 -38 -8 -26 -18 C-10 -12 10 -26 18 -44 C34 -28 54 -30 64 -46 C82 -30 104 -30 118 -40" /></g>;
  if (who === 'S') return <g><g filter="url(#bisel)" fill={p.pelo}>{rizos([[-60, -110, 52], [0, -122, 50], [56, -104, 44], [-108, -66, 48], [-134, -14, 46], [-136, 40, 44], [-112, 86, 42], [-68, 104, 38], [-30, 88, 30], [-70, 20, 60], [-20, -70, 50], [94, -70, 28], [44, -68, 28], [-52, -34, 44]])}</g>
    {[[-120, -10, 20], [-116, 44, 20], [-70, 60, 18], [-70, 0, 20], [36, -58, 14], [84, -58, 13], [-22, -44, 17]].map(([x, y, r], i) => <Espi key={i} x={x} y={y} r={r} c={p.peloS} />)}
    <g filter="url(#bisel)"><path d="M100 -116 C60 -168 -50 -178 -104 -136 C-130 -112 -146 -80 -150 -46 C-120 -96 -80 -128 -30 -132 C20 -134 66 -122 94 -96 C104 -96 106 -108 100 -116Z" fill={p.ropa} /><path d="M-22 -160 C-46 -204 -18 -226 4 -210 C16 -198 10 -176 -4 -156Z M-4 -156 C22 -192 56 -194 62 -170 C62 -154 34 -144 0 -146Z" fill={p.ropa} /></g>
    <Puntos c={p.manga} l={[[-116, -98], [-78, -134], [-34, -148], [26, -146], [-6, -190], [38, -170]]} /></g>;
  if (who === 'MT') return <g><g filter="url(#bisel)" fill={p.pelo}>{rizos([[-104, -20, 30], [-116, 18, 28], [-100, 50, 24], [-62, -30, 28], [-20, -44, 25], [20, -54, 24], [60, -56, 24], [98, -48, 22]])}</g>{[[-100, 16, 14], [-60, -22, 13], [-18, -38, 12], [60, -50, 12]].map(([x, y, r], i) => <Espi key={i} x={x} y={y} r={r} c={p.peloS} w={4} />)}
    <g filter="url(#bisel)"><path d="M-138 -50 C-160 -140 -98 -206 -14 -208 C76 -208 128 -152 128 -76Z" fill={p.acc} /></g><Mech d="M-90 -86 C-98 -130 -82 -166 -54 -190 M-28 -96 C-36 -140 -32 -176 -20 -202 M40 -100 C38 -140 28 -172 6 -200" c={p.accS} w={5} o={0.75} />
    <g filter="url(#bisel)"><path d="M-150 -78 Q-10 -126 134 -104 Q142 -82 132 -58 Q-10 -80 -140 -30 Q-156 -52 -150 -78Z" fill={p.accL} /></g>{Array.from({ length: 12 }).map((_, i) => { const x = -130 + i * 22, y = -66 - 34 * Math.sin((i + 1) / 13 * 2.2); return <path key={i} d={`M${x} ${y} l3 25`} stroke={p.accS} strokeWidth="4" opacity="0.6" strokeLinecap="round" />; })}</g>;
  if (who === 'K') return <g><path d="M96 -72 C60 -122 -50 -136 -98 -82 C-126 -48 -128 10 -112 50 C-90 48 -66 34 -54 6 C-48 -12 -38 -22 -20 -26 C6 -34 60 -50 96 -72Z" fill="#8F7484" /><Borde w={3.6} d="M-112 50 C-90 48 -66 34 -54 6 C-48 -12 -38 -22 -20 -26 C6 -34 60 -50 96 -72" /><Mech d="M-92 -40 L-70 -16 M-98 -6 L-80 14 M-58 -60 L-40 -38 M-14 -72 L0 -50" c="#6E5264" w={4} o={0.8} />
    <g filter="url(#bisel)"><path d="M112 -40 C100 -58 88 -66 72 -72 C10 -96 -64 -92 -112 -36 C-124 -58 -140 -62 -164 -58 C-150 -78 -148 -96 -162 -118 C-138 -114 -126 -126 -126 -156 C-108 -142 -92 -152 -86 -190 C-66 -164 -48 -172 -34 -212 C-18 -180 6 -184 28 -218 C32 -186 50 -176 84 -190 C76 -164 88 -148 122 -150 C108 -126 128 -96 112 -44Z" fill={p.pelo} />
      <path d="M-162 -118 C-138 -114 -126 -126 -126 -156 C-118 -150 -112 -148 -106 -150 C-112 -126 -130 -108 -152 -100Z M-86 -190 C-66 -164 -48 -172 -34 -212 C-30 -200 -24 -192 -16 -188 C-36 -160 -70 -152 -98 -162Z M28 -218 C32 -186 50 -176 84 -190 C80 -178 82 -168 86 -162 C56 -148 28 -156 10 -196Z" fill={p.peloL} /></g><Mech d="M-104 -70 C-110 -92 -110 -110 -104 -126 M-60 -104 C-66 -124 -64 -138 -58 -152 M-4 -112 C-8 -134 -4 -152 4 -166 M50 -108 C54 -128 54 -140 52 -154" c={p.peloS} /></g>;
  return <g><g filter="url(#bisel)"><path d="M112 -44 C126 -100 92 -170 16 -170 C-70 -176 -138 -120 -138 -40 C-156 -6 -156 30 -140 54 C-160 82 -152 112 -132 124 C-134 152 -96 170 -68 152 C-44 154 -26 136 -30 112 C-14 86 -22 56 -34 36 C-30 0 -18 -18 8 -34 C36 -44 58 -66 66 -96 C74 -70 92 -52 112 -44Z" fill={p.pelo} /><path d="M66 -96 C64 -124 72 -140 82 -148 C108 -124 118 -86 112 -44 C92 -52 74 -70 66 -96Z" fill="#D9CFCB" /></g>
    <Mech d="M44 -120 C20 -80 -30 -60 -52 -10 C-66 30 -44 60 -54 110 M16 -144 C-40 -116 -90 -70 -92 0 C-108 40 -90 70 -98 126" c={p.peloS} /><Mech d="M-86 -130 C-56 -152 -26 -156 4 -154" c="#FFFFFF" w={9} o={0.3} /><Borde d="M-30 112 C-14 86 -22 56 -34 36 C-30 0 -18 -18 8 -34 C36 -44 58 -66 66 -96 C74 -70 92 -52 112 -44" /></g>; };
export const CabezaLado = ({ who, exp = 'normal', t = 0, habla }) => { const blink = (t + 1) % 3.7 > 3.58; const orejaV = who !== 'S' && who !== 'MA';
  return <g>
    <path d="M0 -122 C64 -122 108 -86 116 -34 C118 -14 120 0 124 12 C132 20 132 30 118 32 C112 84 66 122 0 122 A122 122 0 0 1 0 -122Z" fill="url(#caraE)" stroke={OS} strokeWidth="2.6" />
    <g transform="translate(0 11)"><Rubor x={40} exp={exp} />{who === 'S' && <g fill="#DE8A5E">{[[34, 20], [46, 28], [30, 32]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="3.1" />)}</g>}{who === 'K' && <g transform="translate(-34 -6)"><Senas who="K" /></g>}{who === 'MA' && <circle cx="58" cy="54" r="3.8" fill="#6A3B2C" />}
    <Ojo x={74} s={1} who={who} exp={exp} look={0.8} blink={blink} esc={0.74} />
    <g transform="translate(84 4) scale(0.72 1)"><Boca who={who} exp={exp} habla={habla} t={t} /></g></g>
    <g transform={`translate(0 ${SUBE[who] * 0.8 + (who === 'X' ? -8 : 0)})`}><PerfilPelo who={who} /></g>
    {orejaV && <g transform="translate(-28 20)"><ellipse rx="19" ry="25" fill="#F2ECEF" stroke={OS} strokeWidth="3" /><path d="M7 -10 Q-9 0 3 12" fill="none" stroke={OS} strokeWidth="3" strokeLinecap="round" />{who === 'K' && <circle cy="24" r="6.5" fill="#D5DAE4" stroke={OL} strokeWidth="2.4" />}</g>}
    {who === 'MA' && <circle cx="-22" cy="58" r="13" fill="none" stroke="#E8B53A" strokeWidth="5.5" />}
    <g transform="translate(36 13)"><Ceja s={1} x={36} who={who} exp={exp} /></g>
  </g>; };

// ---------- Cuerpo ----------
export const POSE_E = {
  abajo: [[-128, -314, -124, -226], [128, -314, 124, -226]],
  cadera: [[-182, -322, -112, -262], [128, -314, 124, -226]],
  saluda: [[-128, -314, -124, -226], [172, -420, 194, -528]],
  arriba: [[-176, -440, -192, -556], [176, -440, 192, -556]],
  cara: [[-160, -400, -100, -486], [160, -400, 100, -486]],
  celu: [[-138, -322, -44, -320], [138, -322, 44, -320]],
  senala: [[-128, -314, -124, -226], [190, -396, 268, -420]],
};
const Guante = ({ x, y, ang, tipo, s, sc = 1 }) => <g transform={`translate(${x} ${y}) rotate(${ang - 90}) scale(${sc * s} ${sc})`}>
  {tipo === 'abierta' ? <g stroke={OS} strokeWidth="2.8" strokeLinejoin="round" fill="url(#manoE)">
      {[[-27, 8, -48], [-13, 27, -16], [3, 30, 4], [18, 24, 24]].map(([dx, dy, r], i) => <g key={i} transform={`translate(${dx} ${dy}) rotate(${-r})`}><rect x="-7.5" y="-8" width="15" height="36" rx="7.5" /></g>)}<circle cx="-2" cy="12" r="22" /></g>
    : <g stroke={OS} strokeWidth="2.8" strokeLinejoin="round" fill="url(#manoE)">{tipo === 'dedo' && <rect x="-19" y="14" width="15" height="48" rx="7.5" />}
      <path d="M-22 0 Q-28 34 -8 42 Q18 46 24 26 Q28 4 20 -6 L-18 -6Z" /><path d="M-20 4 Q-34 8 -28 24 Q-20 32 -12 20" /><path d="M-3 24 L-2 38 M8 23 L10 36" fill="none" strokeLinecap="round" /></g>}
</g>;
const BrazoE = ({ s, sh, el, ha, who, tipo }) => { const p = PJE[who], g = p.fem ? 40 : who === 'MT' ? 54 : 47;
  const d = `M${sh[0]} ${sh[1]} L${el[0]} ${el[1]} L${ha[0]} ${ha[1]}`; const en = (a, b, k) => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k], at = (k) => en(el, ha, k); const c0 = at(0.74), c1 = at(0.92), ang = Math.atan2(ha[1] - el[1], ha[0] - el[0]) * 57.3;
  const L = { fill: 'none', strokeLinecap: 'round', strokeLinejoin: 'round' }, seg = (a, b) => `M${a[0]} ${a[1]} L${b[0]} ${b[1]}`;
  return <g><g filter="url(#biselB)"><path d={d} {...L} stroke={OS} strokeWidth={g + 5} /><path d={d} {...L} stroke={p.manga} strokeWidth={g} />
      {who === 'S' && [0.18, 0.48, 0.78].map((k) => <path key={k} d={seg(en(sh, el, k), en(sh, el, k + 0.13))} stroke={p.raya} strokeWidth={g} />)}
      {who === 'S' && [0.22, 0.5].map((k) => <path key={k} d={seg(at(k), at(k + 0.13))} stroke={p.raya} strokeWidth={g} />)}
      <path d={seg(c0, c1)} stroke={who === 'X' ? p.ropa : p.mangaS} strokeWidth={g + 6} /></g>
    <path d={d} transform={`translate(${s * g * 0.2} 2)`} {...L} stroke={p.mangaS} strokeOpacity="0.5" strokeWidth={g * 0.26} />
    <path d={`M${el[0] - g * 0.3} ${el[1] - 3} q${g * 0.3} 9 ${g * 0.6} 1`} {...L} stroke={p.mangaS} strokeWidth="3.4" />
    <Guante x={ha[0]} y={ha[1]} ang={ang} tipo={tipo} s={s} sc={p.fem ? 0.86 : 1} /></g>; };
const torso = (w) => `M-36 -430 C${-w * 0.72} -428 ${-w} -412 ${-w} -374 L${-w - 3} -228 Q${-w - 3} -204 ${-w + 20} -203 L${w - 20} -203 Q${w + 3} -204 ${w + 3} -228 L${w} -374 C${w} -412 ${w * 0.72} -428 36 -430Z`;
const PESP = { fill: 'none', stroke: '#FFFFFF', strokeOpacity: 0.55, strokeWidth: 2.6, strokeDasharray: '8 6' };
// Dibujo de la prenda (sin recortar): se recorta con la silueta del torso de frente o de lado
const Tela = ({ who }) => { const p = PJE[who];
  if (who === 'X') return <><rect x="-140" y="-440" width="280" height="250" fill="#2E2B38" /><path d="M0 -370 L6 -352 L-6 -344 L6 -326" stroke={p.acc} strokeWidth="5" fill="none" strokeLinejoin="round" /><path d="M-140 -440 L-34 -440 Q-26 -330 -24 -200 L-140 -200Z M140 -440 L34 -440 Q26 -330 24 -200 L140 -200Z" fill={p.ropa} /><path d="M-34 -440 Q-26 -330 -24 -200 M34 -440 Q26 -330 24 -200" stroke={p.ropaS} strokeWidth="6" fill="none" />
    <path d="M-140 -232 L-25 -232 L-24 -200 L-140 -200Z M140 -232 L25 -232 L24 -200 L140 -200Z" fill={p.mangaS} /><path d="M-140 -222 L-25 -222 M-140 -212 L-25 -212 M140 -222 L25 -222 M140 -212 L25 -212" stroke={p.ropa} strokeWidth="5" />
    <text x="58" y="-306" textAnchor="middle" fontFamily={TIT} fontSize="54" fill={p.manga} stroke={p.ropaS} strokeWidth="3">X</text>{[-350, -315, -280, -250].map((y) => <circle key={y} cx="-38" cy={y} r="6" fill={p.manga} stroke={p.ropaS} strokeWidth="2.4" />)}<path d="M-82 -286 l24 -9" stroke={p.ropaS} strokeWidth="6" strokeLinecap="round" /></>;
  if (who === 'S') return <><rect x="-300" y="-440" width="600" height="250" fill={p.manga} />{[-428, -396, -364, -332].map((y) => <rect key={y} x="-300" y={y} width="600" height="15" fill={p.raya} />)}<path d="M-54 -372 L54 -372 L58 -300 L140 -290 L140 -190 L-300 -190 L-300 -290 L-140 -290 L-58 -300Z" fill={p.ropa} /><path d="M-54 -440 L-34 -440 L-32 -362 L-54 -362Z M54 -440 L34 -440 L32 -362 L54 -362Z" fill={p.ropa} />
    <path d="M-47 -364 L47 -364 L50 -296" {...PESP} /><path d="M-30 -344 h60 v34 q-30 14 -60 0Z" fill={p.ropaS} opacity="0.75" /><path d="M-30 -344 h60 v34 q-30 14 -60 0Z" {...PESP} /><circle cx="-43" cy="-364" r="9" fill={p.acc} stroke={p.ropaS} strokeWidth="2.6" /><circle cx="43" cy="-364" r="9" fill={p.acc} stroke={p.ropaS} strokeWidth="2.6" /><path d="M-88 -262 Q-62 -250 -50 -214 M88 -262 Q62 -250 50 -214" stroke={p.ropaS} strokeWidth="4.5" fill="none" /></>;
  if (who === 'MT') return <><rect x="-300" y="-440" width="600" height="250" fill={p.ropa} /><path d="M-66 -286 L66 -286 L88 -226 L-88 -226Z" fill={p.ropaS} opacity="0.55" /><path d="M-60 -280 L60 -280 L80 -232" {...PESP} /><g transform="translate(0 -338) rotate(8)"><path d="M-40 -28 Q0 -46 40 -28 L2 44Z" fill="#FFC94A" stroke={OL} strokeWidth="3.4" strokeLinejoin="round" /><path d="M-44 -24 Q0 -46 44 -24" fill="none" stroke="#C9772C" strokeWidth="13" strokeLinecap="round" /><circle cx="-10" cy="-10" r="8" fill="#D9402E" /><circle cx="14" cy="-6" r="7" fill="#D9402E" /><circle cx="2" cy="14" r="7" fill="#D9402E" /></g><rect x="-300" y="-226" width="600" height="30" fill={p.ropaS} /></>;
  if (who === 'K') return <><rect x="-140" y="-440" width="280" height="250" fill="#ECE8EC" /><path d="M-6 -372 L20 -372 L4 -334 L26 -334 L-14 -278 L-4 -318 L-24 -318Z" fill="#E8B53A" stroke={OL} strokeWidth="3" strokeLinejoin="round" /><path d="M-140 -440 L-36 -440 L-44 -372 L-34 -200 L-140 -200Z M140 -440 L36 -440 L56 -372 L48 -200 L140 -200Z" fill={p.ropa} /><path d="M-36 -436 L-76 -392 L-42 -358Z M36 -436 L84 -392 L54 -358Z" fill="#4C4C5C" stroke={p.ropaS} strokeWidth="3.4" strokeLinejoin="round" /><path d="M-42 -356 L-34 -200 M54 -356 L48 -200" stroke={p.acc} strokeWidth="6" strokeDasharray="5 4" /><path d="M66 -300 l28 -8 M-92 -290 l30 8" stroke={p.acc} strokeWidth="5" strokeLinecap="round" /><rect x="-140" y="-222" width="280" height="24" fill="#5E3A2A" /><rect x="-20" y="-226" width="36" height="26" rx="4" fill={p.acc} /></>;
  return <><rect x="-300" y="-440" width="600" height="250" fill={p.ropa} /><path d="M-44 -376 Q0 -362 44 -376 L52 -300 L140 -284 L140 -190 L-300 -190 L-300 -284 L-140 -284 L-52 -300Z" fill={p.acc} /><path d="M-44 -372 L-34 -440 M44 -372 L34 -440" stroke={p.acc} strokeWidth="13" /><path d="M-38 -366 Q0 -354 38 -366 L46 -296" {...PESP} /><path d="M0 -318 C-26 -338 -18 -358 0 -346 C18 -358 26 -338 0 -318Z" fill="#FFF3E2" /><path d="M-50 -274 h100 v48 h-100Z" fill="#2C7A5E" opacity="0.7" /><path d="M-50 -274 h100" {...PESP} /></>; };
const Prenda = ({ who }) => { const p = PJE[who], w = p.w, T = torso(w), clip = `tor${who}`;
  return <g><clipPath id={clip}><path d={T} /></clipPath><g filter="url(#bisel)"><g clipPath={`url(#${clip})`}><Tela who={who} /><rect x={w * 0.52} y="-440" width={w * 0.6} height="250" fill="#1A1024" opacity="0.13" /></g></g><path d={T} fill="none" stroke={OS} strokeWidth="2.6" />
    {who === 'MA' && <path d="M-34 -444 Q0 -436 34 -444 L36 -420 Q0 -408 -36 -420Z" fill={p.ropa} stroke={p.ropaS} strokeWidth="3" />}
    {who === 'MT' && <><path d="M-74 -424 Q-66 -458 0 -456 Q66 -458 74 -424 Q0 -396 -74 -424Z" fill={p.ropaS} stroke={OL} strokeWidth="2.6" /><path d="M-22 -410 L-26 -376 M22 -410 L26 -376" stroke="#FFFFFF" strokeWidth="5.5" strokeLinecap="round" /></>}
    {who === 'X' && <g><path d="M-68 -432 C-70 -396 -34 -388 0 -388 C34 -388 70 -396 68 -432" fill="none" stroke={OL} strokeWidth="17" strokeLinecap="round" /><path d="M-68 -432 C-70 -396 -34 -388 0 -388 C34 -388 70 -396 68 -432" fill="none" stroke="#F4F1EA" strokeWidth="11" strokeLinecap="round" />{[-1, 1].map((s) => <g key={s} transform={`translate(${s * 64} -414) rotate(${s * -24})`}><rect x="-19" y="-28" width="38" height="56" rx="17" fill={p.acc} stroke={OL} strokeWidth="3.4" /><rect x="-9" y="-17" width="18" height="34" rx="9" fill="#17857E" /></g>)}</g>}
  </g>; };
// De lado: la tela se corre hacia el frente (derecha) y la espalda se cubre con el color de la prenda
const PrendaLado = ({ who }) => { const p = PJE[who], w = p.w * 0.68, T = torso(w), cl = `lad${who}`, corr = p.w * 0.62;
  return <g><clipPath id={cl}><path d={T} /></clipPath><g filter="url(#bisel)"><g clipPath={`url(#${cl})`}><g transform={`translate(${corr} 0) scale(0.8 1)`}><Tela who={who} /></g>
      {(who === 'X' || who === 'K') && <rect x="-140" y="-440" width={140 + 14} height="250" fill={p.ropa} />}{who === 'X' && <><rect x="-140" y="-232" width="154" height="40" fill={p.mangaS} /><path d="M-140 -222 H14 M-140 -212 H14" stroke={p.ropa} strokeWidth="5" /></>}{who === 'K' && <rect x="-140" y="-222" width="154" height="24" fill="#5E3A2A" />}
      <rect x="-140" y="-440" width={140 - w * 0.55} height="250" fill="#1A1024" opacity="0.1" /></g></g><path d={T} fill="none" stroke={OS} strokeWidth="2.6" />
    {who === 'MT' && <path d="M-60 -424 Q-56 -456 0 -454 Q50 -456 56 -424 Q0 -398 -60 -424Z" fill={p.ropaS} stroke={OL} strokeWidth="2.6" />}{who === 'MA' && <path d="M-26 -444 Q0 -436 26 -444 L28 -420 Q0 -408 -28 -420Z" fill={p.ropa} stroke={p.ropaS} strokeWidth="3" />}
    {who === 'X' && <g transform="translate(4 -414)"><path d="M-46 -14 Q0 22 48 -10" fill="none" stroke={OL} strokeWidth="17" strokeLinecap="round" /><path d="M-46 -14 Q0 22 48 -10" fill="none" stroke="#F4F1EA" strokeWidth="11" strokeLinecap="round" /><rect x="-20" y="-26" width="44" height="56" rx="20" fill={p.acc} stroke={OL} strokeWidth="3.4" /><circle cy="2" cx="2" r="12" fill="#17857E" /></g>}</g>; };
const PiernaE = ({ s, who, lado }) => { const p = PJE[who], a = who === 'MT' ? 62 : p.fem ? 44 : 50, x0 = lado ? -a / 2 : s * 4, x1 = lado ? a / 2 : s * (4 + a);
  return <g><g filter="url(#bisel)"><path d={`M${x0} -214 L${x1 + (lado ? 0 : s * 2)} -214 L${x1} -34 L${x0} -34Z`} fill={p.pant} stroke={OS} strokeWidth="2.6" strokeLinejoin="round" /><path d={`M${x0} -56 L${x1} -56 L${x1} -34 L${x0} -34Z`} fill={who === 'S' ? '#8FD0CC' : p.pantS} /></g>
    {who === 'K' && s < 0 && <path d={`M${(x0 + x1) / 2 - 14} -128 l28 -5 M${(x0 + x1) / 2 - 14} -114 l26 4`} stroke="#EDE6EA" strokeWidth="6" strokeLinecap="round" />}
    <g filter="url(#bisel)">{lado ? <path d={`M${x0 - 4} -40 L${x1 + 2} -40 Q${x1 + 34} -30 ${x1 + 32} -8 L${x1 + 32} 6 L${x0 - 6} 6Z`} fill={p.zap} /> : <path d={`M${s * 2} -40 L${s * (a + 8)} -40 Q${s * (a + 20)} -20 ${s * (a + 18)} 6 L${s * 1} 6 Q${s * -2} -20 ${s * 2} -40Z`} fill={p.zap} />}
      {lado ? <rect x={x0 - 6} y="-4" width={a + 38} height="11" rx="5" fill={p.suela} /> : <rect x={s > 0 ? 0 : -(a + 19)} y="-4" width={a + 19} height="11" rx="5" fill={p.suela} />}</g>
    {who !== 'K' && <path d={lado ? `M${x1 - 14} -28 l14 -5 M${x1 - 8} -18 l14 -5` : `M${s * (a * 0.32)} -28 l${s * a * 0.45} 0 M${s * (a * 0.32)} -18 l${s * a * 0.45} 0`} stroke={p.pantS} strokeWidth="3.6" strokeLinecap="round" opacity="0.8" />}</g>; };

export const CuerpoE = ({ who, exp = 'normal', t = 0, look = 0, habla, pose = 'abajo', poseB, k = 0, vista = 'frente', dir = 1 }) => { const p = PJE[who];
  const resp = Math.sin(t * 2.2) * 3, tilt = Math.sin(t * 1.7 + who.charCodeAt(0)) * 1.6 + (habla ? Math.sin(t * 7.5) * 1.4 : 0);
  const cab = `translate(0 ${-588 - resp * 0.2}) scale(1.27) rotate(${tilt} 0 100)`;
  if (vista === 'lado') { const sw = Math.sin(t * 2) * 5;
    return <g transform={`scale(${p.alto * dir} ${p.alto})`}><ellipse cy="8" rx="92" ry="15" fill="#000" opacity="0.24" /><g filter="url(#rim3)">
      <g transform="translate(-14 0)"><PiernaE s={1} who={who} lado /></g><g transform="translate(8 0)"><PiernaE s={-1} who={who} lado /></g>
      <path d="M-14 -466 L-14 -420 L18 -420 L18 -466Z" fill="#E9E1E6" stroke={OS} strokeWidth="2.6" /><PrendaLado who={who} />
      <BrazoE s={1} sh={[-8, -376]} el={[-16 - sw, -302]} ha={[0 + sw, -226]} who={who} />
      <g transform={cab}><CabezaLado who={who} exp={exp} t={t} habla={habla} /></g>
    </g></g>; }
  const pf = k > 0.5 ? (poseB || pose) : pose, pfin = poseB || pose; const kk = k * k * (3 - 2 * k), A = POSE_E[pose], B = POSE_E[pfin];
  const wave = pfin === 'saluda' ? Math.sin(t * 10) * 16 : pfin === 'arriba' ? Math.sin(t * 9) * 10 : Math.sin(t * 1.3) * 3; const extra = p.w - 96;
  const bz = A.map((a, i) => { const [ex, ey, hx, hy] = a.map((v, j) => v + (B[i][j] - v) * kk); const q = (i ? 1 : -1) * extra * (pf === 'celu' || pf === 'cara' ? 0.3 : 0.9); return { sh: [(i ? 1 : -1) * (p.w - 16), -390], el: [ex + q, ey + resp * 0.3], ha: [hx + q + (i ? wave * 0.4 * kk : 0), hy + (i ? wave * (poseB ? kk : 1) : 0) + resp * 0.3] }; });
  const tipo = (i) => ['arriba', 'cara'].includes(pf) || (pf === 'saluda' && i) ? 'abierta' : pf === 'senala' && i ? 'dedo' : 'puno'; const delante = pf === 'cara' || pf === 'arriba' || pf === 'saluda';
  const brazos = bz.map((b, i) => <BrazoE key={i} s={i ? 1 : -1} sh={b.sh} el={b.el} ha={b.ha} who={who} tipo={tipo(i)} />);
  return <g transform={`scale(${p.alto})`}><ellipse cy="8" rx={p.w + 22} ry="17" fill="#000" opacity="0.24" /><g filter="url(#rim3)">
    <g transform={cab}><CabezaE who={who} capa="atras" t={t} /></g>
    {[-1, 1].map((s) => <PiernaE key={s} s={s} who={who} />)}
    <g transform={`translate(0 ${resp * 0.3})`}><path d="M-19 -468 L-19 -420 L19 -420 L19 -468Z" fill="#E9E1E6" stroke={OS} strokeWidth="2.6" /><Prenda who={who} />
      {pose === 'celu' && <g transform="translate(0 -338) rotate(-4)"><rect x="-38" y="-64" width="76" height="128" rx="13" fill="#23252F" stroke={OL} strokeWidth="4" /><rect x="-29" y="-53" width="58" height="104" rx="7" fill="#BFE6FF" /><path d="M-22 -47 L-5 -47 L-22 -10Z" fill="#FFF" opacity="0.4" /></g>}</g>
    {!delante && brazos}
    <g transform={cab}><CabezaE who={who} exp={exp} t={t} look={look} habla={habla} capa="frente" /></g>
    {delante && brazos}
  </g></g>; };
