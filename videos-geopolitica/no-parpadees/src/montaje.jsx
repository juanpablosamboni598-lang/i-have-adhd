// Montaje animado. Cortes, palabras y golpe salen de tiempos.json (audio.py): nada depende de un segundo fijo.
// Como en la prueba 3: anticipación de 2 cuadros, gesto de 3–5 que se clava, pausa; todo a 30 por segundo y las bocas a saltos.
// En cada estado, f = cuadro dentro del plano, n = lo que dura, k('palabra') = cuadro en que se dice.
import React from 'react';
import { AbsoluteFill, useCurrentFrame, Easing } from 'remotion';
import T from './tiempos.json';
import { N2b, N3, N5b, N6a, N6n, N6m, N7, N8, N10, N11, N13a, N13b, N14, N15, N16, N17 } from './planos';
import { P1, P2, P3, P4, P5, P6 } from '../../prueba-estilo/src/planos';
const { cortes: C, w, boca, fin } = T;
const lim = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), ir = (f, a, d) => lim((f - a) / Math.max(1, d));
const curva = (f, a, d) => Easing.bezier(0.65, 0, 0.2, 1)(ir(f, a, d)), peso = (f, a, d) => Easing.bezier(0.42, -0.12, 0.2, 1.05)(ir(f, a, d)), llega = (f, a, d) => Easing.bezier(0.16, 0.9, 0.3, 1)(ir(f, a, d));
const muelle = (f, a, amp, hz = 2.6, k = 0.2) => (f < a ? 0 : amp * Math.exp(-(f - a) * k) * Math.cos(((f - a) / 30) * 2 * Math.PI * hz));
const onda = (f, s, fase = 0) => Math.sin((f / 30 / s) * 2 * Math.PI + fase), deriva = (f, v = 0.018) => 1 + (v * f) / 30;
const clave = (f, K) => { if (f <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) if (f <= K[i][0]) { const [a, x] = K[i - 1], [b, y] = K[i]; return x + (y - x) * Easing.inOut(Easing.quad)((f - a) / (b - a)); } return K[K.length - 1][1]; };
const gesto = (f, a, x, y, d = 4) => clave(f, [[a - 3, x], [a - 1, x - 0.09 * (y - x)], [a + d - 1, y + 0.07 * (y - x)], [a + d + 4, y]]);   // se carga, cruza, se pasa y se clava
const rebote = (f, a) => (f < a ? 1 : clave(f - a, [[0, 1], [3, 1.14], [8, 0.97], [13, 1]]));
const parpado = (f, a) => clave(f, [[a - 2, 0], [a, -0.03], [a + 4, 1], [a + 6, 1], [a + 11, -0.03], [a + 15, 0]]);        // vista desde dentro
const pestaneo = (f, a, q = 1) => clave(f, [[a, 0], [a + 2, 1], [a + 2 + q, 1], [a + 6 + q, 0]]);                          // el de un personaje
const marco = (f, k) => (f < k ? 0 : [0.45, 0.95, 1.1, 1.03, 0.99][f - k] ?? 1);
const abre = (id, f) => boca[id]?.[Math.floor(f / 2) * 2] ?? 0;

// 1 · el de la prueba aprobada. También son los últimos cuadros (f < 0): el final empalma con el principio.
const e1 = (f) => { const v = peso(f, 6, 9), cae = 14;
  return { zoom: 1.03 * deriva(f, 0.02) + 0.13 * curva(f, 8, 13), dy: -24 * curva(f, 8, 13), foco: clave(f, [[-7, 0.08], [-2, 1], [6, 1], [8, 0.1], [11, 0.1], [13, 1]]), avance: 0.12 * ir(f, -7, 14) + 0.88 * v,
    manos: clave(f, [[-7, 0.1], [0, 0], [6, -0.3], [11, -0.42], [cae, 1.07], [cae + 3, 0.97], [cae + 7, 1]]), giroCabeza: 7 - 0.12 * f - 17 * peso(f, 6, 10), giroCuerpo: 1.5 - 3.5 * v,
    giroNico: 1.5 + clave(f, [[2, 0], [6, -4], [cae - 1, -4], [cae + 2, 6], [cae + 7, 3]]) + (f > cae + 4 ? 0.7 * onda(f, 0.13) : 0), hombros: clave(f, [[cae - 1, 0], [cae + 2, 1.12], [cae + 7, 0.92]]), gotas: f - cae, yNico: 3 * onda(f, 1.4) + clave(f, [[cae - 1, 0], [cae + 1, 44], [cae + 5, 24], [cae + 9, 30]]) }; };
