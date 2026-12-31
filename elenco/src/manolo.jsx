import React from 'react';
import { espejo, lim } from './geo.js';
import { lugar, ladoIzq, pies, giroCuello, vivo, ladea, Tela, K, suave, recta, cinta, circ, enFin, enIni, lerp, Vol, Linea, Contorno, Plano, Recorte, Giro, Arroja, Mano, useLuz, pose as armaPose, resuelve, Pliegues, Bordes, banda, zapatoForma } from './cuerpo.jsx';
import { Ojo, Ceja } from './cara.jsx';
import { MedioBoleto } from './objetos.jsx';
import { Lentes, Bufanda, PeriodicoAbierto, Pintado } from './accesorios.jsx';

export const COLOR_MANOLO = { madera: '#E9D3AE', junta: '#C79E6C', parpado: '#D6B482', plata: '#C4C8D6', plataLuz: '#E4E7EF', ojo: '#7FA0B4', rubor: '#DE9A78', ceja: '#8A8FA6', chaleco: '#74496E', espalda: '#5A3A5B', raya: '#93658A', camisa: '#F6EFE2', pajarita: '#E2694A', liga: '#E2694A', cinta: '#F0CE5C', pantalon: '#4B4560', zapato: '#3A2C44', polaina: '#EADFCB', boton: '#E8C46A' };
const C = COLOR_MANOLO, W = 5.6, F = 2.2;

/* Cara pintada: no se deforma. La mandíbula es una pieza que baja en 4 escalones; los párpados son de madera; las cejas saltan. */
export const MANDIBULA = { M: 0, F: 1, S: 1, U: 1, I: 1, L: 2, E: 2, O: 2, sonrisaHabla: 2, A: 3 };
const ESCALON = [0, 6, 13, 21];
export const EXPRESIONES_MANOLO = {
  neutra: { ceja: { alto: 0, ang: -0.25, asim: 0 }, parpado: 0.82, iris: 0.78, quijada: 0, rubor: 0.75 },
  curioso: { ceja: { alto: 3, ang: -0.2, asim: 9 }, parpado: 0.92, iris: 0.82, quijada: 0, rubor: 0.75 },
  tierno: { ceja: { alto: 5, ang: -0.8, asim: 0 }, parpado: 0.7, iris: 1.05, quijada: 0, rubor: 1 },
  inquietante: { ceja: { alto: 10, ang: 0, asim: 0 }, parpado: 1.12, iris: 0.42, quijada: 2, rubor: 0.75 },
  asustado: { ceja: { alto: 11, ang: -1, asim: 0 }, parpado: 1.12, iris: 0.6, quijada: 3, rubor: 0.4 },
  apagado: { ceja: { alto: -1, ang: -0.2, asim: 0 }, parpado: 0, iris: 0.8, quijada: 0, rubor: 0.75 },
  brillante: { ceja: { alto: 6, ang: -0.9, asim: 0 }, parpado: 0.98, iris: 1.1, quijada: 0, rubor: 1, agua: 1 },
  ofendido: { ceja: { alto: 10, ang: 0.3, asim: 0 }, parpado: 0.46, iris: 0.8, quijada: 0, rubor: 0.75 },
  avergonzado: { ceja: { alto: 4, ang: -1, asim: 0 }, parpado: 0.5, iris: 0.85, quijada: 1, rubor: 1.6 },
  dormido: { ceja: { alto: 0, ang: -0.5, asim: 0 }, parpado: 0.12, iris: 0.8, quijada: 0, rubor: 0.75 },
};
const CARA = [
  [[0, -102], [46, -94], [74, -66], [84, -34], [85, -10], [83, 12], [79, 36], [73, 58], [62, 78], [46, 94], [24, 105], [0, 108], [-36, 101], [-71, 62], [-82, 18], [-85, -14], [-74, -66], [-46, -94]],
  [[2, -102], [48, -94], [72, -66], [78, -38], [74, -14], [77, 8], [76, 32], [71, 52], [63, 70], [52, 88], [34, 101], [10, 105], [-22, 96], [-58, 66], [-82, 22], [-86, -14], [-76, -66], [-46, -94]],
  [[-4, -102], [38, -94], [62, -70], [71, -44], [67, -18], [75, 4], [90, 21, 0.4], [73, 31], [74, 48], [68, 64], [66, 84], [46, 100], [16, 102], [-16, 80], [-60, 50], [-88, 0], [-80, -62], [-46, -94]],
  [[-2, -102], [20, -94], [44, -72], [54, -40], [54, -12], [56, 10], [56, 30], [50, 46], [40, 60], [26, 70], [6, 77], [-14, 78], [-40, 72], [-66, 54], [-84, 20], [-86, -14], [-76, -66], [-46, -94]],
  [[0, -102], [46, -94], [74, -66], [84, -34], [84, -10], [80, 12], [74, 30], [64, 46], [52, 60], [38, 70], [20, 77], [0, 79], [-28, 75], [-62, 52], [-80, 18], [-84, -14], [-74, -66], [-46, -94]]];
