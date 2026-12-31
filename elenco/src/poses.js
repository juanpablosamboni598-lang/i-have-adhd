// Movimiento del elenco: cinemática inversa, ciclos de caminar y correr, vida (respirar, parpadear, mirar) y labios.
// Regla: todo se escribe como si el personaje mirara a la DERECHA (giro >= 0). Con giro negativo la función lo refleja.
import { lerp, lim, rad, mezcla } from './geo.js';
import { lugar, ladoIzq } from './cuerpo.jsx';
import { EXPRESIONES } from './cara.jsx';
import { MEDIDAS_NICO, POSES_NICO } from './nico.jsx';
import { MEDIDAS_RAMIRO, POSES_RAMIRO } from './ramiro.jsx';
import { MEDIDAS_MANOLO, EXPRESIONES_MANOLO } from './manolo.jsx';
export const MEDIDAS = { nico: MEDIDAS_NICO, ramiro: MEDIDAS_RAMIRO, manolo: MEDIDAS_MANOLO };
const g2 = (r) => (r * 180) / Math.PI;

/* ---------- Cinemática inversa ---------- */
// dos huesos: ángulos absolutos (0 = hacia abajo, + = hacia la derecha). dobla 1 = codo/rodilla hacia la derecha
const dosHuesos = (A, T, L1, L2, dobla) => {
  const dx = T[0] - A[0], dy = T[1] - A[1], d = lim(Math.hypot(dx, dy), Math.abs(L1 - L2) + 6, L1 + L2 - 0.01), a = Math.atan2(dx, dy);
  const al = Math.acos(lim((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1)), be = Math.acos(lim((L2 * L2 + d * d - L1 * L1) / (2 * L2 * d), -1, 1));
  return [g2(a + dobla * al), g2(a - dobla * be)];
};
const norma = (a) => ((((a + 180) % 360) + 360) % 360) - 180;
// refleja una pose escrita hacia la derecha para usarla con giro negativo
export const reflejar = (p) => ({ ...p, torso: -(p.torso || 0), mueve: -(p.mueve || 0), inclina: -(p.inclina || 0), hombros: -(p.hombros || 0), caderas: -(p.caderas || 0), izq: p.der, der: p.izq, piernaIzq: p.piernaDer, piernaDer: p.piernaIzq });

/* poseIK('nico', { giro, base, pieIzq: [x, alto, giroPie, dobla], pieDer, manoIzq: { en: [x, alto], dobla, mira, ... }, manoDer })
x desde el centro del personaje y alto desde el suelo, a esc 1 (mide 962 Nico, 1000 Don Ramiro, 1115 Manolo).
mira = ángulo de los dedos en pantalla (0 abajo, 90 izquierda, -90 derecha, 180 arriba). El resto (tipo, voltea, delante) pasa igual. */
export const poseIK = (quien, { giro = 0, base = {}, pieIzq, pieDer, manoIzq, manoDer }) => {
  const M = MEDIDAS[quien], g = Math.min(180, Math.abs(giro)), P = { torso: 0, sube: 0, mueve: 0, ...base }, out = { ...P }, H = M.cadera + P.sube, sI = ladoIzq(g);
  [['piernaIzq', pieIzq, 'izq', sI], ['piernaDer', pieDer, 'der', 1]].forEach(([k, q, es, s]) => {
    if (!q) return; const A = lugar(M.CA, g, es), T = [q[0] - P.mueve, H - q[1] - M.suela + M.piso], dob = q[3] ?? (g > 40 && g < 140 ? 1 : es === 'izq' ? -1 : 1);
    const [a, b] = dosHuesos(A, T, M.pierna[0] * (q[4]?.[0] ?? 1), (M.pierna[1] + M.tobillo) * (q[4]?.[1] ?? 1), dob); out[k] = { ...(q[4] ? { esc: q[4] } : {}), cadera: s * a, rodilla: s * norma(b - a), giroPie: q[2] || 0, pliega: Math.abs(norma(b - a)) > 100 };
  });
  [['izq', manoIzq, sI], ['der', manoDer, 1]].forEach(([k, q, s]) => {
    if (!q || !q.en) { if (q) out[k] = { ...P[k], ...q }; return; }
    const { en, dobla, mira, ...resto } = q, A = lugar(M.HO, g, k), c = Math.cos(rad(-P.torso)), n = Math.sin(rad(-P.torso)), X = en[0] - P.mueve, Y = H - en[1], T = [X * c - Y * n, X * n + Y * c];
    const L = M.brazo[0] + M.brazo[1], d = Math.hypot(T[0] - A[0], T[1] - A[1]), e = lim(d / L, 1, 1.16), dob = dobla ?? (g > 40 && g < 140 ? -1 : k === 'izq' ? -1 : 1);
    const E = resto.esc || [e, e], [a, b] = dosHuesos(A, T, M.brazo[0] * E[0], M.brazo[1] * E[1], dob), codo = norma(b - a);
    out[k] = { ...P[k], hombro: s * a, codo: s * codo, pliega: Math.abs(codo) > 118, ...resto, ...(e > 1 || resto.esc ? { esc: E } : {}), ...(mira === undefined ? {} : { mano: mira - P.torso + (a + codo) }) };
  });
  return giro < 0 ? reflejar(out) : out;
};
// ángulo de los dedos -> se suma `mano` al ángulo del antebrazo (-lado * (hombro + codo)); ver cuerpo.jsx

/* ---------- Ciclos ---------- 8 claves; fase 0..1 (una zancada doble). Cada clave: [x del pie, alto extra, giro del pie] en fracciones de pierna */
export const CLAVES_CAMINAR = [[0.33, 0, -20], [0.165, 0, 0], [0, 0, 0], [-0.165, 0, 7], [-0.33, 0, 34], [-0.2, 0.075, 50], [0.06, 0.06, 16], [0.28, 0.035, -14]];
export const CLAVES_CORRER = [[0.34, 0, -8], [0.02, 0, 0], [-0.3, 0, 32], [-0.6, 0.2, 74], [-0.5, 0.5, 86], [-0.04, 0.52, 46], [0.42, 0.33, 4], [0.55, 0.12, -18]];
const catmull = (p, t) => { const n = p.length, u = ((((t % 1) + 1) % 1) * n), i = Math.floor(u), f = u - i, q = (k) => p[(i + k + n) % n], [a, b, c, d] = [q(-1), q(0), q(1), q(2)]; return b.map((_, j) => 0.5 * (2 * b[j] + (c[j] - a[j]) * f + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * f * f + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * f * f * f)); };
// al girar, la suela no debe hundirse: cuánto subir el tobillo
const despega = (M, gr) => { const k = M.suela / 38, r = rad(gr); return Math.max(...[[-24, 38], [60, 36], [30, 38]].map(([x, y]) => (x * Math.sin(r) + y * Math.cos(r)) * k)) - M.suela; };
const pieEn = (M, claves, fase, apoyo) => { const u = ((fase % 1) + 1) % 1, L = M.pierna[0] + M.pierna[1] + M.tobillo; let [x, h, gr] = catmull(claves, u); if (u <= apoyo) { x = lerp(claves[0][0], claves[Math.round(apoyo * 8)][0], u / apoyo); h = 0; } return [x * L, Math.max(0, h) * L + despega(M, gr), gr]; };
const ciclo = (quien, fase, claves, apoyo, o) => {
  const M = MEDIDAS[quien], f = ((fase % 1) + 1) % 1, a = pieEn(M, claves, f, apoyo), b = pieEn(M, claves, f + 0.5, apoyo), L = M.pierna[0] + M.pierna[1] + M.tobillo;
  const p = o.pose || {}, cad = M.CA; const s = o.sube(f, L), k = Math.cos(2 * Math.PI * f), br = o.brazo;
  const base = { torso: o.torso, sube: s, izq: { hombro: -br * k + o.sesgo, codo: o.codo + o.codoVa * Math.max(0, -k), tipo: o.mano, pliega: false }, der: { hombro: br * k + o.sesgo, codo: o.codo + o.codoVa * Math.max(0, k), tipo: o.mano }, hombros: 0, ...p };
  for (const b of [base.izq, base.der]) if (b.mano === undefined && b.tipo === 'relajada') b.mano = 0.55 * Math.max(0, b.hombro + b.codo); // la muñeca cuelga
  const r = poseIK(quien, { giro: 90, base, manoIzq: o.manoIzq, manoDer: o.manoDer, pieIzq: [a[0] + cad.izq[2][0], a[1], a[2], 1], pieDer: [b[0] + cad.der[2][0], b[1], b[2], 1] });
  return o.haciaIzq ? reflejar(r) : r;
};
const CARACTER = { nico: { torso: 3, brazo: 30, codo: 14, codoVa: 18 }, ramiro: { torso: 1, brazo: 20, codo: 20, codoVa: 10 }, manolo: { torso: -1, brazo: 26, codo: 4, codoVa: 5 } };
/* camina('nico', fase, { haciaIzq, pose }) -> pose para giro 90 (o -90 con haciaIzq). Avanza x en AVANCE.camina[quien] * esc por cada fase entera: el pie apoyado no resbala. `pose` pisa lo que quieras (brazos de carga, de carrito...). */
export const camina = (quien, fase, o = {}) => ciclo(quien, fase, CLAVES_CAMINAR, 0.5, { ...CARACTER[quien], sesgo: 0, mano: 'relajada', sube: (f, L) => -L * 0.034 - L * 0.026 * Math.cos(4 * Math.PI * f), ...o });
export const corre = (quien, fase, o = {}) => ciclo(quien, fase, CLAVES_CORRER, 0.25, { torso: 13, brazo: 50, sesgo: 2, codo: 84, codoVa: 14, mano: 'punno', sube: (f, L) => -L * 0.045 - L * 0.075 * Math.cos(4 * Math.PI * (f - 0.125)), ...o });
const largoP = (q) => { const M = MEDIDAS[q]; return M.pierna[0] + M.pierna[1] + M.tobillo; };
export const AVANCE = { camina: {}, corre: {} };
for (const q of Object.keys(MEDIDAS)) { AVANCE.camina[q] = (0.66 / 0.5) * largoP(q); AVANCE.corre[q] = (0.64 / 0.25) * largoP(q); }

/* ---------- De pie sin rigidez ---------- */
// contraposto('nico', { peso: 'izq' | 'der', k }) : cadera cargada en una pierna, hombros al revés, manos distintas. Para giro entre -45 y 45.
export const contraposto = (quien, { peso = 'izq', k = 1, giro = 0 } = {}) => { const M = MEDIDAS[quien], gg = Math.abs(giro), s = peso === 'izq' ? -1 : 1, izq = lugar(M.CA, gg, 'izq')[0], der = lugar(M.CA, gg, 'der')[0], w = M.id === 'ramiro' ? 1.15 : 1, frente = gg < 25;
  const base = { mueve: 9 * s * k * w, sube: -0.5 * k, torso: -1.1 * s * k, caderas: 3.4 * s * k, hombros: -5 * s * k };
  const a = [izq - 8, s < 0 ? 0 : 3 * k, 0, frente ? -1 : 1], b = [der + 8, s > 0 ? 0 : 3 * k, 0, 1]; if (s < 0) b[0] += 15 * k; else a[0] -= 15 * k;
  a[1] = b[1] = 0; const r = poseIK(quien, { giro: gg, base, pieIzq: a, pieDer: b });
  r.izq = s < 0 ? { hombro: 11 + 3 * k, codo: -13 - 9 * k, tipo: 'relajada', mano: 3 * k } : { hombro: 8, codo: -5 - 3 * k, tipo: 'relajada', mano: -4 * k };
  r.der = s > 0 ? { hombro: 11 + 3 * k, codo: -13 - 9 * k, tipo: 'relajada', mano: -3 * k } : { hombro: 8, codo: -5 - 3 * k, tipo: 'relajada', mano: 4 * k };
  return giro < 0 ? reflejar(r) : r; };

/* ---------- Vida ---------- t en segundos. Mismo t y semilla = mismo resultado (sirve para dibujar por partes) */
const az = (i, s) => { const v = Math.sin(i * 127.1 + s * 311.7 + 74.7) * 43758.5453; return v - Math.floor(v); };
const suaviza = (u) => { const x = lim(u, 0, 1); return x * x * (3 - 2 * x); };
const ruido = (t, s) => { const i = Math.floor(t), a = az(i, s) * 2 - 1, b = az(i + 1, s) * 2 - 1; return lerp(a, b, suaviza(t - i)); };
const guino = (d) => { const f = d * 30; return f < 0 || f >= 5 ? 1 : [0.45, 0, 0.05, 0.4, 0.8][Math.floor(f)]; }; // 5 cuadros a 30 fps
export const vida = (t, semilla = 1) => {
  const s = semilla * 7.13, R = 3.5 + az(1, s) * 0.8, u = (((t / R + az(2, s)) % 1) + 1) % 1, respira = u < 0.42 ? -Math.cos((u / 0.42) * Math.PI) : Math.cos(((u - 0.42) / 0.58) * Math.PI); // toma aire más rápido de lo que suelta
  const P = 3.3; let parpadeo = 1; for (const i of [Math.floor(t / P) - 1, Math.floor(t / P)]) { const t0 = i * P + 0.2 + az(i, s + 3) * (P - 0.9); parpadeo = Math.min(parpadeo, guino(t - t0)); if (az(i, s + 5) > 0.78) parpadeo = Math.min(parpadeo, guino(t - t0 - 0.27)); }
  const Q = 1.7, j = Math.floor(t / Q), punto = (i) => (az(i, s + 9) < 0.45 ? [0, 0] : [(az(i, s + 11) - 0.5) * 0.5, (az(i, s + 13) - 0.5) * 0.24]), sal = suaviza((t - j * Q - az(j, s + 7) * 0.8) / 0.07), A = punto(j - 1), B = punto(j);
  return { respira, parpadeo, mirada: [lerp(A[0], B[0], sal), lerp(A[1], B[1], sal)], ladeo: ruido(t / 2.3, s + 17) * 1.1, cabeceo: -respira * 0.7 + ruido(t / 1.9, s + 19) * 0.9, giro: ruido(t / 2.9, s + 23) * 2.4, torso: ruido(t / 3.7, s + 29) * 0.45, brazoIzq: ruido(t / 2.7, s + 31) * 1.3 + respira * 0.6, brazoDer: ruido(t / 3.1, s + 37) * 1.3 + respira * 0.6 };
};
/* conVida(props, t, semilla, k): suma la vida a los props de un personaje. No mueve los pies. k = cuánta (0..1.5) */
export const conVida = (props, t, semilla = 1, k = 1) => { const v = vida(t, semilla), p = props.pose || {}, c = props.cabeza || {}, m = props.mirada || [0, 0], h = (b, d) => ({ ...b, hombro: (b?.hombro ?? 9) + d * k, codo: (b?.codo ?? -9) - d * 0.8 * k });
  return { ...props, pose: { ...p, respira: (p.respira || 0) + v.respira * k, torso: (p.torso || 0) + v.torso * k, izq: h(p.izq, v.brazoIzq), der: h(p.der, v.brazoDer) }, cabeza: { ...c, giro: (c.giro ?? props.giro ?? 0) + v.giro * k, ladeo: (c.ladeo || 0) + v.ladeo * k, cabeceo: (c.cabeceo || 0) + v.cabeceo * k }, mirada: [m[0] + v.mirada[0] * k, m[1] + v.mirada[1] * k], parpadeo: Math.min(props.parpadeo ?? 1, v.parpadeo) }; };
// mezcla dos juegos de props (de pose a pose); t 0..1 ya suavizado
const miembroLleno = (m) => m && { voltea: false, delante: false, pliega: false, mano: 0, esc: [1, 1], ...m };
const llena = (p) => (!p || !p.pose ? p : { ...p, pose: { ...p.pose, ...(p.pose.izq ? { izq: miembroLleno(p.pose.izq) } : {}), ...(p.pose.der ? { der: miembroLleno(p.pose.der) } : {}) } });
export const entre = (a, b, t) => mezcla(llena(a), llena(b), lim(t, 0, 1));
// risa de carcajada: sacudidas del cuerpo
export const sacudeRisa = (t, k = 1) => { const s = Math.abs(Math.sin(t * Math.PI * 4.6)); return { sube: -7 * s * k, respira: (1 - 2 * s) * 1.2 * k, cabeceo: -4 * s * k, torso: Math.sin(t * Math.PI * 2.3) * 1.2 * k }; };

/* ---------- Labios ---------- lista = [{ t0, t1, boca }] en segundos (o cuadros, si t y paso van en cuadros).
bocaDe(lista, t) devuelve lo que acepta la prop `boca`. En los huecos: cerrada si el hueco es corto, y la boca de la expresión si pasan `calla` segundos.
Manolo: { seca: true } -> cambia de golpe, sin mezclar. */
export const bocaDe = (lista, t, { paso = 0.055, calla = 0.22, seca = false } = {}) => {
  let i = -1; for (let k = 0; k < lista.length && lista[k].t0 <= t; k++) i = k; if (i < 0) return undefined;
  const x = lista[i], sig = lista[i + 1], dentro = t < x.t1, hueco = sig ? sig.t0 - x.t1 : Infinity;
  if (!dentro) { const corto = hueco <= calla; if (seca) return corto ? 'M' : undefined; if (t < x.t1 + paso) return { de: x.boca, a: corto ? 'M' : undefined, t: (t - x.t1) / paso }; return corto ? 'M' : undefined; }
  if (seca) return x.boca;
  const prev = lista[i - 1], pega = prev && x.t0 - prev.t1 < paso, de = pega ? prev.boca : prev && x.t0 - prev.t1 <= calla ? 'M' : undefined; return { de, a: x.boca, t: lim((t - x.t0) / paso, 0, 1) };
};

/* ---------- Poses de «El museo cuenta tres» ---------- props completas: <Nico {...POSES_EXTRA.nico.sentadoSuelo} />. Se pueden mezclar con entre(). */
const N = 'nico', R = 'ramiro', O = 'manolo';
// sentado en silla de lado (giro 60..90). asiento = altura del asiento en unidades del personaje (altura en pantalla / esc)
export const sentadoSilla = (quien, { asiento = 170, giro = 90, base = {}, manoIzq, manoDer, cuelga } = {}) => { const M = MEDIDAS[quien], cy = M.CA.izq[2][1], sube = asiento + M.nalga + cy - M.cadera, g = Math.abs(giro), A = lugar(M.CA, g, 'izq')[0], B = lugar(M.CA, g, 'der')[0], [m, n] = M.pierna, llega = asiento + M.nalga - M.suela < n + M.tobillo - 2, k = Math.sin(rad(g));
  const alto = asiento + M.nalga, flot = Math.max(0, alto - M.suela - n - M.tobillo + 4), pie = (x, d) => [x + m * k + d, flot, cuelga && !llega ? 8 : 0, 1];
  const r = poseIK(quien, { giro: g, base: { torso: -2, ...base, sube, sentado: 1 }, pieIzq: pie(A, -8), pieDer: pie(B, 14), manoIzq, manoDer }); r.piernaIzq.pliega = r.piernaDer.pliega = false; return giro < 0 ? reflejar(r) : r; };
/* sentado de tres cuartos (giro 45; con giro -45 mira a la izquierda). Va con <SillaTresCuartos asiento={mismo} />, en el mismo x, y.
El pie de cerca pisa 28 por debajo de `y` y el de lejos 6: así se ve el piso en perspectiva. asiento en unidades del personaje (px en pantalla / esc) */
export const sentadoTresCuartos = (quien, { asiento = 185, giro = 45, base = {}, manoIzq, manoDer } = {}) => { const M = MEDIDAS[quien], g = 45, r = quien === 'ramiro', ang = r ? 70 : 62, e1 = r ? 0.9 : 0.8, H = asiento + (r ? 55 : 46), cy = M.CA.izq[1][1], baja = M.pierna[0] * e1 * Math.cos(rad(ang)), cana = (T) => lim((H + T - cy - baja - M.tobillo - M.suela - (r ? 6 : 0)) / M.pierna[1], 0.5, 1.12), Q = r ? [[44, 278], [140, 280]] : [[18, 272], [98, 262]], al = asiento - (r ? 185 : 190);
  const p = poseIK(quien, { giro: g, base: { torso: -1, ...base, sube: H - M.cadera, sentado: 1, piernasDelante: true }, manoIzq: { en: [Q[0][0], Q[0][1] + al], tipo: 'relajada', mira: -56, ...manoIzq }, manoDer: { en: [Q[1][0], Q[1][1] + al], tipo: 'relajada', mira: -50, ...manoDer } });
  p.piernaIzq = { cadera: -ang, rodilla: ang, esc: [e1, cana(28)], giroPie: 0 }; p.piernaDer = { cadera: ang, rodilla: -ang, esc: [e1, cana(6)], giroPie: 0 }; return giro < 0 ? reflejar(p) : p; };
const ik = (q, o, resto) => ({ giro: o.giro || 0, pose: poseIK(q, o), ...resto });
export const POSES_EXTRA = {
  nico: {
    sentadoTresCuartos: { giro: 45, pose: sentadoTresCuartos(N, { asiento: 190 }), cabeza: { giro: 36, ladeo: 2 }, expresion: 'neutra' },
    sentadoSilla: { giro: 90, pose: sentadoSilla(N, { asiento: 188, giro: 90, cuelga: true, manoIzq: { en: [66, 280], tipo: 'relajada', mira: -64 }, manoDer: { en: [90, 284], tipo: 'relajada', mira: -64 } }), cabeza: { giro: 62, ladeo: 2 }, expresion: 'neutra' },
    sentadoSuelo: ik(N, { giro: 90, base: { sube: -304, torso: -7, piernasDelante: true }, pieIzq: [176, 0, 0, 1], pieDer: [206, 0, 0, 1], manoIzq: { en: [96, 142], tipo: 'relajada', mira: -40 }, manoDer: { en: [122, 150], tipo: 'relajada', mira: -40 } }, { cabeza: { giro: 58, ladeo: 6, cabeceo: 4 }, expresion: 'cansado' }),
    arrodillado: ik(N, { giro: 90, base: { sube: -148, torso: 7 }, pieIzq: [-126, 26, 66, 1], pieDer: [142, 0, 0, 1], manoIzq: { en: [30, 232], tipo: 'relajada', mira: -20 }, manoDer: { en: [176, 330], tipo: 'senalar', mira: -84 } }, { cabeza: { giro: 82, ladeo: 6 }, expresion: 'curioso' }),
    agachado: ik(N, { giro: 90, base: { sube: -218, torso: 26, piernasDelante: true }, pieIzq: [34, 9, 14, 1], pieDer: [74, 0, 0, 1], manoIzq: { en: [150, 120], tipo: 'relajada', mira: -30 }, manoDer: { en: [204, 96], tipo: 'abierta', mira: -50 } }, { cabeza: { giro: 84, ladeo: -14 }, expresion: 'curioso' }),
    estirado: ik(N, { giro: 78, base: { torso: 15, sube: -10, mueve: 14 }, pieIzq: [-104, 12, 26, 1], pieDer: [84, 0, 0, 1], manoDer: { en: [372, 640], tipo: 'alcanza', mira: -98 }, manoIzq: { hombro: -34, codo: 30, tipo: 'abierta' } }, { cabeza: { giro: 82, ladeo: -8 }, expresion: 'asustado' }),
    empuja: { giro: 90, pose: camina(N, 0.06, { torso: 13, pose: { izq: { hombro: 58, codo: 36, tipo: 'agarrar', mano: 6 }, der: { hombro: 62, codo: 32, tipo: 'agarrar', mano: 6 } } }), cabeza: { giro: 88, ladeo: -5 }, expresion: 'neutra' },
    piensa: { giro: 0, pose: { ...contraposto(N, { peso: 'izq' }), ...poseIK(N, { base: { mueve: -9 }, manoDer: { en: [46, 612], esc: [0.8, 1.02], tipo: 'punno', delante: true, mira: 172, dobla: 1 }, manoIzq: { en: [44, 512], tipo: 'cadera', mira: -78, voltea: true, dobla: -1 } }), mueve: -9, torso: 1, sube: -0.5 }, cabeza: { giro: -14, ladeo: 6 }, expresion: 'pensativo', mirada: [-0.5, -0.8] },
  },
  ramiro: {
    sentadoTresCuartos: { giro: 45, pose: sentadoTresCuartos(R), cabeza: { giro: 38 }, expresion: 'tierno' },
    sentadoSilla: { giro: 90, pose: sentadoSilla(R, { asiento: 165, giro: 90, manoIzq: { en: [92, 292], tipo: 'relajada', mira: -62 }, manoDer: { en: [128, 294], tipo: 'relajada', mira: -62 } }), cabeza: { giro: 74 }, expresion: 'cansado' },
    sentadoSuelo: ik(R, { giro: 90, base: { sube: -274, torso: -9, sentado: 0.9, faldon: 0.7 }, pieIzq: [252, 6, -70, 1], pieDer: [272, 8, -62, 1], manoIzq: { en: [-92, 96], tipo: 'relajada', mira: 24, dobla: -1 }, manoDer: { en: [150, 176], tipo: 'relajada', mira: -60 } }, { cabeza: { giro: 66, ladeo: 7 }, expresion: 'triste' }),
    arrodillado: ik(R, { giro: 90, base: { sube: -122, torso: 5, sentado: 0.75 }, pieIzq: [-116, 26, 66, 1], pieDer: [140, 0, 0, 1], manoIzq: { en: [100, 330], tipo: 'cadera', mira: -52 }, manoDer: { en: [190, 420], tipo: 'palma', mira: -88 } }, { cabeza: { giro: 82, ladeo: 5 }, expresion: 'ternura' }),
    agachado: ik(R, { giro: 90, base: { sube: -150, torso: 22, sentado: 1 }, pieIzq: [30, 6, 10, 1], pieDer: [92, 0, 0, 1], manoIzq: { en: [130, 226], tipo: 'cadera', mira: -44 }, manoDer: { en: [232, 210], tipo: 'relajada', mira: -40 } }, { cabeza: { giro: 84, ladeo: -10 }, expresion: 'pensativo' }),
    empuja: { giro: 90, pose: camina(R, 0.06, { torso: 9, pose: { izq: { hombro: 44, codo: 46, tipo: 'agarrar', mano: 6 }, der: { hombro: 48, codo: 42, tipo: 'agarrar', mano: 6 } } }), cabeza: { giro: 86 }, expresion: 'enojado' },
    duda: { giro: 0, pose: { ...contraposto(R, { peso: 'der' }), ...poseIK(R, { base: { mueve: 10 }, manoDer: { en: [52, 622], esc: [0.8, 1.02], tipo: 'punno', delante: true, mira: 170, dobla: 1 }, manoIzq: { en: [40, 500], tipo: 'cadera', mira: -78, voltea: true, dobla: -1 } }), mueve: 10, torso: -1, sube: -0.5 }, cabeza: { giro: 16, ladeo: -4 }, expresion: 'pensativo', mirada: [0.4, -0.6] },
    carcajada: { giro: 24, pose: { ...poseIK(R, { giro: 24, base: { torso: 15, sube: -16, mueve: -10 }, pieIzq: [-70, 0, 0, -1], pieDer: [84, 0, 0, 1], manoIzq: { en: [30, 476], tipo: 'cadera', mira: -84, voltea: true, dobla: -1 }, manoDer: { en: [104, 420], tipo: 'cadera', mira: 80, voltea: true, dobla: 1 } }) }, cabeza: { giro: 20, ladeo: -4, cabeceo: -7, baja: 8 }, expresion: 'carcajada' },
    gorraPecho: { giro: 0, gorra: 'manos', boleto: true, pose: { ...contraposto(R, { peso: 'izq', k: 0.8 }), ...poseIK(R, { manoDer: { en: [112, 432], tipo: 'punno', mira: 60, dobla: 1 }, manoIzq: { en: [-112, 432], tipo: 'punno', mira: -60, dobla: -1 } }) }, cabeza: { giro: -10, ladeo: 5, cabeceo: 5 }, expresion: 'ternura', mirada: [0, 0.5] },
  },
  manolo: {
    sentadoSilla: { giro: 90, pose: sentadoSilla(O, { asiento: 159, giro: 90, manoIzq: { en: [118, 292], tipo: 'relajada', mira: -58 }, manoDer: { en: [150, 292], tipo: 'relajada', mira: -58 } }), cabeza: { giro: 34, ladeo: 2 }, expresion: 'neutra' },
    sentadoSuelo: ik(O, { giro: 90, base: { sube: -430, torso: -5, piernasDelante: true }, pieIzq: [402, 0, -80, 1], pieDer: [424, 6, -70, 1], manoIzq: { en: [66, 62], tipo: 'relajada', mira: -62 }, manoDer: { en: [150, 112], tipo: 'palma', mira: -76 } }, { cabeza: { giro: 40, ladeo: 17 }, expresion: 'apagado' }),
    arrodillado: ik(O, { giro: 90, base: { sube: -228, torso: 4 }, pieIzq: [-184, 26, 66, 1], pieDer: [196, 0, 0, 1], manoIzq: { en: [112, 330], tipo: 'relajada', mira: -30 }, manoDer: { en: [248, 420], tipo: 'palma', mira: -90 } }, { cabeza: { giro: 66, ladeo: 6 }, expresion: 'tierno' }),
    agachado: ik(O, { giro: 90, base: { sube: -306, torso: 24, piernasDelante: true }, pieIzq: [40, 9, 14, 1], pieDer: [84, 0, 0, 1], manoIzq: { en: [190, 170], tipo: 'relajada', mira: -30 }, manoDer: { en: [260, 150], tipo: 'relajada', mira: -30 } }, { cabeza: { giro: 78, ladeo: -10 }, expresion: 'curioso' }),
    palma: ik(O, { giro: 28, base: { torso: 1 }, pieIzq: [-44, 0, 0, 1], pieDer: [40, 0, 0, 1], manoDer: { en: [252, 640], tipo: 'palma', mira: -90, dobla: -1 }, manoIzq: { hombro: 7, codo: -7, tipo: 'relajada' } }, { cabeza: { giro: 34, ladeo: 3 }, expresion: 'neutra' }),
    senala: ik(O, { giro: 30, base: { torso: 2 }, pieIzq: [-44, 0, 0, 1], pieDer: [40, 0, 0, 1], manoDer: { en: [250, 592], tipo: 'senalar', mira: -76, dobla: -1 }, manoIzq: { hombro: 7, codo: -7, tipo: 'relajada' } }, { cabeza: { giro: 40, ladeo: 5 }, expresion: 'curioso' }),
    // cabe en un marco de 1,60 m: la altura de Nico (962 * 0.93 = 895 px con esc 1.1 de Manolo -> 813 unidades)
    marco: ik(O, { giro: 0, base: { sube: -118, torso: 0 }, pieIzq: [-56, 0, 0, -1, [0.74, 0.86]], pieDer: [56, 0, 0, 1, [0.74, 0.86]], manoIzq: { hombro: 15, codo: -20, tipo: 'relajada' }, manoDer: { hombro: 15, codo: -20, tipo: 'relajada' } }, { cabeza: { giro: 6, ladeo: 7, baja: 186, agacha: 1 }, expresion: { ...EXPRESIONES_MANOLO.neutra, parpado: 0.56 }, mirada: [0, 0.5] }),
    pensativo: ik(O, { giro: 0, base: {}, manoDer: { en: [46, 806], esc: [0.76, 1.24], tipo: 'cadera', delante: true, mira: 170, dobla: 1 }, manoIzq: { en: [34, 610], tipo: 'cadera', mira: -80, voltea: true, dobla: -1 } }, { cabeza: { giro: -12, ladeo: 6, baja: 14, x: 6 }, expresion: 'curioso' }),
  },
};

/* ---------- Poses con el nombre de PLANOS.md ---------- GUION_POSES.nico.telefono -> props completas (giro, pose, cabeza, expresion).
Escritas mirando a la derecha; poseGuion(quien, nombre, { izquierda: true }) las refleja. Los objetos de mano (taza, auricular, llave...) se pasan con objetoDer / objetoIzq. */
const perfil = (q) => poseIK(q, { giro: 90, pieIzq: [-16, 0, 0, 1], pieDer: [24, 0, 0, 1] });
// ojo: entre 54 y 66 grados el brazo izquierdo está cambiando de lado; ahí poseIK no es exacta con manoIzq
const m = (x, y, tipo, mira, dobla, extra) => ({ en: [x, y], tipo, mira, ...(dobla ? { dobla } : {}), ...extra });
const suelta = { hombro: 9, codo: -9, tipo: 'relajada' }, D = { delante: true };
const H = (q, g, izq, der, r = {}) => { const quieto = !r.base?.sube && !r.base?.mueve, b = g < 46 ? contraposto(q, { peso: r.peso || 'izq', giro: g, k: r.k ?? 0.8 }) : g < 130 ? perfil(q) : {}, cx = MEDIDAS[q].CA;
  const pi = r.pi || (quieto ? undefined : g < 46 ? [lugar(cx, g, 'izq')[0] - 8, 0, 0] : [-30, 0, 0, 1]), pd = r.pd || (quieto ? undefined : g < 46 ? [lugar(cx, g, 'der')[0] + 10, 0, 0] : [34, 0, 0, 1]);
  return { giro: g, pose: poseIK(q, { giro: g, base: { ...b, ...r.base }, pieIzq: pi, pieDer: pd, manoIzq: izq || (g < 46 ? undefined : { ...suelta, hombro: -4, codo: 10 }), manoDer: der || (g < 46 ? undefined : { ...suelta, hombro: 8, codo: 10 }) }), cabeza: { giro: r.cg ?? g, ladeo: r.l || 0, cabeceo: r.c || 0, ...r.cab }, expresion: r.e || 'neutra', ...(r.m ? { mirada: r.m } : {}), ...r.x }; };
const enAndar = (q, o, resto) => ({ giro: 90, pose: camina(q, 0.06, o), cabeza: { giro: 84 }, expresion: 'neutra', ...resto });
const xn = X_(N), xr = X_(R), xo = X_(O);
function X_(q) { return POSES_EXTRA[q]; }
const marcoN = (r, izq, der, x) => H(N, 0, izq || m(-134, 596, 'abierta', 170, 1, { esc: [0.86, 0.72] }), der || m(134, 604, 'abierta', -170, -1, { esc: [0.86, 0.72] }), { k: 0.5, e: 'asustado', ...r, x });
export const GUION_POSES = {
  nico: {
    reposo: H(N, 0, null, null, { e: 'curioso' }), empuja: { ...xn.empuja, expresion: 'esfuerzo' }, agachado: xn.agachado, sentado_suelo: xn.sentadoSuelo, sentado_silla: xn.sentadoSilla, estirado: xn.estirado, piensa: { ...H(N, 0, m(44, 512, 'cadera', -78, -1, { voltea: true }), m(92, 742, 'relajada', 158, -1, { ...D, esc: [0.86, 1.05] }), { e: 'pensativo', l: -5, m: [0.5, -0.7] }) },
    carga: enAndar(N, { torso: -8, manoIzq: m(150, 470, 'agarrar', -84), manoDer: m(176, 474, 'agarrar', -84) }, { cabeza: { giro: 70, ladeo: -5 }, expresion: 'esfuerzo' }),
    choca: H(N, 90, m(96, 700, 'alcanza', -150), m(120, 660, 'alcanza', -140), { base: { torso: -12, sube: -8 }, pi: [-60, 0, 0, 1], pd: [66, 26, -30, 1], l: -12, e: 'sorprendido' }),
    encorvado: H(N, 90, m(150, 450, 'relajada', -30), m(178, 460, 'relajada', -26), { base: { torso: 38, sube: -46 }, pi: [-26, 0, 0, 1], pd: [44, 0, 0, 1], l: -22, e: 'pensativo', cab: { baja: 18 } }),
    empuja_suave: H(N, 80, m(164, 566, 'abierta', -128), m(186, 584, 'abierta', -128), { base: { torso: 7 }, l: 4, e: 'triste' }),
    medirse: H(N, 0, m(-96, 420, 'abierta', 30, -1), m(66, 842, 'cadera', 112, -1, { ...D, esc: [1.12, 1.12] }), { k: 0, e: 'asustado', m: [0, -0.7] }),
    jala: H(N, 90, m(176, 560, 'agarrar', -86), m(196, 580, 'agarrar', -86), { base: { torso: -17, sube: -44, mueve: -26 }, pi: [-34, 0, 0, 1], pd: [86, 0, -8, 1], l: 4, e: 'esfuerzo' }),
    marco_rodillas: marcoN({ x: 0 }, null, null, { pintura: 0.22 }), marco_cintura: marcoN({}, null, null, { pintura: 0.38 }), marco_pecho: marcoN({}, m(-122, 628, 'abierta', 172, 1, { esc: [0.8, 0.66] }), m(126, 640, 'abierta', -172, -1, { esc: [0.8, 0.66] }), { pintura: 0.54 }), marco_cuello: marcoN({ c: -8, k: 0 }, { hombro: 13, codo: -14, tipo: 'relajada' }, { hombro: 13, codo: -14, tipo: 'relajada' }, { pintura: 0.66 }),
    marco_espalda: { ...H(N, 180, null, null), pintura: 0.38 }, marco_brazo_estira: { ...xn.estirado, expresion: 'esfuerzo', pintura: 0.5, pinturaAncho: 900 },
    rompe_pintura: { ...H(N, 0, m(-222, 700, 'alcanza', 128, 1), m(222, 716, 'alcanza', -128, -1), { e: 'sorprendido', c: -5, peso: 'der', k: 1.2 }), pintura: 0.2, pinturaAncho: 640 },
    abraza: { giro: 78, pose: poseIK(N, { giro: 78, base: { torso: 21, sube: -26 }, pieIzq: [-74, 14, 26, 1], pieDer: [14, 0, 0, 1], manoIzq: m(292, 500, 'cadera', -84), manoDer: m(292, 520, 'cadera', -84) }), cabeza: { giro: 60, ladeo: -13, cabeceo: 5 }, expresion: 'riendo' },
    pega_nariz_vidrio: H(N, 82, m(128, 650, 'abierta', -170), m(140, 640, 'abierta', -170), { base: { torso: 10 }, l: -5, cg: 90, e: 'asustado' }),
    sostiene_boleto: H(N, 0, m(8, 486, 'cadera', -76, -1, { voltea: true }), m(58, 520, 'pinza', 150, 1, { esc: [0.92, 0.64] }), { e: 'asustado' }), mira_arriba: H(N, 24, null, null, { c: -13, l: -9, e: 'asustado', m: [0, -0.8] }),
    brazos_mira: H(N, 0, null, m(150, 690, 'punno', 172, -1, { esc: [0.95, 1] }), { cg: 38, l: 4, e: 'pensativo', m: [0.6, 0] }), rizo_toca: H(N, 0, null, m(80, 838, 'pinza', 142, -1, { ...D, esc: [1.1, 1.1] }), { e: 'riendo', l: -4 }), espalda: H(N, 180, null, null),
    brazos_cruzados: H(N, 0, m(52, 496, 'cadera', -82, -1, { voltea: true }), m(-46, 520, 'cadera', 82, 1, { voltea: true }), { e: 'neutra', l: -3 }), telefono: H(N, 24, null, m(100, 716, 'agarrar', 164, -1, { ...D, esc: [0.86, 1] }), { l: 6, e: 'curioso' }),
    muestra_boleto: H(N, 24, null, m(196, 640, 'pinza', -140, -1), { e: 'curioso' }), limpia_placa: H(N, 158, null, m(140, 790, 'cadera', 172, 1), { cg: 150, e: 'curioso' }),
    tapa_oido_puntillas: H(N, 90, m(150, 772, 'cadera', -150), m(180, 780, 'cadera', -150), { base: { sube: 18, torso: 5 }, pi: [-10, 22, 34, 1], pd: [20, 22, 34, 1], l: -8, e: 'susurro' }),
    manos_abiertas: H(N, 0, m(-206, 560, 'palma', 84, 1), m(206, 560, 'palma', -84, -1), { e: 'riendo', l: 4 }), senala_reloj: H(N, 30, null, m(226, 760, 'senalar', -128, -1), { e: 'asustado', cg: 36, c: -5 }), taza: H(N, 14, m(-2, 512, 'cadera', -72, -1, { voltea: true }), m(56, 516, 'agarrar', 100, 1, { esc: [0.92, 0.64] }), { e: 'neutra', c: 3 }),
    camina: enAndar(N, {}, { expresion: 'curioso' }), huele: H(N, 24, null, m(76, 640, 'pinza', 168, -1, { ...D, esc: [0.72, 0.86] }), { l: 6, c: 5, e: 'curioso' }), cuenta_dedo: H(N, 34, null, m(206, 706, 'senalar', -112, -1), { e: 'curioso', cg: 44, c: -3 }), guarda_mano: H(N, 0, null, m(92, 402, 'cadera', 24, 1), { e: 'culpable', cg: -16 }),
    escribe: H(N, 14, m(-10, 500, 'palma', -70, -1), m(62, 528, 'pinza', 70, 1, { esc: [0.92, 0.64] }), { c: 9, l: 3, e: 'pensativo', m: [0, 0.8] }), toma_manga: H(N, 40, null, m(214, 560, 'agarrar', -86, -1), { e: 'triste', c: -4 }),
    senala_arriba: H(N, 20, { hombro: 34, codo: 30, tipo: 'abierta' }, m(150, 812, 'senalar', -168, 1), { base: { sube: 44, torso: 2 }, pi: [-60, 40, 26, -1], pd: [62, 50, 30, 1], e: 'feliz', c: -7 }),
    mira_atras: { ...H(N, 60, null, null, { e: 'asustado' }), cabeza: { giro: -34, ladeo: -3 } }, vaho: H(N, 84, m(120, 610, 'abierta', -168), null, { base: { torso: 8 }, e: 'susurro', boca: 'O' }), arremanga: H(N, 0, m(2, 520, 'agarrar', -70, -1), m(64, 506, 'punno', 86, 1, { esc: [0.92, 0.64] }), { e: 'esfuerzo' }),
    senala_pecho: H(N, 0, null, m(78, 528, 'senalar', 96, 1, { esc: [0.92, 0.64] }), { e: 'feliz', l: 4 }), corre: { giro: 90, pose: corre(N, 0.4), cabeza: { giro: 84 }, expresion: 'asustado' },
  },
  ramiro: {
    reposo: H(R, 0, null, null), palanca: H(R, 80, m(178, 486, 'agarrar', -84), m(204, 520, 'agarrar', -84), { base: { torso: -10, sube: -22 }, pi: [-80, 0, 0, 1], pd: [76, 0, 0, 1], e: 'esfuerzo' }), pega_nariz: H(R, 84, m(160, 660, 'abierta', -170), m(176, 650, 'abierta', -170), { base: { torso: 13 }, l: -4, cg: 90, e: 'triste' }),
    sujeta_taburete: { ...xr.agachado, pose: poseIK(R, { giro: 90, base: { sube: -112, torso: 24, sentado: 0.7 }, pieIzq: [-40, 0, 0, 1], pieDer: [92, 0, 0, 1], manoIzq: m(246, 330, 'agarrar', -84), manoDer: m(276, 336, 'agarrar', -84) }), expresion: 'esfuerzo' }, carga: enAndar(R, { torso: -5, manoIzq: m(170, 446, 'agarrar', -84), manoDer: m(196, 450, 'agarrar', -84) }, { cabeza: { giro: 76, ladeo: 3 }, expresion: 'esfuerzo' }),
    risa_doblado: xr.carcajada, sentado_silla: { ...xr.sentadoSilla, expresion: 'neutra' }, sentado_suelo: xr.sentadoSuelo, arrodillado: xr.arrodillado, agachado: xr.agachado, empuja: { ...xr.empuja, expresion: 'esfuerzo' }, empuja_suave: H(R, 80, m(190, 600, 'abierta', -128), m(214, 616, 'abierta', -128), { base: { torso: 6 }, l: 3, e: 'triste' }),
    abraza: { giro: 20, pose: poseIK(R, { giro: 20, base: { torso: 3 }, manoIzq: m(40, 520, 'cadera', -80), manoDer: m(220, 476, 'cadera', -10, -1) }), cabeza: { giro: 34, ladeo: 9, cabeceo: 6 }, expresion: 'conmovido' }, empuja_hombro: H(R, 82, m(40, 470, 'punno', -40), m(150, 560, 'punno', -150), { base: { torso: 25, sube: -30 }, pi: [-150, 14, 28, 1], pd: [46, 0, 0, 1], l: -12, e: 'esfuerzo' }),
    del_brazo: H(R, 34, m(12, 504, 'cadera', -78, -1, { voltea: true }), m(250, 620, 'palma', -96, -1), { e: 'tierno', cg: 40 }), mira_arriba: H(R, 24, null, null, { c: -13, l: -8, m: [0, -0.8] }), asoma: H(R, 36, null, m(196, 610, 'abierta', -172, -1), { base: { torso: 13 }, l: 6, e: 'enojado' }),
    gorra_ajusta: H(R, 10, null, m(126, 822, 'pinza', 150, -1, { ...D, esc: [1, 1.02] }), { e: 'orgulloso' }), cierra_reja: H(R, 80, null, m(226, 560, 'agarrar', -86), { base: { torso: 4 }, e: 'orgulloso' }), mira_muneca: H(R, 14, m(4, 566, 'punno', -84, -1, { esc: [0.92, 0.9] }), null, { c: 6, cg: 6, e: 'orgulloso', m: [-0.2, 0.7] }), gorra_mano: xr.gorraPecho,
    llaves_alto: H(R, 20, null, m(214, 720, 'agarrar', -172, -1), { e: 'orgulloso' }), llave_en_alto: H(R, 24, null, m(186, 836, 'agarrar', -174, -1), { e: 'orgulloso', c: -5 }), palpa_planta: H(R, 84, null, m(256, 520, 'relajada', -60), { base: { torso: 13, sube: -8 }, cg: 60, e: 'pensativo' }), limpia: H(R, 60, null, m(210, 690, 'cadera', -150), { e: 'orgulloso' }),
    telefono: H(R, 24, null, m(132, 756, 'agarrar', 164, -1, { ...D, esc: [0.86, 1] }), { l: 5, e: 'asustado' }), telefono_saluda: H(R, 14, m(-214, 770, 'abierta', 172, 1), m(132, 756, 'agarrar', 164, -1, { ...D, esc: [0.86, 1] }), { l: 4 }), muestra_medio: H(R, 20, null, m(208, 640, 'pinza', -140, -1), { e: 'orgulloso', x: { boleto: false } }), linterna: H(R, 34, null, m(214, 590, 'agarrar', -86, -1), { e: 'asustado', cg: 40 }),
    tapa_oido: H(R, 84, m(196, 770, 'cadera', -150), null, { base: { torso: 5 }, e: 'susurro' }), da_moneda: H(R, 60, null, m(232, 560, 'pinza', -78), { e: 'tierno', c: 5 }), ventrilocuo: H(R, 34, m(56, 590, 'cadera', -110, -1), m(214, 610, 'cadera', -112, -1), { e: 'susurro', l: 6 }), garganta: H(R, 0, null, m(42, 640, 'cadera', 150, 1, { ...D, esc: [0.85, 1.05] }), { e: 'asustado' }),
    tapa_boca: H(R, 0, m(-70, 684, 'cadera', -158, -1, { ...D, voltea: true, esc: [0.85, 1.05] }), m(74, 676, 'cadera', 158, 1, { ...D, voltea: true, esc: [0.85, 1.05] }), { e: 'asustado', l: 3 }), palpa_cinturon: H(R, 0, m(-116, 430, 'cadera', -34, -1), m(116, 430, 'cadera', 34, 1), { c: 8, e: 'triste', m: [0, 0.8] }), quita_pelusa: H(R, 60, null, m(226, 690, 'pinza', -100), { e: 'culpable', cg: 56 }),
    sirve_cafe: H(R, 34, null, m(222, 530, 'agarrar', -86, -1), { c: 5, e: 'neutra', cg: 38 }), da_taza: H(R, 60, null, m(250, 560, 'agarrar', -86), { cg: 10, e: 'culpable' }), ordena_papeles: H(R, 20, m(-20, 456, 'cadera', -60, -1), m(134, 456, 'cadera', 46, 1), { c: 8, e: 'culpable' }), sopla: H(R, 14, m(8, 610, 'cadera', -100, -1, D), m(74, 606, 'agarrar', 110, 1, D), { c: 6, e: 'susurro', x: { boca: 'U' } }),
    protege: H(R, 0, m(-250, 600, 'abierta', 100, 1), m(250, 600, 'abierta', -100, -1), { e: 'enojado', k: 0.4 }), senala_atras: H(R, 0, null, m(236, 650, 'senalar', -100, -1), { cg: -22, e: 'enojado' }), arregla_cuello: H(R, 70, m(196, 690, 'pinza', -110), m(222, 690, 'pinza', -110), { e: 'tierno', cg: 62, c: -3 }), baila: H(R, 10, m(-190, 740, 'abierta', 160, 1), m(196, 560, 'abierta', -120, -1), { base: { torso: -5, sube: 4, mueve: -12 }, pi: [-62, 0, 0, -1], pd: [104, 34, -14, 1], e: 'feliz', l: 7 }),
    huele: H(R, 24, null, m(90, 660, 'pinza', 166, -1, { ...D, esc: [0.76, 0.86] }), { e: { ...expresionBase('feliz'), ojo: { ...expresionBase('feliz').ojo, abierto: 0.05, feliz: 0 } }, c: -6 }), gorra_reves: H(R, 0, null, null, { e: 'conmovido', x: { gorra: { reves: true } } }), gorra_torcida: H(R, 0, null, null, { e: 'conmovido', x: { gorra: { ladeo: 9 } } }), mira_atras: { ...H(R, 60, null, null, { e: 'triste' }), cabeza: { giro: -34 } },
    golpea_gorra: H(R, 70, null, m(224, 760, 'agarrar', -120), { base: { torso: 7 }, e: 'enojado', x: { gorra: 'mano' } }), saca_panuelo: H(R, 60, null, m(224, 730, 'pinza', -110), { e: 'sorprendido', cg: 56 }), cuadrado: { giro: 0, pose: { torso: 0, respira: 0.8, izq: { hombro: 5, codo: -3, tipo: 'relajada' }, der: { hombro: 5, codo: -3, tipo: 'relajada' }, piernaIzq: { cadera: 1, rodilla: 0 }, piernaDer: { cadera: 1, rodilla: 0 } }, cabeza: { giro: 0 }, expresion: 'orgulloso' },
    manos_aire: H(R, 0, m(-250, 640, 'abierta', 160, 1), m(250, 620, 'abierta', -160, -1), { e: 'sorprendido', k: 0.4 }), cierra_saco: H(R, 70, m(206, 600, 'agarrar', -90), m(228, 580, 'agarrar', -90), { e: 'tierno', cg: 62 }), camina: enAndar(R, {}, {}), corre: { giro: 90, pose: corre(R, 0.4), cabeza: { giro: 84 }, expresion: 'asustado' }, duda: xr.duda, levanta: H(R, 70, m(190, 700, 'cadera', -96), m(216, 690, 'cadera', -96), { e: 'tierno', cg: 58, c: -4 }),
  },
  manolo: {
    quieto: { giro: 0, pose: { izq: { hombro: 7, codo: -6 }, der: { hombro: 7, codo: -6 }, piernaIzq: { cadera: 2, rodilla: 0 }, piernaDer: { cadera: 2, rodilla: 0 } }, cabeza: { giro: 0 }, expresion: 'neutra' }, palma: { ...xo.palma, expresion: 'neutra' }, sentado_silla: xo.sentadoSilla, sentado_suelo: { ...xo.sentadoSuelo, expresion: 'neutra' }, arrodillado: xo.arrodillado, agachado: xo.agachado, senala: { ...xo.senala, expresion: 'neutra' }, piensa: xo.pensativo,
    // tieso y horizontal; x, y = las suelas, la cabeza queda a la izquierda
    tumbado: { giro: 62, pose: { inclina: -90, izq: { hombro: 2, codo: 0, tipo: 'relajada' }, der: { hombro: 2, codo: 0, tipo: 'relajada' }, piernaIzq: { cadera: 0, rodilla: 0 }, piernaDer: { cadera: 2, rodilla: 0 } }, cabeza: { giro: 40 }, expresion: 'neutra' },
    en_marco: xo.marco, en_marco_pintado: { ...xo.marco, pintura: 1, pinturaAlto: 800 },
    en_marco_senala: { ...xo.marco, pose: { ...xo.marco.pose, ...soloMano(poseIK(O, { giro: 0, base: { sube: -118 }, manoDer: m(214, 500, 'senalar', -78, -1) }), 'der') }, pintura: 1, pinturaAlto: 800, pinturaAncho: 700 },
    del_brazo: H(O, 20, m(-176, 584, 'cadera', 74, 1), null, { k: 0.3 }), cae: { giro: 30, pose: { inclina: 34, sube: 30, torso: 0, izq: { hombro: 40, codo: 20, tipo: 'relajada' }, der: { hombro: 64, codo: 26, tipo: 'relajada' }, piernaIzq: { cadera: 4, rodilla: 0 }, piernaDer: { cadera: 12, rodilla: -14 } }, cabeza: { giro: 34, ladeo: 9 }, expresion: 'neutra' },
    // sentado en la plataforma, brazo al frente, de copiloto; y = altura de la plataforma
    sentado_carrito: { ...xo.sentadoSuelo, pose: { ...xo.sentadoSuelo.pose, ...soloMano(poseIK(O, { giro: 90, base: { sube: -430, torso: -5 }, manoDer: m(282, 372, 'senalar', -96) }), 'der') }, cabeza: { giro: 78, ladeo: 0 }, expresion: 'neutra' },
    carrito_mano: H(O, 60, null, m(210, 512, 'agarrar', -86), { cg: 30 }), barra_mano: H(O, 30, null, m(196, 560, 'cadera', -70, -1), { cg: 30, k: 0.3 }),
  },
};
function soloMano(p, k) { return { [k]: p[k] }; }
function expresionBase(n) { return EXPRESIONES[n]; }
// las aprobadas que usan los planos, y Nico recién pegado al marco (p279: empieza por los cordones)
Object.assign(GUION_POSES.nico, { saludo: POSES_NICO.saludo, senala: POSES_NICO.senala, jarras: POSES_NICO.jarras, linterna: POSES_NICO.linterna, atrapado: { ...GUION_POSES.nico.marco_rodillas, pintura: 0.08 } });
Object.assign(GUION_POSES.ramiro, { ordena: POSES_RAMIRO.ordena, jarras: POSES_RAMIRO.jarras, alto: POSES_RAMIRO.alto, saluda: POSES_RAMIRO.saluda });
// planos de detalle: solo la mano. Nombre del plano -> tipo de <Mano>
export const DETALLE_MANO = { nico: { sostiene: 'agarrar', foto: 'agarrar', cuna: 'pinza', recoge: 'pinza', amarrado: 'pinza', deja_taza: 'agarrar', palma_abierta: 'palma', muestra_resta: 'sostener', aparta: 'alcanza', abre_mano: 'abierta' }, ramiro: { llaves: 'agarrar', manos_vacias: 'abierta', senala_numero: 'senalar', toma_moneda: 'pinza', toca: 'senalar' }, ramiro_joven: { mete_boleto: 'pinza' } };
GUION_POSES.ramiro_joven = Object.fromEntries(['reposo', 'sentado_silla', 'del_brazo', 'levanta', 'camina'].map((k) => [k, { ...GUION_POSES.ramiro[k], joven: true }]));
// nombre de PLANOS.md -> nombre en POSES_EXTRA (las que ya existían)
export const EQUIVALE = { nico: { empuja: 'empuja', agachado: 'agachado', sentado_suelo: 'sentadoSuelo', sentado_silla: 'sentadoSilla', marco_brazo_estira: 'estirado' }, ramiro: { gorra_mano: 'gorraPecho', risa_doblado: 'carcajada', sentado_silla: 'sentadoSilla', sentado_suelo: 'sentadoSuelo', empuja: 'empuja' }, manolo: { palma: 'palma', sentado_silla: 'sentadoSilla', sentado_suelo: 'sentadoSuelo', en_marco: 'marco', en_marco_senala: 'marco', senala: 'senala' } };
// poses del guion o de las hojas, reflejada si hace falta. Devuelve undefined si no existe.
export const espejoProps = (p) => { const c = p.cabeza || {}, md = p.mirada; return { ...p, giro: -(p.giro || 0), pose: reflejar({ izq: {}, der: {}, piernaIzq: {}, piernaDer: {}, ...p.pose }), cabeza: { ...c, giro: -(c.giro ?? p.giro ?? 0), ladeo: -(c.ladeo || 0), x: -(c.x || 0) }, ...(md ? { mirada: [-md[0], md[1]] } : {}), objetoIzq: p.objetoDer, objetoDer: p.objetoIzq }; };
export const poseGuion = (quien, nombre, { izquierda = false } = {}) => { const p = GUION_POSES[quien]?.[nombre]; return p && izquierda ? espejoProps(p) : p; };
