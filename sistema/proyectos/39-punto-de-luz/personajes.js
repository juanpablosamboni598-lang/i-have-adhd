/* Punto de luz · personajes y fondos. Sin dependencias, determinista (todo depende de t, en segundos).
   PDL.dibuja(ctx, id, x, y, alto, {pose, t, giro, ...})   x,y = centro de los pies; alto = px de una figura de estatura 1
     ids: estratega ausente conector video resenas persona · sueltos: camara microfono pantalla estrella resena g0..g12
     pose: reposo, caminar o un gesto (PDL.GESTOS[id]) · mezcla de poses: {pose:'reposo', hacia:'jugada', k:0..1}
     giro: 0 frente, 90 perfil a la derecha · modo:'contorno', lleno:0..1 (El Ausente, pose 'hueco' = sin cohete) · arma:0..1 con origen:[x,y] (nace del punto)
     claro:true sobre fondo claro · tapa:'#11100F' oculta lo de atras · al: opacidad · gris:true prueba de silueta · hilos:false
   PDL.grupo(ctx,{t,lleno,hueco,brindis}) foto de 13 en coordenadas 1080x1920 · PDL.punto(ctx,x,y,r,{de,a,k,t,al}) · PDL.morf(ctx,A,B,k)
   PDL.nube(id,alto,opts) -> puntos [{x,y,l,c}] · PDL.ancla(id,nombre,x,y,alto,opts) -> [x,y] de una mano, pieza, etc.
   PDL.fondos.bar|oficina|mapa|claro(ctx,{t}) (mapa: huecos:[[x0,y0,x1,y1]] deja zonas sin orbitas) · PDL.cometa(ctx,x0,y0,cx,cy,x1,y1,col,k)                                     */
(function (G) {
'use strict';
const COL = { N: '#11100F', O: '#FF6A2B', C: '#F4EADB', R: '#FF3F6E', V: '#8D6BFF', A: '#FFC247', T: '#C8623A', TOSTADO: '#CB9C62', MARFIL: '#FFFAF0', LILA: '#D3C6FF' };
const S = Math.sin, K = Math.cos, PI = Math.PI, TAU = PI * 2, abs = Math.abs, max = Math.max, min = Math.min, hyp = Math.hypot;
const lim = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, lerp = (a, b, k) => a + (b - a) * k;
const suave = k => { k = lim(k); return k * k * (3 - 2 * k) };
const azar = n => { const x = S(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x) };
const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), rgb = a => `rgb(${a.map(Math.round).join()})`;
const mz = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k);
const gira = (p, a) => { const c = K(a), s = S(a); return [p[0] * c + p[2] * s, p[1], -p[0] * s + p[2] * c] };

/* ---------- piezas 3D (unidades: 1 = estatura; y hacia arriba; z hacia la camara) ---------- */
const cap = (a, b, ra, rb, m) => ({ k: 'cap', a, b, ra, rb: rb == null ? ra : rb, m });
const elip = (c, r, m, rz = 0, rx = 0, ry = 0) => ({ k: 'elip', c, r, m, e: [rz, rx, ry] });
const caja = (c, r, m, rz = 0, rx = 0, ry = 0) => ({ k: 'caja', c, r, m, e: [rz, rx, ry] });
const loft = (s, m) => ({ k: 'loft', s, m });                    // s: [[x,y,z],rx,rz] de arriba a abajo
const poli = (c, pts, e, m, rz = 0, biselado = 0) => ({ k: 'poli', c, pts, e, m, rz, b: biselado });
const ESTRELLA = Array.from({ length: 10 }, (_, i) => { const r = i % 2 ? .46 : 1, a = PI / 2 + i * PI / 5; return [K(a) * r, S(a) * r] });
const CABALLO = [[-.36, 0], [.38, 0], [.36, .2], [.42, .5], [.36, .8], [.2, 1.02], [.1, 1.2], [.02, 1.0], [-.2, .9], [-.5, .66], [-.52, .5], [-.38, .44], [-.14, .56], [-.1, .46], [-.3, .22]];

function matriz(e, g) {                                        // columnas = ejes de la pieza ya girada
  return [[1, 0, 0], [0, 1, 0], [0, 0, 1]].map(v => {
    let [x, y, z] = v, c = K(e[1]), s = S(e[1]); [y, z] = [y * c - z * s, y * s + z * c];
    c = K(e[0]); s = S(e[0]); [x, y] = [x * c - y * s, x * s + y * c];
    return gira([x, y, z], g + e[2]);
  });
}
/* rasteriza las piezas a una rejilla con profundidad, normal y material */
function trama3D(piezas, g, paso) {
  let x0 = 9, x1 = -9, y0 = 9, y1 = -9; const L = [];
  for (const p of piezas) {
    let q;
    if (p.k === 'cap') { const a = gira(p.a, g), b = gira(p.b, g); q = { ...p, a, b, bx: [min(a[0] - p.ra, b[0] - p.rb), max(a[0] + p.ra, b[0] + p.rb), min(a[1] - p.ra, b[1] - p.rb), max(a[1] + p.ra, b[1] + p.rb)] } }
    else if (p.k === 'loft') {
      const s = p.s.map(v => ({ c: gira(v[0], g), rx: v[1], rz: v[2] })); q = { ...p, s, bx: [9, -9, s[s.length - 1].c[1], s[0].c[1]] };
      for (const v of s) { const r = max(v.rx, v.rz); q.bx[0] = min(q.bx[0], v.c[0] - r); q.bx[1] = max(q.bx[1], v.c[0] + r) }
    } else {
      const c = gira(p.c, g), R = p.k === 'poli' ? null : matriz(p.e, g), r = p.k === 'poli' ? max(...p.pts.map(v => hyp(v[0], v[1]))) * p.e : hyp(...p.r);
      q = { ...p, c, R, bx: [c[0] - r, c[0] + r, c[1] - r, c[1] + r] };
      if (p.k === 'poli') { const k = K(g); q.sx = (k < 0 ? -1 : 1) * max(.55, abs(k)) }
    }
    L.push(q); x0 = min(x0, q.bx[0]); x1 = max(x1, q.bx[1]); y0 = min(y0, q.bx[2]); y1 = max(y1, q.bx[3]);
  }
  const i0 = Math.floor(x0 / paso) - 1, j0 = Math.floor(y0 / paso) - 1, W = Math.ceil(x1 / paso) + 2 - i0, H = Math.ceil(y1 / paso) + 2 - j0;
  const Z = new Float32Array(W * H).fill(-99), NX = new Float32Array(W * H), NY = new Float32Array(W * H), NZ = new Float32Array(W * H), M = new Array(W * H);
  const pon = (n, z, a, b, c, m) => { if (z > Z[n]) { Z[n] = z; const d = hyp(a, b, c) || 1; NX[n] = a / d; NY[n] = b / d; NZ[n] = c / d; M[n] = m } };
  for (const q of L) {
    const ia = max(0, Math.floor(q.bx[0] / paso) - i0), ib = min(W - 1, Math.ceil(q.bx[1] / paso) - i0), ja = max(0, Math.floor(q.bx[2] / paso) - j0), jb = min(H - 1, Math.ceil(q.bx[3] / paso) - j0);
    for (let j = ja; j <= jb; j++) for (let i = ia; i <= ib; i++) {
      const X = (i + i0) * paso, Y = (j + j0) * paso, n = j * W + i;
      if (q.k === 'cap') {
        const dx = q.b[0] - q.a[0], dy = q.b[1] - q.a[1], dd = dx * dx + dy * dy, h = dd < 1e-9 ? 0 : lim(((X - q.a[0]) * dx + (Y - q.a[1]) * dy) / dd);
        const r = lerp(q.ra, q.rb, h), ex = X - q.a[0] - dx * h, ey = Y - q.a[1] - dy * h, d2 = ex * ex + ey * ey;
        if (d2 < r * r) { const z = Math.sqrt(r * r - d2); pon(n, lerp(q.a[2], q.b[2], h) + z, ex, ey, z, q.m) }
      } else if (q.k === 'loft') {
        const s = q.s; let a = 0; while (a < s.length - 2 && Y < s[a + 1].c[1]) a++;
        const A = s[a], B = s[a + 1], h = (A.c[1] - Y) / ((A.c[1] - B.c[1]) || 1e-6); if (h < 0 || h > 1) continue;
        const rx = lerp(A.rx, B.rx, h), rz = lerp(A.rz, B.rz, h), dx = X - lerp(A.c[0], B.c[0], h), c = K(g), se = S(g), P = 1 / (rx * rx), Q = 1 / (rz * rz);
        // u=dx*c-z*se ; w=dx*se+z*c
        const aa = se * se * P + c * c * Q, bb = 2 * dx * c * se * (Q - P), cc = dx * dx * (c * c * P + se * se * Q) - 1, D = bb * bb - 4 * aa * cc; if (D < 0) continue;
        const z = (-bb + Math.sqrt(D)) / (2 * aa), u = dx * c - z * se, w = dx * se + z * c, nl = gira([u * P, 0, w * Q], g); if (q.ab && w > 0 && abs(u) < q.ab(Y)) continue; const lr = hyp(nl[0], nl[2]) || 1, pend = (rx - lerp(A.rx, B.rx, 0) + (B.rx - A.rx)) / ((A.c[1] - B.c[1]) || 1);
        pon(n, lerp(A.c[2], B.c[2], h) + z, nl[0] / lr, lim(pend * .5, -.8, .8), nl[2] / lr, q.m);
      } else if (q.k === 'poli') {
        const u0 = (X - q.c[0]) / q.sx / q.e, v0 = (Y - q.c[1]) / q.e, c = K(-q.rz), s = S(-q.rz), u = u0 * c - v0 * s, v = u0 * s + v0 * c; let d = false; const P = q.pts;
        for (let a = 0, b = P.length - 1; a < P.length; b = a++) if ((P[a][1] > v) !== (P[b][1] > v) && u < (P[b][0] - P[a][0]) * (v - P[a][1]) / (P[b][1] - P[a][1]) + P[a][0]) d = !d;
        if (d) { const f = Math.floor((Math.atan2(v, u) + TAU) / (PI / 5)) % 2; pon(n, q.c[2] + .02, q.b ? (f ? .3 : -.3) : u * .7 - .2, q.b ? .2 : .2, 1, q.m) }
      } else {
        const R = q.R, r = q.r, o = [X - q.c[0], Y - q.c[1], 0], a = R.map(e => e[0] * o[0] + e[1] * o[1]), d = R.map(e => e[2]);
        if (q.k === 'elip') {
          let aa = 0, bb = 0, cc = -1; for (let t = 0; t < 3; t++) { const f = 1 / (r[t] * r[t]); aa += d[t] * d[t] * f; bb += 2 * a[t] * d[t] * f; cc += a[t] * a[t] * f }
          const D = bb * bb - 4 * aa * cc; if (D < 0) continue; const z = (-bb + Math.sqrt(D)) / (2 * aa), nl = [0, 1, 2].map(t => (a[t] + d[t] * z) / (r[t] * r[t]));
          pon(n, q.c[2] + z, ...[0, 1, 2].map(t => R[0][t] * nl[0] + R[1][t] * nl[1] + R[2][t] * nl[2]), q.m);
        } else {
          let za = -9, zb = 9, e = 0, sg = 1, ok = true;
          for (let t = 0; t < 3; t++) { if (abs(d[t]) < 1e-5) { if (abs(a[t]) > r[t]) ok = false; continue } const u = (-r[t] - a[t]) / d[t], v = (r[t] - a[t]) / d[t], lo = min(u, v), hi = max(u, v); if (lo > za) za = lo; if (hi < zb) { zb = hi; e = t; sg = d[t] > 0 ? 1 : -1 } }
          if (ok && za < zb) pon(n, q.c[2] + zb, R[e][0] * sg, R[e][1] * sg, R[e][2] * sg, q.m);
        }
      }
    }
  }
  return { W, H, i0, j0, Z, NX, NY, NZ, M };
}