// 2a · solo los ojos: a un lado, al otro y a cámara al decir "mueve". No parpadea: tiembla.
const e2a = (f, n, k) => { const m = k('mueve');
  return { apagado: 0, mirada: [clave(f, [[4, 0], [7, 12], [15, 12], [18, -12], [m - 5, -12], [m - 2, 0]]), clave(f, [[0, -3], [m - 5, -2], [m - 2, -5]])], deriva: -1.6 * f, manos: clave(f, [[0, 0], [m - 3, 0.35], [m + 2, 0.7], [n, 0.8]]) + 0.1 * onda(f, 1.1), zoom: 1.02 * deriva(f) + 0.1 * curva(f, m - 3, 12), dy: 8 * curva(f, m - 3, 12), dx: 7 * onda(f, 2.4) + 20 * curva(f, m - 3, 12),
    giroCabeza: clave(f, [[5, 0], [9, 4], [15, 3.6], [19, -4], [m - 5, -3.4], [m - 1, 1.5]]) + (f > m ? 0.4 * onda(f, 0.14) : 0), sube: 4 * onda(f, 1.2) + clave(f, [[m - 6, 0], [m - 4, 8], [m - 1, -14], [m + 2, -10]]) }; };
// 2b · congelado: Manolo cambia de pose en un corte seco al decir "mira"; Nico lo nota tarde.
const e2b = (f, n, k) => { const m = k('mira');
  return { pose: f >= m ? 1 : 0, apagado: marco(f, 0), zoom: 1.02 * deriva(f, 0.02) + (f >= m ? 0.055 + muelle(f, m, 0.03, 2.6, 0.3) : 0), dx: 14 - 0.5 * f, mirada: [clave(f, [[0, -10], [8, -12], [m + 7, -12], [m + 10, 11]]), -3], vuelta: -1, giroCabeza: 1.5 * onda(f, 1.7) + clave(f, [[m + 6, 0], [m + 8, -1.5], [m + 11, 3]]) }; };
// 3a · la reja cae y rebota, el candado se cierra, Nico se agarra y al decir "con él" entra Manolo.
const e3a = (f, n, k) => { const L = k('encerrado') + 9, m = k('con');
  return { reja: f < L ? 0.06 + 0.94 * ir(f, L - 9, 9) ** 2.2 : 1 - clave(f, [[L, 0], [L + 2, 0.045], [L + 5, 0], [L + 6, 0.012], [L + 8, 0]]), candado: ir(f, L + 1, 8), manos: gesto(f, L + 3, 0, 1, 4), asoma: clave(f, [[m, 0], [m + 6, 1.05], [m + 10, 1]]), giroManolo: muelle(f, m + 6, 9, 2.4, 0.16), giroNico: clave(f, [[0, -3], [L - 1, 5], [L + 2, -8], [L + 7, 0]]) + 0.8 * onda(f, 0.16),
    zoom: 1.02 * deriva(f, 0.03) + 0.05 * curva(f, m - 2, 12), dy: muelle(f, L, 9, 6, 0.4), dx: 10 - 0.5 * f }; };
// 3b · latigazo del reloj (las 3:00) a la pizarra ("ABRIMOS 9:00")
const e3b = (f, n, k) => { const m = k('abran') - 3, t = clave(f, [[m - 2, 0], [m, -0.03], [m + 5, 1.03], [m + 9, 1]]); return { zoom: 1.98 + 0.05 * ir(f, 0, n), dx: 270 - 630 * t, dy: 640 + 30 * t, giroManolo: muelle(f, m + 5, 5, 2, 0.12) + 4 * ir(f, m + 6, 14) }; };
// 4 · la cinta corre por el suelo y el número se escribe a tiza al decir "diez"
const e4 = (f, n, k) => { const t0 = Math.max(2, k('diez') - 14), q = t0 + 20, e = curva(f, q - 3, 15);
  return { apagado: 0, cinta: 1 - (1 - ir(f, t0 - 2, 14)) ** 3, metros: 10 * clave(f, [[t0, 0], [t0 + 9, 1.05], [t0 + 13, 0.985], [t0 + 17, 1]]), escrito: ir(f, t0, 20), rebote: rebote(f, q), zoom: 1.02 * deriva(f, 0.02) + 0.15 * e, dy: -16 * (1 - curva(f, 0, 18)) + 26 * e, dx: 10 - 26 * e, deriva: -0.5 * f,
    respira: 3 * onda(f, 1.3) + clave(f, [[q - 3, 0], [q - 1, 7], [q + 3, -9], [q + 8, -4]]), giroNico: gesto(f, t0 + 1, 0, 7) + gesto(f, q, 0, -13) }; };