const PELO = [
  [[-83, -2, 0.6], [-91, -34], [-89, -78], [-60, -114], [-12, -131], [46, -133], [88, -106], [94, -60], [84, -2, 0.6], [77, -26], [73, -52], [54, -66], [16, -70], [-34, -90, 0.8], [-46, -62], [-66, -48], [-76, -26]],
  [[-46, 34, 0.6], [-94, 2], [-94, -66], [-58, -112], [-6, -131], [56, -131], [92, -104], [92, -64], [79, -30, 0.6], [74, -50], [66, -62], [50, -70], [30, -76], [4, -96, 0.8], [-6, -66], [-22, -44], [-34, -6]],
  [[-32, 60, 0.6], [-97, 16], [-96, -62], [-60, -108], [-8, -129], [44, -129], [86, -108], [94, -72], [71, -42, 0.6], [66, -52], [58, -60], [50, -66], [40, -72], [24, -88, 0.8], [16, -60], [8, -30], [0, 4]],
  [[-60, 58], [-94, 10], [-90, -68], [-54, -114], [0, -128], [52, -118], [84, -74], [82, -20], [68, 4], [56, -10], [48, 6], [44, 30], [34, 48], [16, 64], [-4, 71], [-26, 73], [-44, 68]],
  [[-83, 20], [-94, -30], [-88, -78], [-50, -118], [0, -128], [50, -118], [88, -78], [94, -30], [83, 20], [74, 42], [58, 58], [38, 67], [14, 71], [-8, 72], [-32, 69], [-54, 60], [-74, 42]]];

