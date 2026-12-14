// Shorts virales · estilo "acertijo" (a01). Muñecos 2D de extremidades finas sobre fondos de castillo de noche.
// Fórmula copiada de la referencia (ver shorts-virales/a01/guion.json); dibujo, personajes y paleta propios.
// Datos: dataA01.json (líneas con tiempos y palabras). 1080x1920, 30 fps. Sin audio: la mezcla va después con ffmpeg.
import React from 'react';
import { registerRoot, Composition, useCurrentFrame, AbsoluteFill, interpolate, Easing } from 'remotion';
import D from './dataA01.json';

const FPS = 30;
// Paleta propia (la referencia usa azul real, dorado y carmesí)
const C = {
  noche: '#0f2a33', noche2: '#16404a', piedra: '#3d4a52', piedra2: '#55636b', junta: '#26323a',
  cobre: '#e0873a', cobre2: '#ffb35c', violeta: '#6a3f8f', violeta2: '#8d5cb8', crema: '#f4e6c8',
  tinta: '#14121c', piel: '#f2c9a0', piel2: '#d9a77c', verde: '#2f7f73', fuego: '#ffcf6b', frio: '#8fd3ff', rojo: '#c8443a',
};
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' };
const ease = Easing.bezier(0.45, 0, 0.25, 1);
const lerp = (f, a, b, x, y) => interpolate(f, [a, b], [x, y], { ...clamp, easing: ease });

