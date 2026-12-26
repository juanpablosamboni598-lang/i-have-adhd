// PRUEBA_TMP=... node render.mjs [cada=1] -> $PRUEBA_TMP/cuadros/NNNN.jpg. Cuatro procesos, cada uno con su navegador y UN cuadro a la vez.
import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition, openBrowser } from '@remotion/renderer';
import { fork } from 'child_process';
import fs from 'fs'; import path from 'path';
const dir = import.meta.dirname, TMP = process.env.PRUEBA_TMP, bin = '/opt/pw-browsers/chromium', out = path.join(TMP, 'cuadros'), B = path.join(TMP, 'bundle');
if (process.env.PARTE) {
  const [a, b, cada, escala] = process.env.PARTE.split(',').map(Number);
  const browser = await openBrowser('chrome', { browserExecutable: bin }); const comp = await selectComposition({ serveUrl: B, id: 'Prueba', puppeteerInstance: browser });
  for (let f = a; f < b; f += cada) await renderStill({ composition: comp, serveUrl: B, frame: f, scale: escala, imageFormat: 'jpeg', jpegQuality: 98, output: path.join(out, `${String(f).padStart(4, '0')}.jpg`), puppeteerInstance: browser });
  await browser.close({ silent: true }); process.exit(0);
}
const cada = +(process.argv[2] || 1), escala = +(process.argv[3] || 1), fin = JSON.parse(fs.readFileSync(path.join(dir, 'src/tiempos.json'))).fin, P = 4, n = Math.ceil(fin / P / cada) * cada;
fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
let mal = 0;
try {
  await bundle({ entryPoint: path.join(dir, 'src/index.jsx'), outDir: B, enableCaching: false });
  await Promise.all(Array.from({ length: P }, (_, i) => new Promise((ok) => fork(path.join(dir, 'render.mjs'), { env: { ...process.env, PARTE: [i * n, Math.min(fin, (i + 1) * n), cada, escala].join(',') } }).on('exit', (c) => { mal += c ? 1 : 0; ok(); }))));
} finally { fs.rmSync(B, { recursive: true, force: true }); }
console.log(mal ? `${mal} partes fallaron` : `cuadros: ${fs.readdirSync(out).length} de ${Math.ceil(fin / cada)}`); process.exit(mal ? 1 : 0);
