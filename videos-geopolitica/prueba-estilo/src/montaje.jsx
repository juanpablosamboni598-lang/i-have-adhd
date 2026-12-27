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

// Medido en n02 (0:34,0 y 0:10,5): un gesto cruza en 3–5 cuadros, se pasa un poco y se queda clavado. golpeA = ese gesto entre dos valores.
const golpeA = (f, a, x, y, d = 4) => clave(f, [[a - 3, x], [a - 1, x - 0.09 * (y - x)], [a + d - 1, y + 0.07 * (y - x)], [a + d + 4, y]]);
// El marco llega de fuera: 2 cuadros de entrada, se pasa hacia dentro y se asienta
const marco = (f, k) => (f < k ? 0 : [0.45, 0.95, 1.1, 1.03, 0.99][f - k] ?? 1);
// P1 (también son los últimos cuadros, con f < 0: así el final empalma con el principio). Manolo tiene las manos en alto desde el cuadro 0; la lámpara falla, y al volver caen sobre la cabeza de Nico.
const LUZ1 = [[-7, 0.08], [-2, 1], [6, 1], [8, 0.1], [11, 0.1], [13, 1]];
const p1 = (f, n) => { const v = peso(f, 6, 9), cae = 14;   // cae = cuadro en que las manos tocan
  return { zoom: 1.03 * deriva(f, 0.02) + 0.13 * curva(f, 8, 13), dy: -24 * curva(f, 8, 13), foco: clave(f, LUZ1), avance: 0.12 * ir(f, -7, 14) + 0.88 * v,
    manos: clave(f, [[-7, 0.1], [0, 0], [6, -0.3], [11, -0.42], [cae, 1.07], [cae + 3, 0.97], [cae + 7, 1]]), giroCabeza: 7 - 0.12 * f - 17 * peso(f, 6, 10), giroCuerpo: 1.5 - 3.5 * v,
    giroNico: 1.5 + clave(f, [[2, 0], [6, -4], [cae - 1, -4], [cae + 2, 6], [cae + 7, 3]]) + (f > cae + 4 ? 0.7 * onda(f, 0.13) : 0), hombros: clave(f, [[cae - 1, 0], [cae + 2, 1.12], [cae + 7, 0.92]]), gotas: f - cae,
    yNico: 3 * onda(f, 1.4) + clave(f, [[cae - 1, 0], [cae + 1, 44], [cae + 5, 24], [cae + 9, 30]]) };
};
// P2: solo los ojos; al decir "mueve" se para todo de golpe (marco de fuera adentro), 3 cuadros clavado, y la cámara se le mete en la mirada.
const p2 = (f, n) => { const k = Math.min(w.mueve - C.P2, n - 13), q = Math.min(f, k), e = curva(f, k + 1, n - k - 2);
  const mx = clave(f, [[2, 0], [5, 12], [12, 12], [15, -12], [k - 6, -12], [k - 3, 0]]), my = clave(f, [[0, -3], [k - 6, -2], [k - 3, -5]]);
  return { mirada: [mx, my], apagado: marco(f, k), deriva: -1.6 * q, manos: clave(q, [[0, 0], [k - 5, 0.35], [k - 1, 0.62]]) + 0.1 * onda(q, 1.1), zoom: 1.02 * deriva(q) + 0.145 * e, dy: 10 * e, dx: 7 * onda(q, 2.4) * (1 - e) + 34 * e,
    giroCabeza: clave(q, [[3, 0], [7, 4], [13, 3.6], [17, -4], [k - 6, -3.4], [k - 2, 1.5]]), sube: 4 * onda(q, 1.2) + clave(q, [[k - 7, 0], [k - 5, 8], [k - 2, -14], [k, -10]]) };
};
// P3: la cinta se dispara por el suelo hasta Manolo mientras el número se escribe a tiza, un trazo cada 4 cuadros; acaba al decir "diez". audio.py usa los mismos cuadros.
const p3 = (f, n) => { const k = w.diez - C.P3, t0 = Math.max(2, k - 14), t = 1 - (1 - ir(f, t0 - 2, 14)) ** 3, q = t0 + 20;
  return { apagado: 1 + muelle(f, 0, 0.1, 3.5, 0.35), cinta: t, metros: 10 * clave(f, [[t0, 0], [t0 + 9, 1.05], [t0 + 13, 0.985], [t0 + 17, 1]]), escrito: ir(f, t0, 20), rebote: rebote(f, q),
    zoom: 1.02 * deriva(f, 0.02) + 0.15 * curva(f, q - 3, 15), dy: -16 * (1 - curva(f, 0, 18)) + 26 * curva(f, q - 3, 15), dx: 10 - 26 * curva(f, q - 3, 15), deriva: 0,
    respira: 3 * onda(f, 1.3) + clave(f, [[q - 3, 0], [q - 1, 7], [q + 3, -9], [q + 8, -4]]), giroNico: golpeA(f, t0 + 1, 0, 7) + golpeA(f, q, 0, -13) };
};
// P4: entre los dos cierres Manolo pasa de 10 a 5 m. Cuando se le mira solo termina de asentarse. El número nuevo se escribe al abrir.
const p4 = (f, n) => { const a = clampA(w.parpadeaste - C.P4 + 5), b = n - 5, visto = f >= a + 5, s = f - a - 5;
  const c = f < b - 2 ? parpado(f, a, 0) + 0.012 * onda(f, 0.4) : clave(f, [[b - 2, 0], [b, -0.03], [b + 4, 1]]);
  return { cierre: c, apagado: 1 + muelle(f, 0, 0.08, 3.5, 0.35), distancia: visto ? 5 : 10, metros: visto ? 10 - 5 * llega(s, 0, 9) : 10, numero: visto ? 5 : 10, escrito: visto ? ir(s, 1, 12) : 1, rebote: rebote(s, 13), pose: visto ? 'acecha' : 'normal', giroCabeza: visto ? 9 + muelle(s, 2, 13, 2.4, 0.15) : 0, giro: visto ? muelle(s, 2, -5, 2.4, 0.15) : 0,
    zoom: visto ? 1.13 * deriva(s, 0.02) + 0.12 * curva(s, 14, 14) : 1.02 * deriva(f, 0.02), dy: visto ? -40 : 0, dx: 8 * onda(f, 3.2) };
};
const clampA = (a) => Math.max(3, a);
// P5: los párpados se abren de golpe y Manolo ya está encima: llega en 3 cuadros, se pasa y se clava. Después no se mueve él: solo la cámara.
const p5 = (f, n) => { const g = 3; return { cierre: clave(f, [[0, 1], [1, 0.9], [4, -0.15], [6, -0.5]]), apagado: 1 + muelle(f, g, 0.14, 3.2, 0.3), metros: 5 - 4 * llega(f, g, 8), escrito: ir(f, g, 10), rebote: rebote(f, g + 11),
  zoom: clave(f, [[0, 0.86], [g, 1.2], [g + 3, 1.115], [g + 6, 1.13]]) + 0.045 * ir(f, g + 6, 30), dy: clave(f, [[0, 0], [g, 58], [g + 4, 44]]), dx: muelle(f, g, 9, 7, 0.4) + 6 * ir(f, g + 6, 30), giro: muelle(f, g, -4, 2.8, 0.3), sube: muelle(f, g, -34, 2.8, 0.32), giroCabeza: -8 + muelle(f, g, 15, 2.6, 0.27) }; };