// ---------- personajes ----------
// tipo: heroe | reina | preso1 | preso2 | cortesano. pose: dict con brazos (ángulos), ojos grandes, boca, etc.
const TIPOS = {
  heroe: { tunica: C.verde, pelo: '#3a2a1e', alto: 1, grillete: true },
  preso1: { tunica: '#7a6a58', pelo: '#222', alto: 0.95, grillete: true },
  preso2: { tunica: '#5d6f8a', pelo: '#8a5a2b', alto: 1.05, grillete: true },
  reina: { tunica: C.violeta, pelo: '#2a1630', alto: 1.05, corona: true, vestido: true },
  cortesano: { tunica: '#7b4a6a', pelo: '#444', alto: 0.95 },
  cortesana: { tunica: '#3f6f8f', pelo: '#5a3420', alto: 0.92, vestido: true },
};
function brazo(sx, sy, ang, codo, largo = 110, lado = 1) {
  // brazo "fideo": curva bezier desde el hombro, con un codo suave
  const a = (ang * Math.PI) / 180, b = ((ang + codo * lado) * Math.PI) / 180;
  const ex = sx + Math.sin(a) * largo * 0.55, ey = sy + Math.cos(a) * largo * 0.55;
  const hx = ex + Math.sin(b) * largo * 0.5, hy = ey + Math.cos(b) * largo * 0.5;
  return { d: `M${sx},${sy} Q${ex},${ey} ${hx},${hy}`, hx, hy };
}
function Muneco({ tipo = 'heroe', f = 0, pose = {}, voltea = 1, semilla = 0 }) {
  const T = TIPOS[tipo];
  const p = { bi: 20, bd: -20, ci: 15, cd: 15, ojos: 1, boca: 0.15, ceja: 0, sentado: 0, paso: 0, sacude: 0, susto: 0, sonrie: 0, ...pose };
  const resp = Math.sin((f + semilla * 17) / 22) * 0.012;               // respiración
  const balanceo = Math.sin((f + semilla * 11) / 31) * 1.4 + p.paso * Math.sin(f / 4) * 3; // balanceo lateral al caminar
  const parp = ((f + semilla * 37) % 96) < 4 ? 0.1 : 1;                 // parpadeo
  const risa = p.sacude ? Math.sin(f * 1.6) * 4 * p.sacude : 0;
  const ojoR = 7 * p.ojos * (1 + p.susto * 0.6);
  const piernaA = p.paso ? Math.sin(f / 4) * 22 : 0;
  const sent = p.sentado;
  const cadera = -150 + sent * 70;
  const brI = brazo(-36, -268 + sent * 70, p.bi + risa, p.ci, 112, 1);
  const brD = brazo(36, -268 + sent * 70, p.bd - risa, p.cd, 112, -1);
  const boca = Math.max(0, p.boca);
  return (
    <g transform={`scale(${voltea * T.alto},${T.alto}) rotate(${balanceo}) scale(1,${1 + resp})`}>
      <ellipse cx={0} cy={6} rx={70} ry={12} fill="#000" opacity={0.28} />
      {/* piernas */}
      {sent ? (
        <g stroke={C.tinta} strokeWidth={9} fill="none" strokeLinecap="round">
          <path d={`M-18,${cadera} Q-60,${cadera + 10} -70,0`} />
          <path d={`M18,${cadera} Q60,${cadera + 10} 70,0`} />
        </g>
      ) : (
        <g stroke={C.tinta} strokeWidth={9} fill="none" strokeLinecap="round">
          <path d={`M-16,${cadera} Q${-20 + piernaA * 0.6},-75 ${-26 + piernaA},0`} />
          <path d={`M16,${cadera} Q${20 - piernaA * 0.6},-75 ${26 - piernaA},0`} />
        </g>
      )}
      {T.grillete && <g fill="none" stroke="#9aa3a8" strokeWidth={6}><ellipse cx={sent ? -70 : -26 + piernaA} cy={-10} rx={14} ry={7} /><path d={`M${sent ? -70 : -26 + piernaA},-6 q20,30 50,24`} strokeDasharray="8 6" /></g>}
      {/* torso */}
      {T.vestido ? (
        <path d={`M-40,-285 Q-46,-200 -92,${cadera + 150} L92,${cadera + 150} Q46,-200 40,-285 Z`} fill={T.tunica} stroke={C.tinta} strokeWidth={5} />
      ) : (
        <path d={`M-42,-288 Q-50,-220 -46,${cadera + 8} L46,${cadera + 8} Q50,-220 42,-288 Q0,-300 -42,-288 Z`} fill={T.tunica} stroke={C.tinta} strokeWidth={5} />
      )}
      {tipo === 'heroe' && <rect x={-14} y={-240} width={26} height={22} rx={3} fill="#c9a36a" stroke={C.tinta} strokeWidth={3} transform="rotate(-8)" />}
      {/* brazos */}
      <g stroke={C.tinta} strokeWidth={8} fill="none" strokeLinecap="round">
        <path d={brI.d} /><path d={brD.d} />
      </g>
      <circle cx={brI.hx} cy={brI.hy} r={11} fill={C.piel} stroke={C.tinta} strokeWidth={4} />
      <circle cx={brD.hx} cy={brD.hy} r={11} fill={C.piel} stroke={C.tinta} strokeWidth={4} />
      {/* cabeza */}
      <g transform={`translate(0,${-352 + sent * 70}) rotate(${risa * 0.8})`}>
        {tipo === 'reina' && <path d="M-62,-10 Q-70,70 -40,90 L40,90 Q70,70 62,-10 Z" fill={T.pelo} stroke={C.tinta} strokeWidth={4} />}
        <circle r={56} fill={C.piel} stroke={C.tinta} strokeWidth={5} />
        <ellipse cx={-28} cy={18} rx={10} ry={6} fill="#e8968a" opacity={0.55} /><ellipse cx={28} cy={18} rx={10} ry={6} fill="#e8968a" opacity={0.55} />
        {tipo === 'heroe' && <path d="M-50,-28 Q-40,-70 0,-62 Q30,-80 52,-30 Q30,-48 14,-40 Q22,-62 -2,-50 Q-18,-62 -26,-40 Q-40,-48 -50,-28 Z" fill={T.pelo} stroke={C.tinta} strokeWidth={4} />}
        {tipo === 'preso1' && <path d="M-54,-18 Q-50,-62 0,-60 Q50,-62 54,-18 Q0,-40 -54,-18 Z" fill={T.pelo} />}
        {tipo === 'preso2' && <path d="M-56,-10 Q-58,-66 0,-64 Q58,-66 56,-10 L48,-24 L36,-8 L24,-26 L8,-8 L-8,-26 L-24,-8 L-38,-26 Z" fill={T.pelo} stroke={C.tinta} strokeWidth={3} />}
        {tipo === 'cortesana' && <path d="M-58,-6 Q-62,-64 0,-62 Q62,-64 58,-6 Q40,-40 0,-36 Q-40,-40 -58,-6 Z" fill={T.pelo} />}
        {tipo === 'cortesano' && <path d="M-60,-30 L60,-30 L40,-70 L-40,-70 Z" fill="#b5523f" stroke={C.tinta} strokeWidth={4} />}
        {T.corona && <path d="M-44,-44 L-44,-86 L-22,-62 L0,-96 L22,-62 L44,-86 L44,-44 Z" fill={C.cobre2} stroke={C.tinta} strokeWidth={4} />}
        {T.corona && <circle cx={0} cy={-70} r={7} fill={C.frio} />}
        {/* cejas */}
        <g stroke={C.tinta} strokeWidth={5} strokeLinecap="round">
          <path d={`M-30,${-22 - p.susto * 8} l20,${p.ceja * 6 - p.susto * 4}`} />
          <path d={`M30,${-22 - p.susto * 8} l-20,${p.ceja * 6 - p.susto * 4}`} />
        </g>
        {/* ojos de punto */}
        <ellipse cx={-20} cy={-2} rx={ojoR} ry={ojoR * parp} fill={C.tinta} />
        <ellipse cx={20} cy={-2} rx={ojoR} ry={ojoR * parp} fill={C.tinta} />
        {/* boca */}
        {p.sonrie ? <path d={`M-18,24 Q0,${40 + boca * 20} 18,24`} stroke={C.tinta} strokeWidth={5} fill={boca > 0.3 ? '#5a1f24' : 'none'} strokeLinecap="round" />
          : <ellipse cx={0} cy={28} rx={10 + boca * 6} ry={2 + boca * 16} fill="#5a1f24" stroke={C.tinta} strokeWidth={4} />}
      </g>
    </g>
  );
}
const Pos = ({ x, y, s = 1, children }) => <g transform={`translate(${x},${y}) scale(${s})`}>{children}</g>;