/* ---------- esqueleto ---------- */
function ik(a, t, l1, l2, polo) {
  let d = t.map((v, i) => v - a[i]), L = hyp(...d) || 1e-6; const m = (l1 + l2) * .995; if (L > m) { d = d.map(v => v * m / L); L = m }
  const u = d.map(v => v / L), pu = polo[0] * u[0] + polo[1] * u[1] + polo[2] * u[2]; let p = polo.map((v, i) => v - u[i] * pu); const pl = hyp(...p) || 1; p = p.map(v => v / pl);
  const c = lim((l1 * l1 + L * L - l2 * l2) / (2 * l1 * L), -1, 1), s = Math.sqrt(1 - c * c);
  return [a.map((v, i) => v + u[i] * l1 * c + p[i] * l1 * s), a.map((v, i) => v + d[i])];
}
/* pose: manos respecto al cuello; D = derecha de la pantalla, I = izquierda; pies respecto al suelo */
const BASE = { cad: [0, .5, 0], incl: 0, lado: 0, cab: [0, 0], mD: [.15, -.31, .03], mI: [-.15, -.31, .03], cD: [.5, -.3, -1], cI: [-.5, -.3, -1], pD: [.062, 0, .01], pI: [-.062, 0, .01], rD: [.1, 0, 1], rI: [-.1, 0, 1], x: 0 };
const P = o => ({ ...BASE, ...o });
const mezclaPose = (a, b, k) => { const r = {}; for (const n in { ...a, ...b }) { const u = a[n], v = b[n]; r[n] = u == null ? v : v == null ? u : Array.isArray(u) ? mz(u, v, k) : typeof u === 'number' ? lerp(u, v, k) : k < .5 ? u : v } return r };
const respira = (p, t, f = 0) => { const b = S(t * 2.1 + f) * .004; return { ...p, cad: [p.cad[0], p.cad[1] - .003 + b * .5, p.cad[2]], mD: [p.mD[0], p.mD[1] + b, p.mD[2]], mI: [p.mI[0], p.mI[1] + b, p.mI[2]] } };
function anda(t, o = {}) {                                      // un ciclo por segundo
  const w = t * TAU, pie = f => { const s = S(w + f), c = K(w + f); return [s * .17, max(0, c) * .07] }, a = pie(0), b = pie(PI);
  return P({ cad: [0, .485 + abs(K(w)) * .012, 0], incl: .07, mD: [.14, -.285 + abs(S(w)) * .02, b[0] * .95], mI: [-.14, -.285 + abs(S(w)) * .02, a[0] * .95], pD: [.05, a[1], a[0]], pI: [-.05, b[1], b[0]], paso: S(w), ...o });
}
function esqueleto(c, p) {
  const g = c.g || 1, cad = p.cad, sh = .31, ca = K(p.incl), sa = S(p.incl), cl = K(p.lado), sl = S(p.lado);
  const T = v => { const y = v[1] * ca - v[2] * sa, z = v[1] * sa + v[2] * ca; return [cad[0] + v[0] * cl + y * sl, cad[1] - v[0] * sl + y * cl, cad[2] + z] };
  const hx = .108 * (c.hom || lerp(1, g, .6)), J = { T, cuello: T([0, sh, 0]), cab: T([p.cab[0] * .05, sh + .118, p.cab[1] * .05]) };
  for (const s of ['D', 'I']) {
    const k = s === 'D' ? 1 : -1, m = p['m' + s], h = T([hx * k, sh - .025, 0]), [codo, mano] = ik(h, T([m[0], sh + m[1], m[2]]), .168, .155, p['c' + s]);
    const ci = [cad[0] + .052 * k * g, cad[1] - .035, cad[2] - .014], f = p['p' + s], [rod, tob] = ik(ci, [f[0] * lerp(1, g, .6), f[1] + .045, f[2]], .224, .216, p['r' + s]);
    J['h' + s] = h; J['codo' + s] = codo; J['mano' + s] = mano; J['ci' + s] = ci; J['rod' + s] = rod; J['tob' + s] = tob;
  }
  return J;
}
function cuerpo(c, p, J) {
  const g = c.g || 1, pn = (c.pierna || 1) * g, q = [], m = { l: 1 }, pa = { l: c.pant || .62 }, zp = { l: .5 }, T = J.T, sh = .31, hw = c.hom || lerp(1, g, .6), ag = c.manga || lerp(1, g, .7);
  const s = [[T([0, sh + .045, 0]), .034, .036], [T([0, sh + .03, 0]), .05 * hw, .045], [T([0, sh + .008, 0]), .092 * hw, .056], [T([0, sh - .03, 0]), .124 * hw, .066 * g], [T([0, sh - .1, 0]), .12 * hw, .074 * g], [T([0, sh - .2, 0]), .1 * g, .07 * g], [T([0, .01, 0]), .104 * g, .07 * g], [T([0, -.045, 0]), .104 * g, .078 * g]];
  if (c.abrigo) {                                                // abrigo recto y abierto: detras se ven camisa y pantalon
    const w = (p.paso || 0) * .05, n = T([0, -.045, 0]), lar = c.abrigo, o = s.map(v => [v[0], v[1] * .9, v[2] * .86]), a = s.slice(0, 4).map(v => [v[0], v[1] * 1.04, v[2] * 1.1]);
    a.push([T([0, sh - .1, 0]), .126 * hw, .084 * g], [T([0, sh - .2, 0]), .124 * hw, .084 * g], [n, .124 * hw, .088 * g]);
    for (let i = 1; i <= 3; i++) { const f = i / 3; a.push([[n[0], n[1] - (n[1] - lar) * f, n[2] + w * f * .3], (.124 + .008 * f) * hw, (.094 + .04 * f + abs(w) * f * .9) * g]) }
    q.push(loft(o, { l: .34 }), { ...loft(a, { l: 1.05 }), ab: Y => Y > .64 ? .014 + (Y - .64) * .22 : .014 + (.64 - Y) * .13 });
    for (const k of [-1, 1]) q.push(cap(T([k * .058, sh + .012, .05]), T([k * .03, sh - .15, .083 * g]), .021, .011, { l: 1.25 }));   // solapas
  }
  if (!c.abrigo) q.push(loft(s, m)); q.push(cap(T([0, sh + .01, 0]), J.cab, .034, .03, m), elip(J.cab, [.061, .078, .071], m, -p.lado - p.cab[0] * .3));
  for (const k of ['D', 'I']) {
    const f = k === 'D' ? 1 : -1, h = J['h' + k], e = J['codo' + k], w = J['mano' + k], r = J['rod' + k], t = J['tob' + k];
    q.push(cap(h, e, .037 * ag, .029 * ag, m), cap(e, w, .029 * ag, .02 * ag, m), elip(w, [.023, .027, .023], { l: 1.15 }));
    q.push(cap(J['ci' + k], r, .058 * pn, .043 * pn, pa), cap(r, t, .043 * pn, .031 * pn, pa), cap([t[0], t[1] - .018, t[2] - .012], [t[0] + .012 * f, t[1] - .024, t[2] + .062], .026, .022, zp));
  }
  return q;
}
/* tocados y prendas neutras: ninguna copia a una persona real */
const TOCADO = {
  ala: (J, p) => { const c = J.cab, r = -p.lado; return [elip([c[0], c[1] + .038, c[2]], [.128, .012, .12], { l: .8 }, r), loft([[[c[0], c[1] + .115, c[2]], .046, .046], [[c[0], c[1] + .105, c[2]], .058, .058], [[c[0], c[1] + .03, c[2]], .068, .068]], { l: 1 })] },
  gorra: J => { const c = J.cab; return [elip([c[0], c[1] + .022, c[2] - .004], [.07, .066, .076], { l: .85 }), elip([c[0], c[1] + .03, c[2] + .085], [.05, .009, .05], { l: .7 })] },
  gorro: J => { const c = J.cab; return [elip([c[0], c[1] + .038, c[2] - .006], [.07, .075, .076], { l: .85 }), loft([[[c[0], c[1] + .05, c[2]], .074, .08], [[c[0], c[1] + .018, c[2]], .076, .082]], { l: .62 }), elip([c[0], c[1] + .125, c[2]], [.026, .026, .026], { l: 1.2 })] },
  rizos: J => { const c = J.cab, q = []; for (let i = 0; i < 9; i++) { const a = -.5 + i * (PI + 1) / 8; q.push(elip([c[0] + K(a) * .07, c[1] + .03 + S(a) * .055, c[2] - .015 + (i % 2) * .02], [.036, .036, .045], { l: .75 })) } return q },
  melena: J => { const c = J.cab; return [elip([c[0], c[1] - .012, c[2] - .03], [.083, .105, .068], { l: .7 }), cap([c[0] - .062, c[1], c[2] - .02], [c[0] - .07, c[1] - .1, c[2] - .01], .028, .022, { l: .7 }), cap([c[0] + .062, c[1], c[2] - .02], [c[0] + .07, c[1] - .1, c[2] - .01], .028, .022, { l: .7 })] },
  mono: J => { const c = J.cab; return [elip([c[0], c[1] + .02, c[2] - .012], [.067, .07, .074], { l: .7 }), elip([c[0], c[1] + .1, c[2] - .025], [.036, .034, .036], { l: .85 })] },
  capucha: J => { const c = J.cab; return [elip([c[0], c[1] - .002, c[2] - .022], [.085, .1, .08], { l: .72 }), elip([c[0], c[1] - .09, c[2] - .005], [.088, .034, .07], { l: .8 })] },
  copete: J => { const c = J.cab; return [elip([c[0] + .01, c[1] + .062, c[2] + .005], [.06, .036, .068], { l: .7 }, .25)] },
};
const caballo = (b, e, rz = 0, m = { l: 1.3, c: COL.MARFIL }) => [loft([[[b[0], b[1] + e * .34, b[2]], e * .2, e * .2], [[b[0], b[1] + e * .2, b[2]], e * .26, e * .26], [[b[0], b[1] + e * .14, b[2]], e * .38, e * .38], [[b[0], b[1], b[2]], e * .42, e * .42]], m), poli([b[0], b[1] + e * .3, b[2] + .01], CABALLO, e * .78, m, rz)];
function cohete(c, e, rz, llama) {
  const u = [-S(rz), K(rz)], v = [K(rz), S(rz)], pt = (a, b, z = 0) => [c[0] + v[0] * a * e + u[0] * b * e, c[1] + v[1] * a * e + u[1] * b * e, c[2] + z * e], m = { l: 1.2, c: COL.C };
  const q = [cap(pt(0, -.26), pt(0, .16), .15 * e, .165 * e, m), cap(pt(0, .2), pt(0, .5), .15 * e, .02 * e, { l: 1.15 }), elip(pt(0, .1, .15), [.075 * e, .075 * e, .05 * e], { l: .12 }), cap(pt(0, -.38), pt(0, -.42), .1 * e, .12 * e, { l: .5 })];
  for (const s of [-1, 1]) q.push(poli(pt(0, 0, .05), [[s * .1, -.02], [s * .46, -.34], [s * .46, -.58], [s * .1, -.36]], e, { l: 1.05 }, rz));
  if (llama) q.push(cap(pt(0, -.52), pt(0, -.64 - llama), .11 * e, .02 * e, { l: 1, c: COL.A, em: 1 }));
  return q;
}
const copa = m => [loft([[[m[0], m[1] + .085, m[2] + .02], .03, .03], [[m[0], m[1] + .01, m[2] + .02], .022, .022]], { l: 1.3, c: COL.A, em: .85 })];

