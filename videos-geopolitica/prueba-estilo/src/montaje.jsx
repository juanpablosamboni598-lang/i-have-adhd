// Montaje animado. Cortes, palabras y golpe salen de tiempos.json (audio.py): nada aquí depende de un segundo fijo.
// Todo se interpola a 30 por segundo con anticipación y frenada; a saltos solo van las bocas.
import React from 'react';
import { useCurrentFrame, Easing } from 'remotion';
import T from './tiempos.json';
import { P1, P2, P3, P4, P5, P6, P7, P8 } from './planos';
const { cortes: C, w, golpe, asoma: A, vuelta: V, fin, boca } = T;
const lim = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ir = (f, a, d) => lim((f - a) / Math.max(1, d));                  // 0…1 desde el cuadro a, durante d
const S = Easing.bezier(0.65, 0, 0.2, 1), GESTO = Easing.bezier(0.5, -0.28, 0.24, 1.16), PESO = Easing.bezier(0.42, -0.12, 0.2, 1.05), LLEGA = Easing.bezier(0.16, 0.9, 0.3, 1);
const gesto = (f, a, d) => GESTO(ir(f, a, d)), peso = (f, a, d) => PESO(ir(f, a, d)), llega = (f, a, d) => LLEGA(ir(f, a, d)), curva = (f, a, d) => S(ir(f, a, d));
const muelle = (f, a, amp, hz = 2.6, k = 0.2) => (f < a ? 0 : amp * Math.exp(-(f - a) * k) * Math.cos(((f - a) / 30) * 2 * Math.PI * hz)); // golpe que se amortigua
const onda = (f, s, fase = 0) => Math.sin((f / 30 / s) * 2 * Math.PI + fase);   // s = segundos por vuelta
const deriva = (f, v = 0.018) => 1 + (v * f) / 30;                              // 1–2 % por segundo
const clave = (f, K) => { if (f <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) if (f <= K[i][0]) { const [a, x] = K[i - 1], [b, y] = K[i]; return x + (y - x) * Easing.inOut(Easing.quad)((f - a) / (b - a)); } return K[K.length - 1][1]; };
const rebote = (f, a) => (f < a ? 1 : clave(f - a, [[0, 1], [3, 1.14], [8, 0.97], [13, 1]]));
// parpadeo: baja en 4, cerrado 2, sube en 8 y se pasa un poco
const parpado = (f, a, ab) => clave(f, [[a - 2, ab], [a, ab - 0.03], [a + 4, 1], [a + 6, 1], [a + 11, ab - 0.03], [a + 15, ab]]);

