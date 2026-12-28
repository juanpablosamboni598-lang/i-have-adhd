// Clip de prueba: Nico gira la cabeza, levanta la mano y habla.
import React from 'react';
import { useCurrentFrame, interpolate, Easing } from 'remotion';
import { Escenario } from './escenario.jsx';
import { Luz, crearLuz } from './luz.jsx';
import { Nico } from './nico.jsx';
const suaveE = Easing.bezier(0.45, 0, 0.2, 1), rebote = Easing.bezier(0.3, 1.35, 0.5, 1);
const FRASE = [[52, 'I'], [55, 'E'], [58, 'S'], [61, 'O'], [66, 'M'], [70, 'I'], [73, 'E'], [76, 'L'], [79, 'O'], [83, 'M'], [86, 'O'], [89, 'F'], [92, 'I'], [95, 'O'], [100, 'M'], [103, 'sonrisa']];
export const bocaEn = (f, frase) => { let i = -1; frase.forEach(([a], k) => { if (f >= a) i = k; }); if (i < 0) return undefined; return { de: i ? frase[i - 1][1] : 'neutra', a: frase[i][1], t: (f - frase[i][0] + 1) / 2 }; };
export const Prueba = () => {
  const f = useCurrentFrame(), i = (a, b, x, y, e = suaveE) => interpolate(f, [a, b], [x, y], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e });
  const respira = Math.sin(f / 9) * 1.6, zoom = i(0, 113, 1, 1.12, Easing.inOut(Easing.quad));
  const giro = i(12, 26, 54, -8), brazo = i(30, 44, 0, 1, rebote), agita = f > 44 ? Math.sin((f - 44) / 5.2) * 7 * i(44, 52, 0, 1) : 0, par = [20, 64, 96].reduce((m, b) => Math.min(m, Math.abs(f - b) < 3 ? Math.abs(f - b) / 3 : 1), 1);
  const habla = f >= 52, acento = habla ? Math.sin((f - 52) / 6) * 2.4 : 0;
  return <svg width="1920" height="1080" viewBox="0 0 1920 1080"><g transform={`translate(960 430) scale(${zoom}) translate(-960 -430)`}>
    <g style={{ filter: 'blur(5px)' }}><Escenario w={2160} h={1700} x={-120} y={-60} luz="tarde" /></g>
    <Luz.Provider value={crearLuz('tarde')}>
      <Nico x={960} y={2010} esc={2} giro={i(12, 32, 22, 0)}
        cabeza={{ giro, ladeo: i(14, 30, -3, 4) + acento, cabeceo: i(26, 32, 0, -3) + i(32, 40, 0, 3) + (habla ? Math.abs(acento) * 0.7 : 0) }}
        pose={{ sube: respira, torso: i(28, 44, 1, -2) + acento * 0.3, der: { hombro: 9 + brazo * 34, codo: -9 + brazo * 118, mano: agita, tipo: f < 36 ? 'relajada' : 'abierta', voltea: false }, izq: { hombro: 12 + respira * 0.5, codo: -14 } }}
        expresion={f < 22 ? 'curioso' : { de: 'curioso', a: 'feliz', t: (f - 24) / 5 }} mirada={[i(8, 14, 0.7, 0), 0]} boca={bocaEn(f, FRASE)} parpadeo={par} />
    </Luz.Provider></g></svg>;
};
