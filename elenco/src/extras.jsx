// Hojas nuevas: node foto.mjs extras hojas/extras.png · node foto.mjs guion hojas/guion_poses.png
import React from 'react';
import { Luz, crearLuz, Giro } from './luz.jsx';
import { Mano } from './manos.jsx';
import { expresion } from './cara.jsx';
import { Nico, CabezaNico, COLOR_NICO } from './nico.jsx';
import { Ramiro, CabezaRamiro } from './ramiro.jsx';
import { Manolo, CabezaManolo, COLOR_MANOLO, EXPRESIONES_MANOLO } from './manolo.jsx';
import { Silla, BoletoEntero, Moneda, PeriodicoDoblado } from './objetos.jsx';
import { Abrazo, Carga, EmpujaCarrito, ESC } from './escenas.jsx';
import { POSES_EXTRA as X, GUION_POSES as G, camina, corre, contraposto, poseIK } from './poses.js';
const W = 2700, PAPEL = '#EDE7F0', TINTA = '#2A1F42', GRIS = '#6D6288';
const Txt = ({ x, y, t, s = 28, b = 600, c = TINTA, a = 'middle' }) => <text x={x} y={y} fontFamily="Inter Display, Inter, sans-serif" fontSize={s} fontWeight={b} fill={c} textAnchor={a}>{t}</text>;
const Sec = ({ y, t }) => <g><Txt x={70} y={y} t={t} s={34} b={800} a="start" /><path d={`M70 ${y + 16}H${W - 70}`} stroke="#B9AECB" strokeWidth="3" /></g>;
const Som = ({ x, y, r = 105 }) => <ellipse cx={x} cy={y + 2} rx={r} ry={11} fill="#C6BAD3" />;
const QUIEN = { nico: Nico, ramiro: Ramiro, manolo: Manolo };
const Marco = ({ x, y, e }) => { const a = 895 * e + 8, d = `M${x - 150} ${y + 4}V${y - a}H${x + 150}V${y + 4}Z`; return <g fill="none"><path d={d} stroke={TINTA} strokeWidth="26" /><path d={d} stroke="#E3B34F" strokeWidth="15" /></g>; };
const Fila = ({ y, q, e, lista }) => { const P = QUIEN[q]; return <g>{lista.map(([t, x, p, o = {}]) => <g key={t}><Som x={x + (o.sx || 0)} y={y} r={o.r} />{o.silla && <Silla x={x} y={y} esc={e} asiento={175} />}{o.marco && <Marco x={x} y={y} e={e} />}<P x={x} y={y + (q === 'ramiro' ? 8 * e : 0)} esc={ESC[q] * e} {...p} /><Txt x={x + (o.sx || 0)} y={y + 50} t={t} /></g>)}</g>; };
const F8 = [0, 1, 2, 3, 4, 5, 6, 7], neu = () => { const e = expresion('neutra'); return { ex: e, bocaForma: e.boca }; };
const CabN = (p) => <CabezaNico {...neu()} {...p} />, CabR = (p) => <CabezaRamiro {...neu()} {...p} />;
const EXP = [['brillantes', 'Ojos brillantes'], ['conmovido', 'Conmovido'], ['ternura', 'Ternura contenida', [0, 0.4]], ['sonrisa_valiente', 'Sonrisa valiente'], ['culpable', 'Culpable'], ['verguenza', 'Vergüenza', [-0.3, 0.8]], ['susurro', 'Susurro', [0.5, 0]], ['ofendido', 'Orgullo ofendido', [0.8, -0.3]], ['orgulloso', 'Orgulloso'], ['esfuerzo', 'Esfuerzo'], ['carcajada', 'Carcajada']];
const yN = 860, yR = 1690, yM = 2560, yC = 3130, yK = 3720, yJ = 4660, yG = 5480, yA = 6045, yB = 6810, yE = 7065;
const Extras = () => <Luz.Provider value={crearLuz('dia')}><rect width={W} height="8040" fill={PAPEL} />
  <Txt x={70} y={112} t="Extras del elenco" s={84} b={900} a="start" /><Txt x={W - 70} y={106} t="Para «El museo cuenta tres». El diseño aprobado no cambia." s={30} b={500} a="end" c={GRIS} />
  <Sec y={190} t="Nico" />
  <Fila y={yN} q="nico" e={0.66} lista={[['En silla', 180, X.nico.sentadoSilla, { silla: 1, sx: 20 }], ['En el suelo', 480, X.nico.sentadoSuelo, { sx: 40 }], ['Arrodillado', 800, X.nico.arrodillado], ['Agachado', 1090, X.nico.agachado, { sx: 30 }], ['Brazo al máximo', 1390, X.nico.estirado, { sx: 30 }], ['Codo cerrado', 1790, X.nico.piensa], ['Peso en una pierna', 2110, { pose: contraposto('nico', { peso: 'der', k: 1.2 }), cabeza: { giro: 8, ladeo: -3 } }], ['Con el boleto', 2420, { expresion: 'curioso', pose: { ...contraposto('nico'), der: { hombro: 26, codo: 100, tipo: 'pinza' } }, objetoDer: <BoletoEntero x={36} y={104} rot={-64} /> }, { sx: 20 }]]} />
  <Sec y={yN + 130} t="Don Ramiro" />
  <Fila y={yR} q="ramiro" e={0.62} lista={[['En silla', 180, X.ramiro.sentadoSilla, { silla: 1, sx: 10 }], ['En el suelo', 480, X.ramiro.sentadoSuelo, { sx: 30, r: 140 }], ['Arrodillado', 850, X.ramiro.arrodillado, { r: 130 }], ['Agachado', 1160, X.ramiro.agachado, { sx: 20 }], ['Codo cerrado', 1490, X.ramiro.duda], ['Carcajada', 1800, X.ramiro.carcajada], ['Gorra en las manos', 2130, X.ramiro.gorraPecho], ['Gorra en una mano', 2440, { giro: 24, gorra: 'mano', expresion: 'tierno', pose: { ...contraposto('ramiro', { giro: 24 }), der: { hombro: 16, codo: 12, tipo: 'agarrar' } }, cabeza: { giro: 26, ladeo: 5 } }]]} />
  <Sec y={yR + 130} t="Manolo" />
  <Fila y={yM} q="manolo" e={0.58} lista={[['En silla', 170, X.manolo.sentadoSilla, { silla: 1, sx: 30 }], ['En el suelo', 460, X.manolo.sentadoSuelo, { sx: 90, r: 180 }], ['Arrodillado', 920, X.manolo.arrodillado, { r: 130 }], ['Agachado', 1230, X.manolo.agachado, { sx: 20 }], ['Palma arriba', 1520, { ...X.manolo.palma, objetoDer: <Moneda x={13} y={42} /> }, { sx: 20 }], ['Señala', 1840, X.manolo.senala, { sx: 20 }], ['Mano a la cara', 2180, X.manolo.pensativo], ['Marco de 1,60 m', 2490, X.manolo.marco, { marco: 1 }]]} />
  <Sec y={yM + 120} t="Caminar: 8 claves que se interpolan" />
  {F8.map((i) => <g key={i}><Som x={230 + i * 320} y={yC} r={95} /><Nico x={230 + i * 320} y={yC} esc={0.4} giro={90} pose={camina('nico', i / 8)} /><Txt x={230 + i * 320} y={yC + 42} t={String(i + 1)} s={24} c={GRIS} /></g>)}
  <Sec y={yC + 100} t="Correr: 8 claves que se interpolan" />
  {F8.map((i) => <g key={i}><Som x={230 + i * 320} y={yK} r={95} /><Ramiro x={230 + i * 320} y={yK + 3} esc={0.42} giro={90} expresion="asustado" pose={corre('ramiro', i / 8)} /><Txt x={230 + i * 320} y={yK + 42} t={String(i + 1)} s={24} c={GRIS} /></g>)}
  <Sec y={yK + 110} t="Juntos" />
  {[[320, 'Abrazo: no sabe dónde poner las manos'], [900, 'Abrazo: las pone'], [1610, 'Cargar entre dos'], [2390, 'Empujar el carrito']].map(([x, t]) => <g key={t}><Som x={x} y={yJ} r={x === 1610 ? 380 : 190} /><Txt x={x} y={yJ + 50} t={t} /></g>)}
  <Abrazo x={320} y={yJ} e={0.7} t={0} /><Abrazo x={900} y={yJ} e={0.7} /><Carga x={1610} y={yJ} e={0.68} /><EmpujaCarrito quien="nico" x={2230} y={yJ} e={0.7} boletoBoca largo={330} expresion="esfuerzo" />
  <Sec y={yJ + 130} t="Giro de perfil a espalda" />
  {['nico', 'ramiro', 'manolo'].flatMap((q, j) => [100, 125, 150, 180].map((g, i) => { const P = QUIEN[q], x = 170 + j * 880 + i * 205; return <g key={q + g}><Som x={x} y={yG} r={75} /><P x={x} y={yG} esc={0.5 * ESC[q]} giro={g} /><Txt x={x} y={yG + 42} t={`${g}°`} s={24} c={GRIS} /></g>; }))}
  <Sec y={yG + 120} t="Accesorios" />
  {[[<CabR boleto />, 'Medio boleto'], [<CabR boleto gorra={{ ladeo: 10 }} />, 'Gorra torcida'], [<CabR gorra={{ reves: true }} />, 'Gorra al revés'], [<CabR gorra="no" />, 'Sin gorra'], [<CabR gorra="no" giro={45} />, 'Tres cuartos'], [<CabR gorra="no" giro={180} />, 'De espaldas'], [<CabR joven />, 'Joven (recuerdo)'], [<CabR joven gorra="no" giro={45} />, 'Joven sin gorra'], [<CabN boleto />, 'Boleto en la boca'], [<CabN boleto giro={90} />, 'De perfil']].map(([c, t], i) => { const x = 195 + i * 257; return <g key={t}><Giro x={x} y={yA - 200} esc={1.02}>{c}</Giro><Txt x={x} y={yA - 40} t={t} s={26} /></g>; })}
  {[[190, 'Pañuelo', { panuelo: true, pose: contraposto('manolo', { k: 0.6 }) }], [530, 'Bufanda y lentes', { bufanda: true, lentes: true, giro: 30, cabeza: { giro: 24 } }], [910, 'El periódico de ayer', { bufanda: true, lentes: true, periodico: true, pose: poseIK('manolo', { manoIzq: { en: [-124, 536], tipo: 'agarrar', mira: -150, dobla: -1, esc: [0.86, 0.86] }, manoDer: { en: [124, 536], tipo: 'agarrar', mira: 150, dobla: 1, esc: [0.86, 0.86] } }) }], [1290, 'Periódico doblado', { panuelo: true, giro: 28, objetoDer: <PeriodicoDoblado />, pose: { der: { hombro: 26, codo: 56, tipo: 'sostener' } } }]].map(([x, t, p]) => <g key={t}><Som x={x} y={yB} r={95} /><Manolo x={x} y={yB} esc={0.62} {...p} /><Txt x={x} y={yB + 46} t={t} /></g>)}
  {[[0.22, 'Pintura: rodillas'], [0.38, 'Cintura'], [0.56, 'Pecho'], [0.66, 'Cuello']].map(([n, t], i) => { const x = 1640 + i * 285; return <g key={t}><Som x={x} y={yB} r={90} /><Nico x={x} y={yB} esc={0.66} pintura={n} expresion="asustado" pose={contraposto('nico')} /><Txt x={x} y={yB + 46} t={t} /></g>; })}
  <Sec y={yB + 130} t="Expresiones" />
  {EXP.map(([k, t, m = [0, 0]], i) => { const e = expresion(k), x = 190 + i * 232; return <g key={k}><Giro x={x} y={yE + 90} esc={0.96}><CabN giro={8} ex={e} bocaForma={e.boca} mira={m} /></Giro><Giro x={x} y={yE + 404} esc={0.96}><CabR giro={8} ex={e} bocaForma={e.boca} mira={m} /></Giro><Txt x={x} y={yE + 566} t={t} s={24} /></g>; })}
  {[['brillante', 'Ojos brillantes'], ['ofendido', 'Ofendido'], ['avergonzado', 'Avergonzado'], ['dormido', 'Dormido']].map(([k, t], i) => { const e = EXPRESIONES_MANOLO[k], x = 190 + i * 232; return <g key={k}><Giro x={x} y={yE + 764}><CabezaManolo giro={8} ex={e} quijada={e.quijada} /></Giro><Txt x={x} y={yE + 944} t={t} s={24} /></g>; })}
  <Txt x={1230} y={yE + 650} t="Manos" s={30} b={800} a="start" />
  {[['palma', 'Palma arriba'], ['pinza', 'Pinza'], ['alcanza', 'Alcanza']].flatMap(([k, t], i) => [[COLOR_NICO, false, 0], [COLOR_MANOLO, true, 1]].map(([c, m, j]) => { const x = 1290 + i * 460 + j * 195; return <g key={k + j}><Mano tipo={k} x={x} y={yE + 714} esc={1.5} piel={m ? c.madera : c.piel} unna={c.unna} madera={m} trazo={6} fino={2.5} />{j === 0 && <Txt x={x + 98} y={yE + 944} t={t} s={24} />}</g>; }))}
