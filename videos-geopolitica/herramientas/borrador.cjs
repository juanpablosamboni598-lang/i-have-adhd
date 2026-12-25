// Borrador rápido de un video largo (2 cuadros por segundo, 640x360, con la mezcla) para revisarlo antes del render de 3 h.
// Uso: node herramientas/borrador.cjs V56 v56/bundle56 v56/mezcla.wav v56/borrador.mp4   (unos 5 min para 7 min de video)
const path = require('path'), fs = require('fs'), os = require('os'), { execFileSync } = require('child_process');
const { renderStill, selectComposition, openBrowser } = require(path.join(__dirname, '../remotion/node_modules/@remotion/renderer'));
(async () => {
  const [id, bundle, audio, sal] = process.argv.slice(2), b = path.resolve(bundle), tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'borr-'));
  const c = await selectComposition({ serveUrl: b, id }), paso = c.fps / 2, n = Math.floor(c.durationInFrames / paso); let i = 0;
  const obrero = async () => { const br = await openBrowser('chrome'); while (i < n) { const k = i++; await renderStill({ composition: c, serveUrl: b, frame: Math.round(k * paso + paso / 2), output: `${tmp}/${String(k).padStart(5, '0')}.jpeg`, imageFormat: 'jpeg', scale: 1 / 3, puppeteerInstance: br }); } await br.close({ silent: true }); };
  await Promise.all([1, 2, 3, 4].map(obrero));
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', '2', '-i', `${tmp}/%05d.jpeg`, '-i', audio, '-r', '10', '-c:v', 'libx264', '-crf', '24', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', sal]);
  fs.rmSync(tmp, { recursive: true }); console.log('listo', sal, n, 'cuadros');
})().catch((e) => { console.error(e.message); process.exit(1); });
