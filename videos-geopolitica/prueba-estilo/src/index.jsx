import React from 'react';
import { registerRoot, Composition, Sequence } from 'remotion';
import './fuente';
import { PLANOS } from './planos';
import { Prueba, DURACION } from './montaje';
// Cuadros fijos: cada plano muestra su estado de muestra durante todo su tiempo. La animación está en montaje.jsx (composición Prueba).
const Cuadros = () => <>{PLANOS.map(({ id, C, desde, hasta, props }) => <Sequence key={id} from={desde} durationInFrames={hasta - desde}><C {...props} /></Sequence>)}</>;
registerRoot(() => <><Composition id="Prueba" component={Prueba} width={1080} height={1920} fps={30} durationInFrames={DURACION} /><Composition id="CuadrosFijos" component={Cuadros} width={1080} height={1920} fps={30} durationInFrames={300} /></>);
