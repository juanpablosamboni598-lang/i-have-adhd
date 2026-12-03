// Uso: node check_safe.js video.json -> revisa que textos y objetos queden dentro de la zona segura
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const v = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const SAFE = { x0: 0.08, x1: 0.84, y0: 0.12, y1: 0.76 };
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, v.player), { waitUntil: 'networkidle' });
  await p.evaluate(x => window.setup(x), v); await p.evaluate(() => document.fonts.ready);
  const bounds = v.scenes.flatMap(s => [s.start, s.end]).filter(x => x > 0.01); const bad = [];
  for (let t = 0; t < v.duration; t += 0.2) {
    if (bounds.some(x => Math.abs(t - x) < 0.36)) continue;
    await p.evaluate(tt => window.renderAt(tt), t);
    const r = await p.evaluate((S) => {
      const W = 1080, H = 1920, out = [];
      document.querySelectorAll('.w, .obj, .card, .pill, .counter').forEach(e => {
        let n = e, vis = true; while (n && n !== document.body) { const cs = getComputedStyle(n); if (cs.display === 'none' || +cs.opacity < 0.05) { vis = false; break } n = n.parentElement }
        if (!vis) return; const q = e.getBoundingClientRect(); if (q.width < 4 || q.height < 4) return;
        if (q.width >= W * 0.95 || (e._it && (e._it.full || e._it.alpha))) return;
        const m = 6; if (q.left < S.x0 * W - m || q.right > S.x1 * W + m || q.top < S.y0 * H - m || q.bottom > S.y1 * H + m)
          out.push(`${e.className.split(' ')[0]} "${(e.textContent || '').trim().slice(0, 14)}" [${q.left | 0},${q.top | 0},${q.right | 0},${q.bottom | 0}]`);
      }); return out;
    }, SAFE);
    r.forEach(x => bad.push(`t=${t.toFixed(1)} ${x}`));
  }
  await b.close();
  console.log(bad.length ? `FUERA DE ZONA SEGURA (${bad.length}):\n` + [...new Set(bad)].slice(0, 40).join('\n') : 'OK: nada pegado a los bordes');
})();
