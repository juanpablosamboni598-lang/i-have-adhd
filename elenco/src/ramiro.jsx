import React from 'react';
import { rad, espejo, lim } from './geo.js';
import { lugar, ladoIzq, pies, giroCuello, vivo, ladea, Tela, K, suave, recta, cinta, circ, enFin, enIni, lerp, Vol, Linea, Contorno, Plano, Recorte, Giro, Arroja, Mano, useLuz, pose as armaPose, resuelve, Pliegues, Bordes, banda, zapatoForma } from './cuerpo.jsx';
import { Ojo, Ceja, Boca, expresion as leeExp, boca as leeBoca } from './cara.jsx';
import { MedioBoleto } from './objetos.jsx';

export const COLOR_RAMIRO = { piel: '#A9714B', unna: '#D9A880', cana: '#CBC7D0', ojo: '#6B4226', abrigo: '#4A7566', abrigo2: '#345549', camisa: '#EFE6D6', corbata: '#8E3442', laton: '#E3B34F', cinturon: '#4A3038', pantalon: '#57506A', bota: '#4B3440', suela: '#2E2230', gorra: '#4A7566', banda: '#2C4540', visera: '#2B2136', labio: '#7E4A3A' };
const C = COLOR_RAMIRO, W = 5.6, F = 2.2;

const CARA = [
  [[0, -96], [50, -90], [80, -64], [89, -34], [89, -10], [91, 12], [94, 34], [95, 54], [91, 72], [80, 90], [48, 108], [0, 114], [-48, 108], [-89, 78], [-95, 34], [-90, -10], [-80, -64], [-50, -90]],
  [[2, -96], [50, -90], [78, -64], [85, -36], [80, -12], [84, 10], [90, 32], [91, 52], [87, 70], [80, 90], [56, 109], [18, 116], [-26, 106], [-68, 78], [-91, 34], [-92, -10], [-82, -64], [-48, -90]],
  [[-4, -96], [38, -90], [64, -66], [74, -40], [70, -14], [74, 8], [77, 28], [83, 46], [80, 62], [82, 74], [80, 92], [58, 110], [16, 110], [-22, 88], [-64, 58], [-90, 0], [-82, -60], [-46, -88]],
  [[-2, -96], [20, -90], [44, -70], [52, -36], [52, -12], [56, 10], [60, 32], [58, 50], [50, 64], [34, 78], [8, 86], [-18, 88], [-46, 82], [-72, 62], [-90, 30], [-92, -10], [-80, -62], [-48, -90]],
  [[0, -96], [50, -90], [80, -64], [89, -34], [89, -10], [88, 12], [84, 34], [78, 52], [68, 66], [52, 76], [30, 84], [0, 86], [-30, 84], [-68, 66], [-86, 32], [-89, -10], [-80, -64], [-50, -90]]];
const NARIZ = [[[-8, 6], [8, 6], [17, 30], [13, 43], [0, 47], [-13, 43], [-17, 30]], [[42, 4], [54, 4], [73, 28], [70, 42], [53, 47], [38, 42], [38, 24]], [[62, -8], [74, -4], [104, 27], [102, 41], [86, 46], [72, 41], [64, 18]]];
const BIGOTE = [
  [[0, 46], [24, 43], [48, 55], [63, 74], [46, 75], [24, 71], [0, 70], [-24, 71], [-46, 75], [-63, 74], [-48, 55], [-24, 43]],
  [[52, 46], [70, 45], [84, 55], [95, 71], [84, 73], [70, 71], [52, 71], [24, 75], [0, 80], [-14, 76], [2, 57], [28, 44]],
  [[86, 45], [94, 48], [99, 56], [101, 69], [94, 73], [85, 73], [74, 74], [54, 78], [38, 82], [28, 77], [42, 58], [64, 45]]];
const COPA = [[[-90, -58], [-112, -90], [-106, -124], [-60, -147], [0, -156], [60, -147], [106, -124], [112, -90], [90, -58], [0, -46]], [[-94, -52], [-116, -82], [-108, -116], [-50, -143], [14, -156], [74, -151], [114, -130], [117, -96], [90, -56], [8, -42]], [[-90, -44], [-112, -72], [-104, -106], [-44, -137], [20, -154], [70, -153], [106, -134], [107, -100], [80, -54], [0, -40]]];
const BANDA = [[[-91, -68], [-95, -32], [0, -20], [95, -32], [91, -68], [0, -56]], [[-96, -62], [-97, -24], [0, -16], [90, -32], [92, -66], [6, -52]], [[-93, -54], [-94, -14], [-4, -18], [78, -32], [83, -64], [0, -50]]];
const GOR = -15;
const VISERA = [[[-82, -36, 0.8], [-40, -26], [0, -23], [40, -26], [82, -36, 0.8], [66, -14], [0, -4], [-66, -14]], [[-34, -26, 0.8], [10, -20], [50, -23], [90, -34, 0.8], [124, -26], [106, -9], [50, -2], [-10, -10]], [[40, -26, 0.8], [58, -29], [70, -31], [80, -34, 0.8], [130, -14], [126, -6], [96, -10], [56, -14]]];
[COPA, BANDA].forEach((q) => { const e = (p, n) => p.map((_, i) => { const j = q === COPA ? (n === 10 ? [8, 7, 6, 5, 4, 3, 2, 1, 0, 9][i] : i) : [4, 3, 2, 1, 0, 5][i]; return [-p[j][0], p[j][1]]; }); q.push(e(q[1], q[1].length), q[0]); });

