import React from 'react';
import { lim, rad, espejo } from './geo.js';
import { lugar, ladoIzq, pies, giroCuello, vivo, ladea, Tela, K, suave, recta, cinta, circ, enFin, enIni, lerp, Vol, Linea, Contorno, Plano, Recorte, Giro, Arroja, Mano, useLuz, pose as armaPose, resuelve, Pliegues, Bordes, banda, zapatoForma } from './cuerpo.jsx';
import { OjoSimple, Ceja, Boca, expresion as leeExp, boca as leeBoca } from './cara.jsx';

export const COLOR_NICO = { piel: '#F2C6A0', unna: '#FBDFC8', pelo: '#7B4A30', peloLuz: '#A56A42', rizo: '#96603C', corto: '#5E3726', ojo: '#4FA463', peca: '#C98A62', chaqueta: '#E0A336', chaqueta2: '#F0BE55', forro: '#7A3E54', camiseta: '#F4E9D6', raya: '#3E7C82', pantalon: '#4E6A72', vuelta: '#8FA9A6', zapato: '#C5503C', goma: '#F3EADB', bolso: '#8A5A3C', bolsoTapa: '#A36E48', chapa: '#7A4FC0' };
const C = COLOR_NICO, W = 6.2, F = 2.4;
import { Linterna, BOLETO } from './objetos.jsx';
import { BoletoCara, Pintado, Cascara } from './accesorios.jsx';

/* ---------- Cabeza ---------- */
const CARA = [
  [[0, -96], [46, -88], [72, -62], [80, -32], [81, -8], [81, 12], [79, 32], [74, 52], [64, 70], [50, 86], [28, 100], [0, 106], [-28, 100], [-58, 78], [-79, 32], [-81, -8], [-72, -62], [-46, -88]],
  [[2, -96], [50, -88], [72, -62], [78, -36], [74, -12], [78, 8], [79, 28], [75, 46], [69, 62], [61, 82], [42, 100], [18, 107], [-14, 99], [-48, 74], [-74, 32], [-82, -8], [-76, -62], [-46, -88]],
  [[-4, -96], [38, -90], [62, -68], [70, -42], [67, -16], [73, 4], [86, 19, 0.3], [75, 32, 0.2], [77, 46], [71, 58], [72, 78], [54, 97], [20, 93], [-12, 74], [-52, 50], [-82, 0], [-78, -60], [-46, -88]],
  [[-2, -96], [20, -90], [40, -70], [46, -36], [44, -12], [48, 10], [50, 28], [46, 44], [38, 58], [28, 68], [10, 76], [-14, 78], [-38, 74], [-60, 58], [-78, 28], [-82, -8], [-76, -62], [-46, -88]],
  [[0, -96], [46, -88], [72, -62], [80, -32], [80, -8], [79, 10], [76, 28], [70, 42], [60, 54], [48, 64], [28, 72], [0, 74], [-28, 72], [-58, 56], [-78, 28], [-80, -8], [-72, -62], [-46, -88]]];
const RIZOS = [[0, 84, 37], [-34, 60, 35], [16, 62, 34], [64, 58, 33], [118, 60, 33], [170, 62, 34], [-134, 60, 34], [-84, 58, 34],
  [-62, 38, 32], [-30, 46, 30], [2, 52, 27], [30, 48, 29], [58, 36, 32], [92, 34, 30], [126, 34, 31], [160, 32, 32], [-166, 32, 32], [-130, 34, 31], [-96, 34, 30]];
// lados rapados: zona izquierda y derecha, 8 puntos por giro
const CORTO = [[
  [[-120, -90], [-60, -80], [-66, -40], [-68, -8], [-72, 6], [-76, 14], [-120, 14], [-120, -20]],
  [[-120, -90], [-20, -80], [-26, -14], [-34, 4], [-36, 24], [-48, 12], [-62, 40], [-120, 50]],
  [[-120, -90], [30, -80], [24, -14], [6, -10], [0, 26], [-14, 12], [-30, 48], [-120, 60]],
  [[-120, -90], [44, -80], [36, -14], [30, 0], [26, 30], [16, 34], [-6, 60], [-120, 60]],
  [[-120, -90], [120, -90], [120, 0], [90, 24], [60, 50], [16, 56], [-60, 50], [-120, 20]]],
 [[[120, -90], [60, -80], [66, -40], [68, -8], [72, 6], [76, 14], [120, 14], [120, -20]],
  [[120, -90], [76, -80], [77, -40], [79, -20], [80, -4], [82, 0], [120, 0], [120, -20]],
  [[120, -90], [110, -80], [110, -40], [110, -20], [110, -4], [112, 0], [120, 0], [120, -20]]]];
const rizo = (x, y, r, i) => { const g = i * 47; return suave([0, 60, 120, 180, 240, 300].map((a, j) => { const q = r * (1 + 0.09 * Math.sin(i * 2.3 + j * 1.9)); return [x + Math.cos(rad(a + g)) * q, y + Math.sin(rad(a + g)) * q]; })); };

