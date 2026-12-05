// v41 3D · prueba de estilo: Xeno y Sofía en 3D toon (misma ropa que en 2D) + etiqueta de neón como cartel flotante.
// Gimnasio de la final. Respiración, parpadeo, giro de cabeza suave y cámara que empuja despacio.
import React, { useMemo } from 'react';
import { useCurrentFrame, AbsoluteFill } from 'remotion';
import { ThreeCanvas } from '@remotion/three';
import * as THREE from 'three';
import { Part, Cam, tw } from './kit.jsx';

export const W3 = 1920, H3 = 1080, DUR3 = 150;
const S = (r, w = 32, h = 24) => <sphereGeometry args={[r, w, h]} />;
const CY = (rt, rb, h, n = 28) => <cylinderGeometry args={[rt, rb, h, n]} />;
const BX = (x, y, z) => <boxGeometry args={[x, y, z]} />;
const flat = (c) => ({ basic: true, color: c, t: 0, shadow: false });

// cartel de neón (canvas → textura). Se ve siempre de frente (sprite).
const labelTex = (txt, c) => { const cv = document.createElement('canvas'); cv.width = 640; cv.height = 220; const g = cv.getContext('2d');
  g.shadowColor = c; g.shadowBlur = 34; g.fillStyle = 'rgba(11,8,22,0.88)'; g.strokeStyle = c; g.lineWidth = 12;
  const r = 52, x = 40, y = 30, w = 560, h = 140; g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); g.fill(); g.stroke();
  g.beginPath(); g.moveTo(300, y + h + 6); g.lineTo(320, y + h + 34); g.lineTo(340, y + h + 6); g.fillStyle = c; g.fill();
  g.font = '900 104px "Arial Black", Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = c; g.shadowBlur = 24; g.fillText(txt, 320, y + h / 2 + 6);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
const Etiqueta3D = ({ txt, c, pos, t, at = 0.2 }) => { const tex = useMemo(() => labelTex(txt, c), [txt, c]);
  const u = tw(t, at, at + 0.35), fl = t - at < 0.5 ? (Math.sin(t * 70) > 0 ? 1 : 0.4) : 0.95 + 0.05 * Math.sin(t * 9);
  if (u <= 0) return null;
  return <sprite position={[pos[0], pos[1] + Math.sin(t * 2.2) * 0.03, pos[2]]} scale={[1.25 * u, 0.43 * u, 1]}><spriteMaterial map={tex} transparent opacity={fl} depthWrite={false} toneMapped={false} /></sprite>; };

// ojo anime: blanco + iris + pupila + 2 brillos, aplastado en Y al parpadear
const Ojo = ({ x, iris, blink, lash }) => <group position={[x, 0.0, 0.5]} rotation={[0, x * 0.9, 0]} scale={[1.3, 1.38 * blink, 1]}>
  <Part geo={<circleGeometry args={[0.15, 32]} />} {...flat('#FFFFFF')} />
  <Part geo={<circleGeometry args={[0.11, 32]} />} pos={[0, -0.01, 0.002]} {...flat(iris)} />
  <Part geo={<circleGeometry args={[0.055, 24]} />} pos={[0, -0.01, 0.004]} {...flat('#14101C')} />
  <Part geo={<circleGeometry args={[0.035, 16]} />} pos={[0.04, 0.045, 0.006]} {...flat('#FFFFFF')} />
  <Part geo={<circleGeometry args={[0.018, 12]} />} pos={[-0.045, -0.05, 0.006]} {...flat('#FFFFFF')} />
  {lash && <Part geo={<torusGeometry args={[0.15, 0.016, 6, 20, Math.PI * 0.8]} />} pos={[0, 0, 0.007]} rot={[0, 0, Math.PI * 0.1]} {...flat('#2A1A14')} />}
</group>;

