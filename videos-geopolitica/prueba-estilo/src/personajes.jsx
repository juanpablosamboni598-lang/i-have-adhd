// Nico, Don Ramiro y Manolo: puerto literal de sr01/personaje_nico.py y sr01/personajes_sr.py.
// El dibujo NO se toca: `node comprobar_personajes.mjs` compara cada pieza con la salida de Python.
// Lo nuevo son solo props: parpadeo (0 abierto … 1 cerrado), mirada [x,y], brazos a medida y Nico de espaldas.
import React from 'react';
import { Sombreado } from './sombras';

export const OUT = '#1A1424';
const NICO = {
  SK: ['#F7D6B6', '#E8B48A', '#C98D62'], HAIR: '#3B2416', HAIR2: '#24150C', HAIRH: '#6B4430',
  JK: '#F5B90F', JK2: '#D99A00', JK3: '#FFD95A', IRIS: ['#7FE0A0', '#2F9E62', '#14502E'],
};
const RAMIRO = {
  ...NICO, SK: ['#C98E62', '#A86B42', '#7A4A2A'], IRIS: ['#C89A62', '#7A4A20', '#3A2008'],
  HAIR: '#B8B8C2', HAIR2: '#7C7C88', HAIRH: '#E4E4EA',
};
export const COLOR = { NICO, RAMIRO };

// ---------- piezas comunes ----------
const defs = (K, c) => `<defs><radialGradient id="skA_${K}" cx="0.38" cy="0.32" r="0.85"><stop offset="0" stop-color="${c.SK[0]}"/><stop offset="0.65" stop-color="${c.SK[1]}"/><stop offset="1" stop-color="${c.SK[2]}"/></radialGradient><radialGradient id="ir_${K}" cx="0.5" cy="0.7" r="0.75"><stop offset="0" stop-color="${c.IRIS[0]}"/><stop offset="0.55" stop-color="${c.IRIS[1]}"/><stop offset="1" stop-color="${c.IRIS[2]}"/></radialGradient><linearGradient id="jk_${K}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="${c.JK2}"/><stop offset="0.4" stop-color="${c.JK}"/><stop offset="0.75" stop-color="${c.JK3}"/><stop offset="1" stop-color="${c.JK2}"/></linearGradient><linearGradient id="hr_${K}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c.HAIRH}"/><stop offset="1" stop-color="${c.HAIR2}"/></linearGradient></defs>`;