export const CabezaManolo = ({ giro = 0, ex, quijada = 0, mira = [0, 0], parpado = 1, agacha = 0, lentes = false }) => {
  const l = useLuz(), g = Math.min(180, Math.abs(giro)), cara = suave(K(g, CARA)), vis = g < 112, j = typeof quijada === 'number' ? lerp(ESCALON[Math.floor(lim(quijada, 0, 3))], ESCALON[Math.ceil(lim(quijada, 0, 3))], quijada % 1) : 0;
  const ag = agacha * 24; // cabeza inclinada hacia delante: la cara baja, las orejas suben y se ve más pelo
  const pp = !ag ? K(g, PELO) : K(g, PELO).map(([a, b, e], i) => (i > 8 && i < 16 ? [a, b + ag * 1.25, e] : [a, b, e])), pelo = suave(pp), mx = K(g, [[0, 1], [38, 0.82], [60, 0.45], [60, 0], [60, 0]]), k = mx[1];
  const T = 58 + ag * 0.75, izqX = mx[0] - 27 * k, derX = g < 45 ? lerp(mx[0] + 27 * k, 90, 0) : mx[0] + 27 * k;
  // mandíbula: trozo inferior de la cara entre dos cortes
  const zonaJ = recta([[izqX, T], [g > 50 ? 120 : derX, T], [g > 50 ? 120 : lerp(derX, mx[0] + 22 * k, 0.6), 130], [mx[0] - 22 * k, 130]]);
  const oI = K(g, [[-34, 1], [0, 0.96], [46, 0.62], [70, 0], [70, 0]]), oD = K(g, [[34, 1], [58, 0.64], [80, 0], [90, 0], [90, 0]]);
  const e1 = K(g, [[-86, 18, 0.8], [-54, 20, 1], [-8, 18, 1.05], [36, 18, 1], [86, 18, 0.8]]), e2 = K(g, [[86, 18, 0.8], [56, 18, 0.5], [30, 18, 0.4], [-54, 18, 0.8], [-86, 18, 0.8]]), dentro = g > 30 && g < 150;
  if (ag) { e1[1] -= ag * 0.7; e2[1] -= ag * 0.7; }
  const oreja = (e, s) => suave([[-2, -17], [-13, -20], [-21, -6], [-17, 10], [-7, 20], [4, 12]].map(([a, b]) => [e[0] + a * e[2] * s, e[1] + b]));
  const Oreja = ({ e, s }) => <g><Vol d={oreja(e, s)} fill={C.madera} s={5} fino={F} /><Linea d={suave([[-14, -10], [-8, -12], [-6, 2], [-10, 9]].map(([a, b]) => [e[0] + a * e[2] * s, e[1] + b]), false)} w={F * 0.8} op={0.6} /></g>;
  const nx = K(g, [0, 46, 90, 90, 90]), ab = Math.min(ex.parpado, 1.2 * parpado), ce = ex.ceja;
  const J = <g transform={`translate(0 ${j})`}><Recorte d={ag ? recta([[izqX, T], [g > 50 ? 120 : derX, T], [g > 50 ? 120 : lerp(derX, mx[0] + 22 * k, 0.6), 130], [mx[0] - 22 * k, 130]]) : zonaJ}><Vol d={cara} fill={C.madera} s={16} borde={0} /></Recorte></g>;
  return <g>
    <Contorno w={W} ds={[cara, pelo, oreja(e1, 1), oreja(e2, -1)]} />
    {vis && j > 0 && <g transform={`translate(0 ${j})`}><Recorte d={recta([[izqX - 20, T + 1], [150, T + 1], [150, 160], [izqX - 20, 160]])}><Recorte d={recta([[izqX - F / 2, T], [g > 50 ? 150 : derX + F / 2, T], [g > 50 ? 150 : derX + F / 2, 160], [izqX - F / 2, 160]])}><Contorno w={W} ds={[cara]} /></Recorte></Recorte></g>}
    <Oreja e={e2} s={-1} />{!dentro && <Oreja e={e1} s={1} />}
    <Vol d={cara} fill={C.madera} s={19} borde={3.5} encima={<Arroja d={pelo} dist={9} />}>
      {vis && [oI, oD].map((o, i) => o[1] > 0.4 && <Plano key={i} d={circ(o[0] + (i ? 14 : -14) * o[1], 34 + ag, 12 * o[1], 12)} fill={C.rubor} op={0.6 * ex.rubor} />)}
      {vis && <Plano d={suave([[nx - 5, 30 + ag, 0.5], [nx + g * 0.06, 6 + ag], [nx + 8, 30 + ag, 0.5], [nx + 1, 34 + ag]])} fill={C.junta} op={g < 74 ? 0.75 : 0} />}
    </Vol>
    {vis && <g>
      {g < 74 && <Linea d={`M${nx - 4} ${31 + ag}q6 5 ${11} -1`} w={F} />}
      <Recorte d={cara}>
        {/* veta de la madera */}
        {[0, 9].map((q) => <Linea key={q} d={`M${K(g, [-70, -46, 4]) + q} ${58 + q * 0.4}q-2 16 ${10 + q * 0.4} ${26 - q * 0.4}`} w={1.7} op={0.4} />)}
        {[[oI, -1], [oD, 1]].map(([o, s], i) => <g key={i}>
          <Ojo x={o[0]} y={3 + ag} agua={ex.agua || 0} w={15} h={17} tapa={C.parpado} sx={o[1]} lado={s} abierto={ab} iris={ex.iris} mira={mira} color={C.ojo} raya={4.4} blanco="#FDFBF7" inf={0} />
          <Ceja x={o[0]} y={-31 + ag * 0.9} sx={o[1]} lado={s} largo={30} grueso={4.6} alto={ce.alto * 0.8 + (i ? ce.asim : 0)} ang={ce.ang} curva={0.55} color={C.ceja} />
        </g>)}
      </Recorte>
      {lentes && <Lentes oI={oI} oD={oD} y={3 + ag} g={g} oreja={e1} />}
      {/* hueco de la boca, labio pintado y mandíbula */}
      {j > 0 && <Recorte d={recta([[izqX, T], [g > 50 ? 100 : derX, T], [g > 50 ? 100 : derX, T + j + 4], [izqX, T + j + 4]])}><Recorte d={cara}><Plano d="M-150 0H150V150H-150Z" fill="#35182C" /><Plano d={`M${izqX} ${T}H130V${T + Math.min(5, j * 0.5)}H${izqX}Z`} fill="#F7F0E4" /></Recorte></Recorte>}
      {J}
      <g transform={`translate(0 ${j})`}><Recorte d={cara}><Linea d={`M${mx[0] - 5 * k} ${T + 17}q${5 * k} 3 ${10 * k} 0`} w={F * 0.8} op={0.45} />
        <Linea d={recta([[izqX, T], [mx[0] - 22 * k, 130]], false)} w={F} />{g < 60 && <Linea d={recta([[derX, T], [mx[0] + 23 * k, 130]], false)} w={F} op={g > 50 ? 0 : 1} />}</Recorte>
        <Recorte d={cara}><Linea d={`M${izqX} ${T}H${g > 50 ? 120 : derX}`} w={F * 1.1} /></Recorte></g>
      <Recorte d={cara}><Linea d={`M${izqX} ${T}H${g > 50 ? 120 : derX}`} w={F * 1.1} />
        {[izqX, derX].map((a, i) => <path key={i} d={circ(a, T, 3)} fill={l.linea} opacity={i && g > 50 ? 0 : 1} />)}</Recorte>
    </g>}
    <Vol d={pelo} fill={C.plata} s={10} borde={3.4} fino={F}>
      <Plano d={cinta([[pp[13][0] + 14, -106], [lerp(pp[13][0], pp[6][0], 0.5), -114], [pp[6][0] - 16, -94], [pp[7][0] - 13, -58]], [0.5, 6, 6, 0.5])} fill={C.plataLuz} />
    </Vol>
    {dentro && <Oreja e={e1} s={1} />}
    <Recorte d={pelo}>{[[0.2, 0.2], [0.7, 0.55]].map(([a, b], i) => <g key={i}><Linea d={suave([[pp[13][0] + 12, pp[13][1] + 2 - (1 - a) * 10], [lerp(pp[13][0], pp[5][0], 0.55), lerp(-116, -84, a)], [lerp(pp[8][0], pp[7][0], b), lerp(-74, -34, a)]], false)} w={F} op={g < 112 ? 0.6 : 0} /><Linea d={suave([[pp[13][0] - 7, pp[13][1] + a * 14 - 4], [lerp(pp[13][0], pp[2][0], 0.5), lerp(-98, -58, a)], [lerp(pp[1][0], pp[16][0], b * 0.8), lerp(-40, 0, a)]], false)} w={F} op={g < 112 ? 0.6 : 0} /></g>)}
      {g >= 112 && [-50, -24, 4, 30, 54].map((a) => <Linea key={a} d={suave([[a * 0.3, -112], [a * 1.1, -40], [a, 66]], false)} w={F} op={0.55} />)}</Recorte>
  </g>;
};

