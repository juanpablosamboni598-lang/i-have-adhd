import React from 'react';
import { OUT, COLOR } from './personajes';
import { azar } from './mundo';
import { AGUADA } from './Fondo';
import { trazo } from './mano';
import { VIOLETA } from './sombras';
const SK = COLOR.NICO.SK;

// Una capa a pantalla completa. prof = profundidad (paralaje: zoom y dx se multiplican por ella). apagado 0…1 = congelado: gris casi sin color (88 %).
export const Capa = ({ children, apagado = 0, desenfoque = 0, zoom = 1, dx = 0, dy = 0, prof = 1, origen = '540px 800px', brillo = 1 }) => {
  const f = [brillo !== 1 ? `brightness(${brillo})` : '', apagado ? `grayscale(${0.88 * apagado})` : '', desenfoque ? `blur(${desenfoque}px)` : ''].join(' ').trim();
  return <svg viewBox="0 0 1080 1920" width="1080" height="1920" style={{ position: 'absolute', left: 0, top: 0, overflow: 'hidden', filter: f || undefined, transform: `translate(${dx * prof}px,${dy * prof}px) scale(${1 + (zoom - 1) * prof})`, transformOrigin: origen }}>{children}</svg>;
};
export const Vineta = ({ op = 0.6, color = '#0A0C22', cy = 0.46 }) => <Capa><defs><radialGradient id="vin" cx="0.5" cy={cy} r="0.72"><stop offset="0.5" stopColor={color} stopOpacity="0" /><stop offset="1" stopColor={color} stopOpacity={op} /></radialGradient></defs><rect width="1080" height="1920" fill="url(#vin)" /></Capa>;
// Temblor fijo de la línea (no cambia de un cuadro a otro) y aguada recortada a una forma
export const Pulso = ({ id, escala = 9, frec = 0.012 }) => <filter id={id} filterUnits="userSpaceOnUse" x="-80" y="-80" width="1240" height="2080" colorInterpolationFilters="sRGB"><feTurbulence type="fractalNoise" baseFrequency={frec} numOctaves="2" seed="5" result="n" /><feDisplacementMap in="SourceGraphic" in2="n" scale={escala} xChannelSelector="R" yChannelSelector="G" /></filter>;
export const Aguada = ({ y = 0, op = 1, clip }) => <g clipPath={clip ? `url(#${clip})` : undefined} style={{ mixBlendMode: 'multiply' }} opacity={op}><image href={AGUADA} x="-60" y={y - 60} width="1200" height="2134" /></g>;
// Motas quietas en el aire: cuentan que el tiempo está parado. deriva en px (0 = congelado).
export const Motas = ({ n = 26, deriva = 0, color = '#CFE3FF' }) => <g>{Array.from({ length: n }, (_, i) => { const x = 70 + azar(i) * 940, y = 480 + azar(i + 50) * 1100 + deriva * (0.5 + azar(i + 9)), r = 2.5 + azar(i + 90) * 5; return <circle key={i} cx={x} cy={y} r={r} fill={color} opacity={0.25 + 0.5 * azar(i + 20)} />; })}</g>;