const eye = (K, c, cx, side, look, { rx = 22, ry = 27, iris = 16 } = {}, p = 0) => {
  const [lx, ly] = look; const cid = `ce${K}${side}${Math.abs(cx)}_${K}`;
  let parpado = '';
  if (p > 0) { // párpado de la misma piel que baja dentro del ojo
    const y = 30 - ry + 2 * ry * p;
    parpado = `<path d="M${cx - rx - 5} ${20 - ry} H${cx + rx + 5} V${y} Q${cx} ${y + 9} ${cx - rx - 5} ${y}Z" fill="${c.SK[1]}" stroke="${OUT}" stroke-width="5"/>`;
  }
  return `<clipPath id="${cid}"><ellipse cx="${cx}" cy="30" rx="${rx}" ry="${ry}"/></clipPath><ellipse cx="${cx}" cy="30" rx="${rx}" ry="${ry}" fill="#FFFFFF" stroke="${OUT}" stroke-width="5"/><g clip-path="url(#${cid})"><circle cx="${cx + lx}" cy="${34 + ly}" r="${iris}" fill="url(#ir_${K})"/><circle cx="${cx + lx}" cy="${35 + ly}" r="${iris * 0.5}" fill="#0A0812"/><circle cx="${cx + lx - 5}" cy="${28 + ly}" r="5" fill="#FFFFFF"/><circle cx="${cx + lx + 6}" cy="${40 + ly}" r="2.4" fill="#FFFFFF"/><path d="M${cx - rx} ${30 - ry * 0.55} Q${cx} ${30 - ry * 1.1} ${cx + rx} ${30 - ry * 0.55}" stroke="#D9C9E0" stroke-width="7" fill="none" opacity="0.6"/>${parpado}</g>`;
};
const BROW = {
  normal: ['M-58 -6 Q-40 -14 -20 -8', 'M20 -8 Q40 -14 58 -6'],
  alto: ['M-60 -16 Q-40 -28 -20 -20', 'M20 -20 Q40 -28 60 -16'],
  enojado: ['M-60 -14 Q-40 -8 -18 2', 'M18 2 Q40 -8 60 -14'],
  triste: ['M-58 -2 Q-40 -10 -22 -20', 'M22 -20 Q40 -10 58 -2'],
  pensando: ['M-58 -8 Q-40 -14 -20 -10', 'M20 -20 Q40 -30 60 -18'],
  picaro: ['M-58 -4 Q-40 -8 -20 -4', 'M20 -16 Q40 -26 60 -14'],
};
const blush = (o) => `<ellipse cx="-62" cy="78" rx="18" ry="9" fill="#FF7E93" opacity="${o}"/><ellipse cx="62" cy="78" rx="18" ry="9" fill="#FF7E93" opacity="${o}"/>`;
const linea = (d) => `<path d="${d}" stroke="${OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>`;
const MOUTH = {
  sonrisa: linea('M-22 84 Q0 102 22 84'),
  normal: linea('M-14 88 Q0 94 14 88'),
  abierta: `<ellipse cx="0" cy="92" rx="15" ry="19" fill="#5A1A2A" stroke="${OUT}" stroke-width="5"/><ellipse cx="0" cy="102" rx="8" ry="5" fill="#FF7E93"/>`,
  risa: `<path d="M-30 80 Q0 80 30 80 Q28 118 0 120 Q-28 118 -30 80Z" fill="#5A1A2A" stroke="${OUT}" stroke-width="5"/><path d="M-24 82 H24 V90 H-24Z" fill="#FFFFFF"/><ellipse cx="0" cy="110" rx="12" ry="6" fill="#FF7E93"/>`,
  triste: linea('M-18 96 Q0 84 18 96'),
  enojado: `<path d="M-20 94 Q0 86 20 94 L18 100 Q0 94 -18 100Z" fill="#5A1A2A" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>`,
  chueca: linea('M-16 90 Q4 96 22 82'),
  ondulada: linea('M-20 92 q7 -7 13 0 q7 7 14 0 q7 -7 13 0'),
};
const closedEyes = (up) => {
  const d = up ? 'M-58 34 Q-38 14 -18 34' : 'M-58 26 Q-38 44 -18 26';
  const e = up ? 'M18 34 Q38 14 58 34' : 'M18 26 Q38 44 58 26';
  return `<path d="${d}" stroke="${OUT}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="${e}" stroke="${OUT}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
};
const gotas = (x, y) => `<path d="M-${x} ${y} q-6 22 4 34 q10 -12 -4 -34Z" fill="#8FD8FF" stroke="#1A1424" stroke-width="3"/><path d="M${x} ${y} q6 22 -4 34 q-10 -12 4 -34Z" fill="#8FD8FF" stroke="#1A1424" stroke-width="3"/>`;
const sudor = (x, y) => `<path d="M${x} ${y} q-10 18 0 26 q10 -8 0 -26Z" fill="#8FD8FF" stroke="#1A1424" stroke-width="3"/>`;

// vuelta −1…1 = la cabeza gira a un lado: el mismo dibujo, con cada capa desplazada según su profundidad (0 = de frente, idéntico)
const gira = (v, k, s) => (v ? `<g transform="translate(${(v * k).toFixed(1)} 0)">${s}</g>` : s);
const cejasDe = (b, cejas) => (cejas ? [BROW[cejas[0]][0], BROW[cejas[1]][1]] : BROW[b]);
const bocaDe = (m) => MOUTH[m] || m;   // nombre de MOUTH o un trozo de SVG hecho con las mismas piezas

// ---------- NICO ----------
const nHairBack = (K) => {
  const c = [[-92, -10, 44], [-70, -58, 50], [-30, -86, 52], [18, -90, 54], [62, -66, 50], [94, -20, 44], [-104, 30, 30], [106, 30, 30]];
  return c.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r + 6}" fill="${OUT}"/>`).join('') + c.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="url(#hr_${K})"/>`).join('');
};
const rizos = (b) => b.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${NICO.HAIR}" stroke="${OUT}" stroke-width="5"/>`).join('') + b.map(([x, y, r]) => `<path d="M${x - r * 0.5} ${y - r * 0.3} q${r * 0.5} -${r * 0.45} ${r} 0" stroke="${NICO.HAIRH}" stroke-width="5" fill="none" stroke-linecap="round"/>`).join('');
const rizoPregunta = () => {
  const q = 'M-6 -120 C-8 -170 58 -176 56 -138 C54 -112 18 -112 14 -92';
  return `<path d="${q}" stroke="${OUT}" stroke-width="30" fill="none" stroke-linecap="round"/><path d="${q}" stroke="${NICO.HAIR}" stroke-width="19" fill="none" stroke-linecap="round"/><path d="M2 -138 C4 -160 40 -164 44 -142" stroke="${NICO.HAIRH}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
};
const nHairFront = () => rizos([[-66, -34, 30], [-30, -48, 32], [8, -52, 32], [46, -44, 30], [78, -22, 26]]) + rizoPregunta();
const nOrejas = (K) => `<ellipse cx="-100" cy="34" rx="18" ry="24" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="5"/><ellipse cx="100" cy="34" rx="18" ry="24" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="5"/>`;
const nOvalo = (K) => `<path d="M-96 0 Q-100 96 -40 122 Q0 136 40 122 Q100 96 96 0 Q96 -66 0 -70 Q-96 -66 -96 0Z" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="6"/>`;
const nRasgos = ([nx, ny] = [0, 0]) => [[-60, 64], [-48, 72], [-70, 74], [60, 64], [48, 72], [70, 74]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="3.2" fill="#B5683E" opacity="0.75"/>`).join('') + `<path d="M${-4 + nx} ${56 + ny} q6 8 12 0" stroke="#B9774C" stroke-width="4" fill="none" stroke-linecap="round"/>`;
const EXN = { // cejas, ojos (o cerrados), boca, extra
  normal: ['normal', [0, 0], {}, 'normal', ''], sonrisa: ['normal', [0, 1], {}, 'sonrisa', blush(0.35)],
  sorprendido: ['alto', [0, 0], { rx: 24, ry: 31, iris: 12 }, 'abierta', ''], sonrojado: ['triste', [6, 4], {}, 'ondulada', blush(0.85)],
  riendo: ['alto', 'arriba', {}, 'risa', blush(0.5)], llorando: ['triste', 'abajo', {}, 'triste', gotas(44, 60)],
  enojado: ['enojado', [0, 2], { ry: 22 }, 'enojado', ''], pensando: ['pensando', [10, -8], {}, 'chueca', ''],
  preocupado: ['triste', [0, 3], {}, 'ondulada', sudor(84, -4)], asustado: ['alto', [0, 0], { rx: 24, ry: 31, iris: 10 }, 'ondulada', sudor(84, -4)],
  decidido: ['enojado', [0, 0], { ry: 24 }, 'chueca', ''], triste: ['triste', [0, 6], {}, 'triste', ''],
  picaro: ['picaro', [-6, 2], { ry: 22 }, 'chueca', blush(0.3)],
};
// p y look admiten un valor por ojo, [izquierdo, derecho] en pantalla: guiños y bizco
const ojoCerrado = (up, i) => closedEyes(up).split('/>')[i] + '/>';
const ojos2 = (K, c, look, kw, p) => { const L = Array.isArray(look[0]) ? look : [look, look], Q = Array.isArray(p) ? p : [p, p]; return [-38, 38].map((cx, i) => (Q[i] >= 0.97 ? ojoCerrado(false, i) : eye(K, c, cx, i ? 'r' : 'l', L[i], kw, Q[i]))).join(''); };
const ojos = (K, c, look, kw, p) => (Array.isArray(p) || Array.isArray(look[0]) ? ojos2(K, c, look, kw, p) : look === 'arriba' ? closedEyes(true) : look === 'abajo' || p >= 0.97 ? closedEyes(false) : eye(K, c, -38, 'l', look, kw, p) + eye(K, c, 38, 'r', look, kw, p));
export const nicoCabeza = (K, exp = 'normal', { mirada, parpadeo = 0, boca, cejas: cc, vuelta: v = 0, nariz, extra = '' } = {}) => {
  const [b, l, kw, m, x] = EXN[exp];
  const cejas = cejasDe(b, cc).map((d) => `<path d="${d}" stroke="${NICO.HAIR2}" stroke-width="9" fill="none" stroke-linecap="round"/>`).join('');
  return defs(K, NICO) + gira(v, -8, nHairBack(K)) + gira(v, -12, nOrejas(K)) + nOvalo(K) + gira(v, 18, nRasgos(nariz) + cejas + ojos(K, NICO, mirada || l, kw, parpadeo) + bocaDe(boca || m) + x + extra) + gira(v, 9, nHairFront());
};
const nLeg = (K, x1, x2) => `<path d="M${x1} 440 L${x2} 790" stroke="${OUT}" stroke-width="50" stroke-linecap="round"/><path d="M${x1} 440 L${x2} 790" stroke="url(#skA_${K})" stroke-width="38" stroke-linecap="round"/><path d="M${x2 - 1} 690 L${x2} 785" stroke="${OUT}" stroke-width="52"/><path d="M${x2 - 1} 694 L${x2} 785" stroke="#F4F4FA" stroke-width="40"/><path d="M${x2 - 21} 712 H${x2 + 19} M${x2 - 21} 726 H${x2 + 19}" stroke="#E8344A" stroke-width="6"/>`;
const nShoe = (x, d) => `<path d="M${x - 30 * d} 790 Q${x - 32 * d} 768 ${x} 766 Q${x + 52 * d} 768 ${x + 62 * d} 806 L${x + 62 * d} 830 L${x - 32 * d} 830Z" fill="#E8344A" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/><path d="M${x - 32 * d} 816 H${x + 62 * d}" stroke="#FFFFFF" stroke-width="10"/><path d="M${x - 6 * d} 778 l${12 * d} 6 m0 -12 l${12 * d} 6" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>`;
const nShorts = () => `<path d="M-82 400 L-90 560 L-8 566 L0 470 L8 566 L90 560 L82 400Z" fill="#B59A6A" stroke="${OUT}" stroke-width="6" stroke-linejoin="round"/><rect x="-82" y="486" width="34" height="40" rx="4" fill="#A0855A" stroke="${OUT}" stroke-width="4"/><rect x="48" y="486" width="34" height="40" rx="4" fill="#A0855A" stroke="${OUT}" stroke-width="4"/>`;
const nCuello = (K) => `<path d="M-30 86 L-30 118 L30 118 L30 86Z" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="4"/>`;
const nChaqueta = (K) => `<path d="M-92 130 Q-106 300 -88 450 L88 450 Q106 300 92 130 Q50 110 0 112 Q-50 110 -92 130Z" fill="url(#jk_${K})" stroke="${OUT}" stroke-width="6"/>`;
const nDobladillo = () => `<path d="M-88 420 H88 L86 452 H-86Z" fill="${NICO.JK2}" stroke="${OUT}" stroke-width="5"/>`;
const nBolso = () => `<path d="M58 124 L-70 420" stroke="${OUT}" stroke-width="16"/><path d="M58 124 L-70 420" stroke="#7A4A2A" stroke-width="9"/><rect x="-104" y="404" width="64" height="50" rx="10" fill="#8A5A34" stroke="${OUT}" stroke-width="5"/><path d="M-104 420 H-40" stroke="${OUT}" stroke-width="4"/>`;
const nTorso = (K) => nCuello(K) + `<path d="M-70 112 Q-60 96 0 98 Q60 96 70 112 L60 140 Q0 126 -60 140Z" fill="${NICO.JK2}" stroke="${OUT}" stroke-width="5"/>` + nChaqueta(K)
  + `<path d="M0 116 V448" stroke="${OUT}" stroke-width="4"/><path d="M-6 120 V446 M6 120 V446" stroke="#B88200" stroke-width="2"/>` + nDobladillo()
  + `<path d="M-70 300 L-30 300 L-30 360 L-74 360Z M70 300 L30 300 L30 360 L74 360Z" fill="${NICO.JK2}" opacity="0.6" stroke="${OUT}" stroke-width="3"/><path d="M-80 140 L-40 190 M80 140 L40 190" stroke="#FFFFFF" stroke-width="7" opacity="0.5"/>`
  + `<circle cx="-44" cy="226" r="24" fill="#7A4FE0" stroke="${OUT}" stroke-width="5"/><text x="-44" y="240" font-size="38" font-weight="900" text-anchor="middle" fill="#FFFFFF" font-family="Arial Black, Arial, sans-serif">?</text>` + nBolso();