// 5a · dentro del ojo: dos parpadeos y Manolo salta de 10 a 9 y a 8 m
const LEVE = [[[-86, 150], [-150, 240], [-120, 350]], [[86, 150], [112, 280], [104, 398]]];
const e5a = (f, n, k) => { const a = Math.max(6, k('parpadeas')), b = k('quince') + 2, p = f >= b + 5 ? 2 : f >= a + 5 ? 1 : 0, s = f - (p === 2 ? b : a) - 5, d = 10 - p;
  return { distancia: d, luz: d, numero: d, metros: p ? d + 1 - llega(s, 0, 9) : 10, escrito: p ? ir(s, 1, 11) : 1, rebote: p ? rebote(s, 12) : 1, cierre: Math.max(parpado(f, a), parpado(f, b)) + 0.012 * onda(f, 0.4), apagado: 0, pose: [[[[-86, 150], [-104, 280], [-100, 400]], [[86, 150], [104, 280], [100, 400]]], LEVE, 'acecha'][p],
    giroCabeza: p ? [0, -7, 9][p] + muelle(s, 2, 12, 2.4, 0.15) : 0, giro: p ? muelle(s, 2, -5, 2.4, 0.15) : 0, zoom: (1.03 + 0.07 * p) * deriva(p ? s : f, 0.022) + (p === 2 ? 0.1 * curva(s, 18, 22) : 0), dx: 9 * onda(f, 3.2), dy: p === 2 ? -28 + 330 * (0.12 * curva(s, 18, 22) + 0.0008 * s) : -14 * p + 4 * onda(f, 1.5) }; };