// cabeza común: esfera de piel con ojos, cachetes y boca al frente
const Cara = ({ t, iris, boca, lash, sudor }) => { const bl = (t % 3.7) > 3.6 ? 0.12 : 1;
  return <group>
    <Part geo={S(0.55, 48, 36)} color="#FFF1E6" t={0.018} />
    <group position={[0, -0.04, 0.03]}>
      <Ojo x={-0.21} iris={iris} blink={bl} lash={lash} /><Ojo x={0.21} iris={iris} blink={bl} lash={lash} />
      <Part geo={<circleGeometry args={[0.07, 20]} />} pos={[-0.33, -0.17, 0.43]} rot={[0, -0.6, 0]} {...flat('#FFB3BE')} />
      <Part geo={<circleGeometry args={[0.07, 20]} />} pos={[0.33, -0.17, 0.43]} rot={[0, 0.6, 0]} {...flat('#FFB3BE')} />
      {boca === 'ola' ? [0, 1, 2, 3].map((k) => <Part key={k} geo={<torusGeometry args={[0.028, 0.009, 6, 12, Math.PI]} />} pos={[-0.08 + k * 0.053, -0.27, 0.49]} rot={[0, 0, k % 2 ? Math.PI : 0]} {...flat('#2A1A20')} />)
        : <Part geo={<torusGeometry args={[0.08, 0.012, 6, 20, Math.PI]} />} pos={[0, -0.24, 0.49]} rot={[0, 0, Math.PI]} {...flat('#2A1A20')} />}
      {sudor && [[-0.42, 0.18], [0.44, 0.12]].map(([sx, sy], k) => <Part key={k} geo={S(0.045)} pos={[sx, sy - ((t * 0.4 + k * 0.5) % 1) * 0.12, 0.3]} scale={[1, 1.5, 1]} color="#8FD8FF" t={0.008} />)}
    </group></group>; };

const Xeno3D = ({ t, x, rotY = 0 }) => { const br = 1 + Math.sin(t * 2.4) * 0.015, hd = Math.sin(t * 0.8) * 0.06;
  return <group position={[x, 0, 0]} rotation={[0, rotY, 0]}>
    {[-0.13, 0.13].map((lx) => <group key={lx}><Part geo={CY(0.09, 0.08, 0.55)} pos={[lx, 0.28, 0]} color="#2E3A5A" /><Part geo={BX(0.2, 0.1, 0.3)} pos={[lx, 0.04, 0.05]} color="#F4F4F4" /></group>)}
    <group scale={[1, br, 1]}>
      <Part geo={CY(0.3, 0.36, 0.62)} pos={[0, 0.85, 0]} color="#2FB566" />
      <Part geo={BX(0.3, 0.16, 0.05)} pos={[0, 0.68, 0.33]} color="#27A05A" /><Part geo={<torusGeometry args={[0.22, 0.08, 12, 28]} />} pos={[0, 1.17, -0.04]} rot={[1.35, 0, 0]} color="#27A05A" />{[-1, 1].map((d) => <Part key={`s${d}`} geo={S(0.13)} pos={[d * 0.33, 1.1, 0]} color="#2FB566" />)}
      {[-0.05, 0.05].map((dx) => <Part key={dx} geo={CY(0.008, 0.008, 0.2, 6)} pos={[dx, 1.02, 0.34]} color="#FFFFFF" t={0.004} />)}
      <Part geo={CY(0.06, 0.06, 0.01, 12)} pos={[0, 0.82, 0.355]} rot={[Math.PI / 2, 0, 0]} {...flat('#FFFFFF')} />
      {[-1, 1].map((d) => <Part key={d} geo={CY(0.09, 0.08, 0.56)} pos={[d * 0.4, 0.86, 0.02]} rot={[0, 0, d * 0.18 + d * Math.sin(t * 1.3) * 0.03]} color="#2FB566" />)}
      {[-1, 1].map((d) => <Part key={`h${d}`} geo={S(0.08)} pos={[d * 0.45, 0.56, 0.04]} color="#FFF1E6" />)}
    </group>
    <group position={[0, 1.62, 0]} rotation={[0.04, hd, Math.sin(t * 0.6) * 0.03]}>
      <Cara t={t} iris="#6A4FD8" boca="ola" sudor />
      {[[-0.46, 0.08, 0.05], [0.46, 0.08, 0.05], [-0.36, 0.26, 0.28], [0.36, 0.26, 0.28], [-0.14, 0.27, 0.45], [0.14, 0.27, 0.45]].map(([hx, hy, hz], k) => <Part key={k} geo={<coneGeometry args={[0.1, 0.26, 10]} />} pos={[hx, hy, hz]} rot={[2.6, 0, hx * -1.6]} color="#7A4A2A" />)}
      <Part geo={<sphereGeometry args={[0.58, 40, 20, 0, Math.PI * 2, 0, Math.PI / 2]} />} pos={[0, 0.24, -0.03]} rot={[-0.18, 0, 0]} color="#1C1C24" />
      <Part geo={<cylinderGeometry args={[0.4, 0.4, 0.04, 32, 1, false, -Math.PI * 0.5, Math.PI]} />} pos={[0, 0.3, 0.38]} rot={[0.22, Math.PI, 0]} scale={[1, 1, 1.15]} color="#FFD23F" />
      <Part geo={CY(0.11, 0.11, 0.02, 24)} pos={[0, 0.55, 0.33]} rot={[0.85, 0, 0]} color="#FFD23F" /><Part geo={<torusGeometry args={[0.05, 0.016, 8, 16]} />} pos={[0, 0.555, 0.345]} rot={[0.85, 0, 0]} {...flat('#1C1C24')} />
    </group></group>; };