const nArm = (K, [path, [hx, hy]]) => `<path d="${path}" stroke="${OUT}" stroke-width="56" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="${path}" stroke="url(#jk_${K})" stroke-width="44" stroke-linecap="round" stroke-linejoin="round" fill="none"/><ellipse cx="${hx}" cy="${hy}" rx="22" ry="24" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="5"/>`;
const NL = ['M-86 150 Q-122 270 -104 394', [-102, 414]];
export const BRAZOS_NICO = {
  normal: [NL, ['M86 150 Q122 270 104 394', [102, 414]]], saluda: [NL, ['M86 150 Q150 110 150 -10', [152, -34]]],
  abraza: [['M-86 150 Q-130 260 -40 330', [-26, 336]], ['M86 150 Q130 260 40 330', [26, 336]]], senala: [NL, ['M86 150 Q170 180 236 150', [260, 146]]],
  cruzado: [['M-86 150 Q-120 250 -20 300 L60 290', [66, 288]], ['M86 150 Q120 250 20 310 L-60 306', [-66, 304]]], menton: [NL, ['M86 150 Q120 260 40 220 L10 140', [6, 118]]],
  // poses nuevas (mismos brazos, otro recorrido)
  empuja: [['M-86 150 Q-158 90 -146 -110', [-144, -134]], ['M86 150 Q158 90 146 -110', [144, -134]]],
  susto: [['M-86 150 Q-170 230 -150 120', [-150, 98]], ['M86 150 Q170 230 150 120', [150, 98]]],
};
const nPiernas = (K) => nLeg(K, -36, -52) + nLeg(K, 36, 52) + nShoe(-52, -1) + nShoe(52, 1) + nShorts();
export const nicoCuerpo = (K, pose = 'normal') => {
  const P = Array.isArray(pose) ? pose : BRAZOS_NICO[pose]; const l = nArm(K, P[0]), r = nArm(K, P[1]);
  return defs(K, NICO) + nPiernas(K) + (pose === 'cruzado' ? nTorso(K) + r + l : l + nTorso(K) + r);
};
// De espaldas: mismas siluetas; el bolso y el rizo quedan en espejo, como corresponde.
export const nicoCabezaEspalda = (K) => {
  const c = [[-58, 22, 44], [-20, 0, 56], [30, 0, 56], [62, 22, 42], [-44, 66, 38], [0, 74, 42], [44, 66, 38]];
  return defs(K, NICO) + nHairBack(K) + nOrejas(K) + c.filter((v) => v[1] > 60).map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r + 6}" fill="${OUT}"/>`).join('') + c.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${NICO.HAIR}"/>`).join('')
    + rizos([[-34, -58, 32], [36, -58, 32], [-86, -14, 30], [88, -14, 30], [0, -18, 34], [-52, 14, 31], [54, 14, 31], [-82, 44, 24], [84, 44, 24], [0, 42, 31], [-46, 70, 27], [46, 70, 27], [0, 88, 25]]) + `<g transform="scale(-1 1)">${rizoPregunta()}</g>`;
};
export const nicoCuerpoEspalda = (K, pose = 'normal') => {
  const P = Array.isArray(pose) ? pose : BRAZOS_NICO[pose];
  return defs(K, NICO) + nPiernas(K) + nArm(K, P[0]) + nArm(K, P[1]) + nCuello(K) + nChaqueta(K) + nDobladillo()
    + `<g transform="scale(-1 1)">${nBolso()}</g><path d="M-70 114 Q0 94 70 114 Q64 188 0 208 Q-64 188 -70 114Z" fill="${NICO.JK2}" stroke="${OUT}" stroke-width="5"/><path d="M-44 128 Q0 150 44 128" stroke="${OUT}" stroke-width="4" fill="none"/>`;
};

// ---------- DON RAMIRO ----------
const NAVY = '#24365E', NAVY2 = '#18243F', NAVYH = '#3C5490';
const gDefs = (K) => defs(K, RAMIRO) + `<defs><linearGradient id="un_${K}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="${NAVY2}"/><stop offset="0.45" stop-color="${NAVY}"/><stop offset="0.8" stop-color="${NAVYH}"/><stop offset="1" stop-color="${NAVY2}"/></linearGradient></defs>`;
const gFace = (K) => `<ellipse cx="-104" cy="38" rx="17" ry="24" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="5"/><ellipse cx="104" cy="38" rx="17" ry="24" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="5"/><path d="M-100 -6 Q-112 30 -96 58 L-82 52 Q-90 24 -84 -2Z" fill="${RAMIRO.HAIR}" stroke="${OUT}" stroke-width="4"/><path d="M100 -6 Q112 30 96 58 L82 52 Q90 24 84 -2Z" fill="${RAMIRO.HAIR}" stroke="${OUT}" stroke-width="4"/><path d="M-98 -4 Q-104 104 -46 130 Q0 142 46 130 Q104 104 98 -4 Q96 -60 0 -62 Q-96 -60 -98 -4Z" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="6"/><path d="M-62 56 q16 8 30 0 M32 56 q16 8 30 0" stroke="#6A3E22" stroke-width="4" fill="none" opacity="0.7"/><path d="M-8 44 Q-14 66 -4 70 Q8 74 14 66" stroke="#6A3E22" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-74 -26 q10 -4 20 0 M54 -26 q10 -4 20 0" stroke="#6A3E22" stroke-width="3" fill="none" opacity="0.6"/>`;
const gBigote = `<path d="M-44 80 Q-30 64 0 72 Q30 64 44 80 Q36 92 18 86 Q6 82 0 86 Q-6 82 -18 86 Q-36 92 -44 80Z" fill="${RAMIRO.HAIR}" stroke="${OUT}" stroke-width="5"/><path d="M-30 76 q10 -4 22 0 M8 76 q10 -4 22 0" stroke="${RAMIRO.HAIRH}" stroke-width="3" fill="none"/>`;
const gGorra = `<g transform="translate(0 -16)"><path d="M-104 -10 Q-108 -96 0 -104 Q108 -96 104 -10 Z" fill="${NAVY}" stroke="${OUT}" stroke-width="6"/><path d="M-90 -40 Q0 -70 90 -40" stroke="${NAVYH}" stroke-width="6" fill="none" opacity="0.7"/><path d="M-112 -12 Q0 -34 112 -12 Q118 4 104 8 Q0 -10 -104 8 Q-118 4 -112 -12Z" fill="#101828" stroke="${OUT}" stroke-width="5"/><path d="M0 -84 L12 -70 L10 -50 L0 -42 L-10 -50 L-12 -70Z" fill="#FFD23F" stroke="${OUT}" stroke-width="4"/></g>`;
const EXG = {
  normal: ['normal', [0, 0], {}, 'normal', ''], sonrisa: ['normal', [0, 0], {}, 'sonrisa', ''], sorprendido: ['alto', [0, 0], { rx: 21, ry: 25, iris: 10 }, 'abierta', ''],
  sonrojado: ['triste', [0, 0], {}, 'ondulada', blush(0.5)], riendo: ['alto', 'arriba', {}, 'risa', blush(0.5)], llorando: ['triste', 'abajo', {}, 'triste', ''],
  enojado: ['enojado', [0, 2], { ry: 15 }, 'enojado', ''], pensando: ['pensando', [8, -6], {}, 'chueca', ''], preocupado: ['triste', [0, 4], {}, 'ondulada', sudor(86, 10)],
  asustado: ['alto', [0, 0], { rx: 21, ry: 25, iris: 10 }, 'abierta', sudor(86, 10)], decidido: ['enojado', [0, 2], { ry: 15 }, 'chueca', ''], triste: ['triste', [0, 4], {}, 'triste', ''], picaro: ['picaro', [-5, 2], { ry: 15 }, 'chueca', ''],
};
export const ramiroCabeza = (K, exp = 'normal', { mirada, parpadeo = 0, boca, cejas: cc, vuelta: v = 0 } = {}) => {
  const [b, l, kw, m, x] = EXG[exp];
  const cejas = cejasDe(b, cc).map((d) => `<path d="${d}" stroke="${OUT}" stroke-width="17" fill="none" stroke-linecap="round"/><path d="${d}" stroke="${RAMIRO.HAIR}" stroke-width="11" fill="none" stroke-linecap="round"/>`).join('');
  const F = gFace(K), i = F.indexOf('<path d="M-62 56');   // los rasgos se desplazan; el óvalo y las orejas, no
  return gDefs(K) + F.slice(0, i) + gira(v, 16, F.slice(i) + ojos(K, RAMIRO, mirada || l, { rx: 18, ry: 20, iris: 13, ...kw }, parpadeo) + (exp === 'llorando' ? gotas(42, 56) : '') + bocaDe(boca || m) + gBigote + cejas) + gira(v, 6, gGorra) + x;
};
const gLeg = (x1, x2) => `<path d="M${x1} 450 L${x2} 790" stroke="${OUT}" stroke-width="62" stroke-linecap="round"/><path d="M${x1} 450 L${x2} 790" stroke="#1C2236" stroke-width="50" stroke-linecap="round"/><path d="M${x1 + 8} 470 L${x2 + 8} 780" stroke="#2E3654" stroke-width="8" opacity="0.7"/>`;
const gShoe = (x, d) => `<path d="M${x - 34 * d} 792 Q${x - 34 * d} 772 ${x} 772 Q${x + 56 * d} 774 ${x + 66 * d} 810 L${x + 66 * d} 830 L${x - 34 * d} 830Z" fill="#141018" stroke="${OUT}" stroke-width="5"/><path d="M${x - 14 * d} 782 q20 -6 40 2" stroke="#4A4458" stroke-width="4" fill="none"/>`;
const gLinterna = `<rect x="64" y="440" width="24" height="70" rx="8" fill="#3A3A44" stroke="${OUT}" stroke-width="4"/><rect x="62" y="500" width="28" height="14" rx="4" fill="#FFF3B0" stroke="${OUT}" stroke-width="3"/>`;
const gTorso = (K, enMano) => `<path d="M-30 86 L-30 118 L30 118 L30 86Z" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="4"/><path d="M-100 132 Q-128 320 -96 456 L96 456 Q128 320 100 132 Q54 112 0 114 Q-54 112 -100 132Z" fill="url(#un_${K})" stroke="${OUT}" stroke-width="6"/><path d="M-34 112 L0 158 L34 112 L22 106 L0 132 L-22 106Z" fill="#D8DEF0" stroke="${OUT}" stroke-width="4"/><path d="M0 158 V440" stroke="${OUT}" stroke-width="4"/>${[196, 260, 324, 388].map((y) => `<circle cx="0" cy="${y}" r="5" fill="#C9C6D8" stroke="${OUT}" stroke-width="2"/>`).join('')}<path d="M-82 190 h50 v40 h-50Z M32 190 h50 v40 h-50Z" fill="${NAVY2}" stroke="${OUT}" stroke-width="3"/><path d="M-56 172 L-44 160 L-32 172 L-34 196 L-44 204 L-54 196Z" fill="#FFD23F" stroke="${OUT}" stroke-width="4"/><rect x="44" y="150" width="26" height="44" rx="5" fill="#2A2A30" stroke="${OUT}" stroke-width="4"/><path d="M62 150 v-22" stroke="${OUT}" stroke-width="5"/><path d="M-82 158 l-10 -20 M82 158 l10 -20" stroke="#FFD23F" stroke-width="6"/><rect x="-98" y="430" width="196" height="30" fill="#141018" stroke="${OUT}" stroke-width="5"/><rect x="-16" y="432" width="32" height="26" rx="4" fill="#C9C6D8" stroke="${OUT}" stroke-width="4"/>${enMano ? '' : gLinterna}`;
const gManga = (K, path) => `<path d="${path}" stroke="${OUT}" stroke-width="58" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="${path}" stroke="url(#un_${K})" stroke-width="46" stroke-linecap="round" stroke-linejoin="round" fill="none"/>`;
const gMano = (K, [hx, hy]) => `<ellipse cx="${hx}" cy="${hy}" rx="24" ry="26" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="5"/>`;
const GL = ['M-94 156 Q-134 280 -112 400', [-110, 420]];
export const BRAZOS_RAMIRO = {
  normal: [GL, ['M94 156 Q134 280 112 400', [110, 420]]], saluda: [GL, ['M94 156 Q160 110 156 -6', [158, -30]]],
  abraza: [['M-94 156 Q-140 270 -44 340', [-30, 346]], ['M94 156 Q140 270 44 340', [30, 346]]], senala: [GL, ['M94 156 Q180 190 246 160', [270, 156]]],
  cruzado: [['M-94 156 Q-130 260 -20 310 L60 300', [68, 298]], ['M94 156 Q130 260 20 320 L-60 316', [-68, 314]]], menton: [GL, ['M94 156 Q130 270 44 230 L12 150', [8, 128]]],
};
// codo y puño de la manga: solo cuando el brazo trae codo, [camino, mano, codo, hombro]
const gArticula = ([, m, c, h]) => { if (!c) return ''; const u = (a, b) => { const d = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [(b[0] - a[0]) / d, (b[1] - a[1]) / d]; };
  const v = u(c, m), w = u(c, h), L = Math.hypot(m[0] - c[0], m[1] - c[1]), P = (o, d, t, n) => `${(o[0] + d[0] * t - d[1] * n).toFixed(1)} ${(o[1] + d[1] * t + d[0] * n).toFixed(1)}`, s = Math.sign(v[0] * w[1] - v[1] * w[0]) || 1;
  const raya = (d, t, k) => `M${P(c, d, t, k * 21)} Q${P(c, d, t + 5, k * 10)} ${P(c, d, t - 3, k * 1)}`;
  return `<path d="${raya(v, 26, s)} ${raya(v, 40, s)} ${raya(w, 28, -s)}" stroke="${OUT}" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.75"/><path d="M${P(c, v, L - 32, -26)} L${P(c, v, L - 32, 26)} L${P(c, v, L - 14, 26)} L${P(c, v, L - 14, -26)}Z" fill="${NAVY2}" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>`; };
