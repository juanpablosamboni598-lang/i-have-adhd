// Motor "Minecraft viral": muñecos 2D de trazo negro (a 12 cuadros por segundo) sobre un mundo 3D de bloques con texturas propias de 16 px.
// El mundo no usa luces: cada cara del bloque lleva su brillo fijo, como en el juego. Un `tinte` cambia la hora del día.
import React, { useMemo, useState, useEffect, useLayoutEffect } from 'react';
import { useCurrentFrame, Easing, spring, delayRender, continueRender } from 'remotion';
import { ThreeCanvas } from '@remotion/three';
import { useThree } from '@react-three/fiber';
import * as THREE from 'three';

export const FPS = 30, W = 1080, H = 1920, BANDA = 384;
export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const mix = (a, b, k) => a + (b - a) * k;
export const EOUT = Easing.bezier(0.16, 1, 0.3, 1), EIO = Easing.bezier(0.65, 0, 0.35, 1), EIN = Easing.bezier(0.7, 0, 0.84, 0);
export const tw = (t, t0, t1, a = 0, b = 1, e = EIO) => a + (b - a) * e(clamp((t - t0) / Math.max(1e-6, t1 - t0)));
export const rnd = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export const sp = (t, t0, d = 10, k = 220) => (t < t0 ? 0 : spring({ frame: (t - t0) * FPS, fps: FPS, config: { damping: d, stiffness: k, mass: 1 } }));
export const q12 = (t) => Math.floor(t * 12 + 1e-6) / 12;
const NE = '#0B0B0D';

// ---------- texturas de 16 px (dibujadas aquí, no son las del juego) ----------
const TX = {};
const px = (key, f, alfa) => { if (TX[key]) return TX[key]; const c = document.createElement('canvas'); c.width = c.height = 16; const x = c.getContext('2d');
  for (let i = 0; i < 16; i++) for (let j = 0; j < 16; j++) { const v = f(i, j, rnd(i * 17.3 + j * 91.7 + key.length * 7)); if (v) { x.fillStyle = v; x.fillRect(i, j, 1, 1); } }
  const t = new THREE.CanvasTexture(c); t.magFilter = THREE.NearestFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 4; t.colorSpace = THREE.SRGBColorSpace; return (TX[key] = t); };
