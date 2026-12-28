// Los fondos pintados (pintar.py), por capas de profundidad. zoom y dx/dy se multiplican por la profundidad de cada capa: paralaje.
//   fondo ×1 · medio ×1,15 · personajes ×1,3 (Capa prof) · cerca ×1,5
import React from 'react';
import { Img, continueRender, delayRender } from 'remotion';
import g1f from './pintura/g1_fondo.png'; import g1m from './pintura/g1_medio.png'; import l1 from './pintura/g1_luz_noche.png'; import h1 from './pintura/g1_haz_noche.png';
import g4f from './pintura/g4_fondo.png'; import g4m from './pintura/g4_medio.png'; import g4c from './pintura/g4_cerca.png'; import l4 from './pintura/g4_luz_dia.png'; import h4 from './pintura/g4_haz_dia.png';
import g2f from './pintura/g2_fondo.png'; import l2 from './pintura/g2_luz.png'; import h2 from './pintura/g2_haz.png';
import g3f10 from './pintura/g3_fondo10.png'; import g3f5 from './pintura/g3_fondo5.png'; import l310 from './pintura/g3_luz10.png'; import h310 from './pintura/g3_haz10.png'; import l35 from './pintura/g3_luz5.png'; import h35 from './pintura/g3_haz5.png';
import aguada from './pintura/aguada.png';
import { camara } from './mundo';
export const AGUADA = aguada, PROF = { fondo: 1, medio: 1.15, personaje: 1.3, cerca: 1.5 };
// la textura que se usa dentro de SVG se carga antes del primer cuadro (Remotion no espera a <image>)
if (typeof document !== 'undefined') { const h = delayRender('textura'), i = new Image(); i.onload = () => i.decode().finally(() => continueRender(h)); i.src = aguada; }
// Las mismas cámaras de pintar.py: sirven para poner personajes en metros
export const CAM = { g1: camara({ x: -1.2, h: 1.5, z: -0.6, f: 1120, vy: 800, yaw: 25 }), g4: camara({ x: 1.15, h: 1.5, z: -0.35, f: 1120, vy: 770, yaw: -19 }), g2: camara({ x: 1.1, h: 1.95, z: -2.75, f: 1480, vy: 740, yaw: -9 }), g3: camara({ x: -0.9, h: 1.5, z: 0, f: 1480, vy: 830, yaw: 10 }) };
export const G = { g1: { f: g1f, m: g1m, luces: { noche: [l1, h1] } }, g4: { f: g4f, m: g4m, c: g4c, luces: { dia: [l4, h4] } }, g2: { f: g2f, luces: { noche: [l2, h2] } }, g3: { luces: { 10: [l310, h310, g3f10], 5: [l35, h35, g3f5] } } };
const todo = { position: 'absolute', left: 0, top: 0, width: 1080, height: 1920 };
const mueve = (g, p, { zoom = 1, dx = 0, dy = 0 }) => ({ ...todo, transform: `translate(${dx * p}px,${dy * p}px) scale(${1 + (zoom - 1) * p})`, transformOrigin: `540px ${CAM[g].vy}px` });
const Haz = ({ src, op, color, est }) => <div style={{ ...est, isolation: 'isolate', background: color, mixBlendMode: 'screen', opacity: op }}><Img src={src} style={{ ...todo, mixBlendMode: 'multiply' }} /></div>;
// Los mapas de luz van guardados entre 0 y 1,15 (por eso el ×1,15). luz: noche (g1, g2), dia (g4), 10 | 5 (g3) · foco 0…1 = la lámpara falla · suelo = sombras proyectadas (SVG) · destello = golpe, solo en el fondo
export const Fondo = ({ g, luz = 'noche', foco = 1, haz = 0.2, zoom = 1, dx = 0, dy = 0, desenfoque = 0, brillo = 1, ambiente = '#3C4470', suelo, destello = 0, reencuadre = '' }) => {
  const c = { zoom, dx, dy }, B = mueve(g, PROF.fondo, c), [L, H, F] = G[g].luces[luz], f = [`brightness(${1.15 * brillo})`, desenfoque ? `blur(${desenfoque}px)` : ''].join(' ').trim();
  return <div style={{ ...todo, isolation: 'isolate', filter: f, transform: `${reencuadre} scale(${1 + desenfoque * 0.006})`, transformOrigin: '540px 800px' }}>
    <Img src={F || G[g].f} style={B} />
    {suelo ? <svg viewBox="0 0 1080 1920" style={{ ...B, mixBlendMode: 'multiply', overflow: 'visible' }}>{suelo}</svg> : null}
    {G[g].m ? <Img src={G[g].m} style={mueve(g, PROF.medio, c)} /> : null}
    <div style={{ ...B, isolation: 'isolate', background: ambiente, mixBlendMode: 'multiply' }}><Img src={L} style={{ ...todo, opacity: foco }} /></div>
    {haz ? <Haz src={H} op={haz * foco} color="#FFD9A0" est={B} /> : null}
    {destello ? <div style={{ ...todo, background: '#FFFDF4', opacity: destello }} /> : null}
  </div>;
};
// El mismo haz, pero por delante de quien está dentro de la luz
export const HazDelante = ({ g, luz = 'noche', op = 0.12, zoom, dx, dy }) => <Haz src={G[g].luces[luz][1]} op={op} color="#FFD9A0" est={mueve(g, 1, { zoom, dx, dy })} />;
// Primer término, solo en g4: va delante de los personajes
export const Cerca = ({ g, foco = 1, zoom, dx, dy }) => <Img src={G[g].c} style={{ ...mueve(g, PROF.cerca, { zoom, dx, dy }), filter: `brightness(${0.95 * (0.36 + 0.64 * foco)})` }} />;
