import React from 'react';
import {registerRoot, Composition} from 'remotion';
import {DemoPlantillas, PLANOS_DEMO} from './Demo';
import {duracionPlanos} from './Planos';

// Entrada propia de las plantillas (no toca los motores indexNN existentes).
// Render de prueba:
//   cd videos-geopolitica/remotion && npx remotion render src/plantillas/index.jsx DemoPlantillas ../plantillas_demo.mov \
//     --codec=prores --prores-profile=hq --concurrency=1 --browser-executable=/opt/pw-browsers/chromium
//   ../../scripts/av/render_shorts.sh ../plantillas_demo.mov ../plantillas_demo.mp4
const Root = () => (
  <>
    <Composition id="DemoPlantillas" component={DemoPlantillas} width={1080} height={1920} fps={60}
      durationInFrames={duracionPlanos(PLANOS_DEMO, 60)} />
  </>
);
registerRoot(Root);
