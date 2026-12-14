import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {ESTILOS} from './estilos';

// Paso de color final (envuelve TODO el video): saturación/contraste, calidez, bloom suave, viñeta y grano animado.
export const PasoColor = ({children, canal = 'shorts', grado: g2 = {}}) => {
  const f = useCurrentFrame(); const g = {...ESTILOS[canal].grado, ...g2};
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{filter: `saturate(${g.saturacion}) contrast(${g.contraste})`}}>
        {children}
        {g.bloom > 0 && <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 35%, rgba(255,214,150,1) 0%, rgba(255,214,150,0) 55%)',
          mixBlendMode: 'screen', opacity: g.bloom}} />}
      </AbsoluteFill>
      <AbsoluteFill style={{backgroundColor: '#FF9A3C', mixBlendMode: 'soft-light', opacity: g.calidez}} />
      <AbsoluteFill style={{background: `radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,${g.vineta}) 100%)`}} />
      <svg style={{position: 'absolute', inset: 0, width: '100%', height: '100%', opacity: g.grano, mixBlendMode: 'overlay'}}>
        <filter id="granoPC"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={f % 97} stitchTiles="stitch" /></filter>
        <rect width="100%" height="100%" filter="url(#granoPC)" />
      </svg>
    </AbsoluteFill>
  );
};
