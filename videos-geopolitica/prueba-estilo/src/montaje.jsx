// Montaje animado de la prueba. Los cortes y las palabras salen de tiempos.json (audio.py los mide en la voz real).
// Personajes en poses cada 2 cuadros (`dos`); cámara, luz y párpados a 30 fps.
import React from 'react';
import { useCurrentFrame } from 'remotion';
import T from './tiempos.json';
import { P1, P2, P3, P4, P5, P6, P7, P8 } from './planos';
const { cortes: C, w, golpe, asoma: A, fin, boca } = T;
const lim = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ir = (f, a, b) => lim((f - a) / Math.max(1, b - a));            // 0…1 lineal entre dos cuadros
const suave = (t) => t * t * (3 - 2 * t), frena = (t) => 1 - (1 - t) ** 3;
const dos = (f) => Math.floor(f / 2) * 2;
const lista = (f, a, L, fuera = L[L.length - 1]) => (f < a ? L[0] : f - a < L.length ? L[f - a] : fuera);
const rebote = (k) => (k < 0 ? 1 : [1.06, 1.12, 1.1, 1.05, 0.98, 0.99][k] ?? 1);

// P1: la lámpara falla dos veces; en cada apagón Manolo aparece más cerca. La cabeza se ladea despacio, sin parar.
// Dos caídas limpias, sin rebote: más de 3 destellos por segundo puede dañar a personas fotosensibles.
const FALLOS = [[7, [0.3, 0.1, 0.1, 0.1, 0.5, 1]], [17, [0.3, 0.1, 0.1, 0.1, 0.1, 0.5, 1]]];
const p1 = (f, n) => {
  let foco = 1; for (const [a, L] of FALLOS) if (f >= a && f < a + L.length) foco = L[f - a];
  const pasos = f < FALLOS[0][0] + 1 ? 0 : f < FALLOS[1][0] + 1 ? 0.4 : 1;
  return { zoom: 1 + 0.06 * ir(f, 0, n), foco, avance: pasos, giroCabeza: -1 - 15 * suave(ir(f, 0, n + 4)) };
};
// P2: solo los ojos; al decir "mueve" se congela todo menos él.
const p2 = (f, n) => { const k = w.mueve - C.P2, ap = ir(f, k, k + 4);
  const m = f < 6 ? [0, -3] : f < 14 ? [10, -3] : f < k ? [-10, -3] : [0, -5];
  return { mirada: m, apagado: ap, deriva: -1.1 * Math.min(f, k + 2) - 26, zoom: 1 + 0.035 * ir(f, 0, n), giroCabeza: f < 14 ? 0 : -1.5, sube: f >= k && f < k + 4 ? -8 : 0 };
};
const p3 = (f, n) => { const k = w.diez - C.P3, t = frena(ir(f, k - 15, k + 1));
  return { cinta: frena(ir(f, 0, 12)), metros: 10 * t, rebote: rebote(f - k - 1), zoom: 1 + 0.04 * ir(f, 0, n), respira: 3 * Math.sin(dos(f) * 0.16), giroNico: 1.2 * Math.sin(dos(f) * 0.09), deriva: 0 };
};
const p4 = (f, n) => { const a = w.parpadeaste - C.P4 + 6, b = Math.max(w.veces - C.P4, n - 11);
  const c = f < b ? lista(f, a, [0.12, 0.55, 0.95, 1, 1, 0.8, 0.4, 0.2], 0.13) : lista(f, b, [0.3, 0.6, 0.86, 0.98, 1]);
  const visto = f >= a + 3; return { cierre: c, distancia: visto ? 5 : 10, metros: 10 - 5 * ir(f, a + 1, a + 6), rebote: rebote(f - a - 6), pose: visto ? 'acecha' : 'normal', giroCabeza: visto ? 9 : 0 };
};
const p5 = (f, n) => { const k = Math.max(5, w.uno - C.P5); return { cierre: lista(f, 0, [0.86, 0.35, -0.15, -0.45], -1), metros: 5 - 4 * suave(ir(f, 1, k)), rebote: rebote(f - k), zoom: 1 + 0.06 * ir(f, 0, n) }; };
const p6 = (f, n) => { const cae = n - 6, fz = ir(f, 4, cae), g = dos(f), s = (g / 2) % 2 ? 1 : -1;
  const base = 0.07 + 0.045 * fz + 0.022 * fz * Math.sin(g * 0.55); const gota = ir(f, 12, n + 6);
  return { rojez: suave(ir(f, 0, 16)), tiembla: s * (2 + 3 * fz), caida: f < cae ? base : 0.115 + 0.885 * [0.04, 0.2, 0.5, 0.82, 1, 1][f - cae], lagrima: 1.5 * gota * gota, zoom: 1 + 0.05 * ir(f, 0, n) };
};
const p7 = (f) => ({ cierre: lista(f, 0, [1, 0.88, 0.62, 0.4, 0.26], 0.2) });
const p8 = (f) => { const a = A - golpe, g = dos(f), abre = boca[Math.min(boca.length - 1, g)] ?? 0; const baja = suave(ir(g, a + 7, a + 13));
  return { destello: [0.6, 0.4, 0.2][f] ?? 0, anillo: f < 6 ? (f + 1) / 6 : 0, zoom: f < 8 ? 1.045 - 0.045 * frena(f / 8) : 1 + 0.03 * ir(f, 8, fin - golpe),
    yRamiro: lista(g / 2, 0, [26, -8, -3, 0], 0) - abre * 3, bocaRamiro: abre > 0.35 ? 'abierta' : 'normal', giroRamiro: f < a + 7 ? -3 + 4 * abre * (g % 8 < 4 ? 1 : 0.4) : -4,
    ang: -36 + (f < 8 ? 6 - f * 0.75 : 1.4 * Math.sin(g * 0.22)), polvo: 1 + f * 0.9, parpadeoRamiro: f >= 20 && f < 23 ? 1 : 0,
    yNico: lista(g / 2, 0, [-14, -34, -20, 0, 5], 0), giroNico: f < a + 13 ? 2 : -4, parpadeoNico: lista(f, 13, [0, 0.6, 1, 1, 0.5, 0], 0),
    asoma: frena(ir(f, a - 1, a + 4)), ramiroTarde: f >= a + 7, nicoTarde: f >= a + 15, bocaNico: f < 10 ? undefined : 'triste', brazo: baja,
    miradaNico: f < a + 11 ? [8, -9] : f < a + 15 ? [0, 0] : [-12, 0] };
};
const PL = [['P1', P1, p1], ['P2', P2, p2], ['P3', P3, p3], ['P4', P4, p4], ['P5', P5, p5], ['P6', P6, p6], ['P7', P7, p7], ['P8', P8, p8]].map(([id, Plano, est], i, L) => ({ id, Plano, est, a: C[id], b: i + 1 < L.length ? C[L[i + 1][0]] : fin }));
export const DURACION = fin;
export const Prueba = () => { const f = useCurrentFrame(); const { Plano, est, a, b } = PL.find((p) => f < p.b) || PL[PL.length - 1]; return <Plano {...est(f - a, b - a)} />; };
