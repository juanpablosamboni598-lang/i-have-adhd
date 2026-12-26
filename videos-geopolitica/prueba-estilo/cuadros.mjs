// node cuadros.mjs [P1 P4 ...] -> cuadros/*.png y cuadros/hoja.png (un solo navegador, un cuadro a la vez)
import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition, openBrowser } from '@remotion/renderer';
import { execFileSync } from 'child_process';
import fs from 'fs'; import os from 'os'; import path from 'path';
const dir = import.meta.dirname, bin = '/opt/pw-browsers/chromium';
const N = { P1: 10, P2: 45, P3: 80, P4: 115, P5: 145, P6: 185, P7: 225, P8a: 255, P8b: 290 };
const pide = process.argv.slice(2), outDir = fs.mkdtempSync(path.join(os.tmpdir(), 'estilo-'));
try {
  const serveUrl = await bundle({ entryPoint: path.join(dir, 'src/index.jsx'), outDir, enableCaching: false });
  const browser = await openBrowser('chrome', { browserExecutable: bin });
  const comp = await selectComposition({ serveUrl, id: 'CuadrosFijos', puppeteerInstance: browser });
  for (const [id, frame] of Object.entries(N)) if (!pide.length || pide.includes(id)) { await renderStill({ composition: comp, serveUrl, frame, output: path.join(dir, 'cuadros', `${id}.png`), puppeteerInstance: browser }); console.log('ok', id); }
  await browser.close({ silent: true });
} finally { fs.rmSync(outDir, { recursive: true, force: true }); }
execFileSync('python3', ['-c', `
from PIL import Image, ImageDraw
ids='${Object.keys(N).join(' ')}'.split();w,h=432,768
S=Image.new('RGB',(w*5+60,(h+14)*2+20),'#0d0f22')
for i,k in enumerate(ids):
    S.paste(Image.open(r'${dir}/cuadros/'+k+'.png').convert('RGB').resize((w,h),Image.LANCZOS),(10+(i%5)*(w+10),10+(i//5)*(h+14)))
S.save(r'${dir}/cuadros/hoja.png')`]);
