// node foto.mjs <hoja> <salida.png> [ancho] : dibuja una hoja o prueba de src/hojas.jsx con Chromium, sin Remotion (rápido)
import { build } from 'esbuild'; import { execFileSync } from 'child_process'; import fs from 'fs'; import os from 'os'; import path from 'path';
const [hoja, salida, esc = '1'] = process.argv.slice(2), dir = import.meta.dirname, tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'elenco-'));
try {
  const js = path.join(dir, `.foto-${process.pid}.cjs`);
  await build({ entryPoints: [path.join(dir, 'src/hojas.jsx')], bundle: true, platform: 'node', format: 'cjs', outfile: js, jsx: 'automatic', external: ['react', 'react-dom'], logLevel: 'error' });
  const { createRequire } = await import('module'), req = createRequire(import.meta.url), H = req(js); fs.rmSync(js);
  const React = req('react'), { renderToStaticMarkup } = req('react-dom/server'), h = H.HOJAS[hoja];
  if (!h) throw new Error('Hojas: ' + Object.keys(H.HOJAS).join(', '));
  const svg = renderToStaticMarkup(React.createElement('svg', { xmlns: 'http://www.w3.org/2000/svg', width: h.w, height: h.h, viewBox: `0 0 ${h.w} ${h.h}` }, React.createElement(h.C)));
  const html = path.join(tmp, 'a.html'); fs.writeFileSync(html, `<meta charset="utf8"><style>*{margin:0}svg{display:block}</style>${svg}`);
  execFileSync('/opt/pw-browsers/chromium', ['--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', `--force-device-scale-factor=${esc}`, `--window-size=${h.w},${h.h}`, `--screenshot=${path.resolve(salida)}`, 'file://' + html], { stdio: 'pipe', timeout: 120000 });
  console.log(salida, h.w, h.h);
} finally { fs.rmSync(tmp, { recursive: true, force: true }); }
