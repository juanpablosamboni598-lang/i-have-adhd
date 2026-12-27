// Luz del plano sobre los personajes. No toca su dibujo: va ENCIMA, recortada a su silueta.
// Sombra dura violeta en multiply, una forma por volumen, siempre del lado contrario a la luz.
import React from 'react';
import { BRAZOS_NICO, BRAZOS_RAMIRO, BRAZOS_MANOLO } from './personajes';
export const VIOLETA = { dia: '#A296C0', noche: '#857AA6' };
const brazos = (q) => ({ nico: BRAZOS_NICO, ramiro: BRAZOS_RAMIRO, manolo: BRAZOS_MANOLO })[q];
// Dibujadas para luz desde la izquierda; lado −1 las pone en espejo. Coordenadas del propio personaje.
// Una forma por volumen, de curva LISA y borde duro: media luna en la cabeza, franja en el torso, media manga y media pierna.
const CARA = {
  nico: 'M14 -210 C84 -160 96 -60 80 6 C66 66 30 108 -34 126 L-20 190 L200 190 L200 -210Z',
  ramiro: 'M10 -190 C78 -140 88 -50 78 10 C66 78 28 114 -34 134 L-20 190 L200 190 L200 -190Z',
  manolo: 'M4 -190 C62 -140 70 -50 60 4 C50 70 22 104 -30 130 L-16 190 L200 190 L200 -190Z',
};
// media cara: la luz le entra de lado y el corte baja por la nariz
const MEDIA = 'M-6 -190 C16 -130 14 -50 6 4 C2 26 -12 46 -10 58 C-4 70 4 84 2 104 C0 120 -6 128 -14 140 L200 190 L200 -190Z';
const CUERPO = {
  nico: 'M-42 82 C-26 136 24 148 46 158 C62 220 58 340 42 480 L160 480 L160 82Z M-46 452 C-30 560 -40 690 -44 850 L-2 850 L-4 470Z M40 470 C56 560 50 690 50 850 L150 850 L140 470Z',
  ramiro: 'M-42 86 C-26 140 28 150 50 162 C70 240 64 350 46 480 L170 480 L170 86Z M-40 456 C-34 620 -46 760 -46 850 L-4 850 L-4 460Z M48 456 C62 620 58 760 60 850 L170 850 L160 456Z',
  manolo: 'M-30 82 C-16 126 20 134 36 146 C48 220 44 340 28 500 L140 500 L140 82Z M-34 470 L-38 830 L-6 830 L-6 470Z M42 470 L46 830 L140 830 L130 470Z',
};
const camino = (b) => (typeof b[0] === 'string' ? b[0] : `M${b.map((p) => p.join(' ')).join(' L')}`), manoDe = (b) => (typeof b[0] === 'string' ? b[1] : b[2]);
export const Sombreado = ({ id, quien, parte, pose, silueta, lado = 1, modo = 'lado', color = VIOLETA.noche, op = 1 }) => {
  const k = `sm${id}${parte}`, P = Array.isArray(pose) ? pose : brazos(quien)[pose] || brazos(quien).normal;
  return <g>
    <defs>
      <mask id={k} maskUnits="userSpaceOnUse" x="-460" y="-260" width="920" height="1160" style={{ maskType: 'alpha' }}>{silueta}</mask>
    </defs>
    <g mask={`url(#${k})`} style={{ mixBlendMode: 'multiply' }} opacity={op}><g><g transform={lado < 0 ? 'scale(-1 1)' : undefined} fill={color}>
      {parte === 'cara' ? <path d={modo === 'media' ? MEDIA : CARA[quien]} /> : <>
        <path d={CUERPO[quien]} />
        {P.map((b, i) => { const m = manoDe(b); return <g key={i} transform={lado < 0 ? 'scale(-1 1)' : undefined}><path d={camino(b)} transform={`translate(${lado * 17} 6)`} stroke={color} strokeWidth="25" fill="none" strokeLinejoin="round" /><ellipse cx={m[0] + lado * 13} cy={m[1] + 9} rx="15" ry="20" /></g>; })}</>}
    </g></g></g>
  </g>;
};
// Borde de luz: una línea clara y fina POR FUERA del contorno, solo del lado de la lámpara. ang: 0 = derecha, −90 = arriba
export const BordeLuz = ({ id, ang = -120, px = 5, escala = 1, color = '#FFE3B0', op = 1 }) => { const w = px / escala / 2, r = (ang * Math.PI) / 180;
  return <filter id={id} filterUnits="userSpaceOnUse" x="-460" y="-260" width="920" height="1200" colorInterpolationFilters="sRGB">
    <feMorphology in="SourceAlpha" operator="dilate" radius={w} result="a" /><feOffset in="a" dx={Math.cos(r) * w * 1.15} dy={Math.sin(r) * w * 1.15} result="o" />
    <feFlood floodColor={color} floodOpacity={op} /><feComposite in2="o" operator="in" result="B" /><feMerge><feMergeNode in="B" /><feMergeNode in="SourceGraphic" /></feMerge>
  </filter>; };
// Sombra proyectada: la silueta del personaje tumbada en el suelo. (x,y) = pies en pantalla · k = hacia dónde cae (+ derecha) · alto: + se aleja, − viene hacia cámara
export const SombraSuelo = ({ id, x, y, k = 0.7, alto = 0.35, color = '#6A6088', op = 0.72, children }) => <g>
  <defs><filter id={`ss${id}`} x="-20%" y="-20%" width="140%" height="140%" colorInterpolationFilters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="12" result="n" /><feDisplacementMap in="SourceAlpha" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G" result="d0" /><feMorphology in="d0" operator="dilate" radius="7 4" result="d" /><feGaussianBlur in="d" stdDeviation="1.2" result="b" /><feFlood floodColor={color} /><feComposite in2="b" operator="in" /></filter></defs>
  <g opacity={op} filter={`url(#ss${id})`}><g transform={`translate(${x} ${y}) matrix(1 0 ${-k} ${alto} 0 0) translate(${-x} ${-y})`}>{children}</g></g>
</g>;
