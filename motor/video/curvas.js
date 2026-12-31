// Curvas de movimiento, en cuadros. Todo es función del cuadro: mismo cuadro, mismo dibujo.
export const lim = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const suave = (u) => { const x = lim(u); return x * x * (3 - 2 * x); };
export const sale = (u) => 1 - (1 - lim(u)) ** 3;      // arranca rápido, frena
export const entra = (u) => lim(u) ** 3;                // arranca lento, acelera
export const tramo = (f, a, b, c = suave) => c((f - a) / Math.max(1e-6, b - a)); // 0 antes de a, 1 después de b
/** Gesto completo: anticipa `anti` cuadros hacia atrás, llega en `dur`, se pasa `pasa` y se asienta. f = cuadros desde el arranque. Va de 0 a 1 (con −0,08 y 1+pasa) */
export const golpe = (f, { anti = 3, dur = 5, pasa = 0.1, asienta = 9, atras = 0.09 } = {}) => {
  if (f <= -anti) return 0; if (f < 0) return -atras * Math.sin(((f + anti) / anti) * Math.PI * 0.5);
  if (f < dur) { const u = f / dur, e = u < 0.5 ? 2 * u * u : 1 - 2 * (1 - u) * (1 - u); return lerp(-atras, 1 + pasa, anti ? e : sale(u) * (1 + 0)); }
  const s = f - dur; return 1 + pasa * Math.cos((s / asienta) * Math.PI * 1.5) * Math.exp((-3 * s) / asienta);
};
/** Rebote que decae: 1 en f = 0 y luego oscila hasta 0 */
export const rebote = (f, dur = 10, ondas = 2) => (f < 0 || f > dur ? 0 : Math.cos((f / dur) * Math.PI * 2 * ondas) * (1 - f / dur) ** 2);
/** Pico: sube en `a` cuadros y baja en `b` */
export const pico = (f, a = 2, b = 6) => (f <= -a || f >= b ? 0 : f < 0 ? suave((f + a) / a) : 1 - suave(f / b));
export const azar = (i, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7 + 74.7) * 43758.5453; return v - Math.floor(v); };
export const onda = (t, s = 0) => { const i = Math.floor(t), u = t - i, a = azar(i, s) * 2 - 1, b = azar(i + 1, s) * 2 - 1; return lerp(a, b, suave(u)); }; // ruido suave −1…1
/** Mezcla de números, listas y objetos que admite t < 0 y t > 1 (anticipación y rebote). Lo que no es número cambia a la mitad */
const NEUTRO = { voltea: false, delante: false, pliega: false, mano: 0, esc: [1, 1] };
export const mezX = (a, b, t) => { if (b === undefined) return a; if (a === undefined) return b; if (t === 0) return a; if (t === 1) return b;
  if (typeof a === 'number' && typeof b === 'number') return a + (b - a) * t; if (Array.isArray(a) && Array.isArray(b)) return a.map((v, i) => mezX(v, b[i], t));
  if (a && b && typeof a === 'object' && typeof b === 'object' && !a.$$typeof && !b.$$typeof) { const o = {}; for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) o[k] = mezX(k in a ? a[k] : NEUTRO[k], k in b ? b[k] : NEUTRO[k], t); return o; }
  return t < 0.5 ? a : b; };
