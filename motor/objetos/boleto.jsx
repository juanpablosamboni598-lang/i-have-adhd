// El boleto amarillo. Lienzo propio 300×130 con el centro en 0,0. La línea de corte va en x = 0.
import React from 'react';
import { Pieza, Contorno, Vol, Linea, Plano, Rotulo, Recorte, recta, suave, circ, cinta, useLuz, AMARILLO, azar } from './base.jsx';
const dientes = (x, y0, y1, d) => { const n = 6, h = (y1 - y0) / n, o = []; for (let i = 0; i < n; i++) o.push([x, y0 + i * h], [x + d, y0 + (i + 0.5) * h]); return [...o, [x, y1]]; };
const corte = (s) => [[0, -65], [5, -50], [-4, -36], [4, -20], [-5, -4], [4, 12], [-4, 28], [5, 44], [0, 65]].map(([x, y]) => [x * s, y]);
const IZQ = (r) => recta([...dientes(-150, -65, 65, 9).reverse(), ...(r ? corte(1) : [[0, -65], [0, 65]])]), DER = (r) => recta([...dientes(150, -65, 65, -9), ...(r ? corte(1) : [[0, -65], [0, 65]]).reverse()]), TODO = recta([...dientes(-150, -65, 65, 9).reverse(), ...dientes(150, -65, 65, -9)]);
const Cara = ({ reverso, resta, n, polvo, zapato, cafe, arrugas }) => { const l = useLuz(), t = '#8E4A22'; return <g>
  {!reverso && <g><Linea d="M-134 -52H134V52H-134Z" w={2.6} color={t} op={0.75} /><Rotulo t="MUSEO" x={-68} y={-14} alto={25} color={t} max={106} /><Rotulo t="ADMITE UNO" x={-68} y={12} alto={13} color={t} max={104} /><Rotulo t={'Nº ' + n} x={-68} y={39} alto={16} color="#B23A34" fuente="placa" />
    <Rotulo t="BOLETO" x={70} y={-14} alto={22} color={t} max={106} /><path d={`M70 -4C44 -4 32 16 32 16S44 36 70 36 108 16 108 16 96 -4 70 -4Z`} fill="none" stroke={l.c(t)} strokeWidth="3" /><circle cx="70" cy="16" r="10" fill={l.c(t)} /></g>}
  {reverso && <g>{[-34, -14, 6, 26, 46].map((y) => <Linea key={y} d={`M-130 ${y}H130`} w={1.4} color="#C99A2E" op={0.6} />)}</g>}
  {resta > 0 && <Resta t={resta} />}
  {arrugas > 0 && <g opacity={arrugas}><Linea d="M-150 -20L-90 -6L-60 -40L-20 -65M-90 -6L-104 65M40 65L60 8L110 -10L150 -34M60 8L30 -65" w={1.8} color="#B8862A" /><path d="M-90 -6L-60 -40L-20 -65H-120ZM60 8L110 -10L150 -34V20Z" fill={l.c('#FFE58A')} opacity=".55" /><path d="M-90 -6L-104 65H-30ZM60 8L40 65H120Z" fill={l.c('#B07A24')} opacity=".28" /></g>}
  {polvo > 0 && <g opacity={polvo}><path d={suave([[-150, -30], [-110, -50], [-40, -44], [-10, -58], [30, -40], [20, -20], [-50, -24], [-100, -10]])} fill={l.c('#8A7B78')} opacity=".6" />{[...Array(22)].map((_, i) => <circle key={i} cx={-140 + azar(i) * 190} cy={-60 + azar(i, 4) * 60} r={1.4 + azar(i, 8) * 2.6} fill={l.c('#6E6068')} opacity=".6" />)}</g>}
  {zapato > 0 && <g opacity={zapato * 0.62} transform="translate(66 6) rotate(-16)" fill={l.c('#5A4350')}><path d={suave([[-60, -24], [-20, -32], [30, -30], [64, -14], [64, 12], [30, 26], [-20, 24], [-60, 20]])} opacity=".35" />{[-46, -28, -10, 8, 26, 44].map((x) => <path key={x} d={`M${x} -22l8 0l-4 42h-8Z`} />)}<path d={suave([[-112, -20], [-82, -22], [-76, 0], [-82, 20], [-112, 16]])} opacity=".8" /></g>}
  {cafe > 0 && <g opacity={cafe} fill="none" stroke={l.c('#6E3D20')}><path d={circ(-56, 6, 44, 42)} strokeWidth="7" opacity=".75" strokeDasharray="190 12 60 6" /><path d={circ(-56, 6, 40, 38)} strokeWidth="3" opacity=".5" /><path d="M-20 34q14 8 10 20" strokeWidth="6" strokeLinecap="round" opacity=".7" /></g>}
</g>; };
export const Resta = ({ t = 1, x = 0, y = 0 }) => { const n = Math.round(t * 5); return <g transform={`translate(${x} ${y}) rotate(-4)`}>{['3', '−', '1', '=', '2'].slice(0, n).map((c, i) => <Rotulo key={i} t={c} fuente="mano" x={-96 + i * 48} y={22} alto={48} color="#3A3468" baile={1} />)}</g>; };
/* lado: 'entero' | 'izq' | 'der' · corte 0…1 separa las dos mitades (animación del torniquete) · marcas 0…1: polvo, zapato, cafe, resta (va por detrás: reverso) · arrugas · fino = sin contorno gordo */
export const Boleto = ({ lado = 'entero', corte: k = 0, reverso = false, polvo = 0, zapato = 0, cafe = 0, resta = 0, arrugas = 0, numero = '0412', linea = 1, fino = false }) => {
  const c = { reverso, resta, n: numero, polvo, zapato, cafe, arrugas }, w = fino ? 1.5 : 6, P = (d, k2) => <g key={k2}><Contorno ds={[d]} w={w} /><Vol d={d} fill={reverso ? '#F6DC86' : AMARILLO} s={5} borde={2.5} encima={null}><Cara {...c} /></Vol></g>;
  if (lado === 'entero' && k <= 0) return <g>{P(TODO)}{linea > 0 && <Linea d="M0 -62V62" w={4} color="#8E4A22" op={0.95 * linea} />}{linea > 0 && [...Array(8)].map((_, i) => <path key={i} d={`M-3 ${-58 + i * 16}h6v6h-6Z`} fill="#F9E49A" />)}{linea > 0 && <g transform="translate(0 -65)"><path d="M-7 -4L0 6L7 -4Z" fill="#8E4A22" /></g>}</g>;
  return <g>{lado !== 'der' && <g transform={`translate(${-k * 26} ${k * 4}) rotate(${-k * 7})`}>{P(IZQ(1), 'i')}</g>}{lado !== 'izq' && <g transform={`translate(${k * 30} ${k * k * 130}) rotate(${k * 26})`}>{P(DER(1), 'd')}</g>}</g>;
};
// El medio boleto que asoma de la cinta de la gorra o del bolsillo de Manolo (parece un pañuelo hasta que se saca)
export const MedioBoleto = (p) => <Boleto lado="izq" arrugas={0.8} numero="0001" {...p} />;