const infla = (p, k) => (!k ? p : p.map(([a, b]) => [p[0][0] + (a - p[0][0]) * (1 + 0.07 * k), 60 + (b - 60) * (1 + 0.24 * k)]));
export const CabezaRamiro = ({ giro = 0, ex, bocaForma, mira: mira0 = [0, 0], cabeceo = 0, parpado = 1, gorra = 'puesta', boleto = false, joven = false }) => {
  const C = joven ? { ...COLOR_RAMIRO, cana: '#3A2E40' } : COLOR_RAMIRO, go = typeof gorra === 'string' ? { estado: gorra } : { estado: 'puesta', ...gorra }, puesta = (go.estado || 'puesta') === 'puesta', bri = joven ? '#7E6C8C' : undefined;
  const dy = cabeceo + (ex.barbilla || 0), mira = ex.mira ? [mira0[0] + ex.mira[0], mira0[1] + ex.mira[1]] : mira0;
  const l = useLuz(), g = Math.min(180, Math.abs(giro)), cara = suave(K(g, CARA)), vis = g < 112, E = ex.ojo, ce = ex.ceja;
  const sube = Math.min(5, (bocaForma.a + bocaForma.b) * 0.16) + Math.max(0, bocaForma.com) * 0.35, m = (p) => p.map(([a, b, e]) => [a, b + dy, e]);
  const nariz = suave(m(K(g, NARIZ))), big = suave(m(infla(K(g, BIGOTE), ex.bigote)).map(([a, b], i) => [a, b - sube * (i === 3 || i === 9 || i === 2 || i === 10 ? 1.3 : 0.7)]));
  const gor = GOR - 4 - Math.max(0, ce.alto) * 0.7, alza = (q) => q.map(([a, b, e]) => [a, b + gor + dy * 0.4, e]), copaP = alza(K(g, COPA)), copa = suave(copaP), ban = suave(alza(K(g, BANDA))), visera = suave(alza(K(g, VISERA)));
  const oI = K(g, [[-36, 1], [0, 0.98], [50, 0.66], [70, 0], [70, 0]]), oD = K(g, [[36, 1], [63, 0.66], [82, 0], [90, 0], [90, 0]]), bx = K(g, [[0, 1], [48, 0.84], [76, 0.5], [76, 0], [76, 0]]);
  const e1 = K(g, [[-93, 26, 1], [-62, 28, 1.1], [-12, 26, 1.2], [36, 26, 1.1], [93, 26, 1]]), e2 = K(g, [[93, 26, 1], [62, 26, 0.6], [30, 26, 0.4], [-60, 26, 0.8], [-93, 26, 1]]);
  const Oreja = ({ e, s }) => { const t = (q, c) => suave(q.map(([a, b]) => [e[0] + a * e[2] * s, e[1] + b]), c); return <g><Vol d={t([[-2, -22], [-15, -26], [-26, -10], [-22, 12], [-10, 26], [4, 16]])} fill={C.piel} s={5} fino={F} /><Linea d={t([[-19, -12], [-10, -17], [-7, -2], [-13, 4], [-11, 14]], false)} w={F * 0.8} op={0.7} /></g>; };
  const oreja = (e, s) => suave([[-2, -22], [-15, -26], [-26, -10], [-22, 12], [-10, 26], [4, 16]].map(([a, b]) => [e[0] + a * e[2] * s, e[1] + b])), dentro = g > 30 && g < 150;
  const patI = suave(K(g, [[[-120, -70], [-84, -60], [-82, 0], [-82, 26], [-92, 38], [-120, 30]], [[-120, -70], [-30, -50], [-36, 4], [-40, 40], [-54, 46], [-120, 56]], [[-120, -70], [22, -50], [16, 4], [8, 40], [-14, 40], [-120, 66]], [[-120, -70], [50, -50], [42, 4], [36, 40], [0, 62], [-120, 66]], [[-120, -70], [120, -70], [120, 40], [60, 58], [-60, 58], [-120, 40]]]));
  const patD = suave(K(g, [[[120, -70], [84, -60], [82, 0], [82, 26], [92, 38], [120, 30]], [[120, -70], [84, -60], [84, 0], [86, 12], [92, 14], [120, 10]], [[120, -70], [110, -60], [110, 0], [110, 6], [112, 8], [120, 6]]]));
  const ins = K(g, [[0, 1], [50, 0.75], [92, 0.3]]), cejaY = -14 + dy;
  const pp = K(g, PELO_RAMIRO).map(([a, b, e], i) => [a, b + (i > 8 ? dy * 0.6 : 0), e]), pelo = suave(pp), conVisera = vis && !go.reves, gorPos = go.ladeo ? `rotate(${go.ladeo} 0 -60)` : undefined;
  return <g>
    {puesta && go.ladeo ? <g><Contorno w={W} ds={[cara, oreja(e1, 1), oreja(e2, -1), vis && nariz, vis && big]} /><g transform={gorPos}><Contorno w={W} ds={[copa, ban, conVisera && visera]} /></g></g> : <Contorno w={W} ds={[cara, puesta && copa, puesta && ban, puesta && conVisera && visera, !puesta && pelo, oreja(e1, 1), oreja(e2, -1), vis && nariz, vis && big]} />}
    <Oreja e={e2} s={-1} />{!dentro && <Oreja e={e1} s={1} />}
    <Vol d={cara} fill={C.piel} s={22} borde={3} encima={<Arroja d={!puesta ? pelo : conVisera ? copa + ban + visera : copa + ban} dist={puesta ? 12 : 8} />}>
      <Plano d={patI} fill={C.cana} /><Plano d={patD} fill={C.cana} />
      {vis && [oI, oD].map((o, i) => o[1] > 0.5 && ex.rubor > 0 && <Plano key={i} d={circ(o[0] + (i ? 16 : -16) * o[1], 42 + dy, 15 * o[1], 8)} fill="#C4604A" op={0.5 * ex.rubor} />)}
    </Vol>
    {dentro && <Oreja e={e1} s={1} />}
    {vis && <g>
      <Recorte d={g > 40 ? cara : 'M-300-300H300V300H-300Z'}>
        {[[oI, -1], [oD, 1]].map(([o, s], i) => <g key={i}>
          <Ojo x={o[0]} y={11 + dy} w={16.5} h={17} sx={o[1]} lado={s} {...E} abierto={Math.min(E.abierto * 0.95, 1.2 * parpado)} mira={mira} color={C.ojo} raya={4.6} parpado orla={1} />
          {o[1] > 0.3 && !joven && <g><Linea d={`M${o[0] - 12 * o[1]} ${29 + dy}q${12 * o[1]} 7 ${24 * o[1]} 0`} w={F} op={0.6} /><Linea d={`M${o[0] + s * 20 * o[1]} ${13 + dy}l${s * 8 * o[1]} -4M${o[0] + s * 20 * o[1]} ${18 + dy}l${s * 8 * o[1]} 2`} w={F * 0.8} op={0.55} /></g>}
        </g>)}
        <Boca x={bx[0]} y={82 + dy} sx={bx[1]} esc={0.95} forma={bocaForma} raya={3.8} />
        {bocaForma.a + bocaForma.b < 14 && <Linea d={`M${bx[0] - 9 * bx[1]} ${98 + dy}q${9 * bx[1]} 5 ${18 * bx[1]} 0`} w={F} op={0.6} />}
        {[-1, 1].map((s) => { const o = s < 0 ? oI : oD; return o[1] > 0.3 && !joven && <Linea key={s} d={`M${o[0] + s * 10 * o[1]} ${40 + dy}q${s * 24 * o[1]} 16 ${s * 22 * o[1]} 38`} w={F} op={0.5} />; })}
      </Recorte>
      <Contorno ds={[big]} w={F * 1.1} /><Vol d={big} fill={C.cana} s={6} borde={2.5} />
      <Recorte d={big}>{K(g, BIGOTE).map((_, i) => i).filter((i) => i > 0 && i < 4 || i > 8).map((i) => { const p = m(K(g, BIGOTE)), c = [(p[0][0] + p[6][0]) / 2, 56 + dy], q = p[i]; return <Linea key={i} d={suave([[lerp(c[0], q[0], 0.3), lerp(c[1], q[1], 0.15)], [lerp(c[0], q[0], 0.6), lerp(c[1], q[1], 0.35)], [lerp(c[0], q[0], 0.88), lerp(c[1], q[1], 0.9)]], false)} w={1.7} op={joven ? 0.9 : 0.5} color={bri} />; })}<Linea d={`M${lerp(0, 1, 0) + K(g, [0, 53, 90])} ${48 + dy}v14`} w={F} op={g < 70 ? 0.7 : 0} /></Recorte>
      <Vol d={nariz} fill={C.piel} s={6} borde={2.5} />
      <Linea d={suave(m(K(g, NARIZ)).slice(1, 7).slice(g < 25 ? 1 : 0), false)} w={F * 1.3} />
      {[[oI, -1, 0], [oD, 1, 1]].map(([o, s, k]) => o[1] > 0.1 && <Recorte key={k} d={g > 40 ? cara : 'M-300-300H300V300H-300Z'}><Ceja x={o[0]} y={cejaY - 1} sx={o[1]} lado={s} largo={40} grueso={7.4} alto={ce.alto * 0.45 + (k ? ce.asim * 0.6 : 0)} ang={ce.ang + 0.18} curva={ce.curva * 0.8} color={C.cana} borde={F * 0.9} /></Recorte>)}
      {ex.arruga > 0 && <Linea d={`M${ins[0] - 5} ${-4 + dy}v-9M${ins[0] + 5} ${-4 + dy}v-9`} w={F} op={g < 60 ? 0.8 : 0} />}
      {ex.lagrima > 0 && <path d={suave([[oI[0] - 10, 30 + dy, 1], [oI[0] - 3, 43 + dy], [oI[0] - 10, 50 + dy], [oI[0] - 17, 43 + dy]])} fill={l.c('#BFE6F7')} stroke={l.linea} strokeWidth={F * 0.8} opacity={Math.min(1, ex.lagrima * 1.6)} />}
      {ex.sudor > 0 && g < 60 && <path d={suave([[-76, 0, 1], [-69, 13], [-76, 20], [-83, 13]])} fill={l.c('#BFE6F7')} stroke={l.linea} strokeWidth={F} opacity={ex.sudor} />}
    </g>}
    {!puesta && <g><Vol d={pelo} fill={C.cana} s={12} borde={3.4} quieta={[l.dir[0], 0]} />{g < 160 && <Linea d={suave(g < 100 ? pp.slice(9, 18) : pp.slice(7, 11), false)} w={F} />}<Recorte d={pelo}>{(g < 112 ? [[11, 6, 0.8], [12, 6, 0.6], [13, 5, 0.75], [14, 4, 0.7], [15, 4, 0.72], [16, 3, 0.62], [17, 2, 0.8]] : [[10, 4, 0.7], [12, 4, 0.72], [14, 4, 0.74], [16, 4, 0.72], [18, 4, 0.7]]).map(([a, b, q], i) => { const A = pp[a], B = pp[b], D = [A[0] + (B[0] - A[0]) * q, A[1] + (B[1] - A[1]) * q]; return <Linea key={i} d={suave([[A[0] * 0.98, A[1] - 6], [(A[0] + D[0]) / 2 - 5, (A[1] + D[1]) / 2 - 2], D], false)} w={F * 0.8} op={0.42} color={bri} />; })}</Recorte></g>}
    {puesta && <g transform={gorPos}><Contorno ds={[copa]} w={F} /><Vol d={copa} fill={C.gorra} s={22} borde={3.5} />
    <Recorte d={copa}><Linea d={suave(copaP.slice(1, 8).map(([a, b]) => [a * 0.93, b * 0.9 - 2]), false)} w={F * 0.8} op={0.5} />{[[-30, -115], [34, -119]].map(([a, b], i) => <path key={i} d={cinta([[a, b + 40], [a * 1.3, b + 22], [a * 1.7, b + 8]], [3, 2.4, 0.3])} fill={l.linea} opacity=".4" />)}</Recorte>
    {boleto && g < 104 && (() => { const b = K(g, [[-50, 1], [-6, 0.96], [40, 0.6]]); return <g transform={`translate(${b[0]} ${-68 + gor + dy * 0.4}) rotate(-9) scale(${b[1]} 1)`}><MedioBoleto w={40} h={44} y={-30} trazo={F * 1.3} /></g>; })()}
    <Vol d={ban} fill={C.banda} s={12} borde={2} fino={F} />
    {conVisera && <Vol d={visera} fill={C.visera} s={7} borde={4} fino={F} />}
    {g < 82 && !go.reves && <g transform={`translate(${ins[0]} ${-84 + gor + dy * 0.4}) scale(${ins[1]} 1)`}><Insignia /></g>}</g>}
  </g>;
};
// pelo corto con entradas, para cuando se quita la gorra
const PELO_RAMIRO = [
  [[-91, 4], [-99, -36], [-93, -80], [-62, -109], [-20, -119], [24, -119], [64, -109], [94, -79], [99, -36], [91, 4, 0.5], [84, -22], [77, -54], [56, -84], [28, -73], [0, -67], [-28, -73], [-56, -84], [-77, -54], [-84, -22]],
  [[-94, 6], [-101, -40], [-92, -82], [-58, -109], [-10, -120], [34, -118], [70, -106], [89, -80], [90, -54], [86, -28, 0.5], [83, -36], [82, -56], [78, -80], [64, -74], [46, -67], [18, -73], [-6, -86], [-26, -54], [-34, -10]],
  [[-92, 6], [-101, -40], [-92, -82], [-58, -109], [-12, -120], [22, -118], [50, -108], [70, -90], [76, -74], [72, -62, 0.5], [66, -64], [60, -68], [52, -76], [46, -82], [40, -84], [30, -82], [22, -70], [18, -44], [14, -4]],
  [[-92, 10], [-101, -38], [-92, -82], [-58, -109], [-12, -120], [26, -116], [56, -98], [66, -68], [58, -40], [48, -10], [47, 0], [46, 10], [44, 20], [40, 30], [36, 40], [10, 50], [-20, 50], [-50, 46], [-78, 30]],
  [[-92, 26], [-100, -34], [-92, -80], [-60, -109], [-14, -120], [22, -120], [62, -109], [93, -79], [100, -34], [91, 26], [80, 42], [64, 52], [46, 58], [24, 61], [0, 62], [-24, 61], [-46, 58], [-64, 52], [-80, 42]]];