</Luz.Provider>;

/* todas las poses de PLANOS.md con su nombre de código */
const COLS = { nico: 11, ramiro: 11, manolo: 7 }, DX = { nico: 238, ramiro: 238, manolo: 380 }, ALTO = { nico: 470, ramiro: 520, manolo: 570 }, SX = { tumbado: 230, sentado_carrito: -70, sentado_suelo: -40, cae: -130, ordena: -45, jarras: 20, alto: 45, estirado: -20, marco_brazo_estira: -20, abraza: -40, jala: -10 };
let yy = 170; const bloques = [['nico', 'Nico'], ['ramiro', 'Don Ramiro'], ['manolo', 'Manolo']].map(([q, t]) => { const L = Object.entries(G[q]), y = yy; yy += 60 + Math.ceil(L.length / COLS[q]) * ALTO[q] + 50; return { q, t, L, y }; });
const Guion = () => <Luz.Provider value={crearLuz('dia')}><rect width={W} height={yy} fill={PAPEL} /><Txt x={70} y={100} t="Poses de los planos" s={72} b={900} a="start" /><Txt x={W - 70} y={96} t="El rótulo es el nombre en código: poseGuion('nico', 'jala')" s={28} b={500} a="end" c={GRIS} />
  {bloques.map(({ q, t, L, y }) => { const P = QUIEN[q], e = 0.42; return <g key={q}><Sec y={y} t={t} />{L.map(([k, p], i) => { const x = 160 + (i % COLS[q]) * DX[q], s = y + Math.floor(i / COLS[q]) * ALTO[q] + ALTO[q]; return <g key={k}><Som x={x} y={s} r={80} /><P {...p} x={x + (SX[k] || 0)} y={s - (k === 'tumbado' ? 40 : 0)} esc={ESC[q] * e} /><Txt x={x} y={s + 36} t={k} s={21} /></g>; })}</g>; })}
</Luz.Provider>;
export const HOJAS_EXTRA = { extras: { w: W, h: 8040, C: Extras }, guion: { w: W, h: yy, C: Guion } };