// ---------- fondos ----------
function Muro({ f, oscuro = 0 }) {
  const filas = [];
  for (let r = 0; r < 26; r++) for (let c = -1; c < 8; c++) {
    const x = c * 160 + (r % 2) * 80, y = r * 80;
    const tono = ((r * 7 + c * 13) % 5) * 4;
    filas.push(<rect key={`${r}-${c}`} x={x + 3} y={y + 3} width={154} height={74} rx={10} fill={`rgb(${61 + tono},${74 + tono},${82 + tono})`} />);
  }
  return (
    <g>
      <rect width={1080} height={1920} fill={C.junta} />
      {filas}
      <rect width={1080} height={1920} fill="url(#vineta)" />
      <rect width={1080} height={1920} fill="#000" opacity={oscuro} />
    </g>
  );
}
function Antorcha({ x, y, f, s = 1 }) {
  const fl = 1 + Math.sin(f / 2.3 + x) * 0.08 + Math.sin(f / 5.1) * 0.06;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <circle r={220 * fl} fill="url(#luzCalida)" />
      <rect x={-10} y={0} width={20} height={90} fill="#5a3a22" stroke={C.tinta} strokeWidth={4} />
      <path d={`M0,${-70 * fl} Q34,-20 16,4 Q0,14 -16,4 Q-34,-20 0,${-70 * fl} Z`} fill={C.cobre} />
      <path d={`M0,${-40 * fl} Q16,-10 8,2 Q0,8 -8,2 Q-16,-10 0,${-40 * fl} Z`} fill={C.fuego} />
    </g>
  );
}
function Polvo({ f, n = 26 }) {
  const ps = [];
  for (let i = 0; i < n; i++) {
    const x = (i * 197 + f * (0.6 + (i % 5) * 0.2)) % 1080, y = (i * 311 - f * (0.8 + (i % 3) * 0.3) + 4000) % 1920;
    ps.push(<circle key={i} cx={x} cy={y} r={2 + (i % 3)} fill={C.cobre2} opacity={0.25 + (i % 4) * 0.08} />);
  }
  return <g>{ps}</g>;
}
function Puerta({ x, y, abierta = 0, s = 1 }) {
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <path d="M-130,0 L-130,-330 Q0,-440 130,-330 L130,0 Z" fill="#0a0a0f" stroke={C.tinta} strokeWidth={8} />
      <g transform={`translate(-130,0) scale(${1 - abierta * 0.85},1)`}>
        <path d="M0,0 L0,-330 Q130,-440 260,-330 L260,0 Z" fill="#6b4426" stroke={C.tinta} strokeWidth={6} />
        {[50, 105, 160, 215].map((xx) => <line key={xx} x1={xx} y1={-20} x2={xx} y2={-350} stroke="#4a2d18" strokeWidth={6} />)}
        <rect x={10} y={-260} width={240} height={22} fill="#2b2b33" /><rect x={10} y={-90} width={240} height={22} fill="#2b2b33" />
        <circle cx={220} cy={-170} r={14} fill={C.cobre} stroke={C.tinta} strokeWidth={4} />
      </g>
    </g>
  );
}
function Palancas({ x, y, estado = [0, 0, 0], f, resalta = -1 }) {
  // estado: 0 arriba (apagada), 1 abajo (encendida)
  return (
    <g transform={`translate(${x},${y})`}>
      <rect x={-250} y={-150} width={500} height={250} rx={24} fill="#2c3439" stroke={C.tinta} strokeWidth={8} />
      {[0, 1, 2].map((i) => {
        const ang = interpolate(estado[i], [0, 1], [-38, 38]);
        const cx = -160 + i * 160;
        return (
          <g key={i} transform={`translate(${cx},20)`}>
            {resalta === i && <circle r={95} fill={C.cobre2} opacity={0.25 + Math.sin(f / 4) * 0.1} />}
            <rect x={-40} y={-20} width={80} height={60} rx={10} fill="#1b2126" />
            <g transform={`rotate(${ang})`}>
              <rect x={-9} y={-130} width={18} height={130} rx={8} fill="#9aa3a8" stroke={C.tinta} strokeWidth={4} />
              <circle cy={-135} r={24} fill={estado[i] > 0.5 ? C.cobre : C.rojo} stroke={C.tinta} strokeWidth={5} />
            </g>
            <text y={100} textAnchor="middle" fontFamily="Arial Black, Arial" fontWeight={900} fontSize={54} fill={C.crema} stroke={C.tinta} strokeWidth={6} paintOrder="stroke">{i + 1}</text>
          </g>
        );
      })}
    </g>
  );
}
function Lampara({ x, y, on = 0, calor = 0, frio = 0, f, s = 1, cable = 280 }) {
  const fl = 1 + Math.sin(f / 3) * 0.04;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      {cable > 0 && <line x1={0} y1={-120 - cable} x2={0} y2={-120} stroke={C.tinta} strokeWidth={6} />}
      {on > 0 && <circle r={360 * fl} fill="url(#luzCalida)" opacity={on} />}
      <path d="M-70,-120 L70,-120 L95,-40 L-95,-40 Z" fill="#3b2f2a" stroke={C.tinta} strokeWidth={6} />
      <path d="M-62,-40 Q-80,70 0,90 Q80,70 62,-40 Z" fill={on > 0.5 ? C.fuego : '#cfd6da'} stroke={C.tinta} strokeWidth={6} opacity={0.95} />
      {on > 0.5 && <path d="M0,-10 Q22,30 0,60 Q-22,30 0,-10 Z" fill={C.cobre} />}
      {calor > 0 && [0, 1, 2].map((i) => (
        <path key={i} d={`M${-40 + i * 40},${-150 - ((f * 3 + i * 30) % 90)} q14,-20 0,-40 q-14,-20 0,-40`} stroke={C.cobre2} strokeWidth={8} fill="none" strokeLinecap="round" opacity={calor * (1 - ((f * 3 + i * 30) % 90) / 90)} />
      ))}
      {frio > 0 && <g opacity={frio} stroke={C.frio} strokeWidth={8} strokeLinecap="round">
        {[0, 60, 120].map((a) => <line key={a} x1={0} y1={-60} x2={0} y2={60} transform={`translate(130,-60) rotate(${a}) scale(0.6)`} />)}
      </g>}
    </g>
  );
}
function Balcon({ x, y }) {
  return (
    <g transform={`translate(${x},${y})`}>
      <rect x={-230} y={0} width={460} height={60} fill="#4b3a52" stroke={C.tinta} strokeWidth={6} />
      {Array.from({ length: 9 }).map((_, i) => <rect key={i} x={-210 + i * 50} y={60} width={22} height={90} fill="#5b4864" stroke={C.tinta} strokeWidth={4} />)}
      <rect x={-250} y={150} width={500} height={40} fill="#4b3a52" stroke={C.tinta} strokeWidth={6} />
      <path d="M-180,0 L-180,-40 L180,-40 L180,0" fill="none" stroke={C.cobre} strokeWidth={8} />
    </g>
  );
}
function Cartel({ x, y, texto, color = C.cobre2, tam = 86, f = 0, desde = 0 }) {
  const e = lerp(f, desde, desde + 7, 0, 1);
  return (
    <g transform={`translate(${x},${y}) scale(${0.6 + e * 0.4})`} opacity={e}>
      <text textAnchor="middle" fontFamily="Arial Black, Arial" fontWeight={900} fontSize={tam} fill={color} stroke={C.tinta} strokeWidth={14} paintOrder="stroke">{texto}</text>
    </g>
  );
}
function Trampilla({ x, y, abre = 0 }) {
  return (
    <g transform={`translate(${x},${y})`}>
      <ellipse rx={190} ry={44} fill="#050507" opacity={abre} />
      <rect x={-190} y={-12} width={190} height={24} fill="#5a3d24" stroke={C.tinta} strokeWidth={5} transform={`rotate(${abre * 80},-190,0)`} />
      <rect x={0} y={-12} width={190} height={24} fill="#5a3d24" stroke={C.tinta} strokeWidth={5} transform={`rotate(${-abre * 80},190,0)`} />
    </g>
  );
}
function Defs() {
  return (
    <defs>
      <radialGradient id="vineta" cx="50%" cy="45%" r="75%"><stop offset="55%" stopColor="#000" stopOpacity={0} /><stop offset="100%" stopColor="#000" stopOpacity={0.75} /></radialGradient>
      <radialGradient id="luzCalida"><stop offset="0%" stopColor={C.fuego} stopOpacity={0.55} /><stop offset="100%" stopColor={C.cobre} stopOpacity={0} /></radialGradient>
      <radialGradient id="luna"><stop offset="0%" stopColor="#fff6dc" /><stop offset="100%" stopColor="#f0d9a4" /></radialGradient>
      <linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#081a22" /><stop offset="100%" stopColor={C.noche2} /></linearGradient>
      <linearGradient id="alba" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#3b5f7a" /><stop offset="70%" stopColor="#f0a868" /><stop offset="100%" stopColor="#f7d29a" /></linearGradient>
    </defs>
  );
}
function Suelo({ y = 1500, color = '#2a2420' }) {
  return <g><rect x={0} y={y} width={1080} height={1920 - y} fill={color} />{Array.from({ length: 8 }).map((_, i) => <line key={i} x1={i * 150 - 40} y1={y} x2={i * 190 - 200} y2={1920} stroke="#000" opacity={0.25} strokeWidth={4} />)}<rect x={0} y={y - 8} width={1080} height={12} fill="#000" opacity={0.35} /></g>;
}