// 5b · la cuenta a tiza, la raya y el trago
const e5b = (f, n) => { const g = n - 10; return { apagado: marco(f, 0), escrito: ir(f, 2, 21), subraya: ir(f, 23, 5), traga: ir(f, g, 9), mirada: [clave(f, [[2, -9], [12, 9], [14, -8], [23, 8], [26, 0]]), clave(f, [[0, -11], [g - 2, -11], [g, -2]])], zoom: 1.0 + 0.012 * f / 30 + 0.05 * curva(f, 21, 12), dy: 3 * onda(f, 1.2), dx: 5 - 0.25 * f }; };
// 6a · mira abajo, parpadea y sube la ceja con la mano en la barbilla
const e6a = (f, n, k) => { const g = k('algo') - 2; return { idea: gesto(f, g, 0, 1, 5), parpadeo: clave(f, [[10, 0], [12, 1], [13, 1], [16, 0], [g - 3, 0], [g - 1, 1], [g + 2, 1], [g + 5, 0]]), mirada: f < g ? [clave(f, [[0, -8], [18, -8], [22, 6]]), 5] : [clave(f, [[g + 8, 9], [g + 11, -9], [g + 17, -9], [g + 19, 0]]), clave(f, [[g + 6, -7], [g + 18, -4], [g + 20, 0]])], giroCabeza: 1.4 * onda(f, 1.4), zoom: 1.0 * deriva(f, 0.02) + 0.06 * curva(f, g - 1, 10), dy: 4 * onda(f, 1.3) + clave(f, [[g - 3, 0], [g - 1, 10], [g + 3, -12], [g + 8, -6]]), dx: 6 - 0.2 * f }; };
// 6b y 6c · un ojo y luego el otro
const e6b = (f, n, k) => { const g = k('ojo'); return { izq: lim(gesto(f, g, 0, 1, 3)), der: 0, orgullo: 0, zoom: 1.02 * deriva(f, 0.02) + 0.05 * curva(f, g, 8), dy: 3 * onda(f, 1.2) + clave(f, [[g - 3, 0], [g - 1, -8], [g + 2, 9], [g + 6, 3]]), dx: -4 }; };
const e6c = (f, n, k) => { const g = k('otro'), d = lim(gesto(f, g, 0, 1, 3)); return { izq: 1 - d, der: d, orgullo: 0, zoom: 1.06 * deriva(f, 0.02), dy: 3 * onda(f, 1.2) + clave(f, [[g - 3, 3], [g - 1, -8], [g + 2, 9], [g + 6, 3]]), dx: 6 * onda(f, 2) }; };
// contraplano: se tapa medio campo y Manolo, con el pie en el aire, solo se balancea hasta quedarse tieso
const contra = (ojo) => (f) => ({ ojo, tapa: clave(f, [[0, 0.35], [3, 1], [5, 0.97], [8, 1]]), cierre: clave(f, [[0, 0.12], [4, -0.03], [7, 0]]) + 0.01 * onda(f, 0.5), giro: muelle(f, 0, 5 * ojo, 2.6, 0.17), giroCabeza: muelle(f, 0, -8, 2.6, 0.17), distancia: 8, zoom: 1.0 + 0.0022 * f, dx: 0.4 * f * ojo });
// 7 · entra la viñeta y alterna los guiños con ritmo; arriba no se mueve nadie
const e7 = (f) => { const P = 9, a = f - 8, i = Math.floor(a / P), u = a < 0 ? 0 : ir(a - i * P, 0, 3), par = i % 2 === 0, d = a < 0 ? 1 : par ? 1 - u : u; return { izq: a < 0 ? 0 : 1 - d, der: a < 0 ? clave(f, [[2, 0], [5, 1]]) : d, abre: clave(f, [[0, 0.25], [5, 1.03], [9, 1]]), metros: 8, rebote: rebote(f, 7), zoom: 1 + 0.0009 * f, dx: 4 * onda(f, 2.5), dy: 0 }; };
// 8 · la motita baja, se posa al decir "pica" y la nariz tiembla
const e8 = (f, n, k) => { const p = k('pica'), z = k('nariz'); return { mota: ir(f, -4, p + 4), bizco: clave(f, [[2, 0.1], [p, 1]]), pica: clave(f, [[p, 0], [p + 3, 1.15], [p + 8, 0.9]]), tiembla: f < p ? 0 : (1.2 + 1.8 * ir(f, z - 2, 6)) * onda(f, 0.12) * (0.55 + 0.45 * onda(f, 0.5)), aguanta: clave(f, [[n - 7, 0], [n - 2, 0.6]]), zoom: 1.0 * deriva(f, 0.03) + 0.04 * curva(f, z, 12), dy: muelle(f, p, 10, 4, 0.3), dx: 5 * onda(f, 2) }; };
// 9 · los dos diminutos aguantan el párpado, dos veces cede y al decir "cerrados" pierden
const e9 = (f, n, k) => { const cae = Math.min(n - 6, k('cerrados') + 11), sube = 9, otra = Math.round(cae * 0.58), fu = clave(f, [[0, 0.2], [sube - 2, 0], [sube + 2, 1], [otra - 5, 0.8], [otra, 0.1], [otra + 4, 1], [cae - 4, 1], [cae, 0]]);
  return { rojez: 0.55 + 0.45 * ir(f, 0, cae), tiembla: (1 + 3 * fu) * onda(f, 0.15), caida: f < cae ? clave(f, [[0, 0.12], [sube - 2, 0.23], [sube + 2, 0.045], [otra - 6, 0.075], [otra, 0.29], [otra + 4, 0.05], [cae - 5, 0.09], [cae, 0.17]]) + 0.006 * onda(f, 0.13) : clave(f, [[cae, 0.17], [cae + 4, 1.0]]), lagrima: 1.4 * ir(f, 6, n - 6) ** 2, zoom: 1.02 * deriva(f, 0.02) + 0.05 * curva(f, 2, 14) + 0.05 * curva(f, otra, 14), dy: clave(f, [[sube - 2, 0], [sube + 2, -12], [otra, 6], [otra + 4, -10], [cae, -4], [cae + 4, 26], [cae + 7, 16]]), esfuerzo: fu, sudor: f - sube - 1 }; };