/* ---------- reparto ---------- */
const R = {};
R.estratega = {
  col: COL.TOSTADO, alto: 1.06, g: 1, hom: 1.17, abrigo: .29, pierna: 1.14, pant: .42, tocado: 'copete',
  poses: {
    reposo: () => P({ mD: [.235, -.13, .13], cD: [.4, -1, -.4], mI: [-.175, -.27, .03], cI: [-1, 0, -.6], cab: [.15, 0], pieza: 0, pD: [.075, 0, .02], pI: [-.075, 0, .01] }),
    panel: () => P({ mD: [.235, -.13, .13], cD: [.4, -1, -.4], mI: [-.145, -.31, .03], pieza: 0, pD: [.075, 0, .02], pI: [-.075, 0, .01] }),
    foto: () => P({ mD: [.12, -.17, .17], cD: [.6, -1, -.3], mI: [-.145, -.31, .03], pieza: 0, pz: .135, pD: [.075, 0, .02], pI: [-.075, 0, .01] }),
    caminar: t => anda(t, { mD: [.215, -.14, .13], cD: [.4, -1, -.4], incl: .03, pieza: 0 }),
    jugada: t => { const b = S(t * 2.4) * .5 + .5; return P({ cad: [.02, .49, 0], lado: .2, incl: .1, mD: [.3, -.135 + b * .05, .12], cD: [.3, 1, -.3], mI: [-.175, -.26, .03], cI: [-1, 0, -.6], cab: [.6, .5], pieza: 1, pI: [-.1, 0, 0], pD: [.1, 0, .03] }) },
    pensar: () => P({ lado: .03, mD: [.04, .035, .125], cD: [.4, -1, .2], mI: [-.2, -.17, .12], cI: [-.6, -1, -.3], cab: [.3, .3], pieza: 2 }),
    vigilar: () => P({ mD: [.21, .03, .07], cD: [1, -.2, 0], mI: [-.17, -.25, .02], cI: [-1, 0, -.3], cab: [.3, 0], pieza: 3, pI: [-.1, 0, 0], pD: [.08, 0, .02] }),
  },
  extra(J, p) {
    const h = J.manoD, q = [];
    if (p.pieza === 0) q.push(...caballo([h[0] + .012, h[1] + .022, h[2] + .01], p.pz || .2));
    else if (p.pieza === 1) { q.push(...caballo([h[0] + .035, h[1] - .165, h[2]], .19)); const y = .47; for (let i = 0; i < 5; i++) for (let k = 0; k < 2; k++) q.push(caja([.24 + i * .062, y - k * .014, .12], [.031, .008, .09], { l: (i + k) % 2 ? .3 : 1.25 })); q.push(caja([.365, y - .045, .12], [.215, .018, .12], { l: .7 }), cap([.365, y - .06, .12], [.365, .05, .12], .026, .026, { l: .6 }), elip([.365, .025, .12], [.12, .028, .1], { l: .7 })) }
    else if (p.pieza === 2) { const m = J.manoI; q.push(...caballo([m[0] - .005, m[1] + .022, m[2] + .01], .2)) }
    else q.push(...caballo([.27, .0, .05], .33));
    return q;
  },
  ancla: { pieza: (J, p) => p.pieza === 2 ? [J.manoI[0], J.manoI[1] + .12, J.manoI[2]] : [J.manoD[0], J.manoD[1] + .12, J.manoD[2]] },
};
R.ausente = {
  col: COL.O, alto: .98, g: 1.17, manga: 1.18, pant: .85, hom: 1.14,
  poses: {
    reposo: () => P({ pD: [.085, 0, .01], pI: [-.085, 0, .01], mD: [.245, -.1, .1], cD: [.6, -1, -.3], mI: [-.15, -.285, .02], cI: [-1, 0, -.2], coh: 0 }),
    hueco: () => P({ pD: [.08, 0, .01], pI: [-.08, 0, .01], mD: [.175, -.3, .03], mI: [-.175, -.3, .03], coh: 9 }),   // sin objeto: el cohete llega despues
    caminar: t => anda(t, { mD: [.235, -.1, .1], cD: [.6, -1, -.3], coh: 0 }),
    lanzar: t => P({ pD: [.11, 0, .01], pI: [-.11, 0, .01], cad: [0, .49, 0], mD: [.2, .25, .05], cD: [1, 0, -.2], mI: [-.24, -.2, .02], cI: [-.5, .2, -1], cab: [.4, 0], coh: 1, v: (t * .9) % 1 }),
    llegar: t => P({ mI: [-.235 + S(t * 9) * .025, .2, .05], cI: [-1, -.4, 0], mD: [.245, -.1, .1], cD: [.6, -1, -.3], coh: 0, lado: -.05, pD: [.1, 0, 0], pI: [-.08, 0, .04] }),
    flotar: t => P({ cad: [0, .6 + S(t * 2) * .02, 0], lado: .22, mD: [.27, .1, .06], cD: [.5, -1, 0], mI: [-.27, .03, .03], cI: [-.5, -1, 0], pD: [.16, .2, -.05], pI: [-.03, .09, .05], rD: [.6, 0, 1], coh: 2 }),
  },
  extra(J, p, t) {                                               // mochila de tanques, botas y cohete
    const T = J.T, q = []; for (const s of [-1, 1]) q.push(cap(T([s * .062, .33, -.1]), T([s * .062, .08, -.1]), .047, .047, { l: .62 }), cap(T([s * .062, .35, -.1]), T([s * .062, .375, -.1]), .02, .016, { l: 1.1 }));
    for (const k of ['D', 'I']) { const a = J['tob' + k]; q.push(cap([a[0], a[1] + .055, a[2]], [a[0], a[1] - .005, a[2]], .046, .042, { l: 1.1 })) }
    q.push(loft([[T([0, .025, 0]), .126, .086], [T([0, -.012, 0]), .126, .086]], { l: .45 }));
    const h = J.manoD; if (p.coh > 2.5) return q;
    if (p.coh === 1) q.push(...cohete([h[0] + .02, h[1] + .24 + p.v * .17, h[2]], .33, -.1, .1 + .1 * abs(S(t * 23))));
    else q.push(...cohete([h[0] + .05, h[1] + (p.coh === 2 ? .13 : .215), h[2] + .03], .36, p.coh === 2 ? -.5 : -.05, p.coh === 2 ? .1 + .07 * abs(S(t * 23)) : 0));
    return q;
  },
  ancla: { cohete: J => [J.manoD[0], J.manoD[1] + .1, J.manoD[2]] },
};
R.conector = {
  col: COL.V, alto: 1, g: 1, pant: .88,
  poses: {
    reposo: t => P({ mD: [.265, -.03 + S(t * 1.7) * .01, .12], cD: [.4, -1, -.3], mI: [-.15, -.3, .03], lado: -.03, cab: [.3, 0], hilo: 1 }),
    caminar: t => anda(t, { mD: [.26, -.03, .12], cD: [.4, -1, -.3], hilo: 1, viento: 1 }),
    foto: () => P({ mD: [.17, -.1, .14], cD: [.5, -1, -.3], mI: [-.15, -.3, .03], nodo: 1, hilo: 5 }),
    conectar: t => P({ mD: [.3, .1 + S(t * 2) * .01, .06], cD: [.4, -1, -.2], mI: [-.3, .1 - S(t * 2) * .01, .06], cI: [-.4, -1, -.2], pD: [.09, 0, .02], pI: [-.09, 0, .01], hilo: 2 }),
    tejer: t => P({ mD: [.17 + S(t * 2) * .012, -.07, .2], cD: [.7, -1, -.2], mI: [-.17 - S(t * 2) * .012, -.07, .2], cI: [-.7, -1, -.2], incl: .05, cab: [0, .5], hilo: 3 }),
    lanzar: t => P({ incl: .12, lado: .16, mD: [.29, .14, .1], cD: [.3, -1, 0], mI: [-.21, -.2, -.1], cI: [-.5, 0, -1], pD: [.15, 0, .05], pI: [-.12, 0, -.05], hilo: 4, viento: 1 }),
  },
  extra(J, p, t) {                                               // bufanda pegada al cuello, con una punta fina que cae al pecho
    const c = J.cuello, q = [elip([c[0], c[1] + .028, c[2]], [.082, .04, .072], { l: 1.1, c: COL.LILA })], w = S(t * 2.4) * .006; let a = [c[0] + .03, c[1] + .005, c[2] + .062];
    for (let i = 1; i <= 4; i++) { const b = [c[0] + .03 + .006 * i + w * i / 2, c[1] + .005 - i * .045, c[2] + .062 + .008 * i]; q.push(cap(a, b, .027, .029, { l: i % 2 ? 1.15 : 1, c: COL.LILA })); a = b }
    if (p.nodo) q.push(elip([J.manoD[0], J.manoD[1] + .01, J.manoD[2] + .02], [.028, .028, .028], { l: 1, c: COL.LILA, em: .9 })); return q;
  },
  hilos(J, p, t) {
    const d = J.manoD, i = J.manoI, w = S(t * 1.6) * .015;
    if (p.hilo === 5) return [[.01, .2], [.115, .15], [.15, .03]].map(([x, y]) => [d, [d[0] + x * .6, d[1] + y * .45], [d[0] + x, d[1] + y]]);   // nodo con tres hilos cortos
    if (p.hilo === 1) return [[d, [d[0] + .1, d[1] + .16], [d[0] + .2, d[1] + .3 + w]], [d, [d[0] + .14, d[1] + .03], [d[0] + .28, d[1] + .1 - w]], [d, [d[0] + .1, d[1] - .1], [d[0] + .26, d[1] - .12 + w]]];
    if (p.hilo === 2) return [-1, 1].flatMap(s => { const m = s > 0 ? d : i; return [[m, [m[0], m[1] + .14], [m[0] - s * .1, m[1] + .3 + w]], [m, [m[0] + s * .08, m[1] + .1], [m[0] + s * .15, m[1] + .2 - w]], [m, [m[0] + s * .08, m[1] - .06], [m[0] + s * .18, m[1] - .14 + w]]] }).concat([[i, [0, 1.42], d]]);
    if (p.hilo === 3) return [0, 1, 2, 3].map(n => [i, [S(t * 2 + n) * .03, (d[1] + i[1]) / 2 + .16 - n * .1], d, 1]).concat([[d, [d[0] + .1, d[1] + .08], [d[0] + .17, d[1] + .2 + w]], [i, [i[0] - .1, i[1] + .08], [i[0] - .17, i[1] + .2 - w]]]);
    return [[d, [d[0] + .1, d[1] + .1], [d[0] + .28, d[1] + .09 + w]], [d, [d[0] + .06, d[1] + .16], [d[0] + .2, d[1] + .24]], [d, [d[0] + .12, d[1] - .02], [d[0] + .3, d[1] - .08 - w]]];
  },
  ancla: { hilo: J => J.manoD },
};
/* trio del video */
R.camara = {
  col: COL.R, alto: 1.04, g: .96, tocado: 'gorra', pant: .55,
  poses: {
    reposo: () => P({ mD: [.2, .03, .13], cD: [1, -1, -.2], mI: [-.15, -.3, .03], cab: [-.5, 0], cam: 0 }),
    caminar: t => anda(t, { mD: [.2, .03, .13], cD: [1, -1, -.2], cam: 0, cab: [-.5, 0] }),
    grabar: t => P({ incl: .1, mD: [.2, .03, .13], cD: [1, -1, -.2], mI: [-.17, -.22, .04], cI: [-1, 0, -.2], cab: [-.5, .2], pD: [.1, 0, -.1], pI: [-.1, 0, .12], cam: 0 }),
    mostrar: () => P({ mD: [.2, .03, .13], cD: [1, -1, -.2], mI: [-.25, .02, .1], cI: [-.5, -1, -.2], cam: 0, cab: [-.5, 0] }),
    celebrar: t => P({ mD: [.18, .24 + abs(S(t * 5)) * .02, .03], cD: [1, 0, 0], mI: [-.2, .24 - abs(S(t * 5)) * .02, .03], cI: [-1, 0, 0], cam: 1, pD: [.1, 0, 0], pI: [-.1, 0, 0] }),
  },
  extra(J, p) {                                                  // camara grande: caja al hombro, lente lateral y luz roja
    const h = J.hD, c = p.cam ? [.02, (J.manoD[1] + J.manoI[1]) / 2 + .1, J.manoD[2]] : [h[0] + .115, h[1] + .125, h[2] + .05], m = { l: 1.15 }, x = c[0], y = c[1], z = c[2];
    const q = [caja(c, [.155, .085, .06], m), cap([x + .16, y, z], [x + .22, y, z], .045, .072, { l: .7 }), elip([x + .262, y, z + .01], [.022, .056, .056], { l: 1, c: COL.C, em: .95 }), cap([x - .16, y + .02, z], [x - .2, y + .02, z], .03, .036, { l: .6 }), elip([x + .105, y + .035, z + .06], [.046, .046, .012], { l: .05 }), elip([x + .105, y + .035, z + .075], [.03, .03, .02], { l: 1, c: '#FF1E12', em: .72 })];
    for (const [dx, r] of [[-.082, .076], [.075, .068]]) q.push(elip([x + dx, y + .085 + r * .9, z], [r, r, .03], { l: .95 }), elip([x + dx, y + .085 + r * .9, z + .03], [r * .34, r * .34, .02], { l: .15 }));   // carretes
    return q;
  },
};
R.microfono = {
  col: COL.R, alto: .97, g: 1.12, tocado: 'rizos', pant: .6,
  poses: {
    reposo: t => P({ mD: [.12, .2, .07], cD: [1, -.3, 0], mI: [-.17, .13, .07], cI: [-1, -.5, 0], per: [1, .58 + S(t) * .01] }),
    caminar: t => anda(t, { mD: [.12, .2, .07], cD: [1, -.3, 0], mI: [-.17, .13, .07], cI: [-1, -.5, 0], per: [1, .58] }),
    grabar: () => P({ lado: .08, mD: [.16, .2, .1], cD: [.8, -.6, 0], mI: [-.13, .1, .1], cI: [-1, -.5, 0], per: [1, .7], pD: [.13, 0, .02], pI: [-.09, 0, 0] }),
    mostrar: () => P({ mD: [.17, -.02, .1], cD: [.6, -1, 0], mI: [-.15, -.3, .03], per: [0, 0] }),
    celebrar: t => P({ mD: [.2, .22 + abs(S(t * 5 + 1)) * .02, .03], cD: [1, 0, 0], mI: [-.24, .2, .03], cI: [-1, 0, 0], per: [1, 1.3], pD: [.1, 0, 0], pI: [-.1, 0, 0] }),
  },
  extra(J, p) {
    const d = J.manoD, pel = (c, rx) => { const q = [elip(c, [rx, .066, .066], { l: .95 })]; for (let i = 0; i < 26; i++) { const a = i * 2.4, f = -1 + 2 * (i + .5) / 26, r = Math.sqrt(1 - f * f * .8); q.push(elip([c[0] + f * rx, c[1] + S(a) * .058 * r, c[2] + K(a) * .058 * r], [.019, .024, .02], { l: i % 2 ? 1.2 : .78 })) } return q };
    if (p.per[0] < .5) return [cap([d[0], .02, d[2]], [d[0], 1.06, d[2]], .012, .012, { l: .9 }), ...pel([d[0], 1.11, d[2]], .1)];
    const a = p.per[1], b = [d[0] + K(a) * .46, d[1] + S(a) * .46, d[2]], e = [d[0] - K(a) * .34, d[1] - S(a) * .34, d[2]];
    return [cap(e, b, .012, .012, { l: 1 }), cap(b, [b[0], b[1] - .03, b[2]], .01, .01, { l: 1 }), ...pel([b[0], b[1] - .07, b[2]], .115)];
  },
};
R.pantalla = {
  col: COL.R, alto: .86, g: .92, tocado: 'capucha', pant: .55,
  poses: {
    reposo: () => P({ mD: [.17, -.15, .15], cD: [1, -.6, -.2], mI: [-.17, -.15, .15], cI: [-1, -.6, -.2] }),
    caminar: t => anda(t, { mD: [.17, -.15, .15], cD: [1, -.6, -.2], mI: [-.17, -.15, .15], cI: [-1, -.6, -.2] }),
    foto: () => P({ mD: [.1, -.17, .16], cD: [1, -.5, -.2], mI: [-.1, -.17, .16], cI: [-1, -.5, -.2], ps: .58 }),
    grabar: () => P({ cad: [0, .33, -.03], mD: [.17, -.06, .17], cD: [1, -.6, -.2], mI: [-.17, -.06, .17], cI: [-1, -.6, -.2], pD: [.15, 0, .05], pI: [-.15, 0, .05], rD: [.8, 0, 1], rI: [-.8, 0, 1] }),
    mostrar: () => P({ mD: [.18, .25, .06], cD: [1, 0, 0], mI: [-.18, .25, .06], cI: [-1, 0, 0], pD: [.1, 0, 0], pI: [-.1, 0, 0] }),
    celebrar: t => P({ cad: [0, .53 + abs(S(t * 5)) * .05, 0], mD: [.18, .25, .06], cD: [1, 0, 0], mI: [-.18, .25, .06], cI: [-1, 0, 0], pD: [.12, .05 + abs(S(t * 5)) * .05, -.05], pI: [-.1, .02 + abs(S(t * 5)) * .05, .03] }),
  },
  extra(J, p, t) {
    const a = J.manoD, b = J.manoI, e = p.ps || 1, c = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + .035 * e, (a[2] + b[2]) / 2 + .035], k = .9 + .1 * S(t * 3);
    return [caja(c, [.205 * e, .14 * e, .012], { l: .5, c: COL.C }), caja([c[0], c[1], c[2] + .01], [.188 * e, .123 * e, .008], { l: 1, c: '#FFE3DC', em: .74 }), poli([c[0], c[1], c[2] + .03], [[-.5, .62], [.72, 0], [-.5, -.62]], .125 * e * k, { l: 1, c: COL.R, em: .62 })];
  },
};
/* duo de las resenas */
R.estrella = {
  col: COL.A, alto: 1.05, g: .88, pant: .55, tocado: 'mono',
  poses: {
    reposo: t => P({ mD: [.11, .27, .03], cD: [1, -.2, 0], mI: [-.11, .27, .03], cI: [-1, -.2, 0], est: [0, .125, .2, S(t * 1.5) * .05] }),
    caminar: t => anda(t, { mD: [.11, .27, .03], cD: [1, -.2, 0], mI: [-.11, .27, .03], cI: [-1, -.2, 0], est: [0, .125, .2, S(t * TAU) * .06] }),
    puntuar: t => P({ lado: .1, mD: [.27, .2, .05], cD: [.6, -1, 0], mI: [-.17, -.26, .02], cI: [-1, 0, -.2], est: [.0, .1, .13, S(t * 2) * .1], fila: 1 }),
    foto: () => P({ mD: [.13, -.13, .16], cD: [.8, -1, 0], mI: [-.15, -.3, .03], est: [0, .075, .105, 0], fila: 1 }),
    abrazar: t => P({ mD: [.075, -.12, .2], cD: [1, -.4, 0], mI: [-.075, -.2, .2], cI: [-1, -.4, 0], cab: [.2, .3], est: [-.08, 0, .19, S(t * 2) * .05] }),
    entregar: t => P({ incl: .08, lado: .1, mD: [.27, .1, .1], cD: [.3, -1, -.2], mI: [-.15, -.27, .02], cI: [-1, 0, -.2], est: [.04, .15, .17, S(t * 2) * .08], pD: [.1, 0, .04], pI: [-.1, 0, 0] }),
  },
  extra(J, p) { const a = J.manoD, b = J.manoI, solo = p.fila || p.mD[0] > .2, c = solo ? a : [0, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2], e = p.est; return [poli([(solo ? a[0] : (a[0] + b[0]) / 2) + (solo ? e[0] : 0), c[1] + e[1], c[2] + .03], ESTRELLA, e[2], { l: 1.3 }, e[3], 1)] },
  ancla: { estrella: J => [J.manoD[0], J.manoD[1] + .12, J.manoD[2]] },
};
const GLOBO = (() => { const q = [], r = .22, f = [[1 - r, .62 - r, 0], [-1 + r, .62 - r, 1], [-1 + r, -.62 + r, 2], [1 - r, -.62 + r, 3]]; for (const [x, y, k] of f) { for (let i = 0; i < 5; i++) { const a = k * PI / 2 + i * PI / 8; q.push([x + K(a) * r, y + S(a) * r]) } if (k === 2) q.push([-.5, -.62], [-.62, -1.02], [-.1, -.62]) } return q })();
R.resena = {
  col: COL.A, alto: .84, g: 1.16, tocado: 'ala', pant: .6,
  poses: {
    reposo: t => P({ mD: [.235, .0, .1], cD: [.6, -1, -.1], mI: [-.17, -.26, .02], cI: [-1, 0, -.2], gl: S(t * 1.8) * .008 }),
    caminar: t => anda(t, { mD: [.235, .0, .1], cD: [.6, -1, -.1], gl: 0 }),
    puntuar: t => P({ mD: [.27, .1, .1], cD: [.6, -1, -.1], mI: [-.17, -.26, .02], cI: [-1, 0, -.2], gl: S(t * 1.8) * .008, pD: [.1, 0, 0], lado: -.05 }),
    panel: () => P({ mD: [.235, .0, .1], cD: [.6, -1, -.1], mI: [-.15, -.27, .03], gl: 0 }),
    foto: () => P({ mD: [.1, -.19, .17], cD: [.8, -1, 0], mI: [-.15, -.27, .03], gs: .1, gl: 0, gx: -.05 }),
    abrazar: () => P({ mD: [.235, .0, .1], cD: [.6, -1, -.1], mI: [-.29, .0, .06], cI: [-.5, -1, -.1], gl: 0 }),
    entregar: () => P({ lado: -.1, mI: [-.2, .24, .08], cI: [-1, -.3, 0], mD: [.2, .24, .08], cD: [1, -.3, 0], gl: 9, pI: [-.1, 0, .04] }),
  },
  extra(J, p) {
    if (p.gl > 5) return []; const h = J.manoD, e = p.gs || .175, k = e / .175, c = [h[0] + .08 * k + (p.gx || 0), h[1] + .19 * k + (p.gl || 0), h[2] + .02], q = [poli(c, GLOBO, e, { l: 1.15 })];
    for (let i = 0; i < 3; i++) q.push(poli([c[0] + (i - 1) * .1 * k, c[1], c[2] + .02], ESTRELLA, .042 * k, { l: .1, osc: 1 })); return q;
  },
};
R.persona = { col: COL.O, alto: 1, g: 1, pant: .6, poses: { reposo: () => P({}), caminar: t => anda(t), teclear: t => P({ cad: [0, .33, -.02], incl: .14, mD: [.1, -.19 + S(t * 17) * .006, .25], mI: [-.1, -.19 + S(t * 13 + 1) * .006, .25], pD: [.07, 0, .22], pI: [-.07, 0, .2], cab: [0, .3] }), senalar: () => P({ mD: [.28, .1, .12], cD: [.5, -1, 0], cab: [.4, 0] }), festejar: t => P({ mD: [.17, .25 + S(t * 6) * .01, .03], cD: [1, 0, 0], mI: [-.17, .25, .03], cI: [-1, 0, 0] }) } };

