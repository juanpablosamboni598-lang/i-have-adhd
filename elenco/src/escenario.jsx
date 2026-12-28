// Fondo sencillo propio (zaguán del edificio) con sombras proyectadas, para probar día y noche.
import React from 'react';
import { Luz, crearLuz, Recorte } from './luz.jsx';
const PAL = {
  dia: { pared: '#D9BFA3', zocalo: '#B98F7C', suelo: '#A98F96', suelo2: '#BDA3A2', linea: '#8A6A72', cristal: '#BFE0E6', marco: '#8C5F57', haz: '#FFEFC6', opHaz: 0.55, sombra: '#5B4478' },
  tarde: { pared: '#8F7A9E', zocalo: '#6E5480', suelo: '#7E5566', suelo2: '#8C6070', linea: '#5B4570', cristal: '#FFD98C', marco: '#543A63', haz: '#FFD27A', opHaz: 0.5, sombra: '#3A1F45' },
  noche: { pared: '#3C3F73', zocalo: '#2E2F5C', suelo: '#262750', suelo2: '#2F315F', linea: '#23234A', cristal: '#8FA6E8', marco: '#22204A', haz: '#8FA3F0', opHaz: 0.32, sombra: '#0D0C26' },
};
export const Escenario = ({ x = 0, y = 0, w = 1350, h = 1320, luz = 'dia', children }) => { const p = PAL[luz], S = h * 0.8, d = luz === 'dia', vx = d ? 150 : w - 430;
  return <g transform={`translate(${x} ${y})`}><Luz.Provider value={crearLuz(luz)}><Recorte d={`M0 0H${w}V${h}H0Z`}>
    <rect width={w} height={h} fill={p.pared} />
    {[0, 1, 2, 3].map((i) => <rect key={i} x={40 + i * 330} y={S - 250} width="280" height="190" fill="none" stroke={p.linea} strokeWidth="3" opacity=".7" />)}
    <path d={`M0 ${S - 290}H${w}V${S - 276}H0Z`} fill={p.zocalo} /><rect y={S - 26} width={w} height="26" fill={p.zocalo} /><path d={`M0 ${S - 290}H${w}M0 ${S - 26}H${w}M0 ${S}H${w}`} stroke={p.linea} strokeWidth="3" />
    <path d={`M${vx} 470V200Q${vx + 140} 40 ${vx + 280} 200V470Z`} fill={p.cristal} stroke={p.marco} strokeWidth="16" /><path d={`M${vx + 140} 118V470M${vx} 300H${vx + 280}`} stroke={p.marco} strokeWidth="9" />{luz === 'noche' && <circle cx={vx + 200} cy="210" r="34" fill="#F4F1FF" />}
    <rect y={S} width={w} height={h - S} fill={p.suelo} />{[...Array(9)].map((_, i) => <path key={i} d={`M${w / 2 + (i - 4) * 150} ${S}L${w / 2 + (i - 4) * 330} ${h}`} stroke={p.linea} strokeWidth="3" opacity=".6" />)}<path d={`M0 ${S + 90}H${w}M0 ${S + 200}H${w}`} stroke={p.linea} strokeWidth="3" opacity=".6" />
    {/* luz de la ventana: haz tenue y mancha con cruceta en el suelo */}
    <path d={d ? `M${vx} 470H${vx + 280}L${vx + 760} ${S + 215}H${vx + 330}Z` : `M${vx} 470H${vx + 280}L${vx - 50} ${S + 215}H${vx - 480}Z`} fill={p.haz} opacity={p.opHaz * 0.32} />
    <g transform={d ? `translate(${vx + 270} ${S + 30}) skewX(24)` : `translate(${vx - 400} ${S + 30}) skewX(-24)`} fill={p.haz} opacity={p.opHaz * 1.2}><rect width="205" height="85" /><rect x="222" width="205" height="85" /><rect y="99" width="205" height="86" /><rect x="222" y="99" width="205" height="86" /></g>
    <g opacity={d ? 0.32 : 0.5}><g>{React.Children.map(children, (c) => { const { x: cx, y: cy } = c.props; return <g transform={`translate(${cx} ${cy}) skewX(${d ? 38 : -38}) scale(1 -0.34) translate(${-cx} ${-cy})`}><g style={{ filter: 'brightness(0)' }}>{c}</g></g>; })}</g></g>
    {children}
  </Recorte></Luz.Provider></g>; };