// P6: el párpado aplasta, los dos lo levantan de un tirón, tiemblan arriba… y pierden de golpe.
const p6 = (f, n) => { const cae = n - 8, sube = 7, gota = ir(f, 4, n - 4), fuerza = clave(f, [[0, 0.2], [sube - 2, 0], [sube + 2, 1], [cae - 4, 1], [cae, 0]]);
  return { rojez: 0.55 + 0.45 * ir(f, 0, cae), tiembla: (1 + 3 * fuerza) * onda(f, 0.15), caida: f < cae ? clave(f, [[0, 0.12], [sube - 2, 0.23], [sube + 2, 0.045], [cae - 5, 0.075], [cae - 2, 0.16], [cae, 0.13]]) + 0.006 * onda(f, 0.13) : clave(f, [[cae, 0.13], [cae + 4, 1.0], [n, 1]]), lagrima: 1.4 * gota * gota,
    zoom: 1.02 * deriva(f, 0.02) + 0.07 * curva(f, 2, 14), dy: clave(f, [[sube - 2, 0], [sube + 2, -12], [cae, -4], [cae + 4, 26], [cae + 7, 16]]), esfuerzo: fuerza, sudor: f - sube - 1 }; };
const p7 = (f) => ({ cierre: clave(f, [[0, 1], [1, 1], [6, 0]]) });      // al abrir no hay nadie: única quietud total
// P8: 1) golpe, Nico salta y Ramiro le apunta · 2) Ramiro habla y baja la linterna al decir "Manolo" · 3) Manolo asoma la cabeza por detrás, espera, y sale · 4) Ramiro lo ve · 5) la mano cae en el hombro de Nico, que tarda en mirar · 6) salta y se apaga la luz
const p8 = (f) => { const a = A - golpe, v = V - golpe, abre = boca[Math.min(boca.length - 1, Math.floor(f / 2) * 2)] ?? 0, calla = boca.length - 2, sal = a + 5, toca = a + 13, mira = a + 16, salto = a + 20;
  const habla = ir(f, 4, 4) * (1 - ir(f, calla - 5, 6)), baja = golpeA(f, a - 9, 0, 1, 5), empuje = curva(f, a + 8, 14);
  return { destello: [0.6, 0.4, 0.2][f] ?? 0, anillo: f < 5 ? (f + 1) / 6 : 0, zoom: 1.02 + 0.07 * (1 - llega(f, 0, 12)) + (0.022 * f) / 30 + 0.065 * empuje, dx: 14 * onda(f, 4) * (1 - empuje) + 34 * empuje, dy: 8 * empuje, foco: clave(f, [[v - 3, 1], [v - 1, 0.1]]),
    // Ramiro
    qR: muelle(f, 0, 0.075, 2.3, 0.2) + clave(f, [[a - 11, 0], [a - 9, 0.02], [a - 5, -0.008], [a, 0]]) + clave(f, [[calla - 1, 0], [calla + 1, 0.05], [calla + 4, -0.03], [calla + 8, 0]]), planR: clave(f, [[0, 3], [5, -3.4], [9, -2.4], [15, -2.4], [18, -4.2], [a - 10, -3.8], [a - 5, 1], [calla, 1], [calla + 4, 4], [calla + 8, 3.2]]), yRamiro: 0, giroCuerpoR: 0.6 * habla * onda(f, 0.75),
    bocaRamiro: abre > 0.35 ? 'abierta' : 'normal', giroRamiro: clave(f, [[4, 0], [7, 5], [13, 3], [16, -5], [22, -4], [25, 3], [a - 8, 2], [a - 4, 7], [calla - 1, 6], [calla + 3, -11], [calla + 7, -9]]) + 1.2 * habla * onda(f, 0.4), ang: -36 + clave(f, [[0, -70], [4, 9], [8, 0], [13, 0], [15, -13], [18, 4], [21, 0]]), polvo: 1 + f * 0.9, parpadeoRamiro: clave(f, [[17, 0], [19, 1], [20, 1], [23, 0], [calla - 3, 0], [calla - 1, 1], [calla, 1], [calla + 2, 0]]), ramiroTarde: f >= calla, brazo: baja,
    // Manolo: asoma, espera, sale y se clava
    asoma: clave(f, [[a - 5, 0], [a - 1, 0.56], [a + 1, 0.51], [sal - 2, 0.51], [sal, 0.45], [sal + 5, 1.04], [sal + 9, 1]]), giroM: clave(f, [[a - 5, 0], [a - 1, -9], [a + 1, -7], [sal, -6], [sal + 3, -11], [sal + 6, 1], [sal + 9, -3]]), cabM: clave(f, [[a - 5, 6], [a, -10], [sal, -10], [sal + 6, 5], [sal + 10, -5], [toca + 1, -5], [toca + 5, -13]]), tocar: ir(f, toca - 6, 7), nubeM: f - sal - 5,
    // Nico
    yNico: clave(f, [[0, 4], [4, -39], [8, 0]]) + clave(f, [[salto - 1, 0], [salto + 2, -30], [salto + 5, 0]]), qN: clave(f, [[0, 0.03], [3, -0.06], [8, 0], [10, 0.1], [14, -0.025], [18, 0]]) + clave(f, [[a - 8, 0], [a - 5, 0.012], [a, 0.03]]) + clave(f, [[toca - 1, 0], [toca + 1, 0.05], [toca + 4, 0.02], [salto - 2, 0.07], [salto + 2, -0.09], [salto + 5, 0.04], [salto + 8, 0]]), planN: clave(f, [[0, 0], [5, -5], [14, -3], [a - 7, -3], [a - 1, 0.5], [salto - 1, 1], [salto + 3, -6.5], [salto + 7, -5]]), nubeN: f - 8,
    giroNico: clave(f, [[0, 0], [4, 7], [10, -5], [15, 2], [a - 8, 2], [a - 3, -5], [mira, -5], [mira + 3, 7], [salto, 6], [salto + 3, -9], [salto + 7, -6]]) + (f > salto + 5 ? 0.8 * onda(f, 0.13) : 0), parpadeoNico: clave(f, [[13, 0], [15, 1], [17, 1], [20, 0], [a - 6, 0], [a - 3, 0.55], [toca - 1, 0.5], [toca + 1, 0]]),
    nicoTarde: f >= mira, bocaNico: f < 14 ? undefined : 'triste', brazoNico: clave(f, [[a - 10, 0], [a - 4, 1.05], [a, 1], [salto - 1, 1], [salto + 3, -0.12], [salto + 7, 0]]), brazoNico2: clave(f, [[a - 10, 0], [a - 4, 1.05], [a, 1]]), gotas: f - salto - 1,
    miradaNico: [clave(f, [[0, 5], [14, 5], [18, 9], [a - 6, 9], [a - 3, 1], [mira - 1, 1], [mira + 1, 13]]), clave(f, [[0, -9], [a - 6, -6], [a - 3, 5], [mira - 1, 5], [mira + 1, 0]])] };
};
const PL = [['P1', P1, p1], ['P2', P2, p2], ['P3', P3, p3], ['P4', P4, p4], ['P5', P5, p5], ['P6', P6, p6], ['P7', P7, p7], ['P8', P8, p8]].map(([id, Plano, est], i, L) => ({ Plano, est, a: C[id], b: i + 1 < L.length ? C[L[i + 1][0]] : V }));
export const DURACION = fin;
export const Prueba = () => { const f = useCurrentFrame(); if (f >= V) return <P1 {...p1(f - fin, C.P2)} />;
  const { Plano, est, a, b } = PL.find((p) => f < p.b); return <Plano {...est(f - a, b - a)} />; };
