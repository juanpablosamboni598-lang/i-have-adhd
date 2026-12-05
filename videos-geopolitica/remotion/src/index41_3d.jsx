import React from 'react';
import { registerRoot, Composition } from 'remotion';
import { IQ3D, W3, H3, DUR3 } from './three/iq3d.jsx';
registerRoot(() => <>
  <Composition id="IQ3D" component={IQ3D} durationInFrames={DUR3} fps={30} width={W3} height={H3} />
</>);
