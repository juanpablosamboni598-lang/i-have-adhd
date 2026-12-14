import React from 'react';
import {AbsoluteFill, Sequence, Audio, staticFile, useCurrentFrame, useVideoConfig, spring, interpolate} from 'remotion';

// Transiciones de entrada que usa la referencia Zost (ficha, sección 5):
//   zoomPunch, whipPan (con desenfoque de movimiento), corte, fundido (corto), lineas (líneas de velocidad + punch)
const Entrada = ({tipo, children, dirWhip = 1}) => {
  const f = useCurrentFrame(); const {fps, width} = useVideoConfig();
  const s = spring({frame: f, fps, config: {damping: 14, stiffness: 180}});
  let estilo = {}; let blurX = 0;
  if (tipo === 'zoomPunch' || tipo === 'lineas') estilo.transform = `scale(${Math.max(1, interpolate(s, [0, 1], [1.22, 1]))})`;
  if (tipo === 'whipPan') {
    const p = interpolate(f, [0, 0.22 * fps], [1, 0], {extrapolateRight: 'clamp', easing: (x) => 1 - Math.pow(1 - x, 3)});
    estilo.transform = `translateX(${p * width * 0.9 * dirWhip}px)`; blurX = p * 60;
  }
  if (tipo === 'fundido') estilo.opacity = interpolate(f, [0, 0.25 * fps], [0, 1], {extrapolateRight: 'clamp'});
  const id = React.useId().replace(/:/g, '');
  return (
    <AbsoluteFill style={{...estilo, filter: blurX > 0.5 ? `url(#mb${id})` : undefined}}>
      <svg width="0" height="0" style={{position: 'absolute'}}><filter id={`mb${id}`}><feGaussianBlur stdDeviation={`${blurX} 0`} /></filter></svg>
      {children}
      {tipo === 'lineas' && <LineasVelocidad />}
    </AbsoluteFill>
  );
};

export const LineasVelocidad = ({dur = 0.35}) => {
  const f = useCurrentFrame(); const {fps, width, height} = useVideoConfig();
  const o = interpolate(f, [0, dur * fps], [0.9, 0], {extrapolateRight: 'clamp'});
  if (o <= 0) return null;
  const lineas = Array.from({length: 28}, (_, i) => {
    const a = (i / 28) * Math.PI * 2 + (i % 3) * 0.05; const r0 = 0.32 + (i % 4) * 0.04;
    return <line key={i} x1={0.5 + Math.cos(a) * r0} y1={0.5 + Math.sin(a) * r0 * (width / height)} x2={0.5 + Math.cos(a)} y2={0.5 + Math.sin(a) * (width / height)}
      stroke="white" strokeWidth={0.004 + (i % 2) * 0.003} strokeLinecap="round" />;
  });
  return <svg viewBox="0 0 1 1" preserveAspectRatio="none" style={{position: 'absolute', inset: 0, width: '100%', height: '100%', opacity: o}}>{lineas}</svg>;
};

// SFX por tipo de corte (carpetas de assets/sfx, enlazadas en public/sfx-cc0). Volumen bajo: la voz manda.
// Caricaturescos y cortos, como la referencia (ficha Zost, sección 9).
export const SFX_CORTE = {
  zoomPunch: 'sfx-cc0/cartoon-comedia/cartoon-pop-01.mp3',
  whipPan: 'sfx-cc0/transiciones-whoosh/short-video-whoosh-01.mp3',
  lineas: 'sfx-cc0/transiciones-whoosh/short-video-impact-01.mp3',
  corte: 'sfx-cc0/cartoon-comedia/cartoon-boing-01.mp3',
  fundido: null,
};

// planos: [{dur: seg, entrada: 'zoomPunch'|..., sfx?: 'ruta/en/public.mp3' | null, render: () => JSX}]
// sfxVol: 0.3 por defecto (≈15 % más bajo que la mezcla anterior de 0.35)
export const Planos = ({planos, sfxVol = 0.3}) => {
  const {fps} = useVideoConfig(); let desde = 0;
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      {planos.map((p, i) => {
        const dur = Math.round(p.dur * fps); const ini = desde; desde += dur;
        return (
          <Sequence key={i} from={ini} durationInFrames={dur}>
            <Entrada tipo={p.entrada || 'corte'} dirWhip={i % 2 ? -1 : 1}>{p.render()}</Entrada>
            {(p.sfx !== undefined ? p.sfx : SFX_CORTE[p.entrada || 'corte']) &&
              <Audio src={staticFile(p.sfx !== undefined ? p.sfx : SFX_CORTE[p.entrada || 'corte'])} volume={sfxVol} />}
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
export const duracionPlanos = (planos, fps) => planos.reduce((a, p) => a + Math.round(p.dur * fps), 0);
