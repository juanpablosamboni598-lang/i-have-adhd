// Motor 2.5D: dibujo 2D (canvas) de muñecos de bloques con perspectiva real, capas de fondo a distinta profundidad, cámara libre, rebote y expresiones.
// Ejes: x derecha, y arriba, z hacia el espectador. Sin navegador: unos 30-60 ms por cuadro.
const { createCanvas } = require('@napi-rs/canvas');
const W = 1080, H = 1920, PI = Math.PI;
const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), mix = (a, b, k) => a + (b - a) * k;
const rnd = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
// curvas: sua (suave), sal (sale rápido y frena), ent (acelera), reb (se pasa y vuelve), ela (elástico), ant (toma impulso atrás y sale)
const k01 = (t, a, b) => cl((t - a) / Math.max(1e-6, b - a));
const sua = (t, a, b) => { const k = k01(t, a, b); return k * k * k * (k * (6 * k - 15) + 10); };
const sal = (t, a, b) => 1 - Math.pow(1 - k01(t, a, b), 4), ent = (t, a, b) => Math.pow(k01(t, a, b), 3);
const reb = (t, a, b, s = 1.9) => { const k = k01(t, a, b) - 1; return 1 + (s + 1) * k * k * k + s * k * k; };
const ela = (t, a, d = .7, f = 3, am = 7) => (t < a ? 0 : 1 - Math.exp(-am * (t - a) / d) * Math.cos(2 * PI * f * (t - a) / d));
const ant = (t, a, b, s = 1.9) => { const k = k01(t, a, b); return (s + 1) * k * k * k - s * k * k; };
const osc = (t, a, f = 5, am = 5) => (t < a ? 0 : Math.exp(-am * (t - a)) * Math.sin(2 * PI * f * (t - a)));   // golpe que se apaga
const pulso = (t, a, d) => (t < a || t > a + d ? 0 : Math.sin(PI * (t - a) / d));
// ---------- matrices 3x4 ----------
const I = () => [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0];
const mul = (A, B) => { const R = Array(12); for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) R[i * 4 + j] = A[i * 4] * B[j] + A[i * 4 + 1] * B[4 + j] + A[i * 4 + 2] * B[8 + j] + (j === 3 ? A[i * 4 + 3] : 0); return R; };
const T = (x, y, z) => [1, 0, 0, x, 0, 1, 0, y, 0, 0, 1, z], E = (x, y = x, z = x) => [x, 0, 0, 0, 0, y, 0, 0, 0, 0, z, 0];
const RX = (a) => { const c = Math.cos(a), s = Math.sin(a); return [1, 0, 0, 0, 0, c, -s, 0, 0, s, c, 0]; }, RY = (a) => { const c = Math.cos(a), s = Math.sin(a); return [c, 0, s, 0, 0, 1, 0, 0, -s, 0, c, 0]; }, RZ = (a) => { const c = Math.cos(a), s = Math.sin(a); return [c, -s, 0, 0, s, c, 0, 0, 0, 0, 1, 0]; };
const M = (...l) => l.reduce(mul), ap = (m, p) => [m[0] * p[0] + m[1] * p[1] + m[2] * p[2] + m[3], m[4] * p[0] + m[5] * p[1] + m[6] * p[2] + m[7], m[8] * p[0] + m[9] * p[1] + m[10] * p[2] + m[11]];
const su = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], re = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], es = (a, k) => [a[0] * k, a[1] * k, a[2] * k], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], len = (a) => Math.hypot(...a), nor = (a) => es(a, 1 / (len(a) || 1)), cru = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
// ---------- color ----------
const hx = (c) => (Array.isArray(c) ? c : [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16)));
const cs = (c, a = 1) => `rgba(${c.map((v) => Math.round(cl(v, 0, 255))).join(',')},${a})`;
const lerpc = (a, b, k) => { a = hx(a); b = hx(b); return a.map((v, i) => mix(v, b[i], k)); };
// ---------- escena ----------
class Escena {
  constructor(x) { this.x = x; this.luz = nor([-.45, .8, .75]); this.amb = .62; this.tinte = [1, 1, 1]; this.brillo = null; }
  cam(pos, mira, fov = 36, roll = 0) { const f = nor(re(mira, pos)), r = nor(cru(f, [0, 1, 0])), u = cru(r, f); Object.assign(this, { pos, f, r, u, foc: H / 2 / Math.tan(fov * PI / 360), roll }); this.q = []; }
  p(P) { const d = re(P, this.pos), z = Math.max(.05, dot(d, this.f)), a = dot(d, this.r) / z * this.foc, b = -dot(d, this.u) / z * this.foc, c = Math.cos(this.roll), s = Math.sin(this.roll); return [W / 2 + a * c - b * s, H / 2 + a * s + b * c, z]; }
  sombra(n, c, k = 1) { const d = Math.max(0, dot(n, this.luz)), l = this.amb + (1 - this.amb) * 1.25 * d; let o = hx(c).map((v, i) => v * mix(1, l, k) * this.tinte[i]); if (this.brillo) { const g = Math.max(0, dot(n, nor(this.brillo.d))) * this.brillo.k; o = o.map((v, i) => v + this.brillo.c[i] * g * (.25 + v / 340)); } return o; }
  // caja: m matriz (centro), s tamaño, col color o {f,b,l,r,u,d}; pinta(cara) dibuja encima de la cara frontal; sesgo mueve el orden
  caja(m, s, col, o = {}) {
    const h = es(s, .5), C = (a, b, c) => ap(m, [a * h[0], b * h[1], c * h[2]]), cen = ap(m, [0, 0, 0]);
    const F = { f: [[-1, 1, 1], [1, 1, 1], [1, -1, 1], [-1, -1, 1]], b: [[1, 1, -1], [-1, 1, -1], [-1, -1, -1], [1, -1, -1]], l: [[-1, 1, -1], [-1, 1, 1], [-1, -1, 1], [-1, -1, -1]], r: [[1, 1, 1], [1, 1, -1], [1, -1, -1], [1, -1, 1]], u: [[-1, 1, -1], [1, 1, -1], [1, 1, 1], [-1, 1, 1]], d: [[-1, -1, 1], [1, -1, 1], [1, -1, -1], [-1, -1, -1]] };
    const caras = [];
    for (const k in F) { if (o.sin && o.sin.includes(k)) continue; const v = F[k].map((c) => C(...c)), n = nor(cru(re(v[3], v[0]), re(v[1], v[0]))), c = es(v.reduce(su), .25); if (dot(n, re(this.pos, c)) <= 0) continue; caras.push({ k, v, n, w: dot(re(c, this.pos), this.f) }); }
    this.q.push({ z: dot(re(cen, this.pos), this.f) - (o.sesgo || 0), d: () => {
      caras.sort((a, b) => b.w - a.w);
      for (const c of caras) { const cc = col[c.k] || col.o || col, P = c.v.map((v) => this.p(v)); this.cara(c, P, cc, o); const pn = o.pinta && o.pinta[c.k]; if (pn) pn(this.uv(c.v, c.n, o)); }
    } });
  }
  cara(c, P, col, o) {
    const x = this.x, base = o.luz ? hx(col) : this.sombra(c.n, col), g = x.createLinearGradient((P[0][0] + P[1][0]) / 2, (P[0][1] + P[1][1]) / 2, (P[2][0] + P[3][0]) / 2, (P[2][1] + P[3][1]) / 2), q = o.grad ?? .13;
    g.addColorStop(0, cs(base.map((v) => v * (1 + q * .5) + 5))); g.addColorStop(1, cs(base.map((v) => v * (1 - q))));
    x.beginPath(); P.forEach((p, i) => (i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1]))); x.closePath(); x.fillStyle = g; x.fill();
    const an = (o.canto ?? this.canto ?? .018) * this.foc / P[0][2]; x.lineJoin = 'round'; x.lineWidth = an; x.strokeStyle = g; x.stroke();
    if (o.filo !== 0) { x.lineWidth = Math.max(1, an * .22); x.strokeStyle = cs(base.map((v) => v * 1.28 + 14), .5); x.beginPath(); x.moveTo(P[0][0], P[0][1]); x.lineTo(P[1][0], P[1][1]); x.stroke(); }
  }
  // lápiz sobre una cara: coordenadas u (0-1 izquierda→derecha) y v (0-1 arriba→abajo), con la perspectiva de la cara
  uv(v, n, o) {
    const E3 = this, x = this.x, P = (a, b) => E3.p(su(su(v[0], es(re(v[1], v[0]), a)), es(re(v[3], v[0]), b))), col = (c, a) => cs(o.luz ? hx(c) : E3.sombra(n, c, .55), a);
    const poli = (l) => { x.beginPath(); l.forEach((p, i) => { const q = P(...p); i ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1]); }); x.closePath(); };
    return { P, col, x, esc: Math.hypot(P(1, .5)[0] - P(0, .5)[0], P(1, .5)[1] - P(0, .5)[1]),
      rect(a, b, w, h, c, al = 1, giro = 0) { const s = Math.sin(giro), k = Math.cos(giro), cx = a + w / 2, cy = b + h / 2; poli([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]].map(([p, q]) => [cx + p * k - q * s, cy + p * s + q * k])); x.fillStyle = Array.isArray(c) && c.crudo ? c.crudo : col(c, al); x.fill(); },
      poli(l, c, al = 1) { poli(l); x.fillStyle = col(c, al); x.fill(); }, recorta(l, f) { x.save(); poli(l); x.clip(); f(); x.restore(); },
      linea(l, g, c, al = 1) { x.beginPath(); l.forEach((p, i) => { const q = P(...p); i ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1]); }); x.lineWidth = g * this.esc; x.lineCap = 'round'; x.lineJoin = 'round'; x.strokeStyle = col(c, al); x.stroke(); } };
  }
  libre(P, d, sesgo = 0) { this.q.push({ z: dot(re(P, this.pos), this.f) - sesgo, d: () => { const q = this.p(P); d(q[0], q[1], this.foc / q[2], this.x); } }); }   // dibujo suelto en un punto 3D (escala = px por unidad)
  capa(img, z, an, y0, o = {}) { const p = this.p([o.x || 0, y0, z]), e = this.foc / p[2], w = an * e, h = w * img.height / img.width, x = this.x; x.save(); x.translate(p[0], p[1]); x.rotate(this.roll); x.globalAlpha = o.a ?? 1; x.drawImage(img, -w / 2, -h, w, h); x.restore(); }   // capa de fondo apoyada en y0
  suelta() { this.q.sort((a, b) => b.z - a.z); for (const c of this.q) c.d(); this.q = []; }
}
// ---------- resplandores precalculados ----------
const LUCES = {};
const luzImg = (c) => { const k = String(c); if (LUCES[k]) return LUCES[k]; const s = createCanvas(256, 256), x = s.getContext('2d'), g = x.createRadialGradient(128, 128, 0, 128, 128, 128), h = hx(c); g.addColorStop(0, cs(h.map((v) => mix(v, 255, .7)))); g.addColorStop(.12, cs(h, .75)); g.addColorStop(.4, cs(h, .2)); g.addColorStop(1, cs(h, 0)); x.fillStyle = g; x.fillRect(0, 0, 256, 256); return (LUCES[k] = s); };
const glow = (x, px, py, r, c, a = 1) => { if (r < .5 || a < .01) return; x.save(); x.globalCompositeOperation = 'lighter'; x.globalAlpha = cl(a); x.drawImage(luzImg(c), px - r, py - r, r * 2, r * 2); x.restore(); };
const lienzo = (w, h, f, blur = 0) => { const a = createCanvas(w, h); f(a.getContext('2d'), w, h); if (!blur) return a; const b = createCanvas(w, h), x = b.getContext('2d'); x.filter = `blur(${blur}px)`; x.drawImage(a, 0, 0); return b; };
module.exports = { createCanvas, W, H, PI, cl, mix, rnd, k01, sua, sal, ent, reb, ela, ant, osc, pulso, I, M, T, E, RX, RY, RZ, ap, su, re, es, dot, len, nor, cru, hx, cs, lerpc, Escena, glow, lienzo };