const e10 = (f, n) => ({ aire: ir(f, 0, n) });
// 10b · coge aire en 10 cuadros y se queda quieto del todo (a propósito) hasta el golpe
const e10b = (g) => { const f = Math.min(g, 11); return { mota: 1, pica: 1, aguanta: clave(f, [[0, 0.25], [2, 0.05], [8, 0.62], [11, 0.5]]), tiembla: clave(f, [[0, 2], [3, -2], [6, 1.5], [9, 0]]), zoom: clave(f, [[0, 1], [2, 0.985], [8, 1.075], [11, 1.06]]), dy: clave(f, [[0, 0], [2, 14], [8, -30], [11, -24]]) }; };
// 11 · ¡achís! el golpe ya está dado en el primer cuadro
const e11 = (f, n) => ({ golpe: clave(f, [[0, 0.62], [2, 1.1], [6, 0.97], [10, 1]]), soplo: 0.12 + 0.88 * ir(f, 0, n - 1) ** 0.8, anillo: f < 6 ? (f + 1) / 7 : 0, destello: [0.45, 0.3, 0.15][f] ?? 0, zoom: clave(f, [[0, 1.16], [3, 1.03], [6, 1.045]]) + 0.0012 * f, dy: clave(f, [[0, -30], [2, 26], [7, 0]]) + 3 * onda(f, 0.8), dx: muelle(f, 0, 9, 3, 0.25) });
// 12 · se abre el ojo y Manolo ya está encima
const e12 = (f) => { const g = 3; return { cierre: clave(f, [[0, 1], [1, 0.9], [4, -0.15], [6, -0.5]]), apagado: 0, metros: 8 - 7 * llega(f, g, 8), escrito: ir(f, g, 10), rebote: rebote(f, g + 11), zoom: clave(f, [[0, 0.86], [g, 1.2], [g + 3, 1.115], [g + 6, 1.13]]) + 0.045 * ir(f, g + 6, 34), dy: clave(f, [[0, 0], [g, 58], [g + 4, 44]]), dx: muelle(f, g, 9, 7, 0.4) + 6 * ir(f, g + 6, 34), giro: muelle(f, g, -4, 2.8, 0.3), sube: muelle(f, g, -34, 2.8, 0.32), giroCabeza: -8 + muelle(f, g, 15, 2.6, 0.27) + 5 * curva(f, g + 20, 14) }; };
// 13a · la mano sube despacio, Nico se encoge y cierra los ojos; pausa; al decir "y te da" baja de golpe… con un pañuelo
const e13a = (f, n, k) => { const a = k('levanta') - 2, z = k('mano') + 14, t = k('te'), of = clave(f, [[t - 3, 0], [t - 1, 0], [t + 3, 1.05], [t + 7, 1]]), sube = curva(f, a, z - a);
  return { mano: sube + (f > z && f < t ? 0.03 * onda(f - z, 0.9) : 0), encoge: clave(f, [[0, 0.2], [a + 6, 0.35], [z, 1], [z + 5, 1.12]]), ofrece: lim(of, 0, 1.05), calma: clave(f, [[t + 4, 0], [t + 7, 1.04], [t + 10, 1]]), parpadeo: clave(f, [[z - 4, 0], [z - 1, 1], [t + 5, 1], [t + 8, 0]]), ladea: 0, ondea: f > t ? muelle(f, t + 1, 1, 1.9, 0.12) : 0,
    giroNico: (f < t ? (0.5 + sube) * onda(f, 0.14) : 0) + muelle(f, t + 5, 4, 2, 0.2), zoom: 1.0 + 0.0004 * f + 0.03 * sube, dx: 8 + 3 * onda(f, 3), dy: -8 * sube + 6 * curva(f, t - 1, 8) }; };
