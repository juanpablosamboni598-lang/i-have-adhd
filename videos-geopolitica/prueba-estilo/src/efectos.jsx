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

// Vista desde los ojos de Nico: dos párpados como cortina. cierre 0 abierto … 1 cerrado.
export const Parpados = ({ cierre = 0.3, cy = 960 }) => {
  const ap = (1 - cierre) * 900, ys = cy - ap, yi = cy + ap * 0.82, c = 250 * (1 - cierre) + 20;
  const p1 = mezcla(SK[2], '#141A3C', 0.2), p2 = mezcla(SK[2], '#141A3C', 0.45), pliegue = (y, s) => `M-40 ${y} Q540 ${y - s * 2 * c} 1120 ${y}`;
  return <g>
    <path d={`M-40 -40 H1120 V${ys + c} Q540 ${ys - c} -40 ${ys + c}Z`} fill={p1} stroke={OUT} strokeWidth="26" />
    <path d={pliegue(ys + c - 26, 1)} stroke="#FFE0A0" strokeWidth="7" fill="none" opacity="0.55" />
    <path d={pliegue(ys + c - 215, 0.9)} stroke={OUT} strokeWidth="12" fill="none" opacity="0.8" />
    <path d={`M-40 -40 H1120 V${ys + c - 120} Q540 ${ys - c - 120} -40 ${ys + c - 120}Z`} fill={p2} opacity="1" />
    <path d={`M-40 ${ys + c + 26} Q540 ${ys - c + 26} 1120 ${ys + c + 26}`} stroke="#0A0812" strokeWidth="40" opacity="0.35" fill="none" />
    <path d={`M-40 1960 H1120 V${yi - c * 0.7} Q540 ${yi + c * 0.7} -40 ${yi - c * 0.7}Z`} fill={p1} stroke={OUT} strokeWidth="22" />
    <path d={pliegue(yi - c * 0.7 + 22, -0.7)} stroke="#FFE0A0" strokeWidth="7" fill="none" opacity="0.45" />
    <path d={`M-40 1960 H1120 V${yi - c * 0.7 + 90} Q540 ${yi + c * 0.7 + 90} -40 ${yi - c * 0.7 + 90}Z`} fill={p2} opacity="1" />
  </g>;
};

// Primerísimo del ojo de Nico (mismo ojo del diseño: óvalo 22×27, iris verde, dos brillos), con trazo afinado.
// caida 0 = párpado sostenido … 1 = cerrado · rojez 0…1 · reflejo = nodo dentro de la pupila
export const OjoGigante = ({ cx = 540, cy = 930, r = 15.4, caida = 0.06, rojez = 1, iris = 11.5, tiembla = 0, children, reflejo }) => {
  const rx = 22 * r, ry = 27 * r, ri = iris * r, yl = cy - ry + 2 * ry * caida, x = cx + tiembla;
  const vena = (a, l, k) => { const s = Math.cos(a), q = Math.sin(a), X = cx + s * rx, Y = cy + q * ry, n = [-q, s]; const P = (u, v) => `${(X - s * l * u + n[0] * v).toFixed(0)} ${(Y - q * l * u + n[1] * v).toFixed(0)}`;
    return <path key={a} d={`M${P(0, 0)} L${P(0.25, k)} L${P(0.5, -k)} L${P(0.75, k * 0.8)} L${P(1, 0)} M${P(0.5, -k)} L${P(0.7, -k * 2.6)} M${P(0.25, k)} L${P(0.5, k * 2.6)}`} stroke="#E8344A" strokeWidth="7" fill="none" strokeLinecap="round" strokeLinejoin="round" />; };
  return <g>
    <defs>
      <radialGradient id="ogI" cx="0.5" cy="0.7" r="0.75">{COLOR.NICO.IRIS.map((c, i) => <stop key={c} offset={[0, 0.55, 1][i]} stopColor={c} />)}</radialGradient>
      <clipPath id="ogC"><ellipse cx={cx} cy={cy} rx={rx} ry={ry} /></clipPath><clipPath id="ogP"><circle cx={x} cy={cy + 40} r={ri * 0.56} /></clipPath>
    </defs>
    <ellipse cx={cx} cy={cy} rx={rx + 46} ry={ry + 52} fill="#E98C78" opacity={0.55 * rojez} />
    <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="#FFFFFF" stroke={OUT} strokeWidth="22" />
    <g clipPath="url(#ogC)">
      <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke="#F6A5A0" strokeWidth={90 * rojez} opacity="0.55" />
      <g opacity={rojez}>{[[0.15, 120, 14], [0.75, 150, 14], [1.35, 110, 12], [2.0, 150, 14], [2.65, 130, 14], [3.3, 120, 12], [5.9, 120, 12]].map((v) => vena(...v))}</g>
      <circle cx={x} cy={cy + 34} r={ri} fill="url(#ogI)" stroke={OUT} strokeWidth="9" />
      <circle cx={x} cy={cy + 40} r={ri * 0.56} fill="#0A0812" />
      <g clipPath="url(#ogP)">{reflejo}</g>
      <circle cx={x - ri * 0.42} cy={cy - 40} r={r * 2.6} fill="#FFFFFF" /><circle cx={x + ri * 0.5} cy={cy + 34 + ri * 0.5} r={r * 1.5} fill="#FFFFFF" />
      <path d={`M${cx - rx - 40} ${cy - ry - 60} H${cx + rx + 40} V${yl + 52} Q${cx} ${yl - 26} ${cx - rx - 40} ${yl + 52}Z`} fill={OUT} opacity="0.22" transform="translate(0 44)" />
      <path d={`M${cx - rx - 40} ${cy - ry - 60} H${cx + rx + 40} V${yl + 52} Q${cx} ${yl - 26} ${cx - rx - 40} ${yl + 52}Z`} fill={SK[1]} stroke={OUT} strokeWidth="18" />
    </g>
    <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke={OUT} strokeWidth="22" />
    {children}
  </g>;
};
// Haz de linterna con dos tonos duros. de (x,y) a (x2,y2) con radio r2
export const HazLinterna = ({ x, y, x2, y2, r1 = 22, r2 = 190, op = 1 }) => { const a = Math.atan2(y2 - y, x2 - x) + Math.PI / 2, c = Math.cos(a), s = Math.sin(a);
  const g = (a * 180) / Math.PI, h = (m) => `M${x + c * r1 * m} ${y + s * r1 * m} L${x - c * r1 * m} ${y - s * r1 * m} L${x2 - c * r2 * m} ${y2 - s * r2 * m} A${r2 * m} ${r2 * m * 0.9} ${g} 0 1 ${x2 + c * r2 * m} ${y2 + s * r2 * m}Z`;
  return <g opacity={op}><path d={h(1)} fill="#FFF3B0" opacity="0.24" /><path d={h(0.62)} fill="#FFF9DC" opacity="0.26" /></g>; };
// Golpe: rayos duros desde el centro. fuerza 1 → 0 en 6 cuadros.
export const Golpe = ({ cx = 540, cy = 800, fuerza = 1, color = '#FFF3C4' }) => <g opacity={fuerza}>{Array.from({ length: 22 }, (_, i) => { const a = (i / 22) * 6.283 + azar(i) * 0.12, w = 0.035 + azar(i + 5) * 0.05, r = 470 + azar(i + 8) * 180; const P = (g, d) => `${cx + Math.cos(g) * d},${cy + Math.sin(g) * d * 1.35}`; return <polygon key={i} points={`${P(a, r)} ${P(a - w, 1500)} ${P(a + w, 1500)}`} fill={color} />; })}</g>;
