// Muñecos de bloques propios para el motor 2.5D. persona(E, dis, o): o = { p, giro, cab:[x,y,z], tronco:[x,z], est, manoI, manoD, pasos, cara, pelo (balanceo) }
const { mix, cl, PI, M, T, E: ESC, RX, RY, RZ, ap, su, re, es, dot, len, nor, cru, lerpc } = require('./motor.cjs');
const NE = '#1B1420', BL = '#FFFFFF';
// ---- cara: ojo abierto 0-1.4, mira [-1,1], ceja [alto, ángulo], boca nombre, abre 0-1 (voz)
const BOCAS = {
  sonrisa: (u) => u.linea([[.36, .80], [.43, .845], [.5, .86], [.57, .845], [.64, .80]], .022, '#5A2A22'),
  plana: (u) => u.linea([[.40, .83], [.60, .83]], .024, '#5A2A22'),
  triste: (u) => u.linea([[.37, .87], [.43, .825], [.5, .81], [.57, .825], [.63, .87]], .024, '#5A2A22'),
  lado: (u) => u.linea([[.40, .85], [.52, .85], [.64, .79]], .024, '#5A2A22'),
  temblor: (u, a, t) => u.linea([0, 1, 2, 3, 4, 5, 6].map((i) => [.36 + i * .047, .84 + (i % 2 ? .018 : -.018) * Math.sin(t * 40 + 1)]), .022, '#5A2A22'),
  dientes: (u) => { u.rect(.32, .77, .36, .13, '#5A2A22'); u.rect(.335, .782, .33, .106, BL); for (let i = 1; i < 6; i++) u.linea([[.335 + i * .055, .782], [.335 + i * .055, .888]], .006, '#C9B8B4'); u.linea([[.335, .835], [.665, .835]], .006, '#C9B8B4'); },
};
const abierta = (u, w, h, feliz, cy = .83) => {   // boca abierta con dientes y lengua; feliz 1 = risa (recta arriba), -1 = lamento (recta abajo), 0 = redonda
  const n = 14, L = []; for (let i = 0; i <= n; i++) { const a = PI * i / n, x = .5 - Math.cos(a) * w / 2; L.push([x, cy + (feliz > 0 ? -h * .42 + Math.sin(a) * h * .95 : feliz < 0 ? h * .42 - Math.sin(a) * h * .95 : -Math.sin(a) * h / 2)]); }
  if (feliz === 0) for (let i = 0; i <= n; i++) { const a = PI * i / n; L.push([.5 + Math.cos(a) * w / 2, cy + Math.sin(a) * h / 2]); }
  u.poli(L, '#5C1420'); u.recorta(L, () => { u.rect(.5 - w * .3, cy + h * .16, w * .6, h * .5, '#E8596B'); if (feliz >= 0 && w > .16) u.rect(.5 - w / 2, cy - h * .5, w, h * (feliz ? .3 : .2), BL); if (feliz < 0) u.rect(.5 - w * .4, cy + h * .22, w * .8, h * .25, BL); }); u.linea([...L, L[0]], .016, '#3C0D16');
};
function cara(u, d, c, t) {
  const o = { ojo: 1, ojoD: null, mira: [0, 0], ceja: [0, 0], boca: 'sonrisa', abre: null, rubor: 0, pupila: 1, ...c }, k = o.ojo;
  if (o.rubor) for (const s of [.1, .74]) u.rect(s, .68, .16, .09, '#FF7F7F', .45 * o.rubor);
  if (o.tizne) { for (const [a, b, w, h] of [[.05, .2, .25, .12], [.6, .3, .3, .1], [.1, .72, .2, .14], [.68, .66, .22, .2], [.35, .1, .3, .1]]) u.rect(a, b, w, h, '#2B2730', .72 * o.tizne); }
  for (const s of [0, 1]) {
    const ab = s && o.ojoD != null ? o.ojoD : k, cx = s ? .735 : .265, w = .27 * mix(1, 1.12, cl((ab - 1) / .4)), h = .235 * Math.max(0, ab), cy = .545;
    if (o.feliz) { u.linea([[cx - .11, cy + .04], [cx - .06, cy - .035], [cx, cy - .055], [cx + .06, cy - .035], [cx + .11, cy + .04]], .032, NE); }
    else if (ab < .12) u.linea([[cx - .12, cy + .02], [cx, cy + .045], [cx + .12, cy + .02]], .03, NE);
    else {
      u.rect(cx - w / 2 - .014, cy - h / 2 - .02, w + .028, h + .032, NE); u.rect(cx - w / 2, cy - h / 2, w, h, BL);
      const pw = .125 * o.pupila, ph = Math.min(h, .185 * o.pupila), mx = o.mira[0] * (w - pw) / 2, my = -o.mira[1] * Math.max(0, h - ph) / 2, px = cx + mx, py = cy + my;
      u.rect(px - pw / 2, py - ph / 2, pw, ph, d.iris || '#4A2C1A'); u.rect(px - pw * .28, py - ph * .3, pw * .56, ph * .66, '#120B10'); u.rect(px - pw * .42, py - ph * .42, pw * .34, ph * .3, BL); u.rect(px + pw * .12, py + ph * .16, pw * .2, ph * .16, BL, .8);
      if (o.parpado) u.rect(cx - w / 2 - .014, cy - h / 2 - .02, w + .028, h * o.parpado, d.piel); if (o.parpado) u.linea([[cx - w / 2 - .014, cy - h / 2 - .02 + h * o.parpado], [cx + w / 2 + .014, cy - h / 2 - .02 + h * o.parpado]], .018, NE);
      if (d.pestana) for (const q of [0, 1]) u.linea([[cx + (s ? 1 : -1) * (w / 2 + .01), cy - h / 2 + q * .05], [cx + (s ? 1 : -1) * (w / 2 + .055), cy - h / 2 - .035 + q * .05]], .017, NE);
    }
    const by = cy - .185 - o.ceja[0] * .09 - Math.max(0, ab - 1) * .1, ang = (s ? 1 : -1) * o.ceja[1]; u.rect(cx - .125, by - .024, .25, .052, d.ceja || d.pelo, 1, ang);
  }
  if (o.lagrima) for (const cx of [.265, .735]) { const y = (t * 1.6 + (cx > .5 ? .4 : 0)) % 1; u.rect(cx - .035, .66 + y * .2, .07, .09, '#7FD8FF', (1 - y) * o.lagrima); }
  const a = o.abre; if (a != null && a > .06) { const fe = o.animo ?? 1; a > .62 ? abierta(u, .36, .13 + a * .13, fe) : abierta(u, .2 + a * .12, .07 + a * .16, a > .3 ? fe : 0); }
  else if (o.boca === 'risa') abierta(u, .42, .25, 1, .815); else if (o.boca === 'grito') abierta(u, .34, .3, 0, .82); else if (o.boca === 'o') abierta(u, .17, .15, 0, .83); else if (o.boca === 'lamento') abierta(u, .32, .2, -1, .84); else BOCAS[o.boca](u, a, t);
}
function hueso(E, A, B, g, col, o = {}) { const y = nor(re(A, B)); let z = o.frente || [0, 0, 1]; z = nor(re(z, es(y, dot(z, y)))); if (!isFinite(z[0]) || len(z) < .5) z = [1, 0, 0]; const x = cru(y, z), c = es(su(A, B), .5); E.caja([x[0], y[0], z[0], c[0], x[1], y[1], z[1], c[1], x[2], y[2], z[2], c[2]], [g, len(re(A, B)) + (o.mas || 0), g], col, o); }
function codo(S, Q, l1, l2, polo) { const e = re(Q, S), d = cl(len(e), .05, (l1 + l2) * .998), u = nor(e), x = (l1 * l1 - l2 * l2 + d * d) / (2 * d), h = Math.sqrt(Math.max(0, l1 * l1 - x * x)); let p = re(polo, es(u, dot(polo, u))); p = nor(p); return [su(su(S, es(u, x)), es(p, h)), su(S, es(u, d))]; }
function persona(E, d, o, t = 0) {
  const O = { p: [0, 0, 0], giro: 0, cab: [0, 0, 0], tronco: [0, 0], est: 1, pasos: null, cara: {}, pelo: 0, esc: d.esc || 1, ...o }, q = 1 / Math.sqrt(O.est), sg = O.sesgo || 0;
  const R = M(T(...O.p), RY(O.giro), RZ(O.rueda || 0), ESC(O.esc * q, O.esc * O.est, O.esc * q)), TR = M(R, T(0, .46, 0), RX(O.tronco[0]), RZ(O.tronco[1])), CB = M(TR, T(0, .60, 0), RX(O.cab[0]), RY(O.cab[1]), RZ(O.cab[2])), k = O.esc;
  // piernas
  for (const s of [-1, 1]) { const f = O.pasos == null ? 0 : Math.sin(O.pasos + (s > 0 ? PI : 0)), P = M(R, T(s * .145, .46, 0), RX(-f * .75)); E.caja(M(P, T(0, -.17, 0)), es([.27, .36, .27], k), d.pantalon, { sesgo: sg - .05 }); E.caja(M(P, T(0, -.40, .03)), es([.285, .13, .34], k), d.zapato, { sesgo: sg - .04 }); }
  // cuerpo
  E.caja(M(TR, T(0, .29, 0)), es([.57, .62, .32], k * 1), d.ropa, { sesgo: sg, pinta: { f: (u) => d.pecho && d.pecho(u) } });
  // brazos: mano en coordenadas del cuerpo sin girar (relativas al muñeco)
  for (const s of [-1, 1]) {
    const S = ap(TR, [s * .385, .50, 0]), z = s < 0 ? O.manoI : O.manoD, loc = z || [s * (.46 + .03 * Math.sin(t * 3 + s)), .42, .1], Q = ap(R, loc), [C, Z] = codo(S, Q, .3 * k, .36 * k, ap([R[0], R[1], R[2], 0, R[4], R[5], R[6], 0, R[8], R[9], R[10], 0], [s * .8, -.5, -.5])), fr = [R[2], R[6], R[10]];
    const ad = (O.sesgoMano ?? 0) + sg; hueso(E, S, C, .23 * k, d.manga || d.ropa, { mas: .1 * k, sesgo: sg + .02, frente: fr }); hueso(E, C, Z, .205 * k, d.antebrazo || d.piel, { mas: .13 * k, sesgo: ad + .06, frente: fr });
  }
  // cabeza
  const c = M(CB, T(0, .335, 0)), tc = O.cara.temblor ? .012 * Math.sin(t * 90) : 0, cc = M(c, T(tc, 0, 0));
  E.caja(cc, es([.70, .67, .62], k), { o: d.piel, b: d.pelo, u: d.pelo }, { sesgo: sg + .12, pinta: { f: (u) => cara(u, d, O.cara, t), l: (u) => { u.rect(0, 0, .62, 1, d.pelo); u.rect(.62, 0, .38, .34, d.pelo); }, r: (u) => { u.rect(.38, 0, .62, 1, d.pelo); u.rect(0, 0, .38, .34, d.pelo); } } });
  d.cabeza && d.cabeza(E, cc, O, t, k, sg);
  return { cab: ap(cc, [0, 0, 0]), alto: ap(cc, [0, .36, 0]), R };
}
// ---- reparto propio ----
const franja = (E, c, k, sg, y, h, col, g = .05, o = {}) => E.caja(M(c, T(0, y, 0)), es([.70 + g, h, .62 + g], k), col, { sesgo: sg + .3, sin: 'd', ...o });
const beto = { piel: '#F2B98D', ropa: '#2FA8C9', manga: '#2FA8C9', pantalon: '#3B4A78', zapato: '#F4F1EA', pelo: '#4A2B1C', iris: '#2E7D4F',
  pecho: (u) => { u.poli([[.5, .28], [.56, .44], [.72, .45], [.6, .56], [.64, .72], [.5, .63], [.36, .72], [.4, .56], [.28, .45], [.44, .44]], '#FFD34E'); },
  cabeza: (E, c, O, t, k, sg) => { franja(E, c, k, sg, .30, .19, '#F07B2C', .07); franja(E, c, k, sg + .02, .205, .10, '#FFF1D6', .075); E.caja(M(c, T(O.pelo * .05, .45 + Math.abs(O.pelo) * .02, 0), RZ(-O.pelo * .5)), es([.17, .17, .17], k), '#FFF1D6', { sesgo: sg + .45 }); for (const [x, w] of [[-.24, .14], [.24, .15]]) E.caja(M(c, T(x, .14, .318)), es([w, .06, .03], k), '#4A2B1C', { sesgo: sg + .5, canto: .008, sin: 'd' }); } };