const Sofia3D = ({ t, x, rotY = 0 }) => { const br = 1 + Math.sin(t * 2.2 + 1) * 0.015, hd = Math.sin(t * 0.7 + 2) * 0.05;
  return <group position={[x, 0, 0]} rotation={[0, rotY, 0]}>
    {[-0.12, 0.12].map((lx) => <group key={lx}><Part geo={CY(0.08, 0.075, 0.55)} pos={[lx, 0.28, 0]} color="#3A3050" /><Part geo={BX(0.18, 0.1, 0.28)} pos={[lx, 0.04, 0.05]} color="#6A4FA8" /></group>)}
    <group scale={[1, br, 1]}>
      <Part geo={CY(0.27, 0.34, 0.62)} pos={[0, 0.85, 0]} color="#9A7AE0" />
      <Part geo={BX(0.2, 0.56, 0.05)} pos={[0, 0.86, 0.3]} color="#FFFFFF" />{[-1, 1].map((d) => <Part key={`s${d}`} geo={S(0.12)} pos={[d * 0.3, 1.1, 0]} color="#9A7AE0" />)}
      {[0.68, 0.84, 1.0].map((by) => <Part key={by} geo={S(0.022)} pos={[0.13, by, 0.32]} color="#FFD23F" t={0.006} />)}
      {[-1, 1].map((d) => <Part key={d} geo={CY(0.085, 0.075, 0.56)} pos={[d * 0.38, 0.86, 0.02]} rot={[0, 0, d * 0.15 + d * Math.sin(t * 1.1 + 1) * 0.03]} color="#9A7AE0" />)}
      {[-1, 1].map((d) => <Part key={`h${d}`} geo={S(0.075)} pos={[d * 0.42, 0.57, 0.04]} color="#FFF1E6" />)}
    </group>
    <group position={[0, 1.62, 0]} rotation={[0.03, hd, Math.sin(t * 0.5 + 1) * 0.03]}>
      <Part geo={BX(1.1, 1.25, 0.32)} pos={[0, -0.32, -0.24]} color="#6A3A22" />
      <Cara t={t + 1.3} iris="#9A5A22" boca="sonrisa" lash />
      <Part geo={<sphereGeometry args={[0.6, 40, 24, 0, Math.PI * 2, 0, Math.PI * 0.4]} />} pos={[0, 0.06, -0.05]} rot={[-0.22, 0, 0]} color="#7A4426" />{[-0.3, -0.12, 0.08, 0.26].map((bx, k) => <Part key={`b${k}`} geo={<coneGeometry args={[0.1, 0.3, 8]} />} pos={[bx, 0.3, 0.42]} rot={[2.75, 0, bx * -1.2]} color="#7A4426" />)}
      {[-0.5, 0.5].map((sx) => <Part key={sx} geo={CY(0.14, 0.17, 1.0)} pos={[sx, -0.42, 0.02]} color="#7A4426" />)}
      <Part geo={<octahedronGeometry args={[0.1, 0]} />} pos={[0.36, 0.38, 0.36]} scale={[1, 1, 0.4]} rot={[0, 0, t * 0.5]} color="#FFD23F" />
    </group></group>; };