const de = (cols) => (i, j, r) => cols[Math.floor(r * cols.length)];
const PASTO = ['#79B04A', '#6FA442', '#84BC54', '#689B3D', '#7DB64E'], TIERRA = ['#8A5F3F', '#7C5437', '#966A48', '#6F4A30', '#85593A'], PIEDRA = ['#8B8B8E', '#7F7F82', '#959598', '#77777A'];
const tex = {
  pasto: () => px('pasto', de(PASTO)), tierra: () => px('tierra', de(TIERRA)), piedra: () => px('piedra', de(PIEDRA)),
  lado: () => px('lado', (i, j, r) => (j < 3 + Math.floor(rnd(i * 5.1) * 3) ? PASTO : TIERRA)[Math.floor(r * 5)]),
  hoja: () => px('hoja', (i, j, r) => (r < 0.13 ? null : ['#4C8A35', '#3F7A2B', '#5A9A40', '#356B24'][Math.floor(r * 4)])),
  tronco: () => px('tronco', (i, j, r) => ((i + (r > 0.85 ? 1 : 0)) % 4 === 0 ? '#5A4326' : r > 0.5 ? '#725735' : '#6A5030')), corte: () => px('corte', (i, j) => (Math.max(Math.abs(i - 7.5), Math.abs(j - 7.5)) % 3 < 1.2 ? '#A98A58' : '#C2A26C')),
  tabla: () => px('tabla', (i, j, r) => (j % 4 === 3 ? '#8A6A3C' : (i + Math.floor(j / 4) * 7) % 16 === 0 ? '#8A6A3C' : r > 0.5 ? '#BF9A5E' : '#B48F55')),
  ladrillo: () => px('ladrillo', (i, j, r) => (j % 4 === 3 || (i + (Math.floor(j / 4) % 2) * 4) % 8 === 7 ? '#6C6C70' : r > 0.5 ? '#9A9A9E' : '#8F8F93')),
  vidrio: () => px('vidrio', (i, j) => (i === 0 || j === 0 || i === 15 || j === 15 ? '#D6EEF4' : (i + j === 9 || i + j === 10 || i + j === 20) && i > 2 && j > 2 && i < 13 ? 'rgba(255,255,255,0.75)' : 'rgba(170,215,235,0.16)')),
  lana: () => px('lana', de(['#C23A3A', '#B63232', '#CC4545'])), blanca: () => px('blanca', de(['#F0F0F0', '#E4E4E6', '#FAFAFA'])),
  yerba: () => px('yerba', (i, j) => { const h = [0, 6, 9, 0, 12, 7, 0, 14, 10, 0, 13, 5, 9, 0, 8, 0][i]; return 15 - j < h ? ['#6FA442', '#5E9237', '#84BC54'][(i + j) % 3] : null; }),
  flor: (k) => px('flor' + k, (i, j) => (i === 7 && j > 6 ? '#5E9237' : Math.abs(i - 7) + Math.abs(j - 4) < 3 ? (i === 7 && j === 4 ? '#FFE27A' : ['#E8384F', '#F2F2F2', '#F2C23A'][k]) : null)),
};
const BL = { pasto: ['lado', 'lado', 'pasto', 'tierra', 'lado', 'lado'], tierra: 'tierra', piedra: 'piedra', hoja: 'hoja', tronco: ['tronco', 'tronco', 'corte', 'corte', 'tronco', 'tronco'], tabla: 'tabla', ladrillo: 'ladrillo', vidrio: 'vidrio', lana: 'lana', blanca: 'blanca' };
const LUZ = [0.72, 0.72, 1.0, 0.5, 0.86, 0.86];
function Bloques({ tipo, pos, tinte }) {
  const mats = useMemo(() => LUZ.map((_, k) => new THREE.MeshBasicMaterial({ map: tex[Array.isArray(BL[tipo]) ? BL[tipo][k] : BL[tipo]](), transparent: tipo === 'vidrio', alphaTest: tipo === 'hoja' ? 0.5 : 0, toneMapped: false })), [tipo]);
  mats.forEach((m, k) => m.color.set(tinte).multiplyScalar(LUZ[k]));
  const me = useMemo(() => { const m = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), mats, pos.length); const o = new THREE.Matrix4(), c = new THREE.Color(); pos.forEach((p, i) => { o.setPosition(p[0], p[1], p[2]); m.setMatrixAt(i, o); const s = p[3] ?? 0.94 + rnd(p[0] * 3 + p[1] * 7 + p[2] * 11) * 0.08; m.setColorAt(i, c.setRGB(s, s, s)); }); m.frustumCulled = false; return m; }, [pos, mats]);
  return <primitive object={me} />;
}
const Mata = ({ p, k, tinte }) => <group position={p}>{[0.78, -0.78].map((r) => <mesh key={r} rotation={[0, r, 0]}><planeGeometry args={[0.95, 0.95]} /><meshBasicMaterial map={k < 0 ? tex.yerba() : tex.flor(k)} alphaTest={0.5} side={THREE.DoubleSide} color={tinte} toneMapped={false} /></mesh>)}</group>;
// Mundos: listas {tipo: [[x,y,z],...]}; la cara de arriba del suelo queda en y = 0
export function pradera({ hoyo = [], semilla = 1, casa = false } = {}) {
  const B = { pasto: [], tierra: [], piedra: [], tronco: [], hoja: [], tabla: [], ladrillo: [], vidrio: [] }, matas = [];
  const alt = (x, z) => (z > -6 ? 0 : Math.max(0, Math.round((-(z + 5)) * 0.2 * (0.5 + 0.8 * Math.abs(Math.sin(x * 0.27 + semilla)))) + (Math.sin(x * 0.7 + z) > 0.6 ? 1 : 0)));
  for (let x = -15; x <= 15; x++) for (let z = -19; z <= 5; z++) { if (hoyo.some(([a, b]) => a === x && b === z)) { B.tierra.push([x, -2.5, z]); continue; }
    const h = alt(x, z); B.pasto.push([x, h - 0.5, z]); const m = Math.min(alt(x, z + 1), alt(x - 1, z), alt(x + 1, z)); for (let y = h - 1; y >= m && y > h - 8; y--) (h - y > 3 ? B.piedra : B.tierra).push([x, y - 0.5, z]); if (hoyo.length && Math.abs(x) < 4 && z > -4) B.tierra.push([x, -1.5, z]);
    const r = rnd(x * 31 + z * 17 + semilla); if (r > 0.86 && z < 0.5 && Math.abs(x) > (z > -3 ? 2.2 : 0)) matas.push([[x, h + 0.47, z], r > 0.975 ? Math.floor(rnd(x + z) * 3) : -1]); }
  [[-7, -8], [6, -10], [-3, -13], [10, -7], [-11, -12]].forEach(([x, z], i) => { if (casa && x > 0) return; const h = alt(x, z), a = 4 + (i % 2); for (let y = 0; y < a; y++) B.tronco.push([x, h + y + 0.5, z]);
    for (let dx = -2; dx <= 2; dx++) for (let dz = -2; dz <= 2; dz++) for (let dy = 0; dy < 4; dy++) { const R = dy < 2 ? 2 : 1; if (Math.abs(dx) > R || Math.abs(dz) > R || (Math.abs(dx) === R && Math.abs(dz) === R && rnd(dx * 9 + dz * 5 + dy) > 0.4)) continue; if (dx || dz || dy > 1) B.hoja.push([x + dx, h + a - 1.5 + dy, z + dz]); } });
  if (casa) for (let x = 0; x <= 6; x++) for (let y = 0; y < 5; y++) { const z = -4; const v = false; (y === 0 ? B.ladrillo : x === 0 || x === 6 ? B.tronco : v ? B.vidrio : B.tabla).push([x - 2.5, y + 0.5, z]); if (y === 4) for (let q = 0; q < 2; q++) B.tronco.push([x - 2.5, y + 0.5, z + 0.0 - q]); if (v) B.tabla.push([x - 2.5, y + 0.5, z - 3, 0.35]); }
  return { B, matas };
}
export function cuarto() { const B = { tabla: [], ladrillo: [], tronco: [], vidrio: [], lana: [], blanca: [] };
  for (let x = -5; x <= 5; x++) for (let z = -4; z <= 4; z++) B.tabla.push([x, -0.5, z]);
  for (let x = -5; x <= 5; x++) for (let y = 0; y < 6; y++) { const v = x >= -1 && x <= 1 && y >= 2 && y <= 3; (v ? B.vidrio : Math.abs(x) === 4 ? B.tronco : B.ladrillo).push([x, y + 0.5, -4]); }
  return { B, matas: [] }; }
