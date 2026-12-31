// Escena 1 · Gancho. El buril talla solo; los dos se vuelven a la vez y Manolo no.
import React from 'react';
import { Pegado } from '../../../motor/fondos/Fondo.jsx';
import { Rotulo, anchoRotulo, Buril, Chispas, Reloj, Luz, crearLuz } from '../../../motor/objetos/index.jsx';
import { Brillo, Capa } from '../../../motor/video/fx.jsx';
import { pose } from '../../../motor/video/actor.jsx';
import { lim, lerp, tramo, azar, pico, golpe, entra } from '../../../motor/video/curvas.js';
/* La M se graba siguiendo su trazo. t = 0…1 cuánto lleva; monton = viruta que la tapa; cae = 0…1 */
const AL = 50, AN = anchoRotulo('M', AL, 'placa'), PT = [[-0.4, 0.5], [-0.36, -0.46], [0, 0.44], [0.36, -0.46], [0.4, 0.5]].map(([a, b]) => [a * AN, b * AL]), LAR = PT.slice(1).map((p, i) => Math.hypot(p[0] - PT[i][0], p[1] - PT[i][1])), TOT = LAR.reduce((a, b) => a + b, 0);
const punta = (t) => { let d = lim(t) * TOT; for (let i = 0; i < LAR.length; i++) { if (d <= LAR[i]) { const u = d / LAR[i]; return [lerp(PT[i][0], PT[i + 1][0], u), lerp(PT[i][1], PT[i + 1][1], u)]; } d -= LAR[i]; } return PT[4]; };
const Grabado = ({ f, t, monton = 0, caeF = -1, burilVa = 0, chispa = 1, sinBuril }) => { const [x, y] = punta(t), g = Math.abs(Math.sin(f * 1.05)); return <Pegado ancla="placa_marco" w={460} h={105} encima={5} luzPropia><g transform="translate(230 52)">
  <mask id="mm" maskUnits="userSpaceOnUse" x="-80" y="-60" width="160" height="120"><path d={`M${PT.map((p) => p.join(' ')).join('L')}`} fill="none" stroke="#fff" strokeWidth="21" strokeLinecap="round" strokeLinejoin="round" strokeDasharray={`${lim(t) * TOT} 999`} opacity={t > 0 ? 1 : 0} /></mask>
  <g mask={t >= 1 ? undefined : 'url(#mm)'}><Rotulo t="M" y={AL / 2 + 2.4} x={1.6} alto={AL} fuente="placa" color="#FFE9AE" op={0.8} /><Rotulo t="M" y={AL / 2} alto={AL} fuente="placa" color="#3A2016" /></g>
  {monton > 0 && [...Array(150)].map((_, i) => { const a = azar(i) * 6.28, r = Math.sqrt(azar(i, 2)), X = Math.cos(a) * r * (AN * 0.72), Y = Math.sin(a) * r * (AL * 0.66) + 3, d = caeF < 0 ? -1 : caeF - azar(i, 6) * 9 - (Y + 30) * 0.05, q = Math.max(0, d); return i / 150 > monton ? null : <path key={i} transform={`translate(${X + (azar(i, 7) - 0.5) * q * 1.6} ${Y + 0.42 * q * q}) rotate(${azar(i, 3) * 360 + q * 22})`} d="M-5 0Q0 -5 5 0Q0 2.5 -5 0Z" fill={['#E3B45A', '#B9853A', '#F4D68A'][i % 3]} stroke="#6A431F" strokeWidth=".7" opacity={q > 16 ? 0 : 1} transform-origin="0 0" />; })}
  {chispa > 0 && <g transform={`translate(${x} ${y})`}><g transform="scale(.62)"><Chispas f={f} n={18} fuerza={1.15 * chispa} vida={11} /></g></g>}
  {!sinBuril && <g transform={`translate(${x + burilVa * 70} ${y - burilVa * 120 - 1.5 * g * (1 - burilVa)}) rotate(${burilVa * 14 + (1 - burilVa) * 3 * Math.sin(f * 0.7)}) scale(.8)`}><Buril rot={34} golpe={burilVa ? 0 : g * 0.35} /></g>}
</g></Pegado>; };
const luzChispa = (x, k = 1)  => { const q = x.punto('placa_marco'); return <Brillo x={q.x} y={q.y} r={520 + 60 * Math.sin(x.f * 2.1)} op={(0.34 + 0.12 * Math.sin(x.f * 1.7) * Math.sin(x.f * 0.9)) * k} color="#FFB04A" />; };
const TRIO = (x) => ({ manolo: { vida: 0 } });
export default {
  subs: { p002: 'arriba' }, centros: { p009: [0.62, 0.36] },
  // cuadro 0: ya saltan chispas
  p001: (x) => ({ estado: { etiqueta: '' }, desenfoque: 2, encuadre: { zoom: 1.75, cx: 800, cy: 500 }, centro: [760, 490], dentro: <Grabado f={x.f + 40} t={lerp(0.03, 0.3, x.u)} monton={0} />, tapa: luzChispa }),
  p002: (x) => ({ estado: { etiqueta: '' }, centro: [930, 560], mov: { cantidad: 11 }, dentro: <><Grabado f={x.f + 70} t={0.34} /><Pegado ancla="marco" w={95} h={160} encima={2} luzPropia blend="screen"><radialGradient id="lz" cx=".5" cy="1" r=".9"><stop offset="0" stopColor="#FFD27A" stopOpacity=".75" /><stop offset=".45" stopColor="#FF9E3C" stopOpacity=".3" /><stop offset="1" stopColor="#FF9E3C" stopOpacity="0" /></radialGradient><path d="M0 160H95V0H0Z" fill="url(#lz)" opacity={0.7 + 0.3 * Math.sin(x.f * 1.9) * Math.sin(x.f * 0.8)} /></Pegado></>, tapa: (q) => luzChispa(q, 0.8) }),
  p003: (x) => { const s = pose('nico', 'sostiene_boleto', 0), g = x.g[0]; return { centro: [860, 480], actores: { ...TRIO(x),
    nico: { claves: [{ f: -99, ...s, cabeza: { giro: 10, ladeo: 2, cabeceo: -2 }, mirada: [0.35, -0.35], expresion: 'asustado' }, { f: g, pose: { ...s.pose, sube: -9, hombros: 0, torso: 2.5, izq: { ...s.pose.izq, hombro: s.pose.izq.hombro - 5 }, der: { ...s.pose.der, hombro: s.pose.der.hombro - 6 } }, cabeza: { giro: 4, ladeo: -4, cabeceo: 5 }, mirada: [0, 0.1], dur: 3, pasa: 0.25 }], suma: { mueve: x.f > g ? 1.3 * Math.sin(x.f * 2.2) : 0 } },
    ramiro: { claves: [{ f: -99, ...pose('ramiro', 'reposo', 0), cabeza: { giro: 0, ladeo: 0, cabeceo: 0 }, mirada: [0, -0.3], expresion: 'asustado' }, { f: g + 3, cabeza: { giro: -14, ladeo: 2, cabeceo: 3 }, mirada: [-0.6, 0.25], dur: 5 }] } } }; },
  p004: (x) => ({ estado: { contador: 2, tiembla: x.f > 6 ? 1.2 + 4.5 * pico(x.f - x.g[0], 5, 16) : 0.5 }, movFijo: undefined, mov: { tipo: 'empuje', cantidad: 3 } }),
  p005: (x) => { const d = x.f - x.g[0]; return { estado: { letrero: 3, encendido: d < 0 ? 0.12 : [1, 0.25, 0.8, 0.3, 1][Math.min(4, d)] }, centro: [960, 260], brillo: d < 0 ? 0.82 : 1 }; },
  p006: (x) => ({ brillo: 1.18, encuadre: { zoom: 1.14, cx: 960, cy: 560 }, centro: [960, 600], tapa: <Capa z={9100} filter="blur(1.6px)"><Luz.Provider value={crearLuz('noche')}><g transform={`translate(${318 - 30 * x.u} ${64 - 14 * x.u}) rotate(-8) scale(${2.62 + 0.14 * x.u})`}><Reloj min={10} seg={Math.floor(x.t * 1) % 60 + golpe((x.t % 1) * 30, { anti: 0, dur: 2, pasa: 0.25 }) - 1} /></g></Luz.Provider></Capa>,
    actores: { nico: { claves: [{ f: -99, ...pose('nico', 'reposo', 0), cabeza: { giro: 8, ladeo: 0, cabeceo: 0 }, expresion: 'asustado', mirada: [0.3, 0] }, { f: 9, ...pose('nico', 'mira_arriba', 1), expresion: 'asustado', mirada: [0, -0.9] }] }, ramiro: { claves: [{ f: -99, ...pose('ramiro', 'reposo', 0), expresion: 'neutra', mirada: [0, 0] }, { f: 13, ...pose('ramiro', 'mira_arriba', -1), mirada: [0, -0.9], dur: 7 }] } } }),
  p007: (x) => ({ estado: { etiqueta: '' }, desenfoque: 2, encuadre: { zoom: 1.62, cx: 800, cy: 500 }, centro: [745, 480], dentro: <Grabado f={x.f + 100} t={lerp(0.52, 0.99, tramo(x.f, 0, x.n - 3, (u) => u))} monton={0.55 + 0.45 * x.u} />, tapa: luzChispa }),
  p008: (x) => { const f = x.f, c = x.g[1] ?? 20; return { estado: { etiqueta: '' }, desenfoque: 2, encuadre: { zoom: 1.78, cx: 762, cy: 488 }, centro: [712, 475], dentro: <Grabado f={f + 160} t={1} monton={1} chispa={lim(1 - f / 5)} burilVa={entra((f - 9) / 13)} sinBuril={f > 24} caeF={f - c + 4} />, tapa: (q) => luzChispa(q, lim(1 - f / 9)) }; },
  // los ojos primero, la cabeza despacio; Ramiro, 6 cuadros después; Manolo sigue al frente
  p009: (x) => { const g = x.g[0], s = pose('nico', 'sostiene_boleto', 0), h = Math.min(x.g[1] + 6, g + 14), q = Math.round(x.n * 0.8); return { centro: [1000, 440], actores: { ...TRIO(x),
    nico: { claves: [{ f: -99, ...s, pose: { ...s.pose, sube: -7 }, cabeza: { giro: 2, ladeo: 0, cabeceo: 4 }, mirada: [0, 0.15], expresion: 'asustado' }, { f: g, cabeza: { giro: 46, ladeo: -5, cabeceo: -7 }, mirada: [0.9, -0.55], lento: 13, parpadea: false }, { f: q, cabeza: { giro: 52, ladeo: -9, cabeceo: -8 }, expresion: 'sorprendido', dur: 4 }] },
    ramiro: { claves: [{ f: -99, ...pose('ramiro', 'reposo', 0), cabeza: { giro: -8, ladeo: 0, cabeceo: 2 }, mirada: [0, 0], expresion: 'asustado' }, { f: h, cabeza: { giro: 44, ladeo: 3, cabeceo: -5 }, mirada: [0.9, -0.45], lento: 13, parpadea: false }] } } }; },
};
