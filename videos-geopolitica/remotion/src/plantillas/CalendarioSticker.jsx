import React from 'react';
import {useCurrentFrame, useVideoConfig, spring, interpolate} from 'remotion';
import {ESTILOS} from './estilos';

// Sticker "DÍA N" (ficha Zost, sección 7): crema + cabecera roja, 2 anillas, inclinado +4°, arriba a la derecha,
// rebota cuando cambia el día. cambioSeg = segundo (dentro de la secuencia) en que aparece este día.
export const CalendarioSticker = ({dia, cambioSeg = 0, escala = 1, x = 0.73, y = 0.185}) => {
  const f = useCurrentFrame(); const {fps, width, height} = useVideoConfig();
  const c = ESTILOS.shorts.calendario; const k = (width / 1080) * escala;
  const s = spring({frame: f - cambioSeg * fps, fps, config: {damping: 7, stiffness: 200, mass: 0.7}});
  const W = 330 * k, H = 210 * k, borde = 7 * k;
  return (
    <div style={{position: 'absolute', left: x * width - W / 2, top: y * height - H / 2, width: W, height: H,
      transform: `rotate(4deg) scale(${interpolate(s, [0, 1], [0.4, 1])})`, filter: `drop-shadow(0 ${10 * k}px ${12 * k}px rgba(0,0,0,.35))`}}>
      <svg viewBox="0 0 330 210" width={W} height={H}>
        <rect x="4" y="18" width="322" height="188" rx="28" fill={c.papel} stroke="#1B1020" strokeWidth={borde / k} />
        <path d="M4 46 a28 28 0 0 1 28 -28 h266 a28 28 0 0 1 28 28 v32 h-322 z" fill={c.cabecera} stroke="#1B1020" strokeWidth={borde / k} />
        {[95, 235].map((cx) => <rect key={cx} x={cx - 11} y="2" width="22" height="42" rx="11" fill="white" stroke="#1B1020" strokeWidth={6} />)}
        <text x="165" y="168" textAnchor="middle" fontFamily="Montserrat" fontWeight="900" fontSize="80" fill={c.texto}>DÍA {dia}</text>
      </svg>
    </div>
  );
};
