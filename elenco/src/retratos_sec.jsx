// Retratos al óleo con barniz de los secundarios. Lienzo 400×520 (el mismo de motor/objetos/retratos.jsx) y las mismas señas, para que coincidan con la sala.
import React from 'react';
import { suave, cinta, circ } from './cuerpo.jsx';
import { Luz, crearLuz } from './luz.jsx';
import { Pintado } from './accesorios.jsx';
import { Mujer, Senor, POSES_SEC, MUJER, SENOR } from './secundarios.jsx';
import { poseIK, entre } from './poses.js';
import { mezcla, lim } from './geo.js';
const az = (i, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const uid = () => 'r' + React.useId().replace(/\W/g, '');
// Tela, mancha de luz, pinceladas; encima, craquelado y barniz. `brillo` 0..1 mueve el reflejo
export const Lienzo = ({ c = '#7A5A46', c2 = '#C08A54', n = 1, w = 400, h = 520, brillo = 0.5, grietas = 0.5, children }) => { const id = uid(), bx = (brillo - 0.5) * w * 0.9; return <g>
  <clipPath id={id}><path d={`M0 0H${w}V${h}H0Z`} /></clipPath><g clipPath={`url(#${id})`}><rect width={w} height={h} fill={c} />
    <g transform={`scale(${w / 400} ${h / 520})`}><path d={suave([[30, 120], [150, 20], [330, 60], [385, 240], [300, 420], [110, 430], [10, 280]])} fill={c2} opacity=".5" /><path d={suave([[90, 150], [190, 70], [310, 120], [336, 260], [210, 360], [84, 290]])} fill={c2} opacity=".6" />
      {[...Array(34)].map((_, i) => { const x = az(i, n) * 420 - 20, y = az(i, n + 5) * 520, a = 36 + az(i, n + 9) * 84, r = (az(i, n + 2) - 0.5) * 46; return <path key={i} transform={`rotate(${r} ${x} ${y})`} d={cinta([[x, y], [x + a * 0.5, y + 6], [x + a, y + 1]], (t) => 1.5 + 6 * Math.sin(Math.PI * t))} fill={i % 2 ? '#FFF3D8' : '#2A1838'} opacity=".1" />; })}</g>
    {children}
    <g fill="none" stroke="#2A1838" strokeWidth="1.1" opacity={0.34 * grietas} strokeLinejoin="round">{[...Array(15)].map((_, i) => { let x = az(i, n + 20) * w, y = az(i, n + 21) * h; const p = [`M${x} ${y}`]; for (let j = 0; j < 5; j++) { x += (az(i * 7 + j, 31) - 0.5) * 42; y += 8 + az(i * 7 + j, 32) * 22; p.push(`L${x} ${y}`); if (j % 2) p.push(`l${(az(i + j, 33) - 0.5) * 34} ${(az(i + j, 34) - 0.3) * 16}M${x} ${y}`); } return <path key={i} d={p.join('')} />; })}</g>
    <path d={`M0 0H${w}V${h}H0ZM${w * 0.06} ${h / 2}C${w * 0.06} ${h * 0.9} ${w * 0.2} ${h * 0.97} ${w / 2} ${h * 0.97}S${w * 0.94} ${h * 0.9} ${w * 0.94} ${h / 2} ${w * 0.8} ${h * 0.03} ${w / 2} ${h * 0.03} ${w * 0.06} ${h * 0.1} ${w * 0.06} ${h / 2}Z`} fillRule="evenodd" fill="#2A1838" opacity=".2" />
    <path d={`M${w * 0.7 + bx} 0h${w * 0.13}L${w * 0.3 + bx} ${h}h${-w * 0.13}ZM${w * 0.87 + bx} 0h${w * 0.03}L${w * 0.37 + bx} ${h}h${-w * 0.03}Z`} fill="#fff" opacity=".09" /></g></g>; };
const Dentro = ({ x, y, alto, ancho, children }) => <Luz.Provider value={crearLuz({ dir: [-0.62, -0.78] })}><Pintado nivel={1} x={x} y={y} alto={alto} ancho={ancho} fuerza={0.42}>{children}</Pintado></Luz.Provider>;

/* La mujer del sombrero verde. mirada [x, y] (ojos bajos = [0.1, 1]); mano 0..1 adelanta el boleto; boleto = true | false | dibujo centrado en 0,0;
sombrero = false deja la cabeza sin él; vacio = ya se fue: queda la tela con su hueco limpio */
export const RetratoMujer = ({ mirada = [0, 0], mano = 0, boleto = true, sombrero = true, vacio = false, brillo, grietas, expresion }) => { const e = 0.88, X = 206, Y = 250 + 836 * e, m = lim(mano, 0, 1);
  const p = { giro: 0, pose: { ...poseIK('mujer', { base: { hombros: 2 }, manoIzq: { en: [-134 - 4 * m, 556 + 44 * m], tipo: 'pinza', mira: 174 - 4 * m, dobla: 1, esc: [0.7, 0.76 + 0.1 * m], escMano: 1.04 + 0.22 * m } }), der: { hombro: 12, codo: -14 } }, cabeza: { giro: 4, ladeo: -1.5 } };
  return <Lienzo brillo={brillo} grietas={grietas}>{vacio ? <g opacity=".55"><Mujer x={X} y={Y} esc={e} {...p} pose={{ der: { hombro: 12, codo: -14 }, izq: { hombro: 12, codo: -14 } }} boleto={false} parpadeo={0} silueta={{ color: '#E2B877', filo: null, sombra: '#FFFFFF' }} /></g> : <Dentro x={X} y={Y} alto={1010 * e} ancho={470}><Mujer x={X} y={Y} esc={e} {...p} mirada={mirada} boleto={boleto} boletoEsc={1 + 0.06 * m} sombrero={sombrero} expresion={expresion || MUJER.expresion} /></Dentro>}</Lienzo>; };

/* El señor. plano: 'busto' (como en la sala) | 'entero' (se le ven las rodillas). aprieta 0..1 junta más las piernas y la cara */
export const RetratoSenor = ({ mirada = [0, 0], plano = 'entero', aprieta = 0, vacio = false, brillo = 0.62, grietas }) => { const B = plano === 'busto', e = B ? 0.96 : 0.53, X = B ? 212 : 208, Y = B ? 246 + 760 * e : 497, a = lim(aprieta, 0, 1), q = POSES_SEC.senor.aguanta, ex = SENOR.expresion;
  const pose = { ...q.pose, sube: -14 - 10 * a, hombros: -5 - 4 * a, respira: a };
  return <Lienzo c="#4F6A70" c2="#8FA79A" n={2} brillo={brillo} grietas={grietas}>{!B && <path d="M0 452H400V520H0Z" fill="#2F4650" opacity=".55" />}{!vacio && <Dentro x={X} y={Y} alto={900 * e} ancho={B ? 440 : 330}><Senor x={X} y={Y} esc={e} {...q} pose={pose} mirada={mirada} expresion={{ ...ex, ceja: { ...ex.ceja, alto: 13 + 4 * a }, ojo: { ...ex.ojo, abierto: 1.05 - 0.35 * a, inf: 0.12 + 0.4 * a } }} /></Dentro>}</Lienzo>; };

// marco dorado para cualquiera de los dos (o para que alguien salga de él): w × h = hueco interior, origen arriba a la izquierda del hueco
export const MarcoDorado = ({ w = 400, h = 520, g = 34, placa }) => <g><path fillRule="evenodd" d={`M${-g} ${-g}H${w + g}V${h + g}H${-g}ZM0 0V${h}H${w}V0Z`} fill="#D9A441" stroke="#1F1733" strokeWidth="5.6" strokeLinejoin="round" /><path fillRule="evenodd" d={`M${-g * 0.45} ${-g * 0.45}H${w + g * 0.45}V${h + g * 0.45}H${-g * 0.45}ZM0 0V${h}H${w}V0Z`} fill="#A8742C" stroke="#1F1733" strokeWidth="2.2" /><path d={`M${-g * 0.8} ${h + g * 0.6}V${-g * 0.78}H${w + g * 0.6}`} fill="none" stroke="#FFE3A0" strokeWidth="4" strokeLinecap="round" />
  {[[0, 0], [w, 0], [0, h], [w, h]].map(([a, b], i) => <path key={i} d={circ(a + (a ? 1 : -1) * g * 0.5, b + (b ? 1 : -1) * g * 0.5, g * 0.42)} fill="#F0C868" stroke="#1F1733" strokeWidth="2.6" />)}</g>;
/* La mujer sale del cuadro. t 0 = pintada dentro del marco, 1 = de pie delante. x, y = suelo al centro; e = escala */
export const MujerSale = ({ x = 0, y = 0, e = 1, t = 1, ...p }) => { const w = 500, h = 1180, k = lim(t, 0, 1), a = POSES_SEC.mujer.reposo, b = POSES_SEC.mujer.sale, q = entre({ ...a, cabeza: { giro: 0, ladeo: 0, cabeceo: 0 }, mirada: [0, 0] }, { cabeza: {}, ...b }, k), X = x + 46 * e * k, Y = y - 52 * e * (1 - k), n = 1 - k;
  const f = <Mujer x={X} y={Y} esc={e} {...q} {...p} />; return <g><g transform={`translate(${x - (w / 2) * e} ${y - (h + 36) * e}) scale(${e})`}><Lienzo w={w} h={h} /><MarcoDorado w={w} h={h} g={36} /></g>{k > 0.4 && <ellipse cx={X} cy={y + 4 * e} rx={150 * e} ry={15 * e} fill="#1F1733" opacity={0.3 * k} />}{n > 0.01 ? <Pintado nivel={n} x={X} y={Y} alto={1110 * e} ancho={560 * e} fuerza={0.5}>{f}</Pintado> : f}</g>; };
export { entre, mezcla };