/* ---------- trece de la foto ---------- */
const PG = {
  lados: P({}),
  cruz: P({ mD: [-.075, -.14, .13], cD: [1, -.5, -.1], mI: [.075, -.165, .14], cI: [-1, -.5, -.1] }), bols: P({ mD: [.125, -.255, .04], cD: [1, 0, -.4], mI: [-.125, -.255, .04], cI: [-1, 0, -.4] }),
  jarra: P({ mD: [.13, -.235, .02], cD: [1, .1, -.1], mI: [-.13, -.235, .02], cI: [-1, .1, -.1], pD: [.09, 0, 0], pI: [-.09, 0, 0] }), copa: P({ mD: [.175, -.06, .16], cD: [.6, -1, 0], mI: [-.125, -.255, .04], cI: [-1, 0, -.4], copa: 1 }),
  brinda: P({ mD: [.16, .2, .07], cD: [1, -.5, 0], copa: 1 }), atras: P({ mD: [.05, -.29, -.1], cD: [1, 0, -.3], mI: [-.05, -.29, -.1], cI: [-1, 0, -.3] }), mano: P({ mI: [-.14, -.235, .02], cI: [-1, .1, -.1], lado: .06, pI: [-.1, 0, 0] }),
};
const gen = (o, pose) => ({ col: COL.T, pant: .6, ...o, pose, generico: 1 });
R.g0 = gen({ alto: 1.03, g: .92, tocado: 'melena' }, 'cruz'); R.g1 = gen({ alto: .96, g: 1.2 }, 'lados'); R.g2 = gen({ alto: 1.08, g: .95, tocado: 'gorro' }, 'atras'); R.g3 = gen({ col: '#E8935F', alto: .93, g: 1, tocado: 'rizos' }, 'cruz');
R.g4 = gen({ alto: 1.02, g: 1.1, tocado: 'capucha' }, 'cruz'); R.g5 = gen({ col: '#E8935F', alto: .95, g: .95, tocado: 'mono', abrigo: .3 }, 'atras'); R.g6 = gen({ alto: 1, g: 1.25, tocado: 'gorra' }, 'lados'); R.g7 = gen({ alto: .97, g: .9, tocado: 'copete' }, 'atras');
/* g8..g12: version de grupo de quienes si estaban en la foto, con su color y su rasgo */
R.g8 = { ...R.estratega, pose: 'foto' }; R.g9 = { ...R.conector, pose: 'foto' }; R.g10 = { ...R.pantalla, pose: 'foto' }; R.g11 = { ...R.estrella, pose: 'foto' }; R.g12 = { ...R.resena, pose: 'foto' };
for (let i = 0; i < 8; i++) { const d = R['g' + i], f = i * 1.3; d.poses = { reposo: t => respira(PG[d.pose], t, f), caminar: t => anda(t + f), brindis: t => { const b = S(t * 4 + f) * .01; return { ...PG.brinda, mD: [.16, .2 + b, .07] } } } }

