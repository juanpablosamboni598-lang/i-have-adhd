import { continueRender, delayRender } from 'remotion';
import url from '../../remotion/public/fonts/montserrat900.woff2';
if (typeof document !== 'undefined') { const h = delayRender('fuente'); new FontFace('MontserratX', `url(${url})`, { weight: '900' }).load().then((f) => { document.fonts.add(f); continueRender(h); }); }