// gimnasio: piso de madera, muro, gradas con público, marcador, tablero y aro, polvo en el aire
const Gimnasio = ({ t }) => <group>
  <Part geo={BX(14, 0.1, 10)} pos={[0, -0.05, -2]} color="#D9A462" t={0} />
  {Array.from({ length: 14 }).map((_, k) => <Part key={k} geo={BX(0.02, 0.101, 10)} pos={[-7 + k, -0.045, -2]} {...flat('#B9844A')} />)}
  <Part geo={<torusGeometry args={[1.8, 0.03, 6, 64]} />} pos={[0, 0.01, -1.2]} rot={[Math.PI / 2, 0, 0]} {...flat('#FFFFFF')} />
  <Part geo={BX(14, 6, 0.2)} pos={[0, 3, -5]} color="#E8D2A8" t={0} />
  {[0, 1, 2, 3].map((r) => <Part key={r} geo={BX(12, 0.35, 0.8)} pos={[0, 0.2 + r * 0.4, -4.3 + r * 0.25]} color="#8A6A4A" />)}
  {Array.from({ length: 22 }).map((_, k) => { const r = k % 3, xx = -5.5 + (k * 0.53) % 11; const c = ['#E86A5C', '#4C7CC8', '#7CC07A', '#B07AD6', '#FFB347'][k % 5];
    return <group key={k} position={[xx, 0.75 + r * 0.4 + Math.abs(Math.sin(t * 3 + k)) * 0.04, -4.1 + r * 0.25]}><Part geo={CY(0.14, 0.17, 0.4, 10)} color={c} t={0.01} /><Part geo={S(0.15, 12, 10)} pos={[0, 0.33, 0]} color="#F2D2B8" t={0.01} /></group>; })}
  <Part geo={BX(2.2, 0.8, 0.1)} pos={[-2.6, 4.1, -4.85]} color="#1A1424" />
  <Part geo={BX(0.6, 0.4, 0.02)} pos={[-3.15, 4.1, -4.79]} {...flat('#FF4F5E')} /><Part geo={BX(0.6, 0.4, 0.02)} pos={[-2.05, 4.1, -4.79]} {...flat('#5CE8FF')} />
  <Part geo={BX(1.6, 1.0, 0.06)} pos={[2.8, 3.6, -4.8]} color="#FFFFFF" />
  <Part geo={BX(0.6, 0.45, 0.07)} pos={[2.8, 3.45, -4.78]} {...flat('#E8344A')} /><Part geo={BX(0.5, 0.35, 0.08)} pos={[2.8, 3.45, -4.77]} {...flat('#FFFFFF')} />
  <Part geo={<torusGeometry args={[0.3, 0.025, 8, 32]} />} pos={[2.8, 3.1, -4.45]} rot={[Math.PI / 2, 0, 0]} color="#FF6A1A" />
  {Array.from({ length: 30 }).map((_, k) => <mesh key={k} position={[-4 + (k * 0.71) % 8, 0.4 + ((k * 0.37 + t * 0.08) % 3.5), -2.5 + (k % 5) * 0.6]}><sphereGeometry args={[0.015, 6, 6]} /><meshBasicMaterial color="#FFF6D8" transparent opacity={0.5} /></mesh>)}
</group>;

export const IQ3D = () => { const f = useCurrentFrame(), t = f / 30;
  return <AbsoluteFill style={{ background: '#2A1E14' }}>
    <ThreeCanvas width={W3} height={H3} dpr={1} camera={{ fov: 32, position: [0, 1.6, 6] }} gl={{ antialias: true }} shadows>
      <color attach="background" args={['#E8D2A8']} />
      <fog attach="fog" args={['#E8C898', 7, 16]} />
      <Cam t={t} keys={[[0, 0.45, 1.9, 7.0, 0, 1.55, 0], [5, -0.15, 1.85, 5.8, 0, 1.6, 0]]} />
      <ambientLight intensity={1.15} />
      <directionalLight position={[3, 6, 4]} intensity={1.7} castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-5} shadow-camera-right={5} shadow-camera-top={5} shadow-camera-bottom={-5} />
      <directionalLight position={[-4, 3, -3]} intensity={0.9} color="#9ED8FF" />
      <pointLight position={[-1.6, 2.6, 1]} intensity={6} distance={4} color="#FFD23F" />
      <pointLight position={[1.6, 2.6, 1]} intensity={6} distance={4} color="#5CFF9A" />
      <Gimnasio t={t} />
      <Xeno3D t={t} x={-0.95} rotY={0.28} />
      <Sofia3D t={t} x={0.95} rotY={-0.28} />
      <Etiqueta3D txt="100 IQ" c="#FFD23F" pos={[-0.95, 2.72, 0]} t={t} at={0.3} />
      <Etiqueta3D txt="151 IQ" c="#5CFF9A" pos={[0.95, 2.72, 0]} t={t} at={0.8} />
    </ThreeCanvas>
    <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.45) 100%)' }} />
  </AbsoluteFill>; };