const COMP = {
  video: { col: COL.R, m: [['microfono', -.68, .33], ['camara', 0, 0], ['pantalla', .66, .66]], ancho: 1.9 },
  resenas: { col: COL.A, m: [['estrella', -.25, 0], ['resena', .27, .5]], ancho: 1.25 },
};
const GESTOS = { estratega: ['jugada', 'pensar', 'vigilar'], ausente: ['lanzar', 'llegar', 'flotar'], conector: ['conectar', 'tejer', 'lanzar'], video: ['grabar', 'mostrar', 'celebrar'], resenas: ['puntuar', 'abrazar', 'entregar'], persona: ['teclear', 'senalar', 'festejar'] };

/* ---------- puntos ---------- */
const LUZ = (() => { const v = [-.62, .48, .62], d = hyp(...v); return v.map(x => x / d) })();
function armaFigura(id, o) {
  const d = R[id], t = o.t || 0, po = n => { const f = d.poses[n] || d.poses.reposo; let p = f(t); if (!p.cad) p = P(p); return n === 'caminar' ? p : respira(p, t, id.length) };
  let p = po(o.pose || d.pose0 || (d.generico ? 'reposo' : d.pose) || 'reposo'); if (o.hacia) p = mezclaPose(p, po(o.hacia), suave(o.k == null ? 1 : o.k));
  const J = esqueleto(d, p), q = cuerpo(d, p, J); if (d.tocado) q.push(...TOCADO[d.tocado](J, p)); if (d.extra) q.push(...d.extra(J, p, t)); if (p.copa > .5) q.push(...copa(J.manoD));
  return { d, p, J, q };
}
function nube(id, alto, o = {}) {
  if (COMP[id]) {
    const g = (o.giro || 0) * PI / 180, sep = o.pose === 'abrazar' ? .9 : 1; let r = [];
    COMP[id].m.map((m, n) => ({ m, n, z: gira([m[1] * sep, 0, 0], g)[2] })).sort((a, b) => a.z - b.z).forEach(({ m, n }) => { const s = nube(m[0], alto, { ...o, t: (o.t || 0) + m[2] }), dx = gira([m[1] * sep, 0, 0], g)[0] * alto + (n - (COMP[id].m.length - 1) / 2) * lim((abs(S(g)) - .6) * 2.5) * alto * (id === 'video' ? .42 : .48); s.forEach(v => { v.x += dx; v.g = n }); r.push(s) });
    const f = r.flat(); f.grupos = r; f.paso = r[0].paso; f.alto = alto; return f;
  }
  const { d, q } = armaFigura(id, o), e = alto * d.alto, px = o.paso || max(3.1, alto / 96), paso = px / e, g = (o.giro || 0) * PI / 180, r = trama3D(q, g, paso), { W, H, Z, NX, NY, NZ, M } = r, sal = [];
  for (let j = 1; j < H - 1; j++) for (let i = 1; i < W - 1; i++) {
    const n = j * W + i, z = Z[n]; if (z < -50) continue; const m = M[n], v = [n - 1, n + 1, n - W, n + W];
    const dif = max(0, NX[n] * LUZ[0] + NY[n] * LUZ[1] + NZ[n] * LUZ[2]), bor = (1 - NZ[n]) * (1 - NZ[n]) * max(0, NX[n]) * .5;
    let l = (.17 + .8 * dif + bor) * (m.l || 1); if (m.em) l = m.em; else for (const k of v) if (Z[k] > z + .035) { l *= .45; break }
    const X = (i + r.i0) * paso, Y = (j + r.j0) * paso; if (!m.em) l *= lerp(.72, 1.04, lim(Y * 1.1));
    sal.push({ x: X * e, y: -Y * e, l: lim(l, .05, 1.1), c: m.c, b: v.some(k => Z[k] < -50) ? 1 : 0, o: m.osc, h: azar(i * 7.3 + j * 91.7) });
  }
  sal.paso = px; sal.alto = alto; return sal;
}
const TINTA = {}; function tintas(col, claro) {
  const k = col + !!claro; if (TINTA[k]) return TINTA[k]; let b = hex(col), a = []; if (claro) b = hex({ [COL.C]: '#3A2A20', [COL.TOSTADO]: '#4A3222', [COL.MARFIL]: '#E0561A', [COL.LILA]: '#A48EF2', [COL.A]: '#A56200', [COL.O]: '#CF4710', [COL.V]: '#5632CC', [COL.R]: '#C2154A' }[col] || col);
  const osc = claro ? mz(b, [40, 16, 8], .6) : mz(hex(COL.N), b, .3), alt = claro ? b : mz(b, [255, 248, 236], .62);
  for (let i = 0; i <= 12; i++) { const l = i / 12; a.push(rgb(l < .72 ? mz(osc, b, l / .72) : mz(b, alt, (l - .72) / .28))) } return TINTA[k] = a;
}
/* pinta una nube (coordenadas relativas a x,y) */
function pinta(c, N, x, y, o = {}) {
  if (N.grupos && o.tapa) { N.grupos.forEach(g => { g.paso = N.paso; pinta(c, g, x, y, o) }); return }
  const p = o.paso || N.paso, col = o.col || COL.O, A = o.arma == null ? 1 : o.arma, og = o.origen, cont = o.modo === 'contorno', ll = o.lleno || 0, H = N.alto || 1, B = new Map(), t = o.t || 0;
  c.save(); const al = (o.al == null ? 1 : o.al);
  if (o.tapa && A >= 1) { c.fillStyle = o.tapa; c.beginPath(); const s = p * 1.25; for (const v of N) c.rect(x + v.x - s / 2, y + v.y - s / 2, s, s); c.fill() }
  for (const v of N) {
    let l = v.l, r, X = x + v.x, Y = y + v.y, br = 1;
    if (cont) { const f = lim((ll * 1.25 - (-v.y / H) * 1.02 - .12 * v.h) / .07); if (!v.b && f <= 0) continue; r = v.b ? max(.46, (.25 + .24 * l) * f) : (.25 + .24 * l) * f; if (v.b && f < 1) l = lerp(.8 + .2 * S(t * 3 + v.x * .05 + v.y * .03), l, f) } else r = o.claro ? .54 - .1 * l : .24 + .25 * min(1, l);
    if (v.o) { r = .12; l = .1 }
    if (A < 1) { const k = suave(lim(A * 1.7 - .7 * v.h)), q = og || [x, y - H * .5], w = S(k * PI) * H * .12; X = lerp(q[0], X, k) + K(v.h * 40) * w; Y = lerp(q[1], Y, k) + S(v.h * 40) * w; l = lerp(.95, l, k); br = k > 0 ? 1 : .6 }
    const cc = o.gris ? '#9a9a9a' : v.c || (o.colD || col), i = o.gris ? 9 : Math.round(lim(l) * 12), ky = cc + '|' + i; let a = B.get(ky); if (!a) B.set(ky, a = { cc, i, p: [] }); a.p.push(X, Y, r * p * br);
  }
  for (const a of [...B.values()].sort((u, v) => u.i - v.i)) {
    c.fillStyle = o.gris ? '#9a9a9a' : tintas(a.cc, o.claro)[a.i]; c.globalAlpha = al; c.shadowBlur = 0; if (!o.claro && !o.gris && a.i >= 9) { c.shadowColor = a.cc; c.shadowBlur = p * 1.5 }
    c.beginPath(); for (let i = 0; i < a.p.length; i += 3) { c.moveTo(a.p[i] + a.p[i + 2], a.p[i + 1]); c.arc(a.p[i], a.p[i + 1], a.p[i + 2], 0, TAU) } c.fill();
  }
  c.restore();
}
function hilo(c, a, b, d, col, t, alto, o, fase = 0, nodo = true) {
  const w = alto / 300; c.save(); c.globalAlpha = (o.al == null ? 1 : o.al); if (o.claro) col = tintas(col, 1)[9]; c.strokeStyle = o.gris ? '#9a9a9a' : col; c.lineWidth = (o.claro ? 3 : 2.7) * w; c.beginPath(); c.moveTo(...a); c.quadraticCurveTo(...b, ...d); c.stroke(); c.fillStyle = o.gris ? '#9a9a9a' : o.claro ? col : rgb(mz(hex(col), [255, 255, 255], .45)); if (!o.gris && !o.claro) { c.shadowColor = col; c.shadowBlur = 9 * w }
  for (let i = 0; i < 14; i++) { const s = (t * .6 + fase - i * .016) % 1, q = s < 0 ? s + 1 : s, u = 1 - q; c.beginPath(); c.arc(u * u * a[0] + 2 * u * q * b[0] + q * q * d[0], u * u * a[1] + 2 * u * q * b[1] + q * q * d[1], w * (4.2 - i * .22), 0, TAU); c.fill() }
  if (nodo) { c.beginPath(); c.arc(d[0], d[1], 6.5 * w, 0, TAU); c.fill() } c.restore();
}
function dibuja(c, id, x, y, alto, o = {}) {
  const col = o.col || (COMP[id] || R[id]).col, N = nube(id, alto, o), oo = { ...o, col };
  if (o.claro && o.sombra !== false) for (const g of N.grupos || [N]) { const q = g.filter(v => v.y > -alto * .06); if (!q.length) continue; const a = Math.min(...q.map(v => v.x)), b = Math.max(...q.map(v => v.x)), w = (b - a) / 2 + alto * .09; c.save(); c.translate(x + (a + b) / 2 + alto * .05, y + 2); c.scale(1, .17); const r = c.createRadialGradient(0, 0, 0, 0, 0, w); r.addColorStop(0, 'rgba(90,36,14,.55)'); r.addColorStop(.55, 'rgba(90,36,14,.28)'); r.addColorStop(1, 'rgba(90,36,14,0)'); c.fillStyle = r; c.globalAlpha = o.al == null ? 1 : o.al; c.beginPath(); c.arc(0, 0, w, 0, TAU); c.fill(); c.restore() }
  pinta(c, N, x, y, oo);
  const d = R[id]; if (d && d.hilos && o.hilos !== false && (o.arma == null || o.arma > .9)) {
    const f = armaFigura(id, o), e = alto * d.alto, g = (o.giro || 0) * PI / 180, pr = v => { const q = gira([v[0], v[1], v[2] == null ? .12 : v[2]], g); return [x + q[0] * e, y - q[1] * e] };
    // de perfil los hilos siguen saliendo hacia la derecha de la pantalla
    f.J && d.hilos(f.J, f.p, o.t || 0).forEach((h, i) => { const a = pr(h[0]), pl = abs(S(g)) > .8 && !h[3], rel = v => pl ? [a[0] + abs(v[0] - h[0][0]) * e, a[1] - (v[1] - h[0][1]) * e] : pr(v); hilo(c, a, rel(h[1]), rel(h[2]), col, o.t || 0, alto, o, i * .31, !h[3]) });
  }
  if (id === 'resenas' && o.pose === 'puntuar' && o.estrellas !== false) { c.save(); c.globalAlpha = o.al == null ? 1 : o.al; c.fillStyle = o.gris ? '#9a9a9a' : col; if (!o.gris && !o.claro) { c.shadowColor = col; c.shadowBlur = alto * .03 } const n = o.n == null ? 5 : o.n; for (let i = 0; i < 5; i++) { const k = suave(lim(n - i)), r = alto * .055 * (k || .5); c.globalAlpha *= 1; c.beginPath(); ESTRELLA.forEach((v, j) => c[j ? 'lineTo' : 'moveTo'](x + (i - 2) * alto * .145 + v[0] * r, y - alto * 1.42 - v[1] * r)); c.closePath(); c.fill() } c.restore() }
  return N;
}
function ancla(id, nombre, x, y, alto, o = {}) { const f = armaFigura(id, o), d = f.d, e = alto * d.alto, v = d.ancla && d.ancla[nombre] ? d.ancla[nombre](f.J, f.p) : f.J[nombre], q = gira(v, (o.giro || 0) * PI / 180); return [x + q[0] * e, y - q[1] * e] }

