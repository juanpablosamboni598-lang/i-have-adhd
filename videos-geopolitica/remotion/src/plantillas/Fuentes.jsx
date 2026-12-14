import React from 'react';
import {staticFile} from 'remotion';
// Montserrat 800/900 (OFL) ya está en public/fonts.
export const Fuentes = () => (
  <style>{`
@font-face{font-family:'Montserrat';font-weight:800;src:url(${staticFile('fonts/montserrat800.woff2')}) format('woff2');}
@font-face{font-family:'Montserrat';font-weight:900;src:url(${staticFile('fonts/montserrat900.woff2')}) format('woff2');}
`}</style>
);