const TORSO = [
  [[-30, -330], [30, -330], [70, -318], [88, -272], [84, -190], [69, -112], [74, -44], [77, 18, 0.7], [36, 46, 0.8], [0, 12, 0.7], [-36, 46, 0.8], [-77, 18, 0.7], [-74, -44], [-69, -112], [-84, -190], [-88, -272], [-70, -318]],
  [[-32, -330], [34, -328], [66, -312], [84, -266], [86, -190], [73, -112], [76, -44], [75, 18, 0.7], [62, 44, 0.8], [36, 12, 0.7], [6, 46, 0.8], [-66, 20, 0.7], [-65, -44], [-60, -112], [-70, -190], [-74, -268], [-58, -314]],
  [[-32, -328], [26, -324], [44, -302], [60, -258], [64, -190], [54, -112], [53, -44], [54, 20, 0.7], [46, 42, 0.8], [24, 30, 0.7], [0, 25, 0.8], [-50, 20, 0.7], [-52, -44], [-46, -112], [-62, -190], [-66, -262], [-50, -308]]];
const recto = (t) => t.map((p, i) => (i > 7 && i < 11 ? [p[0], 24, 0] : p));
TORSO.push(recto(espejo(TORSO[1]).map((p, i, a) => a[(18 - i) % 17])), recto(TORSO[0]));
const HO = { izq: [[-74, -278], [-50, -276], [-6, -272], [40, -276], [-74, -278]], der: [[74, -278], [64, -274], [10, -270], [-60, -276], [74, -278]] };
const CA = { izq: [[-36, 14], [-28, 14], [-4, 14], [20, 14], [-36, 14]], der: [[36, 14], [32, 14], [6, 14], [-28, 14], [36, 14]] };
const L = [148, 134], P2 = [206, 196], ANP = [40, 37, 29, 30, 27];

const Tubo = (m, a, b, w1, w2) => { const p = (t, s, w) => [m.B[0] + m.u2[0] * t + m.n2[0] * s * w, m.B[1] + m.u2[1] * t + m.n2[1] * s * w]; return suave([p(a, 1, w1), p((a + b) / 2, 1, w1 * 1.04), p(b, 1, w2), p(b, -1, w2), p((a + b) / 2, -1, w1 * 1.04), p(a, -1, w1)]); };
const Zapato = ({ pie }) => { const q = Math.abs(pie), d = suave(zapatoForma(pie)); return { d, el: <g>
  <Vol d={d} fill={C.zapato} s={8} borde={3.5}><Plano d={suave([[-40, -40], [40, -40], [lerp(26, 24, q), 2], [lerp(6, 8, q), 14], [lerp(-20, -12, q), 10], [-40, 14]])} fill={C.polaina} /></Vol>
  <Recorte d={d}><Linea d={suave([[lerp(30, 24, q), -4], [lerp(6, 8, q), 14], [lerp(-18, -12, q), 10], [-34, 14]], false)} w={F} />{[-14, -4, 6].map((a) => <path key={a} d={circ(lerp(14, 2, q), a, 2.6)} fill={C.zapato} />)}<Linea d="M-80 29H90" w={F} op={0.8} /></Recorte></g> }; };