/* ---------- El Punto ---------- */
const NP = 760; const lienzo = (w, h) => { const m = document.createElement('canvas'); m.width = w; m.height = h; return m };
function deForma(f, W = 92, H = 92, gx = null) {                // muestrea un dibujo plano a puntos (unidad: radio 1)
  const m = lienzo(W * 2, H * 2), g = m.getContext('2d', { willReadFrequently: true }); g.scale(2, 2); g.translate(W / 2, H / 2); g.scale(20, 20); g.fillStyle = '#fff'; g.strokeStyle = '#fff'; f(g); const d = g.getImageData(0, 0, W * 2, H * 2).data, L = [];
  for (let b = 1; b < H * 2; b += 3) for (let a = 1; a < W * 2; a += 3) { const i = (b * W * 2 + a) * 4; if (d[i + 3] > 128) L.push({ x: (a / 2 - W / 2) / 20, y: (b / 2 - H / 2) / 20, l: d[i] / 255 }) } return L;
}
const FORMA = {}; function formaPunto(e, t) {
  if (e === 'persona') { if (!FORMA.p) { FORMA.p = nube('persona', 3.6, { paso: .076, t: 0 }); } return FORMA.p.map(v => ({ x: v.x, y: v.y + 1.8, l: v.l })) }
  if (!FORMA[e]) FORMA[e] = deForma(g => {
    if (e === 'moneda') { g.beginPath(); g.arc(0, 0, 1.5, 0, TAU); g.arc(0, 0, 1.28, 0, TAU, true); g.fill(); g.fillStyle = '#5a5a5a'; g.beginPath(); g.arc(0, 0, 1.2, 0, TAU); g.fill(); g.fillStyle = '#fff'; g.font = '800 1.75px "Inter Tight",Arial,sans-serif'; g.textAlign = 'center'; g.fillText('$', 0, .63) }
    else if (e === 'mensaje') { g.beginPath(); g.roundRect(-1.9, -1.15, 3.8, 2, .75); g.fill(); g.beginPath(); g.moveTo(-1.2, .6); g.lineTo(-1.5, 1.5); g.lineTo(-.3, .8); g.fill() }
    else { g.beginPath(); g.arc(0, 0, 1, 0, TAU); g.fill() }
  });
  return FORMA[e].map(v => {
    if (e === 'moneda') { const k = K((t || 0) * 2.2); return { x: v.x * (abs(k) < .12 ? .12 : k), y: v.y, l: v.l * (.8 + .2 * k) } }
    if (e === 'mensaje') { for (let i = 0; i < 3; i++) if (hyp(v.x - (i - 1) * .85, v.y + .15 + .12 * S((t || 0) * 7 - i)) < .26) return { ...v, l: .04 }; return { ...v, l: .76 } }
    return { ...v, l: lim(.86 - .28 * (v.x * .6 + v.y * .7)) };
  });
}
function remuestrea(L, n = NP) {                                 // misma cantidad de puntos y orden por franjas: los cambios viajan parejo
  const s = [...L].sort((a, b) => a.y - b.y), f = 18, r = []; for (let i = 0; i < f; i++) r.push(...s.slice(Math.floor(i * s.length / f), Math.floor((i + 1) * s.length / f)).sort((a, b) => a.x - b.x)); return Array.from({ length: n }, (_, i) => r[Math.floor(i * r.length / n)]);
}
function morfea(A, B, k, t = 0) { const a = remuestrea(A), b = remuestrea(B); return a.map((v, i) => { const w = b[i], q = suave(lim(k * 1.35 - .35 * azar(i))), g = S(q * PI) * .22 * hyp(w.x - v.x, w.y - v.y); return { x: lerp(v.x, w.x, q) + K(azar(i + .5) * TAU) * g, y: lerp(v.y, w.y, q) + S(azar(i + .5) * TAU) * g, l: lerp(v.l, w.l, q), c: q < .5 ? v.c : w.c, h: azar(i) } }) }
function halo(c, x, y, r, col, al) { const g = c.createRadialGradient(x, y, 0, x, y, r), h = hex(col).join(); g.addColorStop(0, `rgba(${h},${al})`); g.addColorStop(.4, `rgba(${h},${al * .3})`); g.addColorStop(1, `rgba(${h},0)`); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2) }
function punto(c, x, y, r, o = {}) {
  const t = o.t || 0, col = o.col || COL.O, de = o.de || o.estado || 'reposo', al = o.al == null ? 1 : o.al; c.save(); c.globalAlpha = al; let sx = 1, sy = 1, dy = 0;
  if (!o.claro) halo(c, x, y, r * (3.4 + .3 * S(t * 2.4)), col, .5);
  if (de === 'salto') {
    const f = (t % 1), v = K(f * PI), yy = S(f * PI), im = max(0, 1 - min(f, 1 - f) * 9); dy = -yy * r * 3.2; sy = 1 + .38 * abs(v) * (1 - im) - .42 * im; sx = 1 / sy; c.fillStyle = col; c.globalAlpha = al * (.35 - .22 * yy); c.beginPath(); c.ellipse(x, y + r * 1.15, r * (1.25 - .6 * yy), r * .16, 0, 0, TAU); c.fill();
    for (let i = 1; i < 9; i++) { const g = f - i * .035; if (g < 0) break; c.globalAlpha = al * .32 * (1 - i / 9); c.beginPath(); c.arc(x - i * r * .22 * (o.vx == null ? 1 : o.vx), y - S(g * PI) * r * 3.2, r * (1 - i * .09), 0, TAU); c.fill() } c.globalAlpha = al;
  }
  if (!o.a && (de === 'reposo' || de === 'salto')) { const q = r * (de === 'reposo' ? 1 + .04 * S(t * 2.4) : 1), g = c.createRadialGradient(-q * .35, -q * .4, 0, 0, 0, q); g.addColorStop(0, '#FFD9BD'); g.addColorStop(.38, col === COL.O ? '#FF8A50' : col); g.addColorStop(1, col); c.translate(x, y + dy); c.scale(sx, sy); c.fillStyle = g; if (!o.claro) { c.shadowColor = col; c.shadowBlur = r * .7 } c.beginPath(); c.arc(0, 0, q, 0, TAU); c.fill(); c.restore(); return }
  const A = formaPunto(de, t), N = o.a ? morfea(A, formaPunto(o.a, t), o.k || 0) : A, E = N.map(v => ({ ...v, x: v.x * r, y: v.y * r, h: 0 })); E.paso = r * .082; E.alto = r * 2; c.restore(); pinta(c, E, x, y, { col, claro: o.claro, al, t });
}
/* A y B: nubes de PDL.nube ya desplazadas; une cualquier cosa con cualquier cosa */
function morf(c, A, B, k, o = {}) { const N = morfea(A, B, k); N.paso = lerp(A.paso, B.paso, k); N.alto = B.alto || 1; pinta(c, N, o.x || 0, o.y || 0, o) }