export const CabezaNico = ({ giro = 0, ex, bocaForma, mira: mira0 = [0, 0], cabeceo = 0, parpado = 1, W: w = W, boleto = false }) => {
  const l = useLuz(), g = Math.min(180, Math.abs(giro)), cara = suave(K(g, CARA)), dy = cabeceo + (ex.barbilla || 0), mira = ex.mira ? [mira0[0] + ex.mira[0], mira0[1] + ex.mira[1]] : mira0;
  const R = RIZOS.map(([lon, lat, r], i) => { const a = rad(lon + g), b = rad(lat), z = Math.cos(a) * Math.cos(b); return { i, z, d: rizo(83 * Math.sin(a) * Math.cos(b) - 4 * Math.sin(rad(g)), -16 - 88 * Math.sin(b) + (z > 0 ? dy * 0.5 : -dy * 0.3), r, i), x: 83 * Math.sin(a) * Math.cos(b), y: -16 - 88 * Math.sin(b), r }; }).sort((p, q) => p.z - q.z);
  const atras = R.filter((r) => r.z < 0.04), del = R.filter((r) => r.z >= 0.04), dA = atras.map((r) => r.d).join(''), dD = del.map((r) => r.d).join('');
  const qx = K(g, [-12, 26, 48, 60, 0]), qe = K(g, [1, 0.9, 0.72, -0.8, -1]);
  const q = cinta([[-27, -28], [-31, -44], [-19, -60], [3, -61], [17, -46], [13, -28], [0, -16], [-5, 4], [-9, 32]].map(([a, b]) => { return [qx + a * qe * 1.04, -74 + b * 1.04 + dy * 0.6]; }), [2.5, 8, 11.5, 13.5, 14, 13, 12, 11, 8]);
  const tam = { w: 14, h: 22 };
  const corto = CORTO.map((k) => suave(K(g, k)));
  const visible = g < 122, oI = K(g, [[-38, 1], [-1, 0.97], [52, 0.62], [70, 0], [70, 0]]), oD = K(g, [[38, 1], [62, 0.66], [82, 0], [90, 0], [90, 0]]);
  const ear = K(g, [[-90, 20, 0.85], [-60, 20, 1], [-14, 18, 1.1], [30, 18, 1.05], [90, 20, 0.85]]), ear2 = K(g, [[90, 20, 0.85], [62, 20, 0.6], [30, 20, 0.4], [-60, 20, 0.8], [-90, 20, 0.85]]);
  const bx = K(g, [[0, 1], [38, 0.84], [66, 0.46], [70, 0], [70, 0]]), nx = K(g, [0, 50, 90, 90, 90]);
  const oreja = (e, i) => { const s = i ? -1 : 1, p = suave([[-4, -18], [-16, -20], [-23, -6], [-19, 10], [-8, 19], [4, 12]].map(([a, b]) => [e[0] + a * e[2] * s, e[1] + b])); return { p, det: suave([[-17, -8], [-9, -12], [-7, 0], [-12, 8]].map(([a, b]) => [e[0] + a * e[2] * s, e[1] + b]), false) }; };
  const O1 = oreja(ear, 0), O2 = oreja(ear2, 1), orejaDentro = g > 30 && g < 150;
  const Oreja = ({ o }) => <g><Vol d={o.p} fill={C.piel} s={5} fino={F} /><Linea d={o.det} w={F * 0.8} op={0.7} /></g>;
  const cy = 13 + dy, E = ex.ojo, ce = ex.ceja;
  return <g>
    <Contorno w={w} ds={[cara, dA, dD, O1.p, O2.p, g < 110 && q]} />
    {dA && <Vol d={dA} fill={C.pelo} s={16} sombra="#6F5C94" borde={0} />}
    <Oreja o={O2} />{!orejaDentro && <Oreja o={O1} />}
    <Vol d={cara} fill={C.piel} s={20} borde={3.5} encima={<g><Arroja d={dD} dist={13} />{g < 70 && <Plano d={suave([[nx - 5 - g * 0.05, 34 + dy, 0.5], [nx + 1 + g * 0.09, 22 + dy], [nx + 6 + g * 0.11, 35 + dy], [nx + 1, 39 + dy]])} mult />}</g>}>
      {corto.map((c, i) => <Plano key={i} d={c} fill={C.corto} />)}
      {visible && <g>
        {ex.rubor > 0 && [oI, oD].map((o, i) => o[1] > 0.55 && <Plano key={i} d={circ(o[0] + (i ? 12 : -12) * o[1], 38 + dy, 14 * o[1], 7.5)} fill="#E8806E" op={0.45 * ex.rubor} />)}
        {[[-46, 32], [-36, 38], [-52, 41], [-28, 31], [28, 31], [38, 38], [47, 32], [53, 41]].map(([a, b], i) => { const o = a < 0 ? oI : oD, k = a < 0 ? a + 38 : a - 38; return o[1] > 0.15 && <Plano key={i} d={circ(o[0] + k * o[1], b + dy, 2.5 * Math.max(0.6, o[1]), 2.2)} fill={C.peca} />; })}
      </g>}
    </Vol>
    {orejaDentro && <Oreja o={O1} />}
    {visible && <g>
      <Recorte d={cara}><Boca x={bx[0]} y={66 + dy * 1.1} sx={bx[1]} forma={boleto ? BOLETO.boca : bocaForma} raya={4.4} /></Recorte>
      {boleto && <BoletoCara g={g} x={bx[0]} y={66 + dy * 1.1} k={bx[1]} />}
      {g < 70 && <Linea d={`M${nx + 6 + g * 0.11} ${33 + dy}q0 6 -8 5`} w={F} op={0.9} />}
      <Recorte d={g > 40 ? cara : 'M-300-300H300V300H-300Z'}>
      <OjoSimple x={oI[0]} y={cy} sx={oI[1]} lado={-1} {...E} abierto={Math.min(E.abierto, 1.2 * parpado) * 1} mira={mira} color={C.ojo} raya={5.6} {...tam} parpado />
      <OjoSimple x={oD[0]} y={cy} sx={oD[1]} lado={1} {...E} abierto={Math.min(E.abierto, 1.2 * parpado)} mira={mira} color={C.ojo} raya={5.6} {...tam} parpado /></Recorte>
      {ex.lagrima > 0 && <path d={suave([[oI[0] - 8, 33 + dy, 1], [oI[0] - 1, 46 + dy], [oI[0] - 8, 53 + dy], [oI[0] - 15, 46 + dy]])} fill={l.c('#BFE6F7')} stroke={l.linea} strokeWidth={F * 0.8} opacity={Math.min(1, ex.lagrima * 1.6)} />}
    </g>}
    {dD && <Contorno ds={[dD]} w={F * 0.62} />}
    <Vol d={dD} fill={C.pelo} s={17} sombra="#7C669E" borde={3.4} encima={null}>
      {del.map((r) => <g key={r.i}><Plano d={cinta(arco(r, 200, 300, 0.62), [0.5, 4.2, 4.6, 0.5])} fill={C.peloLuz} op={r.z > 0.25 ? 1 : 0} /></g>)}
    </Vol>
    {del.map((r) => <path key={r.i} d={cinta(espiral(r), [0.4, 1.9, 2.1, 1.7, 0.4])} fill={l.linea} opacity={r.z > 0.16 ? 0.85 : 0} />)}
    {g < 110 && <g><Contorno ds={[q]} w={F * 1.5} />
    <Vol d={q} fill={C.rizo} s={5} borde={3} sombra="#7C669E" /></g>}
    {visible && <g>
      <Recorte d={g > 40 ? cara : 'M-300-300H300V300H-300Z'}><Ceja x={oI[0]} y={-24 + dy} sx={oI[1]} lado={-1} largo={37} grueso={5.6} alto={ce.alto * (ce.alto > 0 ? 0.55 : 1)} ang={ce.ang} curva={ce.curva} color="#48261B" />
      <Ceja x={oD[0]} y={-24 + dy} sx={oD[1]} lado={1} largo={37} grueso={5.6} alto={ce.alto * (ce.alto > 0 ? 0.55 : 1) + (ce.asim || 0)} ang={ce.ang} curva={ce.curva} color="#48261B" /></Recorte>
      {ex.sudor > 0 && <g><path d={suave([[-70, -22, 1], [-63, -8], [-70, 0], [-77, -8]])} fill={l.c('#BFE6F7')} stroke={l.linea} strokeWidth={F} opacity={ex.sudor * (g < 60 ? 1 : 0)} /></g>}
    </g>}
  </g>;
};
const espiral = (r) => { const a0 = 20 + (r.i * 67) % 60, s = 1; return [0, 0.25, 0.5, 0.75, 1].map((t) => { const g = rad(a0 + t * 118), k = r.r * lerp(0.9, 0.5, t); return [r.x + s * Math.cos(g) * k, r.y + Math.sin(g) * k]; }); };
const arco = (r, a, b, k) => [0, 0.33, 0.66, 1].map((t) => { const g = rad(lerp(a, b, t)); return [r.x + Math.cos(g) * r.r * k * (1 - t * 0.15), r.y + Math.sin(g) * r.r * k * (1 - t * 0.15)]; });