// la gorra suelta (en la mano o sobre una mesa): origen en el centro de la banda
export const GorraSuelta = ({ x = 0, y = 0, rot = 0, esc = 1, boleto = false }) => { const copa = suave(COPA[0]), ban = suave(BANDA[0]), vi = suave(VISERA[0]), bajo = 'M-90 -40Q0 -8 90 -40L84 -26Q0 6 -84 -26Z'; return <Giro x={x} y={y} rot={rot} esc={esc}><g transform="translate(0 62)">
  <Contorno ds={[copa, ban, vi, bajo]} w={W} /><Contorno ds={[copa]} w={F} /><Vol d={copa} fill={C.gorra} s={20} borde={3.5} /><Recorte d={copa}><Linea d={suave(COPA[0].slice(1, 8).map(([a, b]) => [a * 0.93, b * 0.9 - 2]), false)} w={F * 0.8} op={0.5} /></Recorte>
  {boleto && <g transform="translate(-50 -68) rotate(-9)"><MedioBoleto w={40} h={44} y={-30} trazo={F * 1.3} /></g>}
  <Vol d={ban} fill={C.banda} s={10} borde={2} fino={F} /><Vol d={vi} fill={C.visera} s={6} borde={3.5} fino={F} /><g transform="translate(0 -84)"><Insignia /></g></g></Giro>; };
