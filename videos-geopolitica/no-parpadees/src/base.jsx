// Todo lo compartido viene de ../../prueba-estilo/src (no se copia). Aquí se registran los fondos nuevos, las letras de tiza que faltaban, las poses y los objetos.
import React from 'react';
import { G, CAM } from '../../prueba-estilo/src/Fondo';
import { G as LETRAS } from '../../prueba-estilo/src/Cinta';
import { camara } from '../../prueba-estilo/src/mundo';
import { trazo } from '../../prueba-estilo/src/mano';
import { OUT, COLOR } from '../../prueba-estilo/src/personajes';
import { VIOLETA } from '../../prueba-estilo/src/sombras';
import l1d from './pintura/g1_luz_dia.png'; import h1d from './pintura/g1_haz_dia.png';
import f39 from './pintura/g3_fondo9.png'; import l39 from './pintura/g3_luz9.png'; import h39 from './pintura/g3_haz9.png'; import f38 from './pintura/g3_fondo8.png'; import l38 from './pintura/g3_luz8.png'; import h38 from './pintura/g3_haz8.png';
import f5 from './pintura/g5_fondo.png'; import l5 from './pintura/g5_luz.png'; import h5 from './pintura/g5_haz.png';
import f6 from './pintura/g6_fondo.png'; import m6 from './pintura/g6_medio.png'; import l6 from './pintura/g6_luz.png'; import h6 from './pintura/g6_haz.png';
import f7 from './pintura/g7_fondo.png'; import l7 from './pintura/g7_luz.png'; import h7 from './pintura/g7_haz.png';
import f9 from './pintura/g9_fondo.png'; import m9 from './pintura/g9_medio.png'; import l9 from './pintura/g9_luz.png'; import h9 from './pintura/g9_haz.png';

// ---------- fondos (mismas cámaras que pintar.py) ----------
const LADO = { x: 2.5, h: 1.45, z: -0.5, f: 1060, vy: 810, yaw: -43 };
Object.assign(CAM, { g5: camara({ x: -0.36, h: 1.5, z: 0, f: 1120, vy: 800, yaw: 6 }), g6: camara(LADO), g9: camara(LADO), g7: camara({ x: 2.45, h: 1.4, z: 1.7, f: 1250, vy: 820, yaw: -36 }) });
G.g1.luces.dia = [l1d, h1d]; G.g3.luces[9] = [l39, h39, f39]; G.g3.luces[8] = [l38, h38, f38];
Object.assign(G, { g5: { f: f5, luces: { noche: [l5, h5] } }, g6: { f: f6, m: m6, luces: { noche: [l6, h6] } }, g7: { f: f7, luces: { noche: [l7, h7] } }, g9: { f: f9, m: m9, luces: { dia: [l9, h9] } } });

// ---------- letras de tiza nuevas (misma caja de 1 de alto) ----------
const panza = [[.46, .5], [.24, .42], [.03, .7], [.2, 1], [.45, .78]];
Object.assign(LETRAS, {
  '÷': [.52, [[.02, .56], [.5, .54]], [[.25, .3], [.27, .33]], [[.25, .77], [.27, .8]]], '?': [.54, [[.03, .22], [.2, .02], [.48, .08], [.5, .34], [.28, .52], [.27, .73]], [[.26, .95], [.28, .98]]], ':': [.08, [[.04, .38], [.05, .41]], [[.04, .82], [.05, .85]]],
  p: [.5, [[.04, .44], [.07, .9], [.05, 1.4]], [[.06, .58], [.26, .42], [.46, .62], [.3, .96], [.07, .9]]], a: [.54, panza, [[.47, .44], [.46, .8], [.54, 1]]], r: [.36, [[.04, .44], [.07, .7], [.06, 1]], [[.07, .66], [.2, .46], [.36, .47]]],
  d: [.52, panza, [[.48, .02], [.46, .7], [.51, 1]]], e: [.48, [[.05, .72], [.45, .67], [.36, .44], [.1, .5], [.04, .78], [.2, 1], [.46, .92]]], o: [.5, [[.28, .43], [.06, .6], [.07, .88], [.27, 1], [.46, .84], [.44, .55], [.24, .43]]], s: [.4, [[.36, .48], [.16, .42], [.06, .56], [.22, .7], [.36, .84], [.2, 1], [.02, .93]]],
  A: [.62, [[.02, 1], [.3, .02]], [[.3, .02], [.6, 1]], [[.12, .66], [.5, .64]]], B: [.5, [[.05, .02], [.06, 1]], [[.05, .04], [.4, .1], [.36, .42], [.07, .48]], [[.07, .48], [.48, .56], [.42, .96], [.05, .99]]], R: [.5, [[.05, .02], [.06, 1]], [[.05, .04], [.42, .1], [.38, .46], [.07, .5]], [[.2, .5], [.5, 1]]],
  I: [.08, [[.04, .02], [.05, 1]]], M: [.68, [[.04, 1], [.08, .02]], [[.08, .02], [.34, .6]], [[.34, .6], [.6, .02]], [[.6, .02], [.65, 1]]], O: [.66, [[.36, .02], [.1, .16], [.03, .52], [.14, .9], [.38, .98], [.6, .8], [.63, .4], [.48, .08], [.3, .03]]], S: [.5, [[.46, .1], [.24, .01], [.06, .2], [.24, .46], [.48, .7], [.3, .98], [.03, .9]]],
});