// ---------- planos ----------
// cada plano recibe f (cuadro desde el inicio del plano) y dur (cuadros) y devuelve el dibujo
const PLANOS = {
  farol: ({ f }) => (
    <g>
      <rect width={1080} height={1920} fill="url(#cielo)" />
      <circle cx={850} cy={620} r={80} fill="url(#luna)" />
      <path d="M0,900 L120,620 L240,900 L320,560 L460,900 L620,520 L760,900 L860,600 L1080,900 L1080,1500 L0,1500 Z" fill="#0b2229" opacity={0.9} />
      <Balcon x={540} y={700} />
      <Pos x={540} y={700} s={0.62}><Muneco tipo="reina" f={f} semilla={2} pose={{ bi: 160, ci: -40, bd: -20, ceja: 1, sonrie: 1, boca: 0.2 }} /></Pos>
      {/* puerta dorada (libertad) y torre oscura */}
      <g transform="translate(300,1480)"><circle cy={-200} r={260} fill="url(#luzCalida)" opacity={0.9 + Math.sin(f / 4) * 0.1} /><Puerta x={0} y={0} s={0.8} abierta={0.9} /><path d="M-100,0 L-100,-270 Q0,-350 100,-270 L100,0 Z" fill={C.fuego} opacity={0.55} /></g>
      <g transform="translate(790,1480)"><rect x={-110} y={-520} width={220} height={520} fill="#1a1f24" stroke={C.tinta} strokeWidth={6} /><path d="M-130,-520 L0,-660 L130,-520 Z" fill="#2a1630" stroke={C.tinta} strokeWidth={6} /><rect x={-24} y={-420} width={48} height={70} fill="#000" /><rect x={-50} y={-160} width={100} height={160} fill="#050505" /></g>
      <Suelo y={1480} />
      {/* farol roto en el suelo */}
      <g transform="translate(560,1560)"><path d="M-40,0 L-26,-60 L26,-60 L40,0 Z" fill="#3b2f2a" stroke={C.tinta} strokeWidth={5} transform="rotate(70)" />{[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${-80 + i * 40},${10 + (i % 2) * 8} l14,-18 l10,22 Z`} fill={C.frio} opacity={0.8} />)}</g>
      <Pos x={540} y={1500} s={0.95}><Muneco tipo="heroe" f={f} pose={{ bi: 10, bd: -10, ci: 20, cd: 20, susto: lerp(f, 30, 45, 0, 1), ojos: 1.1 }} /></Pos>
      <Cartel x={300} y={1010} texto="LIBERTAD" color={C.fuego} tam={70} f={f} desde={45} />
      <Cartel x={790} y={880} texto="TORRE" color={C.frio} tam={70} f={f} desde={62} />
    </g>
  ),
  reina: ({ f }) => (
    <g>
      <Muro f={f} />
      <Antorcha x={170} y={700} f={f} /><Antorcha x={910} y={700} f={f} />
      <g opacity={0.9}><rect x={330} y={330} width={420} height={560} rx={200} fill={C.noche2} stroke={C.tinta} strokeWidth={8} /><circle cx={600} cy={480} r={60} fill="url(#luna)" /></g>
      <Pos x={540} y={1560} s={1.35}><Muneco tipo="reina" f={f} semilla={2} pose={{ bi: 150, ci: -30, bd: -150, cd: 30, ceja: 1.2, sonrie: 1, boca: 0.25 + Math.max(0, Math.sin(f / 3)) * 0.2 }} /></Pos>
    </g>
  ),
  palancas: ({ f }) => (
    <g><Muro f={f} /><Antorcha x={150} y={600} f={f} /><Puerta x={800} y={1500} abierta={0} s={0.9} /><Suelo y={1500} />
      <Palancas x={400} y={1020} estado={[0, 0, 0]} f={f} />
      <Cartel x={400} y={740} texto="3 PALANCAS" f={f} desde={8} tam={80} /></g>
  ),
  lampara: ({ f }) => (
    <g><rect width={1080} height={1920} fill="#090b0e" /><Muro f={f} oscuro={0.7} />
      <Lampara x={540} y={900} on={lerp(f, 12, 20, 0, 1)} f={f} s={1.5} />
      <Cartel x={540} y={1380} texto="SOLO 1 FUNCIONA" f={f} desde={20} tam={76} /></g>
  ),
  palancas2: ({ f }) => (
    <g><Muro f={f} /><Antorcha x={930} y={600} f={f} /><Suelo y={1500} />
      <Palancas x={540} y={1000} estado={[Math.max(0, Math.sin(f / 9)), Math.max(0, Math.sin(f / 9 + 2)), Math.max(0, Math.sin(f / 9 + 4))]} f={f} />
      <Cartel x={540} y={720} texto="LAS VECES QUE QUIERAS" f={f} desde={6} tam={62} /></g>
  ),
  puerta: ({ f }) => (
    <g><Muro f={f} /><Antorcha x={170} y={620} f={f} /><Suelo y={1500} />
      <Puerta x={540} y={1500} abierta={lerp(f, 0, 24, 0.9, 0)} s={1.3} />
      <Cartel x={540} y={760} texto="1 SOLA ENTRADA" color={C.rojo} f={f} desde={26} tam={84} /></g>
  ),
  preso1: ({ f }) => {
    const x = lerp(f, 30, 75, 330, 800);
    return (
      <g><Muro f={f} /><Antorcha x={140} y={600} f={f} /><Puerta x={820} y={1500} abierta={lerp(f, 55, 65, 0, 0.9)} s={0.9} /><Suelo y={1500} />
        <Palancas x={330} y={1000} estado={[lerp(f, 8, 16, 0, 1), 0, 0]} f={f} resalta={f < 30 ? 0 : -1} />
        <Pos x={x} y={1500} s={0.85}><Muneco tipo="preso1" f={f} semilla={4} pose={{ paso: f > 30 ? 1.3 : 0, bi: f < 20 ? 150 : 40, ci: -20, bd: -40, ojos: 1.1 }} /></Pos>
        <g opacity={lerp(f, 85, 95, 0, 1)}><Lampara x={540} y={600} on={0} f={f} s={0.9} /><Cartel x={540} y={820} texto="APAGADA" color={C.frio} f={f} desde={85} tam={70} /></g></g>
    );
  },
  caida1: ({ f }) => {
    const yy = lerp(f, 10, 30, 1480, 2300);
    return (
      <g><Muro f={f} oscuro={0.45} /><Suelo y={1500} /><Trampilla x={540} y={1500} abre={lerp(f, 2, 10, 0, 1)} />
        <Pos x={540} y={yy} s={0.9}><g transform={`scale(${1 + (f > 6 && f < 12 ? 0.12 : 0)},${1 - (f > 6 && f < 12 ? 0.12 : 0)})`}><Muneco tipo="preso1" f={f} semilla={4} pose={{ bi: 170, bd: -170, ci: 10, cd: 10, susto: 1, boca: 0.9 }} /></g></Pos>
        <Cartel x={540} y={820} texto="✗" color={C.rojo} f={f} desde={30} tam={260} /></g>
    );
  },
  preso2: ({ f }) => (
    <g><Muro f={f} /><Antorcha x={930} y={600} f={f} /><Suelo y={1500} />
      {f < 45 ? <><Palancas x={540} y={1000} estado={[lerp(f, 6, 14, 0, 1), lerp(f, 18, 26, 0, 1), 0]} f={f} /><Pos x={850} y={1500} s={0.85}><Muneco tipo="preso2" f={f} semilla={6} pose={{ bi: 40, bd: -150, cd: -20, ojos: 1 }} /></Pos></>
        : <><Lampara x={540} y={700} on={1} f={f} s={1.1} /><Pos x={540} y={1500} s={1}><Muneco tipo="preso2" f={f} semilla={6} pose={{ bi: 160, ci: -60, bd: -30, ojos: 1.3, ceja: -1 }} /></Pos>
          <Cartel x={300} y={1150} texto="¿1?" color={C.cobre2} f={f} desde={55} tam={110} /><Cartel x={780} y={1150} texto="¿2?" color={C.cobre2} f={f} desde={65} tam={110} /></>}
    </g>
  ),
  caida2: ({ f }) => {
    const yy = lerp(f, 8, 26, 1480, 2300);
    return (
      <g><Muro f={f} oscuro={0.45} /><Suelo y={1500} /><Trampilla x={540} y={1500} abre={lerp(f, 0, 8, 0, 1)} />
        <Pos x={540} y={yy} s={0.9}><Muneco tipo="preso2" f={f} semilla={6} pose={{ bi: 170, bd: -170, susto: 1, boca: 0.9 }} /></Pos>
        <Cartel x={540} y={820} texto="✗ ✗" color={C.rojo} f={f} desde={22} tam={220} /></g>
    );
  },
  heroe: ({ f }) => (
    <g><Muro f={f} /><Antorcha x={150} y={620} f={f} /><Antorcha x={930} y={620} f={f} /><Suelo y={1500} /><Polvo f={f} />
      <Pos x={lerp(f, 0, 40, 200, 540)} y={1500} s={1.25}><Muneco tipo="heroe" f={f} pose={{ paso: f < 40 ? 1 : 0, bi: 15, bd: -15, ceja: 0.8, ojos: 1 }} /></Pos></g>
  ),
  reina_rie: ({ f }) => (
    <g><Muro f={f} /><Antorcha x={170} y={640} f={f} /><Antorcha x={910} y={640} f={f} /><Polvo f={f} n={14} />
      <Pos x={540} y={1650} s={1.6}><Muneco tipo="reina" f={f} semilla={2} pose={{ bi: 160, ci: -50, bd: -30, cd: 30, ceja: 1.3, sonrie: 1, boca: 0.5 + Math.abs(Math.sin(f / 2.5)) * 0.5, sacude: 1 }} /></Pos>
      <Cartel x={540} y={660} texto="¡JA JA JA!" color={C.violeta2} f={f} desde={4} tam={100} /></g>
  ),
  palanca1: ({ f }) => (
    <g><Muro f={f} /><Antorcha x={930} y={600} f={f} /><Suelo y={1500} />
      <Palancas x={420} y={1000} estado={[lerp(f, 6, 14, 0, 1), 0, 0]} f={f} resalta={0} />
      <Pos x={lerp(f, 20, 40, 700, 820)} y={1500} s={0.9}><Muneco tipo="heroe" f={f} pose={{ sentado: lerp(f, 40, 52, 0, 1), bi: f < 18 ? 150 : 30, ci: -20, bd: -30, sonrie: f > 50 ? 1 : 0 }} /></Pos></g>
  ),
  corte: ({ f }) => (
    <g><Muro f={f} /><Antorcha x={540} y={560} f={f} /><Suelo y={1450} />
      {[0, 1, 2, 3].map((i) => <Pos key={i} x={180 + i * 240} y={1450 + (i % 2) * 40} s={0.75}><Muneco tipo={i % 2 ? 'cortesano' : 'cortesana'} f={f + i * 9} semilla={i + 3} pose={{ bi: 150, ci: -50, bd: -40, sonrie: 1, boca: 0.4 + Math.abs(Math.sin((f + i * 5) / 3)) * 0.4, sacude: 0.7 }} /></Pos>)}
      <g transform="translate(540,900)"><rect x={-130} y={-150} width={260} height={300} rx={30} fill="#3b2f2a" stroke={C.tinta} strokeWidth={6} /><path d={`M-90,-120 L90,-120 L0,0 L90,120 L-90,120 L0,0 Z`} fill="none" stroke={C.crema} strokeWidth={6} /><path d={`M${-70 + lerp(f, 0, 60, 0, 60)},-100 L${70 - lerp(f, 0, 60, 0, 60)},-100 L0,0 Z`} fill={C.cobre2} /><path d={`M-70,110 L70,110 L0,${110 - lerp(f, 0, 60, 10, 90)} Z`} fill={C.cobre2} /></g>
      <Cartel x={540} y={660} texto="10 MIN" color={C.cobre2} f={f} desde={4} tam={110} /></g>
  ),
  cambio: ({ f }) => (
    <g><Muro f={f} /><Antorcha x={140} y={600} f={f} /><Puerta x={840} y={1500} abierta={lerp(f, 60, 70, 0, 0.9)} s={0.85} /><Suelo y={1500} />
      <Palancas x={400} y={1000} estado={[lerp(f, 6, 14, 1, 0), lerp(f, 22, 30, 0, 1), 0]} f={f} resalta={f < 20 ? 0 : f < 40 ? 1 : -1} />
      <Pos x={lerp(f, 40, 70, 420, 820)} y={1500} s={0.85}><Muneco tipo="heroe" f={f} pose={{ paso: f > 40 ? 1.2 : 0, bi: f < 34 ? 150 : 20, ci: -20, bd: -20, ceja: 0.6 }} /></Pos></g>
  ),
  toca: ({ f, dur }) => (
    <g><rect width={1080} height={1920} fill="#08090c" /><Muro f={f} oscuro={0.62} />
      <Lampara x={540} y={860} cable={120} on={0} calor={lerp(f, dur * 0.55, dur * 0.65, 0, 1)} f={f} s={1.45} />
      <Pos x={540} y={1650} s={1.3}><Muneco tipo="heroe" f={f} pose={{ bd: -175, cd: 0, bi: 20, ojos: f > dur * 0.55 ? 1.5 : 1, sonrie: f > dur * 0.6 ? 1 : 0, boca: f > dur * 0.6 ? 0.5 : 0.1 }} /></Pos>
      <Cartel x={540} y={600} texto="¡CALIENTE!" color={C.cobre2} f={f} desde={Math.round(dur * 0.6)} tam={104} /></g>
  ),
};
// diagrama acumulado: mejora sobre la referencia (su explicación pasaba muy rápido): las 3 respuestas quedan en pantalla
function Diagrama({ f, n }) {
  const filas = [
    { on: 1, calor: 0, frio: 0, txt: 'ENCENDIDA', r: '2' },
    { on: 0, calor: 1, frio: 0, txt: 'APAGADA + CALIENTE', r: '1' },
    { on: 0, calor: 0, frio: 1, txt: 'APAGADA + FRÍA', r: '3' },
  ];
  return (
    <g><rect width={1080} height={1920} fill={C.noche} /><Muro f={f} oscuro={0.55} />
      {filas.map((x, i) => {
        if (i > n) return null;
        const e = i === n ? lerp(f, 0, 8, 0, 1) : 1;
        const y = 700 + i * 320;
        return (
          <g key={i} opacity={e} transform={`translate(0,${(1 - e) * 40})`}>
            <rect x={110} y={y - 140} width={860} height={280} rx={36} fill="#000" opacity={0.35} stroke={i === n ? C.cobre2 : '#000'} strokeWidth={6} />
            <Lampara x={260} y={y + 30} on={x.on} calor={x.calor} frio={x.frio} f={f} s={0.62} cable={0} />
            <text x={420} y={y - 72} fontFamily="Arial Black, Arial" fontWeight={900} fontSize={44} fill={C.crema} stroke={C.tinta} strokeWidth={8} paintOrder="stroke">{x.txt}</text>
            <path d={`M430,${y + 46} L660,${y + 46}`} stroke={C.cobre2} strokeWidth={12} strokeLinecap="round" /><path d={`M650,${y + 21} L690,${y + 46} L650,${y + 71} Z`} fill={C.cobre2} />
            <circle cx={800} cy={y + 46} r={72} fill={C.cobre} stroke={C.tinta} strokeWidth={8} />
            <text x={800} y={y + 78} textAnchor="middle" fontFamily="Arial Black, Arial" fontWeight={900} fontSize={96} fill={C.crema} stroke={C.tinta} strokeWidth={8} paintOrder="stroke">{x.r}</text>
          </g>
        );
      })}
    </g>
  );
}
PLANOS.diag1 = ({ f }) => <Diagrama f={f} n={0} />;
PLANOS.diag2 = ({ f }) => <Diagrama f={f} n={1} />;
PLANOS.diag3 = ({ f }) => <Diagrama f={f} n={2} />;
PLANOS.final = ({ f, dur }) => (
  <g><rect width={1080} height={1920} fill="url(#alba)" /><circle cx={540} cy={1180} r={170} fill="#ffe3a8" opacity={0.9} />
    <path d="M0,1250 L160,1080 L330,1250 L520,1030 L700,1250 L880,1060 L1080,1250 L1080,1500 L0,1500 Z" fill="#5d4b6b" />
    <Suelo y={1500} color="#6a4f3a" />
    <Pos x={lerp(f, 0, 70, 360, 640)} y={1500} s={1.15}><Muneco tipo="heroe" f={f} pose={{ paso: 1, bi: 200, ci: 0, bd: -20, sonrie: 1, boca: 0.3 }} /></Pos>
    <g transform={`translate(${lerp(f, 0, 70, 360, 640) - 85},${1231 + Math.sin(f / 4) * 6})`}><Lampara x={0} y={0} on={1} f={f} s={0.4} /></g>
    <Cartel x={540} y={700} texto="¿TÚ HABRÍAS SALIDO?" color={C.cobre2} f={f} desde={dur - 26} tam={74} /></g>
);

// ---------- subtítulos palabra por palabra ----------
function Subs({ t, lineas }) {
  let palabras = null;
  for (const l of lineas) if (t >= l.ini - 0.05 && t <= l.fin + 0.15) { palabras = l.palabras; break; }
  if (!palabras || !palabras.length) return null;
  // bloques de hasta 3 palabras y 15 letras, para que nunca se salgan del centro
  const bloques = []; let b = [];
  for (const w of palabras) {
    const largo = b.reduce((n, x) => n + x.w.length + 1, 0) + w.w.length;
    if (b.length && (b.length >= 3 || largo > 15)) { bloques.push(b); b = []; }
    b.push(w);
  }
  if (b.length) bloques.push(b);
  let bloque = bloques[bloques.length - 1];
  for (const bl of bloques) if (t < bl[bl.length - 1].fin + 0.02) { bloque = bl; break; }
  const e = Math.min(1, (t - bloque[0].ini + 0.08) / 0.08);
  return (
    <g transform={`translate(540,430) scale(${0.85 + 0.15 * Math.max(0, e)})`}>
      <text textAnchor="middle" fontFamily="Arial Black, Arial" fontWeight={900} fontSize={80}>
        {bloque.map((w, i) => {
          const activa = t >= w.ini && t < w.fin + 0.05;
          return <tspan key={i} dx={i ? 22 : 0} fill={w.kw ? C.cobre2 : C.crema} stroke={C.tinta} strokeWidth={16} paintOrder="stroke" fontSize={activa ? 88 : 80}>{w.w.toUpperCase()}</tspan>;
        })}
      </text>
    </g>
  );
}

// ---------- cámara y transiciones (como la referencia: zoom digital lento, corte seco o barrido con desenfoque) ----------
function Video() {
  const fr = useCurrentFrame();
  const t = fr / FPS;
  const L = D.lineas;
  let i = L.findIndex((l, j) => t < (j + 1 < L.length ? L[j + 1].ini : 1e9));
  if (i < 0) i = L.length - 1;
  const l = L[i];
  const ini = Math.round(l.ini * FPS), fin = i + 1 < L.length ? Math.round(L[i + 1].ini * FPS) : D.frames;
  const f = fr - ini, dur = fin - ini;
  const Pl = PLANOS[l.plano] || PLANOS.reina;
  const zoom = 1.0 + (f / Math.max(dur, 1)) * 0.07 + (l.punch && !['farol', 'diag1', 'diag2', 'diag3', 'final'].includes(l.plano) && f > dur * 0.5 ? 0.12 : 0);
  const barrido = l.trans === 'barrido' ? lerp(f, 0, 6, 1, 0) : 0;
  const mano = Math.sin(fr / 40) * 4;
  return (
    <AbsoluteFill style={{ background: C.noche }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ filter: barrido > 0.05 ? `blur(${barrido * 14}px)` : undefined }}>
        <Defs />
        <g transform={`translate(${540 + barrido * 380 * (i % 2 ? 1 : -1) + mano},${960}) scale(${zoom}) translate(-540,-960)`}>
          <Pl f={f} dur={dur} />
        </g>
        <Subs t={t} lineas={L} />
      </svg>
    </AbsoluteFill>
  );
}
registerRoot(() => <>
  <Composition id="A01" component={Video} durationInFrames={D.frames} fps={FPS} width={1080} height={1920} />
  <Composition id="A01-PRUEBA" component={Video} durationInFrames={Math.min(D.frames, 300)} fps={FPS} width={1080} height={1920} />
</>);