export const Mundo = ({ m, tinte = '#FFFFFF' }) => <group>{Object.entries(m.B).filter(([, p]) => p.length).map(([k, p]) => <Bloques key={k} tipo={k} pos={p} tinte={tinte} />)}{m.matas.map(([p, k], i) => <Mata key={i} p={p} k={k} tinte={tinte} />)}</group>;
export const Caja = ({ a, p, c, rot }) => <mesh position={p} rotation={rot}><boxGeometry args={a} />{LUZ.map((l, k) => <meshBasicMaterial key={k} attach={`material-${k}`} color={new THREE.Color(c).multiplyScalar(l)} toneMapped={false} />)}</mesh>;
export const Astro = ({ p, s = 2.2, c = '#FFF6D8' }) => <mesh position={p}><planeGeometry args={[s, s]} /><meshBasicMaterial color={c} toneMapped={false} fog={false} /></mesh>;
export const Estrellas = ({ o = 1 }) => <group>{Array.from({ length: 70 }).map((_, i) => <mesh key={i} position={[(rnd(i) - 0.5) * 60, 5 + rnd(i * 3) * 34, -34]}><planeGeometry args={[0.16, 0.16]} /><meshBasicMaterial color="#FFF" transparent opacity={o * (0.4 + rnd(i * 7) * 0.6)} fog={false} /></mesh>)}</group>;
export const NubesCubo = ({ t, c = '#FFFFFF', o = 0.8 }) => <group>{[[-14, 13, -26], [2, 16, -30], [15, 12, -27], [-3, 11, -31]].map(([x, y, z], i) => <mesh key={i} position={[x + t * 0.5, y, z]}><boxGeometry args={[7 + (i % 2) * 4, 0.8, 4]} /><meshBasicMaterial color={c} transparent opacity={o} fog={false} /></mesh>)}</group>;
export const HORA = { tarde: { cielo: '#F2915A', cielo2: '#5E4A8C', tinte: '#FFD3A6' }, noche: { cielo: '#0B1130', cielo2: '#060919', tinte: '#6273B0' }, dia: { cielo: '#A9CBFF', cielo2: '#6FA0FF', tinte: '#FFFFFF' } };
export const Cielo = ({ h }) => { const t = useMemo(() => { const c = document.createElement('canvas'); c.width = 4; c.height = 256; const x = c.getContext('2d'), g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, h.cielo2); g.addColorStop(0.75, h.cielo); x.fillStyle = g; x.fillRect(0, 0, 4, 256); const q = new THREE.CanvasTexture(c); q.colorSpace = THREE.SRGBColorSpace; return q; }, [h]); return <mesh position={[0, 14, -38]}><planeGeometry args={[130, 62]} /><meshBasicMaterial map={t} fog={false} toneMapped={false} /></mesh>; };
function Camara({ p, tg, fov, roll = 0 }) { const { camera, invalidate } = useThree(); useLayoutEffect(() => { invalidate(); }); camera.position.set(...p); if (camera.fov !== fov) { camera.fov = fov; camera.updateProjectionMatrix(); } camera.up.set(Math.sin(roll), Math.cos(roll), 0); camera.lookAt(...tg); return null; }

