// Base de la utilería: el mismo trazo del elenco (contorno gordo, una sombra dura, filo de luz) y rótulos dibujados.
import React, { useId } from 'react';
import { Luz, crearLuz, useLuz, mult, Vol, Recorte, Plano, Linea, Contorno, Arroja } from '../../elenco/src/luz.jsx';
import { suave, recta, circ, cinta, lerp, lim } from '../../elenco/src/geo.js';
import G from './glifos.json';
export { Luz, crearLuz, useLuz, mult, Vol, Recorte, Plano, Linea, Contorno, Arroja, suave, recta, circ, cinta, lerp, lim };
export const LATON = '#D9A441', LATON2 = '#9A6A2C', AMARILLO = '#F4C93E', PAPEL = '#F3E8CF', MADERA = '#A8683C';
export const caja = (x, y, w, h, r = 6) => `M${x + r} ${y}H${x + w - r}Q${x + w} ${y} ${x + w} ${y + r}V${y + h - r}Q${x + w} ${y + h} ${x + w - r} ${y + h}H${x + r}Q${x} ${y + h} ${x} ${y + h - r}V${y + r}Q${x} ${y} ${x + r} ${y}Z`;
export const azar = (i, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
export const useIdent = () => 'o' + useId().replace(/\W/g, '');
// Rótulo dibujado letra a letra (contornos de letras libres, OFL). alto = altura de las mayúsculas. baile = desorden a mano. n = letras visibles.
export const anchoRotulo = (t, alto, fuente = 'cartel', esp = 0) => { const F = G[fuente], k = alto / F.M; return [...String(t)].reduce((a, c) => a + ((F.g[c] || F.g[' '])[0] + esp * F.M) * k, 0) - esp * alto; };
export const Rotulo = ({ x = 0, y = 0, t, alto = 40, fuente = 'cartel', color = '#2A1B3D', ancla = 'm', baile = 0, esp = 0, max, n = 999, trazo = 0, trazoColor, op = 1, crudo }) => {
  const l = useLuz(), F = G[fuente], w0 = anchoRotulo(t, alto, fuente, esp), q = max && w0 > max ? max / w0 : 1, k = (alto / F.M) * q; let cx = x - (ancla === 'm' ? (w0 * q) / 2 : ancla === 'f' ? w0 * q : 0);
  return <g fill={crudo ? color : l.c(color)} opacity={op} stroke={trazo ? trazoColor || color : 'none'} strokeWidth={trazo / k} strokeLinejoin="round">{[...String(t)].slice(0, n).map((c, i) => { const [w, d] = F.g[c] || F.g[' '], X = cx; cx += (w + esp * F.M) * k; return d ? <path key={i} d={d} transform={`translate(${X} ${y + (azar(i, 3) - 0.5) * baile * alto * 0.12}) rotate(${(azar(i, 7) - 0.5) * baile * 7}) scale(${k})`} /> : null; })}</g>;
};
// Texto en varias líneas, centrado en y
export const Texto = ({ x = 0, y = 0, t, alto, salto = 1.6, ...r }) => { const L = String(t).split('\n'); return <g>{L.map((s, i) => <Rotulo key={i} x={x} y={y + alto / 2 + (i - (L.length - 1) / 2) * alto * salto} t={s} alto={alto} {...r} />)}</g>; };
export const partir = (t, max) => { const o = ['']; for (const p of t.split(' ')) { if ((o[o.length - 1] + ' ' + p).trim().length > max) o.push(p); else o[o.length - 1] = (o[o.length - 1] + ' ' + p).trim(); } return o.filter(Boolean).join('\n'); };
// Pieza corriente: contorno + volumen
export const Pieza = ({ d, fill, s = 7, w = 5, fino = 2.4, borde = 2.5, children, ...r }) => <g>{w ? <Contorno ds={[d]} w={w} /> : null}<Vol d={d} fill={fill} s={s} fino={fino} borde={borde} {...r}>{children}</Vol></g>;