// 13b · el pañuelo solo, medio segundo; Manolo ladea la cabeza y Nico lo coge
const e13b = (f, n) => { const g = n - 13; return { ofrece: clave(f, [[0, 0.55], [4, 1.05], [8, 1]]), ondea: muelle(f, 3, 0.9, 1.6, 0.11) + 0.12 * onda(f, 1.5), ladea: gesto(f, 13, 0, 1, 5), coge: lim(gesto(f, g, 0, 1, 5), 0, 1.06), giroNico: clave(f, [[0, -3], [10, 0], [14, 4], [g, 4], [g + 5, -2]]) + 0.7 * onda(f, 1.1), zoom: 1.0 + 0.0014 * f + 0.045 * curva(f, 8, 16), dy: 4 * onda(f, 1.4), dx: 3 * onda(f, 2.2) }; };
// 13c · se miran: Nico, perplejo, parpadea dos veces con el pañuelo cogido
const e13c = (f) => ({ mano: 1, encoge: 0, ofrece: 1, calma: 1, coge: 1, ladea: gesto(f, 12, 1, 0.35, 5), ondea: 0.2 * onda(f, 1.4) + muelle(f, 0, 0.35, 1.8, 0.12), parpadeo: Math.max(pestaneo(f, 5), pestaneo(f, 12)), giroNico: clave(f, [[2, 0], [6, 3], [13, 3], [17, -3]]) + 0.5 * onda(f, 1.2), zoom: 1.03 + 0.0012 * f, dx: 8, dy: -6 });
// 14 · se enciende la luz y es de día
const e14 = (f, n, k) => { const m = k('manolo'), h = abre('14', f), habla = ir(f, 5, 4) * (1 - ir(f, n - 6, 5));
  return { foco: clave(f, [[0, 0.72], [2, 1]]), destello: [0.35, 0.18][f] ?? 0, bocaRamiro: h > 0.35 ? 'abierta' : 'normal', giroRamiro: clave(f, [[3, 2], [6, -5], [16, -4], [19, 4], [m - 3, 3], [m + 1, -7], [m + 8, -5]]) + 1.2 * habla * onda(f, 0.4), planR: clave(f, [[0, 2], [5, -3], [11, -1.5], [m - 3, -1.5], [m + 1, 2.5], [m + 6, 1.5]]), qR: muelle(f, 0, 0.04, 2.3, 0.2), parpadeoRamiro: pestaneo(f, 20),
    miradaNico: [clave(f, [[5, 2], [8, 11], [m + 2, 11], [m + 4, 4], [m + 12, 4]]), 0], parpadeoNico: clave(f, [[0, 1], [4, 1], [7, 0], [m, 0], [m + 2, 1], [m + 3, 1], [m + 6, 0]]), giroNico: clave(f, [[0, -4], [5, 5], [9, 3], [m + 2, 3], [m + 5, -3]]) + 0.6 * onda(f, 1.3), brazoNico2: 0.35 + 0.05 * onda(f, 1.2) + muelle(f, 0, 0.12, 2, 0.15), ondea: muelle(f, 0, 0.8, 1.7, 0.1) + 0.12 * onda(f, 1.4), qN: muelle(f, 0, 0.05, 2.4, 0.2), zoom: 1.02 + 0.06 * (1 - llega(f, 0, 12)) + 0.0009 * f + 0.05 * curva(f, m - 2, 12), dx: 10 * onda(f, 4), dy: 4 * curva(f, m - 2, 12) }; };
// 15 · habla con la mano en alto y remata con dos nudillazos
const e15 = (f, n, k) => { const a = k('toc1'), b = k('toc2'), h = abre('15', f), g = clave(f, [[0, 0.1], [k('muneco'), -0.1], [a - 7, 0], [a - 3, -0.28], [a, 1], [a + 1, 1], [a + 4, 0.35], [b - 3, 0.3], [b, 1], [b + 2, 1], [b + 9, 0.12]]), toc = (q) => (f < q || f > q + 5 ? 0 : [1, 1, 0.8, 0.6, 0.4, 0.2][f - q]);
  return { golpe: g + (f < a - 9 ? 0.05 * onda(f, 0.5) : 0), toc: Math.max(toc(a), toc(b)), sacude: (f >= a ? muelle(f, a, -5, 5, 0.22) : 0) + (f >= b ? muelle(f, b, -6, 5, 0.18) : 0), boca: f >= b + 3 ? 'risa' : f >= a - 3 ? 'normal' : h > 0.35 ? 'abierta' : 'normal', miradaRamiro: [clave(f, [[a - 8, 2], [a - 5, -11], [b + 5, -11], [b + 8, 0]]), 1], parpadeoRamiro: Math.max(pestaneo(f, 12), b + 13 < n ? pestaneo(f, b + 11) : 0), giroRamiro: clave(f, [[0, 3], [5, -3], [15, 2], [22, -2], [a - 5, 0], [a, -6], [a + 4, -3], [b, -6], [b + 6, 2]]) + (h > 0 ? 0.8 * onda(f, 0.4) : 0), zoom: 1.0 + 0.0009 * f + 0.05 * curva(f, a - 9, 9), dx: 6 * onda(f, 4) + 14 * curva(f, a - 9, 9), dy: muelle(f, a, 6, 6, 0.35) + muelle(f, b, 7, 6, 0.35) + 8 * curva(f, a - 9, 9) }; };
