// El pasillo pintado (pintar.py), por capas de profundidad. zoom y dx/dy se multiplican por la profundidad de cada capa: paralaje.
//   fondo ×1 · medio ×1,15 · personajes ×1,3 (Capa prof) · cerca ×1,5
import React from 'react';
import { Img, continueRender, delayRender } from 'remotion';
import g1f from './pintura/g1_fondo.png'; import g1m from './pintura/g1_medio.png'; import l1n from './pintura/g1_luz_noche.png'; import h1n from './pintura/g1_haz_noche.png'; import l1d from './pintura/g1_luz_dia.png'; import h1d from './pintura/g1_haz_dia.png';
import g2f from './pintura/g2_fondo.png'; import g2m from './pintura/g2_medio.png'; import g2c from './pintura/g2_cerca.png'; import l2 from './pintura/g2_luz.png'; import h2 from './pintura/g2_haz.png';
import g3f from './pintura/g3_fondo.png'; import g3m from './pintura/g3_medio.png'; import l310 from './pintura/g3_luz10.png'; import h310 from './pintura/g3_haz10.png'; import l35 from './pintura/g3_luz5.png'; import h35 from './pintura/g3_haz5.png';
import aguada from './pintura/aguada.png'; import tiza from './pintura/tiza.png';
import { camara } from './mundo';
export const AGUADA = aguada, TIZA = tiza, PROF = { fondo: 1, medio: 1.15, personaje: 1.3, cerca: 1.5 };
// las dos texturas que se usan dentro de SVG se cargan antes del primer cuadro (Remotion no espera a <image>)
if (typeof document !== 'undefined') [aguada, tiza].forEach((u) => { const h = delayRender('textura'), i = new Image(); i.onload = () => i.decode().finally(() => continueRender(h)); i.src = u; });
// Las mismas cámaras de pintar.py: sirven para poner personajes en metros
export const CAM = { g1: camara({ h: 1.5, f: 1075, vy: 760, z: -1 }), g2: camara({ h: 2.15, f: 1650, vy: 700, z: -2.5 }), g3: camara({ h: 1.5, f: 1650, vy: 830, z: 0 }) };
const G = { g1: { f: g1f, m: g1m, luces: { noche: [l1n, h1n], dia: [l1d, h1d] } }, g2: { f: g2f, m: g2m, c: g2c, luces: { noche: [l2, h2] } }, g3: { f: g3f, m: g3m, luces: { 10: [l310, h310], 5: [l35, h35] } } };
const todo = { position: 'absolute', left: 0, top: 0, width: 1080, height: 1920 };
const mueve = (g, p, { zoom = 1, dx = 0, dy = 0 }) => ({ ...todo, transform: `translate(${dx * p}px,${dy * p}px) scale(${1 + (zoom - 1) * p})`, transformOrigin: `540px ${CAM[g].vy}px` });
const gris = (a) => (a ? `grayscale(${0.88 * a})` : '');
const Haz = ({ src, op, color, est }) => <div style={{ ...est, isolation: 'isolate', background: color, mixBlendMode: 'screen', opacity: op }}><Img src={src} style={{ ...todo, mixBlendMode: 'multiply' }} /></div>;
// luz: noche | dia (g1), noche (g2), 10 | 5 (g3) · foco 0…1 = la lámpara falla · suelo = sombras proyectadas (SVG) · destello 0…0,6 = golpe, solo en el fondo
export const Fondo = ({ g, luz = 'noche', foco = 1, haz = 0.3, zoom = 1, dx = 0, dy = 0, apagado = 0, desenfoque = 0, brillo = 1, ambiente = '#4A4C66', suelo, destello = 0, reencuadre = '' }) => {
  const c = { zoom, dx, dy }, B = mueve(g, PROF.fondo, c), [L, H] = G[g].luces[luz], f = [`brightness(${brillo})`, gris(apagado), desenfoque ? `blur(${desenfoque}px)` : ''].join(' ').trim();
  return <div style={{ ...todo, isolation: 'isolate', filter: f, transform: `${reencuadre} scale(${1 + desenfoque * 0.006})`, transformOrigin: '540px 800px' }}>
    <Img src={G[g].f} style={B} />
    <Img src={G[g].m} style={mueve(g, PROF.medio, c)} />
    {suelo ? <svg viewBox="0 0 1080 1920" style={{ ...B, mixBlendMode: 'multiply', overflow: 'visible' }}>{suelo}</svg> : null}
    <div style={{ ...B, isolation: 'isolate', background: ambiente, mixBlendMode: 'multiply' }}><Img src={L} style={{ ...todo, opacity: foco }} /></div>
    {haz ? <Haz src={H} op={haz * foco} color="#FFD9A0" est={B} /> : null}
    {destello ? <div style={{ ...todo, background: '#FFFDF4', opacity: destello }} /> : null}
  </div>;
};
// El mismo haz, pero por delante de quien está dentro de la luz
export const HazDelante = ({ g, luz = 'noche', op = 0.12, apagado = 0, zoom, dx, dy }) => <div style={{ ...todo, mixBlendMode: 'screen', filter: gris(apagado) || undefined }}><Haz src={G[g].luces[luz][1]} op={op} color="#FFD9A0" est={mueve(g, 1, { zoom, dx, dy })} /></div>;
// Primer término, solo en g2 (ya sale desenfocado de pintar.py): va delante de los personajes
export const Cerca = ({ g, apagado = 0, brillo = 0.5, zoom, dx, dy }) => <Img src={G[g].c} style={{ ...mueve(g, PROF.cerca, { zoom, dx, dy }), filter: `brightness(${brillo}) ${gris(apagado)}` }} />;