// P1 (también son los últimos cuadros, con f < 0: así el final empalma con el principio). La lámpara falla una vez y Manolo se viene encima.
const LUZ1 = [[-7, 0.08], [-2, 1], [6, 1], [9, 0.1], [13, 0.1], [17, 1]];
const p1 = (f, n) => { const v = peso(f, 6, 15);
  return { zoom: 1.03 * deriva(f, 0.02) + 0.05 * v, dy: -10 * v, foco: clave(f, LUZ1), avance: 0.1 * ir(f, -7, 30) + 0.9 * v, manos: clave(f, [[-7, 0.56], [5, 0.5], [10, 0.22], [18, 1.05], [23, 0.98], [30, 1]]), giroCabeza: 7 - 0.12 * f - 17 * peso(f, 4, 17), giroCuerpo: 1.5 - 3.5 * v,
    giroNico: 1.5 + 4.5 * gesto(f, 13, 12), yNico: 3 * onda(f, 1.4) + 14 * llega(f, 14, 8) };
};
// P2: solo los ojos; al decir "mueve" se congela todo menos él y la cámara se le mete en la mirada.
const p2 = (f, n) => { const k = Math.min(w.mueve - C.P2, n - 16), q = Math.min(f, k + 3);
  const mx = clave(f, [[0, 0], [3, 0], [7, 11], [12, 11], [17, -11], [k - 1, -11], [k + 5, 0]]), my = clave(f, [[0, -3], [k, -2], [k + 6, -5]]);
  return { mirada: [mx, my], apagado: ir(f, k, 4), deriva: -1.6 * q, manos: 0.55 * ir(q, 0, 30) + 0.12 * onda(q, 1.1), zoom: 1.03 * deriva(f) + 0.33 * curva(f, k - 1, 15), dy: -26 * curva(f, k - 1, 15), dx: 7 * onda(q, 2.4),
    giroCabeza: clave(f, [[0, 0], [4, -0.8], [11, 3.2], [15, 3.6], [23, -3], [k, -3.2], [k + 10, 1]]), sube: 4 * onda(f, 1.2) + clave(f, [[k - 3, 0], [k + 1, 7], [k + 7, -12], [k + 14, -7]]) };
};
// P3: la cinta se dispara por el suelo, el número rueda y la cámara baja y entra
const p3 = (f, n) => { const k = w.diez - C.P3;
  const t = 1 - (1 - ir(f, Math.max(0, k - 14), 18)) ** 3, q = k + 13;   // la cinta y el número van juntos; audio.py usa la misma curva
  return { cinta: t, metros: 10 * t, rebote: rebote(f, k + 3), zoom: 1.04 + 0.05 * curva(f, 0, 24) + 0.0009 * f, dy: -34 * (1 - curva(f, 0, 24)), dx: 16 - 26 * curva(f, 0, n + 4), deriva: 0,
    respira: 4 * onda(f, 1.3) + clave(f, [[q - 3, 0], [q, -8], [q + 6, 20], [q + 13, 14]]), giroNico: clave(f, [[3, 0], [8, -1.5], [18, 5], [q - 2, 5], [q + 1, 7], [q + 9, -6], [q + 16, -4]]) };
};
// P4: entre los dos cierres Manolo pasa de 10 a 5 m. Cuando se le mira solo termina de asentarse.
const p4 = (f, n) => { const a = clampA(w.parpadeaste - C.P4 + 5), b = n - 5, visto = f >= a + 5, s = f - a - 5;
  const c = f < b - 2 ? parpado(f, a, 0) + 0.012 * onda(f, 0.4) : clave(f, [[b - 2, 0], [b, -0.03], [b + 4, 1]]);
  return { cierre: c, distancia: visto ? 5 : 10, metros: 10 - 5 * llega(f, a + 5, 9), rebote: rebote(f, a + 11), pose: visto ? 'acecha' : 'normal', giroCabeza: visto ? 9 + muelle(s, 0, 9, 2.4, 0.17) : 0, giro: visto ? muelle(s, 0, -3, 2.4, 0.17) : 0,
    zoom: visto ? 1.05 * deriva(s, 0.02) + 0.045 * curva(s, 4, 15) : 1.02 * deriva(f, 0.02), dx: 8 * onda(f, 3.2) };
};
const clampA = (a) => Math.max(3, a);
// P5: segundo empujón con intención, hasta la cara
const p5 = (f, n) => { const e = curva(f, 5, 15); return { cierre: clave(f, [[0, 1], [6, -0.12], [9, -0.5]]), metros: 5 - 4 * llega(f, 2, 12), rebote: rebote(f, 12), zoom: 1.03 * deriva(f) + 0.25 * e, dy: 62 * e, dx: 5 * onda(f, 2.6), giroCabeza: -8 }; };
// P6: aguantan, empujan una vez más (anticipación), y el párpado gana
const p6 = (f, n) => { const cae = n - 9, z = ir(f, 0, cae), gota = ir(f, 4, n - 2);
  const base = clave(f, [[0, 0.13], [cae * 0.38, 0.06], [cae * 0.72, 0.17], [cae, 0.125]]);
  return { rojez: 0.55 + 0.45 * z, tiembla: (1.5 + 4 * z) * onda(f, 0.17), caida: f < cae ? base + 0.008 * onda(f, 0.21) : clave(f, [[cae, 0.125], [n - 2, 1]]), lagrima: 1.4 * gota * gota, zoom: 1.02 * deriva(f, 0.02) + 0.05 * curva(f, cae * 0.5, 15), dy: 14 * curva(f, cae, 8), esfuerzo: onda(f, 0.5) };
};
const p7 = (f) => ({ cierre: clave(f, [[0, 1], [2, 1], [8, 0]]) });      // al abrir no hay nadie: única quietud total
const p8 = (f) => { const a = A - golpe, v = V - golpe, abre = boca[Math.min(boca.length - 1, Math.floor(f / 2) * 2)] ?? 0, habla = ir(f, 4, 4) * (1 - ir(f, a + 6, 6)), baja = peso(f, a + 5, 13), sale = gesto(f, a - 4, 15);
  return { destello: [0.6, 0.4, 0.2][f] ?? 0, anillo: f < 5 ? (f + 1) / 6 : 0, zoom: 1.02 + 0.05 * (1 - llega(f, 0, 14)) + (0.018 * f) / 30 + 0.025 * curva(f, a + 8, 15), dx: 6 * onda(f, 3), dy: -12 * curva(f, a + 8, 15), foco: clave(f, [[v - 4, 1], [v - 1, 0.1]]),
    yRamiro: muelle(f, 0, 70, 2.1, 0.19) + 3 * onda(f, 1.5), giroCuerpoR: muelle(f, 0, -4, 1.9, 0.16) + 0.9 * habla * onda(f, 0.75), bocaRamiro: abre > 0.35 ? 'abierta' : 'normal', giroRamiro: -3 + 4.5 * habla * onda(f, 0.62) + clave(f, [[a + 4, 0], [a + 8, 3], [a + 17, -7]]),
    ang: -36 - 42 * (1 - gesto(f, 0, 13)) + 3 * onda(f, 0.9) * habla, polvo: 1 + f * 0.9, parpadeoRamiro: clave(f, [[17, 0], [20, 1], [21, 1], [24, 0]]),
    yNico: clave(f, [[0, 6], [5, -58], [11, 14], [16, -4], [21, 0]]) + 3 * onda(f, 1.2) + clave(f, [[a + 16, 0], [a + 20, 9], [a + 27, -6]]), giroNico: clave(f, [[0, 0], [5, 5], [12, -3], [20, 2], [a + 11, 2], [a + 14, 4], [a + 23, -8]]), parpadeoNico: clave(f, [[13, 0], [16, 1], [18, 1], [22, 0], [a + 9, 0], [a + 12, 1], [a + 13, 1], [a + 17, 0]]),
    asoma: sale, tocar: ir(f, a + 1, 13), ramiroTarde: f >= a + 7, nicoTarde: f >= a + 12, bocaNico: f < 14 ? undefined : 'triste', brazo: baja,
    miradaNico: [clave(f, [[0, 5], [14, 5], [20, 9], [a + 8, 9], [a + 13, 0], [a + 18, 0], [a + 23, -12]]), clave(f, [[0, -9], [a + 8, -9], [a + 13, 0], [a + 23, 3]])] };
};
const PL = [['P1', P1, p1], ['P2', P2, p2], ['P3', P3, p3], ['P4', P4, p4], ['P5', P5, p5], ['P6', P6, p6], ['P7', P7, p7], ['P8', P8, p8]].map(([id, Plano, est], i, L) => ({ Plano, est, a: C[id], b: i + 1 < L.length ? C[L[i + 1][0]] : V }));
export const DURACION = fin;
export const Prueba = () => { const f = useCurrentFrame(); if (f >= V) return <P1 {...p1(f - fin, C.P2)} />;
  const { Plano, est, a, b } = PL.find((p) => f < p.b); return <Plano {...est(f - a, b - a)} />; };