// ---------- muñecos 2D ----------
const G = 11; // grosor del trazo
const Linea = ({ d, w = G, c = NE }) => <path d={d} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" />;
// boca: nivel 0..3 según el volumen real de la voz; tipo cambia la forma
function Boca({ x, y, n, tipo = 'normal', s = 1 }) {
  const g = (p) => <g transform={`translate(${x} ${y}) scale(${s})`}>{p}</g>;
  if (n <= 0) { const D = { normal: 'M-30,0 Q0,14 30,0', feliz: 'M-42,-8 Q0,36 42,-8', triste: 'M-32,12 Q0,-18 32,12', miedo: 'M-40,6 Q-27,-10 -14,6 T12,6 T38,6', malo: 'M-44,-10 Q0,32 50,-22', plano: 'M-28,0 L28,0' }; return g(<Linea d={D[tipo] || D.normal} w={9 / s} />); }
  const h = [0, 20, 40, 64][n], w = tipo === 'feliz' || tipo === 'malo' ? 52 : tipo === 'miedo' ? 46 : 38 + n * 3; const inv = tipo === 'triste' || tipo === 'miedo';
  const d = inv ? `M${-w},${h * 0.7} Q0,${-h * 1.1} ${w},${h * 0.7} Q0,${h * 1.05} ${-w},${h * 0.7}Z` : `M${-w},${-h * 0.4} Q0,${-h * 0.1} ${w},${-h * 0.4} Q${w * 0.7},${h * 1.2} 0,${h * 1.2} Q${-w * 0.7},${h * 1.2} ${-w},${-h * 0.4}Z`;
  const id = `b${Math.round(x)}${n}${tipo}`; return g(<><clipPath id={id}><path d={d} /></clipPath><path d={d} fill="#5A0F18" /><ellipse clipPath={`url(#${id})`} cx={0} cy={h * 0.95} rx={w * 0.62} ry={h * 0.5} fill="#E8525F" /><path d={d} fill="none" stroke={NE} strokeWidth={9 / s} strokeLinejoin="round" /></>);
}
function Ojos({ e, dx = 0, dy = 0, sep = 50, y = 0, cuad, t, lentes }) {
  const P = [-sep, sep]; const j = e === 'miedo' ? (rnd(Math.floor(t * 12)) - 0.5) * 8 : 0;
  if (e === 'cerrado') return <>{P.map((x) => <Linea key={x} d={`M${x - 24},${y} Q${x},${y + 20} ${x + 24},${y}`} w={9} />)}</>;
  if (e === 'feliz') return <>{P.map((x) => <Linea key={x} d={`M${x - 24},${y + 10} Q${x},${y - 28} ${x + 24},${y + 10}`} w={9} />)}</>;
  if (e === 'apretado') return <>{P.map((x, i) => <Linea key={x} d={i ? `M${x + 24},${y - 22} L${x - 22},${y} L${x + 24},${y + 22}` : `M${x - 24},${y - 22} L${x + 22},${y} L${x - 24},${y + 22}`} w={9} />)}</>;
  const R = { normal: [31, 34, 12], grande: [42, 46, 13], miedo: [44, 50, 7], triste: [35, 34, 15], malo: [35, 30, 11], sueño: [33, 32, 13] }[e] || [31, 34, 12];
  return <>{P.map((x, i) => { const s = i ? 1 : -1; const id = `o${e}${i}${Math.round(y)}`; return <g key={x}><clipPath id={id}><ellipse cx={x} cy={y} rx={R[0]} ry={R[1]} /></clipPath><ellipse cx={x} cy={y} rx={R[0]} ry={R[1]} fill="#FFF" stroke={NE} strokeWidth={8} />
    {cuad ? <rect x={x - R[2] + dx * 15 + j} y={y - R[2] + dy * 15} width={R[2] * 2} height={R[2] * 2} fill={NE} clipPath={`url(#${id})`} /> : <circle cx={x + dx * 15 + j} cy={y + dy * 15} r={R[2]} fill={NE} clipPath={`url(#${id})`} />}
    {e === 'triste' && <Linea d={`M${x - s * 38},${y - 40} L${x + s * -2 - s * -26},${y - 62}`} w={9} />}{e === 'triste' && <circle cx={x - 5} cy={y + 14} r={6} fill="#9FD8FF" />}
    {e === 'malo' && <Linea d={`M${x - s * 36},${y - 18} L${x + s * 34},${y - 48}`} w={13} />}{e === 'miedo' && <Linea d={`M${x - 30},${y - 66 - i * 4} Q${x},${y - 82} ${x + 30},${y - 62}`} w={8} />}{e === 'grande' && <Linea d={`M${x - 28},${y - 62} Q${x},${y - 80} ${x + 28},${y - 62}`} w={8} />}
    {e === 'sueño' && <g><path clipPath={`url(#${id})`} d={`M${x - 50},${y - 60} h100 v${58} h-100Z`} fill={lentes || '#FFF'} /><Linea d={`M${x - 32},${y - 2} L${x + 32},${y - 2}`} w={8} /></g>}</g>; })}</>;
}
// Muñeco: pies en (x, y). Unidades propias: cabeza ~200 px, alto total ~470 px. mI/mD = mano relativa al hombro; pI/pD = pie relativo a la cadera.
export function M2({ id, x, y, s = 1, giro = 0, e = 'normal', dx = 0, dy = 0, boca = 'normal', n = 0, mI = [-62, 96], mD = [62, 96], pI = [-26, 118], pD = [26, 118], cab = 0, aplasta = 0, t, sombra = true, enD, voltea, humo, extra, busto }) {
  const t2 = q12(t); const v = (k) => (rnd(Math.floor(t2 * 12) * 0.5 + k) - 0.5) * 2.2; const res = Math.sin(t2 * 3 + x) * 3; const sy = 1 - aplasta, sx = 1 + aplasta * 0.7;
  const cad = [0, -118], ho = -258 + res; const miembro = (a, b, k) => { const mx = (a[0] + b[0]) / 2 + k, my = (a[1] + b[1]) / 2 + Math.abs(k) * 0.4; return `M${a[0]},${a[1]} Q${mx},${my} ${b[0]},${b[1]}`; };
  const hI = [-52, ho + 16], hD = [52, ho + 16]; const MI = [hI[0] + mI[0], hI[1] + mI[1]], MD = [hD[0] + mD[0], hD[1] + mD[1]];
  const C = { zombi: { cuerpo: '#F4F4F0', pierna: '#4A4F66' }, hueso: { cuerpo: '#D9DBE0', pierna: '#EDEEF0' }, palito: { cuerpo: '#FF8A2B' } }[id];
  const gorda = id !== 'palito';
  const Brazo = ({ a, b, k, c }) => gorda ? <><Linea d={miembro(a, b, k)} w={id === 'hueso' ? 32 : 44} /><Linea d={miembro(a, b, k)} w={id === 'hueso' ? 13 : 24} c={c} />{id === 'zombi' && <circle cx={b[0]} cy={b[1]} r={24} fill="#6DB04C" stroke={NE} strokeWidth={9} />}</> : <Linea d={miembro(a, b, k)} w={G} />;
  return <g transform={`translate(${x} ${y}) rotate(${giro}) scale(${(voltea ? -s : s) * sx} ${s * sy})`}>
    {sombra && <ellipse cx={0} cy={6} rx={96} ry={16} fill="#000" opacity={0.28} />}
    {!busto && [[-1, pI], [1, pD]].map(([k, q]) => <g key={k}><Brazo a={[k * 22, cad[1]]} b={[q[0], cad[1] + q[1]]} k={k * 8} c={C.pierna} /><Linea d={`M${q[0] - 4},${cad[1] + q[1]} L${q[0] + k * 24},${cad[1] + q[1] + 1}`} w={gorda ? 26 : G} /></g>)}
    {id === 'palito' && <Brazo a={hI} b={MI} k={-18} />}
    <path d={`M${-50 + v(1)},${ho} Q0,${ho - 9} ${50 + v(2)},${ho} L${44 + v(3)},${cad[1]} Q0,${cad[1] + 8} ${-44 + v(4)},${cad[1]}Z`} fill={C.cuerpo} stroke={NE} strokeWidth={G} strokeLinejoin="round" />
    {id === 'zombi' && <><path d={`M-14,${ho} L14,${ho} L8,${ho + 20} L20,${ho + 98} L0,${ho + 116} L-20,${ho + 98} L-8,${ho + 20}Z`} fill="#D8343F" stroke={NE} strokeWidth={8} strokeLinejoin="round" /><path d={`M${30},${ho + 92} l12,10 l-14,8`} fill="none" stroke={NE} strokeWidth={6} /></>}
    {id === 'hueso' && <>{[24, 54, 84].map((q) => <Linea key={q} d={`M-30,${ho + q} Q0,${ho + q + 12} 30,${ho + q}`} w={8} c="#6E727C" />)}</>}
    {gorda && <Brazo a={hI} b={MI} k={-16} c={id === 'zombi' ? '#F4F4F0' : '#EDEEF0'} />}<Brazo a={hD} b={MD} k={16} c={id === 'zombi' ? '#F4F4F0' : '#EDEEF0'} />
    {enD && <g transform={`translate(${MD[0]} ${MD[1]})`}>{enD}</g>}
    <g transform={`translate(0 ${ho - 88}) rotate(${cab})`}>
      {id === 'zombi' && <><rect x={-104 + v(5)} y={-98} width={208} height={192} rx={34} fill="#6DB04C" stroke={NE} strokeWidth={G} /><path d="M-70,-92 l26,30 l18,-26 l22,24 l16,-28" fill="#4E8A34" stroke={NE} strokeWidth={8} strokeLinejoin="round" /><path d="M66,62 l22,-10 m-20,-8 l22,24" stroke={NE} strokeWidth={6} fill="none" /><Ojos e={e} dx={dx} dy={dy} y={-14} t={t2} cuad lentes="#6DB04C" /><Boca x={0} y={50} n={n} tipo={boca} s={0.9} />{n === 0 && <path d="M12,56 l8,20 l10,-19Z" fill="#FFF" stroke={NE} strokeWidth={5} />}</>}
      {id === 'hueso' && <><path d={`M-88,-20 Q-92,-100 0,-100 Q92,-100 88,-20 Q88,34 58,44 L56,92 L-56,92 L-58,44 Q-88,34 -88,-20Z`} fill="#F3F3F1" stroke={NE} strokeWidth={G} strokeLinejoin="round" />{['cerrado', 'feliz', 'apretado'].includes(e) ? <Ojos e={e} y={-14} sep={40} t={t2} /> : [-40, 40].map((q) => <g key={q}><ellipse cx={q} cy={-14} rx={e === 'miedo' ? 35 : 29} ry={e === 'miedo' ? 42 : 34} fill={NE} /><circle cx={q + dx * 11 + (e === 'miedo' ? v(q) * 2 : 0)} cy={-14 + dy * 12} r={e === 'miedo' ? 6 : 9} fill="#FFF" />{e === 'triste' && <Linea d={q < 0 ? 'M-66,-54 L-26,-72' : 'M66,-54 L26,-72'} w={8} />}</g>)}<path d="M-7,30 L0,16 L7,30Z" fill={NE} /><g transform="translate(0 56)">{n > 0 ? <Boca x={0} y={0} n={n} tipo={boca} s={0.8} /> : <><Linea d="M-34,4 L34,4" w={7} />{[-20, 0, 20].map((q) => <Linea key={q} d={`M${q},-7 L${q},15`} w={5} />)}</>}</g><path d="M-30,104 L0,118 L30,104 L30,136 L0,120 L-30,136Z" fill="#3C7BE0" stroke={NE} strokeWidth={8} strokeLinejoin="round" /></>}
      {id === 'palito' && <><ellipse cx={0} cy={0} rx={102 + v(6)} ry={94} fill="#FFF" stroke={NE} strokeWidth={G} /><path d="M-26,-92 Q-34,-132 4,-136 M4,-94 Q4,-128 34,-126 M-4,-94 Q-14,-116 -44,-116" fill="none" stroke={NE} strokeWidth={9} strokeLinecap="round" /><Ojos e={e} dx={dx} dy={dy} y={-8} sep={42} t={t2} /><Boca x={0} y={48} n={n} tipo={boca} s={0.85} /></>}
      {extra}
    </g>
    {humo > 0 && Array.from({ length: 7 }).map((_, i) => { const u = (t * 0.9 + i / 7) % 1; return <circle key={i} cx={-70 + i * 24 + Math.sin(u * 7 + i) * 16} cy={-430 - u * 190} r={13 + u * 26} fill="#8E8E94" opacity={(1 - u) * 0.75 * humo} />; })}
    {humo > 0 && [[-70, -440], [0, -462], [66, -438], [-60, -250], [58, -236]].map(([a, b], i) => { const f = 1 + 0.25 * Math.sin(t2 * 26 + i * 2); return <g key={'q' + i} transform={`translate(${a} ${b}) scale(${humo} ${humo * f})`}><path d="M-22,14 Q-30,-18 -8,-34 Q-8,-14 4,-46 Q28,-20 22,14Z" fill="#FF8A1E" stroke={NE} strokeWidth={6} /><path d="M-9,12 Q-10,-6 2,-16 Q12,-2 9,12Z" fill="#FFE05A" /></g>; })}
  </g>;
}