const nico = { piel: '#E3A074', ropa: '#D93A35', manga: '#D93A35', antebrazo: '#D93A35', pantalon: '#2C2C38', zapato: '#F4F1EA', pelo: '#E9B23C', ceja: '#9A6A17', iris: '#7A3E12', esc: 1.12,
  pecho: (u) => { u.rect(.44, 0, .12, 1, '#F4F1EA'); u.rect(.2, .62, .6, .28, '#B82C2A', .8); },
  cabeza: (E, c, O, t, k, sg) => { franja(E, c, k, sg, .27, .20, '#E9B23C', .05); const L = [[-.27, .43, .16, .2, .25], [-.1, .47, .18, .26, .1], [.1, .47, .18, .26, -.1], [.27, .43, .16, .2, -.25]]; L.forEach(([x, y, w, h, a], i) => E.caja(M(c, T(x, y - .06, .1), RZ(a + O.pelo * .35), T(0, .06, 0)), es([w, h, .4], k), i % 2 ? '#F2C254' : '#E0A430', { sesgo: sg + .4 })); for (const [x, w, h] of [[-.24, .2, .14], [-.02, .18, .10], [.22, .22, .15]]) E.caja(M(c, T(x, .20 - h / 2 + .03, .325)), es([w, h, .05], k), '#E9B23C', { sesgo: sg + .5, canto: .008, sin: 'd' }); } };
