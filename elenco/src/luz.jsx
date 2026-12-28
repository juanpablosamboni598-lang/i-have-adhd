// Luz de la escena y piezas básicas: contorno gordo de silueta, volumen con UNA sombra dura y borde de luz.
import React, { createContext, useContext } from 'react';
import { recta } from './geo.js';

export const LUCES = {
  dia: { dir: [-0.62, -0.78], sombra: '#9C8FC4', tinte: null, borde: '#FFF6E0', fuerzaBorde: 0.38, linea: '#1F1733' },
  tarde: { dir: [0.8, -0.55], sombra: '#8A72A8', tinte: '#FFE0B8', borde: '#FFD58A', fuerzaBorde: 0.8, linea: '#22152F' },
  noche: { dir: [0.75, -0.6], sombra: '#6E68A8', tinte: '#A2A6DA', borde: '#CFE0FF', fuerzaBorde: 0.85, linea: '#110E26' },
};
const num = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
export const mult = (a, b) => { if (!b) return a; const x = num(a), y = num(b); return '#' + x.map((v, i) => Math.round((v * y[i]) / 255).toString(16).padStart(2, '0')).join(''); };
export const Luz = createContext({ ...LUCES.dia, c: (x) => x });
export const crearLuz = (l) => { const o = typeof l === 'string' ? LUCES[l] : { ...LUCES.dia, ...l }; return { ...o, c: (h) => mult(h, o.tinte) }; };
export const useLuz = () => useContext(Luz);

// Transforma y corrige la dirección de la luz, para que la sombra no gire con la pieza
export const Giro = ({ x = 0, y = 0, rot = 0, esc = 1, voltea = false, cx = 0, cy = 0, children }) => {
  const l = useLuz(), a = (-rot * Math.PI) / 180, [dx, dy] = l.dir;
  const d = [dx * Math.cos(a) - dy * Math.sin(a), dx * Math.sin(a) + dy * Math.cos(a)];
  if (voltea) d[0] *= -1;
  return <Luz.Provider value={{ ...l, dir: d }}><g transform={`translate(${x} ${y}) rotate(${rot} ${cx} ${cy}) scale(${voltea ? -esc : esc} ${esc})`}>{children}</g></Luz.Provider>;
};

let cuenta = 0;
const useId = () => 'v' + React.useId().replace(/[^\w]/g, '') + (cuenta && '');

// Volumen: relleno + detalles recortados + una sombra dura + borde de luz
export const Vol = ({ d, fill, s = 14, borde = 3, fino = 0, luzFuera, children, encima, sombra, quieta }) => {
  const id = useId(), l = useLuz(), [x, y] = quieta || l.dir, G = 'M-4000-4000H4000V4000H-4000Z';
  return <g>
    <clipPath id={id}><path d={d} /></clipPath>
    <g clipPath={`url(#${id})`} style={{ isolation: 'isolate' }}>
      <path d={d} fill={l.c(fill)} />
      {children}
      {s > 0 && <Resta d={d} dx={x * s} dy={y * s} fill={sombra || l.sombra} />}
      {borde > 0 && l.borde && <Resta d={d} dx={-x * borde} dy={-y * borde} fill={l.borde} normal op={l.fuerzaBorde} />}
      {encima}
    </g>
    {fino > 0 && <path d={d} fill="none" stroke={l.linea} strokeWidth={fino} strokeLinejoin="round" />}
  </g>;
};
// pinta la zona de d que queda fuera de d desplazada
const Resta = ({ d, dx, dy, fill, normal, op = 1 }) => {
  const id = useId();
  return <g style={normal ? undefined : { mixBlendMode: 'multiply' }} opacity={op}>
    <mask id={id} maskUnits="userSpaceOnUse" x="-2000" y="-2000" width="4000" height="4000"><rect x="-2000" y="-2000" width="4000" height="4000" fill="#fff" /><path d={d} transform={`translate(${dx} ${dy})`} fill="#000" /></mask>
    <path d={d} fill={fill} mask={`url(#${id})`} />
  </g>;
};
export const Recorte = ({ d, children }) => { const id = useId(); return <g><clipPath id={id}><path d={d} /></clipPath><g clipPath={`url(#${id})`}>{children}</g></g>; };
// sombra que una pieza arroja sobre otra (va dentro de la que la recibe)
export const Arroja = ({ d, dist = 16, op = 1 }) => { const l = useLuz(); return <path d={d} transform={`translate(${-l.dir[0] * dist} ${-l.dir[1] * dist})`} fill={l.sombra} opacity={op} style={{ mixBlendMode: 'multiply' }} />; };
export const Plano = ({ d, fill, op = 1, mult: m }) => { const l = useLuz(); return <path d={d} fill={m ? l.sombra : l.c(fill)} opacity={op} style={m ? { mixBlendMode: 'multiply' } : undefined} />; };
export const Linea = ({ d, w = 2.2, op = 1, color }) => { const l = useLuz(); return <path d={d} fill="none" stroke={color ? l.c(color) : l.linea} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" opacity={op} />; };
// contorno exterior gordo: se dibuja debajo de todo el grupo
export const Contorno = ({ ds, w = 6 }) => { const l = useLuz(); return <g fill={l.linea} stroke={l.linea} strokeWidth={w * 2} strokeLinejoin="round" strokeLinecap="round">{ds.filter(Boolean).map((d, i) => <path key={i} d={d} />)}</g>; };
export { recta };