// Vista desde los ojos de Nico: abertura en almendra (lagrimal a la izquierda, pico alto descentrado), párpado oscuro y fuera de foco.
// Las pestañas salen del borde HACIA FUERA, sobre la piel: finas, curvas, pocas y desiguales. Hacia dentro parecerían dientes.
// cierre 0 abierto … 1 cerrado; < 0 los saca del cuadro.
export const Parpados = ({ cierre = 0 }) => {
  const c = Math.min(1, cierre), IZ = [8, 1004], DE = [1072, 872], U = 505 + 505 * c, L = 1398 - 376 * c, fuera = c < 0 ? -c * 900 : 0;
  const k = (y) => (y - 0.25 * 938) / 0.75, cub = (P) => (t) => { const u = 1 - t; return [0, 1].map((i) => u * u * u * P[0][i] + 3 * u * u * t * P[1][i] + 3 * u * t * t * P[2][i] + t * t * t * P[3][i]); };
  const sup = cub([IZ, [216, k(U) + 40], [690, k(U) - 40], DE]), inf = cub([IZ, [360, k(L) - 20], [830, k(L) + 20], DE]);
  const pts = (F, dy = 0) => Array.from({ length: 41 }, (_, i) => { const [x, y] = F(i / 40); return [x, y + dy]; });
  const zona = (F, y, dy = 0) => `M-200 ${y} L-200 ${IZ[1] + 40} L${pts(F, dy).join('L')} L1280 ${DE[1] - 40} L1280 ${y}Z`;
  // pestaña: nace en el borde, sale en abanico y se curva hacia arriba (o hacia abajo) y afuera
  const pestana = (F, t, l, w, s) => { const [x, y] = F(t), a = (t - 0.47) * 2, X = x + a * l * 0.95, Y = y - s * l * (1 - 0.3 * Math.abs(a)), mx = x + a * l * 0.18, my = y - s * l * 0.5; return `M${x - w} ${y + s * 5} Q${mx - w * 0.7} ${my} ${X} ${Y} Q${mx + w * 0.9} ${my + s * 6} ${x + w} ${y + s * 5}Z`; };
  const arriba = [0.14, 0.23, 0.3, 0.4, 0.49, 0.6, 0.67, 0.77, 0.85, 0.91], abajo = [0.3, 0.44, 0.55, 0.69, 0.8];
  const pliegue = (F, s, d, g) => trazo(Array.from({ length: 31 }, (_, i) => { const t = 0.05 + (i / 30) * 0.9, [x, y] = F(t); return [x, y - s * d * (0.35 + 0.65 * Math.sin(Math.PI * t))]; }), g, 5, { amp: 3, punta: 160 });
  const piel = (F, s, id) => <g transform={`translate(0 ${-s * fuera})`}>
    <path d={zona(F, s > 0 ? -1000 : 2900, s * 26)} fill="#0E0812" opacity="0.55" style={{ filter: 'blur(26px)' }} />
    <g style={{ filter: 'blur(6px)' }}><path d={zona(F, s > 0 ? -1000 : 2900)} fill={`url(#${id})`} />
      <path d={trazo(pts(F, -s * 9), 36, 7, { amp: 3, punta: 60 })} fill="#0D0812" /></g>
    <path d={pliegue(F, s, s > 0 ? 262 - 60 * Math.max(0, c) : 124, s > 0 ? 24 : 13)} fill="#120A14" opacity="0.75" style={{ filter: 'blur(5px)' }} />
    <path d={(s > 0 ? arriba : abajo).map((t, i) => pestana(F, t, (s > 0 ? 142 : 74) * (0.68 + 0.62 * azar(i * 3 + (s > 0 ? 2 : 7))), s > 0 ? 8.5 : 5.5, s)).join('')} fill="#0B0710" style={{ filter: 'blur(1.8px)' }} />
  </g>;
  return <g>
    <defs>{[['paU', 0, 1], ['paL', 1, 0]].map(([id, y1, y2]) => <linearGradient key={id} id={id} gradientUnits="userSpaceOnUse" x1="0" x2="0" y1={id === 'paU' ? U - 520 : L + 520} y2={id === 'paU' ? U + 260 : L - 260}><stop offset="0" stopColor="#1B1220" /><stop offset="0.55" stopColor="#4A2F38" /><stop offset="1" stopColor="#3A2530" /></linearGradient>)}</defs>
    {piel(inf, -1, 'paL')}{piel(sup, 1, 'paU')}
  </g>;
};

