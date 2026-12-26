// v42 · = index41 + transición con cámara borrosa (0,3–0,5 s) en cada corte, personajes que caminan, gesticulan solos, miran a quien habla
// y reaccionan, fondos con más objetos, texturas, luces y detalles que se mueven, polvo y bokeh delante de la cámara, cámara en mano sutil.
// v41 · = index40 + et:K=texto#color (etiqueta de neón flotando sobre la cabeza, patrón de los virales 'What If' de canales nuevos, dic 2026).
// v40 · = index39: ganar la lotería y que tu crush no lo sepa.
// v38 · = v37 + fx:deseo (destello dorado + "DESEO CONCEDIDO") + obj:pastel (pastelito con vela). Formato largo 10–12 min.
// v37 · = v36 + fx:rebobinar (VHS hacia atrás) + obj:reloj10/reloj1/reloj0 (reloj del abuelo)
// v43 / sr01 (Sin resolver) = index42 + Nico (N), guardia (T) y maniquí Manolo (D)
// v36 · MOTOR DE CINE: luz principal + contraluz + sombra por lugar (LOOK), personajes v3 (chars36), gramática de planos automática
// (gp/pm/pp/ojos/low/ots/sil/pd sin repetir), cortes limpios + latigazo solo en golpes + flash + fundido a negro entre escenas.
// Base: v33 · ¿Qué pasaría si ganaras $1 cada vez que tu crush te miente? — motor de v32 MÁS DINÁMICO: cortes cada ~2,3 s, entrada con
// latigazo + zoom + desenfoque en cada corte, temblor (sh), palabra que golpea (kw:), monedas (fx:moneda/monedas), impacto, confeti, fiesta.
// Intérprete de planos: 'lugar;tok;…' (ver v28/guion.py). Cada plano: fondo con capas animadas, personajes con respiración,
// corazón con porcentaje que cuenta, paneo/zoom con ease-out, FG desenfocado y blur de entrada en ~20 %.
import React from 'react';
import { registerRoot, Composition, useCurrentFrame, AbsoluteFill } from 'remotion';
import D from './datavt01.json';
import CH from './chars36.json';
import { Grain, Grade, Vignette, BlurG } from './kit2d.jsx';
import { W, H, FONT, cl, eo, pop, Glow } from './piezas27.jsx';

const OUT = '#1A1424';
const rnd = (k) => { const x = Math.sin(k * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const hash = (s) => { let h = 7; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) % 100003; return h; };
const Raw = ({ html }) => <g dangerouslySetInnerHTML={{ __html: html }} />;
const Grad = ({ id, a, b, x2 = 0, y2 = 1 }) => <defs><linearGradient id={id} x1="0" y1="0" x2={x2} y2={y2}><stop offset="0" stopColor={a} /><stop offset="1" stopColor={b} /></linearGradient></defs>;
const Fondo = ({ a, b, id }) => <><Grad id={id} a={a} b={b} /><rect width={W} height={H} fill={`url(#${id})`} /></>;
const Bok = ({ a, b, t, light = '#FFF1F6', n = 22, id = 'bk8' }) => <><defs><radialGradient id={id} cx="50%" cy="45%" r="75%"><stop offset="0" stopColor={a} /><stop offset="1" stopColor={b} /></radialGradient></defs>
  <rect width={W} height={H} fill={`url(#${id})`} /><BlurG s={14}>{Array.from({ length: n }).map((_, k) => <circle key={k} cx={(k * 389 + Math.sin(t * 0.5 + k) * 50) % W} cy={(k * 211 + Math.cos(t * 0.4 + k) * 30) % H} r={36 + (k % 5) * 22} fill={k % 3 ? light : a} opacity={0.1 + (k % 4) * 0.07} />)}</BlurG></>;
const Pildora = ({ x, y, txt, c = '#FACA4F', borde = '#FACA4F', size = 34, t = 9, at = 0 }) => { const s = pop(t, at); if (s <= 0) return null; const w = txt.length * size * 0.66 + 60;
  return <g transform={`translate(${x} ${y}) scale(${s})`}><rect x={-w / 2} y={-size} width={w} height={size * 1.75} rx={size * 0.87} fill="#120E1F" opacity="0.92" stroke={borde} strokeWidth="4" />
    <text x="0" y={size * 0.3} textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize={size} fill={c} letterSpacing="2">{txt}</text></g>; };
const Sparkle = ({ x, y, r, t, k = 0 }) => { const s = 0.5 + 0.5 * Math.sin(t * 5 + k * 1.7); return <path transform={`translate(${x} ${y}) scale(${s}) rotate(${t * 40 + k * 20})`} d={`M0 ${-r} Q0 0 ${r} 0 Q0 0 0 ${r} Q0 0 ${-r} 0 Q0 0 0 ${-r}Z`} fill="#FFF6C8" />; };
const Ventana = ({ x, y, w, h, t, noche = false }) => <g>
  <Grad id={`vt${x}${noche ? 'n' : 'd'}`} a={noche ? '#1A2450' : '#9ED8FF'} b={noche ? '#3A3A78' : '#FFE2B8'} />
  <rect x={x} y={y} width={w} height={h} rx="10" fill={`url(#vt${x}${noche ? 'n' : 'd'})`} stroke="#5A4A5A" strokeWidth="14" />
  {noche ? <><circle cx={x + w * 0.7} cy={y + h * 0.3} r={h * 0.12} fill="#FFF6D8" /><Glow x={x + w * 0.7} y={y + h * 0.3} r={h * 0.4} c="#FFF6D8" o={0.4} />
    {Array.from({ length: 9 }).map((_, k) => <circle key={k} cx={x + rnd(k) * w} cy={y + rnd(k + 9) * h * 0.8} r="3" fill="#fff" opacity={0.4 + 0.6 * Math.abs(Math.sin(t * 2 + k))} />)}</>
    : <>{[0, 1].map((k) => <ellipse key={k} cx={x + ((t * 18 + k * w * 0.55) % (w + 160)) - 80} cy={y + h * (0.3 + k * 0.25)} rx="70" ry="22" fill="#fff" opacity="0.85" />)}</>}
  <rect x={x + w / 2 - 6} y={y} width="12" height={h} fill="#5A4A5A" /><rect x={x} y={y + h / 2 - 6} width={w} height="12" fill="#5A4A5A" /></g>;
const Rayos = ({ x, y, t, c = '#FFF3C8', o = 0.18 }) => <g opacity={o + 0.04 * Math.sin(t * 2)}>{[0, 1, 2, 3].map((k) => <path key={k} d={`M${x + k * 60} ${y} L${x + 300 + k * 140} ${y + 900} L${x + 380 + k * 140} ${y + 900} L${x + 40 + k * 60} ${y}Z`} fill={c} />)}</g>;
const Polvo = ({ t, n = 14, c = '#FFF6D8' }) => <g>{Array.from({ length: n }).map((_, k) => <circle key={k} cx={(rnd(k) * W + t * 14 * (k % 3 + 1)) % W} cy={(rnd(k + 3) * H - t * 10 * (k % 2 + 1) + H) % H} r={2 + (k % 3)} fill={c} opacity={0.35 + 0.3 * Math.sin(t * 3 + k)} />)}</g>;

// ---------- lugares: { bg, fg } ----------
const SETS = {
  cuarto: (t) => ({ bg: <><Fondo a="#C9B8F0" b="#E8DCFF" id="cu1" /><rect y="820" width={W} height="260" fill="#8A6A9A" /><Ventana x={1180} y={140} w={520} h={420} t={t} />
    <Rayos x={1200} y={150} t={t} /><rect x="160" y="190" width="200" height="260" rx="8" fill="#FFB86B" stroke={OUT} strokeWidth="6" /><text x="260" y="340" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="90" fill={OUT}>?</text>
    <rect x="80" y="700" width="820" height="160" rx="30" fill="#4E7BD8" stroke={OUT} strokeWidth="6" /><rect x="80" y="640" width="200" height="90" rx="30" fill="#fff" stroke={OUT} strokeWidth="6" />
    <path d="M300 690 Q600 650 900 700 L900 780 Q600 740 300 780Z" fill="#6E98F0" /><rect x="1500" y="700" width="160" height="160" fill="#B07A50" stroke={OUT} strokeWidth="6" /><circle cx="1580" cy="660" r="40" fill="#FFD23F" /><Glow x={1580} y={640} r={160} o={0.35} /><Polvo t={t} /></>,
    fg: <BlurG s={10}><path d="M-40 1080 Q40 820 130 760 Q160 900 120 1080Z" fill="#3E8A50" /><path d="M60 1080 Q140 860 260 820 Q220 960 200 1080Z" fill="#2E7040" /></BlurG> }),
  noche: (t) => ({ bg: <><Fondo a="#232048" b="#3A3470" id="no1" /><rect y="820" width={W} height="260" fill="#1E1A3A" /><Ventana x={1180} y={140} w={520} h={420} t={t} noche />
    <rect x="80" y="700" width="820" height="160" rx="30" fill="#2E3E80" stroke={OUT} strokeWidth="6" /><rect x="80" y="640" width="200" height="90" rx="30" fill="#C8C8E8" stroke={OUT} strokeWidth="6" />
    <rect x="1500" y="700" width="160" height="160" fill="#4A3A50" stroke={OUT} strokeWidth="6" /><Glow x={1580} y={680} r={120} c="#7AA8FF" o={0.25 + 0.08 * Math.sin(t * 3)} /><Polvo t={t} n={8} c="#9AB0FF" /></>,
    fg: <BlurG s={10}><rect x="1700" y="760" width="260" height="400" rx="20" fill="#14122A" /></BlurG> }),
  cocina: (t) => ({ bg: <><Fondo a="#FFE2A8" b="#FFC97A" id="co1" /><rect y="760" width={W} height="320" fill="#E8D2B8" />{Array.from({ length: 16 }).map((_, k) => <rect key={k} x={k * 124} y="760" width="120" height="320" fill="none" stroke="#D2B898" strokeWidth="4" />)}
    {[0, 1, 2, 3].map((k) => <rect key={k} x={120 + k * 230} y="150" width="210" height="200" rx="10" fill="#7CC0A0" stroke={OUT} strokeWidth="6" />)}
    <rect x="100" y="560" width="980" height="200" fill="#6AA88A" stroke={OUT} strokeWidth="6" /><rect x="90" y="540" width="1000" height="34" fill="#F4EEE4" stroke={OUT} strokeWidth="5" />
    <rect x="700" y="500" width="160" height="40" rx="8" fill="#3A3A48" />{[0, 1, 2].map((k) => { const u = (t * 0.7 + k / 3) % 1; return <path key={k} d={`M${740 + k * 40} ${490 - u * 160} q16 -24 0 -48 q-16 -24 0 -48`} stroke="#fff" strokeWidth="8" fill="none" opacity={(1 - u) * 0.7} />; })}
    <rect x="1480" y="200" width="300" height="560" rx="20" fill="#F2F4F8" stroke={OUT} strokeWidth="6" /><rect x="1480" y="420" width="300" height="8" fill={OUT} /><rect x="1500" y="260" width="16" height="120" rx="8" fill="#B8BCC8" />
    <Ventana x={1130} y={160} w={300} h={260} t={t} /><Rayos x={1140} y={170} t={t} o={0.12} /></>,
    fg: <BlurG s={10}><ellipse cx="1760" cy="1040" rx="260" ry="90" fill="#E86A5C" /><circle cx="1680" cy="960" r="70" fill="#F2B134" /><circle cx="1820" cy="950" r="64" fill="#7CC07A" /></BlurG> }),
  calle: (t) => ({ bg: <><Fondo a="#8FD0FF" b="#FFE8C8" id="ca1" />{[0, 1, 2].map((k) => <ellipse key={k} cx={((t * 22 + k * 700) % 2300) - 200} cy={120 + k * 60} rx="120" ry="36" fill="#fff" opacity="0.9" />)}
    {[[0, 380, '#F08A72'], [400, 300, '#7CC0D0'], [720, 420, '#F2C46A'], [1160, 340, '#B79CFF'], [1520, 400, '#8AC07A']].map(([x, h, c], k) => <g key={k}><rect x={x} y={760 - h} width="380" height={h} fill={c} stroke={OUT} strokeWidth="6" />
      {Array.from({ length: 6 }).map((_, j) => <rect key={j} x={x + 40 + (j % 3) * 110} y={790 - h + Math.floor(j / 3) * 110} width="70" height="70" fill="#FFF3D8" stroke={OUT} strokeWidth="4" />)}</g>)}
    <rect y="760" width={W} height="320" fill="#C8C2D0" /><rect y="760" width={W} height="20" fill="#9A94A4" /><rect x={((t * 260) % 2600) - 400} y="660" width="300" height="110" rx="30" fill="#E8344A" stroke={OUT} strokeWidth="6" opacity="0.9" />
    <g transform="translate(1520 520)"><rect width="300" height="240" fill="#4E8A6A" stroke={OUT} strokeWidth="6" /><rect y="-40" width="300" height="50" fill="#E8344A" stroke={OUT} strokeWidth="6" /><text x="150" y="-6" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="30" fill="#fff">PERIÓDICOS</text></g></>,
    fg: <BlurG s={9}><rect x="40" y="0" width="40" height="1080" fill="#3A3A48" /><circle cx="60" cy="40" r="120" fill="#3E8A50" /></BlurG> }),
  entrada: (t) => ({ bg: <><Fondo a="#9ED8FF" b="#FFF0D8" id="en1" /><rect x="260" y="200" width="1400" height="600" fill="#C8584A" stroke={OUT} strokeWidth="6" />{Array.from({ length: 12 }).map((_, k) => <rect key={k} x="260" y={230 + k * 48} width="1400" height="4" fill="#A84438" />)}
    <rect x="760" y="120" width="400" height="110" rx="14" fill="#FFF3D8" stroke={OUT} strokeWidth="6" /><text x="960" y="196" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="56" fill={OUT}>COLEGIO</text>
    {[0, 1, 2, 3, 4].map((k) => <rect key={k} x={320 + k * 270} y="300" width="160" height="180" fill="#9ED8FF" stroke={OUT} strokeWidth="6" />)}<rect x="850" y="560" width="220" height="240" fill="#5A3A30" stroke={OUT} strokeWidth="6" />
    {[0, 1, 2, 3].map((k) => <rect key={k} x={700 - k * 40} y={800 + k * 30} width={520 + k * 80} height="30" fill="#D8D2DE" stroke={OUT} strokeWidth="4" />)}<rect y="920" width={W} height="160" fill="#B8B2C0" />
    <BlurG s={5}>{Array.from({ length: 6 }).map((_, k) => { const x = ((t * (60 + k * 20) + k * 400) % 2200) - 140; return <g key={k} opacity="0.55"><circle cx={x} cy={760} r="40" fill="#fff" /><rect x={x - 40} y={800} width="80" height="160" rx="30" fill={['#E86A5C', '#4C9AD6', '#7CC07A', '#B07AD6'][k % 4]} /></g>; })}</BlurG></>,
    fg: <BlurG s={10}><circle cx="1840" cy="200" r="260" fill="#3E8A50" /><rect x="1800" y="300" width="50" height="800" fill="#6A4A30" /></BlurG> }),
  salon: (t) => ({ bg: <><Fondo a="#FFF0D6" b="#F6DDB8" id="sa1" /><rect x="200" y="130" width="980" height="440" rx="16" fill="#2E5E4A" stroke="#8A5A3A" strokeWidth="22" />
    <text x="300" y="250" fontFamily={FONT} fontWeight="700" fontSize="44" fill="#E8F4EA" opacity="0.85">x² + y² = r²</text><path d="M760 420 q60 -80 120 0 t120 0" stroke="#E8F4EA" strokeWidth="5" fill="none" opacity="0.8" /><circle cx="420" cy="420" r="60" stroke="#E8F4EA" strokeWidth="5" fill="none" opacity="0.7" />
    <Ventana x={1330} y={120} w={460} h={420} t={t} /><Rayos x={1340} y={130} t={t} o={0.14} /><rect y="800" width={W} height="280" fill="#C89A6A" />
    {[0, 1, 2].map((k) => <g key={k}><rect x={180 + k * 560} y="760" width="420" height="40" rx="8" fill="#E8B87A" stroke={OUT} strokeWidth="5" /><rect x={200 + k * 560} y="800" width="20" height="160" fill="#6A4A30" /><rect x={560 + k * 560} y="800" width="20" height="160" fill="#6A4A30" /></g>)}<Polvo t={t} n={10} /></>,
    fg: <BlurG s={12}><rect x="-60" y="900" width="900" height="80" rx="10" fill="#B8865A" /><rect x="-60" y="980" width="900" height="200" fill="#8A6040" /></BlurG> }),
  pasillo: (t) => ({ bg: <><Fondo a="#E8ECF4" b="#C8D0E0" id="pa1" />{Array.from({ length: 14 }).map((_, k) => <g key={k}><rect x={k * 140} y="240" width="130" height="560" fill="#4C7CC8" stroke={OUT} strokeWidth="5" /><rect x={k * 140 + 20} y="280" width="90" height="8" fill="#2E5AA0" /><rect x={k * 140 + 20} y="300" width="90" height="8" fill="#2E5AA0" /><circle cx={k * 140 + 100} cy="520" r="8" fill="#B8C8E8" /></g>)}
    <rect y="800" width={W} height="280" fill="#B8A890" /><path d={`M0 1080 L960 800 L1920 1080`} stroke="#A89878" strokeWidth="4" fill="none" /><rect x="820" y="120" width="280" height="90" rx="10" fill="#FFD23F" stroke={OUT} strokeWidth="5" /><text x="960" y="180" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="40" fill={OUT}>SILENCIO</text>
    <Glow x={480} y={150} r={260} o={0.3} /><Glow x={1440} y={150} r={260} o={0.3} /></>,
    fg: <BlurG s={10}><rect x="1720" y="200" width="260" height="900" fill="#3A5A98" /></BlurG> }),
  // v44 · sr02 · aeropuerto: sala de embarque (ventanal con pista y avión que pasa, pantalla de salidas, letrero PUERTA 12, sillas)
  aero: (t) => ({ bg: <><Fondo a="#EAF1FA" b="#C9D6E6" id="ae1" />
    <rect y="0" width={W} height="110" fill="#DDE6F2" /><rect y="110" width={W} height="16" fill="#9FB0C6" stroke={OUT} strokeWidth="4" />
    <rect x="300" y="160" width="1320" height="470" fill="#7FB8E8" stroke={OUT} strokeWidth="8" />
    <Grad id="aesky" a="#9FD0F6" b="#E8F4FF" /><rect x="304" y="164" width="1312" height="462" fill="url(#aesky)" />
    <rect x="304" y="520" width="1312" height="106" fill="#8E96A4" /><path d="M304 572 H1616" stroke="#F4F4F4" strokeWidth="6" strokeDasharray="60 50" />
    <g transform={`translate(${-500 + ((t * 120) % 2400)} ${470 - Math.max(0, ((t * 120) % 2400) - 900) * 0.1}) scale(0.55)`}>
      <path d="M0 0 L320 -6 Q370 0 320 14 L0 18 Q-20 9 0 0Z" fill="#FFFFFF" stroke={OUT} strokeWidth="4" />
      <path d="M140 4 L80 70 L120 70 L210 6Z" fill="#E8EEF6" stroke={OUT} strokeWidth="4" /><path d="M20 2 L-10 -50 L20 -50 L60 2Z" fill="#E8344A" stroke={OUT} strokeWidth="4" />
      {[0, 1, 2, 3, 4, 5].map((k) => <circle key={k} cx={190 + k * 22} cy="4" r="4" fill="#5A6E8C" />)}</g>
    {[560, 960, 1360].map((x, k) => <rect key={`m${k}`} x={x - 6} y="160" width="12" height="470" fill="#9FB0C6" stroke={OUT} strokeWidth="3" />)}
    <path d="M330 170 L520 170 L380 620 L330 620Z" fill="#FFFFFF" opacity="0.22" />
    <rect x="40" y="170" width="230" height="300" rx="10" fill="#1E2230" stroke={OUT} strokeWidth="6" />
    <text x="155" y="210" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="26" fill="#FFD23F">SALIDAS</text>
    {[['BOGOTÁ', '#7CFF9A'], ['MADRID', '#7CFF9A'], ['TU VUELO', '#FF5A5A'], ['LIMA', '#7CFF9A'], ['MÉXICO', '#FFD23F']].map(([c, col], k) => <g key={k}>
      <text x="56" y={252 + k * 44} fontFamily={FONT} fontWeight="800" fontSize="20" fill="#E8ECF6">{c}</text>
      <rect x="196" y={238 + k * 44} width="60" height="18" rx="3" fill={col} opacity={k === 2 ? 0.6 + 0.4 * Math.sin(t * 6) : 0.85} /></g>)}
    <rect x="1660" y="170" width="220" height="110" rx="12" fill="#2E5AAC" stroke={OUT} strokeWidth="6" />
    <text x="1770" y="218" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="30" fill="#FFFFFF">PUERTA</text>
    <text x="1770" y="265" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="44" fill="#FFD23F">12</text>
    <rect x="1660" y="300" width="220" height="330" fill="#DDE6F2" stroke={OUT} strokeWidth="5" /><rect x="1690" y="330" width="160" height="300" fill="#B8C8DC" stroke={OUT} strokeWidth="4" />
    <rect y="630" width={W} height="20" fill="#9FB0C6" stroke={OUT} strokeWidth="4" />
    {[[120, 6], [1060, 6]].map(([x0, n], g) => <g key={`s${g}`}>{Array.from({ length: n }).map((_, k) => <g key={k} transform={`translate(${x0 + k * 120} 0)`}>
      <rect x="0" y="690" width="104" height="60" rx="14" fill="#3A6FD0" stroke={OUT} strokeWidth="4" /><rect x="0" y="742" width="104" height="22" rx="8" fill="#2E5AAC" stroke={OUT} strokeWidth="4" />
      <rect x="44" y="764" width="14" height="36" fill="#6A7488" stroke={OUT} strokeWidth="3" /></g>)}</g>)}
    <rect y="800" width={W} height="280" fill="#D9D2C6" />
    {Array.from({ length: 13 }).map((_, k) => <path key={`f${k}`} d={`M${k * 160 - 40} 1080 L${960 + (k * 160 - 1000) * 0.35} 800`} stroke="#C4BBAC" strokeWidth="3" />)}
    {[860, 940, 1040].map((y, k) => <path key={`h${k}`} d={`M0 ${y} H${W}`} stroke="#C4BBAC" strokeWidth="3" />)}
    <Glow x={960} y={300} r={520} c="#FFFFFF" o={0.25} /></>,
    fg: <BlurG s={10}><g><rect x="1760" y="760" width="190" height="260" rx="22" fill="#E8344A" /><rect x="1800" y="700" width="110" height="70" rx="12" fill="none" stroke="#3A3A48" strokeWidth="16" /></g></BlurG> }),
  mall: (t) => ({ bg: <><Fondo a="#F4F0FF" b="#D8D4EC" id="ml1" />
    <rect y="0" width={W} height="150" fill="#E6E2F4" /><rect y="150" width={W} height="22" fill="#B8B4CC" stroke={OUT} strokeWidth="4" />
    {Array.from({ length: 12 }).map((_, k) => <rect key={`b${k}`} x={k * 170 + 20} y="172" width="10" height="70" fill="#9A96B0" />)}
    <rect y="236" width={W} height="14" fill="#C9C6D8" stroke={OUT} strokeWidth="4" />
    {[[40, '#E8344A', 'MODA'], [520, '#2FB86A', 'DEPORTES'], [1000, '#3A7BE0', 'JUGUETES'], [1480, '#E8A020', 'MUEBLES']].map(([x, c, tx], k) => <g key={k}>
      <rect x={x} y="300" width="420" height="500" fill="#F8F6FF" stroke={OUT} strokeWidth="6" />
      <rect x={x + 20} y="400" width="380" height="400" fill="#BFE4F4" opacity="0.85" stroke={OUT} strokeWidth="4" />
      <path d={`M${x + 20} 400 L${x + 140} 400 L${x + 60} 800 L${x + 20} 800Z`} fill="#FFFFFF" opacity="0.35" />
      <rect x={x} y="300" width="420" height="80" fill={c} stroke={OUT} strokeWidth="6" />
      {Array.from({ length: 7 }).map((_, j) => <path key={j} d={`M${x + j * 60} 380 q30 34 60 0`} fill={j % 2 ? c : '#FFFFFF'} stroke={OUT} strokeWidth="3" />)}
      <text x={x + 210} y="356" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="46" fill="#FFFFFF" stroke={OUT} strokeWidth="2">{tx}</text>
      <rect x={x + 60} y="600" width="70" height="200" rx="30" fill="#E8E4F0" stroke={OUT} strokeWidth="3" opacity="0.8" /><circle cx={x + 95} cy="580" r="26" fill="#E8E4F0" stroke={OUT} strokeWidth="3" opacity="0.8" />
      <rect x={x + 220} y="660" width="140" height="140" fill={c} opacity="0.55" stroke={OUT} strokeWidth="3" /></g>)}
    <rect y="800" width={W} height="280" fill="#E8E2D8" />
    {Array.from({ length: 13 }).map((_, k) => <path key={`f${k}`} d={`M${k * 160 - 40} 1080 L${960 + (k * 160 - 1000) * 0.35} 800`} stroke="#CFC6B6" strokeWidth="3" />)}
    {[860, 940, 1040].map((y, k) => <path key={`h${k}`} d={`M0 ${y} H${W}`} stroke="#CFC6B6" strokeWidth="3" />)}
    <Glow x={480} y={90} r={300} o={0.35} /><Glow x={1440} y={90} r={300} o={0.35} /></>,
    fg: <BlurG s={10}><g><rect x="-40" y="700" width="200" height="400" rx="20" fill="#2FB86A" /><circle cx="60" cy="680" r="120" fill="#3FCC7A" /></g></BlurG> }),
  comedor: (t) => ({ bg: <><Fondo a="#FFE8D0" b="#FFD0A8" id="cm1" /><rect x="180" y="120" width="560" height="300" rx="14" fill="#3A3A48" stroke={OUT} strokeWidth="6" /><text x="460" y="200" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="48" fill="#FFD23F">MENÚ</text>
    {['PIZZA', 'ENSALADA', 'JUGO'].map((s, k) => <text key={k} x="240" y={270 + k * 50} fontFamily={FONT} fontWeight="700" fontSize="34" fill="#fff">{s}</text>)}<Ventana x={1060} y={110} w={700} h={360} t={t} />
    <rect y="760" width={W} height="320" fill="#E0C8B0" />{[0, 1].map((k) => <g key={k}><rect x={120 + k * 900} y="700" width="760" height="40" rx="10" fill="#F08A72" stroke={OUT} strokeWidth="5" /><rect x={200 + k * 900} y="660" width="140" height="40" rx="6" fill="#7CC0D0" stroke={OUT} strokeWidth="4" /><circle cx={600 + k * 900} cy={680} r="28" fill="#FFD23F" stroke={OUT} strokeWidth="4" /></g>)}</>,
    fg: <BlurG s={10}><rect x="1540" y="880" width="420" height="260" rx="20" fill="#C86A58" /><rect x="1600" y="820" width="140" height="80" rx="10" fill="#FFF3D8" /></BlurG> }),
  patio: (t) => ({ bg: <><Fondo a="#8FD0FF" b="#FFF0D0" id="pt1" />{[0, 1].map((k) => <ellipse key={k} cx={((t * 20 + k * 900) % 2300) - 200} cy={140 + k * 70} rx="130" ry="40" fill="#fff" />)}
    <rect y="700" width={W} height="380" fill="#8AC86A" /><rect y="700" width={W} height="16" fill="#6AA850" />{[200, 700, 1500].map((x, k) => <g key={k}><rect x={x - 20} y="420" width="40" height="300" fill="#7A5A3A" /><circle cx={x} cy={400 + Math.sin(t + k) * 4} r="150" fill="#3E9A58" /><circle cx={x - 70} cy={450} r="90" fill="#4EAA66" /></g>)}
    <rect x="1100" y="640" width="320" height="30" rx="8" fill="#C8884A" stroke={OUT} strokeWidth="5" /><rect x="1120" y="670" width="20" height="60" fill="#6A4A30" /><rect x="1380" y="670" width="20" height="60" fill="#6A4A30" />
    {Array.from({ length: 6 }).map((_, k) => { const u = (t * 0.2 + k / 6) % 1; return <ellipse key={k} cx={rnd(k) * W + Math.sin(t + k) * 40} cy={u * 900} rx="10" ry="6" fill="#FF9AB8" opacity={0.8} transform={`rotate(${t * 60 + k * 30} ${rnd(k) * W} ${u * 900})`} />; })}</>,
    fg: <BlurG s={10}><circle cx="-40" cy="120" r="240" fill="#2E7A44" /></BlurG> }),
  biblio: (t) => ({ bg: <><Fondo a="#6A4A3A" b="#3A2A22" id="bi1" />{[0, 1, 2, 3].map((r) => <g key={r}><rect x="80" y={160 + r * 170} width="1760" height="16" fill="#2A1A12" />
      {Array.from({ length: 52 }).map((_, k) => <rect key={k} x={100 + k * 33} y={176 + r * 170 - 120 + (k * 7 + r * 3) % 30} width="28" height={120 - (k * 7 + r * 3) % 30} fill={['#C8584A', '#E8A23A', '#4C7CC8', '#5AA06A', '#9A6AC8', '#E8D2A8'][(k + r) % 6]} stroke="#2A1A12" strokeWidth="2" />)}</g>)}
    <rect y="820" width={W} height="260" fill="#5A3A2A" /><rect x="300" y="760" width="1320" height="50" rx="8" fill="#8A5A3A" stroke={OUT} strokeWidth="5" />
    <g transform="translate(1400 640)"><rect x="-10" y="20" width="20" height="100" fill="#3A2A22" /><path d="M-70 20 L70 20 L44 -50 L-44 -50Z" fill="#7CC07A" stroke={OUT} strokeWidth="5" /><Glow x={0} y={40} r={260} c="#FFE2A0" o={0.5 + 0.04 * Math.sin(t * 4)} /></g><Polvo t={t} n={16} c="#FFE2A0" /></>,
    fg: <BlurG s={12}><rect x="-80" y="0" width="300" height="1080" fill="#2A1A12" />{Array.from({ length: 6 }).map((_, k) => <rect key={k} x="-60" y={80 + k * 170} width="260" height="120" fill={['#C8584A', '#4C7CC8', '#E8A23A'][k % 3]} />)}</BlurG> }),

  londres: (t) => ({ bg: <><Fondo a="#8A9AB0" b="#D8C8B0" id="ld1" />{[0, 1, 2].map((k) => <ellipse key={k} cx={((t * 15 + k * 700) % 2300) - 200} cy={160 + k * 50} rx="160" ry="40" fill="#B8C0CC" opacity="0.7" />)}
    {[[260, 140, 0], [980, 110, 1], [1580, 150, 2]].map(([x, y, k]) => <g key={k} transform={`translate(${x} ${y + Math.sin(t + k) * 10})`}><ellipse rx="90" ry="40" fill="#C8CCD4" stroke="#1A1424" strokeWidth="5" /><path d="M70 -10 L120 -40 L120 20Z" fill="#B0B6C0" stroke="#1A1424" strokeWidth="4" /><path d="M0 40 L0 400" stroke="#1A1424" strokeWidth="2" opacity="0.5" /></g>)}
    {[[0, 380, '#8A6A5A'], [380, 320, '#9A7A64'], [720, 420, '#7A5A4A'], [1160, 340, '#A08470'], [1520, 400, '#86685A']].map(([x, h, c], k) => <g key={k}><rect x={x} y={760 - h} width="380" height={h} fill={c} stroke="#1A1424" strokeWidth="6" />{Array.from({ length: 6 }).map((_, j) => <rect key={j} x={x + 40 + (j % 3) * 110} y={790 - h + Math.floor(j / 3) * 110} width="70" height="80" fill="#3A3448" stroke="#1A1424" strokeWidth="4" />)}{Array.from({ length: 6 }).map((_, j) => <path key={'x' + j} d={`M${x + 40 + (j % 3) * 110} ${790 - h + Math.floor(j / 3) * 110} l70 80 M${x + 110 + (j % 3) * 110} ${790 - h + Math.floor(j / 3) * 110} l-70 80`} stroke="#E8DCC0" strokeWidth="5" />)}</g>)}
    <rect y="760" width={W} height="320" fill="#8A8478" /><g transform="translate(1660 600)"><rect x="-50" y="-160" width="100" height="320" rx="10" fill="#C8202A" stroke="#1A1424" strokeWidth="6" />{[0, 1, 2, 3].map((k) => <rect key={k} x="-34" y={-130 + k * 60} width="68" height="44" fill="#FFE8B0" stroke="#1A1424" strokeWidth="3" />)}</g>
    {Array.from({ length: 10 }).map((_, k) => <ellipse key={k} cx={100 + k * 90} cy={790 - (k % 2) * 26} rx="54" ry="26" fill="#C8B080" stroke="#1A1424" strokeWidth="4" />)}
    <Polvo t={t} n={18} c="#C8C0B8" /></>,
    fg: <BlurG s={10}><rect x="1760" y="0" width="200" height="1080" fill="#3A2E2A" /></BlurG> }),
  refugio: (t) => ({ bg: <><Fondo a="#5A5A6A" b="#2A2A36" id="rf1" /><path d="M0 760 L0 300 Q960 -40 1920 300 L1920 760Z" fill="#E8E0D0" stroke="#1A1424" strokeWidth="8" />
    {Array.from({ length: 12 }).map((_, k) => <rect key={k} x={k * 170} y="300" width="160" height="40" fill="#C8382A" opacity="0.9" />)}<rect x="640" y="360" width="640" height="110" rx="12" fill="#1E3A8A" stroke="#1A1424" strokeWidth="6" /><text x="960" y="438" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="60" fill="#fff">UNDERGROUND</text>
    {[300, 960, 1620].map((x, k) => <g key={k}><path d={`M${x} 120 L${x} 200`} stroke="#3A3A48" strokeWidth="6" /><circle cx={x} cy="210" r="22" fill="#FFE2A0" /><Glow x={x} y={220} r={200} c="#FFE2A0" o={0.35 + 0.08 * Math.sin(t * 3 + k)} /></g>)}
    <rect y="760" width={W} height="320" fill="#6A6458" />{Array.from({ length: 8 }).map((_, k) => <rect key={k} x={60 + k * 240} y="820" width="180" height="50" rx="14" fill={['#B0503A', '#4A6A9A', '#7A8A4A'][k % 3]} stroke="#1A1424" strokeWidth="4" />)}</>,
    fg: <BlurG s={10}><ellipse cx="140" cy="1040" rx="320" ry="120" fill="#3A3448" /></BlurG> }),
  bletchley: (t) => ({ bg: <><Fondo a="#C8B89A" b="#A89070" id="bl1" />{Array.from({ length: 16 }).map((_, k) => <rect key={k} x={k * 124} y="0" width="6" height="760" fill="#8A7458" opacity="0.6" />)}
    <rect x="160" y="140" width="700" height="380" rx="10" fill="#2E3E34" stroke="#6A4A30" strokeWidth="20" />{['A→K', 'B→R', 'C→?', 'WETTER'].map((w, k) => <text key={k} x="220" y={230 + k * 80} fontFamily="Courier New, monospace" fontWeight="700" fontSize="52" fill="#E8F0E0" opacity="0.85">{w}</text>)}
    <rect x="1060" y="150" width="660" height="380" rx="8" fill="#E8DCC0" stroke="#1A1424" strokeWidth="6" /><path d="M1100 220 L1300 300 L1500 260 L1680 360" stroke="#C8382A" strokeWidth="6" fill="none" strokeDasharray="14 10" />{[[1180, 260], [1420, 320], [1600, 420]].map(([x, y], k) => <circle key={k} cx={x} cy={y} r="12" fill="#1E3A8A" />)}
    <rect y="760" width={W} height="320" fill="#7A5A3A" /><rect x="200" y="700" width="1520" height="60" rx="8" fill="#9A6A40" stroke="#1A1424" strokeWidth="6" />
    <g transform="translate(1300 650)"><rect x="-130" y="-60" width="260" height="110" rx="12" fill="#3A3A2E" stroke="#1A1424" strokeWidth="6" />{Array.from({ length: 10 }).map((_, k) => <circle key={k} cx={-105 + k * 23} cy="20" r="9" fill="#E8E0C8" stroke="#1A1424" strokeWidth="2" />)}{Array.from({ length: 3 }).map((_, k) => <rect key={k} x={-60 + k * 45} y="-50" width="30" height="40" rx="6" fill="#C8B070" stroke="#1A1424" strokeWidth="3" />)}</g>
    <g transform="translate(480 680)"><path d="M-40 0 L40 0 L28 -60 L-28 -60Z" fill="#2E6A4A" stroke="#1A1424" strokeWidth="5" /><Glow x={0} y={10} r={220} c="#FFE2A0" o={0.5 + 0.05 * Math.sin(t * 4)} /></g><Polvo t={t} n={12} c="#FFE8C0" /></>,
    fg: <BlurG s={12}><rect x="-60" y="900" width="900" height="200" fill="#5A3A22" /><rect x="40" y="860" width="300" height="60" fill="#E8E0C8" /></BlurG> }),
  // v47 · sr05 · búnker submarino: paneles de metal, ojos de buey con peces que nadan, tubos, panel de control y cama de agua
  bunker: (t) => ({ bg: <><Fondo a="#C8D6DE" b="#9AAEBA" id="bk1" />
    {Array.from({ length: 8 }).map((_, k) => <g key={`pn${k}`}><rect x={k * 240} y="0" width="240" height="800" fill={k % 2 ? '#B4C4CE' : '#AABAC6'} stroke="#7A8C98" strokeWidth="4" />{[30, 770].map((y, j) => [24, 216].map((x, i) => <circle key={`${j}${i}`} cx={k * 240 + x} cy={y} r="7" fill="#7A8C98" />))}</g>)}
    <rect y="60" width={W} height="26" fill="#6A7C88" stroke={OUT} strokeWidth="4" /><rect y="100" width={W} height="14" fill="#E8A020" stroke={OUT} strokeWidth="3" />
    {[480, 960, 1440].map((x, k) => <g key={`ob${k}`}><circle cx={x} cy="380" r="170" fill="#5A6C78" stroke={OUT} strokeWidth="8" /><circle cx={x} cy="380" r="140" fill="#0E5A8A" />
      <circle cx={x} cy="380" r="140" fill="url(#bkagua)" />
      {Array.from({ length: 3 }).map((_, j) => { const u = ((t * (22 + j * 9) + j * 90 + k * 60) % 380) - 190; const yy = 330 + j * 50 + Math.sin(t * 2 + j) * 8; return Math.abs(u) < 125 ? <g key={j} transform={`translate(${x + u} ${yy})`}><ellipse rx="20" ry="11" fill={['#FFB13B', '#FF6A8A', '#7CFFB8'][j]} /><path d="M-18 0 l-14 -10 l0 20Z" fill={['#FFB13B', '#FF6A8A', '#7CFFB8'][j]} /><circle cx="10" cy="-3" r="2.5" fill={OUT} /></g> : null; })}
      {[0, 1, 2].map((j) => <circle key={`b${j}`} cx={x - 60 + j * 55} cy={480 - ((t * 40 + j * 70) % 220)} r={4 + j} fill="#BFE8FF" opacity="0.6" />)}
      <path d={`M${x - 90} 330 Q${x - 60} 280 ${x - 20} 300`} stroke="#FFFFFF" strokeWidth="10" fill="none" opacity="0.35" />
      {Array.from({ length: 10 }).map((_, j) => <circle key={`r${j}`} cx={x + 155 * Math.cos(j * Math.PI / 5)} cy={380 + 155 * Math.sin(j * Math.PI / 5)} r="7" fill="#8A9CA8" stroke={OUT} strokeWidth="2" />)}</g>)}
    <defs><radialGradient id="bkagua" cx="50%" cy="30%" r="70%"><stop offset="0" stopColor="#3AA8E0" stopOpacity="0.8" /><stop offset="1" stopColor="#06304E" stopOpacity="0.2" /></radialGradient></defs>
    <path d="M0 640 H1920" stroke="#7A8C98" strokeWidth="26" /><path d="M0 640 H1920" stroke="#9AAEBA" strokeWidth="10" />
    <g transform="translate(1720 520)"><rect x="-120" y="0" width="240" height="160" rx="12" fill="#3A4652" stroke={OUT} strokeWidth="6" />
      {Array.from({ length: 8 }).map((_, j) => <circle key={j} cx={-80 + (j % 4) * 52} cy={40 + Math.floor(j / 4) * 50} r="12" fill={['#7CFF9A', '#FF5A5A', '#FFD23F', '#38E8FF'][j % 4]} opacity={0.35 + 0.65 * ((Math.sin(t * 3 + j * 1.7) + 1) / 2)} />)}</g>
    <g transform="translate(200 640)"><rect x="-140" y="40" width="300" height="110" rx="40" fill="#2E5AAC" stroke={OUT} strokeWidth="6" /><rect x="-130" y="20" width="280" height="40" rx="20" fill="#7FB8E8" stroke={OUT} strokeWidth="5" opacity={0.85 + 0.1 * Math.sin(t * 2)} /></g>
    <rect y="800" width={W} height="280" fill="#6A7680" />{Array.from({ length: 13 }).map((_, k) => <path key={`f${k}`} d={`M${k * 160 - 40} 1080 L${960 + (k * 160 - 1000) * 0.35} 800`} stroke="#5A6670" strokeWidth="3" />)}
    {[860, 940, 1040].map((y, k) => <path key={`h${k}`} d={`M0 ${y} H${W}`} stroke="#5A6670" strokeWidth="3" />)}
    <Glow x={960} y={380} r={520} c="#38A8FF" o={0.22} /></>,
    fg: <BlurG s={10}><g><rect x="1780" y="0" width="60" height="1080" fill="#5A6C78" /><rect x="1750" y="300" width="120" height="40" fill="#E8A020" /></g></BlurG> }),
  // sr07 · supermercado: pasillo con estantes casi vacíos, neveras con luz, letreros colgantes
  super: (t) => ({ bg: <><Fondo a="#F2F4EE" b="#DCE2D8" id="sp1" />
    <rect y="0" width={W} height="70" fill="#E4E8E0" />{[300, 960, 1620].map((x, k) => <g key={`tl${k}`}><rect x={x - 180} y="40" width="360" height="16" rx="8" fill="#FFFFFF" stroke="#B8C0B4" strokeWidth="3" opacity={k === 1 ? 0.75 + 0.25 * (Math.sin(t * 23) > -0.9 ? 1 : 0) : 1} /><Glow x={x} y={60} r={200} c="#FFFFFF" o={0.35} /></g>)}
    {[[420, 'LÁCTEOS', '#2E7DD7'], [960, 'ENLATADOS', '#E0452E'], [1500, 'BEBIDAS', '#2EA85A']].map(([x, txt, c], k) => <g key={`lt${k}`} transform={`translate(${x} ${140 + Math.sin(t * 0.8 + k) * 3}) rotate(${Math.sin(t * 0.6 + k) * 1.2})`}><path d="M-60 -60 V-20 M60 -60 V-20" stroke="#8A948A" strokeWidth="3" /><rect x="-130" y="-22" width="260" height="56" rx="10" fill={c} stroke={OUT} strokeWidth="5" /><text y="16" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="30" fill="#FFF">{txt}</text></g>)}
    {[0, 1].map((side) => <g key={`es${side}`}>{[0, 1, 2, 3].map((j) => { const x0 = side ? 1240 : 60, y = 300 + j * 120;
      return <g key={j}><rect x={x0} y={y} width="620" height="16" fill="#C8CEC4" stroke={OUT} strokeWidth="4" />
        {Array.from({ length: 12 }).map((_, i) => { const r = rnd(side * 97 + j * 13 + i); if (r < 0.55) return null; const cc = ['#E0452E', '#FFB13B', '#2E7DD7', '#7A4ACF', '#2EA85A', '#F2E8D0'][Math.floor(r * 60) % 6];
          return r > 0.8 ? <rect key={i} x={x0 + 14 + i * 50} y={y - 70} width="40" height="70" rx="4" fill={cc} stroke={OUT} strokeWidth="3" /> : <g key={i}><rect x={x0 + 18 + i * 50} y={y - 46} width="32" height="46" rx="6" fill="#C8D0D8" stroke={OUT} strokeWidth="3" /><rect x={x0 + 18 + i * 50} y={y - 34} width="32" height="18" fill={cc} /></g>; })}</g>; })}
      <rect x={side ? 1240 : 60} y="190" width="620" height="430" fill="none" stroke="#9AA49A" strokeWidth="8" /></g>)}
    <g transform="translate(960 0)">{[-150, 0, 150].map((dx, k) => <g key={`nv${k}`}><rect x={dx - 68} y="250" width="136" height="370" rx="8" fill="#DDF4FF" stroke={OUT} strokeWidth="6" /><rect x={dx - 58} y="262" width="116" height="346" fill="url(#spnev)" opacity={0.7 + 0.3 * Math.sin(t * 2 + k)} />{[340, 430, 520].map((y) => <rect key={y} x={dx - 58} y={y} width="116" height="6" fill="#9ACBE0" />)}<rect x={dx + 40} y="400" width="10" height="60" rx="5" fill="#8A9AA4" /></g>)}</g>
    <defs><linearGradient id="spnev" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFFFFF" /><stop offset="1" stopColor="#8FD8FF" /></linearGradient></defs>
    <Glow x={960} y={430} r={380} c="#BFEAFF" o={0.35} />
    <rect y="620" width={W} height="180" fill="#E8ECE4" /><path d="M0 620 H1920" stroke="#B8C0B4" strokeWidth="6" />
    <g transform="translate(330 700)"><rect x="-70" y="-60" width="140" height="80" rx="6" fill="none" stroke="#8A948A" strokeWidth="6" /><path d="M-70 -60 L-100 -90 M-70 20 L60 20" stroke="#8A948A" strokeWidth="6" /><circle cx="-50" cy="40" r="12" fill="#3A3A44" /><circle cx="50" cy="40" r="12" fill="#3A3A44" /></g>
    <rect y="800" width={W} height="280" fill="#D8DCD2" />{Array.from({ length: 13 }).map((_, k) => <path key={`f${k}`} d={`M${k * 160 - 40} 1080 L${960 + (k * 160 - 1000) * 0.35} 800`} stroke="#C4C8BE" strokeWidth="3" />)}
    {[860, 940, 1040].map((y, k) => <path key={`h${k}`} d={`M0 ${y} H${W}`} stroke="#C4C8BE" strokeWidth="3" />)}</>,
    fg: <BlurG s={10}><g><rect x="-20" y="380" width="160" height="700" fill="#B8C0B4" /><rect x="-20" y="500" width="160" height="14" fill="#8A948A" /></g></BlurG> }),
  // sr10 · andén del metro sin luz: azulejos, letrero, vías con un vagón detenido y la boca negra del túnel
  metro: (t) => ({ bg: <><Fondo a="#D8D2C0" b="#B8B09C" id="mt1" />
    <rect x="0" y="60" width={W} height="600" fill="#E8E2D0" />
    {Array.from({ length: 25 }).map((_, k) => <path key={`tv${k}`} d={`M${k * 80} 60 V660`} stroke="#C8C0AC" strokeWidth="3" />)}
    {Array.from({ length: 15 }).map((_, k) => <path key={`th${k}`} d={`M0 ${60 + k * 40} H${W}`} stroke="#C8C0AC" strokeWidth="3" />)}
    <rect x="0" y="330" width={W} height="44" fill="#2E8A6A" stroke={OUT} strokeWidth="4" /><rect x="0" y="384" width={W} height="12" fill="#E0B23A" />
    <g transform="translate(700 210)"><rect x="-300" y="-56" width="600" height="112" rx="14" fill="#1E4E9A" stroke={OUT} strokeWidth="6" /><circle cx="-240" cy="0" r="36" fill="#FFF" stroke={OUT} strokeWidth="4" /><text x="-240" y="16" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="46" fill="#1E4E9A">M</text><text x="30" y="18" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="54" fill="#FFF">CENTRAL</text></g>
    {[260, 1140].map((x, k) => <g key={`pl${k}`} transform={`translate(${x} 470)`}><rect x="-90" y="-60" width="180" height="120" fill="#F4EEDC" stroke={OUT} strokeWidth="5" /><path d="M-70 30 L-20 -30 L20 10 L70 -40" stroke="#E0703A" strokeWidth="8" fill="none" /><circle cx="50" cy="-30" r="14" fill="#FFD23F" /></g>)}
    <path d="M1480 660 V250 Q1700 120 1920 250 V660Z" fill="#14161A" stroke={OUT} strokeWidth="8" />
    <ellipse cx="1700" cy="420" rx={120 + 20 * Math.sin(t * 0.9)} ry="60" fill="#3A5A7A" opacity={0.18 + 0.08 * Math.sin(t * 0.9)} style={{ filter: 'blur(20px)' }} />
    {Array.from({ length: 6 }).map((_, k) => <rect key={`lz${k}`} x={k * 320 + 40} y="66" width="200" height="18" rx="8" fill={(k === 2 && Math.sin(t * 7) > 0.6) ? '#FFF6D0' : '#C8B880'} stroke={OUT} strokeWidth="3" opacity={k === 4 ? 0.4 : 0.9} />)}
    <rect x="0" y="660" width={W} height="130" fill="#3A3632" />
    <g transform="translate(-60 520)"><rect x="0" y="0" width="760" height="230" rx="30" fill="#C8CCD0" stroke={OUT} strokeWidth="8" /><rect x="0" y="150" width="760" height="20" fill="#E0452E" />{[60, 260, 460].map((x, i) => <rect key={i} x={x} y="34" width="150" height="90" rx="12" fill="#4A5A6A" stroke={OUT} strokeWidth="5" />)}<rect x="640" y="30" width="80" height="190" rx="8" fill="#9AA0A6" stroke={OUT} strokeWidth="5" /></g>
    {[740, 770].map((y, k) => <path key={`rl${k}`} d={`M0 ${y} H${W}`} stroke="#8A8A8A" strokeWidth="8" />)}
    <rect y="790" width={W} height="290" fill="#A8A498" /><rect y="790" width={W} height="30" fill="#E0C23A" stroke={OUT} strokeWidth="4" />
    {Array.from({ length: 13 }).map((_, k) => <path key={`f${k}`} d={`M${k * 160 - 40} 1080 L${960 + (k * 160 - 1000) * 0.35} 820`} stroke="#949084" strokeWidth="3" />)}
    <g transform="translate(1260 790)"><rect x="-110" y="-70" width="220" height="24" rx="8" fill="#6A4A2A" stroke={OUT} strokeWidth="4" /><path d="M-90 -46 V0 M90 -46 V0" stroke={OUT} strokeWidth="8" /></g>
    <Glow x={700} y={200} r={600} c="#FFF2C8" o={0.18} /></>,
    fg: <BlurG s={10}><g><rect x="1800" y="500" width="40" height="580" fill="#6A6A6A" /><rect x="1760" y="440" width="140" height="80" rx="10" fill="#1E4E9A" /></g></BlurG> }),
  // sr07 · cajas del supermercado y la pared de vidrio de la entrada, con la niebla afuera y sombras que se mueven
  cajas: (t) => ({ bg: <><Fondo a="#E6E8E2" b="#C8CEC4" id="cj1" />
    <rect x="0" y="80" width={W} height="560" fill="#9EAEB6" /><rect x="0" y="80" width={W} height="560" fill="url(#cjnb)" />
    {Array.from({ length: 6 }).map((_, k) => { const x = ((t * (14 + k * 5) + k * 400) % 2400) - 240; return <ellipse key={`nb${k}`} cx={x} cy={200 + (k % 3) * 150} rx={320 + k * 30} ry={90 + (k % 2) * 40} fill="#FFFFFF" opacity="0.55" />; })}
    <g opacity={0.5 + 0.15 * Math.sin(t * 0.7)} transform={`translate(${1250 + Math.sin(t * 0.25) * 160} 0)`}><path d="M-90 640 Q-110 380 -60 260 Q0 150 60 260 Q110 380 90 640Z" fill="#3A4048" /><ellipse cx="0" cy="250" rx="80" ry="90" fill="#3A4048" /><circle cx="-26" cy="246" r="9" fill="#FFF6C8" opacity={Math.sin(t * 1.3) > -0.85 ? 0.9 : 0} /><circle cx="26" cy="246" r="9" fill="#FFF6C8" opacity={Math.sin(t * 1.3) > -0.85 ? 0.9 : 0} /></g>
    {Array.from({ length: 9 }).map((_, k) => <rect key={`mv${k}`} x={k * 240 - 12} y="80" width="24" height="560" fill="#6A7470" stroke={OUT} strokeWidth="4" />)}
    <rect x="0" y="66" width={W} height="28" fill="#6A7470" stroke={OUT} strokeWidth="4" /><rect x="0" y="626" width={W} height="22" fill="#6A7470" stroke={OUT} strokeWidth="4" />
    <path d="M150 140 L320 300 M1600 120 L1760 260" stroke="#FFFFFF" strokeWidth="14" opacity="0.35" />
    <g transform="translate(960 40)"><rect x="-210" y="-30" width="420" height="60" rx="12" fill="#E0452E" stroke={OUT} strokeWidth="5" /><text y="14" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="34" fill="#FFF">SUPERMERCADO</text></g>
    {[300, 960, 1620].map((x, k) => <g key={`cj${k}`} transform={`translate(${x} 640)`}><rect x="-210" y="0" width="420" height="160" rx="10" fill="#7A8A84" stroke={OUT} strokeWidth="6" /><rect x="-200" y="-18" width="300" height="26" fill="#2E3438" stroke={OUT} strokeWidth="4" />{[-170, -110, -50, 10, 70].map((dx, i) => <path key={i} d={`M${dx + ((t * 30) % 60)} -14 v18`} stroke="#4A5258" strokeWidth="4" />)}
      <rect x="120" y="-90" width="90" height="70" rx="8" fill="#3A4448" stroke={OUT} strokeWidth="5" /><rect x="130" y="-82" width="70" height="30" fill="#7CFF9A" opacity={0.5 + 0.4 * Math.sin(t * 2 + k)} /><g transform="translate(-160 -170)"><rect x="-20" y="0" width="40" height="40" rx="8" fill="#FFD23F" stroke={OUT} strokeWidth="4" /><text y="30" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="28" fill={OUT}>{k + 1}</text><path d="M0 40 V170" stroke="#8A948A" strokeWidth="5" /></g></g>)}
    <defs><linearGradient id="cjnb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFFFFF" stopOpacity="0.55" /><stop offset="1" stopColor="#8A9AA2" stopOpacity="0.4" /></linearGradient></defs>
    <rect y="800" width={W} height="280" fill="#CDD2C8" />{Array.from({ length: 13 }).map((_, k) => <path key={`f${k}`} d={`M${k * 160 - 40} 1080 L${960 + (k * 160 - 1000) * 0.35} 800`} stroke="#B8BEB4" strokeWidth="3" />)}
    {[860, 940, 1040].map((y, k) => <path key={`h${k}`} d={`M0 ${y} H${W}`} stroke="#B8BEB4" strokeWidth="3" />)}
    <Glow x={960} y={360} r={700} c="#FFFFFF" o={0.25} /></>,
    fg: <BlurG s={10}><g><path d="M1700 1080 L1780 820 L1920 820 L1920 1080Z" fill="#8A948A" /><rect x="1760" y="760" width="180" height="70" rx="10" fill="none" stroke="#6A7470" strokeWidth="10" /></g></BlurG> }),
  // v46 · sr04 · museo de historia: galería con arcos, cuadros, esqueleto de dinosaurio, armadura, cordones y letrero
  museo2: (t) => ({ bg: <><Fondo a="#F4EEE2" b="#E0D4BE" id="mu2" />
    <rect y="0" width={W} height="90" fill="#E8DCC6" /><rect y="90" width={W} height="18" fill="#B89A6A" stroke={OUT} strokeWidth="4" />
    {[380, 960, 1540].map((x, k) => <path key={`a${k}`} d={`M${x - 230} 640 L${x - 230} 300 Q${x} 120 ${x + 230} 300 L${x + 230} 640`} fill="#EADFCB" stroke="#B89A6A" strokeWidth="10" />)}
    {[[380, '#7FB8E8', '#5A9A4A'], [960, '#E8B86A', '#8A4A2A'], [1540, '#2E3A6A', '#F2D27A']].map(([x, a, b], k) => <g key={`c${k}`}>
      <rect x={x - 130} y="300" width="260" height="200" fill="#C89A3A" stroke={OUT} strokeWidth="6" /><rect x={x - 110} y="320" width="220" height="160" fill={a} />
      {k === 0 && <><path d={`M${x - 110} 440 Q${x - 40} 390 ${x + 20} 430 T${x + 110} 420 L${x + 110} 480 L${x - 110} 480Z`} fill={b} /><circle cx={x + 60} cy="350" r="16" fill="#FFF2B0" /></>}
      {k === 1 && <><ellipse cx={x} cy="380" rx="34" ry="42" fill="#E8C49A" /><path d={`M${x - 70} 480 Q${x} 410 ${x + 70} 480Z`} fill={b} /><path d={`M${x - 14} 392 q14 10 28 0`} stroke="#5A3A2A" strokeWidth="4" fill="none" /></>}
      {k === 2 && Array.from({ length: 9 }).map((_, j) => <circle key={j} cx={x - 90 + (j * 37) % 190} cy={335 + ((j * 53) % 130)} r={3 + (j % 3) * 2} fill={b} opacity={0.6 + 0.4 * Math.sin(t * 3 + j)} />)}
      <Glow x={x} y={250} r={220} c="#FFF6D8" o={0.45} /><path d={`M${x - 40} 230 L${x + 40} 230 L${x + 20} 260 L${x - 20} 260Z`} fill="#4A4A56" /></g>)}
    <g transform="translate(250 800)" stroke={OUT} strokeWidth="5" fill="#F2EAD8">
      <rect x="-30" y="-120" width="24" height="120" /><rect x="120" y="-120" width="24" height="120" />
      <path d="M-120 -170 Q40 -260 240 -190 Q300 -170 330 -120" fill="none" strokeWidth="18" stroke="#F2EAD8" />
      {Array.from({ length: 7 }).map((_, j) => <path key={j} d={`M${-60 + j * 40} -200 q10 50 0 90`} fill="none" stroke="#F2EAD8" strokeWidth="10" />)}
      <path d="M330 -140 l70 -30 l30 30 l-20 30 l-60 0Z" /><circle cx="395" cy="-148" r="6" fill={OUT} /><path d="M-120 -170 Q-200 -140 -260 -60" fill="none" stroke="#F2EAD8" strokeWidth="14" /></g>
    <g transform="translate(1700 800)" stroke={OUT} strokeWidth="5">
      <rect x="-60" y="-20" width="120" height="20" fill="#6A5A4A" /><rect x="-30" y="-150" width="22" height="130" fill="#B8C0CC" /><rect x="8" y="-150" width="22" height="130" fill="#B8C0CC" />
      <rect x="-50" y="-290" width="100" height="150" rx="20" fill="#C8D0DC" /><path d="M-36 -380 h72 v80 q-36 22 -72 0Z" fill="#B8C0CC" /><rect x="-30" y="-350" width="60" height="10" fill={OUT} />
      <rect x="-78" y="-280" width="28" height="110" rx="12" fill="#B8C0CC" /><rect x="50" y="-280" width="28" height="110" rx="12" fill="#B8C0CC" /><path d="M0 -380 q30 -40 10 -70" stroke="#E8344A" strokeWidth="10" fill="none" /></g>
    {[700, 960, 1220].map((x, k) => <g key={`p${k}`}><rect x={x - 6} y="690" width="12" height="110" fill="#C89A3A" stroke={OUT} strokeWidth="3" /><circle cx={x} cy="688" r="12" fill="#E8C060" stroke={OUT} strokeWidth="3" /></g>)}
    <path d="M700 700 Q830 760 960 700 Q1090 760 1220 700" stroke="#B8243A" strokeWidth="10" fill="none" />
    <rect x="820" y="560" width="280" height="60" rx="8" fill="#3A2E28" stroke="#C89A3A" strokeWidth="4" /><text x="960" y="600" textAnchor="middle" fontFamily={FONT} fontWeight="800" fontSize="28" fill="#F2D27A">SALA DE HISTORIA</text>
    <rect y="800" width={W} height="280" fill="#C8B08A" />{Array.from({ length: 13 }).map((_, k) => <path key={`f${k}`} d={`M${k * 160 - 40} 1080 L${960 + (k * 160 - 1000) * 0.35} 800`} stroke="#B49C76" strokeWidth="3" />)}
    {[860, 940, 1040].map((y, k) => <path key={`h${k}`} d={`M0 ${y} H${W}`} stroke="#B49C76" strokeWidth="3" />)}</>,
    fg: <BlurG s={10}><g><rect x="-40" y="680" width="80" height="420" fill="#C89A3A" /><circle cx="0" cy="670" r="30" fill="#E8C060" /><path d="M0 700 Q200 780 420 700" stroke="#B8243A" strokeWidth="26" fill="none" /></g></BlurG> }),
  museo: (t) => ({ bg: <><Fondo a="#F2F0EA" b="#DCD8CE" id="mu1" /><rect y="780" width={W} height="300" fill="#B8A88A" />{[0, 1, 2].map((k) => <g key={k}><rect x={180 + k * 560} y="200" width="420" height="300" fill="#8A7A6A" stroke="#4A3A2A" strokeWidth="16" /><rect x={220 + k * 560} y="240" width="340" height="220" fill="#C8BCA8" /><Glow x={390 + k * 560} y={150} r={260} c="#FFF6D8" o={0.5} /><path d={`M${360 + k * 560} 120 L${420 + k * 560} 120 L${440 + k * 560} 170 L${340 + k * 560} 170Z`} fill="#3A3A48" /></g>)}
    <rect x="760" y="640" width="400" height="140" fill="#E8E4DA" stroke="#4A3A2A" strokeWidth="6" /><text x="960" y="726" textAnchor="middle" fontFamily={FONT} fontWeight="800" fontSize="34" fill="#4A3A2A">BLETCHLEY PARK</text></>,
    fg: <BlurG s={10}><rect x="1700" y="300" width="300" height="800" fill="#2A2A36" opacity="0.6" /></BlurG> }),
  balcon: (t) => ({ bg: <><Fondo a="#1A1450" b="#5A2A7A" id="ba1" />{Array.from({ length: 70 }).map((_, k) => <circle key={k} cx={rnd(k) * W} cy={rnd(k + 70) * 640} r={1.5 + (k % 3)} fill="#fff" opacity={0.3 + 0.7 * Math.abs(Math.sin(t * 1.5 + k))} />)}
    <circle cx="1560" cy="200" r="90" fill="#FFF6D8" /><Glow x={1560} y={200} r={300} c="#FFF6D8" o={0.35} />
    {[[0, 300], [260, 420], [560, 260], [900, 380], [1240, 300], [1600, 440]].map(([x, h], k) => <g key={k}><rect x={x} y={760 - h} width="300" height={h} fill="#20183A" />{Array.from({ length: 6 }).map((_, j) => <rect key={j} x={x + 40 + (j % 3) * 80} y={790 - h + Math.floor(j / 3) * 90} width="40" height="50" fill="#FFD27A" opacity={(k + j) % 3 ? 0.75 : 0.15} />)}</g>)}
    <rect y="760" width={W} height="320" fill="#3A2A4A" /><rect y="740" width={W} height="22" fill="#C8B8D8" stroke={OUT} strokeWidth="5" />
    {Array.from({ length: 25 }).map((_, k) => <rect key={k} x={k * 80 + 30} y="762" width="12" height="160" fill="#C8B8D8" stroke={OUT} strokeWidth="3" />)}</>,
    fg: <BlurG s={10}><rect y="960" width={W} height="120" fill="#2A1E3A" /></BlurG> }),
  fiesta: (t) => ({ bg: <><Fondo a="#6A2E8A" b="#24123E" id="fi1" /><rect y="800" width={W} height="280" fill="#3A1E4A" /><rect y="800" width={W} height="14" fill="#5A3A6A" />
    {Array.from({ length: 22 }).map((_, k) => <g key={k}><circle cx={60 + k * 88} cy={170 + Math.sin(k * 0.7) * 26} r="11" fill={['#FFD23F', '#FF4F7B', '#38E8FF'][k % 3]} opacity={0.6 + 0.4 * Math.sin(t * 4 + k)} /><Glow x={60 + k * 88} y={170 + Math.sin(k * 0.7) * 26} r={50} c={['#FFD23F', '#FF4F7B', '#38E8FF'][k % 3]} o={0.35} /></g>)}
    <g transform="translate(1500 760)"><rect x="-200" y="0" width="400" height="40" fill="#8A5A3A" stroke={OUT} strokeWidth="5" /><rect x="-110" y="-120" width="220" height="120" rx="14" fill="#FFB4C8" stroke={OUT} strokeWidth="6" /><rect x="-110" y="-70" width="220" height="18" fill="#FF4F7B" />
      {[-60, 0, 60].map((x, k) => <g key={k}><rect x={x - 6} y="-170" width="12" height="50" fill="#38E8FF" stroke={OUT} strokeWidth="3" /><ellipse cx={x} cy={-182 + Math.sin(t * 12 + k) * 2} rx="8" ry="13" fill="#FFD23F" /></g>)}</g>
    <Fiesta t={t} /></>, fg: <BlurG s={10}><ellipse cx="1820" cy="1040" rx="300" ry="120" fill="#24123E" /></BlurG> }),
  gimnasio: (t) => ({ bg: <><Fondo a="#F4D8A8" b="#E8B878" id="gi1" />{Array.from({ length: 10 }).map((_, k) => <rect key={k} x={k * 200} y="0" width="14" height="560" fill="#C89858" />)}
    {[0, 1, 2, 3, 4, 5].map((r) => <rect key={r} x="0" y={420 + r * 40} width="760" height="34" fill="#B07A48" stroke={OUT} strokeWidth="3" />)}
    <g transform="translate(1520 260)"><rect x="-150" y="-100" width="300" height="200" fill="#fff" stroke={OUT} strokeWidth="6" /><rect x="-60" y="-10" width="120" height="90" fill="none" stroke="#E8344A" strokeWidth="6" /><circle cx="0" cy="130" r="50" fill="none" stroke="#E8682A" strokeWidth="8" />{Array.from({ length: 6 }).map((_, k) => <path key={k} d={`M${-44 + k * 18} 140 l6 80`} stroke="#fff" strokeWidth="3" />)}</g>
    <g transform="translate(960 150)"><rect x="-200" y="-56" width="400" height="112" rx="12" fill="#1A1424" stroke="#E8344A" strokeWidth="6" /><text x="-110" y="24" textAnchor="middle" fontFamily="Courier New, monospace" fontWeight="900" fontSize="64" fill="#FF5E3A">00</text><text x="110" y="24" textAnchor="middle" fontFamily="Courier New, monospace" fontWeight="900" fontSize="64" fill="#3AE8FF">00</text><text y="18" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="30" fill="#FFD23F">VS</text></g>
    <rect y="740" width={W} height="340" fill="#D89A52" />{Array.from({ length: 24 }).map((_, k) => <rect key={k} x={k * 80} y="740" width="4" height="340" fill="#C08442" />)}
    <ellipse cx="960" cy="900" rx="300" ry="70" fill="none" stroke="#fff" strokeWidth="8" /><rect x="956" y="740" width="8" height="340" fill="#fff" />
    {[[300, '#E8344A'], [520, '#4C7CC8'], [1280, '#FFD23F']].map(([x, c], k) => <circle key={k} cx={x} cy={820 + Math.abs(Math.sin(t * 2 + k)) * -10} r="34" fill={c} stroke={OUT} strokeWidth="5" />)}
    <Glow x={500} y={60} r={300} o={0.35} /><Glow x={1420} y={60} r={300} o={0.35} /><Polvo t={t} n={12} /></>,
    fg: <BlurG s={10}><rect x="-40" y="700" width="420" height="420" rx="20" fill="#3A5AA0" /><rect x="-40" y="660" width="420" height="60" fill="#2A4A88" /></BlurG> }),
  azotea: (t) => ({ bg: <><Fondo a="#1A1450" b="#E8708A" id="az1" />{Array.from({ length: 40 }).map((_, k) => <circle key={k} cx={rnd(k) * W} cy={rnd(k + 40) * 380} r={1.5 + (k % 3)} fill="#fff" opacity={0.3 + 0.7 * Math.abs(Math.sin(t * 1.5 + k))} />)}
    {[[0, 200], [240, 300], [520, 180], [820, 260], [1160, 220], [1480, 320], [1760, 240]].map(([x, h], k) => <g key={k}><rect x={x} y={640 - h} width="260" height={h} fill="#2A1E48" />{Array.from({ length: 6 }).map((_, j) => <rect key={j} x={x + 30 + (j % 3) * 70} y={660 - h + Math.floor(j / 3) * 70} width="34" height="40" fill="#FFD27A" opacity={(k + j) % 3 ? 0.8 : 0.15} />)}</g>)}
    <rect y="640" width={W} height="440" fill="#5A5068" /><rect y="640" width={W} height="26" fill="#8A8098" stroke={OUT} strokeWidth="5" />
    <g transform="translate(300 520)"><rect x="-90" y="0" width="180" height="140" fill="#8A8A9A" stroke={OUT} strokeWidth="6" /><circle cx="0" cy="60" r="44" fill="#5A5A6A" stroke={OUT} strokeWidth="5" /><path d={`M0 60 L${Math.cos(t * 9) * 40} ${60 + Math.sin(t * 9) * 40}`} stroke="#C8C8D8" strokeWidth="8" /></g>
    <g transform="translate(1560 470)"><rect x="-70" y="0" width="140" height="180" fill="#C8584A" stroke={OUT} strokeWidth="6" /><rect x="-20" y="60" width="40" height="120" fill="#5A3A30" /></g>
    {Array.from({ length: 22 }).map((_, k) => <rect key={k} x={k * 90 + 20} y="560" width="10" height="90" fill="#C8C0D8" stroke={OUT} strokeWidth="2" />)}<rect y="556" width={W} height="12" fill="#C8C0D8" stroke={OUT} strokeWidth="3" />
    {Array.from({ length: 10 }).map((_, k) => <g key={k}><circle cx={100 + k * 190} cy={300 + Math.sin(k) * 30} r="7" fill={['#FFD23F', '#FF4F7B', '#38E8FF'][k % 3]} /><Glow x={100 + k * 190} y={300 + Math.sin(k) * 30} r={40} c={['#FFD23F', '#FF4F7B', '#38E8FF'][k % 3]} o={0.4 + 0.2 * Math.sin(t * 3 + k)} /></g>)}<path d="M0 280 Q960 360 1920 280" stroke="#2A1E48" strokeWidth="3" fill="none" /></>,
    fg: <BlurG s={10}><rect y="980" width={W} height="140" fill="#3A3048" /></BlurG> }),
  lab: (t) => ({ bg: <><Fondo a="#D8F0EC" b="#A8D8D0" id="lb1" />{[0, 1, 2].map((r) => <g key={r}><rect x="100" y={140 + r * 150} width="760" height="14" fill="#5A6A6A" />
      {Array.from({ length: 9 }).map((_, k) => <g key={k} transform={`translate(${130 + k * 82} ${140 + r * 150})`}><path d="M0 0 L0 -60 L-14 -60 L-14 -80 L14 -80 L14 -60 L0 -60" fill="none" /><path d={`M-22 0 L-8 -50 L-8 -80 L8 -80 L8 -50 L22 0Z`} fill={['#7CF0A0', '#FF9AE8', '#8FE8FF', '#FFD23F'][(k + r) % 4]} opacity="0.75" stroke={OUT} strokeWidth="3" /></g>)}</g>)}
    <g transform="translate(1440 360)"><rect x="-240" y="-200" width="480" height="400" rx="10" fill="#F4F8F8" stroke={OUT} strokeWidth="6" /><text y="-130" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="40" fill={OUT}>TABLA PERIÓDICA</text>{Array.from({ length: 36 }).map((_, k) => <rect key={k} x={-210 + (k % 9) * 47} y={-100 + Math.floor(k / 9) * 64} width="40" height="54" fill={['#FFB4C8', '#B4E8FF', '#FFE8A0', '#C8F0B4'][k % 4]} stroke={OUT} strokeWidth="2" />)}</g>
    <rect y="760" width={W} height="320" fill="#5A8A8A" /><rect x="120" y="680" width="1680" height="80" fill="#2E3A3A" stroke={OUT} strokeWidth="6" />
    {[[420, '#7CF0A0'], [760, '#FF9AE8'], [1180, '#8FE8FF']].map(([x, c], k) => <g key={k} transform={`translate(${x} 680)`}><path d="M-30 0 L-12 -70 L-12 -120 L12 -120 L12 -70 L30 0Z" fill={c} stroke={OUT} strokeWidth="4" />{[0, 1, 2].map((j) => { const u = (t * 0.8 + j / 3 + k * 0.2) % 1; return <circle key={j} cx={Math.sin(u * 9 + j) * 8} cy={-130 - u * 120} r={6 + u * 8} fill={c} opacity={1 - u} />; })}</g>)}
    <Polvo t={t} n={8} c="#E8FFF8" /></>,
    fg: <BlurG s={10}><rect x="1640" y="600" width="400" height="500" fill="#2E3A3A" /></BlurG> }),
  enfermeria: (t) => ({ bg: <><Fondo a="#F4F8FF" b="#D8E4F4" id="ef1" /><g transform="translate(300 260)"><rect x="-90" y="-90" width="180" height="180" rx="16" fill="#fff" stroke={OUT} strokeWidth="6" /><rect x="-20" y="-60" width="40" height="120" fill="#E8344A" /><rect x="-60" y="-20" width="120" height="40" fill="#E8344A" /></g>
    <rect x="560" y="140" width="420" height="300" rx="10" fill="#FFFDF6" stroke={OUT} strokeWidth="6" /><text x="770" y="210" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="34" fill="#4C7CC8">LÁVATE LAS MANOS</text>{[0, 1, 2].map((k) => <circle key={k} cx={660 + k * 110} cy="330" r="40" fill="#B4E8FF" stroke={OUT} strokeWidth="4" />)}
    <rect x="1200" y="160" width="520" height="440" fill="#F4F0E8" stroke={OUT} strokeWidth="6" />{[0, 1, 2].map((r) => <g key={r}><rect x="1200" y={300 + r * 120} width="520" height="10" fill={OUT} />{Array.from({ length: 6 }).map((_, k) => <rect key={k} x={1230 + k * 80} y={240 + r * 120} width="50" height="60" rx="6" fill={['#FFFFFF', '#FFD23F', '#E8344A', '#7CC07A'][(k + r) % 4]} stroke={OUT} strokeWidth="3" />)}</g>)}
    <rect y="780" width={W} height="300" fill="#B8C8D8" /><rect x="160" y="620" width="760" height="120" rx="20" fill="#fff" stroke={OUT} strokeWidth="6" /><rect x="160" y="740" width="30" height="120" fill="#8A9AB0" /><rect x="890" y="740" width="30" height="120" fill="#8A9AB0" /><rect x="180" y="580" width="200" height="70" rx="26" fill="#DCE8FF" stroke={OUT} strokeWidth="5" />
    <path d="M1000 120 L1000 820" stroke="#9AA8C0" strokeWidth="6" />{Array.from({ length: 6 }).map((_, k) => <path key={k} d={`M${1000 + k * 30} 130 Q${1010 + k * 30} ${480 + Math.sin(t + k) * 10} ${1000 + k * 30} 820`} stroke="#9AD0E8" strokeWidth="20" fill="none" opacity="0.6" />)}</>,
    fg: <BlurG s={10}><rect x="1700" y="500" width="300" height="600" rx="20" fill="#8AB0D8" /></BlurG> }),
  musica: (t) => ({ bg: <><Fondo a="#FFD8C8" b="#E8A8C8" id="mu5" /><g transform="translate(960 200)">{Array.from({ length: 5 }).map((_, k) => <rect key={k} x="-640" y={-60 + k * 30} width="1280" height="4" fill={OUT} opacity="0.6" />)}
      {['♪', '♫', '♩', '♬', '♪', '♫'].map((n, k) => <text key={k} x={-560 + k * 220} y={10 + Math.sin(t * 3 + k) * 24} fontFamily={FONT} fontWeight="900" fontSize="90" fill="#5A2A8A">{n}</text>)}</g>
    <rect y="760" width={W} height="320" fill="#8A4A3A" />
    <g transform="translate(560 640)"><rect x="-340" y="-120" width="680" height="240" rx="20" fill="#1A1424" stroke={OUT} strokeWidth="6" />{Array.from({ length: 22 }).map((_, k) => <rect key={k} x={-320 + k * 29} y="20" width="26" height="90" fill="#fff" stroke={OUT} strokeWidth="2" />)}{Array.from({ length: 15 }).map((_, k) => k % 7 === 2 || k % 7 === 6 ? null : <rect key={k} x={-302 + k * 42} y="20" width="18" height="56" fill={OUT} />)}</g>
    <g transform="translate(1400 600) rotate(-12)"><ellipse cx="0" cy="80" rx="120" ry="140" fill="#C8783A" stroke={OUT} strokeWidth="6" /><circle cx="0" cy="80" r="36" fill="#3A2218" /><rect x="-16" y="-340" width="32" height="300" fill="#8A5A30" stroke={OUT} strokeWidth="5" />{Array.from({ length: 4 }).map((_, k) => <path key={k} d={`M${-9 + k * 6} -330 L${-9 + k * 6} 200`} stroke="#E8E0D0" strokeWidth="2" />)}</g>
    <g transform="translate(1720 680)"><ellipse rx="110" ry="40" fill="#E8C8A0" stroke={OUT} strokeWidth="5" /><rect x="-110" y="0" width="220" height="80" fill="#C8584A" stroke={OUT} strokeWidth="5" /></g><Polvo t={t} n={10} /></>,
    fg: <BlurG s={10}><rect x="-60" y="300" width="220" height="800" fill="#3A1E2A" /></BlurG> }),
  conserje: (t) => ({ bg: <><Fondo a="#6A6A5A" b="#3A3A30" id="cj1" /><rect y="780" width={W} height="300" fill="#4A4438" />{Array.from({ length: 8 }).map((_, k) => <rect key={k} x={k * 260} y="780" width="4" height="300" fill="#3A3428" />)}
    <rect x="160" y="200" width="620" height="20" fill="#2A2418" />{Array.from({ length: 10 }).map((_, k) => <g key={k}><rect x={190 + k * 58} y={120 + (k % 3) * 8} width="40" height="80" rx="6" fill={['#4C7CC8', '#E8344A', '#FFD23F', '#7CC07A'][k % 4]} stroke={OUT} strokeWidth="3" /></g>)}
    <g transform="translate(1300 330)"><rect x="-260" y="-160" width="520" height="320" rx="10" fill="#8A6A40" stroke={OUT} strokeWidth="6" />{Array.from({ length: 14 }).map((_, k) => <g key={k} transform={`translate(${-210 + (k % 7) * 70} ${-90 + Math.floor(k / 7) * 130})`}><circle r="8" fill="#C8C0B0" /><path d={`M0 8 L0 ${48 + Math.sin(t * 2 + k) * 2}`} stroke="#E8C858" strokeWidth="8" /><rect x="-10" y="52" width="20" height="14" fill="#E8C858" /></g>)}<text y="150" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="32" fill="#FFE8B0">LLAVES</text></g>
    <g transform="translate(360 640)"><rect x="-40" y="-260" width="16" height="400" fill="#C8A060" transform="rotate(-10)" /><path d="M-90 140 L40 140 L60 200 L-110 200Z" fill="#C8B070" stroke={OUT} strokeWidth="5" /><ellipse cx="160" cy="150" rx="80" ry="50" fill="#4C7CC8" stroke={OUT} strokeWidth="5" /></g>
    <path d="M960 60 L960 180" stroke="#2A2418" strokeWidth="5" /><circle cx="960" cy="200" r="24" fill="#FFE8A0" /><Glow x={960} y={220} r={360} c="#FFE8A0" o={0.45 + 0.1 * Math.sin(t * 7) * Math.sin(t * 3)} /></>,
    fg: <BlurG s={10}><rect x="1720" y="400" width="300" height="700" fill="#2A2418" /></BlurG> }),
  escalera: (t) => ({ bg: <><Fondo a="#E8E0F0" b="#C8C0D8" id="es1" />{Array.from({ length: 9 }).map((_, k) => <rect key={k} x={200 + k * 140} y={920 - k * 90} width="1720" height="90" fill={k % 2 ? '#B8A8C8' : '#A898B8'} stroke={OUT} strokeWidth="4" />)}
    <path d="M140 900 L1400 90" stroke="#5A4A6A" strokeWidth="14" /><path d="M140 820 L1400 10" stroke="#8A7A9A" strokeWidth="8" />{Array.from({ length: 10 }).map((_, k) => <path key={k} d={`M${200 + k * 126} ${862 - k * 81} l0 -80`} stroke="#5A4A6A" strokeWidth="6" />)}
    <g transform="translate(300 260)"><rect x="-120" y="-70" width="240" height="140" rx="10" fill="#3CC07A" stroke={OUT} strokeWidth="6" /><text y="20" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="54" fill="#fff">SALIDA</text><Glow x={0} y={0} r={200} c="#3CC07A" o={0.3 + 0.1 * Math.sin(t * 4)} /></g>
    <g transform="translate(1600 640)"><rect x="-80" y="-80" width="160" height="160" fill="#E8344A" stroke={OUT} strokeWidth="5" /><text y="16" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="36" fill="#fff">2°</text></g></>,
    fg: <BlurG s={10}><rect x="-60" y="0" width="200" height="1080" fill="#5A4A6A" /></BlurG> }),
  neutro: (t) => ({ bg: <Bok a="#FF9AC0" b="#7A3A8A" t={t} light="#FFE0EE" /> }),
};


// ---------- look de cine por lugar ----------
// key = color de la luz principal, d = de dónde viene (-1 izquierda, 1 derecha), amb = color de la sombra, fog = neblina del fondo, sat = saturación
// ---------- v42 · más detalle en los fondos ----------
// Encima de cada lugar: textura de pared y piso, zócalo, sombra de contacto, y objetos con movimiento sutil (reloj que avanza, tubos de luz
// que titilan, afiches que se mecen, vapor, cortinas, pájaros, gente lejana caminando, banderines…). Nada distrae: todo es lento y de bajo contraste.
const RelojP = ({ x, y, r = 46, t }) => <g transform={`translate(${x} ${y})`}><circle r={r + 8} fill="#5A4A5A" stroke={OUT} strokeWidth="5" /><circle r={r} fill="#FFFDF6" />
  {Array.from({ length: 12 }).map((_, k) => <rect key={k} x="-2" y={-r + 4} width="4" height={k % 3 ? 6 : 11} fill={OUT} transform={`rotate(${k * 30})`} />)}
  <rect x="-3" y={-r * 0.5} width="6" height={r * 0.55} rx="3" fill={OUT} transform={`rotate(${120 + t * 0.5})`} /><rect x="-2.5" y={-r * 0.78} width="5" height={r * 0.82} rx="2" fill={OUT} transform={`rotate(${t * 6})`} />
  <rect x="-1" y={-r * 0.86} width="2" height={r * 0.95} fill="#E8344A" transform={`rotate(${Math.floor(t) * 6 + 6 * eio(cl((t % 1) / 0.18))})`} /><circle r="5" fill="#E8344A" /></g>;
const Tubo = ({ x, y, w = 260, t, k = 0, c = '#F4FBFF' }) => { const fl = rnd(Math.floor(t * 9) + k * 13) > 0.97 ? 0.45 : 1; return <g><rect x={x - w / 2} y={y} width={w} height="18" rx="9" fill={c} opacity={0.95 * fl} stroke="#8A90A0" strokeWidth="3" /><Glow x={x} y={y + 30} r={w * 0.9} c={c} o={0.22 * fl} /></g>; };
const Afiche = ({ x, y, w = 120, h = 160, c = '#FF9AC0', t, k = 0, txt = '' }) => <g transform={`translate(${x} ${y}) rotate(${Math.sin(t * 1.3 + k) * 1.6 + (rnd(k) - 0.5) * 6})`}>
  <rect x={-w / 2} y="0" width={w} height={h} fill={c} stroke={OUT} strokeWidth="4" /><rect x={-w / 2 + 12} y={h * 0.55} width={w - 24} height="8" fill={OUT} opacity="0.35" /><rect x={-w / 2 + 12} y={h * 0.68} width={w * 0.5} height="8" fill={OUT} opacity="0.35" />
  {txt ? <text y={h * 0.4} textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize={w * 0.26} fill={OUT}>{txt}</text> : <circle cy={h * 0.3} r={w * 0.18} fill="#fff" opacity="0.7" />}<circle cy="8" r="7" fill="#E8344A" stroke={OUT} strokeWidth="3" /></g>;
const Vapor = ({ x, y, t, k = 0 }) => <g>{[0, 1, 2].map((j) => { const u = (t * 0.45 + j / 3 + k * 0.2) % 1; return <path key={j} d={`M${x} ${y - u * 90} q${10 + 6 * Math.sin(t + j)} -14 0 -28 q-10 -14 0 -28`} stroke="#FFFFFF" strokeWidth={6 * (1 - u) + 1} fill="none" strokeLinecap="round" opacity={0.55 * Math.sin(u * Math.PI)} />; })}</g>;
const Cortina = ({ x, y, h, t, lado = 1, c = '#E86A8A' }) => { const s1 = Math.sin(t * 0.9) * 10, s2 = Math.sin(t * 1.3 + 1) * 14; return <path d={`M${x} ${y} L${x + lado * 90} ${y} Q${x + lado * (70 + s1)} ${y + h * 0.5} ${x + lado * (110 + s2)} ${y + h} L${x} ${y + h}Z`} fill={c} stroke={OUT} strokeWidth="5" opacity="0.95" />; };
const Luces = ({ y = 70, t, n = 16, x0 = 0, x1 = W }) => <g><path d={`M${x0} ${y} Q${(x0 + x1) / 2} ${y + 60} ${x1} ${y}`} stroke="#3A2A3A" strokeWidth="3" fill="none" />{Array.from({ length: n }).map((_, k) => { const u = (k + 0.5) / n, x = x0 + (x1 - x0) * u, yy = y + 60 * 4 * u * (1 - u) * 0.5 + 10, c = ['#FFD23F', '#FF7AC8', '#7CF0A0', '#8FE8FF'][k % 4], o = 0.55 + 0.45 * Math.sin(t * 2.4 + k * 1.3);
  return <g key={k}><circle cx={x} cy={yy} r="7" fill={c} opacity={o} /><Glow x={x} y={yy} r={34} c={c} o={0.35 * o} /></g>; })}</g>;
const Pajaros = ({ t, y = 180, n = 3 }) => <g>{Array.from({ length: n }).map((_, k) => { const x = ((t * (60 + k * 14) + k * 700) % 2400) - 240, yy = y + k * 40 + Math.sin(t * 1.5 + k) * 14, a = Math.sin(t * 9 + k) * 10;
  return <path key={k} d={`M${x - 16} ${yy - a * 0.6} Q${x - 8} ${yy - 8} ${x} ${yy} Q${x + 8} ${yy - 8} ${x + 16} ${yy - a * 0.6}`} stroke="#2A2A3A" strokeWidth="4" fill="none" strokeLinecap="round" />; })}</g>;
const Lejano = ({ t, y, n = 4, s = 0.5, x0 = 0, x1 = W, k0 = 0 }) => <g opacity="0.55" style={{ filter: 'blur(1.5px) saturate(0.6)' }}>{Array.from({ length: n }).map((_, k) => { const d = (k + k0) % 2 ? 1 : -1, sp = 30 + rnd(k + k0) * 30, span = x1 - x0 + 200, x = x0 - 100 + (((d > 0 ? 1 : -1) * t * sp + rnd(k + 3 + k0) * span) % span + span) % span;
  const st = t * 6 + k, by = -Math.abs(Math.sin(st)) * 5 * s, c = ['#5A6A9A', '#9A5A6A', '#5A8A6A', '#8A7A5A'][(k + k0) % 4];
  return <g key={k} transform={`translate(${x} ${y + by}) scale(${s * (d > 0 ? 1 : -1)} ${s})`}><path d={`M-8 0 L${-8 + Math.sin(st) * 10} 46 M8 0 L${8 - Math.sin(st) * 10} 46`} stroke="#2A2A3A" strokeWidth="9" strokeLinecap="round" /><rect x="-20" y="-70" width="40" height="76" rx="16" fill={c} /><circle cy="-94" r="22" fill="#E8C8A8" /><path d="M-22 -100 Q0 -126 22 -100Z" fill="#3A2A2A" /></g>; })}</g>;
const Banderin = ({ x, y, w = 160, h = 220, c = '#E8344A', t, k = 0, txt = '' }) => { const s1 = Math.sin(t * 2 + k) * 8; return <g><rect x={x - w / 2 - 10} y={y - 8} width={w + 20} height="10" fill="#6A5A4A" /><path d={`M${x - w / 2} ${y} L${x + w / 2} ${y} L${x + w / 2 + s1} ${y + h} L${x + s1 * 0.5} ${y + h - 40} L${x - w / 2 + s1} ${y + h}Z`} fill={c} stroke={OUT} strokeWidth="5" />
  {txt && <text x={x + s1 * 0.4} y={y + h * 0.45} textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize={w * 0.3} fill="#fff" stroke={OUT} strokeWidth="5" paintOrder="stroke">{txt}</text>}</g>; };
const Planta = ({ x, y, s = 1, t }) => <g transform={`translate(${x} ${y}) scale(${s})`}><path d="M-34 0 L34 0 L26 70 L-26 70Z" fill="#C8784A" stroke={OUT} strokeWidth="5" transform="translate(0 -70)" />
  {[-50, -20, 10, 40].map((a, j) => <path key={j} d="M0 -70 Q-20 -150 0 -220 Q20 -150 0 -70Z" fill={j % 2 ? '#3E9A58' : '#4EAA66'} stroke={OUT} strokeWidth="4" transform={`rotate(${a + Math.sin(t * 1.1 + j) * 4} 0 -70)`} />)}</g>;
// textura y profundidad: líneas suaves en la pared, zócalo, sombra de contacto donde la pared toca el piso y brillo en el piso
const Textura = ({ fy, t, c = '#000', sheen = '#FFFFFF' }) => fy >= 1075 ? null : <g>
  <g opacity="0.05">{Array.from({ length: 34 }).map((_, k) => <rect key={k} x={k * 58} y="0" width="2" height={fy} fill={c} />)}</g>
  <defs><linearGradient id="ao42" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity="0.22" /></linearGradient>
    <radialGradient id="sh42" cx="50%" cy="0%" r="60%"><stop offset="0" stopColor={sheen} stopOpacity="0.16" /><stop offset="1" stopColor={sheen} stopOpacity="0" /></radialGradient></defs>
  <rect y={fy - 90} width={W} height="90" fill="url(#ao42)" /><rect y={fy - 14} width={W} height="14" fill="#2A1E2A" opacity="0.35" />
  <ellipse cx={960 + Math.sin(t * 0.3) * 60} cy={fy + 10} rx="900" ry={(1080 - fy) * 0.9} fill="url(#sh42)" />
  <g opacity="0.06">{Array.from({ length: 9 }).map((_, k) => <path key={k} d={`M${-200 + k * 300} 1080 L${760 + k * 50} ${fy}`} stroke={c} strokeWidth="3" />)}</g></g>;
const DET = {
  cuarto: (t) => <><Textura fy={820} t={t} /><Cortina x={1180} y={130} h={460} t={t} lado={-1} c="#9A7AD8" /><Cortina x={1700} y={130} h={460} t={t + 1} c="#9A7AD8" /><RelojP x={760} y={220} t={t} /><Luces y={40} t={t} x0={420} x1={1100} n={10} /><Planta x={1000} y={830} s={0.8} t={t} /><Afiche x={560} y={300} w={110} h={150} c="#8FE8FF" t={t} k={2} txt="★" /></>,
  noche: (t) => <><Textura fy={820} t={t} sheen="#8FA8FF" /><Cortina x={1180} y={130} h={460} t={t} lado={-1} c="#4A3A8A" /><Cortina x={1700} y={130} h={460} t={t + 1} c="#4A3A8A" /><Luces y={40} t={t} x0={300} x1={1100} n={12} /><RelojP x={760} y={220} t={t} />
    {(() => { const u = ((t + 2) % 7) / 1.6; if (u > 1) return null; return <path d={`M${-300 + u * 2400} 120 l260 0 l-140 700 l-260 0Z`} fill="#FFF3C8" opacity={0.12 * Math.sin(u * Math.PI)} />; })()}
    <g transform="translate(1000 700)"><rect x="-60" y="0" width="120" height="14" rx="6" fill="#3A3A5A" stroke={OUT} strokeWidth="4" /><path d="M0 0 L-30 -90 L20 -130" stroke="#3A3A5A" strokeWidth="10" fill="none" strokeLinecap="round" /><path d="M0 -150 L60 -120 L40 -90 L-10 -110Z" fill="#FFD23F" stroke={OUT} strokeWidth="4" /><Glow x={40} y={-60} r={200} c="#FFD27A" o={0.4 + 0.03 * Math.sin(t * 5)} /></g>
    <g transform="translate(160 260)">{[0, 1, 2].map((r) => <g key={r}><rect x="0" y={r * 110} width="260" height="10" fill="#3A2E5A" />{Array.from({ length: 8 }).map((_, k) => <rect key={k} x={8 + k * 31} y={r * 110 - 70 + (k * 5 + r * 3) % 20} width="26" height={70 - (k * 5 + r * 3) % 20} fill={['#6A4AA0', '#3A6AA0', '#A04A6A', '#4A8A6A'][(k + r) % 4]} />)}</g>)}</g>
    <g><circle cx="980" cy="690" r="6" fill="#7CF0A0" opacity={Math.sin(t * 3) > 0.6 ? 1 : 0.15} /><Glow x={980} y={690} r={30} c="#7CF0A0" o={Math.sin(t * 3) > 0.6 ? 0.6 : 0} /></g></>,
  aero: (t) => <><Textura fy={800} t={t} /><Tubo x={480} y={40} t={t} k={1} /><Tubo x={1440} y={40} t={t} k={2} /><RelojP x={960} y={60} r={36} t={t} /><Planta x={30} y={800} t={t} /><Lejano t={t} y={640} n={6} s={0.34} /></>,
  mall: (t) => <><Textura fy={800} t={t} /><Tubo x={480} y={40} t={t} k={1} /><Tubo x={1440} y={40} t={t} k={2} />
    <RelojP x={960} y={95} r={42} t={t} /><Planta x={1880} y={800} t={t} /><Planta x={40} y={800} t={t} />
    <Lejano t={t} y={225} n={5} s={0.32} /><Vapor x={300} y={640} t={t} /></>,
  pasillo: (t) => <><Textura fy={800} t={t} /><Tubo x={300} y={40} t={t} k={1} /><Tubo x={960} y={40} t={t} k={2} /><Tubo x={1620} y={40} t={t} k={3} />
    {[[210, '#FF9AC0', 'CLUB'], [770, '#FFD23F', ''], [1330, '#7CF0A0', 'FERIA']].map(([x, c, tx], k) => <Afiche key={k} x={x} y={330} w={100} h={130} c={c} t={t} k={k} txt={tx} />)}
    <RelojP x={1540} y={170} r={40} t={t} /><g transform={`translate(1260 690) scale(0.75) rotate(${Math.sin(t * 1.4) * 3} 0 -40)`}><path d="M-34 -40 Q0 -64 34 -40 L40 60 L-40 60Z" fill="#E8682A" stroke={OUT} strokeWidth="5" /><rect x="-26" y="0" width="52" height="34" rx="6" fill="#C8541A" stroke={OUT} strokeWidth="4" /></g>
    {(() => { const u = (t * 0.22) % 1; return <g transform={`translate(${-100 + u * 2200} ${720 + Math.sin(u * 20) * 30}) rotate(${u * 720})`} opacity={u > 0.02 && u < 0.98 ? 0.9 : 0}><rect x="-30" y="-20" width="60" height="40" fill="#FFFDF6" stroke={OUT} strokeWidth="3" /></g>; })()}</>,
  comedor: (t) => <><Textura fy={760} t={t} /><RelojP x={900} y={210} t={t} />
    {[420, 1500].map((x, k) => { const a = Math.sin(t * 1.1 + k) * 4; return <g key={k} transform={`rotate(${a} ${x} 0)`}><rect x={x - 2} y="0" width="4" height="60" fill="#3A2A2A" /><path d={`M${x - 60} 100 Q${x} 40 ${x + 60} 100Z`} fill="#E8682A" stroke={OUT} strokeWidth="5" /><Glow x={x} y={120} r={170} c="#FFE2A0" o={0.35} /></g>; })}
    <Vapor x={270} y={650} t={t} /><Vapor x={1170} y={650} t={t} k={1} /><Vapor x={1520} y={655} t={t} k={2} />
    <svg x="1060" y="110" width="700" height="360" viewBox="1060 110 700 360"><Lejano t={t} y={430} n={4} s={0.5} x0={1060} x1={1760} /></svg></>,
  patio: (t) => <><Pajaros t={t} y={170} n={4} /><Lejano t={t} y={690} n={5} s={0.42} />
    <g transform="translate(1800 700)"><rect x="-5" y="-420" width="10" height="420" fill="#8A8A9A" stroke={OUT} strokeWidth="3" /><path d={`M5 -410 Q60 ${-420 + Math.sin(t * 3) * 10} 120 ${-405 + Math.sin(t * 3 + 1) * 12} L120 ${-335 + Math.sin(t * 3 + 1) * 12} Q60 ${-350 + Math.sin(t * 3) * 10} 5 -340Z`} fill="#FFD23F" stroke={OUT} strokeWidth="4" /></g>
    {Array.from({ length: 26 }).map((_, k) => <path key={k} d={`M${k * 76 + 20} 712 q${4 + Math.sin(t * 2 + k) * 6} -26 ${10 + Math.sin(t * 2 + k) * 8} -40`} stroke="#4E9A3E" strokeWidth="5" fill="none" strokeLinecap="round" />)}
    {[0, 1].map((k) => { const x = 400 + k * 900 + Math.sin(t * 0.7 + k * 3) * 160, y = 520 + Math.sin(t * 1.7 + k) * 60, a = Math.abs(Math.sin(t * 14 + k)); return <g key={k} transform={`translate(${x} ${y})`}><ellipse cx="-9" cy="0" rx={10 * a + 2} ry="12" fill="#FF9AE8" /><ellipse cx="9" cy="0" rx={10 * a + 2} ry="12" fill="#FF9AE8" /></g>; })}</>,
  biblio: (t) => <><Textura fy={820} t={t} c="#000" sheen="#FFE2A0" /><RelojP x={1760} y={100} r={38} t={t} />
    <g transform="translate(640 760)"><rect x="-30" y="-50" width="60" height="50" rx="8" fill="#FFFDF6" stroke={OUT} strokeWidth="4" /><path d="M30 -40 q20 10 0 30" stroke={OUT} strokeWidth="5" fill="none" /></g><Vapor x={640} y={705} t={t} />
    {[0, 1, 2].map((k) => <rect key={k} x={900 + k * 4} y={738 - k * 22} width="150" height="22" rx="4" fill={['#C8584A', '#4C7CC8', '#E8A23A'][k]} stroke={OUT} strokeWidth="3" transform={`rotate(${(k - 1) * 3} 975 ${738 - k * 22})`} />)}
    {(() => { const u = cl(((t * 0.3) % 1) / 0.35); return <g transform="translate(1180 740)"><rect x="-80" y="-10" width="160" height="12" fill="#E8D2A8" stroke={OUT} strokeWidth="3" /><path d={`M0 -6 Q${-40 * Math.cos(u * Math.PI)} ${-40 * Math.sin(u * Math.PI)} ${-80 * Math.cos(u * Math.PI)} ${-6 - 8 * Math.sin(u * Math.PI)}`} stroke={OUT} strokeWidth="3" fill="#FFFDF6" /></g>; })()}</>,
  gimnasio: (t) => <><Textura fy={740} t={t} sheen="#FFF6D8" />
    {[[560, '#E8344A', 'FINAL'], [1820, '#4C7CC8', ''], [90, '#FFD23F', '']].map(([x, c, tx], k) => <Banderin key={k} x={x} y={230} w={120} h={170} c={c} t={t} k={k} txt={tx} />)}
    <g opacity="0.85">{Array.from({ length: 18 }).map((_, k) => { const r = k % 3, x = 40 + (k % 6) * 125 + r * 30, y = 440 + r * 80, up = rnd(Math.floor(t * 0.8) + k * 3) > 0.8; const by = Math.abs(Math.sin(t * 3 + k)) * -6;
      return <g key={k} transform={`translate(${x} ${y + by})`}><rect x="-22" y="-10" width="44" height="40" rx="12" fill={['#5A6A9A', '#9A5A6A', '#5A8A6A'][k % 3]} /><circle cy="-28" r="17" fill="#E8C8A8" />{up && <path d="M14 -10 L28 -50" stroke="#E8C8A8" strokeWidth="9" strokeLinecap="round" />}</g>; })}</g>
    {(() => { const u = (t * 0.18) % 1; return <circle cx={-80 + u * 2100} cy={1000 - Math.abs(Math.sin(u * 28)) * 30} r="26" fill="#E8682A" stroke={OUT} strokeWidth="4" />; })()}
    <Tubo x={480} y={20} w={300} t={t} k={4} c="#FFF6D8" /><Tubo x={1440} y={20} w={300} t={t} k={5} c="#FFF6D8" /></>,
  azotea: (t) => <><Pajaros t={t} y={420} n={2} />
    {(() => { const u = (t * 0.05) % 1, x = -100 + u * 2200, y = 160 - u * 60; return <g><rect x={x - 26} y={y - 4} width="52" height="8" rx="4" fill="#2A1E48" /><circle cx={x + 26} cy={y} r="4" fill={Math.sin(t * 5) > 0.3 ? '#FF4F5E' : '#2A1E48'} /></g>; })()}
    {(() => { const u = ((t + 3) % 9) / 0.7; if (u > 1) return null; return <path d={`M${1500 - u * 420} ${80 + u * 160} l120 -46`} stroke="#FFFFFF" strokeWidth="4" strokeLinecap="round" opacity={Math.sin(u * Math.PI)} />; })()}
    <circle cx="1650" cy="300" r="7" fill="#FF4F5E" opacity={Math.sin(t * 2.4) > 0 ? 1 : 0.2} /><Glow x={1650} y={300} r={40} c="#FF4F5E" o={Math.sin(t * 2.4) > 0 ? 0.6 : 0} /><Vapor x={300} y={510} t={t} /></>,
  fiesta: (t) => <><Textura fy={800} t={t} c="#000" sheen="#FF9AE8" />
    <g transform="translate(960 70)"><rect x="-2" y="-70" width="4" height="40" fill="#8A8A9A" /><circle r="44" fill="#C8C8E0" stroke={OUT} strokeWidth="4" />{Array.from({ length: 12 }).map((_, k) => <rect key={k} x={-40 + (k % 4) * 20} y={-30 + Math.floor(k / 4) * 20} width="16" height="16" fill={(k + Math.floor(t * 6)) % 3 ? '#E8E8F8' : '#FFFFFF'} opacity="0.8" />)}</g>
    <g style={{ mixBlendMode: 'screen' }}>{Array.from({ length: 18 }).map((_, k) => { const a = k / 18 * Math.PI * 2 + t * 0.6, x = 960 + Math.cos(a) * (500 + (k % 3) * 220), y = 380 + Math.sin(a) * 260; return <circle key={k} cx={x} cy={y} r={10 + (k % 3) * 4} fill={['#FFD23F', '#FF4F7B', '#38E8FF'][k % 3]} opacity="0.35" />; })}</g>
    {[[200, '#FF4F7B'], [340, '#FFD23F'], [1640, '#38E8FF'], [1780, '#7CF0A0']].map(([x, c], k) => { const y = 470 + Math.sin(t * 1.3 + k) * 14; return <g key={k}><path d={`M${x} ${y + 60} q${Math.sin(t + k) * 12} 60 0 240`} stroke="#E8E8F8" strokeWidth="2" fill="none" /><ellipse cx={x} cy={y} rx="46" ry="58" fill={c} stroke={OUT} strokeWidth="4" /><ellipse cx={x - 14} cy={y - 20} rx="10" ry="16" fill="#fff" opacity="0.5" /></g>; })}
    <g transform={`translate(0 ${Math.abs(Math.sin(t * 4)) * -6})`}><Lejano t={t * 0.4} y={770} n={6} s={0.5} k0={3} /></g></>,
  balcon: (t) => <><circle cx="1500" cy="170" r="70" fill="#FFF6D8" /><Glow x={1500} y={170} r={420} c="#FFF6D8" o={0.45} /><Luces y={520} t={t} n={22} /><Glow x={960} y={600} r={900} c="#FFD27A" o={0.12} /><Pajaros t={t} y={380} n={2} />{(() => { const u = ((t + 5) % 8) / 0.7; if (u > 1) return null; return <path d={`M${300 + u * 420} ${90 + u * 150} l-120 -46`} stroke="#FFFFFF" strokeWidth="4" strokeLinecap="round" opacity={Math.sin(u * Math.PI)} />; })()}
    {Array.from({ length: 14 }).map((_, k) => <circle key={k} cx={80 + k * 135} cy={600 + (k % 3) * 18} r="5" fill="#FFD27A" opacity={0.4 + 0.5 * Math.abs(Math.sin(t * 0.9 + k * 2))} />)}<Planta x={1780} y={740} s={0.8} t={t} /></>,
  cocina: (t) => <><Textura fy={760} t={t} /><RelojP x={1500} y={170} t={t} /><Vapor x={520} y={620} t={t} /><Vapor x={560} y={630} t={t} k={1} />
    {[[1180, '#FF4F7B'], [1240, '#FFD23F'], [1210, '#7CF0A0']].map(([x, c], k) => <circle key={k} cx={x} cy={360 + k * 60} r="14" fill={c} stroke={OUT} strokeWidth="3" transform={`rotate(${Math.sin(t + k) * 6} ${x} ${360 + k * 60})`} />)}<Planta x={160} y={760} s={0.8} t={t} /></>,
  salon: (t) => <><Textura fy={800} t={t} /><RelojP x={1500} y={180} t={t} /><Tubo x={500} y={30} t={t} k={6} /><Tubo x={1300} y={30} t={t} k={7} /><Afiche x={260} y={260} c="#8FE8FF" t={t} k={4} txt="A+" /><Planta x={1800} y={800} s={0.9} t={t} /></>,
  escalera: (t) => <><Textura fy={900} t={t} /><Tubo x={960} y={30} t={t} k={8} /><Afiche x={400} y={280} c="#FFD23F" t={t} k={5} txt="!" /></>,
  neutro: (t) => <g><g opacity="0.12">{Array.from({ length: 20 }).map((_, k) => <g key={k}>{Array.from({ length: 11 }).map((_, j) => <circle key={j} cx={k * 100 + 50} cy={j * 100 + 40} r="4" fill="#FFFFFF" />)}</g>)}</g>
    <path d={`M${760 + Math.sin(t * 0.4) * 40} -20 L${1160 + Math.sin(t * 0.4) * 40} -20 L1500 1080 L420 1080Z`} fill="#FFF3F8" opacity={0.1 + 0.02 * Math.sin(t * 1.3)} /><ellipse cx="960" cy="1040" rx="620" ry="90" fill="#FFF3F8" opacity="0.14" />
    {Array.from({ length: 16 }).map((_, k) => { const g = ['?', '★', '!', '∑', '✎', '÷', '◎', 'π'][k % 8], x = 560 + rnd(k + 11) * 800, y = 170 + rnd(k + 23) * 600, dx = Math.sin(t * 0.5 + k) * 10, dy = Math.sin(t * 0.7 + k * 2) * 8;
      return <text key={k} x={x + dx} y={y + dy} textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize={26 + (k % 3) * 8} fill="#FFFFFF" opacity="0.4" stroke="#5A2A6A" strokeWidth="2" paintOrder="stroke" transform={`rotate(${Math.sin(t * 0.6 + k) * 12} ${x + dx} ${y + dy})`}>{g}</text>; })}
    <rect y="880" width={W} height="200" fill="#5A2A6A" opacity="0.55" /><ellipse cx="960" cy="960" rx={360 + 10 * Math.sin(t)} ry="70" fill="#FFF3F8" opacity="0.22" /><g opacity="0.15">{Array.from({ length: 13 }).map((_, k) => <path key={k} d={`M${k * 160} 1080 L${960 + (k - 6) * 40} 880`} stroke="#FFFFFF" strokeWidth="2" />)}</g>
    <g opacity="0.5">{Array.from({ length: 12 }).map((_, k) => { const x = (rnd(k) * W + t * (10 + k * 2)) % W, y = 100 + rnd(k + 4) * 880 + Math.sin(t * 0.5 + k) * 30; return <circle key={k} cx={x} cy={y} r={20 + (k % 4) * 14} fill="#FFFFFF" opacity="0.07" />; })}</g></g>,
};
const PISO0 = { metro: 820, cocina: 760, calle: 760, entrada: 920, londres: 760, refugio: 760, bletchley: 760, museo: 780, museo2: 800, bunker: 800, super: 800, cajas: 800, balcon: 740, fiesta: 800, lab: 760, enfermeria: 780, musica: 760, conserje: 780 };
const DET_GEN = (t, fy) => <><Textura fy={fy} t={t} /><Tubo x={960} y={30} t={t} k={9} /></>;
Object.keys(SETS).forEach((k) => { const f = SETS[k]; SETS[k] = (t) => { const r = f(t); return { ...r, bg: <>{r.bg}{(DET[k] ? DET[k](t) : DET_GEN(t, PISO0[k] || 800))}</> }; }; });
const LOOK = {
  cuarto: { key: '#FFD9A8', d: 1, amb: '#4A2E6A', fog: '#E8D8FF', sat: 0.95 }, noche: { key: '#9AB8FF', d: 1, amb: '#101434', fog: '#34448A', sat: 0.85 },
  cocina: { key: '#FFD08A', d: 1, amb: '#6A3A1A', fog: '#FFE8C0', sat: 0.92 }, calle: { key: '#FFE2B0', d: -1, amb: '#2E3E62', fog: '#FFF0D8', sat: 0.92 },
  entrada: { key: '#FFDCA0', d: -1, amb: '#3E2E52', fog: '#FFF0D8', sat: 0.92 }, salon: { key: '#FFE0A8', d: 1, amb: '#4A3020', fog: '#FFF0D0', sat: 0.92 },
  aero: { key: '#FFFFFF', d: -1, amb: '#2A3A5A', fog: '#E8F0FA', sat: 0.95 }, mall: { key: '#FFF4E0', d: 1, amb: '#3A2E5A', fog: '#F0ECFF', sat: 0.95 }, pasillo: { key: '#EAF2FF', d: -1, amb: '#22325A', fog: '#D8E0F0', sat: 0.88 }, comedor: { key: '#FFD8A8', d: 1, amb: '#5A2E1E', fog: '#FFE8D0', sat: 0.92 },
  patio: { key: '#FFF0C0', d: -1, amb: '#1E4A30', fog: '#E8F8FF', sat: 0.95 }, biblio: { key: '#FFC870', d: 1, amb: '#1E0E04', fog: '#6A4A2A', sat: 0.88 },
  gimnasio: { key: '#FFE6B0', d: -1, amb: '#4A2A10', fog: '#FFE8C8', sat: 0.92 }, azotea: { key: '#FF9A7A', d: -1, amb: '#1E1040', fog: '#E8708A', sat: 0.92 },
  lab: { key: '#E0FFF6', d: 1, amb: '#103A3A', fog: '#D8F0EC', sat: 0.9 }, enfermeria: { key: '#F4FAFF', d: -1, amb: '#2A3A5A', fog: '#E8F0FA', sat: 0.88 },
  musica: { key: '#FFD0B8', d: 1, amb: '#4A1A3A', fog: '#FFD8C8', sat: 0.92 }, conserje: { key: '#FFE08A', d: 1, amb: '#14100A', fog: '#5A5040', sat: 0.85 },
  escalera: { key: '#F0E8FF', d: -1, amb: '#2A1E4A', fog: '#E8E0F0', sat: 0.9 }, fiesta: { key: '#FF8AD0', d: 1, amb: '#140626', fog: '#6A2E8A', sat: 0.95 },
  balcon: { key: '#C8D8FF', d: 1, amb: '#0A0826', fog: '#3A2A6A', sat: 0.88 }, londres: { key: '#FFE8C8', d: -1, amb: '#2A3040', fog: '#D8D0C0', sat: 0.82 },
};
const lookOf = (lugar, nite) => { const L = LOOK[lugar] || { key: '#FFE8C8', d: -1, amb: '#3A2A4A', fog: '#F0E8F8', sat: 0.92 };
  return nite ? { key: '#B8C8FF', d: L.d, amb: '#080C30', fog: '#22306A', sat: 0.78, nite: true } : L; };
// Luz sobre el personaje: sombra propia del lado contrario a la luz + borde de luz del lado de la luz + tinte ambiente. sil = silueta a contraluz.
let LID = 0;
const Lit = ({ L, s, sil = false, dim = 1, children }) => { const id = React.useMemo(() => `lit${LID++}`, []); const d = L.d || -1, dx = 30 * s * d, b = Math.max(1.2, 2.6 * s);
  return <g><defs><filter id={id} x="-25%" y="-25%" width="150%" height="150%" colorInterpolationFilters="sRGB">
    {sil ? <><feFlood floodColor="#0B0716" /><feComposite in2="SourceAlpha" operator="in" result="base" /></> : <><feFlood floodColor={L.amb} floodOpacity={L.nite ? 0.42 : 0.14} result="af" /><feComposite in="af" in2="SourceAlpha" operator="in" result="am" /><feBlend in="SourceGraphic" in2="am" mode="multiply" result="base" /></>}
    <feOffset in="SourceAlpha" dx={dx} dy={-8 * s} result="o1" /><feComposite in="SourceAlpha" in2="o1" operator="out" result="sh0" /><feGaussianBlur in="sh0" stdDeviation={b} result="sh" />
    <feFlood floodColor={L.amb} floodOpacity={sil ? 0 : 0.45 * dim} /><feComposite in2="sh" operator="in" result="shc" />
    <feOffset in="SourceAlpha" dx={-dx * (sil ? 0.3 : 0.38)} dy={3 * s} result="o2" /><feComposite in="SourceAlpha" in2="o2" operator="out" result="rm0" /><feGaussianBlur in="rm0" stdDeviation={b * 0.55} result="rm" />
    <feFlood floodColor={L.key} floodOpacity={sil ? 1 : 0.9} /><feComposite in2="rm" operator="in" result="rmc" />
    <feMerge><feMergeNode in="base" /><feMergeNode in="shc" /><feMergeNode in="rmc" /></feMerge></filter></defs>
    <g filter={`url(#${id})`}>{children}</g></g>; };
// Luz del lugar sobre el fondo (antes de los personajes): resplandor de la luz principal, rayos y neblina de profundidad.
const LookBg = ({ L, t, sil }) => { const kx = L.d < 0 ? 140 : 1780; return <g>
  <defs><linearGradient id="fogG" x1="0" y1="0" x2="0" y2="1"><stop offset="0.25" stopColor={L.fog} stopOpacity="0" /><stop offset="0.72" stopColor={L.fog} stopOpacity={L.nite ? 0.16 : 0.18} /><stop offset="1" stopColor={L.fog} stopOpacity="0.05" /></linearGradient></defs>
  <rect width={W} height={H} fill="url(#fogG)" />
  {L.nite && <rect width={W} height={H} fill="#080C30" opacity="0.5" />}
  <Glow x={kx} y={160} r={sil ? 1100 : 900} c={L.key} o={sil ? 0.85 : 0.42} />
  <g style={{ mixBlendMode: 'screen' }} opacity={L.nite ? 0.5 : 1}><Rayos x={L.d < 0 ? -200 : 1100} y={-40} t={t} c={L.key} o={0.09} /></g>
  {sil && <Glow x={960} y={560} r={700} c={L.key} o={0.9} />}
</g>; };
// Corrección de color final (después de los personajes)
const LookTop = ({ L }) => <g><rect width={W} height={H} fill={L.amb} opacity={L.nite ? 0.22 : 0.17} style={{ mixBlendMode: 'multiply' }} /><rect width={W} height={H} fill={L.key} opacity="0.1" style={{ mixBlendMode: 'soft-light' }} /></g>;
const Bars = ({ k = 1 }) => <g><rect width={W} height={130 * k} fill="#05030A" /><rect y={H - 130 * k} width={W} height={130 * k} fill="#05030A" /></g>;
const ShadowF = ({ x, y, s }) => <ellipse cx={x} cy={y} rx={190 * s} ry={30 * s} fill="#0B0716" opacity="0.32" />;

// ---------- personajes ----------
// ---------- movimiento natural (desde v40) ----------
// En vez de ondas seno constantes (se ven robóticas): poses que se SOSTIENEN y luego pasan a la siguiente con aceleración y frenado,
// respiración lenta, parpadeo con ritmo irregular y gestos (cabeceo, giro de cabeza, hombros) en las palabras acentuadas del audio.
const eio = (u) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2);
const hold = (t, seed, per = 2.4, hp = 0.4) => { const n = Math.floor(t / per), u = t / per - n;
  const a = rnd(n * 7.3 + seed) * 2 - 1, b = rnd((n + 1) * 7.3 + seed) * 2 - 1; return a + (b - a) * eio(cl((u - hp) / (1 - hp))); };
const parpadeo = (t, seed) => { const per = 3.0 + rnd(seed) * 1.8, tt = t + seed * 1.37, n = Math.floor(tt / per), u = tt - n * per;
  const one = (v) => (v < 0 ? 0 : v < 0.07 ? v / 0.07 : v < 0.2 ? 1 - (v - 0.07) / 0.13 : 0);
  return Math.max(one(u - 0.4), rnd(n + seed * 3) > 0.8 ? one(u - 0.7) : 0); };
const TALK = { words: [], ts: 0, who: null };   // lo llena Scene antes de dibujar cada plano
const enfasis = (ts) => { let e = 0; for (const w of TALK.words) { const d = ts - w[1]; if (d < -0.1) break; if (d > 0.7) continue;
  const peso = Math.min(1, w[0].replace(/[^0-9A-Za-zÁÉÍÓÚáéíóúÑñ]/g, '').length / 7) + (/[!?¡¿…]/.test(w[0]) ? 0.4 : 0);
  e = Math.max(e, peso * (d < 0 ? 0 : d < 0.09 ? eio(d / 0.09) : Math.exp(-(d - 0.09) / 0.24))); } return Math.min(1, e); };
const boca = (ts) => { const Wd = TALK.words; for (let i = 0; i < Wd.length; i++) { const a = Wd[i][1]; if (a > ts) break;
    const e = i + 1 < Wd.length ? Math.min(Wd[i + 1][1], a + 0.6) : a + 0.45; if (ts >= e) continue;
    const syl = Math.max(1, (Wd[i][0].toLowerCase().match(/[aeiouáéíóúü]+/g) || []).length), v = Math.abs(Math.sin(Math.PI * syl * (ts - a) / (e - a)));
    return v > 0.66 ? 1 : v > 0.25 ? 0.5 : 0.12; } return 0; };
const EYE = /<clipPath id="(ce[^"]+)"><ellipse cx="([-\d.]+)" cy="([-\d.]+)" rx="([\d.]+)" ry="([\d.]+)"\/><\/clipPath>([\s\S]*?)<g clip-path="url\(#\1\)">([\s\S]*?)<\/g>/g;
const PIEL = {};   // color de piel de cada personaje (tono medio de su degradado), para el párpado
const pielOf = (hb, k) => PIEL[k] || (PIEL[k] = ((hb.match(/id="skA_[^"]+"[^>]*>[\s\S]*?<stop offset="0\.65" stop-color="([^"]+)"/) || [])[1] || '#F2EFF8'));
const conParpadeo = (hb, k, b) => b < 0.05 ? hb : hb.replace(EYE, (m, id, cx, cy, rx, ry, mid, inner) => { cx = +cx; cy = +cy; rx = +rx; ry = +ry;
  const piel = pielOf(hb, k), top = cy - ry - 4, h = (2 * ry + 8) * b, yb = cy - ry + 1.4 * ry * b;
  // párpado que baja dentro del ojo; al cerrarse del todo tapa también el contorno y queda solo la línea curva de las pestañas
  const tapa = b > 0.55 ? `<ellipse cx="${cx}" cy="${cy}" rx="${rx + 5}" ry="${ry + 5}" fill="${piel}" opacity="${Math.min(1, (b - 0.55) / 0.35)}"/>` : '';
  return `<clipPath id="${id}"><ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}"/></clipPath>${mid}<g clip-path="url(#${id})">${inner}`
    + `<rect x="${cx - rx - 5}" y="${top}" width="${2 * rx + 10}" height="${h}" fill="${piel}"/></g>${tapa}`
    + `<path d="M${cx - rx - 2} ${yb - ry * 0.12 * b} Q${cx} ${yb + ry * 0.38 * b} ${cx + rx + 2} ${yb - ry * 0.12 * b}" stroke="#1A1424" stroke-width="${5 + 2 * b}" stroke-linecap="round" fill="none"/>`; });
// v42 · gestos solos: cada ~1,4 s el personaje puede cambiar de pose según lo que pasa (señala en las palabras fuertes cuando habla,
// mano en el mentón si piensa, brazos cruzados o manos abiertas mientras escucha). Las poses del guion (!pose) mandan siempre.
const GW = 1.4;
const gestoN = (c, k, exp, sd, n, who) => { const a = n * GW, b = a + GW; let fuerte = 0, hay = false;
  for (const w of TALK.words) { if (w[1] < a) continue; if (w[1] >= b) break; hay = true; const L = w[0].replace(/[^0-9A-Za-zÁÉÍÓÚáéíóúÑñ]/g, '').length; fuerte = Math.max(fuerte, (L >= 7 ? 1 : L >= 5 ? 0.6 : 0.2) + (/[!?¡¿]/.test(w[0]) ? 0.5 : 0)); }
  const r = rnd(n * 3.1 + sd * 7.7), manos = c.b.manos ? 'manos' : null;
  if (/pensando/.test(exp)) return r > 0.35 ? 'menton' : 'normal';
  if (/llorando|asustado|riendo|triste|preocupado|sonrojado/.test(exp)) return /triste|preocupado/.test(exp) && r > 0.8 ? 'cruzado' : 'normal';
  if (who === k) { if (fuerte >= 1 && r > 0.3) return r > 0.65 && manos ? manos : 'senala'; if (fuerte >= 0.6 && r > 0.55 && manos) return manos; return 'normal'; }
  if (who) return r > 0.74 && /normal|picaro|decidido|enojado|sonrisa/.test(exp) ? 'cruzado' : r < 0.12 ? 'menton' : 'normal';
  // narrador: gestos suaves y menos seguidos
  if (hay && fuerte >= 1 && r > 0.7 && manos) return manos; return r < 0.1 ? 'cruzado' : r > 0.93 ? 'menton' : 'normal'; };
const Char = ({ k, exp = 'normal', pose = 'normal', x, y, s, t, ph = 0, flip = false, inv = false, face = 0, walk = null, auto = false }) => {
  const c = CH[k] || CH.X; const sd = ph * 3.7 + k.charCodeAt(0) * 0.61;
  let popS = 0;
  if (auto && pose === 'normal' && !inv && c.b.senala) { const n = Math.floor(TALK.ts / GW), u = TALK.ts - n * GW;
    const p1 = gestoN(c, k, exp, sd, n, TALK.who), p0 = gestoN(c, k, exp, sd, n - 1, TALK.who); pose = p1;
    if (p1 !== p0 && u < 0.2) popS = 1 - eio(u / 0.2); }
  const habla = TALK.who === k ? 1 : TALK.who ? 0.3 : 0.55;           // quien habla gesticula más; los demás reaccionan poco
  const em = enfasis(TALK.ts) * habla;
  const tg = TALK.ts + ph * 0.37 + (TALK.ts ? 0 : t);   // tiempo de la escena: el parpadeo y las poses siguen entre cortes (los planos duran ~2 s)
  const br = Math.sin(tg * 2 * Math.PI / 3.8 + ph);                       // respiración ~16 por minuto
  // Guía de las referencias del usuario: el cuerpo casi quieto, la actuación en la CARA (párpados, boca que habla) y gestos en las palabras clave.
  const sway = hold(tg, sd, 2.8, 0.45) * 4;                               // cambio de peso, se sostiene y se mueve suave
  const rot = hold(tg + 0.5, sd + 11, 3.4, 0.5) * 1.0 - em * 1.0;         // hombros
  let hRot = hold(tg + 0.2, sd + 23, 2.2, 0.38) * 3 + em * 2.4 * (rnd(Math.floor(TALK.ts * 2) + sd) > 0.5 ? 1 : -1);
  let hx = hold(tg + 1.1, sd + 31, 3.0, 0.4) * 2.5, nod = em * 6;        // cabeceo en la palabra acentuada
  // párpados a media asta por momentos (mirada de "ajá", de duda o de cansancio), como en las referencias
  // v42 · el que escucha mira a quien habla (cabeza y hombros hacia ese lado) y de vez en cuando mira alrededor; asiente en las palabras fuertes
  const mira = auto ? hold(tg + 3.3, sd + 57, 3.6, 0.55) : 0;
  if (auto) { const oye = TALK.who && TALK.who !== k; hRot += face * (oye ? 6 : 2) + mira * (oye ? 3 : 7); hx += face * (oye ? 7 : 2) + mira * 6;
    if (oye) nod += enfasis(TALK.ts) * 4; }
  const medio = /normal|picaro|pensando|decidido|enojado|triste|preocupado/.test(exp) ? 0.34 * eio(cl((hold(tg, sd + 41, 2.6, 0.5) - 0.35) / 0.3)) : 0;
  const b = exp === 'riendo' ? 0 : Math.max(medio, parpadeo(tg, sd));
  const hb = conParpadeo(c.h[exp] || c.h.normal, k, b), bb = c.b[pose] || c.b.normal;
  // boca que habla: solo el personaje que tiene la línea; 3 formas (casi cerrada, media, abierta) por sílaba
  const m = TALK.who === k && !/sorprendido|riendo|asustado|llorando/.test(exp) ? boca(TALK.ts) : 0;
  const my = /^(X|H|MT|T|K)$/.test(k) ? 79 : 88, mw = 13 + 6 * m, mh = 3 + 22 * m;
  const mouth = m > 0 ? <g><ellipse cx="0" cy={my} rx="31" ry="15" fill={pielOf(hb, k)} />
    <path d={`M${-mw} ${my - 2} Q0 ${my - 7} ${mw} ${my - 2} Q${mw * 1.05} ${my + mh} 0 ${my + mh + 2} Q${-mw * 1.05} ${my + mh} ${-mw} ${my - 2}Z`} fill="#5A1A2A" stroke="#1A1424" strokeWidth="5" strokeLinejoin="round" />
    {m > 0.9 ? <ellipse cx="0" cy={my + mh - 4} rx={mw * 0.55} ry="5" fill="#FF7E93" /> : null}</g> : null;
  const sc = s * (k === 'H' ? 0.82 : k === 'P' ? 0.75 : 1);
  // v42 · caminar como recorte de papel: rebote en cada paso y balanceo; al cambiar de pose, un pequeño apretón (squash) que lo hace fluido
  const wb = walk ? -Math.abs(Math.sin(walk.ph)) * 16 * walk.on : 0, wr = walk ? Math.sin(walk.ph) * 3.2 * walk.on : 0;
  const lean = auto ? face * 1.6 : 0;
  const body = <g transform={`translate(${x + sway * s} ${y - em * 2 * s + wb * s}) scale(${flip ? -sc : sc} ${sc}) rotate(${rot + wr + lean} 0 830)`}>
    <g transform={`translate(0 830) scale(${(1 + 0.004 * br) * (1 + 0.025 * popS)} ${(1 + 0.006 * br) * (1 - 0.04 * popS)}) translate(0 -830)`}><Raw html={bb} /></g>
    <g transform={`translate(${hx} ${-40 - br * 4.5 + nod}) rotate(${hRot} 0 60)`}><Raw html={hb} />{mouth}</g></g>;
  if (!inv) return body;
  return <g><g opacity={0.26 + 0.06 * Math.sin(t * 3 + ph)} style={{ filter: 'drop-shadow(0 0 10px #8FE8FF) drop-shadow(0 0 3px #FFFFFF)' }}>{body}</g>
    {Array.from({ length: 9 }).map((_, j) => { const u = (t * 0.6 + j / 9) % 1; return <circle key={j} cx={x + Math.sin(j * 2.3 + t) * 140 * s * 1.4} cy={y + (-120 + u * 900) * s} r={5 + (j % 3) * 3} fill="#CFF6FF" opacity={Math.sin(u * Math.PI) * 0.9} />; })}</g>;
};
const HEART = 'M0 36 C-60 -10 -48 -70 0 -44 C48 -70 60 -10 0 36Z';
const Corazon = ({ x, y, val, t, s = 1 }) => {
  const k = pop(t, 0.2); if (k <= 0) return null;
  let txt = val, col = '#FF4F7B', shake = 0;
  if (val === '?' || val === '?!') { txt = '???'; col = '#8A7AA8'; shake = Math.sin(t * 40) * 3 * (Math.sin(t * 7) > 0.6 ? 1 : 0);
    if (val === '?!' && t > 1.1 && t < 1.35) { txt = `${Math.floor(rnd(Math.floor(t * 30)) * 99)}%`; col = '#FF4F7B'; } }
  else if (val === '+') { txt = '↑'; col = '#3CC07A'; }
  else if (val === 'glitch') { const g = t < 1.6; txt = g ? `${Math.floor(rnd(Math.floor(t * 24)) * 99)}%` : '♥'; col = g ? '#B04FFF' : '#FF4F7B'; shake = g ? (rnd(Math.floor(t * 30)) - 0.5) * 14 : 0; }
  else { const n = Number(val); txt = `${Math.round(n * eo((t - 0.2) / 0.9))}%`; }
  const pulse = 1 + 0.05 * Math.sin(t * 6);
  return <g transform={`translate(${x + shake} ${y + Math.sin(t * 2.4) * 8}) scale(${k * s * pulse})`}>
    <Glow x={0} y={0} r={150} c={col} o={0.45} /><path d={HEART} transform="scale(1.9)" fill={col} stroke={OUT} strokeWidth="3.5" /><path d="M-40 -60 q-22 10 -24 40" stroke="#fff" strokeWidth="9" fill="none" strokeLinecap="round" opacity="0.6" />
    <text x="0" y="12" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize={txt.length > 3 ? 46 : 54} fill="#fff" stroke={OUT} strokeWidth="5" paintOrder="stroke">{txt}</text></g>;
};

// ---------- gestos y neón (v34) ----------
const Bang = ({ x, y, s = 1, t = 0 }) => { const k = pop(t, 0.12); if (k <= 0) return null; return <g transform={`translate(${x} ${y + Math.sin(t * 9) * 4}) scale(${s * k}) rotate(-12)`}>{[0, 70].map((dx, j) => <g key={j} transform={`translate(${dx} ${j * -14})`}><path d="M-18 -110 L18 -110 L10 10 L-10 10Z" fill="#FF3B3B" stroke={OUT} strokeWidth="9" strokeLinejoin="round" /><circle cx="0" cy="44" r="17" fill="#FF3B3B" stroke={OUT} strokeWidth="9" /></g>)}
  {[-60, -30, 200, 230].map((a, j) => <path key={j} d={`M${Math.cos(a * Math.PI / 180) * 150 + 35} ${Math.sin(a * Math.PI / 180) * 150 - 40} l${Math.cos(a * Math.PI / 180) * 50} ${Math.sin(a * Math.PI / 180) * 50}`} stroke="#fff" strokeWidth="10" strokeLinecap="round" />)}</g>; };
// v41 · etiqueta de neón sobre la cabeza: 'et:X=100 IQ#v' (v verde, r rojo, a azul, d dorado, m magenta). Entra con pop + parpadeo de neón y flota.
const NEON = { v: '#5CFF9A', r: '#FF4F5E', a: '#5CE8FF', d: '#FFD23F', m: '#FF6FD8' };
const Etiqueta = ({ x, y, val, t, s = 1 }) => { const k = pop(t, 0.15); if (k <= 0) return null;
  let [txt, cc] = String(val).split('#'); const c = NEON[cc] || NEON.a; const fl = t < 0.45 ? (Math.sin(t * 70) > 0 ? 1 : 0.35) : 0.92 + 0.08 * Math.sin(t * 9);
  // v42 · batería social: "45%" dibuja una pila que se llena, "45%+" la muestra cargando (rayo y relleno que sube)
  const bat = txt.match(/^(\d+)%(\+?)$/); const carga = bat && bat[2] === '+'; if (bat) txt = `${bat[1]}%`;
  const fs = 74 * s, bw = bat ? 96 * s : 0, w = Math.max(200 * s, txt.length * fs * 0.62 + 70 * s) + bw, h = fs * 1.35, yy = y + Math.sin(t * 2.2) * 8 * s;
  const lvl = bat ? Math.min(1, Math.max(0.04, Number(bat[1]) / 100)) * (carga ? 0.75 + 0.25 * ((t * 0.8) % 1) : 1) : 0;
  const pila = bat ? <g transform={`translate(${-w / 2 + 26 * s} ${-fs * 0.32})`}><rect width={64 * s} height={fs * 0.64} rx={8 * s} fill="none" stroke={c} strokeWidth={5 * s} /><rect x={64 * s} y={fs * 0.18} width={8 * s} height={fs * 0.28} rx={3 * s} fill={c} />
    <rect x={7 * s} y={7 * s} width={(64 - 14) * s * lvl} height={fs * 0.64 - 14 * s} rx={4 * s} fill={c} opacity={Number(bat[1]) <= 10 ? 0.5 + 0.5 * Math.sin(t * 8) : 1} />
    {carga && <path d={`M${36 * s} ${2 * s} L${22 * s} ${fs * 0.36} L${34 * s} ${fs * 0.36} L${28 * s} ${fs * 0.64 - 2 * s} L${46 * s} ${fs * 0.26} L${34 * s} ${fs * 0.26}Z`} fill="#FFFFFF" stroke="#0B0816" strokeWidth={2 * s} />}</g> : null;
  return <g transform={`translate(${x} ${yy}) scale(${k})`} opacity={fl}>
    <Glow x={0} y={0} r={w * 0.75} c={c} o={0.32} />
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h * 0.28} fill="#0B0816" fillOpacity="0.94" stroke={c} strokeWidth={6 * s} style={{ filter: `drop-shadow(0 0 ${14 * s}px ${c})` }} />
    <path d={`M${-16 * s} ${h / 2} L0 ${h / 2 + 22 * s} L${16 * s} ${h / 2}Z`} fill={c} />
    {pila}<text x={bw / 2} y={fs * 0.35} textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize={fs} fill={c} stroke="#0B0816" strokeWidth={4 * s} paintOrder="stroke" style={{ filter: `drop-shadow(0 0 ${10 * s}px ${c})` }}>{txt}</text></g>; };
const Corazones = ({ x, y, s = 1, t = 0 }) => <g>{[[-170, 0, 0.5], [160, -40, 0.65], [40, -120, 0.42]].map(([dx, dy, hs], j) => { const u = (t * 0.5 + j / 3) % 1; return <path key={j} d={HEART} transform={`translate(${x + dx * s} ${y + dy * s - u * 80 * s}) scale(${hs * s * (0.6 + 0.4 * Math.sin(u * Math.PI))})`} fill="#FF4F7B" stroke={OUT} strokeWidth="4" opacity={Math.sin(u * Math.PI)} />; })}</g>;
const Tiemblo = ({ x, y, s = 1, t = 0 }) => <g stroke="#fff" strokeWidth={7 * s} strokeLinecap="round" opacity={0.85}>{[-1, 1].map((d) => [0, 1, 2].map((j) => <path key={`${d}${j}`} d={`M${x + d * (230 + j * 26) * s} ${y + (j - 1) * 60 * s} q${d * 12 * s} ${-16 * s} 0 ${-32 * s}`} transform={`translate(${Math.sin(t * 40 + j) * 4} 0)`} fill="none" />))}</g>;
const Neon = ({ t }) => <g style={{ mixBlendMode: 'screen' }}><Glow x={120} y={380} r={760} c="#38E8FF" o={0.26} /><Glow x={1800} y={460} r={760} c="#FF3FA4" o={0.3} />
  {Array.from({ length: 18 }).map((_, k) => { const u = (t * 0.07 + rnd(k)) % 1; return <circle key={k} cx={rnd(k + 9) * W + Math.sin(t + k) * 20} cy={H - u * H} r={3 + (k % 4) * 2} fill={k % 2 ? '#FFE8F4' : '#CFF6FF'} opacity={Math.sin(u * Math.PI) * 0.55} />; })}</g>;
// ---------- efectos ----------
const Poema = ({ t }) => { const L = ['Sofía…', 'todavía', 'alegría', '¿lavandería?']; return <g transform={`translate(960 520) rotate(${-4 + Math.sin(t) * 1.5})`}>
  <rect x="-330" y="-300" width="660" height="600" rx="26" fill="#FFFDF6" stroke={OUT} strokeWidth="6" /><path d="M-330 -240 H330" stroke="#F2B8C8" strokeWidth="4" />
  {L.map((s, i) => { const u = cl((t - 0.3 - i * 0.55) / 0.4); return <text key={i} x="-260" y={-150 + i * 120} fontFamily="Comic Sans MS, Inter" fontWeight="700" fontSize="66" fill={i === 3 ? '#E8344A' : '#3A2E58'} opacity={u} transform={`translate(${(1 - u) * -30} 0)`}>{s}</text>; })}
  <path d="M200 220 C170 190 190 160 220 180 C250 160 270 190 240 220 L220 240Z" fill="#FF4F7B" opacity={cl((t - 2) / 0.3)} /></g>; };
const Chat = ({ t, f, txt }) => { if (txt) return <ChatTxt t={t} txt={txt} />; const incoming = /explicas|mensaje/.test(f); const words = /mintiendo/.test(f) ? 'ya sé que me mientes.' : /párrafo/.test(f) ? 'Sofía, desde hace meses quería decirte que…' : /despierta/.test(f) ? '¿estás despierta?' : 'hola';
  const cyc = (t * 0.8) % 2; const n = Math.round(words.length * (cyc < 1 ? cyc : 2 - cyc));
  return <g transform="translate(960 540)"><rect x="-260" y="-470" width="520" height="940" rx="60" fill="#14121C" stroke="#3A3650" strokeWidth="10" /><rect x="-232" y="-430" width="464" height="860" rx="40" fill="#F4F2FA" />
    <rect x="-232" y="-430" width="464" height="110" fill="#B79CFF" /><circle cx="-170" cy="-375" r="34" fill="#FFE2D0" stroke={OUT} strokeWidth="4" /><text x="-120" y="-362" fontFamily={FONT} fontWeight="900" fontSize="38" fill="#fff">Sofía ⭐</text>
    {incoming ? <g opacity={cl((t - 0.3) / 0.3)} transform={`translate(0 ${(1 - eo((t - 0.3) / 0.4)) * 40})`}><rect x="-210" y="-260" width="380" height="250" rx="30" fill="#fff" stroke="#D8D2EA" strokeWidth="4" />
      <text x="-186" y="-206" fontFamily={FONT} fontWeight="700" fontSize="31" fill="#2A2238">¿Mañana me ayudas</text><text x="-186" y="-164" fontFamily={FONT} fontWeight="700" fontSize="31" fill="#2A2238">con el trabajo de</text>
      <text x="-186" y="-122" fontFamily={FONT} fontWeight="700" fontSize="31" fill="#2A2238">ciencias? Tú explicas</text><text x="-186" y="-80" fontFamily={FONT} fontWeight="700" fontSize="31" fill="#7E62D6">bonito 💜</text>
      <text x="-186" y="-30" fontFamily={FONT} fontWeight="600" fontSize="22" fill="#9A94A8">3:00 a. m.</text></g>
      : <><rect x="-210" y="300" width="420" height="80" rx="40" fill="#fff" stroke="#D8D2EA" strokeWidth="4" /><text x="-186" y="352" fontFamily={FONT} fontWeight="700" fontSize="30" fill="#2A2238">{words.slice(0, n).slice(-24)}{Math.floor(t * 3) % 2 ? '|' : ''}</text>
        <text x="0" y="0" textAnchor="middle" fontFamily={FONT} fontWeight="800" fontSize="34" fill="#B8B2C8">{cyc > 1 ? '⌫ borrando…' : 'escribiendo…'}</text></>}</g>; };
const ChatTxt = ({ t, txt }) => { const [a, b = ''] = txt.split('|'); const u = eo(cl((t - 0.25) / 0.4));
  return <g transform="translate(960 540)"><Glow x={0} y={0} r={620} c="#B79CFF" o={0.45} /><rect x="-260" y="-470" width="520" height="940" rx="60" fill="#14121C" stroke="#3A3650" strokeWidth="10" /><rect x="-232" y="-430" width="464" height="860" rx="40" fill="#F4F2FA" />
    <rect x="-232" y="-430" width="464" height="110" fill="#B79CFF" /><circle cx="-170" cy="-375" r="34" fill="#FFE2D0" stroke={OUT} strokeWidth="4" /><text x="-120" y="-362" fontFamily={FONT} fontWeight="900" fontSize="38" fill="#fff">Sofía ⭐</text>
    <g opacity={u} transform={`translate(0 ${(1 - u) * 40})`}><rect x="-210" y="-240" width="420" height={b ? 230 : 150} rx="30" fill="#fff" stroke="#D8D2EA" strokeWidth="4" />
      <text x="-186" y="-170" fontFamily={FONT} fontWeight="900" fontSize="42" fill="#2A2238">{a}</text>{b && <text x="-186" y="-110" fontFamily={FONT} fontWeight="900" fontSize="42" fill="#7E62D6">{b}</text>}
      <text x="190" y={b ? 30 : -50} textAnchor="end" fontFamily={FONT} fontWeight="700" fontSize="26" fill="#9A94A8">Visto {`${11}:${String(40 + Math.floor(t)).padStart(2, '0')}`} p. m.</text></g></g>; };
const Dibujos = ({ t }) => <g transform={`translate(960 520) rotate(${Math.sin(t * 0.8) * 1.5})`}><rect x="-700" y="-380" width="1400" height="760" rx="20" fill="#FFFDF6" stroke={OUT} strokeWidth="7" /><rect x="-8" y="-380" width="16" height="760" fill="#E8E0D0" />
  {[[-460, -120, 'normal'], [-200, 140, 'sonrojado'], [300, -120, 'sorprendido'], [520, 160, 'riendo']].map(([x, y, e], i) => { const u = cl((t - 0.2 - i * 0.45) / 0.35);
    return <g key={i} opacity={u} transform={`translate(${x} ${y}) scale(${0.9 * (0.8 + 0.2 * u)}) rotate(${(i % 2 ? 6 : -5)})`} style={{ filter: 'grayscale(1) contrast(1.4)' }}><Raw html={CH.X.h[e]} /></g>; })}
  <text x="360" y="330" fontFamily="Comic Sans MS, Inter" fontWeight="700" fontSize="44" fill="#7E62D6" opacity={cl((t - 2.2) / 0.4)}>♥</text></g>;
const Caida = ({ t, x, y, s }) => { const u = eo((t - 0.5) / 0.55); return <g><g transform={`translate(${x + 140} ${y - 360 * s})`}><rect x="0" y="0" width="40" height={720 * s} fill="#6A4A30" transform={`skewY(${-u * 30})`} /></g>
  {u > 0.9 && [0, 1, 2, 3].map((k) => <circle key={k} cx={x + (k - 1.5) * 90 + (t - 1) * 40 * (k - 1.5)} cy={y + 20} r={30 + (t - 1) * 30} fill="#E8E0D8" opacity={cl(1.6 - t)} />)}</g>; };


const Espejo = ({ t }) => <g transform="translate(960 470)"><rect x="-300" y="-380" width="600" height="760" rx="300" fill="#8A6A9A" stroke={OUT} strokeWidth="10" />
  <rect x="-270" y="-350" width="540" height="700" rx="270" fill="#DCEFFF" /><ellipse cx="0" cy="0" rx="270" ry="350" fill="none" stroke="#fff" strokeWidth="6" opacity="0.6" />
  <path d={`M-180 -260 L-60 -340 M-200 -160 L-20 -300`} stroke="#fff" strokeWidth="18" strokeLinecap="round" opacity={0.6 + 0.2 * Math.sin(t * 3)} />
  <rect x="-270" y="140" width="540" height="210" fill="#C9B8F0" opacity="0.5" /><text x="0" y="40" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="80" fill="#8A94B8" opacity={0.25 + 0.2 * Math.sin(t * 4)}>¿…?</text></g>;
const Tostada = ({ x, y, t, bite = 0 }) => <g transform={`translate(${x} ${y + Math.sin(t * 3) * 14}) rotate(${Math.sin(t * 2) * 10})`}><path d="M-70 -60 Q-80 -100 -40 -100 Q0 -120 40 -100 Q80 -100 70 -60 L70 60 L-70 60Z" fill="#E8A85A" stroke={OUT} strokeWidth="6" />
  <path d="M-52 -50 Q0 -80 52 -50 L52 44 L-52 44Z" fill="#F6D08A" /><rect x="-36" y="-30" width="72" height="50" rx="10" fill="#FFE27A" opacity="0.9" />{bite > 0 && <circle cx="70" cy={-70} r={36 * bite} fill="#140E1A" opacity="0" />}
  {[0, 1, 2].map((k) => <circle key={k} cx={-40 + k * 40} cy={90 + ((t * 60 + k * 20) % 60)} r="5" fill="#E8A85A" opacity={1 - ((t * 60 + k * 20) % 60) / 60} />)}</g>;
const Examen = ({ t }) => <g transform={`translate(1380 640) rotate(-8)`}><rect x="-230" y="-170" width="460" height="340" rx="10" fill="#FFFDF6" stroke={OUT} strokeWidth="6" />
  <text x="-200" y="-110" fontFamily={FONT} fontWeight="900" fontSize="40" fill="#E8344A">RESPUESTAS</text>{[0, 1, 2, 3].map((k) => <g key={k}><text x="-200" y={-50 + k * 56} fontFamily={FONT} fontWeight="800" fontSize="34" fill="#2A2238">{k + 1}. {['B', 'D', 'A', 'C'][k]}</text><rect x="-120" y={-74 + k * 56} width={200 + (k % 2) * 60} height="10" y2="0" fill="#D8D2EA" /></g>)}
  <Glow x={0} y={0} r={300} c="#FFE27A" o={0.35 + 0.15 * Math.sin(t * 4)} /></g>;
const Pelota = ({ t }) => { const u = eo(t / 2.2); return <g><circle cx={600 + u * 900} cy={950 - Math.abs(Math.sin(t * 6)) * 80 * (1 - u)} r="46" fill="#E8344A" stroke={OUT} strokeWidth="6" /><path d={`M${560 + u * 900} 950 h80`} stroke="#fff" strokeWidth="8" /></g>; };
const Cuenta = ({ t, f }) => { const n = t < 1.0 ? '11:59' : t < 1.8 ? '3' : t < 2.6 ? '2' : t < 3.4 ? '1' : '00:00'; const k = pop(t % 0.8 + 0.2, 0.2);
  return <g transform="translate(960 500)"><Glow x={0} y={0} r={420} c="#8FE8FF" o={0.4} /><text textAnchor="middle" y="70" fontFamily={FONT} fontWeight="900" fontSize={n.length > 2 ? 220 : 380} fill="#fff" stroke={OUT} strokeWidth="18" paintOrder="stroke" transform={`scale(${0.85 + 0.15 * k})`}>{n}</text></g>; };
const RelojChip = ({ r }) => !r ? null : <div style={{ position: 'absolute', right: 40, top: 30, padding: '12px 22px', borderRadius: 18, background: 'rgba(18,14,31,0.9)', border: '3px solid #8FE8FF', fontFamily: FONT, color: '#fff', display: 'flex', alignItems: 'center', gap: 14 }}>
  <div style={{ fontWeight: 900, fontSize: 20, letterSpacing: 2.4, lineHeight: 1.1, color: '#8FE8FF' }}>INVISIBLE<br />QUEDAN</div><div style={{ fontWeight: 900, fontSize: 46 }}>{r}</div></div>;


const Alarma = ({ t }) => { const sh = Math.sin(t * 60) * 6; return <g transform={`translate(${1440 + sh} 380) rotate(${Math.sin(t * 50) * 6})`}><circle r="150" fill="#E8344A" stroke={OUT} strokeWidth="8" /><circle r="118" fill="#FFFDF6" stroke={OUT} strokeWidth="6" />
  <text y="28" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="74" fill={OUT}>7:40</text>{[-1, 1].map((d) => <circle key={d} cx={d * 110} cy="-130" r="44" fill="#FFD23F" stroke={OUT} strokeWidth="6" />)}
  {[0, 1, 2].map((k) => <path key={k} d={`M${180 + k * 26} ${-60 + k * 30} l40 -10`} stroke="#E8344A" strokeWidth="9" strokeLinecap="round" opacity={0.5 + 0.5 * Math.sin(t * 20 + k)} />)}</g>; };
const Calcetines = ({ t }) => <g transform="translate(960 520)">{[[-170, '#FF7A1A', -8], [170, '#4C7CC8', 8]].map(([x, c, r], k) => <g key={k} transform={`translate(${x} ${Math.sin(t * 3 + k) * 12}) rotate(${r})`}>
  <path d="M-60 -260 L60 -260 L60 80 Q60 160 -20 170 L-150 170 Q-200 170 -200 120 Q-200 70 -150 60 L-60 50Z" fill={c} stroke={OUT} strokeWidth="8" />{[0, 1, 2].map((j) => <rect key={j} x="-60" y={-230 + j * 60} width="120" height="22" fill="#fff" opacity="0.8" />)}</g>)}
  <text y="300" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="70" fill="#fff" stroke={OUT} strokeWidth="12" paintOrder="stroke">≠</text></g>;
const Choque = ({ t }) => { const u = eo(t / 0.4); return <g transform="translate(960 480)"><path d={Array.from({ length: 16 }).map((_, k) => { const a = k * Math.PI / 8, r = k % 2 ? 130 : 300 * u; return `${k ? 'L' : 'M'}${Math.cos(a) * r} ${Math.sin(a) * r}`; }).join(' ') + 'Z'} fill="#FFD23F" stroke={OUT} strokeWidth="8" />
  <text y="40" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="130" fill="#E8344A" stroke={OUT} strokeWidth="10" paintOrder="stroke" transform={`scale(${0.6 + 0.4 * u})`}>¡PUM!</text>
  {[[-1, -1, '#4C7CC8'], [1, -0.6, '#E86A5C'], [-0.7, 0.8, '#7CC07A'], [0.9, 0.9, '#B07AD6']].map(([dx, dy, c], k) => <rect key={k} x={dx * (200 + t * 260) - 50} y={dy * (160 + t * 200) - 35} width="100" height="70" rx="6" fill={c} stroke={OUT} strokeWidth="5" transform={`rotate(${t * 200 * (k % 2 ? 1 : -1)} ${dx * (200 + t * 260)} ${dy * (160 + t * 200)})`} />)}</g>; };
const Chocolate = ({ t }) => { const u = eo((t - 0.3) / 0.6); return <g transform="translate(960 760)"><g transform={`rotate(${80 * u} 0 0)`}><rect x="-50" y="-120" width="100" height="120" rx="12" fill="#fff" stroke={OUT} strokeWidth="6" /><path d="M50 -90 q40 10 0 50" stroke={OUT} strokeWidth="8" fill="none" /></g>
  <ellipse cx={u * 160} cy="10" rx={260 * u} ry={40 * u} fill="#6A3A1E" opacity="0.9" />{[0, 1, 2].map((k) => <path key={k} d={`M${-30 + k * 30} ${-140 - (t * 40) % 40} q12 -20 0 -40`} stroke="#fff" strokeWidth="6" fill="none" opacity={0.6 * (1 - u)} />)}</g>; };
const Carta = ({ t }) => <g transform={`translate(1450 400) rotate(${-8 + Math.sin(t * 2) * 3}) scale(${pop(t, 0.1)})`}><rect x="-150" y="-100" width="300" height="200" rx="10" fill="#FFF3F6" stroke={OUT} strokeWidth="7" /><path d="M-150 -100 L0 20 L150 -100" stroke={OUT} strokeWidth="6" fill="none" />
  <path d="M0 40 C-24 18 -16 -6 0 6 C16 -6 24 18 0 40Z" fill="#FF4F7B" stroke={OUT} strokeWidth="4" /></g>;
const Niebla = ({ t }) => <g pointerEvents="none"><rect width={W} height={H} fill="#DDE4E6" opacity="0.18" />{Array.from({ length: 9 }).map((_, k) => { const x = ((t * (26 + k * 7) + rnd(k) * 2400) % 2600) - 340, y = 640 + (k % 3) * 140 + Math.sin(t * 0.5 + k) * 20;
  return <ellipse key={k} cx={x} cy={y} rx={380 + (k % 4) * 60} ry={110 + (k % 3) * 30} fill="#F4F8F8" opacity={0.32 + (k % 3) * 0.08} style={{ filter: 'blur(28px)' }} />; })}</g>;
const Inunda = ({ t }) => { const top = 965; const ola = (o, a, f) => { let d = `M0 ${H}`; for (let x = 0; x <= W; x += 60) d += ` L${x} ${top + o + Math.sin(x / 140 * f + t * 1.6 + o) * a}`; return d + ` L${W} ${H}Z`; };
  return <g pointerEvents="none"><path d={ola(0, 12, 1)} fill="#7A5A32" opacity="0.62" /><path d={ola(18, 8, 1.4)} fill="#5E4426" opacity="0.45" />
    {Array.from({ length: 8 }).map((_, k) => <path key={k} d={`M${((t * (30 + k * 6) + k * 260) % 2200) - 140} ${top + 20 + (k % 3) * 30} q30 -8 60 0`} stroke="#C8A878" strokeWidth="5" fill="none" opacity="0.6" />)}
    {[0, 1, 2].map((k) => { const x = ((t * (24 + k * 9) + k * 700) % 2300) - 200, y = top + 6 + Math.sin(t * 2 + k) * 8; return <g key={`fl${k}`} transform={`translate(${x} ${y}) rotate(${Math.sin(t + k) * 12})`}>
      {k === 0 && <><rect x="-14" y="-36" width="28" height="50" rx="8" fill="#BFE8FF" stroke={OUT} strokeWidth="4" opacity="0.9" /><rect x="-8" y="-46" width="16" height="12" fill="#2E7DD7" stroke={OUT} strokeWidth="3" /></>}
      {k === 1 && <path d="M-40 0 Q0 -30 40 0 Q0 10 -40 0Z" fill="#4A9A3A" stroke={OUT} strokeWidth="4" />}
      {k === 2 && <rect x="-34" y="-22" width="68" height="34" rx="4" fill="#C89A5A" stroke={OUT} strokeWidth="4" />}</g>; })}</g>; };
const Aurora = ({ t }) => <g pointerEvents="none"><rect width={W} height={H} fill="#0A2A3A" opacity="0.28" /><defs><linearGradient id="aug" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#7A3AD8" stopOpacity="0.55" /><stop offset="0.45" stopColor="#3AF0A0" stopOpacity="0.45" /><stop offset="1" stopColor="#3AF0A0" stopOpacity="0" /></linearGradient></defs>{[0, 1, 2, 3, 4].map((k) => { const x0 = -200 + k * 480, a = Math.sin(t * 0.6 + k * 1.3) * 120; return <path key={k} d={`M${x0} 0 C${x0 + 160 + a} 160 ${x0 - 120 - a} 300 ${x0 + 80 + a * 0.5} 520 L${x0 + 380 + a * 0.5} 520 C${x0 + 200 - a} 300 ${x0 + 480 + a} 160 ${x0 + 320} 0Z`} fill="url(#aug)" opacity={0.6 + 0.3 * Math.sin(t * 1.1 + k)} />; })}<Glow x={960} y={120} r={900} c="#3AF0A0" o={0.22} /></g>;
const Calor = ({ t }) => <g pointerEvents="none"><rect width={W} height={H} fill="#FF5A00" opacity={0.40 + 0.04 * Math.sin(t * 1.5)} /><circle cx="1560" cy="120" r="110" fill="#FFD040" opacity="1" stroke="#FFF6D0" strokeWidth="10" /><Glow x={1560} y={120} r={520} c="#FFB040" o={0.6} /><rect width={W} height={H} fill="url(#clgr)" /><defs><linearGradient id="clgr" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stopColor="#FF9A30" stopOpacity="0.45" /><stop offset="0.6" stopColor="#FFB040" stopOpacity="0" /></linearGradient></defs>
  {Array.from({ length: 14 }).map((_, k) => { const y = 1080 - ((t * (50 + (k % 4) * 15) + k * 90) % 900); return <path key={k} d={`M${(k * 150 + 40) % W} ${y} q20 -30 0 -60 q-20 -30 0 -60`} stroke="#FFF2D0" strokeWidth="7" fill="none" opacity={0.45 * (1 - (1080 - y) / 900)} strokeLinecap="round" />; })}</g>;
const Nieve = ({ t }) => <g pointerEvents="none"><rect width={W} height={H} fill="#9EC4E8" opacity="0.22" /><rect width={W} height={H} fill="#FFFFFF" opacity={0.10 + 0.05 * Math.sin(t * 0.9)} />{Array.from({ length: 220 }).map((_, k) => { const sp = 120 + (k % 6) * 40, x = (rnd(k) * W * 1.4 - t * sp * 0.9 + Math.sin(t * 1.3 + k) * 30) % W, xx = x < 0 ? x + W : x, y = (rnd(k + 500) * H + t * sp) % H, r = 2.5 + (k % 5) * 1.4;
  return <circle key={k} cx={xx} cy={y} r={r} fill="#FFFFFF" opacity={0.65 + (k % 4) * 0.08} />; })}<rect x="0" y={H - 130} width={W} height="130" fill="#F4F8FF" opacity="0.55" /></g>;
const Ceniza = ({ t }) => <g pointerEvents="none"><rect width={W} height={H} fill="#4A3A34" opacity="0.38" /><rect width={W} height={H} fill="#E0703A" opacity="0.10" />{Array.from({ length: 150 }).map((_, k) => { const x = (rnd(k) * W + Math.sin(t * 0.7 + k) * 40 + t * 18) % W, y = (rnd(k + 300) * H + t * (60 + (k % 5) * 18)) % H, r = 3 + (k % 5) * 1.6;
  return <circle key={k} cx={x} cy={y} r={r} fill={k % 3 ? '#DCD6CE' : '#A8A29A'} opacity={0.7 + (k % 3) * 0.1} stroke="#5A524C" strokeWidth="1" />; })}
  {Array.from({ length: 4 }).map((_, k) => <ellipse key={`n${k}`} cx={((t * (14 + k * 5) + k * 600) % 2600) - 340} cy={200 + k * 240} rx="520" ry="120" fill="#9A948C" opacity="0.18" style={{ filter: 'blur(30px)' }} />)}</g>;
const Lluvia = ({ t }) => <g opacity="0.75"><rect width={W} height={H} fill="#2A3A5A" opacity="0.35" />{Array.from({ length: 70 }).map((_, k) => { const x = (rnd(k) * W + t * 120) % W, y = (rnd(k + 70) * H + t * 1400) % H; return <path key={k} d={`M${x} ${y} l-14 46`} stroke="#CFE6FF" strokeWidth="4" strokeLinecap="round" />; })}</g>;
const Chip = ({ c }) => !c ? null : <div style={{ position: 'absolute', right: 40, top: 30, padding: '12px 22px', borderRadius: 18, background: 'rgba(18,14,31,0.9)', border: `3px solid ${c[0] === '$' ? '#FFD23F' : '#FF6F8F'}`, fontFamily: FONT, color: '#fff', display: 'flex', alignItems: 'center', gap: 14 }}>
  <div style={{ fontWeight: 900, fontSize: 20, letterSpacing: 2.4, lineHeight: 1.1, color: '#FF9AB0' }}>{c[0]}<br />{c[2] || 'METRO'}</div><div style={{ fontWeight: 900, fontSize: 46, color: c[0] === '$' ? '#7CF0A0' : c[2] ? '#FF9AE8' : (parseInt(c[1]) >= 60 ? '#FF5E6E' : '#7CE0A0') }}>{c[1]}</div></div>;


const Nube = ({ x, y, txt, t, s = 1 }) => { const k = pop(t, 0.15); if (k <= 0) return null; const w = Math.max(320, txt.length * 30 + 120);
  return <g transform={`translate(${x} ${y + Math.sin(t * 2) * 6}) scale(${k * s})`}><g style={{ filter: 'drop-shadow(0 6px 10px rgba(0,0,0,0.35))' }}>
    {Array.from({ length: 9 }).map((_, j) => { const a = j / 9 * Math.PI * 2; return <ellipse key={j} cx={Math.cos(a) * w * 0.42} cy={Math.sin(a) * 62} rx={w * 0.2} ry="62" fill="#FFFFFF" stroke={OUT} strokeWidth="6" />; })}
    <ellipse cx="0" cy="0" rx={w * 0.47} ry="78" fill="#FFFFFF" /></g>
    <circle cx={-w * 0.32} cy="118" r="20" fill="#fff" stroke={OUT} strokeWidth="5" /><circle cx={-w * 0.4} cy="160" r="12" fill="#fff" stroke={OUT} strokeWidth="4" />
    <text x="0" y="14" textAnchor="middle" fontFamily={FONT} fontStyle="italic" fontWeight="900" fontSize="42" fill="#5A2A8A">{txt}</text></g>; };
const Rayo = ({ x1, y1, x2, y2, t }) => { const n = 40, pts = Array.from({ length: n + 1 }).map((_, i) => { const u = i / n, x = x1 + (x2 - x1) * u, y = y1 + (y2 - y1) * u - Math.sin(u * Math.PI) * 120 + Math.sin(u * 14 - t * 8) * 14 * Math.sin(u * Math.PI); return `${i ? 'L' : 'M'}${x} ${y}`; }).join(' ');
  const g = cl((t - 0.1) / 0.4); return <g opacity={g}><path d={pts} stroke="#FF4FD8" strokeWidth="34" fill="none" strokeLinecap="round" opacity="0.35" style={{ filter: 'blur(8px)' }} />
    <path d={pts} stroke="#FF7AE8" strokeWidth="14" fill="none" strokeLinecap="round" /><path d={pts} stroke="#FFFFFF" strokeWidth="5" fill="none" strokeLinecap="round" />
    {[0, 1, 2, 3, 4].map((j) => { const u = ((t * 0.6 + j / 5) % 1), x = x1 + (x2 - x1) * u, y = y1 + (y2 - y1) * u - Math.sin(u * Math.PI) * 120; return <circle key={j} cx={x} cy={y} r="9" fill="#FFF" />; })}
    <Glow x={x1} y={y1} r={120} c="#FF7AE8" o={0.6} /><Glow x={x2} y={y2} r={120} c="#FF7AE8" o={0.6} /></g>; };


const Ecuaciones = ({ t }) => { const L = ['E = mc²', '∫ f(x) dx', '∑ 26ⁿ', 'π ≈ 3.14159', 'x² + y² = r²', '√2', 'log₂(n)', 'P(A|B)', '∞', 'Δv = at']; return <g>{L.map((e, k) => { const a = k / L.length * Math.PI * 2 + t * 0.4, r = 360 + (k % 3) * 70;
  return <text key={k} x={960 + Math.cos(a) * r * 1.4} y={480 + Math.sin(a) * r * 0.8} textAnchor="middle" fontFamily="Courier New, monospace" fontWeight="900" fontSize={42 + (k % 3) * 10} fill={['#8FE8FF', '#FFD23F', '#FF9AE8'][k % 3]} opacity={0.5 + 0.5 * Math.sin(t * 2 + k)} style={{ filter: 'drop-shadow(0 0 8px rgba(143,232,255,0.8))' }}>{e}</text>; })}</g>; };
const Enigma = ({ t }) => { const A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; return <g transform="translate(960 560)"><rect x="-460" y="-300" width="920" height="560" rx="30" fill="#3A3428" stroke="#1A1424" strokeWidth="10" /><rect x="-430" y="-270" width="860" height="160" rx="16" fill="#2A2620" />
  {[0, 1, 2].map((k) => <g key={k} transform={`translate(${-140 + k * 140} -190)`}><rect x="-50" y="-60" width="100" height="120" rx="12" fill="#C8B070" stroke="#1A1424" strokeWidth="5" /><text y="20" textAnchor="middle" fontFamily="Courier New, monospace" fontWeight="900" fontSize="64" fill="#1A1424">{A[Math.floor(t * (3 + k * 2) + k * 7) % 26]}</text></g>)}
  {Array.from({ length: 26 }).map((_, k) => { const row = k < 9 ? 0 : k < 17 ? 1 : 2, i = row === 0 ? k : row === 1 ? k - 9 : k - 17, n = row === 0 ? 9 : row === 1 ? 8 : 9; const lit = Math.floor(t * 4) % 26 === k;
    return <g key={k} transform={`translate(${(i - (n - 1) / 2) * 92} ${-30 + row * 92})`}><circle r="36" fill={lit ? '#FFD23F' : '#E8E0C8'} stroke="#1A1424" strokeWidth="4" />{lit && <Glow x={0} y={0} r={80} c="#FFD23F" o={0.8} />}<text y="14" textAnchor="middle" fontFamily="Courier New, monospace" fontWeight="900" fontSize="38" fill="#1A1424">{A[k]}</text></g>; })}</g>; };
const Reflectores = ({ t }) => <g opacity="0.5">{[0, 1, 2].map((k) => { const a = -60 + Math.sin(t * 0.6 + k * 2) * 35; return <path key={k} d="M0 0 L-60 -1400 L60 -1400Z" transform={`translate(${400 + k * 560} 1080) rotate(${a + 60})`} fill="#FFF6C8" opacity="0.35" />; })}</g>;
const Mapa = ({ t }) => <g><rect width={W} height={H} fill="#1E3A5A" />{Array.from({ length: 30 }).map((_, k) => <path key={k} d={`M0 ${k * 40} Q960 ${k * 40 + 20 * Math.sin(t + k)} 1920 ${k * 40}`} stroke="#2E5A80" strokeWidth="2" fill="none" />)}
  <path d="M0 160 Q200 120 300 260 Q260 420 120 520 L0 560Z" fill="#7A9A6A" stroke="#1A1424" strokeWidth="5" /><path d="M1600 200 Q1760 160 1920 220 L1920 760 Q1760 700 1700 520 Q1640 360 1600 200Z" fill="#7A9A6A" stroke="#1A1424" strokeWidth="5" />
  <text x="160" y="360" fontFamily={FONT} fontWeight="900" fontSize="36" fill="#1A1424">AMÉRICA</text><text x="1650" y="440" fontFamily={FONT} fontWeight="900" fontSize="36" fill="#1A1424">EUROPA</text><text x="960" y="120" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="56" fill="#E8F0FF">OCÉANO ATLÁNTICO</text>
  {Array.from({ length: 5 }).map((_, k) => <g key={k} transform={`translate(${520 + k * 70 + t * 30} ${520 + (k % 2) * 40})`}><path d="M-26 0 L26 0 L18 14 L-18 14Z" fill="#E8E0C8" stroke="#1A1424" strokeWidth="3" /></g>)}
  {[[1000, 460], [1060, 600], [940, 640]].map(([x, y], k) => <g key={k} opacity={0.6 + 0.4 * Math.sin(t * 4 + k)}><ellipse cx={x} cy={y} rx="30" ry="8" fill="#C8382A" /><circle cx={x} cy={y} r={40 + (t * 40 + k * 20) % 60} fill="none" stroke="#C8382A" strokeWidth="3" /></g>)}
  <path d={`M600 560 Q760 ${560 - 160 * cl(t / 2)} 1600 360`} stroke="#3CC07A" strokeWidth="8" fill="none" strokeDasharray="20 14" opacity={cl((t - 0.8) / 0.5)} /></g>;
const Convoy = ({ t }) => <g><Fondo a="#FFB38A" b="#2E4A6A" id="cv1" /><circle cx="1500" cy="300" r="90" fill="#FFE2A0" /><Glow x={1500} y={300} r={300} c="#FFE2A0" o={0.5} /><rect y="620" width={W} height="460" fill="#2E5A80" />
  {Array.from({ length: 12 }).map((_, k) => <path key={k} d={`M0 ${640 + k * 34} Q480 ${630 + k * 34 + 10 * Math.sin(t * 2 + k)} 960 ${640 + k * 34} T1920 ${640 + k * 34}`} stroke="#4A7AA0" strokeWidth="3" fill="none" />)}
  {[0, 1, 2, 3].map((k) => <g key={k} transform={`translate(${(200 + k * 380 + t * 40) % 2200 - 140} ${640 + (k % 2) * 60 + Math.sin(t * 2 + k) * 6}) scale(${0.9 + (k % 2) * 0.3})`}><path d="M-160 0 L160 0 L120 50 L-120 50Z" fill="#5A5A6A" stroke="#1A1424" strokeWidth="5" /><rect x="-60" y="-60" width="120" height="60" fill="#8A8A9A" stroke="#1A1424" strokeWidth="5" /><rect x="-20" y="-110" width="30" height="50" fill="#3A3A48" />
    {[0, 1].map((j) => { const u = (t * 0.5 + j / 2) % 1; return <circle key={j} cx={-5 + u * 30} cy={-120 - u * 80} r={14 + u * 20} fill="#C8C8D0" opacity={1 - u} />; })}</g>)}</g>;
const Foto = ({ t }) => <g transform={`translate(960 500) rotate(${-2 + Math.sin(t) * 0.5})`}><rect x="-620" y="-360" width="1240" height="720" fill="#F2EAD8" stroke="#4A3A2A" strokeWidth="14" /><rect x="-580" y="-320" width="1160" height="560" fill="#C8BCA4" />
  <g style={{ filter: 'sepia(1) contrast(1.1)' }}>{[[-420, 'T', 'riendo'], [-200, 'D', 'riendo'], [60, 'S', 'riendo'], [300, 'X', 'riendo'], [480, 'K', 'normal']].map(([x, k, e], i) => <g key={i} transform={`translate(${x} -60) scale(0.62)`}><Raw html={CH[k].b.normal} /><g transform="translate(0 -40)"><Raw html={CH[k].h[e]} /></g></g>)}</g>
  <text x="0" y="310" textAnchor="middle" fontFamily="Courier New, monospace" fontWeight="700" fontSize="40" fill="#4A3A2A">Bletchley Park · 1941</text>
  {t > 1.2 && <ellipse cx="300" cy="-120" rx="120" ry="150" fill="none" stroke="#FF2A3A" strokeWidth="10" opacity={cl((t - 1.2) / 0.3)} />}</g>;

// ---------- efectos v33 ----------
const COIN = ({ x, y, r = 46, rot = 0, sq = 1 }) => <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${sq} 1)`}>
  <circle r={r * 1.5} fill="#FFD23F" opacity="0.25" /><circle r={r} fill="#E8A81C" stroke={OUT} strokeWidth="6" /><circle r={r * 0.78} fill="#FFD23F" stroke="#C88A10" strokeWidth="4" />
  <text y={r * 0.36} textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize={r * 1.05} fill="#B87A08">$</text><path d={`M${-r * 0.5} ${-r * 0.45} q${r * 0.2} ${-r * 0.25} ${r * 0.5} ${-r * 0.3}`} stroke="#FFF6C8" strokeWidth="6" fill="none" strokeLinecap="round" /></g>;
// una moneda que cae y rebota en (x,y); u = tiempo relativo al aterrizaje
const Moneda = ({ x, y, u }) => { if (u < -0.4 || u > 1.6) return null;
  const fy = u < 0 ? y - 900 * (u / -0.4) ** 2 : y - Math.abs(Math.sin(u * 9)) * 70 * Math.exp(-u * 4);
  const k = u > 0 && u < 0.5 ? 1 - u * 2 : 0;
  return <g><COIN x={x} y={fy} rot={u * 400} sq={Math.abs(Math.cos(u * 8)) * 0.7 + 0.3} />
    {k > 0 && Array.from({ length: 8 }).map((_, j) => { const a = j / 8 * Math.PI * 2; return <path key={j} d={`M${x + Math.cos(a) * 60} ${y + Math.sin(a) * 60} L${x + Math.cos(a) * (90 + 80 * (1 - k))} ${y + Math.sin(a) * (90 + 80 * (1 - k))}`} stroke="#FFF3A0" strokeWidth="9" strokeLinecap="round" opacity={k} />; })}
    {u > 0 && <g opacity={cl(1.4 - u)} transform={`translate(${x + 90} ${y - 120 - u * 60})`}><text textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="74" fill="#7CF0A0" stroke={OUT} strokeWidth="10" paintOrder="stroke">+$1</text></g>}</g>; };
const Monedas = ({ t }) => <g>{Array.from({ length: 46 }).map((_, k) => { const u = (t * (0.55 + rnd(k) * 0.5) + rnd(k + 3)) % 1.4;
  return <COIN key={k} x={rnd(k + 7) * W} y={-120 + u * 1000} r={26 + rnd(k + 11) * 26} rot={t * 300 + k * 40} sq={Math.abs(Math.cos(t * 6 + k)) * 0.7 + 0.3} />; })}</g>;
const Impacto = ({ t }) => { if (t < 0) return null; const k = cl(1 - t / 0.35); if (k <= 0) return null; return <g>{Array.from({ length: 28 }).map((_, j) => { const a = j / 28 * Math.PI * 2 + rnd(j) * 0.2, r0 = 380 + rnd(j + 1) * 200;
  return <path key={j} d={`M${960 + Math.cos(a) * r0} ${540 + Math.sin(a) * r0} L${960 + Math.cos(a) * 1300} ${540 + Math.sin(a) * 1300}`} stroke="#fff" strokeWidth={6 + rnd(j + 2) * 14} opacity={k * 0.85} />; })}
  <rect width={W} height={H} fill="#fff" opacity={cl(1 - t / 0.08) * 0.6} /></g>; };
const Confeti = ({ t }) => <g>{Array.from({ length: 90 }).map((_, k) => { const u = (t * (0.35 + rnd(k) * 0.3) + rnd(k + 5)) % 1.3;
  return <rect key={k} x={rnd(k + 9) * W + Math.sin(t * 3 + k) * 40} y={-60 + u * 1150} width="18" height="30" rx="3" fill={['#FF4F7B', '#FFD23F', '#38E8FF', '#7CF0A0', '#B79CFF'][k % 5]} transform={`rotate(${t * 220 + k * 37} ${rnd(k + 9) * W} ${-60 + u * 1150})`} />; })}</g>;
const Palabra = ({ txt, t, y = 760 }) => { const u = eo(cl(t / 0.18)); if (t < 0) return null; const sc = 2.4 - 1.4 * u, sh = t < 0.35 ? Math.sin(t * 90) * 8 * (1 - t / 0.35) : 0;
  const c = txt.startsWith('+') ? '#7CF0A0' : txt.includes('$') || txt.includes('CLINK') ? '#FFD23F' : txt.includes('TÓXICO') || txt.includes('VISTO') ? '#FF5E6E' : '#FFFFFF';
  const w = Math.max(420, txt.length * 86 + 160);
  return <g transform={`translate(${960 + sh} ${y}) rotate(-4) scale(${sc * 0.9})`} opacity={cl(t / 0.06)}>
    <path d={Array.from({ length: 24 }).map((_, j) => { const a = j / 24 * Math.PI * 2, r = j % 2 ? 0.78 : 1; return `${j ? 'L' : 'M'}${Math.cos(a) * w * 0.56 * r} ${Math.sin(a) * 120 * r}`; }).join(' ') + 'Z'} fill="#FF3FA4" stroke={OUT} strokeWidth="8" opacity="0.92" />
    <text y="42" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="124" fill={c} stroke={OUT} strokeWidth="16" paintOrder="stroke">{txt}</text></g>; };
const Fiesta = ({ t }) => <g>{Array.from({ length: 13 }).map((_, k) => <path key={k} d={`M${k * 160} 60 l80 0 l-40 70Z`} fill={['#FF4F7B', '#FFD23F', '#38E8FF', '#7CF0A0'][k % 4]} stroke={OUT} strokeWidth="4" transform={`translate(0 ${Math.sin(k * 0.5) * 20 + 30})`} />)}
  <path d="M0 90 Q960 190 1920 90" stroke={OUT} strokeWidth="5" fill="none" />
  <g transform="translate(960 250)"><rect x="-330" y="-62" width="660" height="110" rx="20" fill="#FF3FA4" stroke={OUT} strokeWidth="7" /><text y="22" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="66" fill="#fff" stroke={OUT} strokeWidth="8" paintOrder="stroke">¡FELIZ CUMPLE!</text></g>
  {[[180, '#FF4F7B'], [300, '#FFD23F'], [1640, '#38E8FF'], [1760, '#B79CFF']].map(([x, c], k) => { const y = 330 + Math.sin(t * 1.6 + k) * 18; return <g key={k}><path d={`M${x} ${y + 95} q-14 120 10 260`} stroke={OUT} strokeWidth="3" fill="none" /><ellipse cx={x} cy={y} rx="70" ry="88" fill={c} stroke={OUT} strokeWidth="6" /><ellipse cx={x - 24} cy={y - 34} rx="14" ry="24" fill="#fff" opacity="0.5" /></g>; })}</g>;
// ---------- v35: objetos en grande, infografías, gente de fondo ----------
const Puerta = ({ t, cand = true }) => <g><rect width={W} height={H} fill="#7A5A3A" /><rect x="460" y="40" width="1000" height="1040" fill="#9A6A40" stroke={OUT} strokeWidth="10" />{[0, 1].map((k) => <rect key={k} x={520 + k * 470} y="100" width="410" height="900" fill="#8A5A34" stroke={OUT} strokeWidth="6" />)}
  <rect x="940" y="420" width="40" height="200" rx="10" fill="#C8C0B0" stroke={OUT} strokeWidth="5" />{cand && <g transform={`translate(960 ${520 + Math.sin(t * 9) * 3}) rotate(${Math.sin(t * 7) * 4})`}><path d="M-60 -10 Q-60 -110 0 -110 Q60 -110 60 -10" stroke="#B8BCC8" strokeWidth="26" fill="none" /><rect x="-90" y="-20" width="180" height="170" rx="20" fill="#E8B83A" stroke={OUT} strokeWidth="8" /><circle cx="0" cy="50" r="18" fill={OUT} /><rect x="-6" y="56" width="12" height="40" fill={OUT} /></g>}
  {cand && <path d="M500 520 Q960 620 1420 520" stroke="#8A8E98" strokeWidth="22" fill="none" strokeDasharray="34 12" />}</g>;
const Reloj = ({ t, h = 6 }) => <g transform="translate(960 520)"><rect x="-960" y="-520" width={W} height={H} fill="#E8E0F0" /><circle r="380" fill="#fff" stroke={OUT} strokeWidth="18" /><circle r="380" fill="none" stroke="#C8344A" strokeWidth="6" opacity="0.4" />
  {Array.from({ length: 12 }).map((_, k) => <path key={k} d="M0 -340 L0 -300" stroke={OUT} strokeWidth="12" transform={`rotate(${k * 30})`} />)}
  <path d="M0 0 L0 -200" stroke={OUT} strokeWidth="22" strokeLinecap="round" transform={`rotate(${h * 30 + t * 30})`} /><path d="M0 0 L0 -300" stroke={OUT} strokeWidth="12" strokeLinecap="round" transform={`rotate(${t * 360})`} /><path d="M0 40 L0 -320" stroke="#E8344A" strokeWidth="5" transform={`rotate(${t * 1440})`} /><circle r="22" fill="#E8344A" /></g>;
const Celu = ({ t, txt = 'SIN SEÑAL' }) => <g><Bok a="#4A3A7A" b="#140E2A" t={t} light="#8FE8FF" /><g transform={`translate(960 540) rotate(${Math.sin(t * 2) * 3})`}><rect x="-230" y="-430" width="460" height="860" rx="60" fill="#1A1424" stroke="#5A5A6A" strokeWidth="10" /><rect x="-200" y="-380" width="400" height="760" rx="30" fill="#2A3A6A" />
  <text y="-300" textAnchor="middle" fontFamily={FONT} fontWeight="800" fontSize="40" fill="#fff">11:47 p. m.</text>{[0, 1, 2, 3].map((k) => <rect key={k} x={-60 + k * 34} y={-200 - k * 22} width="24" height={30 + k * 22} rx="4" fill={k === 0 && Math.sin(t * 6) > 0 ? '#FF5E6E' : '#4A5A8A'} />)}
  <path d="M-80 -260 L120 -120" stroke="#FF5E6E" strokeWidth="14" strokeLinecap="round" /><text y="40" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="58" fill="#FF5E6E">{txt}</text><text y="110" textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="30" fill="#C8D0F0">batería 3 %</text><rect x="-90" y="150" width="180" height="60" rx="10" fill="none" stroke="#fff" strokeWidth="5" /><rect x="-84" y="156" width={8 + 6 * Math.abs(Math.sin(t * 3))} height="48" fill="#FF5E6E" /></g></g>;
const Calendario = ({ t, d = 1 }) => { const u = eo(cl((t - 0.4) / 0.5)); return <g><rect width={W} height={H} fill="#FFE8C8" /><g transform="translate(960 560)"><rect x="-360" y="-420" width="720" height="840" rx="20" fill="#fff" stroke={OUT} strokeWidth="10" /><rect x="-360" y="-420" width="720" height="200" rx="20" fill="#E8344A" stroke={OUT} strokeWidth="10" /><text y="-290" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="80" fill="#fff">DÍA</text>
  <text y="200" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="420" fill={OUT}>{d}</text>{d > 1 && <g opacity={1 - u} transform={`translate(${u * 600} ${u * 500}) rotate(${u * 50})`}><rect x="-360" y="-220" width="720" height="640" fill="#fff" stroke={OUT} strokeWidth="8" /><text y="200" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="420" fill={OUT}>{d - 1}</text></g>}
  <text y="380" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="54" fill="#E8344A">DE 7</text></g></g>; };
const Plano = ({ t }) => { const u = cl(t / 2.2); const P = [[340, 760], [340, 420], [860, 420], [860, 240], [1400, 240], [1400, 600]]; let d = ''; P.forEach(([x, y], k) => { d += `${k ? 'L' : 'M'}${x} ${y} `; });
  return <g><rect width={W} height={H} fill="#1E4A8A" />{Array.from({ length: 48 }).map((_, k) => <path key={k} d={`M${k * 40} 0 L${k * 40} 1080 M0 ${k * 40} L1920 ${k * 40}`} stroke="#3A6AAA" strokeWidth="2" />)}
  {[[200, 600, 300, 300, 'AULAS'], [560, 160, 500, 200, 'BIBLIOTECA'], [1140, 120, 520, 220, 'GIMNASIO'], [1200, 480, 380, 260, 'COMEDOR'], [640, 520, 420, 300, 'ENFERMERÍA']].map(([x, y, w, h, s], k) => <g key={k}><rect x={x} y={y} width={w} height={h} fill="none" stroke="#E8F4FF" strokeWidth="6" /><text x={x + w / 2} y={y + h / 2 + 12} textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="34" fill="#E8F4FF">{s}</text></g>)}
  <path d={d} stroke="#FFD23F" strokeWidth="12" fill="none" strokeDasharray="3000" strokeDashoffset={3000 * (1 - u)} strokeLinecap="round" /><text x="1560" y="1000" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="44" fill="#FFD23F">COLEGIO · PLANO</text></g>; };
// Nota: entra una vez por plano (t = tiempo del plano, no del subplano); las líneas se escriben una por una, la última se subraya
// y aparece un oso polar dibujado. La cámara alterna encuadre general / detalle según el subplano (j).
const OsoPolar = ({ x, y, t }) => { const k = pop(t, 0); if (k <= 0) return null; return <g transform={`translate(${x} ${y + Math.sin(t * 2.4) * 6}) rotate(${Math.sin(t * 1.7) * 4}) scale(${k})`}>
  <ellipse cx="0" cy="90" rx="120" ry="92" fill="#FFFFFF" stroke={OUT} strokeWidth="7" /><circle cx="-70" cy="-50" r="26" fill="#FFFFFF" stroke={OUT} strokeWidth="7" /><circle cx="70" cy="-50" r="26" fill="#FFFFFF" stroke={OUT} strokeWidth="7" />
  <circle cx="0" cy="0" r="90" fill="#FFFFFF" stroke={OUT} strokeWidth="7" /><circle cx="-70" cy="-50" r="11" fill="#E8D8E8" /><circle cx="70" cy="-50" r="11" fill="#E8D8E8" />
  <circle cx="-32" cy="-6" r="10" fill={OUT} /><circle cx="32" cy="-6" r="10" fill={OUT} /><circle cx="-29" cy="-10" r="3.5" fill="#fff" /><circle cx="35" cy="-10" r="3.5" fill="#fff" />
  <ellipse cx="0" cy="34" rx="34" ry="24" fill="#F4ECF4" /><ellipse cx="0" cy="24" rx="13" ry="9" fill={OUT} /><path d="M-10 44 Q0 52 10 44" stroke={OUT} strokeWidth="5" fill="none" strokeLinecap="round" />
  <ellipse cx="-50" cy="20" rx="14" ry="8" fill="#FFB8C8" opacity="0.8" /><ellipse cx="50" cy="20" rx="14" ry="8" fill="#FFB8C8" opacity="0.8" /></g>; };
const Nota = ({ t, txt, j = 0 }) => { const ls = (txt || '').split('|'); const fz = Math.min(66, Math.floor(840 / (Math.max(...ls.map((l) => l.length)) * 0.52)));
  const step = 1.25, at = (k) => 0.35 + k * step, oso = at(ls.length) + 0.2, lh = Math.max(90, fz * 1.6);
  const enc = [[1, 0, 0], [1.42, 230, 170], [1.18, -120, 0], [1.5, 120, -150]][j % 4];
  return <g><rect width={W} height={H} fill="#8A6A4A" />{Array.from({ length: 12 }).map((_, k) => <rect key={k} x="0" y={k * 90} width={W} height="4" fill="#7A5A3A" />)}
  <radialGradient id="notaV"><stop offset="0.55" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity="0.45" /></radialGradient>
  <g transform={`translate(${960 + enc[1]} ${540 + enc[2]}) scale(${enc[0]}) translate(-960 -540)`}>
  <g transform={`translate(960 520) rotate(${-4 + Math.sin(t) * 1.5}) scale(${pop(t, 0.1)})`}><rect x="-472" y="-306" width="960" height="640" fill="#000" opacity="0.25" /><rect x="-480" y="-320" width="960" height="640" fill="#FFF6B8" stroke={OUT} strokeWidth="8" />
  {Array.from({ length: 6 }).map((_, k) => <rect key={k} x="-460" y={-200 + k * 90} width="920" height="2" fill="#E8D890" />)}<rect x="-60" y="-350" width="120" height="60" fill="#B8E8FF" opacity="0.8" />
  {ls.map((l, k) => { const u = cl((t - at(k)) / 0.9); if (u <= 0) return null; const n = Math.ceil(l.length * u); return <g key={k}><text x="-410" y={-170 + k * lh} fontFamily="Comic Sans MS, Inter" fontWeight="700" fontSize={k === 0 ? Math.min(72, fz + 6) : fz} fill={k === 0 ? '#C8344A' : '#2A3A8A'}>{l.slice(0, n)}</text>
    {k === ls.length - 1 && u >= 1 && <path d={`M-414 ${-150 + k * lh} q${l.length * fz * 0.27} ${10 + Math.sin(t) * 2} ${l.length * fz * 0.52} -4`} stroke="#E8344A" strokeWidth="7" fill="none" strokeLinecap="round" strokeDasharray="900" strokeDashoffset={900 * (1 - cl((t - at(k) - 0.9) / 0.5))} />}</g>; })}
  </g><OsoPolar x={1430} y={720} t={t - oso} /></g><rect width={W} height={H} fill="url(#notaV)" /></g>; };
const Maquina = ({ t, n = 3 }) => <g><rect width={W} height={H} fill="#3A3A5A" /><g transform="translate(960 540)"><rect x="-380" y="-480" width="760" height="960" rx="20" fill="#E8344A" stroke={OUT} strokeWidth="10" /><rect x="-320" y="-420" width="480" height="720" fill="#1A2A4A" stroke={OUT} strokeWidth="6" />
  {Array.from({ length: 12 }).map((_, k) => { const empty = k >= n; return <g key={k} transform={`translate(${-250 + (k % 3) * 170} ${-330 + Math.floor(k / 3) * 170})`}>{!empty && <rect x="-50" y="-60" width="100" height="110" rx="10" fill={['#FFD23F', '#7CC07A', '#FF9AE8', '#8FE8FF'][k % 4]} stroke={OUT} strokeWidth="4" />}<rect x="-70" y="56" width="140" height="10" fill="#8A8A9A" /></g>; })}
  <rect x="200" y="-300" width="140" height="300" rx="10" fill="#3A3A48" />{Array.from({ length: 9 }).map((_, k) => <circle key={k} cx={235 + (k % 3) * 35} cy={-250 + Math.floor(k / 3) * 50} r="14" fill="#C8C8D8" />)}<text x="0" y="420" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="56" fill="#fff">SNACKS</text></g></g>;
const Linterna = ({ t }) => <g><rect width={W} height={H} fill="#06081A" /><defs><radialGradient id="lnt" cx="50%" cy="50%" r="50%"><stop offset="0" stopColor="#FFF6C8" stopOpacity="0.9" /><stop offset="1" stopColor="#FFF6C8" stopOpacity="0" /></radialGradient></defs>
  <ellipse cx={960 + Math.sin(t * 1.3) * 360} cy={460 + Math.cos(t) * 80} rx="420" ry="300" fill="url(#lnt)" />{Array.from({ length: 6 }).map((_, k) => <rect key={k} x={200 + k * 280} y="300" width="200" height="420" fill="#1A2448" stroke="#2A3460" strokeWidth="5" />)}
  <g transform="translate(1500 940) rotate(-30)"><rect x="-40" y="-180" width="80" height="240" rx="16" fill="#3A3A48" stroke="#5A5A6A" strokeWidth="5" /><rect x="-56" y="-210" width="112" height="50" rx="10" fill="#5A5A6A" /></g></g>;
const ICONS = { botella: (c) => <g><rect x="-22" y="-50" width="44" height="90" rx="14" fill="#8FE8FF" stroke={OUT} strokeWidth="4" /><rect x="-10" y="-66" width="20" height="18" fill="#4C7CC8" /></g>, galleta: () => <g><circle r="40" fill="#E8A85A" stroke={OUT} strokeWidth="4" />{[[-14, -10], [12, 6], [-4, 18]].map(([x, y], k) => <circle key={k} cx={x} cy={y} r="6" fill="#6A3A1E" />)}</g>,
  corazon: () => <path d={HEART} transform="scale(0.9)" fill="#FF4F7B" stroke={OUT} strokeWidth="3" />, persona: () => <g><circle cy="-30" r="22" fill="#FFD8B0" stroke={OUT} strokeWidth="4" /><rect x="-28" y="-6" width="56" height="60" rx="18" fill="#4C7CC8" stroke={OUT} strokeWidth="4" /></g>, dia: () => <g><rect x="-36" y="-36" width="72" height="72" rx="10" fill="#fff" stroke={OUT} strokeWidth="4" /><path d="M-18 0 L-4 14 L20 -16" stroke="#3CC07A" strokeWidth="8" fill="none" /></g> };
const Info = ({ t, spec }) => { const [a, label = ''] = (spec || '').split('|'); const [ic, nn] = a.split('*'); const n = Number(nn) || 6; const cols = Math.min(n, 10); const I = ICONS[ic] || ICONS.corazon;
  return <g><Bok a="#2A2458" b="#120E28" t={t} light="#8FE8FF" id="bk35" />{Array.from({ length: n }).map((_, k) => { const s = pop(t, 0.15 + Math.floor(k / cols) * 0.35 + (k % cols) * 0.05); return <g key={k} transform={`translate(${960 + ((k % cols) - (cols - 1) / 2) * 150} ${360 + Math.floor(k / cols) * 170}) scale(${1.4 * s})`}>{I('#fff')}</g>; })}
  <text x="960" y="880" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="84" fill="#FFD23F" stroke={OUT} strokeWidth="14" paintOrder="stroke" opacity={cl((t - 0.5) / 0.3)}>{label}</text></g>; };

// ---------- v37: rebobinar + reloj del abuelo ----------
const Jugo = ({ t, x, y, s }) => { if (t < 0) return null; const u = cl(t / 0.35, 0, 1); const e = eo(u);
  return <g transform={`translate(${x} ${y}) scale(${s})`}>
    {Array.from({ length: 11 }).map((_, k) => { const a = -2.6 + k * 0.42, r = 60 + e * (120 + rnd(k) * 140); return <ellipse key={k} cx={Math.cos(a) * r * 0.8} cy={Math.sin(a) * r * 0.5 + 60} rx={18 + rnd(k + 2) * 26} ry={12 + rnd(k + 4) * 16} fill="#FF9A1E" stroke="#C25E00" strokeWidth="4" opacity={1 - cl((t - 0.9) / 0.6, 0, 1) * 0.6} />; })}
    <path d={`M-120 40 Q-60 ${10 - 20 * e} 0 30 Q70 ${0 - 25 * e} 130 50 Q100 120 40 110 Q-20 150 -80 115 Q-140 100 -120 40 Z`} fill="#FFA42E" stroke="#C25E00" strokeWidth="6" opacity="0.92" />
    {[-70, -10, 55, 105].map((dx, k) => <path key={k} d={`M${dx} 100 q6 ${40 + 60 * cl(t - 0.2 - k * 0.1, 0, 1.2)} 0 ${60 + 90 * cl(t - 0.2 - k * 0.1, 0, 1.2)}`} stroke="#FF9A1E" strokeWidth="16" strokeLinecap="round" fill="none" />)}
    <ellipse cx="-40" cy="55" rx="34" ry="12" fill="#FFE2A8" opacity="0.7" />
    <g transform={`translate(${-260 + 120 * e} ${-120 + 260 * e}) rotate(${-40 + 160 * e})`}><path d="M-34 -50 L34 -50 L26 50 L-26 50 Z" fill="#E8F4FF" stroke={OUT} strokeWidth="6" opacity="0.95" /><rect x="-32" y="-40" width="64" height="18" fill="#FF9A1E" /></g></g>; };
const Rebobinar = ({ t }) => { if (t < 0) return null; const u = cl(t / 1.6, 0, 1); const on = t < 1.6; if (!on) return null;
  const tc = Math.max(0, 10 - Math.floor(u * 10)); const band = (t * 900) % (H + 300) - 150; const jit = Math.sin(t * 90) * 10;
  return <g>
    <rect width={W} height={H} fill="#2A6BFF" opacity={0.22 * (1 - u * 0.4)} style={{ mixBlendMode: 'color' }} />
    {t < 0.14 && <rect width={W} height={H} fill="#fff" opacity={0.6 * (1 - t / 0.14)} />}
    {Array.from({ length: 54 }).map((_, k) => <rect key={k} x="0" y={k * 20} width={W} height="3" fill="#000" opacity="0.18" />)}
    <g opacity="0.85"><rect x={jit} y={band} width={W} height="46" fill="#fff" opacity="0.16" /><rect x={-jit * 2} y={band + 60} width={W} height="10" fill="#9FE8FF" opacity="0.35" />
      <rect x={jit * 3} y={(band * 0.6 + 400) % H} width={W} height="22" fill="#FF6FB0" opacity="0.18" /></g>
    {[0, 1, 2, 3, 4, 5].map((k) => { const yy = rnd(k + Math.floor(t * 12)) * H; return <rect key={k} x={rnd(k + 3) * W * 0.6} y={yy} width={200 + rnd(k + 7) * 500} height="4" fill="#fff" opacity="0.35" />; })}
    <g transform={`translate(110 110) scale(${1 + 0.06 * Math.sin(t * 12)})`}>
      <rect x="-50" y="-58" width="560" height="116" rx="22" fill="#0A0A18" opacity="0.78" stroke="#9FE8FF" strokeWidth="4" />
      <path d="M40 -32 L0 0 L40 32 Z M86 -32 L46 0 L86 32 Z" fill="#fff" />
      <text x="120" y="17" fontFamily={FONT} fontWeight="900" fontSize="46" fill="#fff" letterSpacing="3">REBOBINANDO</text></g>
    <g transform="translate(1720 190)"><rect x="-150" y="-52" width="300" height="96" rx="18" fill="#0A0A18" opacity="0.78" stroke="#FFD23F" strokeWidth="4" />
      <text x="0" y="18" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="54" fill="#FFD23F">−00:{String(tc).padStart(2, '0')}</text></g>
  </g>; };
const RelojX = ({ t, n = 10 }) => { const k = pop(t, 0.1); const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  return <g><defs><radialGradient id="rxbg" cx="50%" cy="50%" r="70%"><stop offset="0" stopColor="#5A3A2A" /><stop offset="1" stopColor="#1E120C" /></radialGradient>
    <radialGradient id="rxface" cx="45%" cy="40%" r="70%"><stop offset="0" stopColor="#FFF8E6" /><stop offset="1" stopColor="#E8D8B8" /></radialGradient>
    <linearGradient id="rxgold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#FFE9A0" /><stop offset="0.5" stopColor="#D4A23A" /><stop offset="1" stopColor="#8A5E18" /></linearGradient></defs>
    <rect width={W} height={H} fill="url(#rxbg)" />{Array.from({ length: 9 }).map((_, i) => <rect key={i} x="0" y={i * 120 + 40} width={W} height="6" fill="#000" opacity="0.15" />)}
    <Glow x={960} y={540} r={560} c="#FFD23F" o={0.18 + 0.12 * pulse} />
    <g transform={`translate(960 540) scale(${0.85 + 0.15 * k}) rotate(${-6 + 2 * Math.sin(t * 0.8)})`}>
      <rect x="-130" y="-560" width="260" height="1120" rx="40" fill="#5C3A22" stroke={OUT} strokeWidth="10" />
      {Array.from({ length: 8 }).map((_, i) => <circle key={i} cx="0" cy={-500 + i * 30 + (i > 3 ? 760 : 0)} r="7" fill="#2A1A10" />)}
      <rect x="250" y="-40" width="70" height="80" rx="14" fill="url(#rxgold)" stroke={OUT} strokeWidth="8" />
      <rect x="306" y="-26" width={30 - 10 * pulse} height="52" rx="10" fill="#E8344A" stroke={OUT} strokeWidth="6" />
      <circle r="290" fill="url(#rxgold)" stroke={OUT} strokeWidth="12" /><circle r="240" fill="url(#rxface)" stroke={OUT} strokeWidth="8" />
      {Array.from({ length: 12 }).map((_, i) => <rect key={i} x="-5" y="-228" width="10" height={i % 3 ? 22 : 40} fill="#3A2A20" transform={`rotate(${i * 30})`} />)}
      <g transform={`rotate(${-t * 220})`}><rect x="-6" y="-190" width="12" height="190" rx="6" fill="#2A1A10" /></g>
      <g transform={`rotate(${-t * 40 + 60})`}><rect x="-9" y="-130" width="18" height="130" rx="9" fill="#2A1A10" /></g>
      <circle r="16" fill="#D4A23A" stroke={OUT} strokeWidth="5" />
      <g transform="translate(0 92)"><rect x="-92" y="-48" width="184" height="96" rx="16" fill="#120E1F" stroke="#FFD23F" strokeWidth="5" />
        <path d="M-60 -18 L-80 0 L-60 18 Z M-34 -18 L-54 0 L-34 18 Z" fill="#9FE8FF" />
        <text x="22" y="22" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="62" fill={n === 0 ? '#FF5E6E' : '#FFD23F'}>{n}</text></g>
      <path d="M-170 -200 Q-120 -250 -40 -262" stroke="#fff" strokeWidth="14" fill="none" opacity="0.55" strokeLinecap="round" /></g>
    <Vignette o={0.55} /></g>; };
const Deseo = ({ t }) => { if (t < 0 || t > 1.7) return null; const u = cl(t / 1.7, 0, 1), e = eo(cl(t / 0.5, 0, 1));
  return <g>
    <rect width={W} height={H} fill="#FFC83D" opacity={0.2 * (1 - u)} style={{ mixBlendMode: 'screen' }} />
    {t < 0.12 && <rect width={W} height={H} fill="#FFF6D0" opacity={0.55 * (1 - t / 0.12)} />}
    {[0, 1, 2].map((j) => { const r = 120 + (e + j * 0.25) * 900; return <circle key={j} cx={960} cy={520} r={r} fill="none" stroke="#FFE27A" strokeWidth={22 * (1 - u)} opacity={(1 - u) * (0.8 - j * 0.2)} />; })}
    {Array.from({ length: 22 }).map((_, k) => { const a = k / 22 * Math.PI * 2 + rnd(k) * 0.3, r = 200 + e * (380 + rnd(k + 2) * 420);
      return <Sparkle key={k} x={960 + Math.cos(a) * r} y={520 + Math.sin(a) * r * 0.7} r={16 + (k % 3) * 9} t={t + k * 0.05} k={k} />; })}
    <g transform={`translate(110 110) scale(${0.85 + 0.15 * e})`} opacity={cl((1.7 - t) / 0.3, 0, 1)}>
      <rect x="-50" y="-58" width="660" height="116" rx="22" fill="#1A1206" opacity="0.82" stroke="#FFD23F" strokeWidth="4" />
      <text x="0" y="20" fontFamily={FONT} fontWeight="900" fontSize="54" fill="#FFD23F">✦</text>
      <text x="60" y="17" fontFamily={FONT} fontWeight="900" fontSize="46" fill="#fff" letterSpacing="3">DESEO CONCEDIDO</text></g>
  </g>; };
const Cambio = ({ t }) => { if (t < 0 || t > 1.9) return null; const u = cl(t / 1.9, 0, 1), e = eo(cl(t / 0.6, 0, 1)), rot = t * 540;
  return <g>
    <rect width={W} height={H} fill="#7A3CFF" opacity={0.22 * (1 - u)} style={{ mixBlendMode: 'screen' }} />
    {t < 0.14 && <rect width={W} height={H} fill="#F4E8FF" opacity={0.6 * (1 - t / 0.14)} />}
    {[0, 1].map((j) => <g key={j} transform={`rotate(${rot + j * 180} 960 520)`} opacity={1 - u}>
      {[0, 1, 2, 3].map((k) => { const r = 160 + k * 150 + e * 120; return <path key={k} d={`M ${960 + r} 520 A ${r} ${r} 0 0 1 ${960 - r * 0.2} ${520 + r * 0.98}`} fill="none" stroke={j ? '#38E8FF' : '#FF4FB8'} strokeWidth={26 - k * 5} strokeLinecap="round" />; })}</g>)}
    {Array.from({ length: 18 }).map((_, k) => { const a = k / 18 * Math.PI * 2 + t * 3, r = 180 + e * (300 + rnd(k + 5) * 380);
      return <Sparkle key={k} x={960 + Math.cos(a) * r} y={520 + Math.sin(a) * r * 0.7} r={14 + (k % 3) * 8} t={t + k * 0.05} k={k} />; })}
    <g transform={`translate(110 110) scale(${0.85 + 0.15 * e})`} opacity={cl((1.9 - t) / 0.3, 0, 1)}>
      <rect x="-50" y="-58" width="760" height="116" rx="22" fill="#170A26" opacity="0.85" stroke="#FF4FB8" strokeWidth="4" />
      <text x="0" y="20" fontFamily={FONT} fontWeight="900" fontSize="54" fill="#38E8FF">⇄</text>
      <text x="66" y="17" fontFamily={FONT} fontWeight="900" fontSize="46" fill="#fff" letterSpacing="3">CUERPOS CAMBIADOS</text></g>
  </g>; };
const Pastel = ({ t }) => { const k = pop(t, 0.1), fl = 1 + 0.12 * Math.sin(t * 18);
  return <g><defs><radialGradient id="pabg" cx="50%" cy="45%" r="70%"><stop offset="0" stopColor="#3A2A55" /><stop offset="1" stopColor="#120A22" /></radialGradient></defs>
    <rect width={W} height={H} fill="url(#pabg)" /><Glow x={960} y={330} r={420} c="#FFB347" o={0.35 + 0.1 * Math.sin(t * 9)} />
    <g transform={`translate(960 640) scale(${0.85 + 0.15 * k})`}>
      <ellipse cx="0" cy="190" rx="430" ry="60" fill="#E8E0F0" stroke={OUT} strokeWidth="8" />
      <rect x="-320" y="-20" width="640" height="210" rx="40" fill="#FF9AC0" stroke={OUT} strokeWidth="10" />
      <path d="M-320 40 Q-260 100 -200 40 Q-140 100 -80 40 Q-20 100 40 40 Q100 100 160 40 Q220 100 280 40 L320 40 L320 -20 L-320 -20 Z" fill="#FFF3F8" stroke={OUT} strokeWidth="8" />
      {[-220, -90, 60, 200].map((x, i) => <circle key={i} cx={x} cy={120} r="20" fill={['#FFD23F', '#7CF0A0', '#38E8FF', '#FF4F7B'][i]} stroke={OUT} strokeWidth="5" />)}
      <rect x="-18" y="-230" width="36" height="210" rx="10" fill="#8FD8FF" stroke={OUT} strokeWidth="8" />
      <path d={`M0 ${-330 * fl} C40 -280 30 -250 0 -238 C-30 -250 -40 -280 0 ${-330 * fl} Z`} fill="#FFC83D" stroke="#FF8A1E" strokeWidth="6" />
    </g></g>; };
const OBJ = { pastel: (t) => <Pastel t={t} />, reloj10: (t) => <RelojX t={t} n={10} />, reloj1: (t) => <RelojX t={t} n={1} />, reloj0: (t) => <RelojX t={t} n={0} />,  puerta: (t) => <Puerta t={t} />, abierta: (t) => <Puerta t={t} cand={false} />, reloj: (t) => <Reloj t={t} />, celu: (t) => <Celu t={t} />, plano: (t) => <Plano t={t} />, maquina: (t) => <Maquina t={t} n={4} />, maquina0: (t) => <Maquina t={t} n={0} />, linterna: (t) => <Linterna t={t} /> };
const GK = ['C', 'MT', 'M', 'H', 'D', 'K', 'T'], GE = ['normal', 'riendo', 'sonrisa', 'pensando', 'normal', 'sorprendido', 'normal'];
const Gente = ({ t, n = 7 }) => <BlurG s={4}><g style={{ filter: 'brightness(0.78) saturate(0.7)' }} opacity="0.92">{Array.from({ length: n }).map((_, k) => { const x = 110 + k * (1700 / Math.max(1, n - 1)) + Math.sin(t * 0.6 + k) * 18, s = 0.36 + (k % 3) * 0.04;
  return <Char key={k} k={GK[k % GK.length]} exp={GE[k % GE.length]} x={x} y={560 + (k % 2) * 26} s={s} t={t + k} ph={k * 0.9} flip={k % 2 === 1} />; })}</g></BlurG>;
// ---------- zombis de caricatura (sr06): piel verde grisácea, ropa rota, brazos al frente, sin sangre ----------
const ZPIEL = ['#9DB88A', '#8FAE86', '#A7B98F', '#93A98C'], ZROPA = ['#5B6C8F', '#8A5A4A', '#6B7F5A', '#7A6A8E', '#A08A5A'], ZPELO = ['#3B2E25', '#5A4632', '#2A2A2A', '#7A6040'];
const Zombi = ({ x, y, s, t, k }) => { const sw = Math.sin(t * 1.6 + k * 1.7), bob = Math.abs(Math.sin(t * 1.6 + k * 1.7)) * 6, ar = Math.sin(t * 2.1 + k) * 5;
  const piel = ZPIEL[k % 4], ropa = ZROPA[k % 5], pelo = ZPELO[k % 4], fl = k % 2 ? -1 : 1;
  return <g transform={`translate(${x} ${y - bob}) scale(${s * fl} ${s}) rotate(${sw * 5 + 4})`}>
    <ellipse cx="0" cy={bob / s + 4} rx="70" ry="14" fill="#000" opacity="0.22" />
    <path d={`M -26 -150 L -34 -4 L -10 -4 L -4 -110 L 4 -110 L 12 -4 L 36 -4 L 28 -150 Z`} fill="#3C4152" stroke={OUT} strokeWidth="5" strokeLinejoin="round" />
    <path d="M -20 -40 l 8 10 l 6 -12 l 6 10 M 14 -30 l 6 10 l 6 -10" stroke={OUT} strokeWidth="3" fill="none" />
    <path d="M -44 -290 Q -50 -220 -40 -146 L -28 -138 L -18 -150 L -6 -136 L 6 -150 L 18 -136 L 30 -150 L 42 -142 Q 50 -220 44 -290 Q 0 -306 -44 -290 Z" fill={ropa} stroke={OUT} strokeWidth="5" strokeLinejoin="round" />
    <path d="M -10 -250 l 10 12 l -4 14 M 20 -210 l 8 8" stroke={OUT} strokeWidth="3" fill="none" opacity="0.7" />
    <g transform={`rotate(${ar} 30 -275)`}><path d="M 30 -285 L 128 -268 L 128 -246 L 30 -256 Z" fill={ropa} stroke={OUT} strokeWidth="5" strokeLinejoin="round" /><ellipse cx="138" cy="-257" rx="17" ry="13" fill={piel} stroke={OUT} strokeWidth="5" /></g>
    <g transform={`rotate(${-ar} -30 -275)`}><path d="M -30 -282 L 96 -284 L 96 -262 L -30 -252 Z" fill={ropa} stroke={OUT} strokeWidth="5" strokeLinejoin="round" /><ellipse cx="106" cy="-273" rx="17" ry="13" fill={piel} stroke={OUT} strokeWidth="5" /></g>
    <g transform={`rotate(${sw * 6 + 10} 0 -300)`}>
      <rect x="-12" y="-322" width="24" height="30" fill={piel} stroke={OUT} strokeWidth="5" />
      <ellipse cx="4" cy="-378" rx="56" ry="62" fill={piel} stroke={OUT} strokeWidth="6" />
      <path d="M -50 -398 Q -40 -448 6 -444 Q 52 -446 58 -396 Q 40 -420 26 -408 Q 12 -428 -6 -410 Q -26 -426 -50 -398 Z" fill={pelo} stroke={OUT} strokeWidth="5" strokeLinejoin="round" />
      <ellipse cx="-14" cy="-382" rx="15" ry="17" fill="#F4F6EE" stroke={OUT} strokeWidth="4" /><ellipse cx="30" cy="-384" rx="13" ry="15" fill="#F4F6EE" stroke={OUT} strokeWidth="4" />
      <circle cx="-12" cy="-380" r="3.5" fill="#6B7A60" /><circle cx="31" cy="-382" r="3" fill="#6B7A60" />
      <path d="M -24 -406 l 20 6 M 20 -404 l 20 -4" stroke={OUT} strokeWidth="5" strokeLinecap="round" />
      <ellipse cx="8" cy="-344" rx="17" ry={9 + Math.abs(sw) * 6} fill="#3A2A30" stroke={OUT} strokeWidth="5" /><path d="M -4 -352 l 4 6 l 4 -6 M 12 -352 l 4 6 l 4 -6" fill="#F4F6EE" stroke={OUT} strokeWidth="2" />
      <path d="M 40 -350 q 8 -4 12 4" stroke="#6E8463" strokeWidth="4" fill="none" />
    </g></g>; };
const Zombis = ({ t, n = 7 }) => <BlurG s={3}><g style={{ filter: 'brightness(0.86) saturate(0.85)' }}>{Array.from({ length: n }).map((_, k) => { const x = 110 + k * (1700 / Math.max(1, n - 1)) + Math.sin(t * 0.4 + k) * 22 + ((t * 9 + k * 37) % 60) * (k % 2 ? 1 : -1) * 0.4, s = 0.62 + (k % 3) * 0.06;
  return <Zombi key={k} x={x} y={560 + (k % 2) * 30} s={s} t={t + k * 0.37} k={k} />; })}</g></BlurG>;
// ---------- intérprete de planos ----------
const parse = (v) => { const [lugar, ...tok] = v.split(';'); const o = { lugar, chars: [], nums: {}, cu: false, ui: null, fx: null };
  tok.forEach((s) => { if (s === 'cu') o.cu = true; else if (s === 'sh') o.sh = true; else if (s.startsWith('kw:')) o.kw = s.slice(3); else if (s.startsWith('et:')) { const [k, val] = s.slice(3).split('='); (o.et = o.et || {})[k] = val; } else if (s.startsWith('n:')) { const [k, val] = s.slice(2).split('='); o.nums[k] = val; } else if (s.startsWith('ui:')) o.ui = s.slice(3); else if (s.startsWith('fx:')) o.fx = s.slice(3); else if (s.startsWith('th:')) o.th = s.slice(3); else if (s.startsWith('chat:')) o.chat = s.slice(5); else if (s.startsWith('obj:')) o.obj = s.slice(4); else if (s.startsWith('info:')) o.info = s.slice(5); else if (s.startsWith('nota:')) o.nota = s.slice(5); else if (s.startsWith('dia:')) o.dia = Number(s.slice(4)); else if (s === 'nite') o.nite = true; else if (s === 'gente') o.gente = true; else if (s === 'zombi') o.zombi = true; else if (/^(gp|pm|pp|ojos|low|ots|sil)\d?$/.test(s)) o.tipo = s; else if (s.startsWith('tr:')) o.tr = s.slice(3);
    else { const m = s.match(/^([A-Z]+)=(\w+)@([\d.]+)(?:!(\w+))?(~inv)?$/); if (m) o.chars.push({ k: m[1], exp: m[2], x: Number(m[3]), pose: m[4] || 'normal', inv: !!m[5] }); } }); return o; };


// Intro: título cinético sobre el lugar del video, con barrido de luz y golpe por línea
const titShot = (lt, si) => { const sc = D[si]; const p = sc.p || {}; const lines = p.titulo || ['¿QUÉ PASARÍA SI…?']; const lug = p.titLugar || 'pasillo'; const L = lookOf(lug, p.titNite);
  const sweep = ((lt * 0.7) % 1.6) - 0.3;
  return { L, tipo: 'tit', cam: [0, 0, 3.2], bg: <><BlurG s={6}>{(SETS[lug] || SETS.neutro)(lt).bg}</BlurG><rect width={W} height={H} fill="#0A0614" opacity="0.55" /><LookBg L={L} t={lt} />
      {(p.titChars || []).map((c, k) => <Lit key={k} L={L} s={0.9}><Char k={c[0]} exp={c[1]} x={c[2] * W} y={330} s={0.9} t={lt} ph={k} /></Lit>)}</>,
    ui: <g>{lines.map((ln, k) => { const at = 0.25 + k * 0.45, u = pop(lt, at); if (u <= 0) return null; const big = k === lines.length - 1;
      return <g key={k} transform={`translate(960 ${360 + k * 130 + (lines.length < 3 ? 60 : 0)}) scale(${u}) rotate(${big ? -2 : 0})`}><text textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize={big ? 112 : 78} fill={big ? '#FFD23F' : '#fff'} stroke={OUT} strokeWidth={big ? 22 : 16} paintOrder="stroke">{ln}</text></g>; })}
      <rect x={sweep * W} y="0" width="220" height={H} fill="#fff" opacity="0.10" transform={`skewX(-18)`} /></g> };
};

const G25 = { on: false };
const shotOf = (pl, lt, ld, si) => {
  if (pl.v === 'tit') return titShot(lt, si);
  if (pl.v === 'titOLD') return { bg: <>{SETS.londres(lt).bg}<rect width={W} height={H} fill="#140E1A" opacity="0.45" /><Reflectores t={lt} /><Char k="X" exp="sorprendido" x={330} y={700} s={0.95} t={lt} /><Ecuaciones t={lt} /></>, cam: [0, 0, 3],
    ui: <g transform={`translate(1040 500) scale(${pop(lt, 0.1)})`}><text textAnchor="middle" y="-60" fontFamily={FONT} fontWeight="900" fontSize="76" fill="#fff" stroke={OUT} strokeWidth="16" paintOrder="stroke">¿QUÉ PASARÍA SI VIAJARAS A LA</text>
      <text textAnchor="middle" y="40" fontFamily={FONT} fontWeight="900" fontSize="80" fill="#FFD23F" stroke={OUT} strokeWidth="18" paintOrder="stroke">SEGUNDA GUERRA MUNDIAL</text><text textAnchor="middle" y="140" fontFamily={FONT} fontWeight="900" fontSize="80" fill="#8FE8FF" stroke={OUT} strokeWidth="18" paintOrder="stroke">CON IQ INFINITO?</text></g> };
  const o = parse(pl.v); const set = (SETS[o.lugar] || SETS.neutro)(lt + si * 3); const L = lookOf(o.lugar, o.nite);
  const tipo = pl.tipo || 'pm', base = tipo.replace(/\d/, ''), fi = Number((tipo.match(/\d/) || ['0'])[0]) % Math.max(1, o.chars.length);
  const cu = base === 'pp' || base === 'ojos'; const foco = o.chars[fi];
  const third = foco && foco.x < 0.5 ? 0.4 : 0.6;
  const chars = G25.on ? o.chars : base === 'pp' ? [{ ...foco, x: third }] : base === 'ojos' ? [{ ...foco, x: 0.5 }] : base === 'low' ? [{ ...foco, x: foco.x < 0.5 ? 0.42 : 0.58 }] : base === 'ots' ? [{ ...foco, x: 0.64 }] : o.chars;
  let s = base === 'pp' ? 1.95 : base === 'ojos' ? 3.7 : base === 'low' ? 1.0 : base === 'gp' ? 0.4 : base === 'ots' ? 0.78 : (o.chars.some((c) => c.k === 'P') && o.chars.length === 1 ? 0.8 : 0.66);
  if (G25.on) s = G25.sc;
  const yOf = () => base === 'pp' ? 600 : base === 'ojos' ? 690 : base === 'low' ? 420 : base === 'ots' ? 1040 - 830 * s : base === 'gp' ? 1000 - 830 * s : 1010 - 830 * s;
  const items = chars.map((c, i) => { const x = c.x * W, y = yOf(); let ex = c.exp, pz = c.pose;
    if (o.fx === 'caida' && c.k === 'X') { const u = eo((lt - 0.5) / 0.55); return { c, node: <g key={i}><Caida t={lt} x={x} y={y + 830 * s} s={s} /><g transform={`rotate(${-80 * u} ${x} ${y + 830 * s}) translate(${u * -60} 0)`}><Char k={c.k} exp={u > 0.1 ? 'sorprendido' : ex} pose={pz} x={x} y={y} s={s} t={lt} ph={i} /></g></g>, x, y }; }

    const marks = ex === 'sorprendido' ? <Bang x={x + 170 * s} y={y - 190 * s} s={0.5 * s} t={lt} /> : ex === 'sonrojado' ? <Corazones x={x} y={y - 200 * s} s={s} t={lt} /> : ex === 'preocupado' || ex === 'llorando' ? <Tiemblo x={x} y={y - 120 * s} s={s} t={lt} /> : null;
    const feet = !cu && base !== 'low' ? <ShadowF x={x} y={y + 830 * s} s={s} /> : null;
    return { c, node: <g key={i}>{feet}<Lit L={L} s={s} sil={base === 'sil'}><Char inv={c.inv} k={c.k} exp={ex} pose={pz} x={x} y={y} s={s} t={lt} ph={i * 1.3} flip={base === 'ots' ? false : c.flip} /></Lit>{base !== 'sil' && base !== 'ojos' && marks}</g>, x, y }; });
  if (G25.on) items.forEach((it) => { const q = G25.cabeza(it.c); if (q) { it.x = q.x; it.y = q.y; } });
  const otro = base === 'ots' ? o.chars.find((c, i) => i !== fi) : null;
  const otsNode = otro ? <BlurG s={9}><g style={{ filter: 'brightness(0.32) saturate(0.6)' }}><Char k={otro.k} exp="normal" pose="normal" x={190} y={760} s={1.9} t={lt} flip /></g></BlurG> : null;
  const hearts = []; Object.entries(o.nums).forEach(([k, val]) => { if (k === '0') { hearts.push(<Corazon key="h0" x={960} y={480} val={val} t={lt} s={2.2} />); return; }
    const it = items.find((q) => q.c.k === k); if (!it) return;
    if (cu) { hearts.push(<Corazon key={k} x={it.x + 380} y={300} val={val} t={lt} s={1.3} />); return; }
    const hy = it.y + (k === 'P' ? -260 : -300) * s - 60; hearts.push(<Corazon key={k} x={it.x} y={Math.max(230, hy)} val={val} t={lt} s={0.95} />); });
  if (o.et) Object.entries(o.et).forEach(([k, val]) => { const it = items.find((q) => q.c.k === k); if (!it) return;
    if (cu && !G25.on) { hearts.push(<Etiqueta key={`et${k}`} x={Math.min(1500, it.x + 330)} y={250} val={val} t={lt} s={1.15} />); return; }
    const sc = Math.max(0.7, Math.min(1, s * 1.3)), ancho = (String(val).split('#')[0].length * 46 + 80 + (/%/.test(val) ? 96 : 0)) * sc; let ex = Math.min(1760, Math.max(160, it.x));
    (o.etX = o.etX || []).forEach((px) => { if (Math.abs(ex - px) < ancho) ex = px + (ex >= px ? ancho : -ancho); }); o.etX.push(ex);
    hearts.push(<Etiqueta key={`et${k}`} x={Math.min(1800 - ancho / 2, Math.max(120 + ancho / 2, ex))} y={Math.max(120, it.y - 330 * s - 40)} val={val} t={lt} s={sc} />); });
  let fxNode = null;
  if (o.fx === 'poema' && !o.chars.length) fxNode = <Poema t={lt} />;
  if (o.fx === 'poema' && o.chars.length) fxNode = <g transform="translate(560 160) scale(0.45)"><Poema t={lt} /></g>;
  if (o.fx === 'chat' && !o.chars.length) fxNode = <Chat t={lt} f={pl.f} txt={o.chat} />;
  if (o.fx === 'chat' && o.chars.length) fxNode = <g transform={`translate(${cu ? 1500 : 1380} 380) scale(0.42) rotate(8)`}><Chat t={lt} f={pl.f} txt={o.chat} /></g>;
  if (o.obj && OBJ[o.obj]) fxNode = o.chars.length ? <g transform={`translate(${cu ? 1240 : 1300} 160) scale(0.36)`}><rect x="-20" y="-20" width={W + 40} height={H + 40} rx="40" fill={OUT} />{OBJ[o.obj](lt)}</g> : OBJ[o.obj](lt);
  if (o.info) fxNode = <Info t={lt} spec={o.info} />;
  if (o.nota) fxNode = <Nota t={(pl.pa !== undefined ? pl.a - pl.pa : 0) + lt} txt={o.nota} j={pl.j} />;
  if (o.dia) fxNode = <Calendario t={lt} d={o.dia} />;
  if (o.fx === 'dibujos') fxNode = <Dibujos t={lt} />;
  if (o.fx === 'espejo') fxNode = <Espejo t={lt} />;
  if (o.fx === 'examen') fxNode = <Examen t={lt} />;
  if (o.fx === 'pelota') fxNode = <Pelota t={lt} />;
  if (o.fx === 'cuenta') fxNode = <Cuenta t={lt} f={pl.f} />;
  if (o.fx === 'alarma') fxNode = <Alarma t={lt} />;
  if (o.fx === 'ecuaciones') fxNode = <Ecuaciones t={lt} />;
  if (o.fx === 'enigma') fxNode = <Enigma t={lt} />;
  if (o.fx === 'reflectores') fxNode = <Reflectores t={lt} />;
  if (o.fx === 'mapa') fxNode = <Mapa t={lt} />;
  if (o.fx === 'convoy') fxNode = <Convoy t={lt} />;
  if (o.fx === 'foto') fxNode = <Foto t={lt} />;
  const tp = (pl.pa !== undefined ? pl.a - pl.pa : 0) + lt, pd = pl.pd || ld, land = 0.6 * pd;
  if (o.fx === 'moneda') { const it = items.find((q) => q.c.k === 'X') || items[0]; const mx = it ? it.x + (cu ? 0 : 10) : 960, my = it ? it.y - 250 * s : 560; fxNode = <Moneda x={mx} y={Math.max(160, my)} u={tp - land} />; }
  if (o.fx === 'jugo') { const it = items.find((q) => q.c.k === 'S'); if (it) fxNode = <Jugo t={tp - 0.1} x={it.x + 10 * s} y={it.y + 170 * s} s={s * 0.75} />; }
  if (o.fx === 'monedas') fxNode = <Monedas t={tp} />;
  if (o.fx === 'impacto') fxNode = <Impacto t={tp} />;
  if (o.fx === 'confeti') fxNode = <Confeti t={tp} />;
  if (o.fx === 'calcetines') fxNode = <Calcetines t={lt} />;
  if (o.fx === 'choque') fxNode = <Choque t={lt} />;
  if (o.fx === 'chocolate') fxNode = <Chocolate t={lt} />;
  if (o.fx === 'carta') fxNode = <Carta t={lt} />;
  if (o.fx === 'lluvia') fxNode = <Lluvia t={lt} />;
  if (o.fx === 'niebla') fxNode = <Niebla t={lt} />;
  if (o.fx === 'inunda') fxNode = <Inunda t={lt} />;
  if (o.fx === 'ceniza') fxNode = <Ceniza t={lt} />;
  if (o.fx === 'calor') fxNode = <Calor t={lt} />;
  if (o.fx === 'aurora') fxNode = <Aurora t={lt} />;
  if (o.fx === 'nieve') fxNode = <Nieve t={lt} />;
  if (o.fx === 'tostada') { const it = items.find((q) => q.c.k === 'X'); fxNode = it ? <Tostada x={it.x + 120 * s} y={it.y + 300 * s} t={lt} /> : <g transform="translate(960 520) scale(2.4)"><Tostada x={0} y={0} t={lt} /></g>; }
  const itX = items.find((q) => q.c.k === 'X'), itS = items.find((q) => q.c.k === 'S');
  if (o.fx === 'mente') { const it = itS || items[0]; if (it) { const hx = it.x, hy = it.y - 40 * s; fxNode = <g style={{ mixBlendMode: 'screen' }}>{[0, 1, 2, 3].map((j) => { const u = (lt * 0.8 + j / 4) % 1; return <circle key={j} cx={hx} cy={hy} r={(150 + u * 520) * s * (cu ? 0.55 : 1)} fill="none" stroke="#8FE8FF" strokeWidth={10 * (1 - u) + 2} opacity={(1 - u) * 0.75} />; })}
    <Glow x={hx} y={hy} r={260 * s} c="#8FE8FF" o={0.35 + 0.1 * Math.sin(lt * 6)} />{Array.from({ length: 10 }).map((_, j) => { const a = j / 10 * Math.PI * 2 + lt * 0.9, r = (210 + 40 * Math.sin(lt * 3 + j)) * s; return <circle key={`p${j}`} cx={hx + Math.cos(a) * r} cy={hy + Math.sin(a) * r * 0.8} r={5 + (j % 3) * 2} fill="#DFFBFF" opacity={0.8} />; })}</g>; } }
  if (o.fx === 'rayo' && itX && itS) fxNode = <Rayo x1={itX.x} y1={itX.y - 40 * s} x2={itS.x} y2={itS.y - 40 * s} t={lt} />;
  const nubeAt = (x, y, sc) => { const w = Math.max(320, o.th.length * 30 + 120), hw = 0.64 * w * sc + 30; let X = Math.min(1880 - hw, Math.max(40 + hw, x)), Y = Math.max(40 + 140 * sc, y);
    if (Y - 140 * sc < 150 && X + hw > 1580) { X = Math.max(40 + hw, 1580 - hw); if (X + hw > 1580) Y = 150 + 140 * sc; } return <Nube x={X} y={Y} txt={o.th} t={lt} s={sc} />; };
  const nubeNode = o.th ? (() => { const it = items[0]; if (!it) return nubeAt(960, 300, 1.3); return cu ? nubeAt(1330, 230, 1.0) : nubeAt(Math.min(1500, it.x + 260 + (o.et ? 240 : 0)), Math.max(180, it.y - 380 * s + (o.et ? 90 : 0)), 0.9); })() : null;
  const brillo = o.fx === 'brillo' ? <g>{Array.from({ length: 14 }).map((_, k) => <Sparkle key={k} x={rnd(k) * W} y={120 + rnd(k + 5) * 700} r={18 + (k % 3) * 10} t={lt} k={k} />)}</g> : null;
  const h = hash(pl.v + pl.j); const dir = h % 2 ? 1 : -1;
  const CAM = { pp: [dir * 6, -3, 3.2], ojos: [0, -2, 2.2], low: [dir * 4, -26, 1.6], gp: [dir * 26, 0, -4.0], ots: [dir * -40, 0, 1.2], sil: [dir * 8, 0, 2.8], pm: [dir * (20 + h % 14), (h % 3 - 1) * 6, h % 4 === 0 ? -3.0 : 3.0], pd: [dir * 10, -4, 3.6], tit: [0, 0, 3] };
  const cam = CAM[base] || CAM.pm;
  const shT = o.sh ? (o.fx === 'moneda' ? tp - land : tp) : -9; const kwT = o.kw ? tp - 0.05 : -9;
  if (!SUBSV.on) KWV.k = o.kw ? { txt: o.kw, t: kwT } : null;
  return { shT, kw: o.kw && SUBSV.on ? <Palabra txt={o.kw} t={kwT} y={base === 'ojos' ? 250 : 760} /> : null, imp: o.kw ? <Impacto t={kwT} /> : null,
    L, tipo: base, tr: o.tr, kwOn: !!o.kw || !!o.sh,
    parts: { setBg: set.bg, setFg: set.fg, gente: o.gente, zombi: o.zombi, lookBg: <LookBg L={L} t={lt} sil={base === 'sil'} />, fxNode, nubeNode, brillo, hearts, o, L, base, foco, fi, cu },
    bg: <>{cu || base === 'low' ? <BlurG s={cu ? 7 : 3}><g transform={base === 'low' ? 'translate(960 760) scale(1.18) translate(-960 -560)' : undefined}>{set.bg}</g></BlurG> : set.bg}{o.gente && (o.zombi ? <Zombis t={lt} /> : <Gente t={lt} />)}
      <LookBg L={L} t={lt} sil={base === 'sil'} />{items.map((q) => q.node)}{hearts}{fxNode}{nubeNode}{brillo}</>,
    fg: otsNode || (!cu && base !== 'low' && set.fg && h % 3 !== 0 ? set.fg : null), cam, blur: false, bars: base === 'ojos' || base === 'sil',
    ui: o.fx === 'rebobinar' ? <Rebobinar t={lt} /> : o.fx === 'deseo' ? <Deseo t={lt} /> : o.fx === 'cambio' ? <Cambio t={lt} /> : o.ui && o.ui !== 'corazon' ? <Pildora x={960} y={110} txt={o.ui} t={lt} at={0.15} c={o.ui.startsWith('PRUEBA') ? '#FFD23F' : '#FF9AC0'} borde={o.ui.startsWith('PRUEBA') ? '#FFD23F' : '#FF9AC0'} /> : null };
};

// ---------- tiempos ----------
const planesOf = (sc) => {
  const P = sc.planos || []; const words = sc.words || []; const d = sc.frames / 30;
  const tot = P.reduce((s, p) => s + p.f.split(/\s+/).length, 0) || 1; let acc = 0;
  const starts = P.map((p, i) => { const idx = Math.min(words.length - 1, Math.round(acc * words.length / tot)); acc += p.f.split(/\s+/).length; return i === 0 ? 0 : Math.max(0, (words[idx] ? words[idx][1] : 0) - 0.15); });
  const out = [];
  P.forEach((p, i) => { const a = starts[i], b = i + 1 < P.length ? starts[i + 1] : d, dur = b - a; const n = p.v === 'tit' ? 1 : Math.max(1, Math.ceil(dur / 2.3));
    for (let j = 0; j < n; j++) out.push({ v: p.v, f: p.f, i, j, n, pa: a, pd: dur, a: a + dur * j / n, b: a + dur * (j + 1) / n }); });
  // gramática de planos: el guion puede fijar el tipo del primer subplano; el resto rota por una secuencia pensada y nunca repite el anterior
  const SEQ = { 2: ['pm', 'pp0', 'ots1', 'pp1', 'gp', 'low0', 'ots0', 'pm', 'pp1', 'sil'], 1: ['pm', 'pp0', 'gp', 'low0', 'pm', 'ojos0', 'pp0'], 3: ['pm', 'pp0', 'gp', 'pp1', 'ots2', 'pp2', 'low0'] };
  const FUERTE = /sorprendido|asustado|decidido|enojado|llorando|picaro/;
  let k = ((sc.p || {}).seed || 0) % 5, prev = '';
  out.forEach((q) => { if (q.v.startsWith('tit')) { q.tipo = 'tit'; prev = 'tit'; return; } const o = parse(q.v);
    if (!o.chars.length) { q.tipo = 'pd'; prev = 'pd'; return; }
    let t = q.j === 0 && o.tipo ? o.tipo : q.j === 0 && o.cu ? 'pp0' : null; if (t && t === prev) t = null; const seq = SEQ[Math.min(3, o.chars.length)];
    for (let g = 0; !t && g < 20; g++) { const c = seq[k % seq.length]; k++; const base = c.replace(/\d/, '');
      if (base === 'ojos' && !FUERTE.test(o.chars[0].exp)) continue; if (base === 'sil' && !(o.nite || o.lugar === 'azotea' || o.lugar === 'balcon')) continue;
      if (c === prev || (base === prev.replace(/\d/, '') && base !== 'pp')) continue; t = c; }
    q.tipo = t || 'pm'; prev = q.tipo; });
  return out;
};
// quién habla (diálogo): etiqueta + color del resaltado. La voz sale del CUERPO que habla.
const HABLA = { N: ['NICO', '#FFB13B'], G: ['DON RAMIRO', '#8FD8FF'], MQ: ['MANOLO', '#E9DCC8'], X: ['XENO', '#38E8FF'], S: ['SOFÍA', '#FF7AC8'], MT: ['MATEO', '#7CF0A0'], M: ['MAMÁ', '#FFB347'], SM: ['MAMÁ DE SOFÍA', '#FFB347'], T: ['PROFESOR', '#C9B8FF'], K: ['BRUNO', '#FF6F6F'] };
const SUBSV = { on: true }; const KWV = { k: null };
const Subs = ({ sc, t, pl }) => {
  if (!SUBSV.on) return null;
  const words = sc.words || []; if (!pl || !words.length) return null;
  const P = sc.planos; const tot = P.reduce((s, p) => s + p.f.split(/\s+/).length, 0); let acc = 0, a0 = 0, n = 0;
  P.forEach((p, i) => { const c = p.f.split(/\s+/).length; if (i === pl.i) { a0 = acc; n = c; } acc += c; });
  const fw = pl.f.split(/\s+/); const r = words.length / tot;
  let cur = 0; for (let k = 0; k < n; k++) { const wi = Math.min(words.length - 1, Math.round((a0 + k) * r)); if (words[wi] && t >= words[wi][1] - 0.05) cur = k; }
  const g = Math.floor(cur / 7) * 7; const chunk = fw.slice(g, g + 7);
  const qp = P[pl.i] || {}, mente = qp.mente || qp.dice, hab = HABLA[mente], hc = hab ? hab[1] : '#FFD23F', cambiado = qp.dice && mente !== qp.dice;
  return <div style={{ position: 'absolute', top: hab ? 900 : 960, width: '100%', textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 50, lineHeight: 1.15, color: '#fff', textShadow: '0 0 6px #000, 0 4px 0 #1A1424, 0 -2px 0 #1A1424, 3px 0 0 #1A1424, -3px 0 0 #1A1424', padding: '0 200px', boxSizing: 'border-box' }}>
    {hab && <div style={{ display: 'inline-block', fontSize: 30, letterSpacing: 3, color: '#120A1E', background: hc, borderRadius: 14, padding: '4px 20px', marginBottom: 10, textShadow: 'none', boxShadow: '0 4px 0 #120A1E' }}>{cambiado ? `⇄ ${hab[0]}` : hab[0]}</div>}
    {hab && <br />}
    {chunk.map((w, j) => <span key={j} style={{ color: g + j === cur ? hc : '#fff', marginRight: 14 }}>{w}</span>)}</div>;
};
// ---------- v42 · transición con cámara borrosa ----------
// Cada plano entra desenfocado (0,34 s) con un barrido corto y un leve zoom, y sale desenfocándose (0,12 s): en total ≈0,45 s, ligero, sin fundido a negro.
const TIN = 0.34, TOUT = 0.12;
const transB = (i, pl, lt, ld, dir) => { const first = i === 0 && pl.i === 0 && pl.j === 0;
  const bin = first ? 0 : lt < TIN ? 1 - eio(cl(lt / TIN)) : 0, rem = ld - lt, bout = rem < TOUT ? cl(1 - rem / TOUT) : 0;
  return { b: 16 * bin + 12 * bout, dx: dir * 80 * bin * bin - dir * 46 * bout * bout, z: 1 + 0.05 * bin + 0.03 * bout }; };
// desenfoque de movimiento: más horizontal que vertical, como una cámara que gira rápido
const MB = ({ b }) => <svg width="0" height="0" style={{ position: 'absolute' }}><defs><filter id="mb42" x="-6%" y="-6%" width="112%" height="112%"><feGaussianBlur stdDeviation={`${Math.max(0, b)} ${Math.max(0, b * 0.22)}`} /></filter></defs></svg>;
// polvo y bokeh muy cerca de la cámara (delante de todo): se mueve con paralaje y da profundidad sin tapar a los personajes
const Bokeh = ({ t, px = 0, nite = false }) => <g style={{ mixBlendMode: 'screen' }}>{Array.from({ length: 9 }).map((_, k) => { const r = 40 + rnd(k + 2) * 80, x = ((rnd(k) * 2400 - px * (0.5 + rnd(k + 5) * 0.4) + t * (8 + k * 3)) % 2400 + 2400) % 2400 - 240, y = 120 + rnd(k + 9) * 760 + Math.sin(t * 0.4 + k) * 30;
  return <circle key={k} cx={x} cy={y} r={r} fill={nite ? (k % 2 ? '#8FB8FF' : '#FFD8A0') : (k % 2 ? '#FFF3D0' : '#FFFFFF')} opacity={(0.05 + 0.05 * Math.sin(t * 0.9 + k * 1.7)) * (k % 3 === 0 ? 1.4 : 1)} style={{ filter: 'blur(14px)' }} />; })}
  {Array.from({ length: 14 }).map((_, k) => { const x = ((rnd(k + 30) * W - px * 0.9 + t * (14 + k)) % W + W) % W, y = ((rnd(k + 40) * H - t * (10 + k % 4 * 6)) % H + H) % H; return <circle key={`d${k}`} cx={x} cy={y} r={2 + (k % 3)} fill="#FFF8E0" opacity={0.25 + 0.2 * Math.sin(t * 2 + k)} />; })}</g>;
const Scene = ({ i, at }) => {
  const f0 = useCurrentFrame(); const sc = D[i];
  const f = at !== undefined ? Math.round(sc.frames * at) : f0; const t = f / 30;
  const pls = planesOf(sc); const pl = pls.find((x) => t >= x.a && t < x.b) || pls[pls.length - 1];
  TALK.words = sc.words || []; TALK.ts = t; TALK.who = ((sc.planos || [])[pl.i] || {}).dice || null;
  const lt = t - pl.a, ld = pl.b - pl.a; const S = shotOf(pl, lt, ld, i);
  const [px, py, zz] = S.cam; const e = eo(lt / Math.max(0.5, ld));
  const z0 = zz < 0 ? 1.08 + (-zz / 100) * ld : 1.08; const zf = zz < 0 ? z0 - (-zz / 100) * ld * e : 1.08 + (zz / 100) * ld * e;
  const dx = px * ld * (e - 0.5) * 1.5, dy = py * ld * (e - 0.5) * 1.5;
  const h2 = hash(pl.v + pl.j + i), dir = h2 % 2 ? 1 : -1, ent = 1 - eo(cl(lt / 0.22));
  const tr = (i === 0 && pl.i === 0 && pl.j === 0) ? 'corte' : S.tr || (pl.i === 0 && pl.j === 0 && i > 0 ? 'negro' : pl.j === 0 && S.kwOn ? 'latigo' : S.tipo === 'ojos' || S.tipo === 'sil' ? 'flash' : 'corte');
  const whip = tr === 'latigo' ? dir * 260 * ent : 0; const kick = 1 + (tr === 'latigo' ? 0.16 : 0.035) * (1 - eo(cl(lt / 0.2)));
  const shk = S.shT >= 0 && S.shT < 0.5 ? (1 - S.shT / 0.5) * 22 : 0; const sx = shk * Math.sin(t * 95), sy = shk * Math.cos(t * 81);
  const tb = transB(i, pl, lt, ld, dir);
  const blur = Math.max(tr === 'latigo' ? 16 * (1 - lt / 0.14) : 0, tb.b); const bx = Math.max(0, blur), by = Math.max(0, blur * 0.22);
  const negro = 0, flash = tr === 'flash' ? 0.6 * (1 - cl(lt / 0.16)) : 0;
  return <AbsoluteFill style={{ background: '#140E1A', overflow: 'hidden' }}>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: 'absolute', filter: `saturate(${(S.L || {}).sat || 1}) contrast(1.14) brightness(0.97)` }}>
      <defs><filter id="bin" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation={`${bx} ${by}`} /></filter></defs>
      <g filter={blur > 0.3 ? 'url(#bin)' : undefined} transform={`translate(${whip + sx + tb.dx} ${sy})`}>
        <g transform={`translate(${W / 2 - dx} ${H / 2 - dy}) scale(${zf * kick * tb.z}) translate(${-W / 2} ${-H / 2})`}>{S.bg}</g>
        {S.fg && <g transform={`translate(${W / 2 - dx * 1.8} ${H / 2 - dy * 1.8}) scale(${zf * kick * 1.04}) translate(${-W / 2} ${-H / 2})`}>{S.fg}</g>}</g>
      <Bokeh t={t + i * 7} px={dx} nite={(S.L || {}).nite} />
      {S.L && <LookTop L={S.L} />}{S.imp}{S.kw}
      <Vignette o={0.55} /><Grain o={0.06} seed={i} />{S.bars && <Bars />}
      {negro > 0 && <rect width={W} height={H} fill="#000" opacity={negro} />}{flash > 0 && <rect width={W} height={H} fill="#FFF8E8" opacity={flash} />}
      {pl.v !== 'tit' && <><defs><linearGradient id="sb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity="0.6" /></linearGradient></defs><rect y="860" width={W} height="220" fill="url(#sb)" /></>}
      {S.ui}
    </svg>
    <Chip c={(sc.p || {}).chip} />
    {pl.v !== 'tit' && <Subs sc={sc} t={t} pl={pl} />}
  </AbsoluteFill>;
};
// v41 · miniatura con el patrón viral: 2 personajes, 2 números de neón enfrentados sobre la cabeza, fondo con luz, cero barras de texto.
// ---------- v41 · 2.5D: personajes 2D (recortes planos) dentro de un espacio 3D real (CSS 3D), 60 fps ----------
// Capas con profundidad: pared (z -900), público (z -520), piso en perspectiva, personajes de cartón y primer plano desenfocado.
// La cámara gira y se acerca: el paralaje real hace que se sienta 3D, pero el dibujo sigue siendo 2D.
const FPS25 = 60;
// cada capa recibe la transformación de la cámara por separado y se pinta en orden (fondo → frente): sin errores de profundidad de Chrome
const CAM25 = React.createContext('');
const Capa25 = ({ x, y, z, w, h, ry = 0, children, style }) => { const cam = React.useContext(CAM25);
  return <div style={{ position: 'absolute', left: W / 2, top: H / 2, width: w, height: h, transformOrigin: '0 0', transform: `${cam} translate3d(${x - w / 2}px, ${y - h}px, ${z}px) translate(${w / 2}px, ${h}px) rotateY(${ry}deg) translate(${-w / 2}px, ${-h}px)`, ...style }}>{children}</div>; };
const Recorte25 = ({ k, exp, t, w = 760, h = 1060, ph = 0, flip = false, et }) => <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{ display: 'block', overflow: 'visible', filter: 'drop-shadow(10px 14px 0 rgba(40,20,10,0.25))' }}>
  <Char k={k} exp={exp} x={w / 2} y={h - 860} s={1.0} t={t} ph={ph} flip={flip} />
  {et && <Etiqueta x={w / 2} y={h - 860 - 330} val={et} t={t} s={1.0} />}</svg>;
const P25 = () => { const f = useCurrentFrame(); const t = f / FPS25; const FL = 300;
  // cámara: plano general que orbita (0–2,6 s) → corte con latigazo → se acerca a Xeno (2,6–5 s)
  const a = t < 2.6, u = a ? eo(t / 2.6) : eo((t - 2.6) / 2.4);
  const ry = a ? -11 + 19 * u : 9 - 5 * u, rx = a ? 5 : 2, dz = a ? -620 + 220 * u : 180 + 160 * u, px = a ? 0 : -330 + 50 * u, py = a ? -330 : -640;
  const whip = !a && t - 2.6 < 0.12 ? (1 - (t - 2.6) / 0.12) * 50 : 0;
  const cam = `translateZ(${dz}px) rotateX(${-rx}deg) rotateY(${ry + whip}deg) translate3d(${-px}px, ${-py}px, 0px)`;
  const xenoZ = -40 + Math.sin(t * 1.1) * 6, step = t > 3.4 ? eo((t - 3.4) / 0.6) * 70 : 0;
  const pers = [{ k: 'S', x: 330, z: -20, ry: -8, exp: 'sonrisa', ph: 1.3, et: '151 IQ#v' }, { k: 'X', x: -330, z: xenoZ + step, ry: 8, exp: t > 3.4 ? 'decidido' : 'asustado', ph: 0, et: '100 IQ#d' }].sort((p1, p2) => p1.z - p2.z);
  return <AbsoluteFill style={{ background: '#E8B878', overflow: 'hidden', perspective: 1200, perspectiveOrigin: '50% 45%' }}><CAM25.Provider value={cam}>
      <Capa25 x={0} y={FL} z={-900} w={4300} h={1657}><svg width="100%" height="100%" viewBox="0 0 1920 740" preserveAspectRatio="xMidYMax slice" style={{ display: 'block' }}>{SETS.gimnasio(t).bg}</svg></Capa25>
      <div style={{ position: 'absolute', left: W / 2, top: H / 2, width: 5200, height: 2000, transformOrigin: '0 0', transform: `${cam} translate3d(-2600px, ${FL}px, -900px) rotateX(90deg)`, background: 'repeating-linear-gradient(90deg, #D89A52 0 76px, #C08442 76px 80px)' }}>
        <div style={{ position: 'absolute', left: 2600 - 520, top: 640, width: 1040, height: 520, borderRadius: '50%', border: '10px solid #fff', opacity: 0.85 }} />
        {pers.map((q) => <div key={q.k} style={{ position: 'absolute', left: 2600 + q.x - 190, top: 900 + q.z - 50, width: 380, height: 100, borderRadius: '50%', background: 'radial-gradient(rgba(60,30,10,0.5), rgba(60,30,10,0) 70%)' }} />)}
      </div>
      <Capa25 x={0} y={FL} z={-520} w={2900} h={1510}><svg width="100%" height="100%" viewBox="0 0 1920 1000" preserveAspectRatio="xMidYMax meet" style={{ display: 'block' }}><Gente t={t} n={9} /></svg></Capa25>
      {pers.map((q) => <Capa25 key={q.k} x={q.x} y={FL} z={q.z} w={760} h={1060} ry={q.ry}><Recorte25 k={q.k} exp={q.exp} t={t} ph={q.ph} et={q.et} /></Capa25>)}
      {[[-900, 420, '#E8344A'], [980, 520, '#4C7CC8']].map(([bx, bz, c], k) => <Capa25 key={k} x={bx} y={FL} z={bz} w={260} h={260}><div style={{ width: 260, height: 260, borderRadius: '50%', background: c, border: `10px solid ${OUT}`, filter: 'blur(9px)' }} /></Capa25>)}
    </CAM25.Provider>
    <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 30%, rgba(255,230,170,0.18), rgba(0,0,0,0) 45%), radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(20,10,30,0.5) 100%)' }} />
  </AbsoluteFill>; };
// sr10 · miniatura: el andén del metro con calor naranja, Nico grande sudando con «50 °C»; «30 DÍAS» + píldora «OLA DE CALOR»
// sr11 · miniatura: hospital a oscuras bajo un cielo verde enorme, Nico y Don Ramiro asustados; «30 DÍAS» + píldora «TORMENTA SOLAR»
const ThumbSR12 = () => <AbsoluteFill style={{ background: '#1A2A3E' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <BlurG s={3}>{SETS.calle(3.0).bg}</BlurG><rect width={W} height={H} fill="#1A3050" opacity="0.45" />
  <g transform="translate(1150 280)"><rect x="0" y="40" width="620" height="440" fill="#5A4636" stroke={OUT} strokeWidth="10" /><path d="M-40 60 L310 -90 L660 60Z" fill="#6A5242" stroke={OUT} strokeWidth="10" />{[0, 1, 2, 3].map((c) => <rect key={c} x={50 + c * 140} y="120" width="70" height="300" fill="#8A7460" stroke={OUT} strokeWidth="8" />)}<rect x="230" y="300" width="160" height="180" fill="#2A1E16" stroke={OUT} strokeWidth="8" /><path d="M-60 360 Q120 300 310 350 Q500 300 700 360 L700 500 L-60 500Z" fill="#F4F8FF" stroke={OUT} strokeWidth="8" /><path d="M-50 70 Q310 -60 670 70 L660 50 L310 -100 L-40 50Z" fill="#FFFFFF" stroke={OUT} strokeWidth="6" /><text x="310" y="100" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="54" fill="#F4E8D0" stroke={OUT} strokeWidth="6" paintOrder="stroke">BIBLIOTECA</text></g>
  <Nieve t={1.3} /><Nieve t={4.1} />
  <Char k="G" exp="asustado" x={760} y={700} s={1.25} t={0.4} />
  <Char k="N" exp="asustado" x={340} y={640} s={1.75} t={0.2} />
  <Tiemblo x={340} y={510} s={1.6} t={0.3} />
  <Etiqueta x={420} y={150} val="-40 °C#a" t={2} s={1.1} />
  <g transform="translate(1400 110) rotate(3)"><rect x="-340" y="-70" width="680" height="140" rx="70" fill="#E8262E" stroke={OUT} strokeWidth="12" /><text x="0" y="32" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="92" fill="#FFF">VENTISCA</text></g>
  <text x="980" y="1020" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="190" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke" transform="rotate(-4 980 1020)">30 DÍAS</text>
  <Vignette o={0.5} /></svg></AbsoluteFill>;
const ThumbSR11 = () => <AbsoluteFill style={{ background: '#06141E' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <BlurG s={3}>{SETS.calle(3.0).bg}</BlurG><rect width={W} height={H} fill="#06101A" opacity="0.55" />
  <Aurora t={1.2} /><Aurora t={3.4} />
  <g transform="translate(1180 300)"><rect x="0" y="0" width="560" height="420" fill="#1A2630" stroke={OUT} strokeWidth="10" /><rect x="200" y="-90" width="160" height="160" rx="20" fill="#E8262E" stroke={OUT} strokeWidth="10" /><path d="M265 -60 h30 v35 h35 v30 h-35 v35 h-30 v-35 h-35 v-30 h35Z" fill="#FFF" />{[0, 1, 2, 3].map((c) => [0, 1, 2].map((r) => <rect key={c + '-' + r} x={40 + c * 130} y={60 + r * 120} width="90" height="80" fill="#0A1218" stroke={OUT} strokeWidth="6" />))}</g>
  <Char k="G" exp="asustado" x={760} y={700} s={1.25} t={0.4} />
  <Char k="N" exp="asustado" x={340} y={640} s={1.75} t={0.2} />
  <Tiemblo x={340} y={510} s={1.6} t={0.3} />
  <Etiqueta x={420} y={150} val="SIN LUZ#r" t={2} s={1.1} />
  <g transform="translate(1340 110) rotate(3)"><rect x="-470" y="-70" width="940" height="140" rx="70" fill="#E8262E" stroke={OUT} strokeWidth="12" /><text x="0" y="32" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="88" fill="#FFF">TORMENTA SOLAR</text></g>
  <text x="980" y="1020" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="190" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke" transform="rotate(-4 980 1020)">30 DÍAS</text>
  <Vignette o={0.5} /></svg></AbsoluteFill>;
const ThumbSR10 = () => <AbsoluteFill style={{ background: '#2A1A10' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <BlurG s={3}>{SETS.metro(3.0).bg}</BlurG>
  <path d="M1480 660 V250 Q1700 120 1920 250 V660Z" fill="#08090C" />{[1630, 1770].map((x) => <g key={x}><circle cx={x} cy="470" r="38" fill="#FFF6C0" stroke={OUT} strokeWidth="6" /><Glow x={x} y={470} r={200} c="#FFE86A" o={0.75} /></g>)}
  <Calor t={2} /><rect width={W} height={H} fill="#FF6A1E" opacity="0.12" />
  <Char k="G" exp="asustado" x={760} y={700} s={1.25} t={0.4} />
  <Char k="N" exp="asustado" x={340} y={640} s={1.75} t={0.2} />
  <Tiemblo x={340} y={510} s={1.6} t={0.3} />
  {[[230, 330], [470, 300], [250, 470]].map(([x, y], k) => <path key={k} d={`M${x} ${y} q-16 30 0 44 q16 -14 0 -44Z`} fill="#9AD8FF" stroke={OUT} strokeWidth="5" />)}
  <Etiqueta x={420} y={150} val="50 °C#r" t={2} s={1.1} />
  <g transform="translate(1380 110) rotate(3)"><rect x="-370" y="-70" width="740" height="140" rx="70" fill="#E8262E" stroke={OUT} strokeWidth="12" /><text x="0" y="32" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="92" fill="#FFF">OLA DE CALOR</text></g>
  <text x="980" y="1020" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="190" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke" transform="rotate(-4 980 1020)">30 DÍAS</text>
  <Vignette o={0.5} /></svg></AbsoluteFill>;
// sr09 · miniatura: el volcán en erupción detrás del hotel, columna de ceniza, Nico grande asustado con MÁSCARAS: 1; «30 DÍAS» + píldora «VOLCÁN»
const ThumbSR09 = () => <AbsoluteFill style={{ background: '#2A1A1A' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <defs><linearGradient id="vcl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#3A2A2E" /><stop offset="1" stopColor="#E0703A" /></linearGradient></defs>
  <rect width={W} height={H} fill="url(#vcl)" />
  {[[1300, 260, 260], [1180, 160, 210], [1440, 150, 230], [1320, 60, 280], [1100, 40, 200], [1560, 30, 220]].map(([x, y, r], k) => <circle key={k} cx={x} cy={y} r={r} fill={k % 2 ? '#5A5250' : '#6E6662'} stroke={OUT} strokeWidth="8" />)}
  <path d="M900 760 L1230 330 L1380 330 L1760 760Z" fill="#4A3A36" stroke={OUT} strokeWidth="10" />
  <path d="M1230 330 Q1300 300 1380 330 L1350 420 Q1300 380 1260 420Z" fill="#FF6A1E" stroke={OUT} strokeWidth="6" /><path d="M1290 340 L1260 520 L1300 600 M1330 350 L1370 500" stroke="#FF8A2E" strokeWidth="18" strokeLinecap="round" fill="none" /><Glow x={1305} y={340} r={260} c="#FF6A1E" o={0.6} />
  <g transform="translate(1350 700)"><rect x="-300" y="-150" width="600" height="300" fill="#C8B49A" stroke={OUT} strokeWidth="9" />{Array.from({ length: 2 }).map((_, r) => [0, 1, 2, 3].map((c) => <rect key={`${r}${c}`} x={-260 + c * 140} y={-120 + r * 120} width="100" height="80" fill={r === 0 && c === 2 ? '#FFE08A' : '#4A5A7A'} stroke={OUT} strokeWidth="6" />))}<path d="M-340 -150 L0 -260 L340 -150Z" fill="#8A3A2A" stroke={OUT} strokeWidth="9" /><rect x="-120" y="-215" width="240" height="40" rx="8" fill="#FFF4DC" stroke={OUT} strokeWidth="5" /><text x="0" y="-186" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="30" fill={OUT}>HOTEL</text></g>
  <rect y="840" width={W} height="240" fill="#8A847C" stroke={OUT} strokeWidth="8" />
  <Ceniza t={2} />
  <Char k="G" exp="asustado" x={760} y={700} s={1.25} t={0.4} />
  <Char k="N" exp="asustado" x={340} y={640} s={1.75} t={0.2} />
  <Tiemblo x={340} y={510} s={1.6} t={0.3} />
  <Etiqueta x={420} y={150} val="MÁSCARAS: 1#r" t={2} s={1.1} />
  <g transform="translate(1420 110) rotate(3)"><rect x="-250" y="-70" width="500" height="140" rx="70" fill="#E8262E" stroke={OUT} strokeWidth="12" /><text x="0" y="32" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="96" fill="#FFF">VOLCÁN</text></g>
  <text x="980" y="1020" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="190" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke" transform="rotate(-4 980 1020)">30 DÍAS</text>
  <Vignette o={0.5} /></svg></AbsoluteFill>;
// sr08 · miniatura: el edificio medio hundido bajo la lluvia, un carro flotando, Nico grande asustado con AGUA: PISO 3; «30 DÍAS» + píldora «DILUVIO»
const ThumbSR08 = () => <AbsoluteFill style={{ background: '#1E2638' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <rect width={W} height={H} fill="#3A4A66" /><Glow x={1300} y={200} r={900} c="#8AA8D8" o={0.35} />
  <g transform="translate(1250 0)"><rect x="-330" y="80" width="660" height="1000" fill="#C87A5A" stroke={OUT} strokeWidth="10" />
    {Array.from({ length: 5 }).map((_, r) => [0, 1, 2].map((c) => <g key={`${r}${c}`}><rect x={-280 + c * 200} y={130 + r * 180} width="160" height="120" fill={r === 2 && c === 1 ? '#FFE08A' : '#5A7AA8'} stroke={OUT} strokeWidth="6" /><path d={`M${-200 + c * 200} ${130 + r * 180} V${250 + r * 180}`} stroke={OUT} strokeWidth="4" /></g>))}
    <rect x="-360" y="60" width="720" height="30" fill="#8A4A3A" stroke={OUT} strokeWidth="6" /></g>
  <Lluvia t={2} />
  <path d={`M0 ${H} L0 640 Q240 610 480 640 T960 640 T1440 640 T1920 640 L1920 ${H}Z`} fill="#7A5A32" stroke={OUT} strokeWidth="8" />
  <path d="M0 700 Q300 680 600 700 T1200 700 T1920 700" stroke="#C8A878" strokeWidth="8" fill="none" opacity="0.6" />
  <g transform="translate(1560 650) rotate(-8)"><rect x="-150" y="-70" width="300" height="80" rx="24" fill="#E0452E" stroke={OUT} strokeWidth="8" /><path d="M-90 -70 L-60 -120 H60 L90 -70Z" fill="#9AD0FF" stroke={OUT} strokeWidth="7" /><circle cx="-90" cy="14" r="30" fill="#2E2E36" stroke={OUT} strokeWidth="6" /></g>
  <Char k="G" exp="asustado" x={760} y={700} s={1.25} t={0.4} />
  <Char k="N" exp="asustado" x={340} y={640} s={1.75} t={0.2} />
  <Tiemblo x={340} y={510} s={1.6} t={0.3} />
  <Etiqueta x={420} y={150} val="AGUA: PISO 3#r" t={2} s={1.1} />
  <g transform="translate(1400 110) rotate(3)"><rect x="-260" y="-70" width="520" height="140" rx="70" fill="#E8262E" stroke={OUT} strokeWidth="12" /><text x="0" y="32" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="96" fill="#FFF">DILUVIO</text></g>
  <text x="980" y="1020" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="190" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke" transform="rotate(-4 980 1020)">30 DÍAS</text>
  <Vignette o={0.5} /></svg></AbsoluteFill>;
// sr07 · miniatura: la pared de vidrio del supermercado con la niebla y una sombra gigante con ojos; Nico grande asustado; «30 DÍAS» + píldora «NIEBLA MORTAL»
const ThumbSR07 = () => <AbsoluteFill style={{ background: '#1A1E24' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <BlurG s={3}>{SETS.cajas(3.0).bg}</BlurG><rect width={W} height={H} fill="#1C2A34" opacity="0.30" />
  <g transform="translate(1290 150)"><path d="M-260 760 Q-300 380 -170 200 Q0 20 170 200 Q300 380 260 760Z" fill="#20262E" opacity="0.92" /><ellipse cx="0" cy="210" rx="190" ry="200" fill="#20262E" opacity="0.92" />
    <ellipse cx="-70" cy="200" rx="34" ry="24" fill="#FFF3A8" /><ellipse cx="70" cy="200" rx="34" ry="24" fill="#FFF3A8" /><Glow x={-70} y={200} r={120} c="#FFE86A" o={0.5} /><Glow x={70} y={200} r={120} c="#FFE86A" o={0.5} />
    <path d="M-330 520 q-40 -60 0 -130 M330 520 q40 -60 0 -130" stroke="#20262E" strokeWidth="60" strokeLinecap="round" fill="none" opacity="0.9" /></g>
  {Array.from({ length: 5 }).map((_, k) => <ellipse key={k} cx={300 + k * 380} cy={560 + (k % 2) * 60} rx="420" ry="110" fill="#FFFFFF" opacity="0.28" style={{ filter: 'blur(30px)' }} />)}
  {Array.from({ length: 9 }).map((_, k) => <rect key={`m${k}`} x={k * 240 - 12} y="80" width="24" height="560" fill="#4A5450" stroke={OUT} strokeWidth="4" opacity="0.9" />)}
  <path d="M1080 520 l40 30 l-30 40 l50 20" stroke="#FFFFFF" strokeWidth="5" fill="none" opacity="0.8" /><path d="M1560 470 l-30 40 l40 30" stroke="#FFFFFF" strokeWidth="5" fill="none" opacity="0.8" />
  <Char k="G" exp="asustado" x={760} y={700} s={1.25} t={0.4} />
  <Char k="N" exp="asustado" x={340} y={640} s={1.75} t={0.2} />
  <Tiemblo x={340} y={510} s={1.6} t={0.3} />
  <Etiqueta x={420} y={150} val="COMIDA: 2 DÍAS#r" t={2} s={1.05} />
  <g transform="translate(1420 95) rotate(3)"><rect x="-380" y="-70" width="760" height="140" rx="70" fill="#E8262E" stroke={OUT} strokeWidth="12" /><text x="0" y="32" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="84" fill="#FFF">NIEBLA MORTAL</text></g>
  <text x="980" y="1020" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="190" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke" transform="rotate(-4 980 1020)">30 DÍAS</text>
  <Vignette o={0.5} /></svg></AbsoluteFill>;
// sr06 · miniatura: horda de zombis en el patio empujando la reja, Nico asustado (energía 9%), Don Ramiro con linterna, «30 DÍAS» + píldora «BROTE ZOMBI»
const ThumbSR06 = () => <AbsoluteFill style={{ background: '#1A0E20' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <BlurG s={6}>{SETS.patio(1.0).bg}</BlurG><rect width={W} height={H} fill="#FF6A1E" opacity="0.28" /><rect width={W} height={H} fill="#2A0E2A" opacity="0.15" />
  <Glow x={960} y={330} r={900} c="#FF8A3D" o={0.42} />
  <g transform="translate(0 -40)">{[[1080, 500, 0.62, 3], [1300, 490, 0.6, 6], [1500, 505, 0.64, 1], [1720, 495, 0.6, 4], [900, 495, 0.58, 2], [1880, 510, 0.62, 5]].map(([x, y, sc, k]) => <Zombi key={k} x={x} y={y} s={sc} t={k * 0.6} k={k} />)}</g>
  <g>{[[1180, 760, 0.95, 0], [1460, 770, 1.0, 7], [1740, 760, 0.95, 2], [1000, 780, 0.9, 5]].map(([x, y, sc, k]) => <Zombi key={k} x={x} y={y} s={sc} t={k * 0.6 + 0.3} k={k} />)}</g>
  <g opacity="0.95">{Array.from({ length: 15 }).map((_, k) => <rect key={k} x={820 + k * 75} y={350} width="14" height="480" fill="#2B2B33" stroke={OUT} strokeWidth="4" />)}<rect x={810} y={340} width={1110} height={22} fill="#2B2B33" stroke={OUT} strokeWidth="5" /><rect x={810} y={600} width={1110} height={18} fill="#2B2B33" stroke={OUT} strokeWidth="5" /></g>
  <g>{[[1240, 930, 1.25, 1], [1620, 950, 1.3, 3]].map(([x, y, sc, k]) => <Zombi key={k} x={x} y={y} s={sc} t={k * 0.5} k={k} />)}</g>
  <Char k="G" exp="asustado" x={700} y={700} s={1.3} t={0.4} />
  <Char k="N" exp="asustado" x={330} y={640} s={1.75} t={0.2} />
  <Tiemblo x={330} y={510} s={1.6} t={0.3} />
  <Etiqueta x={330} y={150} val="ENERGÍA 9%#r" t={2} s={1.3} />
  <g transform="translate(1390 120) rotate(3)"><rect x="-370" y="-70" width="740" height="140" rx="70" fill="#E8262E" stroke={OUT} strokeWidth="12" /><text x="0" y="32" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="86" fill="#FFF">BROTE ZOMBI</text></g>
  <text x="960" y="1020" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="190" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke" transform="rotate(-4 960 1020)">30 DÍAS</text>
  <Vignette o={0.45} /></svg></AbsoluteFill>;
// sr05 · miniatura: Nico (energía 7%) vs Don Ramiro (sospecha 100%) en el búnker, «30 DÍAS»
const ThumbSR05 = () => <AbsoluteFill style={{ background: '#120A26' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <BlurG s={5}>{SETS.bunker(2.0).bg}</BlurG><rect width={W} height={H} fill="#140A2E" opacity="0.12" />
  <Glow x={520} y={540} r={640} c="#FFB13B" o={0.34} /><Glow x={1420} y={540} r={620} c="#FF4F7B" o={0.30} />
  <Char k="MQ" exp="normal" x={960} y={640} s={1.05} t={0.5} />
  <Char k="G" exp="enojado" x={1430} y={600} s={1.6} t={0.4} />
  <Char k="N" exp="asustado" x={500} y={590} s={1.75} t={0.2} />
  <Tiemblo x={500} y={460} s={1.6} t={0.3} />
  <Etiqueta x={500} y={125} val="7%#r" t={2} s={1.75} />
  <Etiqueta x={1430} y={125} val="SOSPECHA 100%#r" t={2} s={1.15} />
  <text x="960" y="1010" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="170" fill="#FFD23F" stroke={OUT} strokeWidth="24" paintOrder="stroke" transform="rotate(-4 960 1010)">30 DÍAS</text>
  <Vignette o={0.45} /></svg></AbsoluteFill>;
// sr04 · miniatura: Nico (energía 9%) vs Don Ramiro (sospecha 100%) en el museo de noche, «30 DÍAS»
const ThumbSR04 = () => <AbsoluteFill style={{ background: '#120A26' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <BlurG s={5}>{SETS.museo2(1.0).bg}</BlurG><rect width={W} height={H} fill="#140A2E" opacity="0.15" />
  <Glow x={520} y={540} r={640} c="#FFB13B" o={0.34} /><Glow x={1420} y={540} r={620} c="#FF4F7B" o={0.30} />
  <Char k="MQ" exp="normal" x={960} y={640} s={1.05} t={0.5} />
  <Char k="G" exp="enojado" x={1430} y={600} s={1.6} t={0.4} />
  <Char k="N" exp="asustado" x={500} y={590} s={1.75} t={0.2} />
  <Tiemblo x={500} y={460} s={1.6} t={0.3} />
  <Etiqueta x={500} y={125} val="9%#r" t={2} s={1.75} />
  <Etiqueta x={1430} y={125} val="SOSPECHA 100%#r" t={2} s={1.15} />
  <text x="960" y="1010" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="170" fill="#FFD23F" stroke={OUT} strokeWidth="24" paintOrder="stroke" transform="rotate(-4 960 1010)">30 DÍAS</text>
  <Vignette o={0.45} /></svg></AbsoluteFill>;
// sr03 · miniatura: Nico (energía 11%) vs Don Ramiro (sospecha 100%) en el colegio de noche, «7 DÍAS»
const ThumbSR03 = () => <AbsoluteFill style={{ background: '#120A26' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <BlurG s={5}>{SETS.biblio(1.0).bg}</BlurG><rect width={W} height={H} fill="#140A2E" opacity="0.2" />
  <Glow x={520} y={540} r={640} c="#FFB13B" o={0.34} /><Glow x={1420} y={540} r={620} c="#FF4F7B" o={0.30} />
  <Char k="MQ" exp="normal" x={960} y={640} s={1.05} t={0.5} />
  <Char k="G" exp="enojado" x={1430} y={600} s={1.6} t={0.4} />
  <Char k="N" exp="asustado" x={500} y={590} s={1.75} t={0.2} />
  <Tiemblo x={500} y={460} s={1.6} t={0.3} />
  <Etiqueta x={500} y={125} val="11%#r" t={2} s={1.75} />
  <Etiqueta x={1430} y={125} val="SOSPECHA 100%#r" t={2} s={1.15} />
  <text x="960" y="1010" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="170" fill="#FFD23F" stroke={OUT} strokeWidth="24" paintOrder="stroke" transform="rotate(-4 960 1010)">7 DÍAS</text>
  <Vignette o={0.45} /></svg></AbsoluteFill>;
// sr02 · miniatura: Nico (energía 8%) vs Don Ramiro (sospecha 100%) en la puerta 12, «30 DÍAS»
const ThumbSR02 = () => <AbsoluteFill style={{ background: '#120A26' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <BlurG s={5}>{SETS.aero(3.2).bg}</BlurG><rect width={W} height={H} fill="#140A2E" opacity="0.12" />
  <Glow x={520} y={540} r={640} c="#FFB13B" o={0.34} /><Glow x={1420} y={540} r={620} c="#FF4F7B" o={0.30} />
  <Char k="MQ" exp="normal" x={960} y={640} s={1.05} t={0.5} />
  <Char k="G" exp="enojado" x={1430} y={600} s={1.6} t={0.4} />
  <Char k="N" exp="asustado" x={500} y={590} s={1.75} t={0.2} />
  <Tiemblo x={500} y={460} s={1.6} t={0.3} />
  <Etiqueta x={500} y={125} val="8%#r" t={2} s={1.75} />
  <Etiqueta x={1430} y={125} val="SOSPECHA 100%#r" t={2} s={1.15} />
  <text x="960" y="1010" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="170" fill="#FFD23F" stroke={OUT} strokeWidth="24" paintOrder="stroke" transform="rotate(-4 960 1010)">30 DÍAS</text>
  <Vignette o={0.45} /></svg></AbsoluteFill>;
// sr01 · miniatura: Nico (cordura 9%) vs Don Ramiro (sospecha 100%), 2 números de neón y 2 palabras
const ThumbSR01 = () => <AbsoluteFill style={{ background: '#120A26' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <BlurG s={5}>{SETS.mall(1.0).bg}</BlurG><rect width={W} height={H} fill="#140A2E" opacity="0.15" />
  <Glow x={520} y={540} r={640} c="#FFB13B" o={0.34} /><Glow x={1420} y={540} r={620} c="#FF4F7B" o={0.30} />
  <Char k="MQ" exp="normal" x={960} y={640} s={1.05} t={0.5} />
  <Char k="G" exp="enojado" x={1430} y={600} s={1.6} t={0.4} />
  <Char k="N" exp="asustado" x={500} y={590} s={1.75} t={0.2} />
  <Tiemblo x={500} y={460} s={1.6} t={0.3} />
  <Etiqueta x={500} y={125} val="9%#r" t={2} s={1.75} />
  <Etiqueta x={1430} y={125} val="SOSPECHA 100%#r" t={2} s={1.15} />
  <text x="960" y="1010" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="170" fill="#FFD23F" stroke={OUT} strokeWidth="24" paintOrder="stroke" transform="rotate(-4 960 1010)">1 AÑO</text>
  <Vignette o={0.45} /></svg></AbsoluteFill>;
const Thumb41 = () => <AbsoluteFill style={{ background: '#120A26' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <BlurG s={5}>{SETS.salon(1.0).bg}</BlurG><rect width={W} height={H} fill="#140A2E" opacity="0.2" />
  <Glow x={500} y={520} r={620} c="#FFD23F" o={0.30} /><Glow x={1430} y={520} r={600} c="#5CFF9A" o={0.30} />
  <Char k="S" exp="sonrisa" x={1420} y={590} s={1.55} t={0.4} />
  <Char k="X" exp="asustado" x={500} y={580} s={1.75} t={0.2} />
  <Tiemblo x={500} y={450} s={1.6} t={0.3} />
  <Etiqueta x={500} y={125} val="100 IQ#d" t={2} s={1.75} />
  <Etiqueta x={1420} y={125} val="151 IQ#v" t={2} s={1.75} />
  <text x="960" y="620" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="150" fill="#fff" stroke={OUT} strokeWidth="22" paintOrder="stroke" transform="rotate(-6 960 620)">VS</text>
  <Vignette o={0.45} /></svg></AbsoluteFill>;
// ---------- v41 · ESCENA 2.5D a 60 fps (estilo aprobado por el dueño el 5 dic 2026) ----------
// Fondo partido en pared (z -900) y piso (plano horizontal con la parte baja del mismo fondo), público en capa intermedia,
// personajes 2D como recortes parados en el piso y cámara 3D por tipo de plano. Efectos, nubes, etiquetas y subtítulos van
// encima, en pantalla, ubicados con la proyección real de cada cabeza. Cada capa recibe la cámara por separado (sin ordenar profundidad).
const PISO = { aero: 800, mall: 800, cuarto: 820, noche: 820, cocina: 760, calle: 760, entrada: 920, salon: 800, pasillo: 800, comedor: 760, patio: 700, biblio: 820, londres: 760, refugio: 760, bletchley: 760, museo: 780, balcon: 740, fiesta: 800, gimnasio: 740, azotea: 640, lab: 760, enfermeria: 780, musica: 760, conserje: 780, escalera: 900, neutro: 880 };
const PER = 1200, FLY = 300, ZPARED = -900, ANCHO = 6200, OY = 0.45;
const camStr = (c) => `translateZ(${c.dz}px) rotateX(${-c.rx}deg) rotateY(${c.ry}deg) translate3d(${-c.px}px, ${-c.py}px, 0px)`;
const proj25 = (c, x, y, z) => { const X = x - c.px, Y = y - c.py, a = c.ry * Math.PI / 180, b = -c.rx * Math.PI / 180;
  const x1 = X * Math.cos(a) + z * Math.sin(a), z1 = -X * Math.sin(a) + z * Math.cos(a);
  const y2 = Y * Math.cos(b) - z1 * Math.sin(b), z2 = Y * Math.sin(b) + z1 * Math.cos(b) + c.dz;
  const k = PER / (PER - z2), ox = W / 2, oy = H * OY; return { x: ox + (W / 2 + x1 - ox) * k, y: oy + (H / 2 + y2 - oy) * k, k }; };
const wpos = (c, i) => ({ x: (c.x - 0.5) * 1500, z: [0, -70, 40][i % 3] });
// cámara por tipo de plano (dz: acercar; py: altura del centro de mirada; ry: giro; rx: inclinación). e = avance del plano 0→1
const mano = (c, t) => ({ ...c, px: c.px + Math.sin(t * 0.83) * 7 + Math.sin(t * 2.1) * 2, py: c.py + Math.sin(t * 0.61 + 1) * 5, ry: c.ry + Math.sin(t * 0.47 + 2) * 0.5, rx: c.rx + Math.sin(t * 0.71) * 0.3 });
const cam25 = (base, fx, nch, e, dir, h) => { const sw = (a, b) => a + (b - a) * e;
  if (base === 'gp') return { dz: sw(-1050, -940), py: -330, px: sw(-dir * 60, dir * 60), ry: sw(-dir * 9, dir * 7), rx: 5 };
  if (base === 'pp') return { dz: sw(170, 250), py: -650, px: fx - dir * 90, ry: sw(dir * 6, dir * 3), rx: 2 };
  if (base === 'ojos') return { dz: sw(610, 660), py: -705, px: fx, ry: dir * 2, rx: 1 };
  if (base === 'low') return { dz: sw(-300, -220), py: -380, px: fx * 0.8, ry: sw(dir * 7, dir * 3), rx: -9 };
  if (base === 'ots') return { dz: sw(120, 190), py: -640, px: fx + dir * 60, ry: dir * 14, rx: 2 };
  if (base === 'sil') return { dz: sw(-620, -540), py: -400, px: fx * 0.5, ry: sw(-dir * 4, dir * 4), rx: 3 };
  return { dz: sw(nch > 1 ? -600 : -420, nch > 1 ? -520 : -350), py: -640, px: fx * (nch > 1 ? 0.3 : 0.75), ry: sw(-dir * (5 + h % 4), dir * 4), rx: 4 }; };
const Capa3 = ({ cam, x, y, z, w, h, ry = 0, children, style }) => <div style={{ position: 'absolute', left: W / 2, top: H / 2, width: w, height: h, transformOrigin: '0 0', transform: `${cam} translate3d(${x - w / 2}px, ${y - h}px, ${z}px) translate(${w / 2}px, ${h}px) rotateY(${ry}deg) translate(${-w / 2}px, ${-h}px)`, ...style }}>{children}</div>;
const Carta25 = ({ c, L, t, ph, sil, extra, face = 0, walk = null, auto = false }) => { const x = 380, y = 200, ex = c.exp;
  const marks = ex === 'sorprendido' ? <Bang x={x + 170} y={y - 190} s={0.5} t={t} /> : ex === 'sonrojado' ? <Corazones x={x} y={y - 200} s={1} t={t} /> : ex === 'preocupado' || ex === 'llorando' ? <Tiemblo x={x} y={y - 120} s={1} t={t} /> : null;
  return <svg width={760} height={1060} viewBox="0 0 760 1060" style={{ display: 'block', overflow: 'visible', filter: extra || 'drop-shadow(12px 16px 0 rgba(30,15,10,0.22))' }}>
    <Lit L={L} s={1} sil={sil}><Char inv={c.inv} k={c.k} exp={ex} pose={c.pose} x={x} y={y} s={1} t={t} ph={ph} flip={c.flip} face={face} walk={walk} auto={auto} /></Lit>{!sil && marks}</svg>; };
const Scene25 = ({ i }) => {
  const f = useCurrentFrame(); const sc = D[i]; const t = f / 60;
  const pls = planesOf(sc); const pl = pls.find((x) => t >= x.a && t < x.b) || pls[pls.length - 1];
  const o0 = parse(pl.v);
  if (pl.v === 'tit' || !o0.chars.length) return <Scene i={i} at={Math.min(0.9999, t * 30 / sc.frames)} />;
  TALK.words = sc.words || []; TALK.ts = t; TALK.who = ((sc.planos || [])[pl.i] || {}).dice || null;
  const lt = t - pl.a, ld = pl.b - pl.a, e = eo(lt / Math.max(0.5, ld));
  const tipo = pl.tipo || 'pm', base = tipo.replace(/\d/, ''), fi = Number((tipo.match(/\d/) || ['0'])[0]) % o0.chars.length, foco = o0.chars[fi];
  const h2 = hash(pl.v + pl.j + i), dir = h2 % 2 ? 1 : -1;
  // v42 · caminar: en planos abiertos el personaje entra caminando al empezar el plano; en planos largos da unos pasos a mitad del plano
  const abierto = base === 'gp' || base === 'pm' || base === 'low' || base === 'sil';
  const W0 = o0.chars.map((c, k) => { const w = { ...c, ...wpos(c, k) }; let off = 0, on = 0, ph = 0;
    if (abierto) { const lado = w.x < -10 ? -1 : w.x > 10 ? 1 : (k % 2 ? 1 : -1), dur = 1.05 + 0.2 * (k % 2), t0 = 0.12 * k;
      if (pl.j === 0 || (h2 + k) % 3 === 0) { const u = cl((lt - t0) / dur); off += lado * 300 * (1 - eio(u)); if (u < 1 && lt >= t0) { on = Math.sin(Math.PI * u) ** 0.5; ph = (lt - t0) * Math.PI * 3.6; } }
      if (ld > 2.6 && (h2 >> 2) % 2 === k % 2) { const t1 = 1.4 + (k % 2) * 0.3, u = cl((lt - t1) / 0.9), d = -lado * 90; off += d * eio(u); if (u > 0 && u < 1) { on = Math.max(on, Math.sin(Math.PI * u) ** 0.5); ph = (lt - t1) * Math.PI * 3.6; } } }
    return { ...w, x: w.x + off, walk: on > 0.02 ? { on, ph } : null }; });
  const fx = W0[fi].x;
  const habla = W0.find((w) => w.k === TALK.who);
  const caraDe = (w) => !habla || habla.k === w.k ? 0 : Math.sign(habla.x - w.x);
  const cam = mano(cam25(base, fx, o0.chars.length, e, dir, h2), t); const cs = camStr(cam);
  G25.on = true; G25.sc = proj25(cam, fx, FLY - 860, W0[fi].z).k * 1.0;
  G25.cabeza = (c) => { const q = W0.find((w) => w.k === c.k); return q ? proj25(cam, q.x, FLY - 860, q.z) : null; };
  const S = shotOf(pl, lt, ld, i); G25.on = false; const P = S.parts;
  const fy = PISO[o0.lugar] || 800, hasFloor = fy < 1075, wallH = ANCHO * fy / 1920;
  // golpes de pantalla como en 2D: latigazo, temblor, flash, negro
  const ent = 1 - eo(cl(lt / 0.22));
  const trn = (i === 0 && pl.i === 0 && pl.j === 0) ? 'corte' : S.tr || (pl.i === 0 && pl.j === 0 && i > 0 ? 'negro' : pl.j === 0 && S.kwOn ? 'latigo' : base === 'ojos' || base === 'sil' ? 'flash' : 'corte');
  const whip = trn === 'latigo' ? dir * 240 * ent : 0, kick = 1 + (trn === 'latigo' ? 0.12 : 0.03) * (1 - eo(cl(lt / 0.2)));
  const shk = S.shT >= 0 && S.shT < 0.5 ? (1 - S.shT / 0.5) * 20 : 0, sx = shk * Math.sin(t * 95), sy = shk * Math.cos(t * 81);
  // v42 · transición con cámara borrosa en CADA corte: 0,12 s de salida + 0,34 s de entrada (≈0,45 s), con barrido y un leve zoom
  const tb = transB(i, pl, lt, ld, dir); const blur = Math.max(trn === 'latigo' ? Math.max(0, 14 * (1 - lt / 0.14)) : 0, tb.b);
  const negro = 0, flash = trn === 'flash' ? 0.6 * (1 - cl(lt / 0.16)) : 0;
  const L = P.L, sil = base === 'sil';
  const orden = W0.map((c, k) => ({ c, k })).sort((a, b) => a.c.z - b.c.z);
  const otro = base === 'ots' ? W0.find((c, k) => k !== fi) : null;
  return <AbsoluteFill style={{ background: '#140E1A', overflow: 'hidden' }}>
    <div style={{ position: 'absolute', inset: 0, perspective: PER, perspectiveOrigin: `50% ${OY * 100}%`, transform: `translate(${whip + sx + tb.dx}px, ${sy}px) scale(${kick * tb.z})`, filter: `${blur > 0.3 ? `url(#mb42) ` : ''}saturate(${(L || {}).sat || 1}) contrast(1.12) brightness(0.98)` }}>
      <Capa3 cam={cs} x={0} y={FLY} z={ZPARED} w={ANCHO} h={wallH}><svg width="100%" height="100%" viewBox={`0 0 1920 ${fy}`} preserveAspectRatio="none" style={{ display: 'block' }}>{P.setBg}{P.lookBg}</svg></Capa3>
      {hasFloor && <div style={{ position: 'absolute', left: W / 2, top: H / 2, width: ANCHO, height: 1700, transformOrigin: '0 0', transform: `${cs} translate3d(${-ANCHO / 2}px, ${FLY}px, ${ZPARED}px) rotateX(90deg)` }}>
        <svg width="100%" height="100%" viewBox={`0 ${fy} 1920 ${1080 - fy}`} preserveAspectRatio="none" style={{ display: 'block' }}>{P.setBg}</svg>
        {W0.map((c) => <div key={c.k} style={{ position: 'absolute', left: ANCHO / 2 + c.x - 200, top: -ZPARED + c.z - 55, width: 400, height: 110, borderRadius: '50%', background: 'radial-gradient(rgba(40,20,10,0.5), rgba(40,20,10,0) 70%)' }} />)}
      </div>}
      {P.gente && <Capa3 cam={cs} x={0} y={FLY} z={-560} w={2900} h={1510}><svg width="100%" height="100%" viewBox="0 0 1920 1000" preserveAspectRatio="xMidYMax meet" style={{ display: 'block' }}>{P.zombi ? <Zombis t={lt} n={9} /> : <Gente t={lt} n={9} />}</svg></Capa3>}
      {orden.map(({ c, k }) => <Capa3 key={c.k} cam={cs} x={c.x} y={FLY} z={c.z} w={760} h={1060} ry={c.x < -10 ? 7 : c.x > 10 ? -7 : 0}><Carta25 c={c} L={L} t={lt} ph={k * 1.3} sil={sil} face={caraDe(c)} walk={c.walk} auto /></Capa3>)}
      {otro && <Capa3 cam={cs} x={fx - dir * 520} y={FLY + 120} z={460} w={760} h={1060}><Carta25 c={{ ...otro, exp: 'normal' }} L={L} t={lt} ph={2} extra="blur(9px) brightness(0.35) saturate(0.6)" /></Capa3>}
    </div>
    <MB b={blur} />
    {abierto && P.setFg && h2 % 3 !== 0 && <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: 'absolute', inset: 0, filter: blur > 0.3 ? 'url(#mb42)' : undefined }}><g transform={`translate(${-cam.px * 0.35 + tb.dx * 1.4} 0) scale(1.06) translate(-50 -30)`}>{P.setFg}</g></svg>}
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: 'absolute', inset: 0 }}>
      <Bokeh t={t} px={cam.px} nite={(L || {}).nite} />
      {P.hearts}{P.fxNode}{P.nubeNode}{P.brillo}
      {L && <LookTop L={L} />}{S.imp}{S.kw}
      <Vignette o={0.55} /><Grain o={0.06} seed={i} />{S.bars && <Bars />}
      {negro > 0 && <rect width={W} height={H} fill="#000" opacity={negro} />}{flash > 0 && <rect width={W} height={H} fill="#FFF8E8" opacity={flash} />}
      <defs><linearGradient id="sb25" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity="0.6" /></linearGradient></defs><rect y="860" width={W} height="220" fill="url(#sb25)" />
      {S.ui}
    </svg>
    <Chip c={(sc.p || {}).chip} />
    <Subs sc={sc} t={t} pl={pl} />
  </AbsoluteFill>;
};
const Thumb = () => <AbsoluteFill style={{ background: '#120A26' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  {SETS.balcon(1.2).bg}<rect width={W} height={H} fill="#1A0A3A" opacity="0.35" />
  <Glow x={560} y={420} r={560} c="#38E8FF" o={0.35} /><Glow x={1450} y={520} r={500} c="#FF3FA4" o={0.38} />
  <g opacity="0.9">{Array.from({ length: 16 }).map((_, k) => <COIN key={k} x={80 + rnd(k + 3) * 1760} y={60 + rnd(k + 8) * 560} r={22 + rnd(k) * 22} rot={k * 37} sq={0.4 + rnd(k + 1) * 0.6} />)}</g>
  <Char k="S" exp="sonrojado" x={1460} y={600} s={1.25} t={0.4} />
  <Char k="X" exp="sorprendido" x={520} y={620} s={1.6} t={0.2} />
  <Rayo x1={600} y1={380} x2={1400} y2={420} t={1.2} />
  <COIN x={980} y={560} r={90} rot={-14} />
  <text x="1460" y="200" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="64" fill="#fff" stroke={OUT} strokeWidth="12" paintOrder="stroke">"te quiero…"</text>
  <text x="70" y="1010" fontFamily={FONT} fontWeight="900" fontSize="118" fill="#fff" stroke={OUT} strokeWidth="20" paintOrder="stroke">¿<tspan fill="#FFD23F">como amigo</tspan>?..</text>
  <Vignette o={0.4} /></svg></AbsoluteFill>;
const Arrow = ({ d, c = '#fff' }) => <path d={d} fill="none" stroke={c} strokeWidth="14" strokeLinecap="round" strokeLinejoin="round" style={{ filter: 'drop-shadow(0 0 0 #000)' }} />;
const Lbl = ({ x, y, txt, c, sz = 120, rot = 0 }) => <text x={x} y={y} textAnchor="middle" transform={`rotate(${rot} ${x} ${y})`} fontFamily={FONT} fontWeight="900" fontSize={sz} fill={c} stroke={OUT} strokeWidth="22" paintOrder="stroke">{txt}</text>;
const Thumb2 = () => <AbsoluteFill style={{ background: '#120A26' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  {SETS.balcon(1.2).bg}<rect width={W} height={H} fill="#2A0A4A" opacity="0.45" />
  <Glow x={620} y={520} r={620} c="#38E8FF" o={0.45} /><Glow x={1340} y={520} r={620} c="#FF3FA4" o={0.55} />
  <g opacity="0.95">{Array.from({ length: 8 }).map((_, k) => <COIN key={k} x={60 + rnd(k + 3) * 1800} y={300 + rnd(k + 8) * 500} r={26 + rnd(k) * 26} rot={k * 37} sq={0.4 + rnd(k + 1) * 0.6} />)}</g>
  <Char k="S" exp="sonrojado" x={1390} y={720} s={2.35} t={0.4} />
  <Char k="X" exp="sorprendido" x={540} y={740} s={2.5} t={0.2} />
  <Glow x={965} y={560} r={220} c="#FFD23F" o={0.6} />
  <COIN x={965} y={560} r={100} rot={-14} />
  <Lbl x={965} y={745} txt="+$1" c="#7CFF6B" sz={110} rot={-6} />
  <Lbl x={250} y={190} txt="TÚ" c="#fff" sz={150} rot={-6} />
  <Arrow d="M300 230 Q 380 300 400 360 M400 360 l -50 -10 M400 360 l 5 -50" />
  <Lbl x={1580} y={170} txt="TU CRUSH" c="#FF3FA4" sz={130} rot={4} />
  <Arrow d="M1640 210 Q 1600 290 1530 340 M1530 340 l 50 -2 M1530 340 l 12 -48" />
  <Vignette o={0.35} /></svg></AbsoluteFill>;
const MiniChat = ({ x, y, s }) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(4)`}><Glow x={0} y={0} r={520} c="#B79CFF" o={0.55} />
  <rect x="-260" y="-470" width="520" height="940" rx="60" fill="#14121C" stroke={OUT} strokeWidth="14" /><rect x="-232" y="-430" width="464" height="860" rx="40" fill="#F4F2FA" />
  <rect x="-232" y="-430" width="464" height="120" fill="#B79CFF" /><circle cx="-165" cy="-370" r="36" fill="#FFE2D0" stroke={OUT} strokeWidth="4" /><text x="-112" y="-356" fontFamily={FONT} fontWeight="900" fontSize="42" fill="#fff">Sofía ⭐</text>
  <rect x="-215" y="-200" width="430" height="210" rx="36" fill="#fff" stroke="#D8D2EA" strokeWidth="5" />
  <text x="-190" y="-122" fontFamily={FONT} fontWeight="900" fontSize="50" fill="#2A2238">te quiero…</text><text x="-190" y="-52" fontFamily={FONT} fontWeight="900" fontSize="50" fill="#7E62D6">como amigo 💛</text>
  <text x="200" y="60" textAnchor="end" fontFamily={FONT} fontWeight="700" fontSize="32" fill="#9A94A8">Visto 9:47 p. m.</text></g>;
const Thumb3 = () => <AbsoluteFill style={{ background: '#120A26' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
  <defs><filter id="tb3"><feGaussianBlur stdDeviation="6" /></filter></defs>
  {SETS.balcon(1.2).bg}<rect width={W} height={H} fill="#2A0A4A" opacity="0.4" />
  <Glow x={430} y={560} r={620} c="#38E8FF" o={0.5} /><Glow x={1500} y={560} r={620} c="#FF3FA4" o={0.6} />
  <g filter="url(#tb3)" opacity="0.9"><Char k="C" exp="enojado" x={1830} y={560} s={1.25} t={0.7} flip /></g>
  <g transform="rotate(-9 1480 700)"><Char k="S" exp="riendo" x={1480} y={760} s={2.3} t={0.4} /></g>
  <Char k="X" exp="sorprendido" x={430} y={780} s={2.45} t={0.2} />
  <Bang x={720} y={250} s={0.9} />
  <MiniChat x={985} y={560} s={0.56} />
  <Glow x={880} y={800} r={200} c="#FFD23F" o={0.7} />
  <path d="M880 560 v120 M840 590 v80 M920 600 v70" stroke="#fff" strokeWidth="8" strokeLinecap="round" opacity="0.7" />
  <COIN x={880} y={800} r={92} rot={-18} />
  <Lbl x={1080} y={960} txt="+$1" c="#7CFF6B" sz={120} rot={-6} />
  {[[1250, 300, 1.1], [1700, 380, 0.8], [1180, 470, 0.6]].map(([hx, hy, hs], k) => <path key={k} d={HEART} transform={`translate(${hx} ${hy}) scale(${hs})`} fill="#FF4F7B" stroke={OUT} strokeWidth="4" />)}
  <Lbl x={210} y={175} txt="TÚ" c="#fff" sz={150} rot={-6} />
  <Arrow d="M250 215 Q 300 280 330 330 M330 330 l -48 -14 M330 330 l 2 -50" />
  <Lbl x={1600} y={160} txt="TU CRUSH" c="#FF3FA4" sz={124} rot={4} />
  <Arrow d="M1560 200 Q 1530 260 1490 300 M1490 300 l 48 -6 M1490 300 l 8 -48" />
  <Vignette o={0.35} /></svg></AbsoluteFill>;
const Thumb4 = () => <AbsoluteFill style={{ background: '#120A26' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ filter: 'saturate(1.3) contrast(1.06)' }}>
  <defs><filter id="tb4"><feGaussianBlur stdDeviation="5" /></filter></defs>
  {SETS.pasillo(1.2).bg}<rect width={W} height={H} fill="#2A0A4A" opacity="0.5" />
  <Glow x={430} y={560} r={640} c="#38E8FF" o={0.5} /><Glow x={1480} y={560} r={640} c="#FF3FA4" o={0.6} />
  <g filter="url(#tb4)" opacity="0.85"><Char k="M" exp="riendo" x={1040} y={520} s={1.0} t={0.3} /><Char k="MT" exp="riendo" x={1840} y={560} s={1.0} t={0.6} /></g>
  <g opacity="0.9"><Corazon x={1050} y={330} val="1000" t={3} s={0.75} /><Corazon x={1830} y={350} val="90" t={3} s={0.7} /></g>
  <g style={{ filter: 'drop-shadow(0 0 5px #FF5FB4) drop-shadow(0 0 30px #FF5FB4)' }}><Char k="S" exp="normal" x={1440} y={760} s={2.25} t={0.4} /></g>
  <g style={{ filter: 'drop-shadow(0 0 5px #5FF0FF) drop-shadow(0 0 30px #5FF0FF)' }}><Char k="X" exp="sorprendido" x={430} y={790} s={2.45} t={0.2} /></g>
  <Bang x={740} y={330} s={0.85} t={2} />
  <g transform="translate(1440 190) scale(1.55)"><Glow x={0} y={0} r={200} c="#B04FFF" o={0.7} /><path d={HEART} transform="scale(1.9)" fill="#8A7AA8" stroke={OUT} strokeWidth="3.5" /><text x="0" y="14" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="56" fill="#fff" stroke={OUT} strokeWidth="5" paintOrder="stroke">???</text></g>
  <Lbl x={230} y={175} txt="TÚ" c="#fff" sz={150} rot={-6} />
  <Arrow d="M270 215 Q 320 280 350 330 M350 330 l -48 -14 M350 330 l 2 -50" />
  <Lbl x={1000} y={1010} txt="¿y el de ELLA?" c="#FFD23F" sz={104} rot={-3} />
  <Vignette o={0.35} /></svg></AbsoluteFill>;
const Llave = ({ x, y, s = 1, r = 0 }) => <g transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`}><Glow x={0} y={0} r={160} c="#FFD23F" o={0.7} /><circle cx="-60" cy="0" r="46" fill="none" stroke="#FFD23F" strokeWidth="22" /><circle cx="-60" cy="0" r="46" fill="none" stroke={OUT} strokeWidth="4" /><rect x="-14" y="-12" width="150" height="24" fill="#FFD23F" stroke={OUT} strokeWidth="4" /><rect x="90" y="10" width="18" height="34" fill="#FFD23F" stroke={OUT} strokeWidth="4" /><rect x="120" y="10" width="16" height="24" fill="#FFD23F" stroke={OUT} strokeWidth="4" /></g>;
const Thumb5 = () => <AbsoluteFill style={{ background: '#120A26' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ filter: 'saturate(1.3) contrast(1.06)' }}>
  {SETS.pasillo(1.2).bg}<rect width={W} height={H} fill="#0A1040" opacity="0.6" /><Glow x={1000} y={560} r={700} c="#FFF2C0" o={0.25} />
  <Glow x={450} y={560} r={600} c="#38E8FF" o={0.45} /><Glow x={1450} y={560} r={600} c="#FF3FA4" o={0.5} />
  <g transform="translate(960 150)"><rect x="-150" y="-90" width="300" height="180" rx="20" fill="#9A6A40" stroke={OUT} strokeWidth="8" /><path d="M-60 -60 Q-60 -150 0 -150 Q60 -150 60 -60" stroke="#B8BCC8" strokeWidth="22" fill="none" /><rect x="-80" y="-70" width="160" height="140" rx="18" fill="#E8B83A" stroke={OUT} strokeWidth="7" /><circle cx="0" cy="-10" r="16" fill={OUT} /></g>
  <g style={{ filter: 'drop-shadow(0 0 5px #FF5FB4) drop-shadow(0 0 30px #FF5FB4)' }}><Char k="S" exp="riendo" x={1450} y={760} s={2.2} t={0.4} /></g>
  <Llave x={1800} y={720} s={0.95} r={-60} />
  <g style={{ filter: 'drop-shadow(0 0 5px #5FF0FF) drop-shadow(0 0 30px #5FF0FF)' }}><Char k="X" exp="sorprendido" x={470} y={790} s={2.4} t={0.2} /></g>
  <Bang x={780} y={330} s={0.85} t={2} />
  <Lbl x={230} y={175} txt="TÚ" c="#fff" sz={140} rot={-6} />
  <Arrow d="M1700 330 Q 1810 420 1800 560 M1800 560 l -30 -40 M1800 560 l 34 -34" />
  <Lbl x={1600} y={300} txt="¿y esto?" c="#FFD23F" sz={80} rot={4} />
  <Lbl x={960} y={1010} txt="7 DÍAS ENCERRADOS" c="#FFD23F" sz={110} rot={-2} />
  <Vignette o={0.35} /></svg></AbsoluteFill>;

const Thumb6 = () => { const L = lookOf('salon'); return <AbsoluteFill style={{ background: '#120A26' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ filter: 'saturate(1.15) contrast(1.12)' }}>
  <BlurG s={8}>{SETS.salon(1).bg}</BlurG><rect width={W} height={H} fill="#0A0620" opacity="0.5" />
  <Glow x={1420} y={420} r={820} c="#8FE8FF" o={0.55} /><Glow x={420} y={520} r={600} c="#FFB46B" o={0.35} />
  {[0, 1, 2, 3].map((j) => <circle key={j} cx={1420} cy={490} r={230 + j * 105} fill="none" stroke="#8FE8FF" strokeWidth={12 - j * 2} opacity={0.75 - j * 0.15} />)}
  <path d="M700 420 C900 300 1100 300 1290 430" stroke="#8FE8FF" strokeWidth="16" fill="none" strokeDasharray="4 26" strokeLinecap="round" opacity="0.95" />
  <Lit L={{ ...L, key: '#8FE8FF', d: 1 }} s={1.85}><Char k="S" exp="picaro" x={1420} y={560} s={1.85} t={0.3} /></Lit>
  <Lit L={{ ...L, key: '#FFD9A8', d: -1 }} s={1.8}><Char k="X" exp="asustado" x={500} y={600} s={1.8} t={0.1} /></Lit>
  <Nube x={960} y={150} txt="es tan bonita…" t={2} s={1.05} />
  <text x="960" y="1010" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="150" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke">LEE TU MENTE</text>
  <g transform="translate(220 110) rotate(-8)"><rect x="-150" y="-56" width="300" height="100" rx="22" fill="#E8344A" stroke={OUT} strokeWidth="8" /><text y="16" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="58" fill="#fff">24 HORAS</text></g>
  <Vignette o={0.5} /></svg></AbsoluteFill>; };
const Thumb7 = () => { const L = lookOf('salon'); return <AbsoluteFill style={{ background: '#0A0618' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ filter: 'saturate(1.25) contrast(1.15)' }}>
  <BlurG s={12}>{SETS.salon(1).bg}</BlurG><rect width={W} height={H} fill="#07031A" opacity="0.62" />
  <Glow x={430} y={600} r={760} c="#FF4A5E" o={0.5} /><Glow x={1500} y={520} r={700} c="#38E8FF" o={0.6} />
  {[0, 1, 2, 3, 4].map((j) => <circle key={j} cx={1500} cy={470} r={170 + j * 95} fill="none" stroke="#8FE8FF" strokeWidth={14 - j * 2.4} opacity={0.85 - j * 0.15} />)}
  <Lit L={{ ...L, key: '#8FE8FF', d: 1 }} s={1.7}><g style={{ filter: 'drop-shadow(0 0 6px #5FF0FF) drop-shadow(0 0 34px #5FF0FF)' }}><Char k="S" exp="picaro" x={1500} y={600} s={1.7} t={0.3} /></g></Lit>
  <Lit L={{ ...L, key: '#FF8A8A', d: -1 }} s={2.5}><g style={{ filter: 'drop-shadow(0 0 6px #FF5F6E) drop-shadow(0 0 30px #FF5F6E)' }}><Char k="X" exp="asustado" x={470} y={640} s={2.5} t={0.1} /></g></Lit>
  <path d="M760 330 C960 210 1150 230 1330 360" stroke="#8FE8FF" strokeWidth="18" fill="none" strokeDasharray="4 28" strokeLinecap="round" />
  <Nube x={1010} y={190} txt="me gusta…" t={2} s={1.15} />
  <text x="960" y="1020" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="138" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke">LO ESCUCHÓ TODO</text>
  <Vignette o={0.6} /></svg></AbsoluteFill>; };
const Thumb8 = () => { const L = lookOf('salon'); return <AbsoluteFill style={{ background: '#0A0618' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ filter: 'saturate(1.2) contrast(1.14)' }}>
  <BlurG s={12}>{SETS.salon(1).bg}</BlurG><rect width={W} height={H} fill="#100626" opacity="0.6" />
  <Glow x={960} y={520} r={820} c="#B04FFF" o={0.55} /><Glow x={960} y={470} r={420} c="#8FE8FF" o={0.5} />
  {[0, 1, 2, 3].map((j) => <circle key={j} cx={960} cy={460} r={260 + j * 110} fill="none" stroke="#8FE8FF" strokeWidth={12 - j * 2.5} opacity={0.8 - j * 0.17} />)}
  <Lit L={{ ...L, key: '#C9F4FF', d: 1 }} s={2.3}><g style={{ filter: 'drop-shadow(0 0 6px #5FF0FF) drop-shadow(0 0 36px #B04FFF)' }}><Char k="S" exp="picaro" x={960} y={640} s={2.3} t={0.3} /></g></Lit>
  <Nube x={340} y={250} txt="me gusta…" t={2} s={0.95} />
  <Nube x={1500} y={250} txt="no pienses en ella" t={2} s={0.85} />
  <Lit L={{ ...L, key: '#FFD9A8', d: -1 }} s={1.25}><Char k="X" exp="asustado" x={250} y={700} s={1.25} t={0.1} /></Lit>
  <Bang x={420} y={470} s={0.7} t={2} />
  <text x="960" y="1015" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="160" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke">¿TE ESCUCHÓ?</text>
  <Vignette o={0.55} /></svg></AbsoluteFill>; };
const Thumb9 = () => { const L = lookOf('comedor'); return <AbsoluteFill style={{ background: '#0A0618' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ filter: 'saturate(1.25) contrast(1.14)' }}>
  <BlurG s={10}>{SETS.comedor(1).bg}</BlurG><rect width={W} height={H} fill="#0A0A2A" opacity="0.5" />
  <rect width={W} height={H} fill="#2A6BFF" opacity="0.22" style={{ mixBlendMode: 'color' }} />
  <Glow x={1400} y={560} r={640} c="#FF9A1E" o={0.45} /><Glow x={480} y={560} r={640} c="#38E8FF" o={0.45} />
  <Lit L={{ ...L, key: '#FFD8A8', d: 1 }} s={1.8}><Char k="S" exp="sorprendido" x={1430} y={620} s={1.8} t={0.3} /></Lit>
  <Jugo t={0.6} x={1510} y={620 + 140 * 1.8} s={1.2} />
  <Lit L={{ ...L, key: '#9FE8FF', d: -1 }} s={2.5}><g style={{ filter: 'drop-shadow(0 0 6px #5FF0FF) drop-shadow(0 0 30px #2A6BFF)' }}><Char k="X" exp="asustado" x={470} y={640} s={2.5} t={0.1} /></g></Lit>
  {Array.from({ length: 54 }).map((_, k) => <rect key={k} x="0" y={k * 20} width={W} height="3" fill="#000" opacity="0.14" />)}
  <rect x="0" y="300" width={W} height="34" fill="#fff" opacity="0.12" /><rect x="0" y="350" width={W} height="8" fill="#9FE8FF" opacity="0.3" />
  <g transform="translate(110 110)"><rect x="-50" y="-62" width="640" height="124" rx="22" fill="#0A0A18" opacity="0.85" stroke="#9FE8FF" strokeWidth="5" />
    <path d="M44 -36 L0 0 L44 36 Z M96 -36 L52 0 L96 36 Z" fill="#fff" />
    <text x="130" y="19" fontFamily={FONT} fontWeight="900" fontSize="54" fill="#fff" letterSpacing="3">REBOBINAR</text></g>
  <g transform="translate(1690 110)"><rect x="-170" y="-58" width="340" height="116" rx="20" fill="#0A0A18" opacity="0.85" stroke="#FFD23F" strokeWidth="5" />
    <text x="0" y="22" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="66" fill="#FFD23F">−00:10</text></g>
  <text x="830" y="1020" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="140" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke">SOLO QUEDA 1</text>
  <Vignette o={0.55} /></svg></AbsoluteFill>; };
const Thumb10 = () => { const L = lookOf('patio'); return <AbsoluteFill style={{ background: '#0A0618' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ filter: 'saturate(1.25) contrast(1.14)' }}>
  <BlurG s={10}>{SETS.patio(1).bg}</BlurG><rect width={W} height={H} fill="#140A02" opacity="0.45" />
  <Glow x={560} y={520} r={760} c="#FFC83D" o={0.55} /><Glow x={1480} y={560} r={600} c="#FF7AB0" o={0.35} />
  {[0, 1, 2].map((j) => <circle key={j} cx={560} cy={470} r={300 + j * 120} fill="none" stroke="#FFE27A" strokeWidth={14 - j * 4} opacity={0.75 - j * 0.2} />)}
  <Monedas t={0.9} />
  <Lit L={{ ...L, key: '#FFE8B0', d: 1 }} s={1.5}><Char k="S" exp="sorprendido" x={1500} y={640} s={1.5} t={0.3} /></Lit>
  <Lit L={{ ...L, key: '#FFE27A', d: -1 }} s={2.5}><g style={{ filter: 'drop-shadow(0 0 8px #FFD23F) drop-shadow(0 0 34px #FFB000)' }}><Char k="X" exp="sorprendido" x={560} y={640} s={2.5} t={0.1} /></g></Lit>
  <Arrow d="M1080 300 C980 300 930 330 880 380" c="#fff" /><path d="M870 330 L872 392 L930 372" fill="none" stroke="#fff" strokeWidth="14" strokeLinecap="round" strokeLinejoin="round" />
  <Lbl x={1170} y={330} txt="TÚ" c="#FFD23F" sz={130} rot={-6} />
  <text x="960" y="1020" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="150" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke">SE CUMPLE TODO</text>
  <Vignette o={0.5} /></svg></AbsoluteFill>; };
const Thumb11 = () => { const L = lookOf('cuarto'); return <AbsoluteFill style={{ background: '#0A0618' }}><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ filter: 'saturate(1.25) contrast(1.14)' }}>
  <BlurG s={10}>{SETS.cuarto(1).bg}</BlurG><rect width={W} height={H} fill="#12061E" opacity="0.5" />
  <Glow x={560} y={520} r={760} c="#FF4FB8" o={0.5} /><Glow x={1480} y={560} r={620} c="#38E8FF" o={0.4} />
  <g transform="translate(1010 470)" opacity="0.95">
    <path d="M-120 -60 A 150 150 0 0 1 120 -60" fill="none" stroke="#38E8FF" strokeWidth="26" strokeLinecap="round" /><path d="M95 -105 L128 -52 L68 -40" fill="none" stroke="#38E8FF" strokeWidth="22" strokeLinecap="round" strokeLinejoin="round" />
    <path d="M120 60 A 150 150 0 0 1 -120 60" fill="none" stroke="#FF4FB8" strokeWidth="26" strokeLinecap="round" /><path d="M-95 105 L-128 52 L-68 40" fill="none" stroke="#FF4FB8" strokeWidth="22" strokeLinecap="round" strokeLinejoin="round" /></g>
  <Lit L={{ ...L, key: '#C8F4FF', d: 1 }} s={1.5}><Char k="X" exp="picaro" x={1500} y={640} s={1.5} t={0.3} /></Lit>
  <Lit L={{ ...L, key: '#FFC8E8', d: -1 }} s={2.5}><g style={{ filter: 'drop-shadow(0 0 8px #FF7AC8) drop-shadow(0 0 34px #FF4FB8)' }}><Char k="S" exp="asustado" x={560} y={640} s={2.5} t={0.1} /></g></Lit>
  <Arrow d="M1080 250 C980 250 930 280 880 330" c="#fff" /><path d="M870 280 L872 342 L930 322" fill="none" stroke="#fff" strokeWidth="14" strokeLinecap="round" strokeLinejoin="round" />
  <Lbl x={1170} y={280} txt="TÚ" c="#FFD23F" sz={130} rot={-6} />
  <text x="960" y="1020" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="160" fill="#FFD23F" stroke={OUT} strokeWidth="26" paintOrder="stroke">ERES ELLA</text>
  <Vignette o={0.5} /></svg></AbsoluteFill>; };
const Sheet = ({ at }) => { const f = useCurrentFrame(); return <Scene i={f % D.length} at={at} />; };

// ---------- vertical 9:16 (rama verticales-sin-resolver) ----------
// La escena 2.5D de 1920x1080 se escala a lo alto (x1.78) y se centra: queda un plano medio con los personajes al centro.
// Los subtítulos se dibujan aparte, en la zona segura (centro, lejos de los botones de Shorts).
const VW = 1080, VH = 1920, VS = VH / H;
const SubsV = ({ sc, t, pl }) => {
  const words = sc.words || []; if (!pl || !words.length) return null;
  const P = sc.planos; const tot = P.reduce((s, p) => s + p.f.split(/\s+/).length, 0); let acc = 0, a0 = 0, n = 0;
  P.forEach((p, i) => { const c = p.f.split(/\s+/).length; if (i === pl.i) { a0 = acc; n = c; } acc += c; });
  const fw = pl.f.split(/\s+/); const r = words.length / tot;
  let cur = 0; for (let k = 0; k < n; k++) { const wi = Math.min(words.length - 1, Math.round((a0 + k) * r)); if (words[wi] && t >= words[wi][1] - 0.05) cur = k; }
  const g = Math.floor(cur / 3) * 3; const chunk = fw.slice(g, g + 3);
  return <div style={{ position: 'absolute', top: 1260, width: '100%', textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 84, lineHeight: 1.1, color: '#fff', textTransform: 'uppercase', textShadow: '0 0 10px #000, 0 6px 0 #1A1424, 0 -3px 0 #1A1424, 5px 0 0 #1A1424, -5px 0 0 #1A1424', padding: '0 110px', boxSizing: 'border-box' }}>
    {chunk.map((w, j) => <span key={j} style={{ color: g + j === cur ? '#FFD23F' : '#fff', padding: '0 20px', display: 'inline-block', transform: g + j === cur ? 'scale(1.06)' : 'none' }}>{w}</span>)}</div>;
};
const KwV = () => { const k = KWV.k; if (!k) return null;
  return <svg width={VW} height={VH} viewBox="160 -200 1600 2844" style={{ position: 'absolute', left: 0, top: 0 }}><Palabra txt={k.txt} t={k.t} y={560} /></svg>; };
// Lata que vuela a la cabeza (gancho de la prueba): cámara lenta al acercarse.
const Lata = ({ t, d }) => { if (t > d) return null; const u = Math.min(1, t / d), e = 1 - Math.pow(1 - u, 3);
  const x = -160 + (560 - -160) * e, y = 260 + (690 - 260) * e, rot = -40 + 400 * e, sc = 0.7 + 0.5 * e;
  return <svg width={VW} height={VH} style={{ position: 'absolute', left: 0, top: 0 }}>
    {[0, 1, 2, 3, 4].map((k) => <line key={k} x1={x - 60 - k * 40} y1={y - 30 - k * 22 + (k % 2) * 30} x2={x - 200 - k * 60} y2={y - 100 - k * 30 + (k % 2) * 30} stroke="#FFFFFF" strokeWidth={10 - k * 1.5} strokeLinecap="round" opacity={0.75 - k * 0.12} />)}
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${sc})`}><rect x="-48" y="-80" width="96" height="160" rx="20" fill="#D8262E" stroke={OUT} strokeWidth="8" /><rect x="-48" y="-80" width="96" height="26" rx="12" fill="#C9CED6" stroke={OUT} strokeWidth="6" /><rect x="-48" y="54" width="96" height="26" rx="12" fill="#C9CED6" stroke={OUT} strokeWidth="6" /><text x="0" y="14" textAnchor="middle" fontFamily={FONT} fontWeight="900" fontSize="30" fill="#FFF" transform="rotate(-90)">SODA</text><rect x="-30" y="-50" width="14" height="96" rx="7" fill="#FFF" opacity="0.35" /></g></svg>; };
const Vert = ({ i }) => {
  const f = useCurrentFrame(); const sc = D[i]; const t = f / 60;
  const pls = planesOf(sc); const pl = pls.find((x) => t >= x.a && t < x.b) || pls[pls.length - 1];
  SUBSV.on = false;
  return <AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}>
    <div style={{ position: 'absolute', width: W, height: H, left: (VW - W * VS) / 2, top: 0, transform: `scale(${VS})`, transformOrigin: '0 0' }}><Scene25 i={i} /></div>
    {pl.i === 0 && <Lata t={t - pl.pa} d={pl.pd} />}<KwV /><SubsV sc={sc} t={t} pl={pl} /></AbsoluteFill>;
};
registerRoot(() => <>
  {D.map((sc, i) => <Composition key={'v' + i} id={`VERT-${String(i).padStart(2, '0')}`} component={Vert} defaultProps={{ i }} durationInFrames={sc.frames * 2} fps={60} width={1080} height={1920} />)}
  {D.map((sc, i) => <Composition key={i} id={`VT1-${String(i).padStart(2, '0')}`} component={Scene25} defaultProps={{ i }} durationInFrames={sc.frames * 2} fps={60} width={W} height={H} />)}
  {D.map((sc, i) => <Composition key={`2d${i}`} id={`V47PLANO-${String(i).padStart(2, '0')}`} component={Scene} defaultProps={{ i }} durationInFrames={sc.frames} fps={30} width={W} height={H} />)}
  <Composition id="P25" component={P25} durationInFrames={300} fps={60} width={W} height={H} />
  <Composition id="THUMBSR05" component={ThumbSR05} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMBSR06" component={ThumbSR06} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMBSR07" component={ThumbSR07} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMBSR08" component={ThumbSR08} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMBSR10" component={ThumbSR10} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMBSR12" component={ThumbSR12} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMBSR11" component={ThumbSR11} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMBSR09" component={ThumbSR09} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMBSR04" component={ThumbSR04} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMBSR03" component={ThumbSR03} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMBSR02" component={ThumbSR02} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMBSR01" component={ThumbSR01} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMB41" component={Thumb41} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMB11" component={Thumb11} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMB10" component={Thumb10} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMB9" component={Thumb9} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMB7" component={Thumb7} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMB8" component={Thumb8} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMB6"component={Thumb6} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMB5" component={Thumb5} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMB4" component={Thumb4} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMB3" component={Thumb3} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMB2" component={Thumb2} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="THUMB" component={Thumb} durationInFrames={1} fps={30} width={W} height={H} />
  <Composition id="SHEET" component={Sheet} defaultProps={{ at: 0.5 }} durationInFrames={D.length} fps={30} width={W} height={H} />
</>);
