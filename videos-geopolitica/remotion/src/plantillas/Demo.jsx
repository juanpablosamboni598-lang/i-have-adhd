import React from 'react';
import {AbsoluteFill, Sequence} from 'remotion';
import {Fuentes} from './Fuentes';
import {Planos} from './Planos';
import {Camara} from './Camara';
import {Parallax} from './Parallax';
import {Subtitulos} from './Subtitulos';
import {PasoColor} from './PasoColor';
import {CalendarioSticker} from './CalendarioSticker';

// Demo de las plantillas con capas de prueba hechas con código. En un video real cada capa es una
// ilustración PNG (fondo, personaje con alfa, primer plano) generada con los prompts de referencias/shorts.md.
const Fondo = ({tono}) => (
  <AbsoluteFill style={{background: `linear-gradient(180deg, ${tono} 0%, #F0A040 70%, #5A2A1A 100%)`}}>
    <div style={{position: 'absolute', left: '12%', top: '14%', width: '30%', height: '26%', background: '#3B2A6E',
      border: '8px solid #1B1020', borderRadius: 18, boxShadow: 'inset 0 0 60px #F6C531'}} />
  </AbsoluteFill>
);
const Personaje = () => (
  <AbsoluteFill>
    <div style={{position: 'absolute', left: '50%', top: '47%', width: '66%', aspectRatio: '1', transform: 'translate(-50%,-60%)',
      borderRadius: '50%', background: 'radial-gradient(circle at 35% 30%, #EEEDF9, #D9D7EF 55%, #A9A6D6)', border: '12px solid #1B1020'}}>
      {[34, 58].map((l) => <div key={l} style={{position: 'absolute', left: `${l}%`, top: '50%', width: '10%', height: '18%', background: '#111', borderRadius: '50%'}} />)}
    </div>
    <div style={{position: 'absolute', left: '50%', top: '66%', width: '36%', height: '40%', transform: 'translateX(-50%)',
      borderRadius: '45% 45% 10% 10%', background: '#D9362B', border: '12px solid #1B1020'}} />
  </AbsoluteFill>
);
const PrimerPlano = () => (
  <div style={{position: 'absolute', left: '-8%', bottom: '-4%', width: '34%', height: '30%', background: '#7A3A20', borderRadius: '40%', border: '10px solid #1B1020'}} />
);
const escena = (tono, prof = 1) => () => (
  <Camara pushIn={0.06} sacudidas={tono === '#C9563B' ? [{seg: 0.4, fuerza: 22}] : []}>
    <Parallax mov={{x: -60 * prof, y: 0}} capas={[
      {prof: 0.15, render: () => <Fondo tono={tono} />},
      {prof: 1, render: () => <Personaje />},
      {prof: 1.6, blur: 14, render: () => <PrimerPlano />},
    ]} />
  </Camara>
);

export const PALABRAS_DEMO = [
  {t: '¿Qué', ini: 0.1, fin: 0.3}, {t: 'pasaría', ini: 0.3, fin: 0.6}, {t: 'si...', ini: 0.6, fin: 0.9},
  {t: 'tu', ini: 1.1, fin: 1.25}, {t: 'amigo', ini: 1.25, fin: 1.6, clave: true},
  {t: 'nunca', ini: 2.0, fin: 2.3}, {t: 'contestara?', ini: 2.3, fin: 2.9, clave: true},
  {t: 'Día', ini: 3.3, fin: 3.5}, {t: 'uno:', ini: 3.5, fin: 3.8}, {t: 'silencio', ini: 3.9, fin: 4.5, clave: true},
  {t: 'Día', ini: 5.2, fin: 5.4}, {t: 'siete:', ini: 5.4, fin: 5.8}, {t: 'pánico', ini: 5.9, fin: 6.6, clave: true},
];
export const PLANOS_DEMO = [
  {dur: 1.0, entrada: 'zoomPunch', render: escena('#E58A4A')},
  {dur: 2.2, entrada: 'whipPan', render: escena('#C9563B')},
  {dur: 1.8, entrada: 'lineas', render: escena('#E0A060', 1.4)},
  {dur: 2.0, entrada: 'corte', render: escena('#8A4A9A')},
];

export const DemoPlantillas = () => (
  <AbsoluteFill>
    <Fuentes />
    <PasoColor canal="shorts">
      <Planos planos={PLANOS_DEMO} />
      {/* sticker: día 1 en el plano 3 y día 7 en el plano 4 */}
      <SequenceSticker />
    </PasoColor>
    <Subtitulos palabras={PALABRAS_DEMO} canal="shorts" />
  </AbsoluteFill>
);
const SequenceSticker = () => (
  <>
    <Sequence from={192} durationInFrames={108}><CalendarioSticker dia={1} /></Sequence>
    <Sequence from={300} durationInFrames={120}><CalendarioSticker dia={7} /></Sequence>
  </>
);