/* ---------- Cuerpo ---------- */
const TORSO = [
  [[-32, -290], [32, -290], [74, -268], [88, -222], [88, -160], [92, -90], [99, -32], [85, -8, 0.7], [83, 20, 0.7], [0, 27], [-83, 20, 0.7], [-85, -8, 0.7], [-99, -32], [-92, -90], [-88, -160], [-88, -222], [-74, -268]],
  [[-32, -290], [34, -288], [68, -264], [82, -220], [87, -160], [92, -90], [96, -32], [80, -8, 0.7], [77, 21, 0.7], [2, 28], [-74, 18, 0.7], [-78, -10, 0.7], [-90, -34], [-84, -94], [-80, -165], [-80, -222], [-66, -268]],
  [[-34, -288], [28, -284], [46, -258], [60, -215], [64, -150], [70, -86], [75, -32], [60, -7, 0.7], [57, 21, 0.7], [2, 27], [-52, 19, 0.7], [-55, -9, 0.7], [-70, -32], [-63, -94], [-68, -165], [-66, -220], [-54, -264]],
];
TORSO.push(espejo(TORSO[1]).map((p, i, a) => a[(18 - i) % 17] || p), TORSO[0]);
const HO = { izq: [[-74, -250], [-50, -248], [-6, -244], [40, -248], [-74, -250]], der: [[74, -250], [62, -248], [10, -244], [-60, -248], [74, -250]] };
const CA = { izq: [[-43, 6], [-32, 6], [-4, 6], [22, 6], [-43, 6]], der: [[43, 6], [36, 6], [6, 6], [-34, 6], [43, 6]] };
const ANC = [37, 37, 34, 36, 25], ANP = [47, 42, 36, 37, 33];