// ---------- subtítulos: 1–3 palabras, arriba, un color por personaje ----------
export function Subs({ L, t, y = 505, col }) {
  const l = L.find((q) => t >= q.ini - 0.02 && t < q.fin + 0.1); if (!l) return null;
  const w = l.t.split(' '); const gr = []; w.forEach((p) => { const u = gr[gr.length - 1]; if (u && u.length < 3 && (u.join(' ') + p).length < 13 && !/[.!?]$/.test(u[u.length - 1])) u.push(p); else gr.push([p]); });
  const tot = gr.reduce((a, g) => a + g.join('').length + 1, 0); let ac = 0, k = 0; const f = clamp((t - l.ini) / (l.fin - l.ini)); for (let i = 0; i < gr.length; i++) { if (f >= ac / tot) k = i; ac += gr[i].join('').length + 1; }
  const tx = gr[k].join(' ').replace(/[.,]$/, ''); const g = l.grito;
  return <text x={540} y={y} textAnchor="middle" fontFamily="Liberation Sans" fontWeight={700} fontSize={g ? 92 : 80} fill={col[l.q]} stroke={NE} strokeWidth={17} paintOrder="stroke" strokeLinejoin="round" style={{ filter: 'drop-shadow(0 5px 0 rgba(0,0,0,.45))' }}>{g ? tx.toUpperCase() : tx}</text>;
}
export const nivel = (L, q, t) => { const l = L.find((a) => (a.q === q || a.q2 === q) && t >= a.ini && t < a.fin); if (!l) return 0; return l.env[Math.floor((q12(t) - l.ini) * 12 + 0.5)] ?? 0; };