// Primerísimo del ojo de Nico (mismo ojo del diseño: óvalo 22×27, iris verde, dos brillos), con trazo afinado.
// caida 0 = párpado sostenido … 1 = cerrado · rojez 0…1 · reflejo = nodo dentro de la pupila
export const OjoGigante = ({ cx = 540, cy = 930, r = 15.4, caida = 0.06, rojez = 1, iris = 11.5, tiembla = 0, children, reflejo }) => {
  const rx = 22 * r, ry = 27 * r, ri = iris * r, yl = cy - ry + 2 * ry * caida, x = cx + tiembla, cerrado = Math.min(1, Math.max(0, (caida - 0.72) / 0.25));
  const vena = (a, l, k) => { const s = Math.cos(a), q = Math.sin(a), X = cx + s * rx, Y = cy + q * ry, n = [-q, s]; const P = (u, v) => `${(X - s * l * u + n[0] * v).toFixed(0)} ${(Y - q * l * u + n[1] * v).toFixed(0)}`;
    return <path key={a} d={`M${P(0, 0)} L${P(0.25, k)} L${P(0.5, -k)} L${P(0.75, k * 0.8)} L${P(1, 0)} M${P(0.5, -k)} L${P(0.7, -k * 2.6)} M${P(0.25, k)} L${P(0.5, k * 2.6)}`} stroke="#D9485A" strokeWidth="6" filter="url(#ogW)" fill="none" strokeLinecap="round" strokeLinejoin="round" />; };
  return <g>
    <defs><Pulso id="ogW" escala={13} frec={0.009} />
      <radialGradient id="ogI" cx="0.5" cy="0.7" r="0.75">{COLOR.NICO.IRIS.map((c, i) => <stop key={c} offset={[0, 0.55, 1][i]} stopColor={c} />)}</radialGradient>
      <clipPath id="ogC"><ellipse cx={cx} cy={cy} rx={rx} ry={ry} /></clipPath><clipPath id="ogP"><circle cx={x} cy={cy + 40} r={ri * 0.56} /></clipPath>
    </defs>
    <g filter="url(#ogW)"><ellipse cx={cx + 8} cy={cy + 10} rx={rx + 62} ry={ry + 70} fill={VIOLETA.dia} opacity="0.75" style={{ mixBlendMode: 'multiply' }} /><ellipse cx={cx} cy={cy} rx={rx + 40} ry={ry + 46} fill="#E98C78" opacity={0.7 * rojez} /></g>
    <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="#FFFFFF" opacity={1 - cerrado} />
    <g clipPath="url(#ogC)" style={{ isolation: 'isolate' }}><ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="#FFFFFF" />
      <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke="#F6A5A0" strokeWidth={90 * rojez} opacity="0.55" />
      <g opacity={rojez}>{[[0.15, 120, 14], [0.75, 150, 14], [1.35, 110, 12], [2.0, 150, 14], [2.65, 130, 14], [3.3, 120, 12], [5.9, 120, 12]].map((v) => vena(...v))}</g>
      <circle cx={x} cy={cy + 34} r={ri} fill="url(#ogI)" stroke={OUT} strokeWidth="9" />
      <circle cx={x} cy={cy + 40} r={ri * 0.56} fill="#0A0812" />
      <g clipPath="url(#ogP)">{reflejo}</g>
      <g style={{ mixBlendMode: 'multiply' }} filter="url(#ogW)"><path d={`M${cx - rx - 40} ${cy - ry - 60} H${cx + rx + 40} V${yl + 150} Q${cx + 60} ${yl + 40} ${cx - rx - 40} ${yl + 120}Z M${cx + rx + 40} ${cy - ry} V${cy + ry + 40} H${cx - 60} Q${cx + rx * 0.86} ${cy + ry * 0.7} ${cx + rx * 0.86} ${cy - ry * 0.4}Z`} fill={VIOLETA.dia} /></g>
      <circle cx={x - ri * 0.42} cy={cy - 40} r={r * 2.6} fill="#FFFFFF" /><circle cx={x + ri * 0.5} cy={cy + 34 + ri * 0.5} r={r * 1.5} fill="#FFFFFF" />
      <path d={`M${cx - rx - 40} ${cy - ry - 60} H${cx + rx + 40} V${yl + 52} Q${cx} ${yl - 26} ${cx - rx - 40} ${yl + 52}Z`} fill={SK[1]} stroke={OUT} strokeWidth="18" strokeOpacity={1 - cerrado} filter="url(#ogW)" /><Aguada y={-100} />
    </g>
    {/* al cerrarse, el contorno de arriba se borra y quedan el pliegue y la línea de pestañas de abajo */}
    <path d={trazo(Array.from({ length: 73 }, (_, i) => { const a = -1.9 + (i / 72) * 6.33; return [cx + rx * Math.cos(a), cy + ry * Math.sin(a)]; }), 23, 6, { amp: 2.2 })} fill={OUT} opacity={1 - 0.93 * cerrado} />
    {cerrado > 0 ? <g opacity={cerrado}>
      <path d={`M${cx - rx + 30} ${cy - 40} Q${cx} ${cy - ry * 1.05} ${cx + rx - 30} ${cy - 40} Q${cx} ${cy - ry * 0.92} ${cx - rx + 30} ${cy - 40}Z`} fill="#4A2A22" opacity="0.85" filter="url(#ogW)" />
      <path d={`M${cx - rx} ${cy} A${rx} ${ry} 0 0 0 ${cx + rx} ${cy}`} stroke={OUT} strokeWidth="30" fill="none" strokeLinecap="round" />
      <path d={Array.from({ length: 13 }, (_, i) => { const a = Math.PI * (0.08 + i * 0.07), X = cx + rx * Math.cos(a), Y = cy + ry * Math.sin(a), l = 84, vx = Math.cos(a) * 0.9, vy = Math.sin(a) * 0.55 + 0.45, n = Math.hypot(vx, vy), ux = vx / n, uy = vy / n; return `M${X - uy * 13} ${Y + ux * 13} Q${X + ux * l * 0.6 - uy * 4} ${Y + uy * l * 0.6 + 8} ${X + ux * l} ${Y + uy * l} Q${X + ux * l * 0.5 + uy * 12} ${Y + uy * l * 0.5} ${X + uy * 13} ${Y - ux * 13}Z`; }).join('')} fill={OUT} />
    </g> : null}
    {children}
  </g>;
};
// Haz de linterna pintado: tres aguadas de borde irregular que se van apagando, con polvo dentro. De (x,y) a (x2,y2) con radio r2
export const HazLinterna = ({ x, y, x2, y2, r1 = 22, r2 = 190, op = 1, id = 'hz', polvo = 0, foco = true }) => { const a = Math.atan2(y2 - y, x2 - x) + Math.PI / 2, c = Math.cos(a), s = Math.sin(a);
  const g = (a * 180) / Math.PI, h = (m) => `M${x + c * r1 * m} ${y + s * r1 * m} L${x - c * r1 * m} ${y - s * r1 * m} L${x2 - c * r2 * m} ${y2 - s * r2 * m} A${r2 * m} ${r2 * m * 0.8} ${g} 0 1 ${x2 + c * r2 * m} ${y2 + s * r2 * m}Z`;
  const filtro = (n, sc, b) => <filter id={`${id}w${n}`} filterUnits="userSpaceOnUse" x="-100" y="200" width="1280" height="1500" colorInterpolationFilters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="0.011" numOctaves="3" seed={9 + n} result="n" /><feDisplacementMap in="SourceGraphic" in2="n" scale={sc} xChannelSelector="R" yChannelSelector="G" /><feGaussianBlur stdDeviation={b} /></filter>;
  return <g opacity={op}><defs>{filtro(1, 44, 11)}{filtro(2, 34, 5)}{filtro(3, 26, 3)}
      <radialGradient id={id} gradientUnits="userSpaceOnUse" cx={x} cy={y} r={Math.hypot(x2 - x, y2 - y) * 1.32}><stop offset="0" stopColor="#FFF6D6" stopOpacity="0.95" /><stop offset="0.4" stopColor="#FFE9AE" stopOpacity="0.6" /><stop offset="0.78" stopColor="#FFDD94" stopOpacity="0.3" /><stop offset="1" stopColor="#FFD98A" stopOpacity="0" /></radialGradient></defs>
    <path d={h(1.06)} fill={`url(#${id})`} opacity="0.42" filter={`url(#${id}w1)`} /><path d={h(0.82)} fill={`url(#${id})`} opacity="0.42" filter={`url(#${id}w2)`} /><path d={h(0.45)} fill={`url(#${id})`} opacity="0.4" filter={`url(#${id}w3)`} />
    {polvo ? Array.from({ length: 9 }, (_, i) => { const t = 0.2 + 0.7 * azar(i + 4), k = (azar(i + 40) - 0.5) * 1.4, r = r1 + (r2 - r1) * t; return <circle key={i} cx={x + (x2 - x) * t + c * r * k} cy={y + (y2 - y) * t + s * r * k - polvo * (0.4 + azar(i))} r={1.8 + 2.4 * azar(i + 8)} fill="#FFFDF2" opacity="0.75" />; }) : null}
    {foco ? <><circle cx={x} cy={y} r={r1 * 2.1} fill="#FFF0B8" opacity="0.4" style={{ filter: 'blur(7px)' }} /><circle cx={x} cy={y} r={r1 * 0.8} fill="#FFFFFF" opacity="0.9" style={{ filter: 'blur(1.5px)' }} /></> : null}</g>; };
// Anillo fino del golpe: círculo de 3 px que crece y sale de cuadro en 5 cuadros. t 0…1
export const Anillo = ({ cx = 540, cy = 800, t = 0 }) => (t > 0 && t < 1 ? <path d={trazo(Array.from({ length: 121 }, (_, i) => { const a = (i / 120) * 6.4 - 1, r = 180 + 1050 * t; return [cx + Math.cos(a) * r, cy + Math.sin(a) * r]; }), 5, 3, { amp: 3, paso: 160 })} fill="#FFFDF4" opacity={0.95 - 0.35 * t} /> : null);