const Zapato = ({ m, pie }) => {
  const s = pie < 0 ? -1 : 1, q = Math.abs(pie), pts = zapatoForma(pie), d = suave(pts), suela = `M-80 25H90V60H-80Z`;
  return { d, el: <g>
    <Vol d={d} fill={C.zapato} s={9} borde={3} fino={0}>
      <Plano d={suela} fill={C.goma} /><Plano d={circ(lerp(0, 58, q), 27, lerp(24, 22, q), 16)} fill={C.goma} />
    </Vol>
    <Linea d={`M${lerp(-31, -27, q)} 25Q${lerp(0, 10, q)} ${lerp(29, 27, q)} ${lerp(31, 40, q)} 25`} w={F} />
    {[0, 1, 2].map((i) => <Linea key={i} d={`M${lerp(-10, 6, q) + i * 6.5 * q} ${-17 + i * 9}l${lerp(20, 14, q)} ${-3 * q}`} w={3.4} color={C.goma} />)}
    <Linea d={`M-20 -20Q0 -15 18 -20`} w={F} op={0.7} />
  </g>, s };
};
const Pierna = ({ m, pie, giroPie = 0 }) => {
  const z = Zapato({ pie }), vuelta = banda(m, 38, 26, 1.03, 3), W2 = W;
  const tob = suave([enFin(m, 15, 1, 10), enFin(m, 15, 1, -24), enFin(m, 15, -1, -24), enFin(m, 15, -1, 10)]), [cx, cy] = m.C;
  const zap = <Giro x={cx + m.u2[0] * 30} y={cy + m.u2[1] * 30} rot={giroPie} voltea={z.s < 0}><Contorno ds={[z.d]} w={W2} />{z.el}</Giro>;
  return <g>
    <Contorno ds={[tob, m.d, vuelta]} w={W2} />
    <Vol d={tob} fill={C.camiseta} s={7} borde={0} />
    {zap}
    <Tela m={m} fill={C.pantalon} s={13} borde={3} W={W * 0.66} F={F} />
    {[[0.55, 40, -0.2], [-0.5, 52, 0.35]].map(([s, t, e], i) => <Linea key={i} d={suave([enFin(m, 34, s, t), enFin(m, 34, s + e, t - 6), enFin(m, 34, s + e * 1.8, t - 3)], false)} w={F} op={0.7} />)}
    <Linea d={suave([enIni(m, 42, 0.9, 28), enIni(m, 42, 0.5, 38), enIni(m, 42, 0.2, 62)], false)} w={F} op={0.6} /><Linea d={suave([enIni(m, 42, -0.9, 34), enIni(m, 42, -0.45, 46)], false)} w={F} op={0.6} />
    {m.pliegues.length === 0 && [[0.8, 0.35, -6], [-0.8, -0.3, 8]].map(([a, b, t], i) => <Linea key={i} d={suave([[m.B[0] + m.n2[0] * 36 * a, m.B[1] + m.n2[1] * 36 * a + t], [m.B[0] + m.n2[0] * 36 * (a + b) / 2, m.B[1] + t + 6], [m.B[0] + m.n2[0] * 36 * b, m.B[1] + t + 4]], false)} w={F} op={0.6} />)}
    <Vol d={vuelta} fill={C.vuelta} s={10} borde={2.5} fino={F} />
  </g>;
};
const Brazo = ({ m, p, voltea, objeto, sobre, l, lisa }) => {
  const punno = banda(m, 25, 17, 0.88, 4), costura = suave([enIni(m, 40, 1, 12), enIni(m, 40, 0.2, 20), enIni(m, 40, -1, 12)], false);
  const mano = <Mano tipo={p.tipo} x={m.C[0]} y={m.C[1]} rot={m.ang + (p.mano || 0)} esc={0.74} voltea={voltea} piel={C.piel} unna={C.unna} objeto={objeto} trazo={W * 0.86} fino={F} />;
  const manga = <g><Vol d={punno} fill={C.forro} s={7} borde={2} fino={F} />{[-0.5, 0, 0.5].map((s) => <Linea key={s} d={recta([enFin(m, 24, s, 13), enFin(m, 22, s, 0)], false)} w={1.6} op={0.6} />)}</g>;
  return { sil: [m.d, punno], encima: <g>{mano}{manga}</g>, el: <g>
    {mano}
    <Contorno ds={[punno]} w={F} />
    <Tela m={m} fill={C.chaqueta} s={14} borde={m.lado * l.dir[0] > 0 && !lisa ? 3.2 : 0} W={W * 0.66} F={F} />
    <Linea d={suave([enFin(m, 34, 0.75, 28), enFin(m, 34, 0.45, 40), enFin(m, 34, 0.35, 50)], false)} w={F} op={0.75} /><Linea d={suave([enFin(m, 34, -0.7, 26), enFin(m, 34, -0.3, 34)], false)} w={F} op={0.75} />
    <Linea d={suave([enIni(m, 37, 0.98, 34), enIni(m, 37, 0.3, 16), enIni(m, 37, -0.4, 14), enIni(m, 37, -0.98, 34)], false)} w={F * 0.8} op={0.55} />
    {!m.dos && <Bordes m={m} w={W * 0.66} desde={sobre || [2, 2]} />}
    {manga}
  </g> };
};

