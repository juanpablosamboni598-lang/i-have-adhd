// Esqueleto común: resuelve poses, mangas, perneras, zapatos y orden de capas según el giro.
import React from 'react';
import { K, huesos, miembro, suave, recta, lerp, enFin, enIni, cinta, circ } from './geo.js';
import { Vol, Linea, Contorno, Plano, Recorte, Giro, Arroja, useLuz } from './luz.jsx';
import { Mano } from './manos.jsx';

export const REPOSO = {
  torso: 0, sube: 0,
  izq: { hombro: 9, codo: -9, mano: 0, tipo: 'relajada' }, der: { hombro: 9, codo: -9, mano: 0, tipo: 'relajada' },
  piernaIzq: { cadera: 4, rodilla: -2, pie: -0.5 }, piernaDer: { cadera: 4, rodilla: -2, pie: 0.5 },
};
export const pose = (p = {}) => ({ ...REPOSO, ...p, izq: { ...REPOSO.izq, ...p.izq }, der: { ...REPOSO.der, ...p.der }, piernaIzq: { ...REPOSO.piernaIzq, ...p.piernaIzq }, piernaDer: { ...REPOSO.piernaDer, ...p.piernaDer } });

// Resuelve un brazo o pierna: devuelve miembro + ángulo final. perfil: + es hacia delante para los dos lados.
export const resuelve = (A, lado, p, L1, L2, w) => { const h = huesos(A, lado, { hombro: p.hombro ?? p.cadera, codo: p.codo ?? p.rodilla, esc: p.esc }, L1, L2); return { ...miembro(h.A, h.B, h.C, w), ang: h.ang, lado }; };

// Pliegues del doblez: cuñas de tela + línea fina
export const Pliegues = ({ m, w = 2 }) => m.pliegues.length === 0 ? null : <g>
  {m.pliegues.map((p, i) => <g key={i}>{i !== 1 && <path d={cinta(p, (t) => 5 * Math.sin(Math.PI * (0.15 + 0.85 * t)) * m.q + 0.3)} fill={useLuz().linea} opacity=".3" />}<Linea d={suave(p, false)} w={w} op={0.35 + 0.5 * m.q} /></g>)}
</g>;

// Contorno interior de un miembro que va sobre el cuerpo: no cierra en el hombro
export const Bordes = ({ m, w, desde = [1, 1] }) => <g>
  <Linea d={suave(m.izq.slice(Math.max(m.tapa[0], desde[0])), false)} w={w} /><Linea d={suave(m.der.slice(Math.max(m.tapa[1], desde[1])), false)} w={w} />
</g>;

// Puño: banda al final de la manga, un poco más ancha o más estrecha que la tela
export const banda = (m, w, alto, abre = 1, sale = 0) => suave([[...enFin(m, w, 1, alto), 0.9], [...enFin(m, w * abre, 1, -sale), 0.9], enFin(m, w * abre, 0, -sale - 3), [...enFin(m, w * abre, -1, -sale), 0.9], [...enFin(m, w, -1, alto), 0.9], enFin(m, w, 0, alto - 4)]);
export const puntos = enFin;

const LADO = [[-20, -30], [17, -30], [21, -9], [40, 3], [58, 13], [64, 25], [62, 37, 0.7], [28, 38], [-22, 38, 0.7], [-27, 16], [-23, -8]];
const FRENTE = [[-19, -30], [19, -30], [22, -9], [25, 3], [29, 13], [31, 25], [28, 37, 0.7], [0, 39], [-28, 37, 0.7], [-31, 22], [-23, -8]];
export const zapatoForma = (pie, clave) => { const k = clave || [FRENTE, LADO]; return k[0].map((p, i) => p.map((v, j) => lerp(v, k[1][i][j], Math.min(1, Math.abs(pie))))); };

export { K, suave, recta, cinta, circ, enFin, enIni, Vol, Linea, Contorno, Plano, Recorte, Giro, Arroja, Mano, useLuz, lerp };
