// Actuación: claves en cuadros -> props del personaje. Los ojos van 4 cuadros antes que el cuerpo, la cabeza 2, los brazos 1 después. La cara cambia de golpe.
import React from 'react';
import { En } from '../fondos/Fondo.jsx';
import { Nico } from '../../elenco/src/nico.jsx'; import { Ramiro } from '../../elenco/src/ramiro.jsx'; import { Manolo } from '../../elenco/src/manolo.jsx';
import { Mujer, Senor, SenoraFila, Visitante, POSES_SEC } from '../../elenco/src/secundarios.jsx';
import { conVida, bocaDe, poseGuion, espejoProps, contraposto } from '../../elenco/src/poses.js';
import { expresion as leeExp } from '../../elenco/src/cara.jsx';
import { golpe, mezX, pico, lim } from './curvas.js';
export const COMP = { nico: Nico, ramiro: Ramiro, manolo: Manolo, ramiro_joven: Ramiro, mujer_sombrero: Mujer, senora_fila: SenoraFila, senor_retrato: Senor, abuelo: (p) => <Visitante quien="abuelo" {...p} />, alto: (p) => <Visitante quien="alto" {...p} />, vestido: (p) => <Visitante quien="vestido" {...p} />, nina: (p) => <Visitante quien="nina" {...p} /> };
const SEC = { mujer_sombrero: 'mujer', senora_fila: 'fila', senor_retrato: 'senor' }, SEM = { nico: 3, ramiro: 8, manolo: 5, ramiro_joven: 8, senora_fila: 11, mujer_sombrero: 13, abuelo: 17, alto: 19, vestido: 23, nina: 29 };
const CUERPO = ['giro', 'pose', 'cabeza', 'mirada', 'expresion', 'en', 'f', 'anti', 'dur', 'pasa', 'asienta', 'parpadea', 'lento'];
/** Pose por nombre, volteada hacia el lado que haga falta: lado −1 izquierda, 1 derecha */
export const pose = (quien, nombre, lado) => { const s = SEC[quien]; let p = s ? POSES_SEC[s]?.[nombre] || POSES_SEC[s]?.reposo : poseGuion(quien, nombre) || poseGuion(quien, 'reposo'); p = { giro: 0, ...p }; p = { ...p, cabeza: { giro: p.giro || 0, ladeo: 0, cabeceo: 0, ...p.cabeza }, mirada: p.mirada || [0, 0] }; if (!p.pose && quien !== 'manolo') p.pose = {}; const g = p.giro || p.cabeza.giro || 0; if (lado && ((Math.abs(g) > 12 && Math.sign(g) !== lado) || (nombre === 'senala' && lado < 0))) p = espejoProps(p); return p; };
/** De pie, vuelto un poco hacia un lado */
export const dePie = (quien, giro = 0, o = {}) => ({ giro, pose: SEC[quien] ? {} : contraposto(quien, { peso: giro < 0 ? 'der' : 'izq', giro }), cabeza: { giro, ladeo: 0, cabeceo: 0 }, mirada: [0, 0], expresion: 'neutra', ...o });
/* actua: claves = [{ f, ...props de pose, anti, dur, pasa, lento }]. La primera es el estado inicial. Cada clave solo trae lo que cambia.
   lento: n = giro tranquilo en n cuadros, sin anticipación. */