const NicoFigura = ({ x = 0, y = 0, esc = 1, giro = 0, cabeza = {}, pose: pp, expresion, mirada = [0, 0], boca, parpadeo = 1, objetoIzq, objetoDer, boletoBoca = false, solo, sin = [] }) => {
  const v = giro < 0, g = Math.min(180, Math.abs(giro)), P = armaPose(pp), I = v ? 'der' : 'izq', Dd = v ? 'izq' : 'der';
  const perf = g > 62 && g < 118, sI = ladoIzq(g), sD = 1, r = P.respira || 0, hb = (v ? -1 : 1) * (P.hombros || 0), cd = (v ? -1 : 1) * (P.caderas || 0), ve = (k) => !sin.includes(k) && (!solo || solo.includes(k)), l = useLuz();
  const mI = resuelve(ladea(lugar(HO, g, 'izq'), r, hb), sI, P[I], 116, 102, ANC), mD = resuelve(ladea(lugar(HO, g, 'der'), r, hb), sD, P[Dd], 116, 102, ANC);
  const pI = resuelve(ladea(lugar(CA, g, 'izq'), 0, 0, cd), sI, P[v ? 'piernaDer' : 'piernaIzq'], 146, 138, ANP), pD = resuelve(ladea(lugar(CA, g, 'der'), 0, 0, cd), sD, P[v ? 'piernaIzq' : 'piernaDer'], 146, 138, ANP);
  const [pieI, pieD] = pies(g, [-0.5, 0.25, 1, -0.2, -0.35], [0.5, 0.85, 1, 0.2, 0.35]);
  const T = vivo(K(g, TORSO), r, hb), torso = suave(T), espalda = g > 118;
  const bI = Brazo({ l, lisa: perf, m: mI, p: P[I], voltea: !(perf || g > 118 || P[I].tipo === 'relajada') !== !!P[I].voltea, objeto: v ? objetoDer : objetoIzq }), bD = Brazo({ l, m: mD, p: P[Dd], voltea: (g > 118 || (P[Dd].tipo === 'relajada' && !perf)) !== !!P[Dd].voltea, objeto: v ? objetoIzq : objetoDer });
  const lejosD = g > 25 && g < 118, lejosI = g > 118 && g < 152, gc = giroCuello(g); // el brazo derecho queda detrás del cuerpo
  const fr = K(g, [0, 46, 74, 100, 100]); // x del cierre
  const cuello = suave(K(g, [[[-24, -330], [24, -330], [27, -280], [0, -262], [-27, -280]], [[-18, -330], [28, -330], [32, -280], [6, -262], [-24, -280]], [[-20, -330], [24, -330], [24, -280], [4, -262], [-26, -280]], [[-24, -330], [24, -330], [27, -280], [0, -262], [-27, -280]], [[-24, -330], [24, -330], [27, -280], [0, -262], [-27, -280]]]));
  const solI = K(gc, [[[-36, -322], [-54, -300], [-64, -258], [-40, -236], [-10, -246], [-14, -284]], [[-20, -324], [-46, -304], [-50, -254], [-18, -232], [24, -240], [16, -284]], [[-34, -322], [-50, -306], [-52, -262], [-14, -244], [38, -240], [34, -290]], [[-34, -322], [-50, -306], [-52, -262], [-14, -244], [38, -240], [34, -290]], [[-36, -322], [-50, -306], [-56, -262], [-26, -250], [0, -248], [0, -318]]]);
  const solD = K(gc, [[[36, -322], [54, -300], [64, -258], [40, -236], [10, -246], [14, -284]], [[44, -318], [58, -300], [70, -262], [66, -240], [50, -240], [44, -282]], [[30, -314], [40, -300], [52, -266], [54, -246], [42, -240], [36, -286]], [[34, -314], [40, -300], [52, -266], [54, -246], [42, -240], [36, -286]], [[36, -322], [50, -306], [56, -262], [26, -250], [0, -248], [0, -318]]]);
  const cuelloAtras = suave(K(gc, [[[-40, -322], [0, -330], [40, -322], [48, -285], [0, -270], [-48, -285]], [[-30, -322], [8, -330], [44, -320], [46, -285], [4, -270], [-44, -285]], [[-36, -320], [0, -326], [32, -314], [34, -285], [0, -270], [-44, -285]], [[-30, -316], [0, -320], [32, -314], [34, -285], [0, -270], [-44, -285]], [[-30, -316], [0, -318], [30, -316], [40, -285], [0, -270], [-40, -285]]]));
  const cinto = `M-140 -8Q${0} ${2} 140 -8V60H-140Z`;
  const cab = { giro: g, ladeo: 0, cabeceo: 0, ...cabeza }; const hg = v ? -(cabeza.giro ?? giro) : (cabeza.giro ?? giro);
  const ex = leeExp(expresion), piernaCerca = <Pierna m={pI} pie={pieI} giroPie={P[v ? 'piernaDer' : 'piernaIzq'].giroPie} />, piernaLejos = <Pierna m={pD} pie={pieD} giroPie={P[v ? 'piernaIzq' : 'piernaDer'].giroPie} />;
  const correaA = K(g, [[58, -276], [52, -276], [6, -280], [-40, -276], [-58, -276]]), bolso = K(g, [[-86, 6], [-70, 14], [-18, 22], [40, 14], [86, 6]]);
  const correa = cinta([correaA, [lerp(correaA[0], bolso[0], 0.5) + K(g, [6, 14, 20, 14, -6]), -140], [bolso[0] + 8, bolso[1] - 24]], () => 6.5);
  const bolsa = suave([[-34, -24, 0.7], [30, -26, 0.7], [35, 22, 0.4], [26, 34], [-26, 36], [-36, 24, 0.4]].map(([a, b]) => [a + bolso[0], b + bolso[1]])), tapa = suave([[-36, -26, 0.7], [32, -28, 0.7], [35, 4], [20, 12], [-24, 14], [-38, 5]].map(([a, b]) => [a + bolso[0], b + bolso[1]]));
  const chapa = K(g, [[-27, -188], [8, -188], [58, -188], [0, 0], [0, 0]]);
  const Bolso = <g><Contorno ds={[bolsa, tapa]} w={W * 0.8} /><Vol d={bolsa} fill={C.bolso} s={9} borde={2} fino={F} /><Vol d={tapa} fill={C.bolsoTapa} s={6} borde={2.5} fino={F} /><path d={suave([[-30, -21], [27, -23], [30, 2], [17, 7], [-21, 9], [-32, 2]].map(([a, b]) => [a + bolso[0], b + bolso[1]]))} fill="none" stroke={l.linea} strokeWidth="1.5" strokeDasharray="5 4" opacity=".55" /><Vol d={circ(bolso[0] - 2, bolso[1] + 11, 5)} fill="#E8C66A" s={2} fino={F * 0.8} /></g>;
  const espera = P.piernasDelante; // sentado en el suelo, agachado: los muslos pasan por delante de la chaqueta
  const Cabeza = <Giro x={K(g, [0, 6, 2, -2, 0]) + (v ? -1 : 1) * (cabeza.x || 0)} y={-414 - 3.6 * r + (cabeza.baja || 0)} rot={v ? -(cab.ladeo) : cab.ladeo} cx={0} cy={100}><CabezaNico giro={Math.abs(hg)} ex={ex} bocaForma={leeBoca(boca, ex.boca)} mira={v ? [-mirada[0], mirada[1]] : mirada} cabeceo={cab.cabeceo} parpado={parpadeo} boleto={boletoBoca} /></Giro>;
  if (solo) return <Giro x={x + (P.mueve || 0) * esc} y={y - 352 * esc - (P.sube || 0) * esc} esc={esc} voltea={v} rot={P.inclina || 0} cx={0} cy={P.inclina ? (352 + (P.sube || 0)) * esc : 0}><Giro rot={v ? -P.torso : P.torso}>{ve(Dd) && bD.el}{ve(I) && bI.el}{solo.includes('cabeza') && Cabeza}</Giro></Giro>;
  return <Giro x={x + (P.mueve || 0) * esc} y={y - 352 * esc - (P.sube || 0) * esc} esc={esc} voltea={v} rot={P.inclina || 0} cx={0} cy={P.inclina ? (352 + (P.sube || 0)) * esc : 0}>
    {espalda && g < 172 ? <g>{piernaCerca}{piernaLejos}</g> : <g>{piernaLejos}{!espera && piernaCerca}</g>}
    <Giro rot={v ? -P.torso : P.torso}>
      {lejosD && ve(Dd) && <g><Contorno ds={bD.sil} w={W} />{bD.el}</g>}{lejosI && ve(I) && <g><Contorno ds={bI.sil} w={W} />{bI.el}</g>}
      {!lejosD && ve(Dd) && <Contorno ds={bD.sil} w={W} />}{!lejosI && ve(I) && <Contorno ds={bI.sil} w={W} />}
      <Contorno ds={[torso]} w={W} />
      <Contorno ds={[cuelloAtras]} w={W * 0.8} /><Vol d={cuelloAtras} fill={C.forro} s={0} borde={0} /><Contorno ds={[cuello]} w={F} /><Vol d={cuello} fill={C.piel} s={30} borde={0} />
      <Vol d={torso} fill={C.chaqueta} s={24} borde={3.5} encima={<g>
        {ve(I) && !lejosI && <Arroja d={mI.d} dist={13} />}{!lejosD && ve(Dd) && <Arroja d={mD.d} dist={13} />}<Arroja d={suave(solI)} dist={9} /><Arroja d={suave(solD)} dist={9} />
      </g>}>
        {!espalda && <g>
          <Plano d={recta([[fr - 22 - g * 0.1, -300], [fr + 22 - g * 0.1, -300], [fr + 4, -196], [fr, -168], [fr - 6 - g * 0.05, -196]])} fill={C.camiseta} />
          {[-250, -232, -214].map((yy) => <Plano key={yy} d={`M${fr - 40} ${yy}Q${fr} ${yy + 7} ${fr + 40} ${yy}V${yy + 7}Q${fr} ${yy + 14} ${fr - 40} ${yy + 7}Z`} fill={C.raya} op={fr < 90 ? 0 : 0} />)}
        </g>}
        <Plano d={cinto} fill={C.forro} />
        <Plano d={correa} fill={C.bolso} />
      </Vol>
      <Linea d={`M-140 -8Q0 2 140 -8`} w={F} op={0} />
      <Recorte d={torso}>
        <Linea d={`M-140 -8Q0 2 140 -8`} w={F * 1.2} />
        {Array.from({ length: 15 }, (_, i) => -98 + i * 14).map((a) => <Linea key={a} d={`M${a} 2l${-a * 0.03} 15`} w={1.7} op={0.6} />)}
        {!espalda && <g>
          <Linea d={suave([[fr - 20 - g * 0.1, -262], [fr - 6 - g * 0.05, -196], [fr, -166], [fr + 2, -90], [fr + 2, 26]], false)} w={F * 1.3} />
          <Linea d={suave([[fr + 20 - g * 0.1, -262], [fr + 5, -196], [fr, -166]], false)} w={F * 1.3} />
          <Linea d={`M${fr - 8} -160L${fr - 6} -14`} w={1.6} op={0.55} />
          {[[-52, -72, 1], [52, -72, -1]].map(([a, b, s]) => { const c = K(g, [a, a < 0 ? -18 : 76, a < 0 ? 26 : 120]); return <g key={a}><Linea d={`M${c - 14 * s} ${b - 22}Q${c} ${b} ${c + 8 * s} ${b + 26}`} w={F * 1.2} /><Linea d={`M${c - 7 * s} ${b - 24}Q${c + 6 * s} ${b - 2} ${c + 14 * s} ${b + 22}`} w={1.6} op={0.6} /></g>; })}
        </g>}
        {espalda && <Linea d="M-90 -205Q0 -188 90 -205" w={F} />}
        {/* arrugas de la tela que cae sobre la pretina */}
        {[[-70, -14, -58, -44], [-30, -8, -26, -34], [34, -8, 30, -40], [72, -14, 62, -48]].map(([a, b, c, d], i) => <path key={i} d={cinta([[a, b], [(a + c) / 2 + 3, (b + d) / 2], [c, d]], [3, 2, 0.3])} fill={l.linea} opacity=".5" />)}
        <Linea d={suave([[correaA[0] - 7, correaA[1]], [lerp(correaA[0], bolso[0], 0.5) + K(g, [6, 14, 20, 14, -6]) - 7, -143], [bolso[0] + 1, bolso[1] - 24]], false)} w={F} /><Linea d={suave([[correaA[0] + 7, correaA[1]], [lerp(correaA[0], bolso[0], 0.5) + K(g, [6, 14, 20, 14, -6]) + 7, -137], [bolso[0] + 15, bolso[1] - 24]], false)} w={F} />
      </Recorte>
      {!espalda && g < 66 && <g><Contorno ds={[circ(chapa[0], chapa[1], 16)]} w={F * 1.2} /><Vol d={circ(chapa[0], chapa[1], 16)} fill={C.chapa} s={5} borde={2.5} /><g transform={`translate(${chapa[0]} ${chapa[1]}) scale(${v ? -1 : 1} 1)`}><path d="M-5 -4C-5 -11 6 -11 6 -4C6 1 0 0 0 5" fill="none" stroke="#fff" strokeWidth="3.4" strokeLinecap="round" /><circle cx="0" cy="10" r="2.1" fill="#fff" /></g></g>}
      {espera && !espalda && <Giro rot={v ? P.torso : -P.torso}>{piernaCerca}</Giro>}
      {(g < 150) && Bolso}
      {lejosI ? null : ve(I) && espalda && bI.el}{!lejosD && ve(Dd) && bD.el}{!espalda && ve(I) && bI.el}
      <g transform={r || hb ? `translate(0 ${-3 * r}) rotate(${-hb * 0.18} 0 -270)` : undefined}><Vol d={suave(solD)} fill={C.chaqueta2} s={8} borde={2.5} fino={F * 1.4} /><Vol d={suave(solI)} fill={C.chaqueta2} s={8} borde={2.5} fino={F * 1.4} />
      {[solI, solD].map((q, i) => { const n = q.length, c = q.reduce((a, b) => [a[0] + b[0] / n, a[1] + b[1] / n], [0, 0]); return <path key={i} d={suave(q.map(([a, b]) => [c[0] + (a - c[0]) * 0.76, c[1] + (b - c[1]) * 0.84]))} fill="none" stroke={l.linea} strokeWidth="1.4" strokeDasharray="5 4" opacity=".45" />; })}</g>
      {Cabeza}
      {P[Dd].delante && ve(Dd) && bD.encima}{P[I].delante && ve(I) && bI.encima}
    </Giro>
  </Giro>;
};

