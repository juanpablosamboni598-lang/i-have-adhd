// node tiempos.mjs <carpeta del video> [voces.json]   -> <carpeta>/tiempos.json
// Sin voces: estima a 3,4 palabras/s con las pausas del guion. Con voces: mismas claves, tiempos reales (cada línea trae sus tiempos desde 0). Nada más cambia.
// Salida: { fuente, dur, lineas: { id: { q, t0, t1, fin, palabras: [[texto, t0, t1]], bocas: [[boca, t0, t1]] } } } en segundos absolutos; fin = t1 + pausa.
import fs from 'fs'; import path from 'path';
const [dir, fv] = process.argv.slice(2), G = JSON.parse(fs.readFileSync(path.join(dir, 'guion.json'))), V0 = fv ? JSON.parse(fs.readFileSync(fv)) : {}, V = V0.lineas || V0, r = (v) => +v.toFixed(3);
const VIS = { a: 'A', e: 'E', i: 'I', y: 'I', o: 'O', u: 'U', m: 'M', b: 'M', p: 'M', f: 'F', v: 'M', l: 'L', r: 'L', n: 'L', d: 'L', t: 'L', s: 'S', c: 'S', z: 'S', j: 'S', g: 'S', q: 'S', k: 'S', x: 'S', ñ: 'L' };
const PESO = { A: 1.5, E: 1.35, I: 1.1, O: 1.45, U: 1.1, M: 0.9, F: 0.9, L: 0.6, S: 0.75 };
export const bocasDe = (w, a, b) => { const s = w.toLowerCase().normalize('NFD').replace(/n\u0303/g, 'ñ').replace(/[\u0300-\u036f]/g, '').replace(/[^a-zñ]/g, '').replace(/qu/g, 'q').replace(/gu([ei])/g, 'g$1').replace(/h/g, ''), L = []; for (const c of s) { const v = VIS[c] || 'E'; if (L[L.length - 1] !== v) L.push(v); } if (!L.length) L.push('M'); const S = L.reduce((x, v) => x + PESO[v], 0); let t = a; return L.map((v) => { const d = ((b - a) * PESO[v]) / S, o = [v, r(t), r(t + d)]; t += d; return o; }); };
const estima = (l) => { const P = l.t.split(' '), pausa = (w, i) => (i === P.length - 1 ? 0 : /[.!?…]$/.test(w) ? 0.26 : /[,;:]$/.test(w) ? 0.13 : 0), pq = P.map(pausa), peso = P.map((w) => 1.6 + w.replace(/[^\p{L}\d]/gu, '').length), T = peso.reduce((a, b) => a + b, 0), habla = Math.max(l.seg * 0.6, l.seg - pq.reduce((a, b) => a + b, 0)), k = (l.seg - habla) / (pq.reduce((a, b) => a + b, 0) || 1); let t = 0; return P.map((w, i) => { const d = (habla * peso[i]) / T, o = [w, t, t + d]; t += d + pq[i] * k; return o; }); };
let T = 0, faltan = 0; const lineas = {};
for (const l of G.lineas) {
  const v = V[l.id]; let pal, bo, dur;
  if (v) { const P = l.t.split(' '); pal = v.palabras.map((p, i) => (Array.isArray(p) ? p : [P[i], p.t0 ?? p.ini, p.t1 ?? p.fin])); if (pal.length !== P.length) throw new Error(`${l.id}: la voz trae ${pal.length} palabras y el guion ${P.length}`); dur = v.dur ?? pal[pal.length - 1][2]; bo = v.bocas && v.bocas.map((b) => (Array.isArray(b) ? b : [b.boca, b.t0, b.t1])); } else { faltan++; pal = estima(l); dur = l.seg; }
  bo = bo || pal.flatMap(([w, a, b]) => bocasDe(w, a, b)); const s = (o) => [o[0], r(o[1] + T), r(o[2] + T)];
  lineas[l.id] = { q: l.q, t0: r(T), t1: r(T + dur), fin: r(T + dur + (l.pausa_despues || 0)), palabras: pal.map(s), bocas: l.q === 'narrador' ? [] : bo.map(s) }; T += dur + (l.pausa_despues || 0);
}
const S = { fuente: !fv ? 'estimado' : faltan ? `voces (faltan ${faltan})` : 'voces', dur: r(T), lineas };
fs.writeFileSync(path.join(dir, 'tiempos.json'), '{"fuente":' + JSON.stringify(S.fuente) + ',"dur":' + S.dur + ',"lineas":{\n' + Object.entries(lineas).map(([k, v]) => JSON.stringify(k) + ':' + JSON.stringify(v)).join(',\n') + '\n}}\n'); console.log(S.fuente, S.dur, 's', Object.keys(lineas).length, 'líneas');
