// Objetos de mano, en coordenadas de la mano (muñeca 0,0; dedos +y; pulgar +x)
import React from 'react';
import { suave, recta } from './geo.js';
import { Vol, Linea, Contorno, Plano, useLuz } from './luz.jsx';
export const Linterna = ({ haz = true, largo = 380 }) => { const l = useLuz(), c = suave([[-62, 28, 0.6], [44, 28, 0.6], [44, 50, 0.6], [-62, 50, 0.6]]), b = recta([[44, 28], [70, 18], [84, 18], [84, 60], [70, 60], [44, 50]]); return <g>
  {haz && <path d={`M86 22L${86 + largo} ${22 - largo * 0.24}V${56 + largo * 0.24}L86 56Z`} fill={l.c('#FFE9A8')} opacity=".5" />}
  <Contorno ds={[c, b]} w={6} /><Vol d={c} fill="#C5503C" s={6} fino={2.6} /><Vol d={b} fill="#5A5468" s={7} fino={2.6} /><Plano d="M80 20H86V58H80Z" fill="#FFF3C4" /><Linea d="M-46 28V50M-38 28V50" w={2.2} /></g>; };
export const Libreta = ({ color = '#7A4FC0' }) => { const d = recta([[0, 6], [74, -4], [84, 84], [10, 94]]), h = recta([[5, 12], [69, 3], [77, 79], [14, 87]]); return <g><Contorno ds={[d]} w={6} /><Vol d={d} fill={color} s={7} fino={2.6} /><Vol d={h} fill="#F6EFE0" s={0} fino={1.8} />{[0, 1, 2, 3].map((i) => <Linea key={i} d={`M${16 + i * 2} ${28 + i * 14}l${i === 3 ? 26 : 48} -6`} w={2.4} op={0.6} />)}</g>; };
