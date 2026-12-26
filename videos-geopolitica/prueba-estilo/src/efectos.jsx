import React from 'react';
import { OUT, COLOR } from './personajes';
import { azar, mezcla } from './mundo';
const SK = COLOR.NICO.SK;

// Una capa a pantalla completa. apagado 0…1 = tiempo congelado (saturación 1 → 0,2). desenfoque en px.
export const Capa = ({ children, apagado = 0, desenfoque = 0, zoom = 1, dx = 0, dy = 0, origen = '540px 800px', brillo }) => {
  const f = [apagado ? `saturate(${1 - 0.8 * apagado}) brightness(${brillo ?? 1 + 0.12 * apagado})` : '', desenfoque ? `blur(${desenfoque}px)` : ''].join(' ').trim();
  return <svg viewBox="0 0 1080 1920" width="1080" height="1920" style={{ position: 'absolute', left: 0, top: 0, overflow: 'hidden', filter: f || undefined, transform: `translate(${dx}px,${dy}px) scale(${zoom * (1 + desenfoque * 0.005)})`, transformOrigin: origen }}>{children}</svg>;
};
// Tinte azul grisáceo del congelado: va encima del fondo y debajo de los personajes.
export const Tinte = ({ op = 0.5, color = '#46609C' }) => <div style={{ position: 'absolute', inset: 0, background: color, opacity: op, mixBlendMode: 'color' }} />;
// Luz de personaje: sombra dura de un tono por un lado y borde de luz por el otro. No cambia sus colores.
export const LuzPersonaje = ({ id, sombra = '#1B2050', opS = 0.3, dxS = 22, dyS = -10, borde = '#FFC65A', opB = 0.95, dxB = -7, dyB = 5 }) => (
  <filter id={id} x="-20%" y="-10%" width="140%" height="120%" colorInterpolationFilters="sRGB">
    <feMorphology in="SourceAlpha" operator="erode" radius="2" result="a" />
    <feOffset in="a" dx={-dxS} dy={dyS} result="o1" /><feComposite in="a" in2="o1" operator="out" result="s" /><feFlood floodColor={sombra} floodOpacity={opS} /><feComposite in2="s" operator="in" result="S" />
    <feOffset in="a" dx={-dxB} dy={dyB} result="o2" /><feComposite in="a" in2="o2" operator="out" result="b" /><feFlood floodColor={borde} floodOpacity={opB} /><feComposite in2="b" operator="in" result="B" />
    <feMerge><feMergeNode in="SourceGraphic" /><feMergeNode in="S" /><feMergeNode in="B" /></feMerge>
  </filter>
);
export const Vineta = ({ op = 0.6, color = '#0A0C22', cy = 0.46 }) => <Capa><defs><radialGradient id="vin" cx="0.5" cy={cy} r="0.72"><stop offset="0.5" stopColor={color} stopOpacity="0" /><stop offset="1" stopColor={color} stopOpacity={op} /></radialGradient></defs><rect width="1080" height="1920" fill="url(#vin)" /></Capa>;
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
  return <g>
    <defs>
      <linearGradient id="paS" gradientUnits="userSpaceOnUse" x1="0" y1={UC + 20} x2="0" y2={UC - 620}><stop offset="0" stopColor={claro} /><stop offset="0.16" stopColor={p1} /><stop offset="0.5" stopColor={p2} /><stop offset="1" stopColor={p3} /></linearGradient>
      <linearGradient id="paI" gradientUnits="userSpaceOnUse" x1="0" y1={LC - 20} x2="0" y2={LC + 520}><stop offset="0" stopColor={claro} /><stop offset="0.2" stopColor={p1} /><stop offset="0.55" stopColor={p2} /><stop offset="1" stopColor={p3} /></linearGradient>
      <filter id="paB" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="26" /></filter>
      <clipPath id="paCS"><path d={`${arco(UC, US)} V-900 H-60Z`} /></clipPath><clipPath id="paCI"><path d={`${arco(LC, LS)} V2900 H-60Z`} /></clipPath>
    </defs>
    {/* sombra blanda que el párpado y sus pestañas echan sobre lo que se ve */}
    <path d={arco(UC, US, 40)} stroke="#0A0812" strokeWidth="110" opacity="0.55" fill="none" filter="url(#paB)" />
    <path d={arco(LC, LS, -14)} stroke="#0A0812" strokeWidth="50" opacity="0.4" fill="none" filter="url(#paB)" />
    {/* párpado de abajo */}
    <path d={`${arco(LC, LS)} V2900 H-60Z`} fill="url(#paI)" />
    <g clipPath="url(#paCI)">
      <path d={arco(LC, LS, 92)} stroke={p3} strokeWidth="46" opacity="0.5" fill="none" filter="url(#paB)" />
      <path d={pliegue(LC + 84, LS + 70, 13)} fill={OUT} opacity="0.55" /><path d={pliegue(LC + 176, LS + 130, 9)} fill={OUT} opacity="0.28" />
      <path d={arco(LC, LS, 20)} stroke="#F2B7A0" strokeWidth="13" fill="none" opacity="0.75" />
    </g>
    <path d={arco(LC, LS)} stroke={OUT} strokeWidth="16" fill="none" />
    <path d={abajo.join('')} fill={OUT} />
    {/* párpado de arriba: volumen con luz en el borde, pliegue hondo y otro suave */}
    <path d={`${arco(UC, US)} V-900 H-60Z`} fill="url(#paS)" />
    <g clipPath="url(#paCS)">
      <path d={arco(UC, US, -dp - 34)} stroke={p3} strokeWidth="80" opacity="0.7" fill="none" filter="url(#paB)" />
      <path d={arco(UC, US, -62)} stroke="#FFD9B0" strokeWidth="26" opacity="0.3" fill="none" filter="url(#paB)" />
      <path d={pliegue(UC - dp, US - dp * 0.8, 20)} fill={OUT} opacity="0.85" />
      <path d={pliegue(UC - dp - 96, US - dp - 40, 10)} fill={OUT} opacity="0.35" />
      <path d={arco(UC, US, -24)} stroke="#F2B7A0" strokeWidth="12" fill="none" opacity="0.7" />
    </g>
    <path d={arco(UC, US)} stroke={OUT} strokeWidth="30" fill="none" />
    <path d={arriba.join('')} fill={OUT} />
  </g>;
};