// linterna = {ang}: la misma del cinturón pasa a la mano izquierda de la imagen (ang 0 = apunta abajo)
export const ramiroCuerpo = (K, pose = 'normal', linterna) => {
  const P = Array.isArray(pose) ? pose : BRAZOS_RAMIRO[pose];
  const [L, R] = P.map(([p, h]) => gManga(K, p) + gMano(K, h));
  const base = gDefs(K) + gLeg(-40, -54) + gLeg(40, 54) + gShoe(-54, -1) + gShoe(54, 1);
  if (linterna) { const [hx, hy] = P[0][1]; return base + gTorso(K, true) + R + gManga(K, P[0][0]) + gArticula(P[0]) + `<g transform="translate(${hx} ${hy}) rotate(${linterna.ang}) scale(1.35) translate(-76 -462)">${gLinterna}</g>` + gMano(K, P[0][1]); }
  return base + (pose === 'cruzado' ? gTorso(K) + R + L : L + gTorso(K) + R);
};

// ---------- MANOLO ----------
const BE = '#EADBC4', BE2 = '#C9B494', BEH = '#FFF6E8';
const mDefs = (K) => `<defs><radialGradient id="skA_${K}" cx="0.38" cy="0.3" r="0.85"><stop offset="0" stop-color="${BEH}"/><stop offset="0.65" stop-color="${BE}"/><stop offset="1" stop-color="${BE2}"/></radialGradient><linearGradient id="vs_${K}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3A3048"/><stop offset="0.5" stop-color="#5A4A70"/><stop offset="1" stop-color="#2E2638"/></linearGradient><linearGradient id="wg_${K}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4F6FF"/><stop offset="1" stop-color="#A8AEC4"/></linearGradient></defs>`;
const mCabeza = (K) => `<path d="M-86 10 Q-90 -96 0 -100 Q90 -96 86 10 Q84 110 0 132 Q-84 110 -86 10Z" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="6"/><ellipse cx="-34" cy="-50" rx="26" ry="12" fill="#FFFFFF" opacity="0.6" transform="rotate(-20 -34 -50)"/><ellipse cx="-34" cy="34" rx="9" ry="12" fill="#3A3048"/><ellipse cx="34" cy="34" rx="9" ry="12" fill="#3A3048"/><circle cx="-37" cy="30" r="3" fill="#FFFFFF"/><circle cx="31" cy="30" r="3" fill="#FFFFFF"/><path d="M-54 10 q16 -8 34 -2 M20 8 q18 -6 34 2" stroke="${BE2}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-4 56 q4 10 10 4" stroke="${BE2}" stroke-width="4" fill="none"/><path d="M-16 92 H16" stroke="#A88A6A" stroke-width="5" stroke-linecap="round"/><g transform="rotate(-12 0 -60)"><path d="M-100 -20 Q-112 -120 -10 -126 Q96 -132 104 -30 Q90 -44 76 -34 Q66 -60 40 -50 Q20 -74 -6 -56 Q-30 -78 -52 -52 Q-76 -66 -84 -36 Q-94 -40 -100 -20Z" fill="url(#wg_${K})" stroke="${OUT}" stroke-width="5"/><path d="M-70 -96 q20 -14 40 -4 M-10 -110 q24 -12 46 2 M40 -100 q20 -6 34 10" stroke="#FFFFFF" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-104 -24 q-14 30 4 46 M104 -32 q14 26 -2 44" stroke="url(#wg_${K})" stroke-width="14" fill="none" stroke-linecap="round"/></g>`;
export const manoloCabeza = (K, { vuelta: v = 0 } = {}) => { const S = mCabeza(K), a = S.indexOf('<ellipse cx="-34" cy="34"'), b = S.indexOf('<g transform="rotate(-12'); return mDefs(K) + S.slice(0, a) + gira(v, 18, S.slice(a, b)) + gira(v, 6, S.slice(b)); };
const joint = (K, [x, y], r = 16) => `<circle cx="${x}" cy="${y}" r="${r}" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="4"/>`;
const limb = (K, path, w = 40) => `<path d="${path}" stroke="${OUT}" stroke-width="${w + 12}" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="${path}" stroke="url(#skA_${K})" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>`;
const mTorso = (K) => `<rect x="-22" y="80" width="44" height="44" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="5"/><path d="M-86 128 Q-100 300 -70 450 L70 450 Q100 300 86 128 Q44 112 0 114 Q-44 112 -86 128Z" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="6"/><path d="M-62 150 Q-74 300 -52 440 L52 440 Q74 300 62 150 L24 150 L0 230 L-24 150Z" fill="url(#vs_${K})" stroke="${OUT}" stroke-width="5"/>${[270, 320, 370].map((y) => `<circle cx="0" cy="${y}" r="5" fill="#FFD23F" stroke="${OUT}" stroke-width="2"/>`).join('')}<path d="M-30 128 L-2 142 L-30 156Z M30 128 L2 142 L30 156Z" fill="#E8344A" stroke="${OUT}" stroke-width="4"/><circle cx="0" cy="142" r="7" fill="#B8203A" stroke="${OUT}" stroke-width="3"/><path d="M-70 450 L70 450 L62 480 L-62 480Z" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="5"/>`;
// piernas = [[rodilla, pie], [rodilla, pie]]: un paso con las mismas piezas
const PIES_M = [[[-40, 640], [-44, 800]], [[40, 640], [44, 800]]];
const mLegs = (K, [[a, b], [c, d]] = PIES_M) => limb(K, `M-34 470 L${a.join(' ')}`, 40) + limb(K, `M${a.join(' ')} L${b.join(' ')}`, 38) + limb(K, `M34 470 L${c.join(' ')}`, 40) + limb(K, `M${c.join(' ')} L${d.join(' ')}`, 38) + joint(K, a) + joint(K, c) + `<rect x="-120" y="806" width="240" height="24" rx="10" fill="#7A7A88" stroke="${OUT}" stroke-width="5"/><path d="M0 806 V780" stroke="#7A7A88" stroke-width="12"/>`;
const mArm = (K, [a, b, h]) => limb(K, `M${a[0]} ${a[1]} L${b[0]} ${b[1]}`, 34) + limb(K, `M${b[0]} ${b[1]} L${h[0]} ${h[1]}`, 30) + joint(K, a, 18) + joint(K, b, 14) + `<ellipse cx="${h[0]}" cy="${h[1]}" rx="18" ry="22" fill="url(#skA_${K})" stroke="${OUT}" stroke-width="4"/>`;
const ML = [[-86, 150], [-104, 280], [-100, 400]];
export const BRAZOS_MANOLO = {
  normal: [ML, [[86, 150], [104, 280], [100, 400]]], saluda: [ML, [[86, 150], [150, 70], [160, -30]]], manos: [[[-86, 150], [-130, 260], [-150, 340]], [[86, 150], [130, 260], [150, 340]]],
  senala: [ML, [[86, 150], [170, 170], [250, 150]]], cruzado: [[[-86, 150], [-60, 286], [50, 300]], [[86, 150], [60, 298], [-50, 312]]], menton: [ML, [[86, 150], [90, 260], [10, 120]]],
  // poses nuevas
  acecha: [[[-86, 150], [-190, 190], [-172, 300]], [[86, 150], [190, 190], [172, 300]]],
  garra: [[[-86, 150], [-176, 90], [-150, -20]], [[86, 150], [176, 90], [150, -20]]],
};
export const manoloCuerpo = (K, pose = 'normal', piernas) => {
  const P = Array.isArray(pose) ? pose : BRAZOS_MANOLO[pose]; const L = mArm(K, P[0]), R = mArm(K, P[1]);
  return mDefs(K) + mLegs(K, piernas) + (pose === 'cruzado' ? mTorso(K) + R + L : L + mTorso(K) + R);
};