const Insignia = () => <g><Contorno ds={[ESC]} w={F * 1.2} /><Vol d={ESC} fill={C.laton} s={4} borde={2.5} /><Linea d="M0 -7a4.5 4.5 0 1 0 .1 0M0 2v9M0 7h4" w={2.6} /></g>;
const ESC = suave([[0, -19, 0.6], [15, -14, 0.6], [15, 4], [0, 20, 0.6], [-15, 4], [-15, -14, 0.6]]);

const TORSO = [
  [[-38, -326], [38, -326], [84, -314], [118, -262], [127, -180], [139, -100], [134, -34], [146, 40], [152, 92, 0.7], [0, 101], [-152, 92, 0.7], [-146, 40], [-134, -34], [-139, -100], [-127, -180], [-118, -262], [-84, -314]],
  [[-40, -324], [42, -322], [82, -308], [112, -256], [130, -180], [149, -100], [142, -32], [148, 40], [150, 90, 0.7], [4, 102], [-130, 90, 0.7], [-124, 40], [-117, -32], [-118, -100], [-112, -180], [-104, -256], [-74, -308]],
  [[-44, -322], [34, -318], [62, -292], [88, -244], [116, -172], [135, -100], [124, -32], [122, 40], [120, 90, 0.7], [6, 101], [-96, 90, 0.7], [-92, 40], [-84, -32], [-90, -110], [-98, -190], [-92, -250], [-72, -298]]];
