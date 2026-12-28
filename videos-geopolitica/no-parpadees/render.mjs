// PRUEBA_TMP=... node render.mjs [cada=1] [escala=1] [desde=0] [hasta=fin] -> $PRUEBA_TMP/cuadros_<escala>/NNNN.jpg
// Cuatro procesos, cada uno con su navegador y UN cuadro a la vez. Reanudable: los cuadros que ya están no se repiten. LIMPIO=1 rehace los del tramo.
import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition, openBrowser } from '@remotion/renderer';
import { fork } from 'child_process';
import fs from 'fs'; import path from 'path';
const dir = import.meta.dirname, TMP = process.env.PRUEBA_TMP; if (!TMP) throw new Error('falta PRUEBA_TMP');
const fin = JSON.parse(fs.readFileSync(path.join(dir, 'src/tiempos.json'))).fin, cada = +(process.argv[2] || 1), escala = +(process.argv[3] || 1), desde = +(process.argv[4] || 0), hasta = Math.min(fin, +(process.argv[5] || fin)), P = 4;
const out = path.join(TMP, `cuadros_${escala}`), B = process.env.PAQUETE || path.join(TMP, `paquete_${process.pid}`), arch = (f) => path.join(out, `${String(f).padStart(4, '0')}.jpg`);
if (process.env.PARTE) {
  const lista = process.env.PARTE.split(',').filter(Boolean).map(Number), browser = await openBrowser('chrome', { browserExecutable: '/opt/pw-browsers/chromium' }), composition = await selectComposition({ serveUrl: B, id: 'Video', puppeteerInstance: browser }); let i = 0;
  for (const f of lista) { await renderStill({ composition, serveUrl: B, frame: f, scale: escala, imageFormat: 'jpeg', jpegQuality: escala < 1 ? 85 : 98, output: `${arch(f)}.t.jpg`, puppeteerInstance: browser }); fs.renameSync(`${arch(f)}.t.jpg`, arch(f)); if (++i % 25 === 0) console.log(new Date().toISOString().slice(11, 19), `parte ${process.env.NUM}: ${i} de ${lista.length}`); }
  await browser.close({ silent: true }); process.exit(0);
}
fs.mkdirSync(out, { recursive: true }); const falta = []; for (let f = Math.ceil(desde / cada) * cada; f < hasta; f += cada) if (process.env.LIMPIO || !fs.existsSync(arch(f))) falta.push(f);
let mal = 0;
try {
  if (falta.length) { await bundle({ entryPoint: path.join(dir, 'src/index.jsx'), outDir: B, enableCaching: false });
    const n = Math.ceil(falta.length / P); await Promise.all(Array.from({ length: P }, (_, i) => new Promise((ok) => (falta.slice(i * n, (i + 1) * n).length ? fork(path.join(dir, 'render.mjs'), process.argv.slice(2), { env: { ...process.env, PAQUETE: B, NUM: i + 1, PARTE: falta.slice(i * n, (i + 1) * n).join(',') } }).on('exit', (c) => { mal += c ? 1 : 0; ok(); }) : ok())))); }
} finally { fs.rmSync(B, { recursive: true, force: true }); }
console.log(mal ? `${mal} partes fallaron: volver a lanzar` : `listo: ${falta.length} cuadros nuevos`); process.exit(mal ? 1 : 0);
