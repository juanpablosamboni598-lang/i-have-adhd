// Piezas para las escenas: andar sin patinar, marco sobre carrito, brazos que sostienen, etc.
import React from 'react';
import { camina, corre, AVANCE, poseIK, contraposto, espejoProps, reflejar } from '../../elenco/src/poses.js';
import { caminaSec } from '../../elenco/src/secundarios.jsx';
import { Carrito as Carro } from '../../elenco/src/objetos.jsx';
import { Marco, Reloj, Luz, crearLuz } from '../objetos/index.jsx';
import { ESCALA } from '../fondos/mundo.js';
import { lim, lerp, suave } from './curvas.js';
const SEC = { senora_fila: 'fila', mujer_sombrero: 'mujer', senor_retrato: 'senor', abuelo: 'abuelo', alto: 'alto', vestido: 'vestido', nina: 'nina' };
/** Anda de `de` a `a` (px con esc, o metros con esc = null) entre f0 y f0 + dur. Devuelve { pos, u, pose, giro } con los pies clavados al suelo */
export const andar = (quien, f, { de, a, f0 = 0, dur = 30, esc = null, corriendo = false, curva = (u) => lerp(u, suave(u), 0.6), fase0 = 0, dir, extra = {} }) => { const s = SEC[quien], q = s || quien, u = curva(lim((f - f0) / dur)), av = (AVANCE[corriendo ? 'corre' : 'camina'][q] || 700) * (esc ?? (ESCALA[quien] || 1) / 540.6), d = dir ?? Math.sign(a - de), fase = fase0 + (Math.abs(a - de) * u) / av, fn = corriendo ? corre : camina; return { pos: lerp(de, a, u), u, fase, quieto: u <= 0 || u >= 1, giro: 90 * d, pose: s && !corriendo ? caminaSec(s, fase, { haciaIzq: d < 0, ...extra }) : fn(q, fase, { haciaIzq: d < 0, ...extra }) }; };
/** Marco dorado sobre el carrito, visto de lado. Origen en el suelo, al centro; medidas del elenco (540,6 = 1 m) */
export const CarritoMarco = ({ rueda = 0, meneo = 0, vacio = true, voltea = false, interior }) => <g><Carro largo={640} manillar={420} rueda={rueda} voltea={voltea}><g transform={`translate(0 -104) rotate(${meneo} ${voltea ? 250 : -250} 0) translate(0 -78) scale(5.3)`}><Marco w={84} h={136} g={14} etiqueta="" interior={interior} /></g></Carro></g>;
export const BRAZOS_EMPUJE = { izq: { hombro: 58, codo: 36, tipo: 'agarrar', mano: 6 }, der: { hombro: 62, codo: 32, tipo: 'agarrar', mano: 6 } };
/** Levanta el celular para la foto, mirando a la derecha (o a la izquierda con lado −1) */
export const foto = (lado = 1, alto = 760) => { const p = { giro: 70, pose: poseIK('nico', { giro: 70, base: { torso: -4 }, manoIzq: { en: [196, alto], tipo: 'agarrar', mira: -168 }, manoDer: { en: [214, alto - 6], tipo: 'agarrar', mira: -168 } }), cabeza: { giro: 62, ladeo: -6, cabeceo: -8 }, mirada: [0.5, -0.7] }; return lado < 0 ? espejoProps(p) : p; };
export { poseIK, contraposto, espejoProps };
