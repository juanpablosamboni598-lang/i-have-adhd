// Composición de Remotion: todo el video en una sola línea de tiempo; el render elige el tramo.
import React from 'react';
import { Composition, registerRoot, useCurrentFrame, AbsoluteFill } from 'remotion';
import { armar, planoEn, subtitulos, FPS } from './linea.js';
import { Plano } from './plano.jsx';
import { Subtitulo, Transicion } from './fx.jsx';
export const arranca = (proy) => { const A = armar(proy), S = subtitulos(A), sub = (f) => S.find((s) => f >= s.f0 && f < s.f1);
  const Uno = ({ p, f }) => <Plano p={p} f={f} A={A} escena={proy.escenas[p.escena]} proy={proy} />;
  const Video = () => { const F = useCurrentFrame(), p = planoEn(A, F), f = F - p.f0, sig = A.P[p.i + 1], prev = A.P[p.i - 1], pisa = proy.escenas[p.escena]?.centros || {}, c = pisa[p.id]; return <AbsoluteFill style={{ background: '#17112E', overflow: 'hidden' }}><Transicion tipo={f === 0 && !prev ? 'corte' : p.transicion_entrada} f={f} q={p.n - 1 - f} sigue={sig?.transicion_entrada} centro={c} antes={() => <Uno p={prev} f={prev.n - 1} />} nodo={<Uno key={p.id} p={p} f={f} />} /><Subtitulo s={sub(F)} f={F} papel={p.camara[0] === 'X'} donde={proy.escenas[p.escena]?.subs?.[p.id] || p.subtitulo} /></AbsoluteFill>; };
  registerRoot(() => <Composition id="video" component={Video} durationInFrames={A.total} fps={FPS} width={1920} height={1080} />); };
