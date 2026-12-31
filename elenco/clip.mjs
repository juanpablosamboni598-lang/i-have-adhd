// node clip.mjs <salida.mp4> [prueba|vida] : clip de prueba con Remotion (un cuadro a la vez)
import { bundle } from '@remotion/bundler'; import { renderMedia, selectComposition } from '@remotion/renderer'; import fs from 'fs'; import os from 'os'; import path from 'path';
const outDir = fs.mkdtempSync(path.join(os.tmpdir(), 'elenco-')), b = '/opt/pw-browsers/chromium', t = Date.now();
try {
  const serveUrl = await bundle({ entryPoint: path.join(import.meta.dirname, 'src/index.jsx'), outDir, enableCaching: false });
  const composition = await selectComposition({ serveUrl, id: process.argv[3] || 'prueba', browserExecutable: b });
  await renderMedia({ composition, serveUrl, codec: 'h264', crf: 17, concurrency: 1, browserExecutable: b, outputLocation: process.argv[2] });
  console.log('listo', ((Date.now() - t) / 1000).toFixed(0) + ' s', composition.durationInFrames + ' cuadros');
} finally { fs.rmSync(outDir, { recursive: true, force: true }); }
