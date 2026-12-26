import React from 'react';
import { OUT, COLOR } from './personajes';
import { azar, mezcla } from './mundo';
import { AGUADA } from './Fondo';
import { trazo, ruido1 } from './mano';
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

// Vista desde los ojos de Nico: dos párpados con pliegue, borde húmedo, pestañas y sombra blanda sobre la escena.
// cierre 0 abierto … 1 cerrado (las dos líneas de pestañas se juntan en una curva hacia abajo); < 0 los saca del cuadro.
export const Parpados = ({ cierre = 0.3 }) => {
  const c = cierre, UC = 60 + 1030 * c, US = 330 + 655 * c, LC = 1698 - 608 * c, LS = 1509 - 524 * c;
  const p1 = mezcla(SK[2], '#141A3C', 0.12), p2 = mezcla(SK[2], '#141A3C', 0.42), p3 = mezcla(SK[2], '#141A3C', 0.72), claro = mezcla(SK[1], SK[2], 0.35);
  const arco = (yc, ys, d = 0) => `M-60 ${ys + d} Q540 ${2 * yc - ys + d} 1140 ${ys + d}`;
  const en = (yc, ys, t) => { const q = 2 * yc - ys, y = (1 - t) ** 2 * ys + 2 * (1 - t) * t * q + t * t * ys; return [-60 + 1200 * t, y]; };
  // pliegue de grosor variable: grueso en el centro y afinado en las puntas
  const pliegue = (yc, ys, g) => `M20 ${en(yc, ys, 0.067)[1]} Q540 ${2 * yc - ys - g} 1060 ${en(yc, ys, 0.933)[1]} Q540 ${2 * yc - ys + g} 20 ${en(yc, ys, 0.067)[1]}Z`;
  // pestaña: cuña curva; largo mayor en el centro, abierta hacia fuera
  const pestana = (yc, ys, t, l, w, abre) => { const [x, y] = en(yc, ys, t), u = (t - 0.5) * 2, dx = u * l * abre, k = u * l * 0.22; return `M${x - w} ${y - 6} Q${x + dx * 0.35 - w * 0.4 - k} ${y + l * 0.62} ${x + dx} ${y + l} Q${x + dx * 0.35 + w * 0.8 - k} ${y + l * 0.55} ${x + w} ${y - 6}Z`; };
  const arriba = Array.from({ length: 17 }, (_, i) => { const t = 0.07 + i * 0.05375; return pestana(UC, US, t, (92 + 34 * Math.sin(Math.PI * t)) * (0.86 + 0.24 * azar(i + 3)), 12, 0.62); });
  const abajo = Array.from({ length: 12 }, (_, i) => { const t = 0.1 + i * 0.0727; return pestana(LC, LS, t, 52 * (0.82 + 0.34 * azar(i + 31)), 7.5, 0.7); });
  const dp = 118 + 46 * Math.max(0, c); // al cerrar, la piel se estira y el pliegue se aleja del borde
  // banda de borde irregular entre el párpado y su sombra: el defecto viaja con la piel
  const borde = (yc, ys, d, k, a = 26) => Array.from({ length: 41 }, (_, i) => { const t = i / 40, [x, y] = en(yc, ys, t); return [x, y + d * (0.75 + 0.5 * Math.sin(Math.PI * t)) + ruido1(k, i / 3.2) * a + ruido1(k + 9, i * 0.9) * a * 0.4]; });
  const banda = (yc, ys, d, k, fin, a) => `M${borde(yc, ys, d, k, a).join('L')}L1140 ${fin}L-60 ${fin}Z`;
  return <g>
    <defs><Pulso id="paP" escala={10} frec={0.012} />
      <clipPath id="paCS"><path d={`${arco(UC, US)} V-900 H-60Z`} /></clipPath><clipPath id="paCI"><path d={`${arco(LC, LS)} V2900 H-60Z`} /></clipPath></defs>
    {/* sombra dura que el párpado y sus pestañas echan sobre lo que se ve */}
    <path d={`${arco(UC, US, 46)} V-900 H-60Z`} fill={VIOLETA.noche} opacity="0.75" style={{ mixBlendMode: 'multiply' }} filter="url(#paP)" /><path d={`${arco(LC, LS, -20)} V2900 H-60Z`} fill={VIOLETA.noche} opacity="0.7" style={{ mixBlendMode: 'multiply' }} filter="url(#paP)" />
    {/* párpado de abajo: tono, dos sombras duras, aguada y arrugas */}
    <path d={`${arco(LC, LS)} V2900 H-60Z`} fill={claro} />
    <g clipPath="url(#paCI)" style={{ isolation: 'isolate' }}><path d={`${arco(LC, LS)} V2900 H-60Z`} fill={claro} />
      <path d={banda(LC, LS, 66, 3, 2900)} fill={p1} /><path d={banda(LC, LS, 168, 4, 2900, 44)} fill={p2} /><path d={banda(LC, LS, 330, 5, 2900, 60)} fill={p3} />
      <Aguada y={LC - 1200} /><Aguada y={LC - 1000} op={0.6} />
      <path d={pliegue(LC + 84, LS + 70, 11)} fill="#4A2A22" opacity="0.8" filter="url(#paP)" /><path d={pliegue(LC + 182, LS + 130, 7)} fill="#4A2A22" opacity="0.5" filter="url(#paP)" />
      <path d={trazo(borde(LC, LS, 20, 12, 5), 13, 2)} fill="#F2B7A0" opacity="0.85" />
    </g>
    <path d={trazo(borde(LC, LS, 0, 15, 4), 15, 7, { amp: 2 })} fill={OUT} />
    <path d={abajo.join('')} fill={OUT} filter="url(#paP)" />
    {/* párpado de arriba: luz junto al borde, pliegue hondo y sombra */}
    <path d={`${arco(UC, US)} V-900 H-60Z`} fill={claro} />
    <g clipPath="url(#paCS)" style={{ isolation: 'isolate' }}><path d={`${arco(UC, US)} V-900 H-60Z`} fill={claro} />
      <path d={banda(UC, US, -88, 6, -900)} fill={p1} /><path d={banda(UC, US, -dp - 40, 7, -900, 40)} fill={p2} /><path d={banda(UC, US, -dp - 260, 8, -900, 70)} fill={p3} />
      <Aguada y={UC - 1500} /><Aguada y={UC - 1100} op={0.6} />
      <path d={pliegue(UC - dp, US - dp * 0.8, 18)} fill="#33191A" opacity="0.92" filter="url(#paP)" /><path d={pliegue(UC - dp - 96, US - dp - 40, 8)} fill="#4A2A22" opacity="0.6" filter="url(#paP)" />
      <path d={trazo(borde(UC, US, -25, 16, 5), 12, 4)} fill="#F2B7A0" opacity="0.8" />
    </g>
    <path d={trazo(borde(UC, US, 0, 18, 5), 30, 11, { amp: 2 })} fill={OUT} />
    <path d={arriba.join('')} fill={OUT} filter="url(#paP)" />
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
// Haz de linterna: cono con centro más claro, borde marcado y polvo dentro. de (x,y) a (x2,y2) con radio r2
export const HazLinterna = ({ x, y, x2, y2, r1 = 22, r2 = 190, op = 1, id = 'hz', polvo = 0 }) => { const a = Math.atan2(y2 - y, x2 - x) + Math.PI / 2, c = Math.cos(a), s = Math.sin(a);
  const g = (a * 180) / Math.PI, h = (m) => `M${x + c * r1 * m} ${y + s * r1 * m} L${x - c * r1 * m} ${y - s * r1 * m} L${x2 - c * r2 * m} ${y2 - s * r2 * m} A${r2 * m} ${r2 * m * 0.9} ${g} 0 1 ${x2 + c * r2 * m} ${y2 + s * r2 * m}Z`;
  return <g opacity={op}><defs><filter id={`${id}w`} filterUnits="userSpaceOnUse" x="0" y="300" width="1080" height="1300"><feTurbulence type="fractalNoise" baseFrequency="0.016" numOctaves="3" seed="9" result="n" /><feDisplacementMap in="SourceGraphic" in2="n" scale="15" xChannelSelector="R" yChannelSelector="G" /><feGaussianBlur stdDeviation="1.6" /></filter><linearGradient id={id} gradientUnits="userSpaceOnUse" x1={x} y1={y} x2={x2 + (x2 - x) * 0.45} y2={y2 + (y2 - y) * 0.45}><stop offset="0" stopColor="#FFF9DC" stopOpacity="0.95" /><stop offset="0.45" stopColor="#FFE58A" stopOpacity="0.62" /><stop offset="1" stopColor="#FFD65A" stopOpacity="0.34" /></linearGradient></defs>
    <g filter={`url(#${id}w)`}><path d={h(1)} fill={`url(#${id})`} /><path d={h(0.6)} fill={`url(#${id})`} opacity="0.75" /></g>
    {polvo ? Array.from({ length: 9 }, (_, i) => { const t = 0.2 + 0.7 * azar(i + 4), k = (azar(i + 40) - 0.5) * 1.5, r = r1 + (r2 - r1) * t; return <circle key={i} cx={x + (x2 - x) * t + c * r * k} cy={y + (y2 - y) * t + s * r * k - polvo * (0.4 + azar(i))} r={2.5 + 3 * azar(i + 8)} fill="#FFFFFF" opacity="0.85" />; }) : null}
    <circle cx={x} cy={y} r={r1 * 1.7} fill="#FFF3B0" opacity="0.45" /><circle cx={x} cy={y} r={r1 * 0.95} fill="#FFFFFF" opacity="0.9" /></g>; };
// Anillo fino del golpe: círculo de 3 px que crece y sale de cuadro en 5 cuadros. t 0…1
export const Anillo = ({ cx = 540, cy = 800, t = 0 }) => (t > 0 && t < 1 ? <path d={trazo(Array.from({ length: 121 }, (_, i) => { const a = (i / 120) * 6.4 - 1, r = 180 + 1050 * t; return [cx + Math.cos(a) * r, cy + Math.sin(a) * r]; }), 5, 3, { amp: 3, paso: 160 })} fill="#FFFDF4" opacity={0.95 - 0.35 * t} /> : null);
