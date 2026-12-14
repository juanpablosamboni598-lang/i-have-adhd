import React from 'react';
import {useCurrentFrame, useVideoConfig, random, interpolate, Easing} from 'remotion';

// Cámara viva: deriva lenta (push-in), sacudidas puntuales y tilt opcional.
// sacudidas: [{seg, fuerza: px a 1080, dur: seg}]  (ej. asombro, impacto)
export const Camara = ({children, pushIn = 0.05, durSeg, sacudidas = [], tilt = null}) => {
  const f = useCurrentFrame(); const {fps, width, durationInFrames} = useVideoConfig();
  const total = (durSeg ? durSeg * fps : durationInFrames);
  const k = width / 1080;
  // 1.05 de margen: las sacudidas nunca dejan ver los bordes
  const zoom = 1.05 + pushIn * interpolate(f, [0, total], [0, 1], {extrapolateRight: 'clamp', easing: Easing.inOut(Easing.sin)});
  let dx = 0, dy = 0, rot = 0;
  for (const s of sacudidas) {
    const a = s.seg * fps, d = (s.dur || 0.35) * fps;
    if (f >= a && f < a + d) {
      const caida = 1 - (f - a) / d; const F = (s.fuerza || 18) * k * caida * caida;
      dx += (random(`x${f}${a}`) - 0.5) * 2 * F; dy += (random(`y${f}${a}`) - 0.5) * 2 * F;
      rot += (random(`r${f}${a}`) - 0.5) * 0.6 * caida;
    }
  }
  const ty = tilt ? interpolate(f, [tilt.ini * fps, tilt.fin * fps], [tilt.desde || 0, tilt.hasta || 0],
    {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)}) * k : 0;
  return (
    <div style={{position: 'absolute', inset: 0, overflow: 'hidden'}}>
      <div style={{position: 'absolute', inset: 0, transform: `translate(${dx}px, ${dy + ty}px) rotate(${rot}deg) scale(${zoom})`}}>
        {children}
      </div>
    </div>
  );
};