export function Pelicula({ SH, dur, banda, L, col }) {
  const t = useCurrentFrame() / FPS; let i = 0; while (i + 1 < SH.length && t >= SH[i + 1].t - 1e-6) i++;
  const lt = t - SH[i].t, d = (i + 1 < SH.length ? SH[i + 1].t : dur) - SH[i].t; const { cam, mundo, ov, blur = 0, z = 1, sac = 0 } = SH[i].f(lt, t, d);
  const jx = Math.sin(t * 97) * sac, jy = Math.cos(t * 83) * sac;
  return <div style={{ width: W, height: H, background: '#000', position: 'relative', overflow: 'hidden' }}>
    <div style={{ position: 'absolute', inset: 0, transform: `translate(${jx}px,${jy}px) scale(${z})`, transformOrigin: '50% 60%' }}>
      <div style={{ position: 'absolute', inset: 0, filter: blur ? `blur(${blur}px)` : undefined }}><ThreeCanvas frameloop="demand" width={W} height={H} dpr={1} flat gl={{ antialias: true, preserveDrawingBuffer: true }} camera={{ fov: 60, position: [0, 2, 5], near: 0.05, far: 120 }}><Camara {...cam} /><group key={i}>{mundo}</group></ThreeCanvas></div>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: 'absolute', inset: 0, overflow: 'visible' }}>{ov}</svg>
    </div>
    <div style={{ position: 'absolute', left: 0, top: 0, width: W, height: BANDA, background: '#FFF', color: '#0B0B0D', font: '700 61px "Liberation Sans"', display: 'flex', alignItems: 'flex-end', justifyContent: 'center', textAlign: 'center', paddingBottom: 62, boxSizing: 'border-box' }}>{banda}</div>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: 'absolute', inset: 0 }}><Subs L={L} t={t} col={col} /></svg>
  </div>;
}