// ---------- cuentas ----------
export const lim = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
// punto del cuerpo de una figura {x, y, escala, giro} -> pantalla, y al revés
export const aPant = ({ x, y, escala: e, giro = 0 }, [X, Y]) => { const g = (giro * Math.PI) / 180; return [x + e * (X * Math.cos(g) - (Y + 40) * Math.sin(g)), y + e * (X * Math.sin(g) + (Y + 40) * Math.cos(g))]; };
export const aLocal = ({ x, y, escala: e, giro = 0 }, [X, Y]) => { const g = (giro * Math.PI) / 180, u = (X - x) / e, v = (Y - y) / e; return [u * Math.cos(g) + v * Math.sin(g), -u * Math.sin(g) + v * Math.cos(g) - 40]; };

// ---------- caras de Nico: solo combinaciones de sus piezas ----------
const grande = (k, x, y, s) => `<g transform="translate(${x} ${y}) scale(${k}) translate(0 -92)">${s}</g>`;
const ABIERTA = `<ellipse cx="0" cy="92" rx="15" ry="19" fill="#5A1A2A" stroke="${OUT}" stroke-width="4"/><ellipse cx="0" cy="102" rx="8" ry="5" fill="#FF7E93"/>`;
export const CARAS = {
  idea: { exp: 'normal', cejas: ['normal', 'alto'], boca: 'chueca', mirada: [8, -5] },
  guino: (izq, der) => ({ exp: 'normal', cejas: [izq > 0.5 ? 'enojado' : 'alto', der > 0.5 ? 'enojado' : 'alto'], boca: 'chueca', parpadeo: [izq, der], mirada: [0, 1] }),
  pica: (bizco = 1) => ({ exp: 'normal', cejas: ['alto', 'triste'], mirada: [[12 * bizco, 3 + 5 * bizco], [-12 * bizco, 3 + 5 * bizco]], boca: 'ondulada' }),
  aguanta: (t = 1) => ({ exp: 'preocupado', cejas: ['triste', 'triste'], mirada: [[9, 6], [-9, 6]], parpadeo: 0.3 + 0.3 * t, boca: grande(1 + 0.2 * t, 0, 94, ABIERTA) }),
  estornudo: { exp: 'enojado', parpadeo: 1, boca: grande(1.55, 0, 98, ABIERTA) },
  perplejo: { exp: 'normal', cejas: ['normal', 'alto'], boca: grande(0.62, 0, 92, ABIERTA) },
};

// ---------- objetos ----------
// El pañuelo: cuelga del pellizco (0,0). Blanco crema, dobladillo fino y sombra violeta de borde duro. ondea −1…1 lo mueve de lado.
const TELA = 'M-13 -27 Q-2 -40 15 -26 Q22 -10 17 2 C36 36 74 78 96 126 Q74 128 56 116 Q48 146 30 164 Q14 152 2 134 Q-14 158 -36 170 Q-46 148 -48 120 Q-68 134 -92 132 C-72 84 -36 40 -15 2 Q-20 -12 -13 -27Z';
export const Panuelo = ({ x = 0, y = 0, e = 1, giro = 0, ondea = 0, sombra = VIOLETA.dia, id = 'pn' }) => <g transform={`translate(${x} ${y}) rotate(${giro}) skewX(${-ondea * 16}) scale(${e})`}>
  <defs><clipPath id={`${id}c`}><path d={TELA} /></clipPath></defs>
  <path d={TELA} fill="#FFFBF0" stroke={OUT} strokeWidth="6" strokeLinejoin="round" />
  <g clipPath={`url(#${id}c)`}><path d="M12 -30 C16 30 30 80 26 180 L120 180 L120 60Z" fill={sombra} opacity="0.55" style={{ mixBlendMode: 'multiply' }} /><path d="M-10 0 C-22 50 -52 92 -50 126 L-36 178 L-26 170 C-34 110 -14 60 -4 4Z" fill={sombra} opacity="0.5" style={{ mixBlendMode: 'multiply' }} />
    <path d="M-82 122 Q-66 122 -46 108 L-34 156 Q-14 144 2 120 Q14 138 28 150 Q44 132 54 104 Q70 116 88 116" stroke="#CDBFA6" strokeWidth="3" fill="none" strokeDasharray="9 6" /></g>
  <path d="M2 6 Q-4 70 2 128 M10 4 Q36 60 54 112 M-8 6 Q-38 66 -48 116" stroke={OUT} strokeWidth="3.4" fill="none" strokeLinecap="round" opacity="0.8" /><path d="M-12 -10 Q2 -4 16 -10" stroke={OUT} strokeWidth="4" fill="none" strokeLinecap="round" />
