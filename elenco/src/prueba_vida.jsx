// Clip de prueba «vida»: Nico entra caminando, Don Ramiro respira y habla, Manolo cambia de pose. node clip.mjs salida.mp4 vida
import React from 'react';
import { useCurrentFrame, interpolate, Easing } from 'remotion';
import { Escenario } from './escenario.jsx';
import { Nico } from './nico.jsx';
import { Ramiro } from './ramiro.jsx';
import { Manolo } from './manolo.jsx';
import { camina, contraposto, conVida, entre, bocaDe, poseIK, espejoProps, AVANCE, GUION_POSES } from './poses.js';
import { ESC } from './escenas.jsx';
const E = 0.72, suaveE = Easing.bezier(0.4, 0, 0.2, 1), seco = Easing.bezier(0.3, 1.5, 0.5, 1);
// «Buenas noches se dice, muchacho.»
const S = [['M', 2.96], ['U', 3.04], ['E', 3.11], ['L', 3.2], ['A', 3.27], ['S', 3.37], ['L', 3.46], ['O', 3.53], ['S', 3.63], ['E', 3.71], ['S', 3.8], ['E', 3.93], ['L', 4.02], ['I', 4.09], ['S', 4.18], ['E', 4.26, 4.36], ['M', 4.52], ['U', 4.6], ['S', 4.69], ['A', 4.77], ['S', 4.88], ['O', 4.96, 5.14]];
export const LABIOS = S.map(([boca, t0, t1], i) => ({ t0, t1: t1 ?? S[i + 1][1], boca }));
const DUR = 2.45, FASES = 2.25, META = 520;
export const Vida = () => {
  const f = useCurrentFrame(), t = f / 30, i = (a, b, e = suaveE) => interpolate(t, [a, b], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e });
  // Nico: la x sale de la fase, así el pie apoyado no resbala
  const u = Math.min(1, t / DUR), fase = FASES * (u < 0.8 ? u * 1.111 : 0.8888 + 0.1112 * (1 - (1 - (u - 0.8) / 0.2) ** 2)), xn = META - (FASES - fase) * AVANCE.camina.nico * ESC.nico * E;
  const anda = { giro: 90, pose: camina('nico', fase), cabeza: { giro: 82, ladeo: 0, cabeceo: 0 }, expresion: 'neutra', mirada: [0, 0] }, para = { giro: 26, pose: contraposto('nico', { peso: 'izq', giro: 26 }), cabeza: { giro: 44, ladeo: 3, cabeceo: 0 }, expresion: 'curioso', mirada: [0.4, 0] };
  const susto = i(5.75, 5.85), n = conVida(entre(anda, para, i(2.36, 2.72)), t, 3, 0.4 + 0.6 * i(2.45, 2.95)), nico = { ...n, expresion: t < 2.5 ? 'neutra' : t < 5.75 ? 'curioso' : { de: 'curioso', a: 'sorprendido', t: susto }, pose: { ...n.pose, torso: (n.pose.torso || 0) - 3 * i(5.75, 6.0, seco) }, cabeza: { ...n.cabeza, cabeceo: n.cabeza.cabeceo - 5 * i(5.75, 5.95, seco) } };
  // Don Ramiro: respira, habla y da el sermón con la mano
  const quieto = { giro: -26, pose: contraposto('ramiro', { peso: 'der', giro: -26 }), cabeza: { giro: -34, ladeo: -2, cabeceo: 0 }, mirada: [-0.4, 0.1] }, ge = poseIK('ramiro', { giro: -26, base: contraposto('ramiro', { peso: 'izq', giro: 26 }), manoDer: { en: [206, 610], tipo: 'palma', mira: -96, dobla: -1 } });
  const g = i(2.85, 3.25) - i(5.2, 5.7), r0 = entre(quieto, { ...quieto, pose: ge }, g), acento = g * Math.sin(t * 9) * 1.6, r = conVida(r0, t, 8), mira = i(5.95, 6.25), voltea = { ...r, cabeza: { ...r.cabeza, giro: r.cabeza.giro + 74 * mira, cabeceo: r.cabeza.cabeceo + acento + 1.5 * g, ladeo: r.cabeza.ladeo + acento * 0.7 }, mirada: [r.mirada[0] + 0.9 * mira, r.mirada[1]] };
  // Manolo: es de madera, no respira ni parpadea; cambia de pose rápido, cuando nadie lo mira
  const A = { ...GUION_POSES.manolo.quieto, mirada: [0, 0] }, B = espejoProps({ ...GUION_POSES.manolo.palma, mirada: [0, 0] }), D = { ...GUION_POSES.manolo.piensa, mirada: [-0.7, 0] };
  const m = t < 5.1 ? entre(A, B, i(3.4, 3.6, seco)) : entre(B, D, i(5.15, 5.5)), zoom = 1 + 0.05 * i(0, 7.2, Easing.inOut(Easing.quad));
  return <svg width="1920" height="1080" viewBox="0 0 1920 1080"><g transform={`translate(960 560) scale(${zoom}) translate(-960 -560)`}><Escenario w={1920} h={1080} luz="tarde">
    <Manolo x={1530} y={962} esc={ESC.manolo * E} panuelo {...m} />
    <Ramiro x={1040} y={972} esc={ESC.ramiro * E} boleto {...voltea} expresion={t < 2.85 ? 'neutra' : t < 5.95 ? 'ofendido' : { de: 'ofendido', a: 'sorprendido', t: (t - 6.1) / 0.1 }} boca={bocaDe(LABIOS, t)} />
    <Nico x={xn} y={974} esc={ESC.nico * E} {...nico} />
  </Escenario></g></svg>;
};