/* ---------- la foto ---------- */
// [id, x, suelo, alto, giro]  tres escalones (5 + 4 + 4): las 13 cabezas quedan libres; el hueco va adelante, al centro
const FILAS = [['g2', 164, 1052, 388, 6], ['g0', 326, 1052, 388, 4], ['g4', 497, 1052, 388, 0], ['g1', 668, 1052, 392, -4], ['g7', 832, 1052, 388, -6],
  ['g3', 240, 1238, 405, 6], ['g9', 396, 1238, 400, 4], ['g5', 604, 1238, 405, -4], ['g11', 752, 1238, 388, -6],
  ['g6', 330, 1432, 425, 4], ['g8', 176, 1432, 420, 6], ['g10', 672, 1432, 468, -4], ['g12', 818, 1432, 478, -4]], HUECO = [497, 1436, 418];
function tarima(c) {                                             // escalones donde se paran las tres filas
  c.drawImage(trama('tarima', g => { for (const [y, b, x] of [[1052, 1238, 74], [1238, 1432, 58]]) { g.fillStyle = lin(g, 0, y, 0, b, '#5a2e1b', '#2a1710'); g.fillRect(x, y, 994 - x * 2, b - y); g.fillStyle = '#d07a45'; g.fillRect(x, y, 994 - x * 2, 9) } }, 8), 0, 0);
}
function grupo(c, o = {}) {
  const t = o.t || 0, tapa = o.tapa || '#15100d'; if (o.tarima !== false) tarima(c);
  FILAS.forEach(([id, x, y, h, g], i) => { const f = i < 5 ? .8 : i < 9 ? .92 : 1; dibuja(c, id, x, y, h, { t: t + i * .37, giro: g, pose: o.brindis && R[id].generico ? 'brindis' : undefined, tapa, al: f, hilos: id === 'g9', paso: 3.9, arma: o.arma == null ? undefined : lim(o.arma * 2 - i * .07), origen: o.origen }) });
  if (o.hueco !== false) { if (o.al !== 0) halo(c, HUECO[0], HUECO[1] - 210, 250, COL.O, .3); dibuja(c, 'ausente', HUECO[0], HUECO[1], HUECO[2], { t, pose: o.pose || 'hueco', modo: 'contorno', lleno: o.lleno || 0, tapa, paso: 4.4 }) }
}