const Pierna = ({ m, pie, giroPie = 0 }) => { const z = Zapato({ pie }), tob = suave([enFin(m, 12, 1, 8), enFin(m, 11, 1, -26), enFin(m, 11, -1, -26), enFin(m, 12, -1, 8)]); return <g>
  <Contorno ds={[tob, m.d]} w={W} /><Vol d={tob} fill={C.madera} s={6} borde={2} />
  <Giro x={m.C[0] + m.u2[0] * 30} y={m.C[1] + m.u2[1] * 30} rot={giroPie} voltea={pie < 0}><Contorno ds={[z.d]} w={W} />{z.el}</Giro>
  <Contorno ds={[m.d]} w={F} /><Tela m={m} fill={C.pantalon} s={12} borde={3} W={W * 0.66} F={F} />
  <Linea d={m.dos ? suave([[m.B[0], m.B[1]], enFin(m, 1, 0, 2)], false) : suave([[m.A[0], m.A[1] + 40], [m.B[0] + m.n2[0] * 3, m.B[1] + m.n2[1] * 3], enFin(m, 1, 0, 2)], false)} w={F * 0.8} op={0.5} />
  {[[0.7, 14, -0.5], [-0.6, 24, 0.5]].map(([s, t, e], i) => <Linea key={i} d={suave([enFin(m, 27, s, t), enFin(m, 27, s + e * 0.6, t - 6), enFin(m, 27, s + e * 1.4, t - 3)], false)} w={F} op={0.75} />)}
</g>; };
const Brazo = ({ A, lado, p, voltea, objeto, l, lisa }) => {
  const m = resuelve(A, lado, p, L[0], L[1], [34, 34, 32, 26, 20]), C2 = [m.B[0] + m.u2[0] * 52, m.B[1] + m.u2[1] * 52], s = { ...resuelve(A, lado, p, L[0], 52, [34, 34, 32, 32, 30]), lado };
  const dob = banda(s, 31, 14, 1.04, 6), tubo = Tubo(m, 40, m.lado ? L[1] * (p.esc ? p.esc[1] : 1) - 5 : 0, 16, 11), bola = circ(m.C[0], m.C[1], 12.5), liga = suave([enIni(s, 36, 1, 78), enIni(s, 36, 1, 92), enIni(s, 36, 0, 96), enIni(s, 36, -1, 92), enIni(s, 36, -1, 78), enIni(s, 36, 0, 82)]);
  const mano = <g><Contorno ds={[tubo]} w={W * 0.8} /><Mano madera tipo={p.tipo} x={m.C[0] + m.u2[0] * 10} y={m.C[1] + m.u2[1] * 10} rot={m.ang + (p.mano || 0)} esc={0.84} voltea={voltea} piel={C.madera} objeto={objeto} trazo={W * 0.8} fino={F * 0.9} />
    <Vol d={tubo} fill={C.madera} s={7} borde={2.5} fino={F * 0.7} /><Linea d={recta([enFin(m, 6, 0.4, 24), enFin(m, 6, 0.8, 52)], false)} w={1.5} op={0.35} /><Contorno ds={[bola]} w={F} /><Vol d={bola} fill={C.junta} s={5} borde={2.5} /></g>;
  return { m: s, sil: [s.d, dob, tubo], encima: mano, el: <g>{mano}
    <Contorno ds={[s.d, dob]} w={F} />{s.dos ? <Vol d={s.dos.d1} fill={C.camisa} s={13} borde={0} encima={<Arroja d={s.dos.d2} dist={8} />} /> : <Vol d={s.d} fill={C.camisa} s={13} borde={0} />}<Recorte d={s.d}><Vol d={liga} fill={C.liga} s={7} borde={0} fino={F * 0.9} /></Recorte>{s.dos ? <g><Linea d={s.dos.l1} w={W * 0.66} /><Vol d={s.dos.d2} fill={C.camisa} s={13} borde={0} />{s.dos.pl2.map((q, i) => <Linea key={i} d={suave(q, false)} w={F} op={0.7} />)}<Linea d={s.dos.l2} w={W * 0.66} /></g> : <Pliegues m={s} w={F} />}
    <Linea d={suave([enIni(s, 34, 0.98, 30), enIni(s, 34, 0.3, 8), enIni(s, 34, -0.4, 8), enIni(s, 34, -0.98, 30)], false)} w={F} op={0.7} />
    {[[0.6, 74, 56], [-0.3, 76, 52], [0.1, 98, 116], [-0.6, 98, 112]].map(([a, b, c], i) => <Linea key={i} d={recta([enIni(s, 34, a, b), enIni(s, 34, a * 0.8, c)], false)} w={F * 0.8} op={0.6} />)}
    {!s.dos && <Bordes m={s} w={W * 0.66} desde={[2, 2]} />}<Vol d={dob} fill={C.camisa} s={8} borde={0} fino={F} /></g> };
};

