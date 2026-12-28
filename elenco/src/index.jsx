import React from 'react';
import { Composition, registerRoot } from 'remotion';
import { Prueba } from './prueba.jsx';
registerRoot(() => <Composition id="prueba" component={Prueba} durationInFrames={114} fps={30} width={1920} height={1080} />);