/* ---------- fondos (1080x1920) ---------- */
const CACHE = {}; function trama(k, f, paso, w = 1080, h = 1920) {   // convierte un dibujo en puntos y lo guarda
  if (CACHE[k]) return CACHE[k]; const m = lienzo(w, h), g = m.getContext('2d', { willReadFrequently: true }); f(g); const d = g.getImageData(0, 0, w, h).data, s = lienzo(w, h), q = s.getContext('2d');
  for (let b = paso >> 1; b < h; b += paso) for (let a = paso >> 1; a < w; a += paso) { const i = (b * w + a) * 4, al = d[i + 3] / 255; if (al < .04) continue; const l = max(d[i], d[i + 1], d[i + 2]) / 255; q.globalAlpha = al; q.fillStyle = `rgb(${d[i]},${d[i + 1]},${d[i + 2]})`; q.beginPath(); q.arc(a, b, paso * (.2 + .27 * l), 0, TAU); q.fill() } return CACHE[k] = s;
}
const noche = (c, x, y, col, al) => { c.fillStyle = COL.N; c.fillRect(0, 0, 1080, 1920); if (al) halo(c, x, y, 1000, col, al) };
function acabado(c, al = .6) { const g = c.createRadialGradient(540, 900, 520, 540, 960, 1250); g.addColorStop(0, 'rgba(8,6,5,0)'); g.addColorStop(1, `rgba(8,6,5,${al})`); c.fillStyle = g; c.fillRect(0, 0, 1080, 1920) }
const lin = (g, x0, y0, x1, y1, ...s) => { const q = g.createLinearGradient(x0, y0, x1, y1); s.forEach((v, i) => q.addColorStop(i / (s.length - 1), v)); return q };
const fondos = {
  bar(c, o = {}) {
    const t = o.t || 0; noche(c, 497, 880, '#FF8A3C', .36);
    c.drawImage(trama('bar', g => {
      g.fillStyle = lin(g, 0, 620, 0, 1150, '#5a3022', '#3a2017'); g.fillRect(0, 610, 1080, 824);                                     // pared
      for (const y of [772, 930]) { g.fillStyle = '#7a3d22'; g.fillRect(0, y, 1080, 11) }
      for (let f = 0; f < 2; f++) for (let i = 0; i < 27; i++) {                                                                      // botellas
        const r = azar(i + f * 50), x = 18 + i * 40, b = [772, 930][f], h = 66 + r * 52, w = 20 + azar(i * 3 + f) * 9, q = ['#a8481f', '#b27a22', '#7c2f45', '#54409a', '#8d5a3a'][Math.floor(azar(i * 7 + f) * 5)]; g.fillStyle = lin(g, x - w / 2, 0, x + w / 2, 0, q, '#2a1712');
        g.beginPath(); g.roundRect(x - w / 2, b - h * .62, w, h * .62, 5); g.fill(); g.fillRect(x - w * .17, b - h, w * .34, h * .45);
      }
      g.fillStyle = lin(g, 0, 1420, 0, 1920, '#6b3820', '#1c120d'); g.fillRect(0, 1432, 1080, 488); g.fillStyle = '#a85630'; for (let i = -7; i <= 7; i++) { g.beginPath(); g.moveTo(540 + i * 110, 1432); g.lineTo(540 + i * 108 + i * 150, 1920); g.lineTo(546 + i * 108 + i * 150, 1920); g.lineTo(543 + i * 110, 1432); g.fill() }
    }, 8), 0, 0);
    c.save(); c.globalCompositeOperation = 'lighter';
    for (const [x, f] of [[240, 0], [497, 1.7], [754, 3.1]]) {                                                                         // lamparas
      const w = S(t * .9 + f) * 5, y = 612; c.strokeStyle = lin(c, 0, 520, 0, 570, 'rgba(90,58,44,0)', '#5a3a2c'); c.lineWidth = 3; c.beginPath(); c.moveTo(x, 520); c.lineTo(x + w, y - 40); c.stroke(); const g = lin(c, 0, y, 0, 1250, 'rgba(255,175,90,.34)', 'rgba(255,120,50,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x + w - 44, y); c.lineTo(x + w + 44, y); c.lineTo(x + 210, 1250); c.lineTo(x - 210, 1250); c.fill();
      c.fillStyle = '#B5532A'; c.beginPath(); c.moveTo(x + w - 14, y - 44); c.lineTo(x + w + 14, y - 44); c.lineTo(x + w + 52, y); c.lineTo(x + w - 52, y); c.fill(); halo(c, x + w, y + 6, 105, COL.A, .75); c.fillStyle = '#FFE9C4'; c.beginPath(); c.ellipse(x + w, y + 2, 32, 8, 0, 0, TAU); c.fill();
    } c.restore(); acabado(c);
  },
  oficina(c, o = {}) {
    const t = o.t || 0; noche(c, 600, 900, '#FF8A4A', .22);
    c.drawImage(trama('ofi', g => {
      g.fillStyle = lin(g, 0, 560, 0, 1270, '#2b1a15', '#3a2118'); g.fillRect(0, 560, 1080, 720);
      g.fillStyle = lin(g, 0, 610, 0, 1000, '#2c2350', '#83406a', '#d0683a'); g.fillRect(100, 610, 380, 360);                          // ventana con ciudad
      g.fillStyle = '#1b1220'; [[100, 120, 70], [170, 210, 60], [230, 150, 80], [310, 250, 55], [365, 170, 60], [425, 110, 55]].forEach(([x, h, w], k) => { g.fillStyle = '#1b1220'; g.fillRect(x, 970 - h, w, h); g.fillStyle = '#ffc247'; for (let a = 0; a < 3; a++) for (let b = 0; b < h / 30 - 1; b++) if (azar(k * 31 + a * 7 + b) > .5) g.fillRect(x + 9 + a * 18, 970 - h + 12 + b * 30, 9, 13) });
      g.fillStyle = '#8c5234'; g.fillRect(88, 600, 404, 13); g.fillRect(88, 968, 404, 15); g.fillRect(88, 600, 13, 380); g.fillRect(479, 600, 13, 380); g.fillRect(284, 600, 10, 380);
      g.fillStyle = '#6e4430'; g.fillRect(600, 690, 300, 10); g.fillRect(600, 850, 300, 10);                                          // repisa con carpetas
      for (let i = 0; i < 13; i++) { g.fillStyle = ['#a8481f', '#c99a3c', '#8d3550', '#5d49a8', '#b9a894'][i % 5]; const h = 74 + azar(i) * 42; g.fillRect(612 + i * 21, 690 - h, 16, h); if (i < 7) g.fillRect(740 + i * 21, 850 - h * .9, 16, h * .9) }
      g.fillStyle = '#d8b48f'; g.fillRect(625, 800, 74, 50); g.fillStyle = '#2b1a15'; g.fillRect(634, 808, 56, 32);
      g.fillStyle = lin(g, 0, 1400, 0, 1920, '#4c2a1c', '#140d0a'); g.fillRect(0, 1400, 1080, 520);
    }, 8), 0, 0);
    if (o.mesa !== false) this.mesa(c, o); acabado(c, .55);
  },
  mesa(c, o = {}) {                                                                                                                    // computadora de tubo: pintar despues de quien teclea si va detras
    const t = o.t || 0; c.save(); c.fillStyle = '#140d0b'; c.fillRect(470, 1166, 437, 236); c.beginPath(); [[556, 901], [801, 901], [900, 948], [900, 1083], [801, 1132], [785, 1164], [585, 1164], [556, 1132]].forEach(v => c.lineTo(...v)); c.fill();
    c.drawImage(trama('mesa', g => {
      g.fillStyle = lin(g, 0, 1164, 0, 1195, '#f0a06a', '#8c4a2c'); g.fillRect(470, 1164, 437, 26); g.fillStyle = lin(g, 470, 0, 900, 0, '#8c4a2c', '#3d2217'); g.fillRect(486, 1190, 24, 212); g.fillRect(868, 1190, 24, 212); g.fillStyle = '#5a2f1e'; g.fillRect(690, 1190, 180, 150); g.fillStyle = '#c87f4f'; g.fillRect(750, 1215, 56, 9); g.fillRect(750, 1285, 56, 9);
      g.fillStyle = lin(g, 560, 900, 900, 1100, '#f4eadb', '#9b8a78', '#5b4b40'); g.beginPath(); g.moveTo(560, 905); g.lineTo(800, 905); g.lineTo(896, 950); g.lineTo(896, 1080); g.lineTo(800, 1128); g.lineTo(560, 1128); g.fill(); g.fillStyle = '#cdbba6'; g.fillRect(620, 1128, 130, 18); g.fillRect(585, 1144, 200, 20);      // carcasa honda del tubo
      g.fillStyle = '#efe0cc'; g.beginPath(); g.roundRect(484, 1146, 92, 18, 5); g.fill(); g.fillStyle = '#FF3F6E'; g.fillRect(826, 1116, 42, 48); g.fillRect(866, 1126, 12, 26);
    }, 6), 0, 0);
    c.fillStyle = '#2a1009'; c.beginPath(); c.roundRect(580, 928, 200, 176, 26); c.fill(); c.globalCompositeOperation = 'lighter'; halo(c, 680, 1016, 290, COL.O, .5); c.globalCompositeOperation = 'source-over'; c.save(); c.beginPath(); c.roundRect(580, 928, 200, 176, 26); c.clip();
    c.fillStyle = COL.O; c.shadowColor = COL.O; c.shadowBlur = 12; for (let i = 0; i < 6; i++) { const w = 50 + azar(i + Math.floor(t * 1.2)) * 105; c.globalAlpha = .9; c.beginPath(); c.roundRect(600, 950 + i * 24, i === 5 ? w * .4 + 20 * (Math.floor(t * 3) % 2) : w, 9, 4); c.fill() } c.shadowBlur = 0; c.globalAlpha = .18; c.fillStyle = '#000'; for (let y = 928; y < 1104; y += 6) c.fillRect(580, y, 200, 2); c.restore(); c.restore();
  },
  mapa(c, o = {}) {
    const t = o.t || 0, cx = o.cx || 497, cy = o.cy || 930; noche(c, cx, cy, '#FF7A35', .46); const libre = (x, y) => !(o.huecos || []).some(h => x > h[0] && x < h[2] && y > h[1] && y < h[3]); c.save();
    for (let i = 0; i < 190; i++) { c.globalAlpha = .12 + .4 * azar(i + .2) * (.6 + .4 * S(t * 2 + i)); c.fillStyle = i % 7 ? COL.C : COL.A; c.beginPath(); c.arc(azar(i) * 1080, azar(i + .5) * 1920, .8 + azar(i + .7) * 1.9, 0, TAU); c.fill() }
    [150, 270, 395, 530, 690].forEach((r, k) => { const n = Math.round(r * TAU / 15); for (let i = 0; i < n; i++) { const a = i / n * TAU + t * .05 * (k % 2 ? -1 : 1), f = .5 + .5 * K(a * 2 + k * 1.3 - t * .4); if (!libre(cx + K(a) * r, cy + S(a) * r * 1.06)) continue; c.globalAlpha = .24 + .5 * f; c.fillStyle = k === 2 ? COL.O : '#C8623A'; c.beginPath(); c.arc(cx + K(a) * r, cy + S(a) * r * 1.06, 1.5 + 1.5 * f, 0, TAU); c.fill() } });
    for (let i = 0; i < 9; i++) { const r = [150, 270, 395, 530, 690][i % 5], a = azar(i + 3) * TAU + t * (.35 - r * .0003); for (let j = 0; j < 16; j++) { const b = a - j * 9 / r; if (!libre(cx + K(b) * r, cy + S(b) * r * 1.06)) continue; c.globalAlpha = .6 * (1 - j / 16); c.fillStyle = [COL.O, COL.R, COL.A, COL.V, COL.C][i % 5]; c.beginPath(); c.arc(cx + K(b) * r, cy + S(b) * r * 1.06, 5.5 * (1 - j / 18), 0, TAU); c.fill() } } c.restore(); acabado(c, .7);
  },
  claro(c, o = {}) {
    const t = o.t || 0; c.fillStyle = lin(c, 0, 0, 500, 1920, '#FFF9EF', '#FFE9D6', '#FFCDAE'); c.fillRect(0, 0, 1080, 1920); halo(c, 200 + S(t * .4) * 60, 420, 620, '#FFFFFF', .75); halo(c, 980, 1560, 760, COL.O, .28);
    c.save(); c.fillStyle = COL.O; for (let y = 1200; y < 1920; y += 20) for (let x = (y / 20 % 2) * 10; x < 1080; x += 20) { const h = 1440 + 60 * S(x * .006 + t * .5) + 34 * S(x * .013 - t * .7); if (y < h) continue; const f = lim((y - h) / 330); c.globalAlpha = .1 + .26 * f; c.beginPath(); c.arc(x, y, 2 + 5.5 * f, 0, TAU); c.fill() } c.restore();
  },
};
fondos.capsula = (c, x, y, w, h) => { c.save(); for (const [d, a] of [[40, .35], [20, .65], [0, 1]]) { c.globalAlpha = a; c.fillStyle = '#fff'; c.shadowColor = 'rgba(176,80,32,.32)'; c.shadowBlur = 60; c.shadowOffsetY = 26; c.beginPath(); c.roundRect(x - w / 2 + d, y - h / 2 + d * 1.1, w - d * 2, h, h / 2); c.fill() } c.restore() };
function cometa(c, x0, y0, cx, cy, x1, y1, col, k = 1, w = 9) { c.save(); c.fillStyle = col; c.shadowColor = col; for (let i = 0; i < 90; i++) { const f = i / 89, s = f * k, u = 1 - s; c.globalAlpha = f * f; c.shadowBlur = 24 * f; c.beginPath(); c.arc(u * u * x0 + 2 * u * s * cx + s * s * x1, u * u * y0 + 2 * u * s * cy + s * s * y1, .8 + w * f, 0, TAU); c.fill() } const u = 1 - k; c.globalAlpha = 1; c.fillStyle = '#fff'; c.beginPath(); c.arc(u * u * x0 + 2 * u * k * cx + k * k * x1, u * u * y0 + 2 * u * k * cy + k * k * y1, w * .6, 0, TAU); c.fill(); c.restore() }
function marco(c, x0, y0, x1, y1, k = 1, col = COL.C) { c.save(); c.strokeStyle = col; c.lineWidth = 8; c.lineCap = 'round'; const L = 62 * k; for (const [x, y, a, b] of [[x0, y0, 1, 1], [x1, y0, -1, 1], [x0, y1, 1, -1], [x1, y1, -1, -1]]) { c.beginPath(); c.moveTo(x + L * a, y); c.lineTo(x, y); c.lineTo(x, y + L * b); c.stroke() } c.restore() }

G.PDL = { COL, GESTOS, HUECO, FILAS, COMP, dibuja, nube, pinta, morf, punto, grupo, ancla, fondos, cometa, marco, halo, trama, azar, suave, lim, lerp, pose: (id, n, t) => armaFigura(id, { pose: n, t }).p };
})(typeof window !== 'undefined' ? window : globalThis);
