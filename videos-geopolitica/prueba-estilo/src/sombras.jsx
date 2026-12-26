// Luz del plano sobre los personajes. No toca su dibujo: va ENCIMA, recortada a su silueta.
// Sombra dura violeta en multiply, una forma por volumen, siempre del lado contrario a la luz.
import React from 'react';
import { BRAZOS_NICO, BRAZOS_RAMIRO, BRAZOS_MANOLO } from './personajes';
export const VIOLETA = { dia: '#B0A7C8', noche: '#8A80A8' };
const brazos = (q) => ({ nico: BRAZOS_NICO, ramiro: BRAZOS_RAMIRO, manolo: BRAZOS_MANOLO })[q];
// Dibujadas para luz desde la izquierda; lado −1 las pone en espejo. Coordenadas del propio personaje.
const CARA = {
  nico: ['M52 -200 C20 -150 60 -112 66 -72 C84 -30 74 22 60 58 C46 92 16 112 -18 122 L-10 170 L190 170 L190 -200Z', 'M-104 -44 L-98 -2 Q-82 6 -68 2 Q-50 -8 -34 -6 Q-12 -14 8 -10 Q32 -14 48 -4 Q62 6 78 8 L110 10 L104 -44Z'],
  ramiro: ['M40 -150 C52 -110 64 -70 66 -20 C74 34 58 84 40 106 C24 122 4 130 -14 134 L-6 180 L190 180 L190 -150Z', 'M-112 -24 L-104 2 Q-60 -12 -8 -8 Q50 -4 112 14 L114 -24Z'],
  manolo: ['M36 -160 C56 -120 48 -84 40 -52 C58 -8 60 46 40 84 C28 108 8 120 -12 128 L0 180 L190 180 L190 -160Z', 'M-100 -52 L-90 -2 Q-76 -14 -62 -8 Q-52 -26 -30 -26 Q-14 -34 4 -30 Q24 -38 44 -30 Q62 -34 84 -20 L104 -8 L104 -70Z'],
};
const CUERPO = {
  nico: 'M-34 78 Q-16 150 34 148 Q42 138 46 118 C38 200 52 300 40 400 L38 470 L140 480 L140 78Z M-46 452 Q-30 560 -40 690 L-44 850 L-2 850 L-4 470Z M40 470 Q58 560 50 690 L50 850 L150 850 L140 470Z',
  ramiro: 'M-34 82 Q-10 148 26 134 L52 120 C38 200 60 320 44 400 L46 470 L150 480 L150 82Z M-44 456 Q-34 620 -50 780 L-46 850 L-4 850 L-4 460Z M46 456 Q62 620 56 780 L60 850 L160 850 L150 456Z',
  manolo: 'M-20 80 Q0 128 30 122 L42 116 C30 200 44 320 30 440 L30 500 L130 500 L130 80Z M-34 470 L-38 830 L-6 830 L-6 470Z M42 470 L46 830 L140 830 L130 470Z',
};
// contraluz: la lámpara está detrás de él (o delante, si lo vemos de espaldas): todo en sombra menos lo alto de cada volumen
const CONTRA = {
  cara: 'M-190 34 Q-150 -8 -112 -14 Q-96 -56 -64 -58 Q-40 -96 0 -88 Q44 -98 66 -60 Q98 -58 112 -16 Q150 -10 190 30 L190 200 L-190 200Z',
  cuerpo: 'M-200 236 Q-128 214 -104 168 Q-60 142 -30 150 Q0 158 34 148 Q64 142 104 166 Q126 214 200 230 L200 900 L-200 900Z',
};
const camino = (b) => (typeof b[0] === 'string' ? b[0] : `M${b.map((p) => p.join(' ')).join(' L')}`), manoDe = (b) => (typeof b[0] === 'string' ? b[1] : b[2]);
export const Sombreado = ({ id, quien, parte, pose, silueta, lado = 1, modo = 'lado', color = VIOLETA.noche, op = 1 }) => {
  const k = `sm${id}${parte}`, P = Array.isArray(pose) ? pose : brazos(quien)[pose] || brazos(quien).normal;
  return <g>
    <defs>
      <mask id={k} maskUnits="userSpaceOnUse" x="-460" y="-260" width="920" height="1160" style={{ maskType: 'alpha' }}>{silueta}</mask>
      <filter id={`${k}f`} filterUnits="userSpaceOnUse" x="-460" y="-260" width="920" height="1160"><feTurbulence type="fractalNoise" baseFrequency="0.028" numOctaves="2" seed="8" result="n" /><feDisplacementMap in="SourceGraphic" in2="n" scale="11" xChannelSelector="R" yChannelSelector="G" /></filter>
    </defs>
    <g mask={`url(#${k})`} style={{ mixBlendMode: 'multiply' }} opacity={op}><g filter={`url(#${k}f)`}><g transform={lado < 0 ? 'scale(-1 1)' : undefined} fill={color}>
      {modo === 'contra' ? <path d={CONTRA[parte]} /> : parte === 'cara' ? CARA[quien].map((d) => <path key={d} d={d} />) : <>
        <path d={CUERPO[quien]} />
        {P.map((b, i) => { const m = manoDe(b); return <g key={i} transform={lado < 0 ? 'scale(-1 1)' : undefined}><path d={camino(b)} transform={`translate(${lado * 17} 6)`} stroke={color} strokeWidth="25" fill="none" strokeLinejoin="round" /><ellipse cx={m[0] + lado * 13} cy={m[1] + 9} rx="15" ry="20" /></g>; })}</>}
    </g></g></g>
  </g>;
};
// Borde de luz solo en el arco (unos 120°) que mira a la lámpara, grosor irregular de 0 a `px` píxeles. ang: 0 = derecha, −90 = arriba
export const BordeLuz = ({ id, ang = -120, px = 6, escala = 1, color = '#FFDFA6', op = 0.9 }) => { const w = px / escala, r = (ang * Math.PI) / 180;
  return <filter id={id} filterUnits="userSpaceOnUse" x="-460" y="-260" width="920" height="1200" colorInterpolationFilters="sRGB">
    <feMorphology in="SourceAlpha" operator="erode" radius="4.5" result="a" />
    <feOffset in="a" dx={-Math.cos(r) * w * 2} dy={-Math.sin(r) * w * 2} result="o" /><feMorphology in="o" operator="dilate" radius={w} result="d" />
    <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="6" result="n" /><feDisplacementMap in="d" in2="n" scale={w * 3.2} xChannelSelector="R" yChannelSelector="G" result="e" />
    <feComposite in="a" in2="e" operator="out" result="b" /><feFlood floodColor={color} floodOpacity={op} /><feComposite in2="b" operator="in" result="B" />
    <feMerge><feMergeNode in="SourceGraphic" /><feMergeNode in="B" /></feMerge>
  </filter>; };
// Sombra proyectada: la silueta del personaje tumbada en el suelo. (x,y) = pies en pantalla · k = hacia dónde cae (+ derecha) · alto: + se aleja, − viene hacia cámara
export const SombraSuelo = ({ id, x, y, k = 0.7, alto = 0.35, color = '#6F6590', op = 0.6, children }) => <g>
  <defs><filter id={`ss${id}`} x="-20%" y="-20%" width="140%" height="140%" colorInterpolationFilters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="12" result="n" /><feDisplacementMap in="SourceAlpha" in2="n" scale="16" xChannelSelector="R" yChannelSelector="G" result="d" /><feGaussianBlur in="d" stdDeviation="1.6" result="b" /><feFlood floodColor={color} /><feComposite in2="b" operator="in" /></filter></defs>
  <g opacity={op} filter={`url(#ss${id})`}><g transform={`translate(${x} ${y}) matrix(1 0 ${-k} ${alto} 0 0) translate(${-x} ${-y})`}>{children}</g></g>
</g>;