const ManoloFigura = ({ x = 0, y = 0, esc = 1, giro = 0, cabeza = {}, pose: pp, expresion = 'neutra', mirada = [0, 0], boca, parpadeo = 1, objetoIzq, objetoDer, base = false, panuelo = false, bufanda = false, lentes = false, periodico = false, solo, sin = [] }) => {
  const v = giro < 0, g = Math.min(180, Math.abs(giro)), P = armaPose(pp), I = v ? 'der' : 'izq', D = v ? 'izq' : 'der', perf = g > 62 && g < 118, sI = ladoIzq(g), l = useLuz(), esp = g > 118, lejos = g > 25 && g < 118, lejosI = esp && g < 152, gc = giroCuello(g), r = P.respira || 0, hb = (v ? -1 : 1) * (P.hombros || 0), cd = (v ? -1 : 1) * (P.caderas || 0), ve = (k) => !sin.includes(k) && (!solo || solo.includes(k));
  const pI0 = P[v ? 'piernaDer' : 'piernaIzq'], pD0 = P[v ? 'piernaIzq' : 'piernaDer'], pI = resuelve(ladea(lugar(CA, g, 'izq'), 0, 0, cd), sI, pI0, P2[0], P2[1], ANP), pD = resuelve(ladea(lugar(CA, g, 'der'), 0, 0, cd), 1, pD0, P2[0], P2[1], ANP);
  const [pieI, pieD] = pies(g, [-0.5, 0.25, 1, -0.2, -0.35], [0.5, 0.85, 1, 0.2, 0.35]);
  const bI = Brazo({ l, lisa: perf, A: ladea(lugar(HO, g, 'izq'), r, hb), lado: sI, p: P[I], voltea: !(perf || esp || P[I].tipo === 'relajada') !== !!P[I].voltea, objeto: v ? objetoDer : objetoIzq }), bD = Brazo({ l, A: ladea(lugar(HO, g, 'der'), r, hb), lado: 1, p: P[D], voltea: (esp || (P[D].tipo === 'relajada' && !perf)) !== !!P[D].voltea, objeto: v ? objetoIzq : objetoDer });
  const T = suave(vivo(K(g, TORSO), r, hb)), fr = K(g, [0, 36, 52, 160, 160]), ex = typeof expresion === 'string' ? EXPRESIONES_MANOLO[expresion] || EXPRESIONES_MANOLO.neutra : { ...EXPRESIONES_MANOLO.neutra, ...expresion };
  const q = boca === undefined || boca === null ? ex.quijada : typeof boca === 'number' ? boca : MANDIBULA[boca] ?? 0;
  const cx = K(g, [0, 5, 2, -2, 0]), cuello = suave([[-20, -424], [20, -424], [22, -384], [25, -350], [27, -316], [-27, -316], [-25, -350], [-22, -384]].map(([a, b]) => [a + cx, b]));
  const V = K(g, [[[-26, -334], [26, -334], [3, -176], [-3, -176]], [[-10, -334], [44, -332], [40, -176], [34, -176]], [[16, -330], [36, -322], [58, -178], [54, -176]], [[160, 0], [161, 0], [161, 1], [160, 1]], [[160, 0], [161, 0], [161, 1], [160, 1]]]);
  const alaI = suave(K(gc, [[[-2, -322, 0.9], [-26, -350, 0.8], [-34, -330], [-30, -300, 0.9]], [[26, -322, 0.9], [-4, -350, 0.8], [-28, -334], [-6, -300, 0.9]], [[34, -320, 0.9], [14, -348, 0.8], [-24, -338], [8, -300, 0.9]], [[20, -330, 0.9], [14, -348, 0.8], [-28, -338], [-26, -314, 0.9]], [[2, -318, 0.9], [2, -348, 0.8], [-30, -344], [-32, -316, 0.9]]]));
  const alaD = suave(K(gc, [[[2, -322, 0.9], [26, -350, 0.8], [34, -330], [30, -300, 0.9]], [[26, -322, 0.9], [36, -348, 0.8], [44, -330], [42, -302, 0.9]], [[32, -320, 0.9], [34, -342, 0.8], [38, -328], [40, -308, 0.9]], [[20, -330, 0.9], [24, -346, 0.8], [28, -334], [28, -314, 0.9]], [[-2, -318, 0.9], [-2, -348, 0.8], [30, -344], [32, -316, 0.9]]]));
  const px = g > 90 && g < 118 ? 38 : K(g, [0, 27, 38, 0, 0]), pk = esp ? 0 : g > 90 ? 0.42 - (g - 90) * 0.008 : K(g, [1, 0.82, 0.42, 0, 0]), laz = (s) => suave([[0, -4], [16, -17], [35, -20, 0.6], [32, 0], [35, 19, 0.6], [16, 14], [0, 5]].map(([a, b]) => [px + a * s * pk, -312 + b]));
  const cab = { ladeo: 0, cabeceo: 0, ...cabeza }, hg = Math.abs(v ? -(cabeza.giro ?? giro) : (cabeza.giro ?? giro));
  const met = K(g, [[-44, 47, -92, -34], [-20, 62, -92, -34], [-6, 50, -92, -34], [-50, 40, 0, 0], [-50, 50, 0, 0]]);
  const cintaD = (x0, x1, yf) => cinta([[x0 * 0.62, -334], [x0, -296], [x1, -190], [x1 * 1.02, yf]], () => 8.5);
  const m1 = !esp && cintaD(met[0], met[0] * 1.05 + (g > 60 ? 6 : 0), -78), m2 = !esp && cintaD(met[1], met[1] * 1.02, -36);
  const Metro = ({ d, x1, yf }) => <g><Contorno ds={[d]} w={F} /><Vol d={d} fill={C.cinta} s={3} borde={0} /><Recorte d={d}>{Array.from({ length: 13 }, (_, i) => yf - 6 - i * 13).map((yy, i) => <Linea key={i} d={`M${x1 - 10} ${yy}h${i % 2 ? 8 : 12}`} w={1.6} op={0.8} />)}<Plano d={`M${x1 - 14} ${yf - 5}h30v12h-30z`} fill="#B9B3C4" /></Recorte></g>;
  const PI = <Pierna m={pI} pie={pieI} giroPie={pI0.giroPie} />, PD = <Pierna m={pD} pie={pieD} giroPie={pD0.giroPie} />, espera = P.piernasDelante, baja = cab.baja || 0, agacha = lim(cab.agacha || 0, 0, 1);
  if (solo) return <Giro x={x + (P.mueve || 0) * esc} y={y - 482 * esc - (P.sube || 0) * esc} esc={esc} voltea={v} rot={P.inclina || 0} cx={0} cy={P.inclina ? (482 + (P.sube || 0)) * esc : 0}><Giro rot={v ? -P.torso : P.torso}>{ve(D) && bD.el}{ve(I) && bI.el}</Giro></Giro>;
  return <Giro x={x + (P.mueve || 0) * esc} y={y - 482 * esc - (P.sube || 0) * esc} esc={esc} voltea={v} rot={P.inclina || 0} cx={0} cy={P.inclina ? (482 + (P.sube || 0)) * esc : 0}>
    {base && <g><Contorno ds={['M-7 0H7V470H-7Z', 'M-110 466Q0 454 110 466L116 482H-116Z']} w={W} /><Vol d="M-7 0H7V470H-7Z" fill="#9A93AC" s={5} /><Vol d="M-110 466Q0 454 110 466L116 482H-116Z" fill="#9A93AC" s={7} /></g>}
    {esp && g < 172 ? <g>{PI}{PD}</g> : <g>{!(espera && g < 40) && PD}{!espera && PI}</g>}
    <Giro rot={v ? -P.torso : P.torso}>
      {lejos && ve(D) && <g><Contorno ds={bD.sil} w={W} />{bD.el}</g>}{lejosI && ve(I) && <g><Contorno ds={bI.sil} w={W} />{bI.el}</g>}{!lejos && ve(D) && <Contorno ds={bD.sil} w={W} />}<Contorno ds={[...(ve(I) && !lejosI ? bI.sil : []), T, cuello]} w={W} />
      <Vol d={cuello} fill={C.madera} s={13} borde={3} encima={<Arroja d={suave(K(hg, CARA).map(([a, b]) => [a + cx, b - 500]))} dist={16} />} /><Recorte d={cuello}>{[-374, -362].map((b) => <Linea key={b} d={`M-60 ${b}Q${cx} ${b + 9} 60 ${b}`} w={F} />)}</Recorte>
      <Vol d={T} fill={esp ? C.espalda : C.chaleco} s={18} borde={3.5} encima={<g>{ve(I) && !lejosI && <Arroja d={bI.m.d} dist={11} />}{!lejos && ve(D) && <Arroja d={bD.m.d} dist={11} />}</g>}>
        {!esp && Array.from({ length: 13 }, (_, i) => -84 + i * 14).map((a) => { const w = fr + a * K(g, [1, 0.88, 0.7]); return <path key={a} d={suave([[w * 1.02, -330], [w * 0.92 + fr * 0.05, -112], [w * 1.03, 50]], false)} stroke={l.c(C.raya)} strokeWidth="1.8" fill="none" opacity=".8" />; })}
        {!esp && <Plano d={recta(V)} fill={C.camisa} />}
      </Vol>
      <Recorte d={T}>
        {!esp && <g><Linea d={recta([V[0], V[3]], false)} w={F * 1.5} /><Linea d={recta([V[1], V[2]], false)} w={F * 1.5} /><Linea d={suave([[fr, -176], [fr + 4, -90], [fr, 16]], false)} w={F * 1.3} />
          {[-298, -262, -226].map((b) => <path key={b} d={circ(lerp(px, fr, (b + 334) / 158), b + 22, 2.6)} fill={l.linea} opacity=".7" />)}
          {[-152, -112, -72, -32].map((b) => <Vol key={b} d={circ(fr - 6 * K(g, [1, 0.8, 0.4]), b, 5 * K(g, [1, 0.9, 0.6]), 5)} fill={C.boton} s={2} borde={1.4} fino={F * 0.9} />)}
          {[[-42, 1], [44, -1]].map(([a, s], i) => { const c = K(g, [a, a < 0 ? -18 : 66, a < 0 ? 4 : 120]); return <Vol key={i} d={recta([[c - 17, -40 + s * 3], [c + 17, -40 - s * 3], [c + 17, -31 - s * 3], [c - 17, -31 + s * 3]])} fill={C.espalda} s={2} borde={0} fino={F} />; })}</g>}
        {esp && <g><Linea d="M0 -320V30" w={F * 1.1} /><Plano d="M-90 -96L-6 -88V-74L-90 -80ZM90 -96L6 -88V-74L90 -80Z" fill={C.chaleco} /><Linea d="M-90 -96L-6 -88V-74L-90 -80M90 -96L6 -88V-74L90 -80" w={F} /><Vol d="M-12 -92H12V-70H-12Z" fill={C.boton} s={3} fino={F} /></g>}
        {[[-60, -100, -36, -112], [62, -96, 38, -110], [-62, -70, -40, -66]].map(([a, b, c, d], i) => <path key={i} d={cinta([[a, b], [(a + c) / 2, (b + d) / 2 + 3], [c, d]], [3, 2.2, 0.3])} fill={l.linea} opacity=".5" />)}
      </Recorte>
      {!esp && <g><Metro d={m2} x1={met[1] * 1.02} yf={-36} /><Metro d={m1} x1={met[0] * 1.05 + (g > 60 ? 6 : 0)} yf={-78} /></g>}
      {esp && <g>{(() => { const d = suave([[-46, -324], [0, -312], [46, -324], [50, -308], [0, -294], [-50, -308]]); return <g><Contorno ds={[d]} w={F} /><Vol d={d} fill={C.cinta} s={4} borde={0} /></g>; })()}</g>}
      {panuelo && g < 80 && (() => { const c = K(g, [[23, 1], [58, 0.8], [62, 0.3]]); return <g transform={`translate(${c[0]} -204) scale(${c[1]} 1)`}><g transform="rotate(5)"><MedioBoleto w={32} h={34} y={-25} trazo={F * 1.2} /></g><Contorno ds={['M-21 0L21 -3V9L-21 12Z']} w={F * 0.6} /><Vol d="M-21 0L21 -3V9L-21 12Z" fill={C.espalda} s={2} borde={0} fino={F} /></g>; })()}
      {espera && !esp && <Giro rot={v ? P.torso : -P.torso}>{g < 40 && PD}{PI}</Giro>}
      {periodico && !esp && <PeriodicoAbierto x={K(g, [0, 34, 70])} y={-150} k={K(g, [1, 0.9, 0.5])} v={v} />}
      {esp && !lejosI && ve(I) && bI.el}{!lejos && ve(D) && bD.el}{!esp && ve(I) && bI.el}{periodico && !esp && <g>{ve(D) && !lejos && bD.encima}{ve(I) && bI.encima}</g>}
      <Vol d={alaD} fill={C.camisa} s={5} borde={0} fino={F * 1.2} /><Vol d={alaI} fill={C.camisa} s={5} borde={0} fino={F * 1.2} />
      {pk > 0.1 && <g><Contorno ds={[laz(1), laz(-1)]} w={F * 1.5} />{[1, -1].map((s) => <g key={s}><Vol d={laz(s)} fill={C.pajarita} s={6} borde={2.5} fino={F * 0.8} /><Linea d={`M${px + 6 * s * pk} -314L${px + 20 * s * pk} -320M${px + 6 * s * pk} -310L${px + 18 * s * pk} -304`} w={F * 0.8} op={0.7} /></g>)}<Vol d={suave([[px - 8 * pk, -321], [px + 8 * pk, -321], [px + 9 * pk, -311], [px + 8 * pk, -302], [px - 8 * pk, -302], [px - 9 * pk, -311]])} fill={C.pajarita} s={4} borde={2} fino={F * 1.2} /></g>}
      {bufanda && <Bufanda g={g} cx={cx} />}
      <Giro x={cx + (v ? -1 : 1) * (cab.x || 0)} y={-500 + cab.cabeceo + baja - 3 * r} rot={v ? -cab.ladeo : cab.ladeo} cx={0} cy={110}><CabezaManolo giro={hg} ex={ex} quijada={q} mira={v ? [-mirada[0], mirada[1]] : mirada} parpado={parpadeo} agacha={agacha} lentes={lentes} /></Giro>
      {P[D].delante && ve(D) && bD.encima}{P[I].delante && ve(I) && bI.encima}
    </Giro>
  </Giro>;
};

