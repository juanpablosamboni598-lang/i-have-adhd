// hojas.jsx: hojas de personaje del elenco propio (frente, lado y 3 expresiones). HOJA-X, HOJA-S, HOJA-MT, HOJA-K, HOJA-MA y ELENCO.
import React from 'react';
import { registerRoot, Composition, AbsoluteFill, staticFile, delayRender, continueRender } from 'remotion';
import { PJE, DefsElenco, CuerpoE } from './elenco.jsx';
if (typeof document !== 'undefined') {
  const hf = delayRender('fuentes');
  Promise.all([['Lilita One', 'fonts/lilita400.woff2', '400'], ['Fredoka', 'fonts/fredoka700.woff2', '700']]
    .map(([n, f, w]) => new FontFace(n, `url(${staticFile(f)})`, { weight: w }).load().then((ff) => document.fonts.add(ff))))
    .then(() => continueRender(hf)).catch(() => continueRender(hf));
}
const W = 1920, H = 1080, TIT = "'Lilita One', sans-serif";
const Defs = () => <><DefsElenco /><defs><filter id="rim3" x="-20%" y="-20%" width="140%" height="140%">
  <feMorphology in="SourceAlpha" operator="dilate" radius="4" result="d" /><feGaussianBlur in="d" stdDeviation="2" result="ds" />
  <feFlood floodColor="#FFF1E8" floodOpacity="0.92" /><feComposite in2="ds" operator="in" result="b" />
  <feGaussianBlur in="d" stdDeviation="11" result="g" /><feFlood floodColor="#FFE3D6" floodOpacity="0.4" /><feComposite in2="g" operator="in" result="h" />
  <feMerge><feMergeNode in="h" /><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
  <linearGradient id="fh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#6C7FA6" /><stop offset="1" stopColor="#3F4C70" /></linearGradient></defs></>;
const EXPS = { X: ['feliz', 'nervioso', 'sorprendido'], S: ['feliz', 'avergonzado', 'enojado'], MT: ['feliz', 'sorprendido', 'triste'], K: ['picaro', 'enojado', 'asustado'], MA: ['sonrisa', 'enamorado', 'enojado'] };
const NOM = { feliz: 'FELIZ', nervioso: 'NERVIOSO', sorprendido: 'SORPRENDIDO', avergonzado: 'CON VERGÜENZA', enojado: 'ENOJO', triste: 'TRISTE', picaro: 'BURLÓN', asustado: 'ASUSTADO', sonrisa: 'SONRISA', enamorado: 'ENTERNECIDA' };
const Txt = ({ x, y, s = 30, c = '#FFF6E8', children }) => <text x={x} y={y} textAnchor="middle" fontFamily={TIT} fontSize={s} fill={c} letterSpacing="1">{children}</text>;
const Hoja = ({ who }) => { const p = PJE[who]; return <AbsoluteFill><svg viewBox={`0 0 ${W} ${H}`} width={W} height={H}><Defs /><rect width={W} height={H} fill="url(#fh)" /><rect y="930" width={W} height="150" fill="#2C3654" />
  <g transform={`translate(330 960) scale(${who === 'K' ? 0.87 : 0.96})`}><CuerpoE who={who} exp="sonrisa" t={0.6} /></g><g transform={`translate(790 960) scale(${who === 'K' ? 0.87 : 0.96})`}><CuerpoE who={who} exp="sonrisa" t={0.6} vista="lado" /></g>
  {EXPS[who].map((e, i) => { const cx = [1270, 1680, 1475][i], y0 = [70, 70, 560][i]; return <g key={e}><clipPath id={`c${i}`}><rect x={cx - 190} y={y0} width="380" height="400" rx="28" /></clipPath><rect x={cx - 190} y={y0} width="380" height="400" rx="28" fill="#8B9CC2" /><g clipPath={`url(#c${i})`}><g transform={`translate(${cx} ${y0 + (who === 'K' ? 620 : 678)}) scale(${who === 'K' ? 0.62 : 0.77})`}><CuerpoE who={who} exp={e} t={0.6} /></g></g><rect x={cx - 190} y={y0} width="380" height="400" rx="28" fill="none" stroke="#FFF1E8" strokeWidth="6" /><Txt x={cx} y={y0 + 440}>{NOM[e]}</Txt></g>; })}
  <Txt x={560} y={84} s={74} c="#FFD23F">{p.nombre}</Txt><Txt x={330} y={1030}>DE FRENTE</Txt><Txt x={790} y={1030}>DE LADO</Txt>
</svg></AbsoluteFill>; };
const Elenco = () => <AbsoluteFill><svg viewBox={`0 0 ${W} ${H}`} width={W} height={H}><Defs /><rect width={W} height={H} fill="url(#fh)" /><rect y="900" width={W} height="180" fill="#2C3654" />
  {['MA', 'X', 'S', 'MT', 'K'].map((w, i) => <g key={w} transform={`translate(${220 + i * 370} 950) scale(0.93)`}><CuerpoE who={w} t={0.6 + i} exp={['sonrisa', 'nervioso', 'feliz', 'sorprendido', 'picaro'][i]} pose={['cadera', 'cara', 'saluda', 'arriba', 'cadera'][i]} k={0} /></g>)}
  {['MA', 'X', 'S', 'MT', 'K'].map((w, i) => <Txt key={w} x={220 + i * 370} y={1030} s={40}>{PJE[w].nombre}</Txt>)}</svg></AbsoluteFill>;
// Mismo encuadre que dos cuadros de la referencia, para la comparación lado a lado
const Compara = ({ n }) => <AbsoluteFill><svg viewBox={`0 0 ${W} ${H}`} width={W} height={H}><Defs /><rect width={W} height={H} fill="#8A5136" />{Array.from({ length: 9 }).map((_, i) => <g key={i}><rect y={i * 130} width={W} height="126" fill={i % 2 ? '#7E4630' : '#935A3C'} /><rect y={i * 130 + 120} width={W} height="8" fill="#4E281C" /></g>)}
  {n === 1 ? <><g transform="translate(330 1500) scale(1.42)"><CuerpoE who="S" exp="feliz" t={0.4} pose="cadera" /></g><g transform="translate(1610 1500) scale(1.42)"><CuerpoE who="MA" exp="nervioso" t={0.9} /></g><g transform="translate(960 1500) scale(1.42)"><CuerpoE who="X" exp="sonrisa" t={0.6} pose="saluda" /></g></>
    : <><g transform="translate(560 1130) scale(0.98)"><CuerpoE who="MT" exp="sorprendido" t={0.6} /></g><g transform="translate(1180 1130) scale(1.02)"><CuerpoE who="K" exp="picaro" t={0.6} pose="senala" /></g></>}
  <rect width={W} height={H} fill="#5A2A1A" opacity="0.14" style={{ mixBlendMode: 'multiply' }} /></svg></AbsoluteFill>;
registerRoot(() => <>{[1, 2].map((n) => <Composition key={n} id={`COMPARA-${n}`} component={Compara} defaultProps={{ n }} durationInFrames={1} fps={30} width={W} height={H} />)}{Object.keys(PJE).map((w) => <Composition key={w} id={`HOJA-${w}`} component={Hoja} defaultProps={{ who: w }} durationInFrames={1} fps={30} width={W} height={H} />)}
  <Composition id="ELENCO" component={Elenco} durationInFrames={1} fps={30} width={W} height={H} /></>);