// Con giro negativo el dibujo se refleja entero (chapa, bolso, boleto de la gorra). Un giro 0 toma el lado del que viene después, para que nada salte de lado a mitad de un gesto
const conLado = (K) => { let s = 0; return [...K].reverse().map((k) => { if (k.giro === undefined) return k; if (Math.abs(k.giro) >= 3) { s = Math.sign(k.giro); return k; } return s < 0 ? { ...k, giro: -0.01 } : k; }).reverse(); };
export const actua = ({ quien, claves, f, t, vida = 1, semilla, habla, palabras, fps = 30, suma }) => {
  claves = conLado(claves); let c = { ...claves[0] }, parpadeo = 1; const resto = {}; const copia = (k) => { for (const q in k) if (!CUERPO.includes(q)) resto[q] = k[q]; }; copia(claves[0]);
  for (const k of quien === 'manolo' ? [] : claves.slice(1)) { const o = k.lento ? { anti: 0, dur: k.lento, pasa: 0.025, asienta: 8, atras: 0 } : { anti: k.anti ?? 3, dur: k.dur ?? 5, pasa: k.pasa ?? 0.09, asienta: k.asienta ?? 9 }, g = (d) => golpe(f - k.f - d, o), L = k.lento ? 5 : 1;
    const cab = k.cabeza && { ...c.cabeza, ...k.cabeza };
    if (k.pose) { const p = c.pose || {}, u = g(0), b = g(1), m = mezX(p, { ...k.pose }, u); m.izq = mezX(p.izq, k.pose.izq, b); m.der = mezX(p.der, k.pose.der, b); c.pose = m; }
    if (k.giro !== undefined) c.giro = mezX(c.giro || 0, k.giro, k.lento ? g(3) : g(0));
    if (cab) { const gira = Math.abs((cab.giro || 0) - (c.cabeza?.giro || 0)) > 26; c.cabeza = mezX(c.cabeza, cab, g(-2)); if (gira && k.parpadea !== false) { const d = f - k.f + 2; if (d >= 0 && d < 4) parpadeo = [0.4, 0, 0.1, 0.6][Math.floor(d)]; } }
    if (k.mirada) c.mirada = mezX(c.mirada || [0, 0], k.mirada, golpe(f - k.f + 3 + L, { anti: 0, dur: 2, pasa: 0 }));
    if (k.expresion !== undefined && f >= k.f - 1) c.expresion = k.expresion;
    if (f >= k.f + (k.cambia ?? 0)) copia(k); }
  let p = { ...resto, giro: c.giro || 0, pose: c.pose || {}, cabeza: c.cabeza || {}, mirada: c.mirada || [0, 0], expresion: c.expresion };
  if (suma && quien !== 'manolo') { p = { ...p, giro: p.giro + (suma.giro || 0), pose: { ...p.pose, sube: (p.pose.sube || 0) + (suma.sube || 0), torso: (p.pose.torso || 0) + (suma.torso || 0), mueve: (p.pose.mueve || 0) + (suma.mueve || 0), hombros: (p.pose.hombros || 0) + (suma.hombros || 0) }, cabeza: { ...p.cabeza, cabeceo: (p.cabeza.cabeceo || 0) + (suma.cabeceo || 0), ladeo: (p.cabeza.ladeo || 0) + (suma.ladeo || 0), giro: (p.cabeza.giro ?? p.giro) + (suma.cabeza || 0) } }; if (suma.mirada) p.mirada = [p.mirada[0] + suma.mirada[0], p.mirada[1] + suma.mirada[1]]; }
  if (quien === 'manolo') return { ...p, expresion: p.expresion || 'neutra' }; // Manolo no se mueve nunca en cuadro
  if (habla && habla.length) { p.boca = bocaDe(habla, t); let a = 0; (palabras || []).forEach(([w, t0], i) => { if (w.length > 3) a += pico((t - t0) * fps - 1, 2, 7) * (i % 2 ? 0.75 : 1); }); if (a) { const e = leeExp(p.expresion); p.expresion = { ...e, ceja: { ...e.ceja, alto: e.ceja.alto + 3.5 * a } }; p.cabeza = { ...p.cabeza, cabeceo: (p.cabeza.cabeceo || 0) + 3.4 * a, ladeo: (p.cabeza.ladeo || 0) + 0.8 * a }; p.pose = { ...p.pose, torso: (p.pose.torso || 0) + 0.7 * a * Math.sign(p.giro || 1) }; } }
  p.parpadeo = Math.min(parpadeo, p.parpadeo ?? 1); return vida > 0 ? conVida(p, t, semilla ?? SEM[quien] ?? 4, vida * 1.25) : p;
};
/** Personaje puesto en el decorado. plano={{ x, y, esc }} (planos.json) o x, z en metros */
export const Actor = ({ quien, props: { objetoIzq, objetoDer, ...props }, plano, x, y, z, alto = 1080, recorta, girar = 0, ...en }) => { const K = COMP[quien], lejos = plano && plano.y > alto + 60;
  return <En quien={quien === 'ramiro_joven' ? 'ramiro' : quien} plano={plano} x={x} y={y} z={z} ancho={quien.startsWith('ramiro') ? 0.42 : 0.3} proyectada={lejos ? false : undefined} sombra={lejos ? 0 : 1} {...en}>{(s) => { const n = <K {...props} objetoIzq={objetoIzq} objetoDer={objetoDer} x={s.x} y={s.y} esc={s.esc} />, q = girar ? <g transform={`rotate(${girar} ${s.x} ${s.y})`}>{n}</g> : n; return recorta ? <g clipPath={`url(#${recorta})`}>{q}</g> : q; }}</En>; };
