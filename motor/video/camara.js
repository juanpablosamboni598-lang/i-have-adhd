// Cámara: qué decorado, qué luz, qué encuadre y cómo se mueve.
import { cam, encuadra, proyecta, MUNDO } from '../fondos/mundo.js';
import { lim, lerp, suave, onda, tramo } from './curvas.js';
import { sacudon } from './fx.jsx';
const LADO = { V5: 1, R5: 1, D4: 1, O3: 1, C4: 1 }, SUST = { retratos_fria: 'vestibulo_noche', apagon: 'vestibulo_unica' };
/** Nombre real de la cámara horneada, luz que tiene y brillo */
export const resuelve = (p, cam0, luz0) => { const c = cam0 || p.camara, l = luz0 || p.luz; const pint = c === 'R4' && p.personajes.find((q) => /mujer_sombrero|senor_retrato/.test(q.quien)); let id = pint ? (pint.quien === 'mujer_sombrero' ? 'R4m' : 'R4b') : c === 'C3' ? 'C1' : LADO[c] ? c + (p.lado === 'der' ? 'd' : 'i') : c, zoom = 1; if (id === 'V7' && p.objetivo === 'reloj' && !cam0) id = l === 'vestibulo_noche' || l === 'retratos_fria' ? 'V3' : 'V1'; if (id === 'V7' && p.objetivo === 'placa_regla' && !cam0) id = 'V3'; const L = cam(id).luces, luz = L[l] ? l : L[SUST[l]] ? SUST[l] : Object.keys(L)[0]; return { id, luz, zoom, brillo: l === 'apagon' && luz !== 'apagon' ? 0.6 : 1 }; };
const INSERTO = { contador: ['contador', 980], letrero: ['letrero', 1240], reloj: ['reloj', 640], placa_regla: ['placa_regla', 700], ranura: ['urna', 420], numero_pata: ['numero_pata', 600], telefono: ['telefono', 700] };
/** Encuadre de reposo: { zoom, cx, cy }. En los insertos, el objeto llena el cuadro */
export const encuadre = (p, id) => { const c = cam(id), q = INSERTO[p.objetivo]; if (q && MUNDO[c.lugar].anclas[q[0]]?.length > 1 && ['V7', 'V8', 'C3', 'D6', 'O4'].includes(p.camara)) return { ...encuadra(id, q[0], q[1]), nitido: [q[0]], inserto: true }; return { zoom: 1, cx: c.w / 2, cy: c.h / 2 }; };
const TAM = { V5: 7, R5: 7, D4: 7, O3: 7, C4: 7, B3: 6, V4: 4.5, R3: 2.5, O2: 3, D7: 3, C2: 3, V8: 6, R8: 4, D6: 5, B4: 3, O4: 0 };
export const borroso = (p, enc) => (enc.inserto ? 5 / Math.max(1, enc.zoom * 0.8) : TAM[p.camara] || 0);
// Medido contra la referencia: el cuadro entero tiene que moverse más de lo que dicen los % del plano; si no, se ve quieto
const GANA = 1.55, PX = (c) => 1500 / c.f;
/** Movimiento del plano en el cuadro f. centro = [x, y] hacia donde empuja. Arranca y frena suave; nunca queda clavada */
export const mueve = (p, f, { enc, id, centro, tipo = p.movimiento.tipo, cantidad = p.movimiento.cantidad, rot = p.movimiento.inclinacion_grados || 0, golpeEn }) => {
  const c = cam(id), n = p.n, u = lim(f / Math.max(1, n - 1)), e = 0.35 * u + 0.65 * suave(u), dur = n / 30, t = p.f0 / 30 + f / 30, W = c.w, H = c.h, D = c.foco, calma = p.silencio_marcado ? 0.3 : 1, arco = (p.i % 2 ? 1 : -1) * 0.075 * (e - 0.5) * Math.min(1.3, dur / 2) * PX(c) * calma, dv = [onda(t / 1.5, p.i) * 0.026 * PX(c) * calma + arco, onda(t / 1.9, p.i + 50) * 0.016 * PX(c) * calma];
  let z = enc.zoom, cx = enc.cx, cy = enc.cy, m = { x: dv[0] * (D / 4), y: dv[1] * (D / 4), z: 0 }, r = rot + onda(t / 2.6, p.i + 90) * 0.28 * calma, k = 0, cen = centro || [W / 2, H * 0.46];
  if (tipo === 'empuje' || tipo === 'retroceso') { const T = Math.min(0.32, (cantidad / 100) * GANA * dur), a = T * (tipo === 'empuje' ? e : 1 - e), zp = enc.inserto ? 0 : Math.min(0.5, D * (1 - 1 / (1 + a * 0.55))); m.z = zp; z *= (1 + a) / (D / (D - zp)); k = a; }
  else if (tipo === 'travelling' || tipo === 'paneo') { const d = Math.sign(cantidad) || 1, T = Math.min(1, (Math.abs(cantidad) / 100) * dur * 8); z *= 1.09; const s = (e - 0.5) * d * T; m.x += tipo === 'travelling' ? s * 0.3 * Math.min(1, D / 4) : 0; cx += s * W * 0.13; }
  else { m.z = 0.05 * e * (D / 4); z *= 1 + 0.022 * e * dur * calma; }
  if (r) z *= 1 + Math.abs(r) * 0.021; if (k) { cx += (cen[0] - cx) * k * 0.9; cy += (cen[1] - cy) * k * 0.9; }
  if (tipo === 'temblor') { const [a, b] = sacudon(f - (golpeEn ?? 0), cantidad, 16); cx += a; cy += b; z *= 1.02; }
  const mx = (c.margen * W) / 2 - W / 2 / z - 4, my = (c.margen * H) / 2 - H / 2 / z - 4; cx = lim(cx, W / 2 - Math.max(0, mx), W / 2 + Math.max(0, mx)); cy = lim(cy, H / 2 - Math.max(0, my), H / 2 + Math.max(0, my)); return { ...m, zoom: z, cx, cy, rot: r };
};
/** Dónde queda en el cuadro un punto [x, y, z] del mundo con ese movimiento */
export const enCuadro = (id, P, mov) => { const c = cam(id), q = proyecta(c, P, mov), a = ((mov.rot || 0) * Math.PI) / 180, x = (q.x - (mov.cx ?? c.w / 2)) * (mov.zoom || 1), y = (q.y - (mov.cy ?? c.h / 2)) * (mov.zoom || 1); return { x: c.w / 2 + x * Math.cos(a) - y * Math.sin(a), y: c.h / 2 + x * Math.sin(a) + y * Math.cos(a), pxm: q.pxm * (mov.zoom || 1), z: q.z }; };
export const ancla = (id, n) => { const P = MUNDO[cam(id).lugar].anclas[n]; return P && [0, 1, 2].map((i) => P.reduce((a, p) => a + p[i], 0) / P.length); };