const vale = { piel: '#C98658', ropa: '#8B4BD8', manga: '#8B4BD8', pantalon: '#F3C6DE', zapato: '#FF5FA2', pelo: '#2A1D33', iris: '#6A3FB0', pestana: 1, esc: 1.04,
  pecho: (u) => { for (const y of [.25, .5, .75]) u.rect(0, y, 1, .09, '#FFC23E', .95); },
  cabeza: (E, c, O, t, k, sg) => { franja(E, c, k, sg, .27, .19, '#2A1D33', .05); for (const s of [-1, 1]) { E.caja(M(c, T(s * .39, .26, -.05)), es([.11, .13, .13], k), '#FFC23E', { sesgo: sg + .42 }); let m = M(c, T(s * .47, .24, -.05), RZ(s * (.45 + Math.abs(O.pelo) * .5) + O.pelo * .5)); for (let i = 0; i < 3; i++) { E.caja(M(m, T(0, -.10, 0)), es([.19 - i * .03, .2, .2 - i * .03], k), i % 2 ? '#3E2C4C' : '#2A1D33', { sesgo: sg - .05 - i * .02 }); m = M(m, T(0, -.18, 0), RZ(-s * .22 + O.pelo * .35)); } } for (const [x, w, h] of [[-.2, .3, .12], [.16, .38, .09]]) E.caja(M(c, T(x, .20 - h / 2 + .02, .325)), es([w, h, .05], k), '#2A1D33', { sesgo: sg + .5, canto: .008, sin: 'd' }); } };
module.exports = { persona, hueso, beto, nico, vale };