TORSO.push(espejo(TORSO[1]).map((p, i, a) => a[(18 - i) % 17]), TORSO[0]);
const HO = { izq: [[-98, -268], [-70, -266], [-14, -264], [56, -266], [-98, -268]], der: [[98, -268], [88, -266], [20, -262], [-84, -266], [98, -268]] };
const CA = { izq: [[-54, 40], [-44, 40], [-6, 40], [30, 40], [-54, 40]], der: [[54, 40], [50, 40], [14, 40], [-42, 40], [54, 40]] };
const ANC = [45, 46, 43, 42, 35], ANP = [56, 50, 44, 42, 40];

const Bota = ({ pie }) => { const q = Math.abs(pie), d = suave(zapatoForma(pie)); return { d, el: <g>
  <Vol d={d} fill={C.bota} s={9} borde={3.5}><Plano d="M-90 27H90V60H-90Z" fill={C.suela} /></Vol>
  <Linea d={`M${lerp(-31, -27, q)} 27Q${lerp(0, 10, q)} ${lerp(31, 29, q)} ${lerp(31, 64, q)} 26`} w={F} /><Linea d={q > 0.5 ? 'M34 2Q30 14 36 24' : 'M-24 14Q0 4 24 14'} w={F} op={0.7} /></g> }; };
const Pierna = ({ m, pie, giroPie = 0 }) => { const z = Bota({ pie }), tob = suave([enFin(m, 22, 1, 10), enFin(m, 21, 1, -26), enFin(m, 21, -1, -26), enFin(m, 22, -1, 10)]); return <g>
  <Contorno ds={[tob, m.d]} w={W} /><Vol d={tob} fill={C.bota} s={8} borde={0} />
  <Giro x={m.C[0] + m.u2[0] * 30} y={m.C[1] + m.u2[1] * 30} rot={giroPie} esc={1.2} voltea={pie < 0}><Contorno ds={[z.d]} w={W / 1.2} />{z.el}</Giro>
  <Contorno ds={[m.d]} w={F} /><Tela m={m} fill={C.pantalon} s={15} borde={3} W={W * 0.7} F={F} />
  {[[0.7, 22, -0.4], [-0.6, 34, 0.4], [0.3, 12, -0.5]].map(([s, t, e], i) => <Linea key={i} d={suave([enFin(m, 40, s, t), enFin(m, 40, s + e * 0.6, t - 7), enFin(m, 40, s + e * 1.5, t - 4)], false)} w={F} op={0.7} />)}
</g>; };
const Brazo = ({ m, p, voltea, objeto, l, lisa }) => {
  const punno = banda(m, 39, 34, 1.0, 2), camisa = banda(m, 27, 4, 0.95, 9), b = enFin(m, 39, -0.55 * (voltea ? -1 : 1), 17);
  const mano = <Mano tipo={p.tipo} x={m.C[0] + m.u2[0] * 5} y={m.C[1] + m.u2[1] * 5} rot={m.ang + (p.mano || 0)} esc={0.9} voltea={voltea} piel={C.piel} unna={C.unna} objeto={objeto} trazo={W * 0.86} fino={F} />;
  const manga = <g><Vol d={camisa} fill={C.camisa} s={5} borde={0} fino={F} /><Contorno ds={[punno]} w={F * 0.6} /><Vol d={punno} fill={C.abrigo2} s={10} borde={2.5} fino={F} /><Vol d={circ(b[0], b[1], 5)} fill={C.laton} s={2} borde={1.4} fino={F * 0.8} /></g>;
  return { sil: [m.d, punno, camisa], encima: <g>{mano}{manga}</g>, el: <g>{mano}
    <Tela m={m} fill={C.abrigo} s={16} borde={m.lado * l.dir[0] > 0 && !lisa ? 3.2 : 0} W={W * 0.7} F={F} />
    <Linea d={suave([enIni(m, 45, 0.98, 38), enIni(m, 45, 0.3, 14), enIni(m, 45, -0.4, 12), enIni(m, 45, -0.98, 38)], false)} w={F * 0.9} op={0.6} />
    <Linea d={suave([enFin(m, 42, 0.8, 48), enFin(m, 42, 0.4, 58), enFin(m, 42, 0.25, 70)], false)} w={F} op={0.7} />{!m.dos && <Bordes m={m} w={W * 0.7} desde={[2, 2]} />}{manga}</g> };
};

