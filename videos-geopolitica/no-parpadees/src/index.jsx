import React from 'react';
import { registerRoot, Composition, Sequence } from 'remotion';
import '../../prueba-estilo/src/fuente';
import { MUESTRAS } from './planos';
import { Video, DURACION } from './montaje';
// Muestras: un cuadro por muestra (cuadros.mjs). Video: la animación (render.mjs).
const Muestras = () => <>{MUESTRAS.map(([id, C, p], i) => <Sequence key={id} from={i} durationInFrames={1}><C {...p} /></Sequence>)}</>;
registerRoot(() => <><Composition id="Muestras" component={Muestras} width={1080} height={1920} fps={30} durationInFrames={MUESTRAS.length} /><Composition id="Video" component={Video} width={1080} height={1920} fps={30} durationInFrames={DURACION} /></>);
