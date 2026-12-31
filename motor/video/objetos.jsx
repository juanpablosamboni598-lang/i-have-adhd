// Objetos en la mano, y planos de detalle (PD): el objeto llena el centro y una mano con su manga lo sostiene.
import React from 'react';
import * as O from '../objetos/index.jsx';
import { Mano } from '../../elenco/src/manos.jsx';
import { Giro, Contorno, Vol, Linea } from '../../elenco/src/luz.jsx';
import { GorraSuelta } from '../../elenco/src/ramiro.jsx';
import { BoletoEntero } from '../../elenco/src/objetos.jsx';
import { suave as curva } from '../../elenco/src/geo.js';
const M = (b) => { const m = (b && b.marcas) || []; const q = (s) => (m.some((x) => String(x).includes(s)) ? 0.8 : 0); return { polvo: q('polvo'), zapato: q('zapat') || q('huella') || q('cuña'), cafe: q('caf') || q('taza'), resta: q('resta'), arrugas: Math.min(0.8, m.length * 0.2) }; };
export const BoletoN = ({ estado, ...p }) => <O.Boleto {...M(estado)} {...(estado?.cortado ? { lado: 'izq' } : {})} {...p} />;
/** Lo que va en la mano: coordenadas de la mano del elenco (dedos hacia abajo) */
export const enMano = (o, estado) => ({
  boleto: () => <g transform="translate(34 104) rotate(-64) scale(.36)"><BoletoN estado={estado} /></g>, boleto_senora: () => undefined, boleto_mujer: () => undefined,
  medio_boleto_gorra: () => <g transform="translate(26 96) rotate(-64) scale(.36)"><O.MedioBoleto /></g>, medio_boleto_manolo: () => <g transform="translate(26 96) rotate(-64) scale(.36)"><O.MedioBoleto /></g>, medio_boleto_nico: () => <g transform="translate(26 96) rotate(-64) scale(.36)"><O.Boleto lado="izq" /></g>,
  celular: () => <g transform="translate(6 60) rotate(180) scale(.42)"><O.Celular /></g>, llavero: () => <g transform="translate(2 62) scale(.8)"><O.AroLlaves n={9} /></g>, llave: () => <g transform="translate(2 60) scale(.8)"><O.LlaveSola /></g>, linterna: () => <g transform="translate(20 46) scale(.8)"><O.LinternaSola haz={300} /></g>,
  taza_uno: () => <g transform="translate(4 96) rotate(180) scale(.8)"><O.Taza /></g>, taza_dos: () => <g transform="translate(4 96) rotate(180) scale(.8)"><O.Taza color="#D9C7A8" franja="#8E3442" /></g>, moneda: () => <g transform="translate(13 42) scale(.6)"><O.Moneda /></g>, auricular: () => <g transform="translate(0 44) rotate(90) scale(.8)"><O.Auricular /></g>, periodico: () => <g transform="translate(0 60) rotate(180)"><O.Periodico /></g>, paraguas: () => <O.Paraguas />,
}[o] || (() => undefined))();
/** Mano con manga para los detalles. x, y = muñeca; dedos hacia abajo con rot 0 */
export const TELA = { nico: { manga: '#E0A336', puno: '#7A3E54', piel: '#F2C6A0', unna: '#FBDFC8' }, ramiro: { manga: '#4A7566', puno: '#345549', piel: '#9A5E3C', unna: '#C48A66' }, manolo: { manga: '#EDE6F2', puno: '#E2694A', piel: '#E9D3AE', madera: true }, senora_fila: { manga: '#C4587A', puno: '#8E3A58', piel: '#EFC3A0' } };
export const Brazo = ({ quien = 'nico', tipo = 'agarrar', x, y, rot = 0, esc = 3, voltea = false, objeto, largo = 260 }) => { const c = TELA[quien] || TELA.nico, m = curva([[-40, -largo, 0.7], [40, -largo, 0.7], [46, -160], [40, -76], [31, -26, 0.7], [-31, -26, 0.7], [-42, -76], [-48, -160]]), p = curva([[-33, -30, 0.7], [33, -30, 0.7], [29, 4, 0.7], [0, 9], [-29, 4, 0.7]]);
  return <Giro x={x} y={y} rot={rot} esc={esc} voltea={voltea}><Mano tipo={tipo} esc={1} piel={c.piel} unna={c.unna} madera={c.madera} trazo={4.6} fino={2} objeto={objeto} /><Contorno ds={[m, p]} w={4.6} /><Vol d={m} fill={c.manga} s={13} borde={3} /><Linea d="M-30 -120Q-8 -106 14 -116M28 -88Q10 -78 -4 -84" w={2.2} op={0.7} /><Vol d={p} fill={c.puno} s={8} borde={2.4} fino={2} /></Giro>; };
/** Qué se dibuja en grande en un plano de detalle. Devuelve null si no hay dibujo previsto */
export const detalle = (o, x) => { const { f, p } = x, e = { transform: `translate(960 ${540 + 5 * Math.sin(f / 21)}) rotate(${0.6 * Math.sin(f / 33)})` }, G = (s, n, dy = 0) => <g {...e}><g transform={`translate(0 ${dy}) scale(${s})`}>{n}</g></g>;
  const D = { cuaderno: () => G(2.35, <O.Cuaderno />), celular: () => G(2.7, <O.Celular />), boleto: () => G(3, <BoletoN estado={p.estado_boleto} />), medio_boleto_gorra: () => G(3, <O.MedioBoleto />), medio_boleto_manolo: () => G(3, <O.MedioBoleto />), medio_boleto_nico: () => G(3, <O.Boleto lado="izq" />), boleto_senora: () => G(3, <O.Boleto numero="0411" />), gorra: () => G(3.4, <GorraSuelta boleto />, 60), llavero: () => G(2.6, <O.AroLlaves n={12} meneo={3 * Math.sin(f / 9)} />, -120), llave: () => G(3, <O.LlaveSola />, -120), llave_bici: () => G(1.1, <O.LlaveSola />, -60), moneda: () => G(4, <O.Moneda canto={1} />), taza_uno: () => G(3.4, <O.Taza vapor={1} f={f} />, 150), taza_dos: () => G(3.4, <O.Taza color="#D9C7A8" franja="#8E3442" vapor={1} f={f} />, 150), linterna: () => G(3, <O.LinternaSola />), periodico: () => G(2.8, <O.Periodico />), telefono_disco: () => G(3.6, <O.Telefono f={f} />, 180), auricular: () => G(3, <O.Auricular />), reloj_bolsillo: () => G(4.6, <O.RelojBolsillo min={x.min} />, 60), paraguas: () => G(3, <O.Paraguas />, 240) };
  return D[o] ? D[o]() : null; };