</g>;
// Mano de Nico por delante del objeto: la misma elipse del diseño (22×24) y su manga
export const ManoNico = ({ x, y, e, giro = 0, color = COLOR.NICO }) => <g transform={`translate(${x} ${y}) rotate(${giro}) scale(${e})`}><ellipse rx="22" ry="24" fill={color.SK[1]} stroke={OUT} strokeWidth="5" /><path d="M-14 -8 Q-8 -18 6 -17" stroke={color.SK[0]} strokeWidth="6" fill="none" strokeLinecap="round" /><path d="M2 21 Q22 12 18 -10 Q10 10 -8 19Z" fill={VIOLETA.dia} style={{ mixBlendMode: 'multiply' }} /></g>;
// Rayitas de golpe o de temblor: líneas cortas a mano alrededor de un punto. t 0…1 (0 = nada)
export const Rayitas = ({ x, y, r = 60, l = 40, n = 5, desde = -150, hasta = -30, t = 1, g = 9, color = OUT }) => (t <= 0 ? null : <g>{Array.from({ length: n }, (_, i) => { const a = ((desde + ((hasta - desde) * i) / Math.max(1, n - 1)) * Math.PI) / 180, r0 = r * (0.8 + 0.4 * t), L = l * (i % 2 ? 0.7 : 1) * Math.min(1, t * 1.6); return <path key={i} d={trazo([[x + Math.cos(a) * r0, y + Math.sin(a) * r0], [x + Math.cos(a) * (r0 + L), y + Math.sin(a) * (r0 + L)]], g, i + 2, { amp: 1, punta: 12 })} fill={color} />; })}</g>);
// Soplo del estornudo: nubes con contorno que salen de la boca hacia cámara, rayas y gotas. t 0…1
const NUBES = [[-150, 210, 74], [-40, 290, 96], [96, 250, 88], [196, 150, 62], [-236, 120, 50], [30, 150, 78]];
export const Soplo = ({ x, y, t = 1, e = 1 }) => { if (t <= 0) return null; const k = 1 - (1 - lim(t * 1.5)) ** 3, f = 1 - 0.75 * lim((t - 0.55) / 0.45) ** 2; const P = NUBES.map(([a, b, r]) => [a * k, b * k, r * (0.3 + 0.7 * k) * f]);
  return <g transform={`translate(${x} ${y}) scale(${e})`}>
    {Array.from({ length: 13 }, (_, i) => { const a = ((-14 + i * 17.3) * Math.PI) / 180, r0 = 150 + 210 * k + (i % 3) * 26, r1 = r0 + 90 + (i % 2) * 70; return <path key={i} d={trazo([[Math.cos(a) * r0, Math.sin(a) * r0], [Math.cos(a) * r1, Math.sin(a) * r1]], 13, i, { amp: 2, punta: 60 })} fill="#FFF7E6" opacity={f} />; })}
    {P.map(([a, b, r], i) => <circle key={i} cx={a} cy={b} r={r + 6} fill={OUT} />)}{P.map(([a, b, r], i) => <circle key={`b${i}`} cx={a} cy={b} r={r} fill="#C9C2DC" />)}{P.map(([a, b, r], i) => <circle key={`c${i}`} cx={a - r * 0.1} cy={b - r * 0.12} r={r * 0.86} fill="#F6F0E4" />)}
    {[[-210, 300], [-90, 420], [70, 430], [220, 300], [290, 170], [-300, 190]].map(([a, b], i) => { const an = (Math.atan2(b, a) * 180) / Math.PI + 90; return <path key={`g${i}`} d="M0 -17 Q11 4 6 12 Q0 18 -6 12 Q-11 4 0 -17Z" transform={`translate(${a * k * 1.06} ${b * k * 1.06}) rotate(${an + 180}) scale(${1.5 * f})`} fill="#8FD8FF" stroke={OUT} strokeWidth="3.4" />; })}
  </g>; };
// Motita de polvo: una bolita de pelusa con sombra
export const Mota = ({ x, y, e = 1, giro = 0 }) => <g transform={`translate(${x} ${y}) rotate(${giro}) scale(${e})`}>{[[-9, 3, 9], [6, -5, 11], [9, 7, 8], [-2, 8, 9], [-4, -7, 8]].map(([a, b, r], i) => <circle key={i} cx={a} cy={b} r={r + 3} fill={OUT} />)}{[[-9, 3, 9], [6, -5, 11], [9, 7, 8], [-2, 8, 9], [-4, -7, 8]].map(([a, b, r], i) => <circle key={`c${i}`} cx={a} cy={b} r={r} fill={i === 2 || i === 3 ? '#C6BCD0' : '#EFE6D8'} />)}<path d="M-17 -8 q-9 -6 -7 -14 M15 -14 q4 -9 13 -8 M17 12 q9 2 11 10" stroke={OUT} strokeWidth="3" fill="none" strokeLinecap="round" /></g>;