export const Ramiro = ({ x = 0, y = 0, esc = 1, giro = 0, cabeza = {}, pose: pp, expresion, mirada = [0, 0], boca, parpadeo = 1, objetoIzq, objetoDer, gorra = 'puesta', boleto = false, joven = false, solo, sin = [] }) => {
  const v = giro < 0, g = Math.min(180, Math.abs(giro)), P = armaPose(pp), I = v ? 'der' : 'izq', D = v ? 'izq' : 'der', perf = g > 62 && g < 118, sI = ladoIzq(g), l = useLuz(), esp = g > 118, lejos = g > 25 && g < 118, lejosI = esp && g < 152, gc = giroCuello(g), r = P.respira || 0, hb = (v ? -1 : 1) * (P.hombros || 0), cd = (v ? -1 : 1) * (P.caderas || 0), se = lim(P.sentado || 0, 0, 1), ve = (k) => !sin.includes(k) && (!solo || solo.includes(k));
  const enMano = (typeof gorra === 'object' ? gorra.estado : gorra), ob = (k, o) => (enMano === 'mano' + (k === 'izq' ? 'Izq' : 'Der') || (enMano === 'mano' && k === 'der') ? <GorraSuelta x={4} y={40} rot={184} esc={1 / 0.9} boleto={boleto} /> : o);
  const pI0 = P[v ? 'piernaDer' : 'piernaIzq'], pD0 = P[v ? 'piernaIzq' : 'piernaDer'];
  const mI = resuelve(ladea(lugar(HO, g, 'izq'), r, hb), sI, P[I], 130, 112, ANC), mD = resuelve(ladea(lugar(HO, g, 'der'), r, hb), 1, P[D], 130, 112, ANC), pI = resuelve(ladea(lugar(CA, g, 'izq'), 0, 0, cd), sI, pI0, 128, 124, ANP), pD = resuelve(ladea(lugar(CA, g, 'der'), 0, 0, cd), 1, pD0, 128, 124, ANP);
  const [pieI, pieD] = pies(g, [-0.55, 0.25, 1, -0.2, -0.35], [0.55, 0.85, 1, 0.2, 0.35]);
  const baja = (q) => (se ? q.map(([a, b, e]) => [a, b > 0 ? b * (1 - 0.62 * se) : b, e]) : q), torso = suave(vivo(baja(K(g, TORSO)), r, hb)), fr = g > 90 && g < 118 ? 116 : K(g, [0, 62, 116, 160, 160]), dv = g > 90 && !esp ? (g - 90) * 0.5 : 0, gv = dv ? 90 : g, ex = leeExp(expresion);
  const bI = Brazo({ l, lisa: perf, m: mI, p: P[I], voltea: !(perf || esp || P[I].tipo === 'relajada') !== !!P[I].voltea, objeto: ob(I, v ? objetoDer : objetoIzq) }), bD = Brazo({ l, m: mD, p: P[D], voltea: (esp || (P[D].tipo === 'relajada' && !perf)) !== !!P[D].voltea, objeto: ob(D, v ? objetoIzq : objetoDer) });
  const cuello = suave([[-34, -356], [34, -356], [36, -308], [4, -280], [-34, -308]].map(([a, b]) => [a + K(g, [0, 6, -2, 0, 0]), b]));
  const V = K(gv, [[[-30, -330], [30, -330], [22, -250], [8, -196], [-4, -196], [-22, -250]], [[10, -330], [54, -328], [62, -250], [66, -196], [56, -196], [28, -250]], [[34, -324], [60, -320], [92, -250], [112, -196], [106, -196], [66, -250]]].concat([[[160, 0], [161, 0], [161, 1], [160, 2], [159, 1], [159, 0]], [[160, 0], [161, 0], [161, 1], [160, 2], [159, 1], [159, 0]]]));
  const solI = suave(K(gc, [[[-34, -338], [-60, -322], [-80, -276], [-52, -266, 0.8], [-62, -244, 0.8], [2, -188, 0.8], [-10, -236], [-24, -296]], [[-20, -338], [-54, -322], [-58, -270], [-26, -262, 0.8], [-34, -238, 0.8], [60, -186, 0.8], [46, -240], [16, -300]], [[-20, -336], [-54, -322], [-44, -274], [0, -266, 0.8], [-6, -242, 0.8], [110, -186, 0.8], [78, -244], [40, -300]], [[-20, -336], [-54, -322], [-60, -282], [-30, -276, 0.8], [0, -276, 0.8], [52, -280, 0.8], [50, -300], [30, -330]], [[-34, -338], [-54, -322], [-62, -282], [-30, -270, 0.8], [0, -266, 0.8], [2, -268, 0.8], [2, -290], [0, -336]]]));
  const solD = suave(K(gc, [[[34, -338], [60, -322], [80, -276], [52, -266, 0.8], [62, -244, 0.8], [-2, -188, 0.8], [10, -236], [24, -296]], [[44, -334], [64, -318], [88, -276], [80, -266, 0.8], [90, -244, 0.8], [58, -188, 0.8], [62, -236], [56, -296]], [[42, -328], [52, -312], [80, -276], [82, -266, 0.8], [94, -244, 0.8], [110, -188, 0.8], [96, -236], [62, -296]], [[40, -328], [44, -318], [54, -300], [54, -290, 0.8], [54, -284, 0.8], [50, -282, 0.8], [40, -290], [30, -326]], [[34, -338], [54, -322], [62, -282], [30, -270, 0.8], [0, -266, 0.8], [-2, -268, 0.8], [-2, -290], [0, -336]]]));
  const cab = { ladeo: 0, cabeceo: 0, ...cabeza }, hg = Math.abs(v ? -(cabeza.giro ?? giro) : (cabeza.giro ?? giro)), llav = K(g, [[-104, -8], [-84, -6], [-34, -4], [30, -6], [104, -8]]);
  const botones = esp ? [] : [-30, 30].flatMap((dx) => [-158, -112, -66, 0, 46].map((yy) => [fr + dx * K(g, [1, 0.86, 0.5]), (yy + (yy > 0 ? 10 : 0)) * (yy > 0 ? 1 - 0.55 * se : 1)])).filter(([a], i) => a < K(g, [200, 134, 112]));
  // sentado: el faldón del abrigo se abre y cae sobre cada muslo
  const PD = <Pierna m={pD} pie={pieD} giroPie={pD0.giroPie} />, PI = <Pierna m={pI} pie={pieI} giroPie={pI0.giroPie} />;
  const Falda = ({ m, s = 1 }) => { const lg = Math.hypot(m.B[0] - m.A[0], m.B[1] - m.A[1]), t = lg * lerp(0.2, 0.62, se) * (P.faldon ?? 1), d = suave([enIni(m, 40, 0, -54), enIni(m, 60, 1, -30), enIni(m, 60, 1, t * 0.5), [...enIni(m, 58, 1, t), 0.8], enIni(m, 58, 0, t + 9), [...enIni(m, 57, -1, t + 4), 0.8], enIni(m, 58, -1, t * 0.5), enIni(m, 56, -1, -30)]); return <g><Contorno ds={[d]} w={W * 0.7} /><Vol d={d} fill={C.abrigo} s={14} borde={3} encima={null} /><Recorte d={d}><Linea d={suave([enIni(m, 58, 1, t - 9), enIni(m, 58, 0, t), enIni(m, 57, -1, t - 5)], false)} w={F * 0.8} op={0.5} /><Linea d={suave([enIni(m, 58, 0.5, t), enIni(m, 58, 0.35, t * 0.5), enIni(m, 58, 0.3, t * 0.1)], false)} w={F} op={0.6} /></Recorte></g>; };
  if (solo) return <Giro x={x + (P.mueve || 0) * esc} y={y - 376 * esc - (P.sube || 0) * esc} esc={esc} voltea={v} rot={P.inclina || 0} cx={0} cy={P.inclina ? (376 + (P.sube || 0)) * esc : 0}><Giro rot={v ? -P.torso : P.torso}>{ve(D) && bD.el}{ve(I) && bI.el}</Giro></Giro>;
  const encimaP = se > 0.3 && !esp && <Giro rot={v ? P.torso : -P.torso}>{g < 40 && <g>{PD}<Falda m={pD} /></g>}{PI}<Falda m={pI} /></Giro>;
  return <Giro x={x + (P.mueve || 0) * esc} y={y - 376 * esc - (P.sube || 0) * esc} esc={esc} voltea={v} rot={P.inclina || 0} cx={0} cy={P.inclina ? (376 + (P.sube || 0)) * esc : 0}>
    {esp && g < 172 ? <g>{PI}{PD}</g> : <g>{!(encimaP && g < 40) && PD}{encimaP && g >= 40 && <Falda m={pD} />}{!encimaP && PI}</g>}
    <Giro rot={v ? -P.torso : P.torso}>
      {lejos && ve(D) && <g><Contorno ds={bD.sil} w={W} />{bD.el}</g>}{lejosI && ve(I) && <g><Contorno ds={bI.sil} w={W} />{bI.el}</g>}{!lejos && ve(D) && <Contorno ds={bD.sil} w={W} />}<Contorno ds={[...(ve(I) && !lejosI ? bI.sil : []), torso, cuello]} w={W} />
      <Vol d={cuello} fill={C.piel} s={30} borde={0} />
      <Vol d={torso} fill={C.abrigo} s={26} borde={3.5} encima={<g>{ve(I) && !lejosI && <Arroja d={mI.d} dist={14} />}{!lejos && ve(D) && <Arroja d={mD.d} dist={14} />}<Arroja d={solI} dist={9} /><Arroja d={solD} dist={9} /></g>}>
        {!esp && <g transform={dv ? `translate(${dv * 0.4} 0)` : undefined}><Plano d={recta(V)} fill={C.camisa} /></g>}
        <Plano d={`M-300 -50Q${fr * 0.6} -34 300 -50V-16Q${fr * 0.6} 0 -300 -16Z`} fill={C.cinturon} />
      </Vol>
      <Recorte d={torso}>
        {!esp && (() => { const tx = K(g, [0, 42, 62]), bx = K(g, [2, 60, 108]); const cor = suave([[tx - 9, -314, 0.6], [tx + 9, -314, 0.6], [tx + 7, -298, 0.6], [bx + 13, -224], [bx + 1, -197], [bx - 13, -224], [tx - 7, -298, 0.6]]); return <g><Vol d={cor} fill={C.corbata} s={6} borde={2} fino={F} /><Linea d={`M${tx - 7} -298Q${tx} -293 ${tx + 7} -298`} w={F} />
          <Linea d={suave([[tx - 12, -318], [tx - 26, -290], [tx - 8, -300]], false)} w={F} /><Linea d={suave([[tx + 10, -318], [tx + 22, -290], [tx + 8, -300]], false)} w={F} /></g>; })()}
        <Linea d={`M-300 -50Q${fr * 0.6} -34 300 -50M-300 -16Q${fr * 0.6} 0 300 -16`} w={F * 1.2} />
        {!esp && <g><Linea d={suave([[fr + 2, -188], [fr + 34 * K(g, [1, 0.8, 0.2]), -176], [fr + 43 * K(g, [1, 0.8, 0.2]), -110], [fr + 40 * K(g, [1, 0.8, 0.2]), -44]], false)} w={F * 1.3} /><Linea d={suave([[fr + 38 * K(g, [1, 0.8, 0.2]), -8], [fr + 42 * K(g, [1, 0.8, 0.3]), 110]], false)} w={F * 1.3} /></g>}
        {esp && <g><Linea d="M0 -262V-46M0 -10V110" w={F * 1.2} /><Linea d="M-124 -214Q0 -196 124 -214" w={F} op={0.7} /></g>}
        {[[-112, -8, -120, 60], [-70, -6, -76, 44], [92, -8, 104, 66], [-40, -52, -52, -84], [70, -52, 84, -82], [-104, -52, -100, -78]].map(([a, b, c, d], i) => <path key={i} d={cinta([[a, b], [(a + c) / 2 + 2, (b + d) / 2], [c, d]], [3.4, 2.4, 0.3])} fill={l.linea} opacity=".45" />)}
        {!esp && [[-84, 1], [86, -1]].map(([a, s], i) => { if (se > 0.3) return null; const c = K(g, [a, a < 0 ? -40 : 128, a < 0 ? 26 : 170]); return <g key={i}><Vol d={suave([[c - 26, 22, 0.7], [c + 26, 20, 0.7], [c + 27, 34, 0.7], [c, 38], [c - 27, 36, 0.7]])} fill={C.abrigo2} s={3} borde={2} fino={F} /></g>; })}
      </Recorte>
      {botones.map(([a, b], i) => <Vol key={i} d={circ(a, b, 6.5 * K(g, [1, 0.95, 0.8]), 6.5)} fill={C.laton} s={2.5} borde={1.8} fino={F} />)}
      {!esp && g < 100 && <g transform={`translate(${fr} 0) scale(${K(g, [1, 0.85, 0.4])} 1)`}><Vol d="M-17 -44Q0 -42 17 -44V-12Q0 -9 -17 -12Z" fill={C.laton} s={4} borde={2.5} fino={F * 1.1} /><Vol d="M-8 -35Q0 -34 8 -35V-21Q0 -19 -8 -21Z" fill={C.cinturon} s={0} borde={0} fino={F * 0.9} /></g>}
      {encimaP}<Llavero x={llav[0]} y={llav[1]} />
      {esp && !lejosI && ve(I) && bI.el}{!lejos && ve(D) && bD.el}{!esp && ve(I) && bI.el}{enMano === 'manos' && !esp && <g><GorraSuelta x={K(g, [0, 34, 90])} y={-74} rot={4} esc={0.92} boleto={boleto} />{!lejos && ve(D) && bD.encima}{ve(I) && bI.encima}</g>}
      <g transform={r || hb ? `translate(0 ${-3 * r}) rotate(${-hb * 0.18} 0 -290)` : undefined}><Vol d={solD} fill={C.abrigo2} s={7} borde={2.5} fino={F * 1.3} /><Vol d={solI} fill={C.abrigo2} s={7} borde={2.5} fino={F * 1.3} /></g>
      <Giro x={K(g, [0, 8, 4, -2, 0]) + (v ? -1 : 1) * (cabeza.x || 0)} y={-448 - 3.6 * r + (cabeza.baja || 0)} rot={v ? -cab.ladeo : cab.ladeo} cx={0} cy={100}><CabezaRamiro giro={hg} ex={ex} bocaForma={leeBoca(boca, ex.boca)} mira={v ? [-mirada[0], mirada[1]] : mirada} cabeceo={cab.cabeceo} parpado={parpadeo} gorra={enMano && enMano.startsWith('mano') ? 'no' : v && gorra.ladeo ? { ...gorra, ladeo: -gorra.ladeo } : gorra} boleto={boleto} joven={joven} /></Giro>
      {P[D].delante && ve(D) && bD.encima}{P[I].delante && ve(I) && bI.encima}
    </Giro>
  </Giro>;
};
// aro con llaves grandes: su seña de vigilante
const LLAVE = 'M-7 14A8 8 0 1 1 7 14L4 18V46H13V53H4V58H-3V18Z';
const Llavero = ({ x, y }) => { const l = useLuz(); return <g transform={`translate(${x} ${y})`}>
  <path d="M0 -14V2" stroke={l.linea} strokeWidth="9" /><path d="M0 -14V2" stroke={l.c(C.laton)} strokeWidth="4.5" />
  <circle cx="0" cy="18" r="17" fill="none" stroke={l.linea} strokeWidth="9.5" /><circle cx="0" cy="18" r="17" fill="none" stroke={l.c('#D8D3DE')} strokeWidth="4.6" />
  {[[24, 26, '#B9B3C4'], [-20, 28, C.laton], [2, 32, '#CFC9D8']].map(([r, yy, c], i) => <Giro key={i} x={-r * 0.35} y={yy} rot={r}><Contorno ds={[LLAVE]} w={3.6} /><Vol d={LLAVE} fill={c} s={3} borde={1.6} /><path d={circ(0, 8, 2.8)} fill={l.linea} /></Giro>)}
</g>; };

