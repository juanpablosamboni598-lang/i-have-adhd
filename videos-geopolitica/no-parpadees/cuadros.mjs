// node cuadros.mjs [2b 13a …] -> cuadros/<id>.jpg a media resolución y cuadros/hoja.jpg (un navegador, un cuadro a la vez)
import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition, openBrowser } from '@remotion/renderer';
import { execFileSync } from 'child_process';
import fs from 'fs'; import os from 'os'; import path from 'path';
const dir = import.meta.dirname, pide = process.argv.slice(2), outDir = fs.mkdtempSync(path.join(os.tmpdir(), 'nop-'));
const IDS = [...fs.readFileSync(path.join(dir, 'src/planos.jsx'), 'utf8').split('export const MUESTRAS')[1].matchAll(/\['([^']+)', N/g)].map((m) => m[1]);
try {
  const serveUrl = await bundle({ entryPoint: path.join(dir, 'src/index.jsx'), outDir, enableCaching: false }), browser = await openBrowser('chrome', { browserExecutable: '/opt/pw-browsers/chromium' });
  const composition = await selectComposition({ serveUrl, id: 'Muestras', puppeteerInstance: browser });
  for (const [frame, id] of IDS.entries()) if (!pide.length || pide.includes(id)) { await renderStill({ composition, serveUrl, frame, scale: 0.5, imageFormat: 'jpeg', jpegQuality: 84, output: path.join(dir, 'cuadros', `${id}.jpg`), puppeteerInstance: browser }); console.log('ok', id); }
  await browser.close({ silent: true });
} finally { fs.rmSync(outDir, { recursive: true, force: true }); }
execFileSync('python3', ['-c', `
import sys
from PIL import Image
ids='${IDS.join(' ')}'.split();w,h,n=270,480,9;f=-(-len(ids)//n)
S=Image.new('RGB',(n*(w+8)+8,f*(h+8)+8),'#0d0f22')
for i,k in enumerate(ids): S.paste(Image.open(r'${dir}/cuadros/'+k+'.jpg').convert('RGB').resize((w,h),Image.LANCZOS),(8+i%n*(w+8),8+i//n*(h+8)))
S.save(r'${dir}/cuadros/hoja.jpg',quality=84)`]);
