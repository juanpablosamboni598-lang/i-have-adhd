import React from 'react';
import {AbsoluteFill, Img, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';

// capas (de atrás hacia delante): [{src, prof: 0..1.5, blur: px, escala, x, y, ancho}]
//   prof 0 = fondo lejano (casi quieto), 1 = personaje, >1 = primer plano (se mueve más y va desenfocado).
// mov: desplazamiento de cámara en px (a 1080) durante el plano: {x, y}
export const Parallax = ({capas, mov = {x: -40, y: 0}, durSeg}) => {
  const f = useCurrentFrame(); const {fps, width, durationInFrames} = useVideoConfig();
  const p = interpolate(f, [0, (durSeg ? durSeg * fps : durationInFrames)], [0, 1], {extrapolateRight: 'clamp'});
  const k = width / 1080;
  return (
    <AbsoluteFill>
      {capas.map((c, i) => {
        const prof = c.prof ?? i / Math.max(1, capas.length - 1);
        const x = (c.x || 0) * k + mov.x * k * prof * p, y = (c.y || 0) * k + mov.y * k * prof * p;
        const esc = (c.escala || 1) * (1 + 0.04 * prof * p);
        return (
          <AbsoluteFill key={i} style={{transform: `translate(${x}px, ${y}px) scale(${esc})`,
            filter: c.blur ? `blur(${c.blur * k}px)` : undefined}}>
            {c.render ? c.render() : <Img src={c.src} style={{position: 'absolute', left: '50%', bottom: c.abajo ?? undefined,
              top: c.abajo === undefined ? '50%' : undefined, width: (c.ancho || 1) * width,
              transform: `translate(-50%, ${c.abajo === undefined ? '-50%' : '0'})`}} />}
          </AbsoluteFill>
        );
      })}
    </AbsoluteFill>
  );
};
