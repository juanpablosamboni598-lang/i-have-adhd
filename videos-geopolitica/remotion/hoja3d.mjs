// node hoja.mjs <entrada> <comp> <salida_dir> seg1 seg2 ...  -> PNG por segundo (bundle una vez)
import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition } from '@remotion/renderer';
import path from 'path';
const [,, entry, id, out, ...segs] = process.argv;
const serveUrl = await bundle({ entryPoint: path.resolve(entry) });
const comp = await selectComposition({ serveUrl, id, browserExecutable: '/opt/pw-browsers/chromium', chromiumOptions: { gl: 'swangle' } });
for (const s of segs) {
  const frame = Math.min(comp.durationInFrames - 1, Math.round(parseFloat(s) * comp.fps));
  await renderStill({ composition: comp, serveUrl, output: `${out}/s${parseFloat(s).toFixed(2)}.png`, frame, browserExecutable: '/opt/pw-browsers/chromium', chromiumOptions: { gl: 'swangle' } });
  console.log('ok', s);
}