export const Manolo = ({ pintura = 0, pinturaAncho = 520, pinturaAlto = 1115, ...p }) => (pintura > 0 ? <Pintado nivel={pintura} x={p.x} y={p.y} alto={pinturaAlto * (p.esc || 1)} ancho={pinturaAncho * (p.esc || 1)}><ManoloFigura {...p} /></Pintado> : <ManoloFigura {...p} />);

export const MEDIDAS_MANOLO = { id: 'manolo', cadera: 482, HO, CA, brazo: [148, 134], pierna: [206, 196], tobillo: 30, suela: 38, piso: 0.5, altura: 1115, nalga: 38 };

export const POSES_MANOLO = {
  quieto: { giro: 0, base: true, pose: { izq: { hombro: 7, codo: -6 }, der: { hombro: 7, codo: -6 }, piernaIzq: { cadera: 2, rodilla: 0 }, piernaDer: { cadera: 2, rodilla: 0 } }, expresion: 'neutra' },
  reverencia: { giro: 30, pose: { torso: 16, izq: { hombro: 8, codo: -112, tipo: 'cadera', mano: 6, voltea: true }, der: { hombro: 62, codo: 20, tipo: 'abierta' } }, cabeza: { giro: 34, ladeo: 6 }, expresion: 'tierno' },
  marioneta: { giro: 0, pose: { torso: -3, izq: { hombro: 84, codo: -78, tipo: 'relajada' }, der: { hombro: 82, codo: 84, tipo: 'relajada', mano: 40 }, piernaIzq: { cadera: 6, rodilla: 6 }, piernaDer: { cadera: 16, rodilla: -26 } }, cabeza: { giro: 0, ladeo: 19 }, expresion: 'inquietante' },
  mide: { giro: 38, pose: { torso: 3, izq: { hombro: 24, codo: 60, tipo: 'agarrar', esc: [1, 0.9] }, der: { hombro: 78, codo: 8, tipo: 'sostener' } }, cabeza: { giro: 46, ladeo: 4 }, expresion: 'curioso' },
  corazon: { giro: 0, pose: { der: { hombro: 16, codo: -124, tipo: 'cadera', delante: true, mano: 8, voltea: true }, izq: { hombro: 9, codo: -8 } }, cabeza: { giro: -14, ladeo: -10 }, expresion: 'tierno' },
  camina: { giro: 90, pose: { torso: 0, izq: { hombro: -30, codo: 6, tipo: 'relajada' }, der: { hombro: 34, codo: 6, tipo: 'relajada' }, piernaIzq: { cadera: 27, rodilla: 0, giroPie: -22 }, piernaDer: { cadera: -24, rodilla: -6, giroPie: 26 } }, cabeza: { giro: 20 }, expresion: 'neutra' },
};
