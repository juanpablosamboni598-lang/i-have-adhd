import React from 'react';
import { AbsoluteFill } from 'remotion';
import { OUT, COLOR } from './personajes';
import { azar } from './mundo';
import { AGUADA } from './Fondo';
import { trazo, ruido1 } from './mano';
import { VIOLETA } from './sombras';
const SK = COLOR.NICO.SK;

// Una capa a pantalla completa. prof = profundidad (paralaje: zoom y dx se multiplican por ella).
export const Capa = ({ children, desenfoque = 0, zoom = 1, dx = 0, dy = 0, prof = 1, origen = '540px 800px', brillo = 1 }) => {
  const f = [brillo !== 1 ? `brightness(${brillo})` : '', desenfoque ? `blur(${desenfoque}px)` : ''].join(' ').trim();
  return <svg viewBox="0 0 1080 1920" width="1080" height="1920" style={{ position: 'absolute', left: 0, top: 0, overflow: 'hidden', filter: f || undefined, transform: `translate(${dx * prof}px,${dy * prof}px) scale(${1 + (zoom - 1) * prof})`, transformOrigin: origen }}>{children}</svg>;
};
export const Vineta = ({ op = 0.6, color = '#0A0C22', cy = 0.46 }) => <Capa><defs><radialGradient id="vin" cx="0.5" cy={cy} r="0.72"><stop offset="0.5" stopColor={color} stopOpacity="0" /><stop offset="1" stopColor={color} stopOpacity={op} /></radialGradient></defs><rect width="1080" height="1920" fill="url(#vin)" /></Capa>;
// Temblor fijo de la línea (no cambia de un cuadro a otro) y aguada recortada a una forma
export const Pulso = ({ id, escala = 9, frec = 0.012 }) => <filter id={id} filterUnits="userSpaceOnUse" x="-80" y="-80" width="1240" height="2080" colorInterpolationFilters="sRGB"><feTurbulence type="fractalNoise" baseFrequency={frec} numOctaves="2" seed="5" result="n" /><feDisplacementMap in="SourceGraphic" in2="n" scale={escala} xChannelSelector="R" yChannelSelector="G" /></filter>;
export const Aguada = ({ y = 0, op = 1, clip }) => <g clipPath={clip ? `url(#${clip})` : undefined} style={{ mixBlendMode: 'multiply' }} opacity={op}><image href={AGUADA} x="-60" y={y - 60} width="1200" height="2134" /></g>;
// Motas quietas en el aire: cuentan que el tiempo está parado. deriva en px (0 = congelado).
export const Motas = ({ n = 26, deriva = 0, color = '#CFE3FF' }) => <g>{Array.from({ length: n }, (_, i) => { const x = 70 + azar(i) * 940, y = 480 + azar(i + 50) * 1100 + deriva * (0.5 + azar(i + 9)), r = 2.5 + azar(i + 90) * 5; return <circle key={i} cx={x} cy={y} r={r} fill={color} opacity={0.25 + 0.5 * azar(i + 20)} />; })}</g>;

// Tiempo parado: la imagen conserva el color, baja un 26 % de brillo y aparece un marco crema irregular. a 0…1. Lo que va fuera de aquí (tiza, cinta) no se oscurece.
const MX = [52, 1028], MY = [96, 1824], lado = (a, b, s, amp) => Array.from({ length: 25 }, (_, i) => { const t = i / 24, n = (ruido1(s, t * 7) + 0.4 * ruido1(s + 3, t * 23)) * amp; return a[0] === b[0] ? [a[0] + n, a[1] + (b[1] - a[1]) * t] : [a[0] + (b[0] - a[0]) * t, a[1] + n]; });
const aro = (g, s, amp) => { const [x0, x1] = [MX[0] + g, MX[1] - g], [y0, y1] = [MY[0] + g, MY[1] - g]; return `M${[...lado([x0, y0], [x1, y0], s, amp), ...lado([x1, y0], [x1, y1], s + 1, amp), ...lado([x1, y1], [x0, y1], s + 2, amp), ...lado([x0, y1], [x0, y0], s + 4, amp)].join('L')}Z`; };
export const Congelado = ({ a = 1, children }) => <>
  <AbsoluteFill style={{ isolation: 'isolate', filter: a > 0 ? `brightness(${1 - 0.26 * Math.min(1, a)})` : undefined }}>{children}</AbsoluteFill>
  {/* el marco viene de fuera del cuadro, como en la referencia: a = 0 fuera, 1 en su sitio, > 1 se pasa hacia dentro */}
  {a > 0 ? <Capa><g transform={`translate(540 960) scale(${1 + 0.13 * (1 - a)}) translate(-540 -960)`}><path d={`${aro(0, 3, 7)} ${aro(24, 9, 9)}`} fillRule="evenodd" fill="#F4EADB" /><path d={aro(29, 9, 9)} fill="none" stroke="#2A1F2C" strokeWidth="2.5" opacity="0.55" /></g></Capa> : null}
