// Une planos.json, guion.json y tiempos.json en cuadros reales. Nada de aquí mira t_est.
export const FPS = 30;
export const armar = ({ planos, tiempos, fps = FPS }) => {
  const L = tiempos.lineas, seg = (a) => { const l = L[a.linea]; if (!l) throw new Error('No hay tiempos para ' + a.linea); if (a.en === 'pausa') return l.t1 + (a.frac || 0) * (l.fin - l.t1); const i = Math.min(a.palabra || 0, l.palabras.length - 1); return i === 0 ? l.t0 : l.palabras[i][1]; }, cu = (a) => Math.round(seg(a) * fps);
  const P = planos.planos.map((p, i) => ({ ...p, i, f0: i ? cu(p.desde) : 0 })), total = Math.round(tiempos.dur * fps);
  P.forEach((p, i) => { p.f1 = i < P.length - 1 ? P[i + 1].f0 : total; p.n = p.f1 - p.f0; p.g = p.gestos.map((g) => Math.max(0, Math.min(p.n - 1, cu(g.ancla) - p.f0))); if (p.n < 2) throw new Error(`${p.id} dura ${p.n} cuadros`); });
  const escenas = {}; P.forEach((p) => { const e = (escenas[p.escena] ||= { n: p.escena, f0: p.f0, planos: [] }); e.f1 = p.f1; e.planos.push(p.id); });
  return { P, L, total, escenas, fps, porId: Object.fromEntries(P.map((p) => [p.id, p])) };
};
export const planoEn = (A, f) => { let a = 0, b = A.P.length - 1; while (a < b) { const m = (a + b + 1) >> 1; if (A.P[m].f0 <= f) a = m; else b = m - 1; } return A.P[a]; };

/* Subtítulos: grupos de 2 a 5 palabras que no cortan mal (nunca acaban en artículo o preposición) */
const FLOJA = new Set('a al ante como con cuando de del el en entre es esa ese esta este la las le les lo los me mi muy ni no o para pero por que qué se si sin son su sus te tu un una uno y ya cada dos tres cuarenta doce diez'.split(' '));
export const subtitulos = (A) => { const S = []; for (const [id, l] of Object.entries(A.L)) { const W = l.palabras, n = W.length, lim = (w) => w.toLowerCase().replace(/[^\p{L}]/gu, ''), best = [0], de = [0];
  for (let j = 1; j <= n; j++) { best[j] = 1e9; for (let i = Math.max(0, j - 5); i < j; i++) { const g = W.slice(i, j), tx = g.map((x) => x[0]).join(' '), k = g.length; let c = tx.length > 27 ? 60 + tx.length : Math.abs(tx.length - 17) * 0.25; if (k === 1) c += 9; const u = W[j - 1][0]; if (j < n) { if (/[.!?…,:;]$/.test(u)) c -= 4; else if (FLOJA.has(lim(u))) c += 9; else c += 2; } g.slice(0, -1).forEach((x) => { if (/[.!?…]$/.test(x[0])) c += 14; else if (/[,:;]$/.test(x[0])) c += 4; }); if (best[i] + c < best[j]) { best[j] = best[i] + c; de[j] = i; } } }
  const C = []; for (let j = n; j > 0; j = de[j]) C.unshift([de[j], j]); C.forEach(([i, j], k) => { const ini = W[i][1], sig = k < C.length - 1 ? W[C[k + 1][0]][1] : Math.min(l.fin, l.t1 + 0.32); S.push({ q: l.q, id, t: W.slice(i, j).map((x) => x[0]).join(' '), f0: Math.round(ini * A.fps), f1: Math.round(sig * A.fps) }); }); } return S.sort((a, b) => a.f0 - b.f0); };
