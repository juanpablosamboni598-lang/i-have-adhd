// Hoja: node foto.mjs secundarios hojas/secundarios.png
import React from 'react';
import { Luz, crearLuz, Giro } from './luz.jsx';
import { expresion } from './cara.jsx';
import { Nico } from './nico.jsx';
import { Ramiro } from './ramiro.jsx';
import { SillaTresCuartos } from './objetos.jsx';
import { POSES_EXTRA as X, espejoProps } from './poses.js';
import { Mujer, Senor, SenoraFila, Visitante, CabezaSec, ManoFila, FICHAS, VISITANTES, POSES_SEC as P, caminaSec } from './secundarios.jsx';
import { RetratoMujer, RetratoSenor, MarcoDorado, MujerSale } from './retratos_sec.jsx';
const W = 2700, PAPEL = '#EDE7F0', TINTA = '#2A1F42', GRIS = '#6D6288';
const Txt = ({ x, y, t, s = 28, b = 600, c = TINTA, a = 'middle' }) => <text x={x} y={y} fontFamily="Inter Display, Inter, sans-serif" fontSize={s} fontWeight={b} fill={c} textAnchor={a}>{t}</text>;
const Sec = ({ y, t, n }) => <g><Txt x={70} y={y} t={t} s={36} b={800} a="start" />{n && <Txt x={W - 70} y={y} t={n} s={27} b={500} a="end" c={GRIS} />}<path d={`M70 ${y + 16}H${W - 70}`} stroke="#B9AECB" strokeWidth="3" /></g>;
const Som = ({ x, y, r = 120 }) => <ellipse cx={x} cy={y + 2} rx={r} ry={12} fill="#C6BAD3" />;
const Cuadro = ({ x, y, e = 1.2, t, children }) => <g><g transform={`translate(${x} ${y}) scale(${e})`}>{children}<MarcoDorado /></g><Txt x={x + 200 * e} y={y + 602 * e} t={t} /></g>;
const Pie = ({ x, y, t, r, children }) => <g><Som x={x} y={y} r={r} />{children}<Txt x={x} y={y + 54} t={t} /></g>;
const Cab = ({ d, x, y, k, g = 0, m, e = 1, t }) => { const ex = expresion(k); return <g><Giro x={x} y={y} esc={e}><CabezaSec d={d} giro={g} ex={ex} bocaForma={ex.boca} mira={m} /></Giro><Txt x={x} y={y + 178} t={t} s={25} /></g>; };
const M = FICHAS.mujer, yA = 990, yB = 2320, yC = 2690, yD = 3760, yE = 4860, yF = 6050, yG = 6600, yH = 7480, yI = 8330;
const Hoja = () => <Luz.Provider value={crearLuz('dia')}><rect width={W} height="8450" fill={PAPEL} />
  <Txt x={70} y={112} t="Secundarios" s={84} b={900} a="start" /><Txt x={W - 70} y={106} t="Para «El museo cuenta tres». Por aprobar." s={30} b={500} a="end" c={GRIS} />
  <Sec y={196} t="La mujer del sombrero verde" n="Pintada: óleo, craquelado y barniz" />
  <Cuadro x={150} y={270} t="Retrato: te mira"><RetratoMujer /></Cuadro><Cuadro x={790} y={270} t="Ojos bajos y mano adelantada"><RetratoMujer mirada={[0.1, 1]} mano={1} /></Cuadro><Cuadro x={1430} y={270} t="Ya no está"><RetratoMujer vacio /></Cuadro><Cuadro x={2070} y={270} t="Sin sombrero"><RetratoMujer sombrero={false} brillo={0.3} /></Cuadro>
  <Pie x={230} y={yB} t="De frente"><Mujer x={230} y={yB} /></Pie><Pie x={640} y={yB} t="Tres cuartos"><Mujer x={640} y={yB} {...P.mujer.tresCuartos} /></Pie>
  <MujerSale x={1110} y={yB} e={0.96} t={1} /><Txt x={1150} y={yB + 54} t="Sale del marco" />
  <Pie x={1610} y={yB} t="Camina"><Mujer x={1610} y={yB} giro={90} boleto={false} pose={caminaSec('mujer', 0.03)} cabeza={{ giro: 84 }} /></Pie><Pie x={1980} y={yB} t="De espaldas"><Mujer x={1980} y={yB} giro={180} boleto={false} pose={{}} /></Pie>
  <rect x={2190} y={yB - 1200} width={440} height={1216} rx={26} fill="#4A4F8C" /><path d={`M2300 ${yB + 16}V${yB - 1090}H2520V${yB + 16}Z`} fill="#8F97D8" opacity=".4" /><Mujer x={2412} y={yB - 10} silueta /><Txt x={2410} y={yB + 54} t="Silueta" />
  {[['Neutra', M.expresion, 0], ['Sonríe', 'tierno', 20], ['Habla', { ...M.expresion, boca: 'E' }, -0.1], ['Sorprendida', 'sorprendido', 0], ['Triste', 'triste', 30], ['Perfil', M.expresion, 90], ['Se da vuelta', M.expresion, 135], ['Nuca', M.expresion, 180]].map(([t, k, g], i) => <Cab key={t} d={M} x={260 + i * 312} y={yC + 60} k={k} g={g} t={t} />)}
  <Sec y={yC + 330} t="Señor que solo venía al baño" n="Retrato, con sus rodillas" />
  <Cuadro x={150} y={yC + 410} e={1} t="Retrato entero"><RetratoSenor /></Cuadro><Cuadro x={700} y={yC + 410} e={1} t="Aprieta más"><RetratoSenor aprieta={1} /></Cuadro><Cuadro x={1250} y={yC + 410} e={1} t="Busto"><RetratoSenor plano="busto" /></Cuadro>
  <Pie x={1920} y={yD - 80} t="Sin pintura" r={100}><Senor x={1920} y={yD - 80} esc={0.66} {...P.senor.aguanta} /></Pie><Pie x={2260} y={yD - 80} t="Tres cuartos" r={100}><Senor x={2260} y={yD - 80} esc={0.66} giro={40} /></Pie><Pie x={2540} y={yD - 80} t="Perfil" r={100}><Senor x={2540} y={yD - 80} esc={0.66} giro={90} pose={{ izq: { hombro: 4, codo: 6 }, der: { hombro: 8, codo: 8 } }} /></Pie>
  <Sec y={yD + 60} t="La señora de la fila" n="Actual y con prisa" />
  <Pie x={240} y={yE} t="De frente"><SenoraFila x={240} y={yE} esc={0.86} boleto={false} /></Pie><Pie x={640} y={yE} t="Camina con el boleto"><SenoraFila x={640} y={yE} esc={0.86} giro={90} pose={caminaSec('fila', 0.05, { manoDer: { en: [150, 500], tipo: 'pinza', mira: -70 } })} cabeza={{ giro: 84 }} /></Pie><Pie x={1080} y={yE} t="Mete el boleto"><SenoraFila x={1080} y={yE} esc={0.86} {...P.fila.mete_boleto} /></Pie><Pie x={1500} y={yE} t="Mira la hora"><SenoraFila x={1500} y={yE} esc={0.86} {...P.fila.reloj} /></Pie><Pie x={1880} y={yE} t="De espaldas"><SenoraFila x={1880} y={yE} esc={0.86} giro={180} boleto={false} pose={{}} /></Pie>
  <ManoFila x={2320} y={yE - 470} rot={-14} esc={2.1} /><Txt x={2380} y={yE + 54} t="Detalle: mano y boleto" />
  <Sec y={yE + 150} t="Visitantes de fondo" n="Menos líneas y ojos de punto" />
  {Object.keys(VISITANTES).map((q, i) => <Pie key={q} x={210 + i * 330} y={yF} t={['El abuelo del bastón', 'El muchacho altísimo', 'La señora del vestido', 'La niña del dinosaurio'][i]}><Visitante quien={q} x={210 + i * 330} y={yF} esc={0.86} /></Pie>)}
  {Object.keys(VISITANTES).map((q, i) => <Pie key={q} x={1560 + i * 325} y={yF} t={i % 2 ? 'Entra' : 'Sale'}><Visitante quien={q} x={1560 + i * 325} y={yF} esc={0.86} giro={i % 2 ? 90 : -90} pose={caminaSec(q, 0.05, { haciaIzq: !(i % 2), ...(q === 'nina' ? { pose: { izq: { hombro: -10, codo: 14, tipo: 'agarrar' } } } : {}) })} cabeza={{ giro: i % 2 ? 84 : -84 }} /></Pie>)}
  {Object.keys(VISITANTES).flatMap((q, i) => [0, 45, 135, 180].map((g, j) => <g key={q + g}><Visitante quien={q} x={150 + (i * 4 + j) * 160} y={yG} esc={0.36} giro={g} {...(g > 90 || q !== 'abuelo' ? { pose: {}, objetoIzq: null, objetoDer: null } : {})} /></g>))}<Txt x={W / 2} y={yG + 50} t="Giros: frente, tres cuartos, casi de espaldas y espalda" s={25} c={GRIS} />
  <Sec y={yG + 140} t="Nico y Don Ramiro, sentados de tres cuartos" />
  {[[380, 0, 0], [1000, 1, 0], [1760, 1, 0], [2320, 0, 1]].map(([x, r, v], i) => { const C = r ? Ramiro : Nico, k = r ? 'ramiro' : 'nico', e = r ? 0.8 : 0.7, p = X[k].sentadoTresCuartos; return <g key={i}><Som x={x + (v ? -40 : 40)} y={yH + 14} r={190} /><SillaTresCuartos x={x} y={yH} esc={e} asiento={r ? 185 : 190} voltea={!!v} /><C x={x} y={yH + (r ? 6 : 0)} esc={e} {...(v ? espejoProps(p) : p)} {...(i > 1 ? { expresion: r ? 'conmovido' : 'ternura' } : {})} /></g>; })}
  <Txt x={400} y={yH + 84} t="Nico" /><Txt x={1030} y={yH + 84} t="Don Ramiro" /><Txt x={2050} y={yH + 84} t="Frente a frente" />
  <Sec y={yH + 180} t="La pintura de Nico se cuartea y cae" n="cuartea 0–1 y cascara 0–1" />
  {[[0, 0, 'Pintado'], [0.55, 0, 'cuartea 0,55'], [1, 0, 'cuartea 1'], [1, 0.2, 'cascara 0,2'], [1, 0.4, 'cascara 0,4'], [1, 0.65, 'cascara 0,65'], [1, 1, 'cascara 1']].map(([a, b, t], i) => { const x = 230 + i * 372; return <g key={t}><Nico x={x} y={yI} esc={0.62} pintura={1} cuartea={a} cascara={b} expresion="asustado" vivo={{ expresion: 'sorprendido' }} /><Txt x={x} y={yI + 62} t={t} /></g>; })}
</Luz.Provider>;
export const HOJA_SECUNDARIOS = { secundarios: { w: W, h: 8450, C: Hoja } };