// ---------- componentes ----------
// (x,y) = centro de la cabeza en pantalla; escala 1 = 1010 px de alto. Dibujan <g>: van dentro de un <svg>.
const H = ({ s, ...p }) => <g {...p} dangerouslySetInnerHTML={{ __html: s }} />;
// sombra = {lado, modo, color, op}: capa de luz del plano (sombras.jsx), encima del dibujo y recortada a él.
const Figura = ({ id, quien, x, y, escala, giro = 0, giroCabeza = 0, cuerpo, cabeza, luz, sombra, pose }) => {
  const C = <H s={cuerpo} />, K = <H s={cabeza} />;
  return <g transform={`translate(${x} ${y}) rotate(${giro}) scale(${escala})`}>
    <g filter={luz ? `url(#${luz})` : undefined} style={{ isolation: 'isolate' }}>
      <g transform="translate(0 40)">{C}{sombra ? <Sombreado id={id} quien={quien} parte="cuerpo" pose={pose} silueta={C} {...sombra} /> : null}</g>
      <g transform={`rotate(${giroCabeza} 0 110)`}>{K}{sombra ? <Sombreado id={id} quien={quien} parte="cara" silueta={K} {...sombra} /> : null}</g>
    </g>
  </g>;
};
export const Nico = ({ id, exp, pose, parpadeo, mirada, boca, cejas, vuelta, nariz, extra, deEspaldas, ...r }) => (
  <Figura id={id} quien="nico" pose={pose} {...r} cuerpo={deEspaldas ? nicoCuerpoEspalda(id, pose) : nicoCuerpo(id, pose)} cabeza={deEspaldas ? nicoCabezaEspalda(`${id}h`) : nicoCabeza(`${id}h`, exp, { parpadeo, mirada, boca, cejas, vuelta, nariz, extra })} />
);
export const DonRamiro = ({ id, exp, pose, parpadeo, mirada, boca, cejas, vuelta, linterna, ...r }) => (
  <Figura id={id} quien="ramiro" pose={pose} {...r} cuerpo={ramiroCuerpo(id, pose, linterna)} cabeza={ramiroCabeza(`${id}h`, exp, { parpadeo, mirada, boca, cejas, vuelta })} />
);
// Manolo no parpadea ni cambia de cara.
export const Manolo = ({ id, pose, piernas, vuelta, ...r }) => <Figura id={id} quien="manolo" pose={pose} {...r} cuerpo={manoloCuerpo(id, pose, piernas)} cabeza={manoloCabeza(`${id}h`, { vuelta })} />;