// 16 · mira el pañuelo, parpadea y al decir "quién" mira a cámara: se para el tiempo y sale el "?"
const e16 = (f, n, k) => { const g = k('quien') - 1, q = Math.min(f, g + 5); return { mira: clave(f, [[g - 3, 0], [g - 1, 0], [g + 3, 1.04], [g + 6, 1]]), parpadeo: Math.max(pestaneo(f, 11), clave(f, [[g - 3, 0], [g - 1, 1], [g + 1, 1], [g + 4, 0]])), apagado: marco(f, g + 3), escrito: ir(f, g + 7, 15), ondea: 0.35 * onda(f, 1.25) + muelle(f, 0, 0.5, 1.7, 0.1), zoom: 1.0 * deriva(q, 0.02) + 0.04 * curva(f, g, 8) + 0.0012 * Math.max(0, f - g), dy: 4 * onda(q, 1.3) + clave(f, [[g - 3, 0], [g - 1, 8], [g + 3, 40], [g + 8, 34]]), dx: 6 - 0.25 * q }; };
// 17a · Ramiro, tan tranquilo · 17b · "no parpadees": parpadea, y en ese parpadeo aparece Manolo; se va la luz
const e17a = (f, n) => ({ aparece: 0, cierre: 0, mirada: [clave(f, [[2, -11], [9, -11], [12, 0]]), 0], giroRamiro: clave(f, [[0, -5], [9, -4], [13, 3], [n, 1]]) + 0.6 * onda(f, 1.2), zoom: 1.2 * deriva(f, 0.025), dy: -150 + 3 * onda(f, 1.3), dx: 6 });
const e17b = (f, n, k) => { const p = k('parpadea'), L = k('luz'), ya = f >= p + 5; return { cierre: clave(f, [[p - 1, 0], [p + 3, 1], [p + 8, 1], [p + 12, 0]]), aparece: ya ? 1 : 0, boca: f >= p + 13 ? 'risa' : 'sonrisa', mirada: [clave(f, [[5, 0], [8, 8], [16, 8], [19, 0]]), clave(f, [[5, 0], [8, -3], [16, -3], [19, 0]])], giroRamiro: clave(f, [[0, 1], [8, 5], [17, 4], [21, 0], [p, 0], [p + 4, 3], [p + 13, -2]]) + 0.6 * onda(f, 1.2), noche: f >= L + 2, foco: clave(f, [[L - 1, 1], [L + 1, 0.12]]), zoom: 1.02 + 0.0007 * f + (ya ? 0.02 + muelle(f, p + 5, 0.012, 2.4, 0.2) : 0), dy: 3 * onda(f, 1.3), dx: 0 }; };

const PL = [['1', P1, e1], ['2a', P2, e2a], ['2b', N2b, e2b], ['3a', N3, e3a], ['3b', N3, e3b], ['4', P3, e4], ['5a', P4, e5a], ['5b', N5b, e5b], ['6a', N6a, e6a], ['6b', N6n, e6b], ['6bc', N6m, contra(-1)], ['6c', N6n, e6c], ['6cc', N6m, contra(1)], ['7', N7, e7], ['8', N8, e8], ['9', P6, e9], ['10', N10, e10], ['10b', N8, e10b], ['11', N11, e11], ['12', P5, e12], ['13a', N13a, e13a], ['13b', N13b, e13b], ['13c', N13a, e13c], ['14', N14, e14], ['15', N15, e15], ['16', N16, e16], ['17a', N17, e17a], ['17b', N17, e17b], ['V', P1, (f, n) => e1(f - n)]];
const FIN = (i) => (i + 1 < PL.length ? C[PL[i + 1][0]] : fin);
// Antes del estornudo el color se apaga; vuelve de golpe con él.
const gris = (F) => (F < C['10'] || F >= C['11'] ? undefined : `saturate(${0.42}) brightness(0.86)`);
export const DURACION = fin;
export const Video = () => { const F = useCurrentFrame(); let i = PL.length - 1; while (i > 0 && F < C[PL[i][0]]) i--; const [id, Plano, est] = PL[i], a = C[id];
  return <AbsoluteFill style={{ filter: gris(F) }}><Plano {...est(F - a, FIN(i) - a, (p) => w[p] - a)} /></AbsoluteFill>; };
