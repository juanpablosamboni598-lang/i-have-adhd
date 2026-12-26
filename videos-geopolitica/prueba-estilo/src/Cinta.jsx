// Gráfico propio: la CINTA MÉTRICA DE SASTRE. Se recoge cada vez que Manolo se acerca: 10 → 5 → 1.
import React from 'react';
import { OUT } from './personajes';
const AM = '#FFD23F', AM2 = '#E0A410', ROJO = '#E8344A';

// HUD centrado. metros puede ser decimal mientras rueda; rebote = escala del número (1 → 1,12 → 1)
export const Cinta = ({ metros = 10, y = 385, rebote = 1, opacidad = 1, rojo }) => {
  const largo = 72 * metros, x0 = 540 - largo / 2, x1 = 540 + largo / 2, cerca = rojo ?? metros <= 1.5, yb = y + 72;
  return (
    <g opacity={opacidad}>
      <g transform={`translate(540 ${y}) scale(${rebote})`}>
        <text x="0" y="36" textAnchor="middle" fontFamily="MontserratX" fontWeight="900" fontSize="148" fill={cerca ? ROJO : '#FFFFFF'} stroke={OUT} strokeWidth="24" strokeLinejoin="round" paintOrder="stroke" letterSpacing="-2">{Math.round(metros)} m</text>
        {cerca ? <text x="0" y="36" textAnchor="middle" fontFamily="MontserratX" fontWeight="900" fontSize="148" fill={ROJO} stroke="#FFFFFF" strokeWidth="9" strokeLinejoin="round" paintOrder="stroke" letterSpacing="-2">{Math.round(metros)} m</text> : null}
      </g>
      <g stroke={OUT} strokeWidth="7" strokeLinejoin="round">
        <rect x={x0} y={yb} width={largo} height="46" fill={AM} />
        <rect x={x0 + 3.5} y={yb + 34} width={Math.max(0, largo - 7)} height="8.5" fill={AM2} stroke="none" />
        {Array.from({ length: Math.floor(metros) * 2 + 1 }, (_, i) => i).slice(1, -1).map((i) => <path key={i} d={`M${x0 + i * 36} ${yb + 3} v${i % 2 ? 13 : 24}`} strokeWidth="5" />)}
        <rect x={x0 - 14} y={yb - 9} width="22" height="64" rx="5" fill="#C9CDDC" />
        <rect x={x1 - 8} y={yb - 9} width="22" height="64" rx="5" fill="#C9CDDC" />
      </g>
    </g>
  );
};
// La misma cinta, tirada en el suelo del pasillo entre zA y zB (metros).
export const CintaSuelo = ({ cam, zA, zB, x = 0.42, ancho = 0.09 }) => {
  const marcas = []; for (let z = Math.ceil(zA * 2) / 2; z < zB; z += 0.5) marcas.push(z);
  const q = (X, z) => cam.p(X, 0, z).map((v) => v.toFixed(1)).join(' ');
  return <g><path d={`M${q(x - ancho, zA)} L${q(x + ancho, zA)} L${q(x + ancho, zB)} L${q(x - ancho, zB)}Z`} fill={AM} stroke={OUT} strokeWidth="4" strokeLinejoin="round" />
    {marcas.map((z) => <path key={z} d={`M${q(x - ancho, z)} L${q(x + (z % 1 ? 0 : ancho * 0.6), z)}`} stroke={OUT} strokeWidth={Math.max(1.2, cam.esc(z) * 0.012)} />)}</g>;
};
