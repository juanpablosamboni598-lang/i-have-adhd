// node comprobar_personajes.mjs -> compara el puerto JSX con sr01/*.py (todas las expresiones y poses)
import { execFileSync } from 'child_process';
import { createRequire } from 'module';
import esbuild from 'esbuild';
import fs from 'fs';
import path from 'path';
const dir = import.meta.dirname, tmp = path.join(dir, 'node_modules', '..', 'build'); fs.mkdirSync(tmp, { recursive: true });
const out = path.join(tmp, 'personajes.cjs');
await esbuild.build({ entryPoints: [path.join(dir, 'src/personajes.jsx')], bundle: true, platform: 'node', format: 'cjs', outfile: out, external: ['react'], logLevel: 'error' });
const J = createRequire(path.join(dir, 'x.js'))(out);
const py = `
import sys,json;sys.dont_write_bytecode=True;sys.path.insert(0,'${path.join(dir, '../sr01')}')
import personaje_nico as n;N=n.personaje()
import personajes_sr as s
print(json.dumps({'N':N,'G':s.guardia(),'MQ':s.maniqui()}))`;
const P = JSON.parse(execFileSync('python3', ['-c', py], { maxBuffer: 1e8 }));
const norma = (s) => s.replace(/<\/?defs>/g, '').replace(/-?\d*\.?\d+(e-?\d+)?/g, (m) => String(+(+m).toFixed(3))).replace(/\s+/g, ' ');
let mal = 0, n = 0;
const ver = (k, a, b) => { n++; const x = norma(a), y = norma(b); if (x !== y) { mal++; let i = 0; while (x[i] === y[i]) i++; console.log('DISTINTO', k, '\n py', x.slice(i - 40, i + 80), '\n js', y.slice(i - 40, i + 80)); } };
for (const [K, cab, cue] of [['N', J.nicoCabeza, J.nicoCuerpo], ['G', J.ramiroCabeza, J.ramiroCuerpo], ['MQ', J.manoloCabeza, J.manoloCuerpo]]) {
  for (const e in P[K].h) ver(`${K} cara ${e}`, P[K].h[e], cab(K, e));
  for (const p in P[K].b) ver(`${K} pose ${p}`, P[K].b[p], cue(K, p));
}
fs.rmSync(tmp, { recursive: true });
console.log(mal ? `${mal} de ${n} distintos` : `OK: ${n} piezas idénticas a Python`);
process.exit(mal ? 1 : 0);