// Primerísimo del ojo de Nico (mismo ojo del diseño: óvalo 22×27, iris verde, dos brillos), con trazo afinado.
// caida 0 = párpado sostenido … 1 = cerrado · rojez 0…1 · reflejo = nodo dentro de la pupila
export const OjoGigante = ({ cx = 540, cy = 930, r = 15.4, caida = 0.06, rojez = 1, iris = 11.5, tiembla = 0, children, reflejo }) => {
  const rx = 22 * r, ry = 27 * r, ri = iris * r, yl = cy - ry + 2 * ry * caida, x = cx + tiembla, cerrado = Math.min(1, Math.max(0, (caida - 0.72) / 0.25));
  const vena = (a, l, k) => { const s = Math.cos(a), q = Math.sin(a), X = cx + s * rx, Y = cy + q * ry, n = [-q, s]; const P = (u, v) => `${(X - s * l * u + n[0] * v).toFixed(0)} ${(Y - q * l * u + n[1] * v).toFixed(0)}`;
    return <path key={a} d={`M${P(0, 0)} L${P(0.25, k)} L${P(0.5, -k)} L${P(0.75, k * 0.8)} L${P(1, 0)} M${P(0.5, -k)} L${P(0.7, -k * 2.6)} M${P(0.25, k)} L${P(0.5, k * 2.6)}`} stroke="#E8344A" strokeWidth="7" fill="none" strokeLinecap="round" strokeLinejoin="round" />; };
  return <g>
    <defs>
      <radialGradient id="ogI" cx="0.5" cy="0.7" r="0.75">{COLOR.NICO.IRIS.map((c, i) => <stop key={c} offset={[0, 0.55, 1][i]} stopColor={c} />)}</radialGradient>
      <clipPath id="ogC"><ellipse cx={cx} cy={cy} rx={rx} ry={ry} /></clipPath><clipPath id="ogP"><circle cx={x} cy={cy + 40} r={ri * 0.56} /></clipPath>
    </defs>
    <ellipse cx={cx} cy={cy} rx={rx + 46} ry={ry + 52} fill="#E98C78" opacity={0.55 * rojez} />
    <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="#FFFFFF" stroke={OUT} strokeWidth="22" opacity={1 - cerrado} />
    <g clipPath="url(#ogC)">
      <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke="#F6A5A0" strokeWidth={90 * rojez} opacity="0.55" />
      <g opacity={rojez}>{[[0.15, 120, 14], [0.75, 150, 14], [1.35, 110, 12], [2.0, 150, 14], [2.65, 130, 14], [3.3, 120, 12], [5.9, 120, 12]].map((v) => vena(...v))}</g>
      <circle cx={x} cy={cy + 34} r={ri} fill="url(#ogI)" stroke={OUT} strokeWidth="9" />
      <circle cx={x} cy={cy + 40} r={ri * 0.56} fill="#0A0812" />
      <g clipPath="url(#ogP)">{reflejo}</g>
      <circle cx={x - ri * 0.42} cy={cy - 40} r={r * 2.6} fill="#FFFFFF" /><circle cx={x + ri * 0.5} cy={cy + 34 + ri * 0.5} r={r * 1.5} fill="#FFFFFF" />
      <path d={`M${cx - rx - 40} ${cy - ry - 60} H${cx + rx + 40} V${yl + 52} Q${cx} ${yl - 26} ${cx - rx - 40} ${yl + 52}Z`} fill={OUT} opacity="0.22" transform="translate(0 44)" />
      <path d={`M${cx - rx - 40} ${cy - ry - 60} H${cx + rx + 40} V${yl + 52} Q${cx} ${yl - 26} ${cx - rx - 40} ${yl + 52}Z`} fill={SK[1]} stroke={OUT} strokeWidth="18" strokeOpacity={1 - cerrado} />
    </g>
    {/* al cerrarse, el contorno de arriba se borra y quedan el pliegue y la línea de pestañas de abajo */}
    <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke={OUT} strokeWidth="22" opacity={1 - 0.93 * cerrado} />
    {cerrado > 0 ? <g opacity={cerrado}>
      <path d={`M${cx - rx + 30} ${cy - 40} Q${cx} ${cy - ry * 1.05} ${cx + rx - 30} ${cy - 40} Q${cx} ${cy - ry * 0.92} ${cx - rx + 30} ${cy - 40}Z`} fill={OUT} opacity="0.7" />
      <path d={`M${cx - rx} ${cy} A${rx} ${ry} 0 0 0 ${cx + rx} ${cy}`} stroke={OUT} strokeWidth="30" fill="none" strokeLinecap="round" />
      <path d={Array.from({ length: 13 }, (_, i) => { const a = Math.PI * (0.08 + i * 0.07), X = cx + rx * Math.cos(a), Y = cy + ry * Math.sin(a), l = 84, vx = Math.cos(a) * 0.9, vy = Math.sin(a) * 0.55 + 0.45, n = Math.hypot(vx, vy), ux = vx / n, uy = vy / n; return `M${X - uy * 13} ${Y + ux * 13} Q${X + ux * l * 0.6 - uy * 4} ${Y + uy * l * 0.6 + 8} ${X + ux * l} ${Y + uy * l} Q${X + ux * l * 0.5 + uy * 12} ${Y + uy * l * 0.5} ${X + uy * 13} ${Y - ux * 13}Z`; }).join('')} fill={OUT} />
    </g> : null}
    {children}
  </g>;
};
// Haz de linterna: cono con centro más claro, borde marcado y polvo dentro. de (x,y) a (x2,y2) con radio r2
export const HazLinterna = ({ x, y, x2, y2, r1 = 22, r2 = 190, op = 1, id = 'hz', polvo = 0 }) => { const a = Math.atan2(y2 - y, x2 - x) + Math.PI / 2, c = Math.cos(a), s = Math.sin(a);
  const g = (a * 180) / Math.PI, h = (m) => `M${x + c * r1 * m} ${y + s * r1 * m} L${x - c * r1 * m} ${y - s * r1 * m} L${x2 - c * r2 * m} ${y2 - s * r2 * m} A${r2 * m} ${r2 * m * 0.9} ${g} 0 1 ${x2 + c * r2 * m} ${y2 + s * r2 * m}Z`;
  const borde = (k) => `M${x + c * r1 * k} ${y + s * r1 * k} L${x2 + c * r2 * k} ${y2 + s * r2 * k}`;
  return <g opacity={op}><defs><linearGradient id={id} gradientUnits="userSpaceOnUse" x1={x} y1={y} x2={x2 + (x2 - x) * 0.45} y2={y2 + (y2 - y) * 0.45}><stop offset="0" stopColor="#FFF9DC" stopOpacity="0.95" /><stop offset="0.45" stopColor="#FFE58A" stopOpacity="0.62" /><stop offset="1" stopColor="#FFD65A" stopOpacity="0.34" /></linearGradient></defs>
    <path d={h(1)} fill={`url(#${id})`} /><path d={h(0.6)} fill={`url(#${id})`} opacity="0.75" />
    <path d={`${borde(1)} ${borde(-1)}`} stroke="#FFF9DC" strokeWidth="4" strokeLinecap="round" opacity="0.7" />
    {polvo ? Array.from({ length: 9 }, (_, i) => { const t = 0.2 + 0.7 * azar(i + 4), k = (azar(i + 40) - 0.5) * 1.5, r = r1 + (r2 - r1) * t; return <circle key={i} cx={x + (x2 - x) * t + c * r * k} cy={y + (y2 - y) * t + s * r * k - polvo * (0.4 + azar(i))} r={2.5 + 3 * azar(i + 8)} fill="#FFFFFF" opacity="0.85" />; }) : null}
    <circle cx={x} cy={y} r={r1 * 1.7} fill="#FFF3B0" opacity="0.45" /><circle cx={x} cy={y} r={r1 * 0.95} fill="#FFFFFF" opacity="0.9" /></g>; };
// Golpe: rayos duros desde el centro. fuerza 1 → 0 en 6 cuadros.
export const Golpe = ({ cx = 540, cy = 800, fuerza = 1, color = '#FFF3C4' }) => <g opacity={fuerza}>{Array.from({ length: 22 }, (_, i) => { const a = (i / 22) * 6.283 + azar(i) * 0.12, w = 0.035 + azar(i + 5) * 0.05, r = 470 + azar(i + 8) * 180; const P = (g, d) => `${cx + Math.cos(g) * d},${cy + Math.sin(g) * d * 1.35}`; return <polygon key={i} points={`${P(a, r)} ${P(a - w, 1500)} ${P(a + w, 1500)}`} fill={color} />; })}</g>;
