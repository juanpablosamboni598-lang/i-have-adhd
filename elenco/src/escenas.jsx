// Dos o tres personajes a la vez, con las capas bien puestas. Todo en píxeles de escena; `e` multiplica las escalas del elenco.
import React from 'react';
import { Giro } from './luz.jsx';
import { Nico } from './nico.jsx';
import { Ramiro } from './ramiro.jsx';
import { Manolo } from './manolo.jsx';
import { Carrito } from './objetos.jsx';
import { lerp } from './geo.js';
import { camina, poseIK, entre, MEDIDAS, reflejar } from './poses.js';
export const ESC = { nico: 0.93, ramiro: 1.06, manolo: 1.1 };
const QUIEN = { nico: Nico, ramiro: Ramiro, manolo: Manolo };

/* Abrazo de Nico y Don Ramiro. t 0..1: a 0 Don Ramiro no sabe dónde poner las manos; a 1 las pone. x = centro del grupo */
export const Abrazo = ({ x, y, e = 1, t = 1, nico = {}, ramiro = {} }) => {
  const er = ESC.ramiro * e, en = ESC.nico * e, rx = x + 98 * e, nx = x - 176 * e, base = { torso: -3 };
  const duda = poseIK('ramiro', { giro: 0, base, manoIzq: { en: [-286, 590], tipo: 'abierta', mira: 168, dobla: 1 }, manoDer: { en: [250, 600], tipo: 'abierta', mira: -166, dobla: -1 } });
  const pone = poseIK('ramiro', { giro: 0, base, manoIzq: { en: [-226, 476], tipo: 'cadera', mira: 6, dobla: 1 }, manoDer: { en: [-46, 500], tipo: 'cadera', mira: 80, dobla: 1 } });
  const R = { x: rx, y: y + 8 * e, esc: er, giro: -20, pose: entre(duda, pone, t), cabeza: { giro: -34, ladeo: lerp(2, -9, t), cabeceo: 6 * t }, expresion: { de: 'sorprendido', a: 'ternura', t }, mirada: [-0.5, 0.5], ...ramiro };
  const N = { x: nx, y, esc: en, giro: 78, pose: poseIK('nico', { giro: 78, base: { torso: 21, sube: -26 }, pieIzq: [-74, 14, 26, 1], pieDer: [14, 0, 0, 1], manoIzq: { en: [292, 500], tipo: 'cadera', mira: -84, dobla: -1 }, manoDer: { en: [150, 480] } }), cabeza: { giro: 60, ladeo: -13, cabeceo: 5 }, expresion: 'riendo', boca: 'sonrisa', ...nico };
  return <g><Ramiro {...R} sin={['izq', 'der']} /><Nico {...N} sin={['der']} /><Ramiro {...R} solo={['izq']} /><Nico {...N} solo={['cabeza']} /><Ramiro {...R} solo={['der']} /></g>; };

/* Don Ramiro y Nico cargan algo largo a la altura de la cintura (`children`, dibujado con el centro en 0,0). Sin children, cargan a Manolo tieso como un sofá.
fase mueve los pies de los dos; caminan hacia la derecha (Nico, de espaldas a la marcha). */
export const Carga = ({ x, y, e = 1, fase = 0.08, ancho = 760, alto = 470, children, nico = {}, ramiro = {}, manolo = {} }) => {
  const er = ESC.ramiro * e, en = ESC.nico * e, rx = x - (ancho / 2) * e, nx = x + (ancho / 2) * e, bote = Math.sin(fase * 4 * Math.PI) * 4 * e, h = alto * e;
  const mano = (es, dx, q) => ({ en: [dx, (h - 26 * e - bote) / es], tipo: 'agarrar', mira: -84, ...q });
  const pr = camina('ramiro', fase, { torso: -5, manoIzq: mano(er, 150), manoDer: mano(er, 176) }), pn = camina('nico', -fase + 0.3, { torso: -9, haciaIzq: true, manoIzq: mano(en, 138), manoDer: mano(en, 168) });
  const R = { x: rx, y: y + 8 * e, esc: er, giro: 90, pose: pr, cabeza: { giro: 76, ladeo: 3 }, expresion: 'enojado', ...ramiro }, N = { x: nx, y, esc: en, giro: -90, pose: pn, cabeza: { giro: -70, ladeo: -5 }, expresion: 'cansado', boca: 'enojo', ...nico };
  return <g><Ramiro {...R} sin={['izq']} /><Nico {...N} sin={['der']} />
    <Giro x={x} y={y - h + bote} rot={0}>{children || <Giro rot={-90}><Manolo x={0} y={575 * e} esc={ESC.manolo * e} giro={62} pose={{ izq: { hombro: 2, codo: 0 }, der: { hombro: 2, codo: 0 }, piernaIzq: { cadera: 0, rodilla: 0, giroPie: 0 }, piernaDer: { cadera: 2, rodilla: 0, giroPie: 0 } }} cabeza={{ giro: 40 }} {...manolo} /></Giro>}</Giro>
    <Ramiro {...R} solo={['izq']} /><Nico {...N} solo={['der']} /></g>; };

/* Alguien empuja el carrito hacia la derecha (o a la izquierda con haciaIzq). children = la carga, con origen en el suelo del carrito: la plataforma está a 104. */
export const EmpujaCarrito = ({ quien = 'nico', x, y, e = 1, fase = 0.06, haciaIzq = false, rueda = 0, largo = 430, children, encima, ...props }) => {
  const P = QUIEN[quien], es = ESC[quien] * e, s = haciaIzq ? -1 : 1, manillar = 420, dist = quien === 'nico' ? 178 : 208, px = x, cx = x + s * (dist * es + (largo / 2 + 18) * e), m = (d) => ({ en: [dist - 12 + d, (manillar * e) / es - 8], tipo: 'agarrar', mira: -80 });
  const pose = camina(quien, fase, { torso: quien === 'nico' ? 15 : 10, haciaIzq, manoIzq: m(0), manoDer: m(8) });
  const Q = { x: px, y: quien === 'ramiro' ? y + 8 * e : y, esc: es, giro: 90 * s, pose, cabeza: { giro: 86 * s, ladeo: -5 * s }, ...props }, cerca = haciaIzq ? 'der' : 'izq';
  return <g><P {...Q} sin={[cerca]} /><Carrito x={cx} y={y} esc={e} largo={largo} manillar={manillar} rueda={rueda} voltea={haciaIzq}>{children}</Carrito><P {...Q} solo={[cerca]} />{encima}</g>; };
export { MEDIDAS, reflejar };