</>;

// Vista desde los ojos de Nico: los párpados entran por arriba y por abajo, con las esquinas fuera de cuadro y en sombra (abiertos en almendra y color piel parecían una boca). Plano: relleno liso, una sombra de borde duro, línea y pocas pestañas hacia fuera.
// cierre 0 abierto … 1 cerrado; < 0 los saca del cuadro.
export const Parpados = ({ cierre = 0 }) => {
  const c = Math.min(1, cierre), IZ = [-190, 1000], DE = [1270, 930], U = 285 + 725 * c, L = 1600 - 578 * c, fuera = c < 0 ? -c * 900 : 0;
  const k = (y) => (y - 0.25 * 938) / 0.75, cub = (P) => (t) => { const u = 1 - t; return [0, 1].map((i) => u * u * u * P[0][i] + 3 * u * u * t * P[1][i] + 3 * u * t * t * P[2][i] + t * t * t * P[3][i]); };
  const sup = cub([IZ, [190, k(U) + 30], [760, k(U) - 30], DE]), inf = cub([IZ, [320, k(L) - 20], [860, k(L) + 20], DE]);
  const pts = (F, dy = 0) => Array.from({ length: 41 }, (_, i) => { const [x, y] = F(i / 40); return [x, y + dy * Math.sin((Math.PI * i) / 40)]; });
  const zona = (F, y, dy = 0) => `M-260 ${y} L-260 ${IZ[1]} L${pts(F, dy).join('L')} L1340 ${DE[1]} L1340 ${y}Z`, franja = (F, a, b) => `M${pts(F, a).join('L')}L${pts(F, b).reverse().join('L')}Z`;
  const pestana = (F, t, l, w, s) => { const [x, y] = F(t), a = (t - 0.47) * 2, X = x + a * l * 0.95, Y = y - s * l * (1 - 0.3 * Math.abs(a)), mx = x + a * l * 0.18, my = y - s * l * 0.5; return `M${x - w} ${y + s * 5} Q${mx - w * 0.7} ${my} ${X} ${Y} Q${mx + w * 0.9} ${my + s * 6} ${x + w} ${y + s * 5}Z`; };
  const arriba = [0.22, 0.31, 0.41, 0.52, 0.62, 0.71, 0.8], abajo = [0.36, 0.5, 0.66];
  const piel = (F, s) => { const pl = s > 0 ? 150 - 20 * Math.max(0, c) : 70; return <g transform={`translate(0 ${-s * fuera})`}>
    <path d={zona(F, s > 0 ? -1000 : 2900)} fill="#4A3440" />
    <path d={franja(F, 0, -s * pl)} fill="#34232F" />
    <path d={trazo(pts(F, -s * pl), s > 0 ? 9 : 6, 5, { amp: 2, punta: 160 })} fill={OUT} opacity="0.85" />
    <path d={(s > 0 ? arriba : abajo).map((t, i) => pestana(F, t, (s > 0 ? 96 : 46) * (0.8 + 0.4 * azar(i * 3 + (s > 0 ? 2 : 7))), s > 0 ? 9 : 6, s)).join('')} fill={OUT} />
    <path d={trazo(pts(F, -s * 4), s > 0 ? 24 : 15, 7, { amp: 1.5, punta: 90 })} fill={OUT} />
  </g>; };
  return <g>{piel(inf, -1)}{piel(sup, 1)}</g>;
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
// Haz de linterna: dos conos planos de borde limpio que se apagan a lo largo. De (x,y) a (x2,y2) con radio r2
export const HazLinterna = ({ x, y, x2, y2, r1 = 22, r2 = 190, op = 1, id = 'hz', polvo = 0, foco = true }) => { const a = Math.atan2(y2 - y, x2 - x) + Math.PI / 2, c = Math.cos(a), s = Math.sin(a), g = (a * 180) / Math.PI;
  const h = (m) => `M${x + c * r1 * m} ${y + s * r1 * m} L${x - c * r1 * m} ${y - s * r1 * m} L${x2 - c * r2 * m} ${y2 - s * r2 * m} A${r2 * m} ${r2 * m * 0.4} ${g} 0 ${1} ${x2 + c * r2 * m} ${y2 + s * r2 * m}Z`;
  return <g opacity={op}><defs><radialGradient id={id} gradientUnits="userSpaceOnUse" cx={x} cy={y} r={Math.hypot(x2 - x, y2 - y) * 1.15}><stop offset="0" stopColor="#FFF6D6" stopOpacity="0.9" /><stop offset="0.5" stopColor="#FFEDBE" stopOpacity="0.62" /><stop offset="1" stopColor="#FFE6AC" stopOpacity="0.2" /></radialGradient></defs>
    <path d={h(1)} fill={`url(#${id})`} opacity="0.5" /><path d={h(0.6)} fill={`url(#${id})`} opacity="0.45" />
    {polvo ? Array.from({ length: 5 }, (_, i) => { const t = 0.25 + 0.6 * azar(i + 4), k = (azar(i + 40) - 0.5) * 1.2, r = r1 + (r2 - r1) * t; return <circle key={i} cx={x + (x2 - x) * t + c * r * k} cy={y + (y2 - y) * t + s * r * k - polvo * (0.4 + azar(i))} r={1.8 + 2 * azar(i + 8)} fill="#FFFDF2" opacity="0.7" />; }) : null}
    {foco ? <circle cx={x} cy={y} r={r1 * 0.9} fill="#FFFFFF" /> : null}</g>; };
// Anillo fino del golpe: círculo de 3 px que crece y sale de cuadro en 5 cuadros. t 0…1
export const Anillo = ({ cx = 540, cy = 800, t = 0 }) => (t > 0 && t < 1 ? <path d={trazo(Array.from({ length: 121 }, (_, i) => { const a = (i / 120) * 6.4 - 1, r = 180 + 1050 * t; return [cx + Math.cos(a) * r, cy + Math.sin(a) * r]; }), 5, 3, { amp: 3, paso: 160 })} fill="#FFFDF4" opacity={0.95 - 0.35 * t} /> : null);

// Gotas de susto que saltan de la cabeza y nubecita de polvo en los pies. t = cuadros desde el golpe (30 por segundo), e = escala
export const Gotas = ({ x, y, t, e = 1, n = 5, abre = 1 }) => (t < 0 || t > 11 ? null : <g>{Array.from({ length: n }, (_, i) => { const u = (i / (n - 1) - 0.5) * 2, vx = u * 15 * abre + (azar(i + 3) - 0.5) * 4, vy = -21 - 7 * azar(i + 7), X = x + e * (u * 62 * abre + vx * t), Y = y + e * (vy * t + 1.75 * t * t), a = (Math.atan2(vy + 3.5 * t, vx) * 180) / Math.PI + 90, k = e * (0.8 + 0.5 * azar(i + 1)) * Math.min(1, (12 - t) / 4);
  return <path key={i} d="M0 -17 Q11 4 6 12 Q0 18 -6 12 Q-11 4 0 -17Z" transform={`translate(${X} ${Y}) rotate(${a}) scale(${k})`} fill="#F6FBFF" stroke={OUT} strokeWidth="4" />; })}</g>);
export const Nubecita = ({ x, y, t, e = 1, lado = 1, color = '#EADCC6' }) => { if (t < 0 || t > 13) return null; const g = 1 - (1 - Math.min(1, (t + 1) / 6)) ** 2, f = Math.max(0, 1 - Math.max(0, t - 6) / 7);
  return <g transform={`translate(${x + lado * e * 46 * g} ${y - e * 10 * g}) scale(${lado * e} ${e})`}>{[[0, 0, 24], [27, -9, 30], [58, 2, 21], [84, 8, 12]].map(([a, b, r], i) => <circle key={i} cx={a * g} cy={b * g - t * 0.8} r={r * g * f + 3} fill="#8E7A78" />)}{[[0, 0, 24], [27, -9, 30], [58, 2, 21], [84, 8, 12]].map(([a, b, r], i) => <circle key={`c${i}`} cx={a * g} cy={b * g - t * 0.8} r={r * g * f} fill={color} />)}</g>; };