export const MEDIDAS_RAMIRO = { id: 'ramiro', cadera: 376, HO, CA, brazo: [130, 112], pierna: [128, 124], tobillo: 30, suela: 46.5, piso: -9, altura: 1000, nalga: 50 };

export const POSES_RAMIRO = {
  ordena: { giro: 24, pose: { torso: 2, der: { hombro: 74, codo: 12, tipo: 'senalar' }, izq: { hombro: 40, codo: -80, tipo: 'cadera' } }, cabeza: { giro: 32 }, expresion: 'enojado' },
  jarras: { giro: 0, pose: { izq: { hombro: 40, codo: -80, tipo: 'cadera' }, der: { hombro: 40, codo: -80, tipo: 'cadera' }, piernaIzq: { cadera: 7 }, piernaDer: { cadera: 7 } }, cabeza: { giro: -12, ladeo: -3 }, expresion: 'cansado' },
  alto: { giro: -14, pose: { torso: -2, izq: { hombro: 50, codo: 92, tipo: 'abierta' }, der: { hombro: 14, codo: -12, tipo: 'punno' } }, cabeza: { giro: -20 }, expresion: 'enojado' },
  saluda: { giro: 0, pose: { der: { hombro: 58, codo: 118, tipo: 'abierta', mano: -6 }, izq: { hombro: 12, codo: -14 } }, cabeza: { giro: 10, ladeo: 4 }, expresion: 'tierno' },
  duda: { giro: 0, pose: { der: { hombro: 12, codo: -156, tipo: 'punno', delante: true, mano: 6 }, izq: { hombro: 16, codo: -86, tipo: 'cadera', voltea: true } }, cabeza: { giro: 18, ladeo: -4 }, expresion: 'pensativo', mirada: [0.4, -0.6] },
  camina: { giro: 90, pose: { torso: 3, izq: { hombro: -24, codo: 26, tipo: 'relajada' }, der: { hombro: 26, codo: 34, tipo: 'agarrar' }, piernaIzq: { cadera: 26, rodilla: -10, giroPie: -14 }, piernaDer: { cadera: -20, rodilla: -26, giroPie: 34 } }, cabeza: { giro: 88 }, expresion: 'neutra' },
};
