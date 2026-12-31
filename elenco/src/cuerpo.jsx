// Esqueleto común: resuelve poses, mangas, perneras, zapatos y orden de capas según el giro.
import React from 'react';
import { K, huesos, miembro, suave, recta, lerp, lim, mezcla, enFin, enIni, cinta, circ } from './geo.js';
import { Vol, Linea, Contorno, Plano, Recorte, Giro, Arroja, useLuz } from './luz.jsx';
import { Mano } from './manos.jsx';

export const REPOSO = {
  torso: 0, sube: 0,
  izq: { hombro: 9, codo: -9, mano: 0, tipo: 'relajada' }, der: { hombro: 9, codo: -9, mano: 0, tipo: 'relajada' },
  piernaIzq: { cadera: 4, rodilla: -2, pie: -0.5 }, piernaDer: { cadera: 4, rodilla: -2, pie: 0.5 },
};
export const pose = (p = {}) => ({ ...REPOSO, ...p, izq: { ...REPOSO.izq, ...p.izq }, der: { ...REPOSO.der, ...p.der }, piernaIzq: { ...REPOSO.piernaIzq, ...p.piernaIzq }, piernaDer: { ...REPOSO.piernaDer, ...p.piernaDer } });

// Resuelve un brazo o pierna: devuelve miembro + ángulo final. perfil: + es hacia delante para los dos lados.
export const resuelve = (A, lado, p, L1, L2, w) => { const h = huesos(A, lado, { hombro: p.hombro ?? p.cadera, codo: p.codo ?? p.rodilla, esc: p.esc }, L1, L2); return { ...miembro(h.A, h.B, h.C, w, p.pliega), ang: h.ang, lado }; };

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

// Tela del miembro: una pieza normal, o dos superpuestas cuando el doblez es muy cerrado (`pliega` en la pose)
export const Tela = ({ m, fill, s, borde, W, F, pliegues = true }) => { const o = m.dos; return !o ? <g><Vol d={m.d} fill={fill} s={s} borde={borde} />{pliegues && <Pliegues m={m} w={F} />}</g> : <g>
  <Vol d={o.d1} fill={fill} s={s} borde={borde} encima={<Arroja d={o.d2} dist={9} />} />{o.pl1.map((p, i) => <Linea key={i} d={suave(p, false)} w={F} op={0.7} />)}
  <Linea d={o.l1} w={W} /><Vol d={o.d2} fill={fill} s={s} borde={borde} />{o.pl2.map((p, i) => <Linea key={i} d={suave(p, false)} w={F} op={0.8} />)}<Linea d={o.l2} w={W} /></g>; };

/* ---- Giro continuo ---- Entre perfil y espalda los brazos y piernas cambian de nombre a los 118 grados:
izq y der siguen siendo el lado de la PANTALLA, así que el que estaba cerca pasa a ser el derecho. */
export const lugar = (k, g, es) => { // k = {izq:[...5], der:[...5]}, es = 'izq' | 'der'
  if (g <= 90 || g >= 180) return K(g, k[es]);
  const cerca = k.izq[2][0], lejos = k.der[2][0], y2 = k[es][2][1], y4 = k[es][4][1], a = (g - 90) / 28, b = Math.sin(((g - 118) / 62) * Math.PI / 2);
  if (g < 118) return [es === 'izq' ? cerca + 16 * a : lejos - 34 * a, y2];
  return [lerp(es === 'izq' ? lejos - 34 : cerca + 16, k[es][4][0], b), lerp(y2, y4, b)];
};
export const ladoIzq = (g) => (g <= 54 ? -1 : g < 66 ? lerp(-1, 1, (g - 54) / 12) : g < 118 ? 1 : -1);
export const pies = (g, izq, der) => { if (g > 54 && g < 66) { const t = (g - 54) / 12; return [lerp(K(54, izq), 1, t), lerp(K(54, der), 1, t)]; } if (g >= 66 && g < 118) return [1, 1]; if (g >= 118 && g < 180) { const t = (g - 118) / 62; return [lerp(0.8, izq[4], t), lerp(0.8, der[4], t)]; } return [K(g, izq), K(g, der)]; };
export const giroCuello = (g) => (g <= 90 ? g : g < 118 ? 90 + (g - 90) * 0.8 : Math.max(135, g));

/* ---- Vida ---- respira -1..1 (pecho y hombros), hombros = px que sube el hombro derecho de la pantalla y baja el izquierdo.
Con 0 devuelve los mismos puntos: el diseño quieto no cambia. */
export const vivo = (pts, r = 0, h = 0) => (!r && !h ? pts : pts.map(([x, y, e]) => { const k = lim((-y - 40) / 210, 0, 1); return [x * (1 + 0.017 * r * k), y - 3.4 * r * k - h * k * lim(x / 80, -1, 1), e]; }));
export const ladea = (p, r = 0, h = 0, c = 0) => { if (!r && !h && !c) return p; const [q] = vivo([p], r, h); return [q[0], q[1] - (p[1] > -40 ? c * lim(p[0] / 40, -1, 1) : 0)]; };

const LADO = [[-20, -30], [17, -30], [21, -9], [40, 3], [58, 13], [64, 25], [62, 37, 0.7], [28, 38], [-22, 38, 0.7], [-27, 16], [-23, -8]];
const FRENTE = [[-19, -30], [19, -30], [22, -9], [25, 3], [29, 13], [31, 25], [28, 37, 0.7], [0, 39], [-28, 37, 0.7], [-31, 22], [-23, -8]];
export const zapatoForma = (pie, clave) => { const k = clave || [FRENTE, LADO]; return k[0].map((p, i) => p.map((v, j) => lerp(v, k[1][i][j], Math.min(1, Math.abs(pie))))); };

export { mezcla, lim };
export { K, suave, recta, cinta, circ, enFin, enIni, Vol, Linea, Contorno, Plano, Recorte, Giro, Arroja, Mano, useLuz, lerp };