// pintura 0..1 = hasta dónde ya es un cuadro (rodillas 0.22, cintura 0.38, pecho 0.56, cuello 0.66). pinturaAncho = ancho del efecto si estira los brazos
// cuartea 0..1 abre grietas en esa pintura y cascara 0..1 la hace caer (ver Cascara). vivo = props que cambian debajo (p. ej. otra pose u otra expresión)
export const Nico = ({ pintura = 0, pinturaAncho = 460, cuartea = 0, cascara = 0, cascaraDesde, restos = true, vivo, ...p }) => (cuartea > 0 || cascara > 0 ? <Cascara cuartea={cuartea} cae={cascara} desde={cascaraDesde} restos={restos} nivel={pintura || 1} x={p.x} y={p.y} alto={962 * (p.esc || 1)} ancho={pinturaAncho * (p.esc || 1)} vivo={vivo && <NicoFigura {...p} {...vivo} />}><NicoFigura {...p} /></Cascara> : pintura > 0 ? <Pintado nivel={pintura} x={p.x} y={p.y} alto={962 * (p.esc || 1)} ancho={pinturaAncho * (p.esc || 1)}><NicoFigura {...p} /></Pintado> : <NicoFigura {...p} />);

// medidas del esqueleto para poses.js (cinemática inversa)
export const MEDIDAS_NICO = { id: 'nico', cadera: 352, HO, CA, brazo: [116, 102], pierna: [146, 138], tobillo: 30, suela: 38, piso: 4.5, altura: 962, nalga: 42 };

