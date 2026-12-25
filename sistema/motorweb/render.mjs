// node render.mjs <historia> video salida.mp4 [t0 t1]   |   node render.mjs <historia> hoja salida.jpg t1 t2 …   |   … tira salida.jpg t0 t1 paso
import http from 'http'; import fs from 'fs'; import path from 'path'; import { execFileSync } from 'child_process'; import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('/opt/node-tools/node_modules/playwright');
const AQ = path.dirname(new URL(import.meta.url).pathname), HI = process.env.HISTORIAS || '/home/user/tiktok-marcas/videos/38-tres-historias';
const [h, modo, out, ...r] = process.argv.slice(2), FPS = 30, N = +(process.env.N || 4), tmp = fs.mkdtempSync(path.join(HI, '.r-'));
const MI = { '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2', '.html': 'text/html', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, s) => {
  const u = decodeURIComponent(q.url.split('?')[0]);
  if (q.method === 'POST') { const f = fs.createWriteStream(path.join(tmp, path.basename(u))); q.pipe(f); f.on('finish', () => s.end('ok')); return; }
  if (u === '/') { s.setHeader('content-type', 'text/html'); s.end('<!doctype html><body></body>'); return; }
  const f = u.startsWith('/nm/') ? path.join(AQ, 'node_modules', u.slice(4)) : u.startsWith('/h/') ? path.join(HI, u.slice(3)) : path.join(AQ, u);
  fs.readFile(f, (e, d) => { if (e) { s.statusCode = 404; s.end(); return; } s.setHeader('content-type', MI[path.extname(f)] || 'application/octet-stream'); s.end(d); });
}).listen(0, '127.0.0.1');
await new Promise(k => srv.on('listening', k)); const url = `http://127.0.0.1:${srv.address().port}/`;
const DUR = JSON.parse(fs.readFileSync(path.join(HI, h, 'config.json'))).dur; let L;
if (modo === 'video') { const a = +(r[0] || 0), z = +(r[1] || DUR); L = Array.from({ length: Math.round((z - a) * FPS) }, (_, i) => i + Math.round(a * FPS)); }
else if (modo === 'tira') { L = []; for (let t = +r[0]; t < +r[1] - 1e-6; t += +r[2]) L.push(Math.round(t * FPS)); } else L = r.map(t => Math.round(+t * FPS));
const T0 = Date.now(), cola = []; const tam = modo === 'video' ? 24 : 1; for (let i = 0; i < L.length; i += tam) cola.push(L.slice(i, i + tam));
const errores = [];
async function obrero() {
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); const pg = await br.newPage(); pg.on('pageerror', e => errores.push(String(e))); pg.on('console', m => { if (m.type() === 'error') errores.push(m.text()); });
  await pg.goto(url); await pg.evaluate(async h => { const M = await import('/motor.js'); await M.letras(); const E = await import(`/h/${h}/escenas.js`); await E.prepara(); window.M = M; }, h);
  while (cola.length) { const l = cola.shift(); await pg.evaluate(async ([l, q]) => { for (const i of l) { await M.cuadro(i); const bl = await new Promise(k => M.cv.toBlob(k, 'image/jpeg', q)); await fetch('/' + String(i).padStart(5, '0') + '.jpg', { method: 'POST', body: bl }); } }, [l, modo === 'video' ? .96 : .9]).catch(e => { errores.push(`cuadro ${l[0] / FPS}: ` + String(e).slice(0, 400)); }); }
  await br.close();
}
await Promise.all(Array.from({ length: Math.min(N, cola.length) }, obrero)); srv.close(); if (errores.length) console.log('ERRORES', [...new Set(errores)].slice(0, 6).join('\n'));
const dt = (Date.now() - T0) / 1000;
if (modo === 'video') execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', String(FPS), '-start_number', String(L[0]), '-i', `${tmp}/%05d.jpg`, '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-vf', 'scale=out_range=tv', '-pix_fmt', 'yuv420p', '-color_range', 'tv', out]);
else { fs.writeFileSync(`${tmp}/l.json`, JSON.stringify(L)); execFileSync('python3', ['-c', `
import json,sys,math,os
from PIL import Image,ImageDraw
d,o,fps,w=sys.argv[1],sys.argv[2],30,int(sys.argv[3]);L=json.load(open(d+'/l.json'));n=min(len(L),int(sys.argv[4]));h=w*16//9
S=Image.new('RGB',(n*(w+6),math.ceil(len(L)/n)*(h+6)),(200,0,80));D=ImageDraw.Draw(S)
for i,k in enumerate(L):
    if not os.path.exists(f'{d}/{k:05d}.jpg'): continue
    m=Image.open(f'{d}/{k:05d}.jpg').resize((w,h),Image.LANCZOS);x,y=(i%n)*(w+6),(i//n)*(h+6);S.paste(m,(x,y));D.rectangle([x,y,x+46,y+13],fill=0);D.text((x+2,y+1),f'{k/fps:.2f}',fill=(255,240,0))
S.save(o,quality=90)`, tmp, out, process.env.ANCHO || '216', process.env.COLS || '9']); }
fs.rmSync(tmp, { recursive: true }); console.log(`OK ${out} · ${L.length} cuadros en ${dt.toFixed(1)}s`);