export const POSES_NICO = {
  saludo: { giro: 0, pose: { torso: -2, der: { hombro: 42, codo: 108, tipo: 'abierta' }, izq: { hombro: 12, codo: -14 } }, cabeza: { giro: 12, ladeo: 5 }, expresion: 'feliz' },
  senala: { giro: 32, pose: { torso: 3, der: { hombro: 82, codo: 4, tipo: 'senalar' }, izq: { hombro: 42, codo: -82, tipo: 'cadera' } }, cabeza: { giro: 40 }, expresion: 'curioso' },
  piensa: { giro: 0, pose: { der: { hombro: 12, codo: -156, tipo: 'punno', delante: true, mano: 6 }, izq: { hombro: 20, codo: -92, tipo: 'cadera', mano: 6, voltea: true } }, cabeza: { giro: -20, ladeo: 5 }, expresion: 'pensativo', mirada: [-0.5, -0.8] },
  corre: { giro: 90, pose: { torso: 12, sube: 16, izq: { hombro: -48, codo: 92, tipo: 'punno' }, der: { hombro: 44, codo: 84, tipo: 'punno' }, piernaIzq: { cadera: 58, rodilla: -66, giroPie: -8 }, piernaDer: { cadera: -34, rodilla: -44, giroPie: 62 } }, cabeza: { giro: 84 }, expresion: 'asustado' },
  linterna: { giro: 40, pose: { torso: 5, der: { hombro: 40, codo: -14, tipo: 'agarrar' }, izq: { hombro: 26, codo: -36, tipo: 'abierta' }, piernaIzq: { cadera: 12, rodilla: -14 }, piernaDer: { cadera: 14, rodilla: -8 } }, cabeza: { giro: 48, cabeceo: 3 }, expresion: 'asustado', objetoDer: <Linterna largo={150} /> },
  jarras: { giro: 0, pose: { izq: { hombro: 28, codo: -54, tipo: 'cadera' }, der: { hombro: 28, codo: -54, tipo: 'cadera' }, piernaIzq: { cadera: 8, rodilla: -3 }, piernaDer: { cadera: 8, rodilla: -3 } }, cabeza: { giro: -10, ladeo: -4 }, expresion: 'enojado' },
};
