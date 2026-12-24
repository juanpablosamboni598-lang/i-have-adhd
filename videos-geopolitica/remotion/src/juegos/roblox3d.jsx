// Motor "Roblox viral": muñecos 3D propios (cabeza de cubo redondeado, pelo brillante, manos con dedos), caras de tinta tipo meme dibujadas aquí,
// casa saturada, gran angular bajo y marco negro con título "POV". Brazos y piernas por cinemática inversa: basta decir dónde va la mano.
import React, { useMemo, useState, useEffect, useLayoutEffect } from 'react';
import { useCurrentFrame, Easing, spring, delayRender, continueRender } from 'remotion';
import { ThreeCanvas } from '@remotion/three';
import { useThree } from '@react-three/fiber';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import * as THREE from 'three';

export const FPS = 30, W = 1080, H = 1920;
export const VENTANA = { y: 270, h: 1440 };
export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const EIO = Easing.bezier(0.65, 0, 0.35, 1), EOUT = Easing.bezier(0.16, 1, 0.3, 1), EIN = Easing.bezier(0.7, 0, 0.84, 0);
export const mix = (a, b, k) => a + (b - a) * k;
export const mix3 = (a, b, k) => [mix(a[0], b[0], k), mix(a[1], b[1], k), mix(a[2], b[2], k)];
export const tw = (t, t0, t1, a = 0, b = 1, e = EIO) => a + (b - a) * e(clamp((t - t0) / Math.max(1e-6, t1 - t0)));
export const rnd = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export const sp = (t, t0, d = 10, k = 200) => (t < t0 ? 0 : spring({ frame: (t - t0) * FPS, fps: FPS, config: { damping: d, stiffness: k, mass: 1 } }));
const TI = '#0E0B0D';

// ---------- texturas ----------
const TX = {};
export const lienzo = (key, w, h, draw, rep) => {
  if (TX[key]) return TX[key];
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); }
  return (TX[key] = t);
};
export const tono = (hex, k) => { const c = new THREE.Color(hex), h = {}; c.getHSL(h); c.setHSL(h.h, h.s, clamp(h.l + k)); return '#' + c.getHexString(); };
export const rr = (x, a, b, w, h, r) => { x.beginPath(); x.roundRect(a, b, w, h, r); };
const telaTx = (col, pat) => lienzo('tela' + col + pat, 512, 512, (x, w, h) => {
  x.fillStyle = col; x.fillRect(0, 0, w, h);
  if (pat === 'puntos') { x.fillStyle = '#FFFFFF'; for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { x.beginPath(); x.arc(i * 64 + (j % 2) * 32 + 16, j * 64 + 32, 13, 0, 7); x.fill(); } }
  if (pat === 'rayas') { x.fillStyle = tono(col, 0.3); for (let j = 0; j < 6; j++) x.fillRect(0, j * 86, w, 40); }
  for (let i = 0; i < 46; i++) { const a = rnd(i) * w, b = rnd(i * 3) * h, l = 60 + rnd(i * 5) * 150, g = (rnd(i * 7) - 0.5) * 120; // pliegues
    x.lineCap = 'round'; x.strokeStyle = 'rgba(0,0,0,0.13)'; x.lineWidth = 9 + rnd(i * 2) * 12; x.beginPath(); x.moveTo(a, b); x.quadraticCurveTo(a + g, b + l * 0.5, a + g * 0.4, b + l); x.stroke();
    x.strokeStyle = 'rgba(255,255,255,0.15)'; x.lineWidth = 6; x.beginPath(); x.moveTo(a + 13, b); x.quadraticCurveTo(a + g + 13, b + l * 0.5, a + g * 0.4 + 13, b + l); x.stroke(); }
});
const peloTx = (col) => lienzo('pelo' + col, 256, 256, (x, w, h) => { x.fillStyle = col; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 90; i++) { x.strokeStyle = i % 3 ? tono(col, -0.05) : tono(col, 0.07); x.globalAlpha = 0.4; x.lineWidth = 2 + rnd(i) * 5; const a = rnd(i * 3) * w; x.beginPath(); x.moveTo(a, 0); x.bezierCurveTo(a + 20 * rnd(i * 5), 80, a - 24 * rnd(i * 9), 170, a + 10, 256); x.stroke(); } x.globalAlpha = 1; });
const alfombraTx = (col) => lienzo('alf' + col, 512, 512, (x, w, h) => { x.fillStyle = col; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 9000; i++) { x.fillStyle = rnd(i) > 0.5 ? tono(col, 0.09) : tono(col, -0.09); x.globalAlpha = 0.6; x.fillRect(rnd(i * 3) * w, rnd(i * 7) * h, 3, 2 + rnd(i * 2) * 6); } x.globalAlpha = 1; }, [5, 5]);
const paredTx = (a, b, rep = 2.2) => lienzo('par' + a + b + rep, 1024, 512, (x, w, h) => { x.fillStyle = a; x.fillRect(0, 0, w, h); x.fillStyle = b; for (let i = 0; i < 8; i++) x.fillRect(i * 128 + 54, 0, 13, h);
  for (let i = 0; i < 2600; i++) { x.fillStyle = 'rgba(0,0,0,0.05)'; x.fillRect(rnd(i) * w, rnd(i * 3) * h, 3, 3); } }, [rep, 1]);
const maderaTx = (col) => lienzo('mad' + col, 512, 512, (x, w, h) => { x.fillStyle = col; x.fillRect(0, 0, w, h); for (let i = 0; i < 60; i++) { x.strokeStyle = tono(col, -0.07); x.lineWidth = 2 + rnd(i) * 3; const b = rnd(i * 3) * h; x.beginPath(); x.moveTo(0, b); x.bezierCurveTo(170, b + 14, 340, b - 14, w, b + 6); x.stroke(); } });
const pastoTx = () => lienzo('pasto', 512, 512, (x, w, h) => { x.fillStyle = '#5DAE3E'; x.fillRect(0, 0, w, h); for (let i = 0; i < 12000; i++) { x.fillStyle = ['#4C9A33', '#6EC04A', '#83CE58', '#3F8A2C'][i % 4]; x.globalAlpha = 0.7; x.fillRect(rnd(i * 3) * w, rnd(i * 7) * h, 2, 4 + rnd(i) * 9); } x.globalAlpha = 1; }, [9, 9]);
const asfaltoTx = () => lienzo('asf', 256, 256, (x, w, h) => { x.fillStyle = '#4B4E57'; x.fillRect(0, 0, w, h); for (let i = 0; i < 3000; i++) { x.fillStyle = i % 2 ? '#5A5E68' : '#3E4149'; x.fillRect(rnd(i) * w, rnd(i * 3) * h, 2, 2); } }, [10, 3]);
const cieloTx = () => lienzo('cielo', 16, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#1E73D8'); g.addColorStop(0.6, '#7CC0F5'); g.addColorStop(1, '#DDF0FB'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
const sombraTx = () => lienzo('somb', 128, 128, (x) => { const g = x.createRadialGradient(64, 64, 4, 64, 64, 63); g.addColorStop(0, 'rgba(10,4,16,0.75)'); g.addColorStop(0.55, 'rgba(10,4,16,0.32)'); g.addColorStop(1, 'rgba(10,4,16,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); });
export const haloTx = () => lienzo('halo', 256, 256, (x) => { const g = x.createRadialGradient(128, 128, 4, 128, 128, 126); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.3, 'rgba(255,255,255,0.4)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 256, 256); });

// Materiales ligeros (el render es por software): mate por defecto y con brillo solo si rough < 0.45
const Mat = ({ c, map, rough = 0.62, em }) => (rough < 0.45 ? <meshPhongMaterial color={map ? '#FFFFFF' : c} map={map} shininess={38} specular="#4c4c4c" emissive={em || '#000000'} /> : <meshLambertMaterial color={map ? '#FFFFFF' : c} map={map} emissive={em || '#000000'} />);
const GEO = {}; const geoCaja = (a, r, sm) => { const k = [...a, r, sm].map((v) => v.toFixed(3)).join(); return GEO[k] || (GEO[k] = new RoundedBoxGeometry(a[0], a[1], a[2], sm, r)); };
export const RB = ({ a, p, c, r = 0.05, rot, map, rough, em, sm = 3 }) => <mesh geometry={geoCaja(a, Math.min(r, Math.min(...a) / 2 - 0.001), sm)} position={p} rotation={rot} castShadow receiveShadow><Mat c={c} map={map} rough={rough} em={em} /></mesh>;
const Cil = ({ a, p, c, rot, rough = 0.6, map, em }) => <mesh position={p} rotation={rot} castShadow receiveShadow><cylinderGeometry args={a} /><Mat c={c} map={map} rough={rough} em={em} /></mesh>;
const Esf = ({ r, p, c, s, rough = 0.6, em, basic }) => <mesh position={p} scale={s} castShadow={!basic}><sphereGeometry args={[r, 20, 16]} />{basic ? <meshBasicMaterial color={c} /> : <Mat c={c} rough={rough} em={em} />}</mesh>;

// ---------- caras de tinta (dibujo propio, 512x512) ----------
export function cara(x, o) {
  x.clearRect(0, 0, 512, 512); x.lineCap = 'round'; x.lineJoin = 'round'; x.strokeStyle = TI; x.fillStyle = TI;
  const { e, t = 0, mx = 0, my = 0, k = 1 } = o; const tem = (a) => (rnd(Math.floor(t * 20) + a) - 0.5);
  const L = (w, ...p) => { x.lineWidth = w; x.strokeStyle = TI; x.beginPath(); x.moveTo(p[0], p[1]); if (p.length === 4) x.lineTo(p[2], p[3]); else if (p.length === 6) x.quadraticCurveTo(p[2], p[3], p[4], p[5]); else x.bezierCurveTo(...p.slice(2)); x.stroke(); };
  const P = (fill, w, f) => { x.beginPath(); f(); x.closePath(); if (fill) { x.fillStyle = fill; x.fill(); } if (w) { x.lineWidth = w; x.strokeStyle = TI; x.stroke(); } };
  const ojo = (cx, cy, rx, ry, pr, dx = 0, dy = 0, iris) => { P('#FFF', 7, () => x.ellipse(cx, cy, rx, ry, 0, 0, 7)); x.save(); x.beginPath(); x.ellipse(cx, cy, rx - 3, ry - 3, 0, 0, 7); x.clip();
    if (iris) { x.fillStyle = iris; x.beginPath(); x.arc(cx + dx, cy + dy, pr * 1.9, 0, 7); x.fill(); x.lineWidth = 4; x.stroke(); } x.fillStyle = TI; x.beginPath(); x.arc(cx + dx, cy + dy, pr, 0, 7); x.fill(); x.fillStyle = '#FFF'; x.beginPath(); x.arc(cx + dx - pr * 0.3, cy + dy - pr * 0.4, pr * 0.3, 0, 7); x.fill(); x.restore(); };
  const venas = (cx, cy, r, n = 9) => { for (let i = 0; i < n; i++) { const a = i / n * 6.28 + 0.2; x.strokeStyle = '#D21F2B'; x.lineWidth = 4; x.beginPath(); x.moveTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r); x.lineTo(cx + Math.cos(a + 0.2) * r * 0.72, cy + Math.sin(a + 0.2) * r * 0.72); x.lineTo(cx + Math.cos(a - 0.05) * r * 0.48, cy + Math.sin(a - 0.05) * r * 0.48); x.stroke(); } };
  const ojeras = (cx, cy, s) => { L(4, cx - 44 * s, cy, cx, cy + 26, cx + 44 * s, cy - 4); L(3, cx - 34 * s, cy + 16, cx, cy + 38, cx + 34 * s, cy + 12); L(3, cx - 20 * s, cy + 30, cx, cy + 46, cx + 20 * s, cy + 27); };
  const rubor = (a = 0.45) => { x.fillStyle = `rgba(240,80,100,${a})`; [[95, 330], [417, 330]].forEach(([a1, b]) => { x.beginPath(); x.ellipse(a1, b, 44, 24, 0, 0, 7); x.fill(); }); };
  const gota = (cx, cy, s = 1) => P('#8FD8FF', 4, () => { x.moveTo(cx, cy - 26 * s); x.quadraticCurveTo(cx + 20 * s, cy + 8 * s, cx, cy + 14 * s); x.quadraticCurveTo(cx - 20 * s, cy + 8 * s, cx, cy - 26 * s); });
  if (e === 'calma') { [178, 334].forEach((cx) => { P(TI, 0, () => x.ellipse(cx + mx * 10, 250 + my * 10, 15, 26, 0, 0, 7)); }); L(9, 214, 352, 256, 376, 298, 352); L(8, 150, 196, 180, 184, 208, 196); L(8, 304, 196, 334, 184, 362, 196); }
  if (e === 'angel') { rubor(); [168, 344].forEach((cx) => { ojo(cx, 250, 50, 62, 40, mx * 6, my * 6); x.fillStyle = '#FFF'; x.beginPath(); x.arc(cx + 16, 274, 11, 0, 7); x.fill(); }); L(7, 122, 172, 164, 152, 204, 170); L(7, 308, 170, 348, 152, 390, 172);
    P('#7A1F2E', 7, () => { x.moveTo(206, 352); x.quadraticCurveTo(256, 366, 306, 352); x.quadraticCurveTo(296, 414, 256, 414); x.quadraticCurveTo(216, 414, 206, 352); }); }
  if (e === 'beso') { rubor(0.6); L(11, 124, 248, 168, 284, 212, 248); L(11, 300, 248, 344, 284, 388, 248); [124, 212, 300, 388].forEach((c, i) => L(6, c, 250, c + (i % 2 ? 14 : -14), 236)); L(9, 124, 180, 168, 158, 210, 178); L(9, 302, 178, 344, 158, 388, 180);
    P('#E03A55', 6, () => { x.moveTo(228, 360); x.quadraticCurveTo(244, 336, 256, 350); x.quadraticCurveTo(268, 336, 284, 360); x.quadraticCurveTo(256, 398, 228, 360); }); L(5, 232, 362, 256, 368, 280, 362); }
  if (e === 'horror') { [160, 352].forEach((cx, i) => { ojo(cx + tem(i) * 5, 224 + tem(i + 3) * 5, 74, 80, 11, mx * 20, my * 20); venas(cx, 224, 72, 8); ojeras(cx, 316, 1); L(8, cx - 62, 128 + i * 6, cx, 96, cx + 62, 124); });
    const h = 74 * k; P('#4A0F1C', 9, () => { x.moveTo(186, 392 - h * 0.25); x.quadraticCurveTo(256, 356 - h * 0.25, 326, 392 - h * 0.25); x.quadraticCurveTo(346, 392 + h, 256, 398 + h); x.quadraticCurveTo(166, 392 + h, 186, 392 - h * 0.25); });
    x.save(); x.clip(); x.fillStyle = '#E4566B'; x.beginPath(); x.ellipse(256, 410 + h, 58, 40, 0, 0, 7); x.fill(); x.fillStyle = '#FFF'; x.fillRect(180, 350 - h * 0.25, 152, 34); x.lineWidth = 3; for (let i = 0; i < 6; i++) { x.beginPath(); x.moveTo(198 + i * 24, 350 - h * 0.25); x.lineTo(198 + i * 24, 386 - h * 0.25); x.stroke(); } x.restore();
    L(6, 128, 372, 146, 420, 136, 468); L(6, 384, 372, 366, 420, 376, 468); gota(456, 190, 1.2); }
  if (e === 'shock') { [168, 344].forEach((cx, i) => { P('#FFF', 6, () => { x.moveTo(cx - 60, 246); x.quadraticCurveTo(cx, 176, cx + 60, 246); x.quadraticCurveTo(cx, 300, cx - 60, 246); }); x.fillStyle = '#5BA7D8'; x.beginPath(); x.arc(cx + mx * 14, 240 + my * 8, 26, 0, 7); x.fill(); x.lineWidth = 4; x.stroke(); x.fillStyle = TI; x.beginPath(); x.arc(cx + mx * 14, 240 + my * 8, 9, 0, 7); x.fill(); L(4, cx - 58, 214, cx, 156, cx + 58, 214); ojeras(cx, 288, 1.05); L(9, cx - 54, 158 - i * 20, cx, 118 - i * 20, cx + 54, 150 - i * 20); });
    L(5, 240, 250, 222, 318, 244, 332); L(5, 272, 250, 290, 318, 268, 332); L(4, 190, 96, 256, 84, 322, 96); L(4, 200, 74, 256, 64, 312, 74);
    P('#3A0A14', 8, () => x.ellipse(256, 404, 30 + 6 * k, 34 * k + 4, 0, 0, 7)); for (let i = 0; i < 7; i++) { const a = Math.PI + (i - 3) * 0.42 - 1.57 + 1.57; L(3, 256 + Math.sin(a) * -44, 404 + Math.cos(a) * 46, 256 + Math.sin(a) * -58, 404 + Math.cos(a) * 60); } L(5, 176, 342, 196, 392, 178, 446); L(5, 336, 342, 316, 392, 334, 446); }
  if (e === 'malvado') { [160, 352].forEach((cx, i) => { const s = i ? 1 : -1; P('#FFF', 7, () => { x.moveTo(cx - 62, 250 - s * -14); x.quadraticCurveTo(cx, 218, cx + 62, 250 - s * 14); x.quadraticCurveTo(cx, 312, cx - 62, 250 + s * 14); }); x.fillStyle = TI; x.beginPath(); x.arc(cx + mx * 24, 256, 15, 0, 7); x.fill(); L(17, cx - s * 74, 226, cx, 196, cx + s * 78, 152); ojeras(cx, 302, 1.1); });
    L(5, 238, 196, 244, 236); L(5, 274, 196, 268, 236); L(5, 256, 188, 256, 226);
    P('#FFF', 9, () => { x.moveTo(98, 330); x.quadraticCurveTo(256, 402, 414, 330); x.quadraticCurveTo(396, 474, 256, 476); x.quadraticCurveTo(116, 474, 98, 330); });
    x.save(); x.clip(); for (let i = 0; i < 11; i++) L(4, 116 + i * 28, 330, 128 + i * 25.6, 480); L(5, 98, 392, 256, 442, 414, 392); x.restore(); L(6, 84, 296, 66, 334, 96, 356); L(6, 428, 296, 446, 334, 416, 356); L(5, 66, 280, 44, 336, 80, 380); L(5, 446, 280, 468, 336, 432, 380); }
  if (e === 'sospecha') { P('#FFF', 7, () => x.ellipse(168, 252, 58, 56, 0, 0, 7)); x.fillStyle = TI; x.beginPath(); x.arc(168 + mx * 26, 254, 15, 0, 7); x.fill(); P('#FFF', 7, () => x.ellipse(344, 258, 58, 22, 0, 0, 7)); x.fillStyle = TI; x.beginPath(); x.arc(344 + mx * 26, 258, 14, 0, 7); x.fill();
    L(15, 104, 166, 162, 126, 226, 158); L(15, 286, 226, 344, 214, 408, 222); ojeras(168, 318, 1); ojeras(344, 292, 1); L(10, 196, 408, 268, 372, 330, 398); L(6, 336, 380, 350, 400, 338, 420); L(4, 200, 96, 256, 84, 312, 98); L(4, 210, 74, 256, 64, 302, 76); }
  if (e === 'furia') { [152, 360].forEach((cx, i) => { const s = i ? 1 : -1; ojo(cx + tem(i) * 9, 214 + tem(i + 4) * 9, 82, 78, 13, 0, 0); venas(cx, 214, 80, 12); L(24, cx - s * 92, 178, cx, 142, cx + s * 78, 84); });
    L(7, 236, 118, 246, 164); L(7, 276, 118, 266, 164); L(6, 256, 100, 256, 160); L(7, 226, 268, 206, 298, 232, 312); L(7, 286, 268, 306, 298, 280, 312);
    const h = 84 * k; P('#5A0D18', 11, () => { x.moveTo(104, 340); x.quadraticCurveTo(256, 296, 408, 340); x.quadraticCurveTo(420, 362 + h, 256, 380 + h); x.quadraticCurveTo(92, 362 + h, 104, 340); });
    x.save(); x.clip(); x.fillStyle = '#E8485C'; x.beginPath(); x.ellipse(256, 392 + h, 92, 48, 0, 0, 7); x.fill(); x.fillStyle = '#FFF'; for (let i = 0; i < 8; i++) P('#FFF', 4, () => { x.moveTo(104 + i * 39, 300); x.lineTo(143 + i * 39, 300); x.lineTo(123 + i * 39, i === 1 || i === 6 ? 384 : 358); }); x.restore();
    x.strokeStyle = '#B0142A'; x.lineWidth = 7; [[66, 96], [446, 100]].forEach(([a, b]) => { x.beginPath(); x.moveTo(a - 22, b - 8); x.lineTo(a - 6, b - 4); x.lineTo(a - 8, b - 24); x.moveTo(a + 22, b - 8); x.lineTo(a + 6, b - 4); x.lineTo(a + 6, b - 24); x.moveTo(a - 20, b + 10); x.lineTo(a - 5, b + 8); x.lineTo(a - 5, b + 26); x.moveTo(a + 20, b + 10); x.lineTo(a + 6, b + 8); x.lineTo(a + 6, b + 26); x.stroke(); }); }
  if (e === 'orgullo') { rubor(); L(12, 118, 262, 164, 208, 210, 262); L(12, 302, 262, 348, 208, 394, 262); L(8, 118, 172, 160, 146, 206, 160); L(8, 306, 160, 352, 146, 394, 172); P('#FFF', 8, () => { x.moveTo(170, 338); x.quadraticCurveTo(256, 366, 342, 338); x.quadraticCurveTo(326, 434, 256, 434); x.quadraticCurveTo(186, 434, 170, 338); }); L(4, 178, 384, 256, 404, 334, 384); [212, 256, 300].forEach((c) => L(4, c, 356, c, 428)); }
  if (e === 'silba') { [168, 344].forEach((cx) => { P('#FFF', 7, () => x.ellipse(cx, 246, 50, 54, 0, 0, 7)); x.fillStyle = TI; x.beginPath(); x.arc(cx + 22 + mx * 8, 224, 17, 0, 7); x.fill(); L(8, cx - 46, 164, cx, 134, cx + 46, 158); }); P('#3A0A14', 7, () => x.ellipse(292, 392, 19, 23, 0, 0, 7)); L(5, 262, 366, 250, 392, 262, 418); L(5, 322, 366, 334, 392, 322, 418); gota(92, 170, 1.3); gota(438, 220, 1); }
  if (e === 'aguanta') { x.fillStyle = 'rgba(232,40,50,0.42)'; x.fillRect(0, 0, 512, 512); [160, 352].forEach((cx, i) => { ojo(cx + tem(i) * 8, 236 + tem(i + 5) * 8, 70, 74, 12, i ? -30 : 30, 18); venas(cx, 236, 68, 9); L(9, cx - 54, 142 - i * 4, cx, 108, cx + 54, 136); });
    P('rgba(240,70,80,0.65)', 6, () => x.ellipse(112, 398, 66, 58, 0, 0, 7)); P('rgba(240,70,80,0.65)', 6, () => x.ellipse(400, 398, 66, 58, 0, 0, 7)); L(12, 214, 394, 226, 380, 240, 394, 254, 408, 268, 394, 282, 380, 298, 394); L(12, 212, 394, 256, 402 + tem(9) * 10, 300, 394); gota(62, 190, 1.2); gota(456, 170, 1.4); }
  if (e === 'estornudo') { L(16, 96, 190, 206, 246); L(16, 96, 302, 206, 246); L(16, 416, 190, 306, 246); L(16, 416, 302, 306, 246); P('#4A0F1C', 11, () => x.ellipse(256, 398, 116, 88, 0, 0, 7)); x.save(); x.clip(); x.fillStyle = '#E4566B'; x.beginPath(); x.ellipse(256, 474, 80, 44, 0, 0, 7); x.fill(); x.fillStyle = '#FFF'; x.fillRect(130, 300, 252, 36); x.restore(); }
}

// ---------- personajes ----------
export const PJ = {
  beto: { piel: '#F0BE92', camisa: '#17A08C', pat: '', pant: '#2C3350', zap: '#F3F3F3', suela: '#F25C2A', pelo: '#2A2F6B', tipo: 'picos' },
  nina: { piel: '#F6CDA8', camisa: '#EE4B7A', pat: 'rayas', pant: '#5B3FB0', zap: '#FFD23D', suela: '#FFFFFF', pelo: '#F08A1D', tipo: 'coletas', cab: 1.32 },
  mama: { piel: '#E9B084', camisa: '#8E5BD0', pat: 'puntos', pant: '#8E5BD0', patP: 'puntos', zap: '#FF6FA3', suela: '#FFFFFF', pelo: '#6B3420', tipo: 'rulos', falda: true },
};
const V = (a) => new THREE.Vector3(...a);
const UP = new THREE.Vector3(0, -1, 0);
function ik(S, T, l1, l2, polo) {
  const d0 = T.clone().sub(S); const d = clamp(d0.length(), 0.08, (l1 + l2) * 0.995); const dir = d0.normalize();
  const x = (l1 * l1 - l2 * l2 + d * d) / (2 * d); const h = Math.sqrt(Math.max(0, l1 * l1 - x * x));
  const pp = polo.clone().sub(dir.clone().multiplyScalar(polo.dot(dir))); if (pp.lengthSq() < 1e-5) pp.set(0, 0, 1); pp.normalize();
  const C = S.clone().addScaledVector(dir, x).addScaledVector(pp, h); return [C, S.clone().addScaledVector(dir, d)];
}
const Tramo = ({ a, b, children }) => { const q = new THREE.Quaternion().setFromUnitVectors(UP, b.clone().sub(a).normalize()); return <group position={a} quaternion={q}>{children}</group>; };
const Mano = ({ c, puño }) => <group><RB a={[0.17, 0.17, 0.1]} p={[0, -0.07, 0]} c={c} r={0.045} />
  {[-0.06, -0.02, 0.02, 0.06].map((x, i) => <RB key={i} a={[0.036, puño ? 0.07 : 0.12 - Math.abs(i - 1.5) * 0.012, 0.045]} p={[x, puño ? -0.15 : -0.19, puño ? 0.035 : 0.005]} rot={[puño ? -1.0 : -0.12, 0, x * 2]} c={c} r={0.017} />)}
  <RB a={[0.045, 0.1, 0.05]} p={[0.1, -0.08, 0.03]} rot={[0, 0, 0.7]} c={c} r={0.02} /></group>;

function Pelo({ tipo, c, t }) {
  const m = peloTx(c); const M = ({ a, p, rot, r = 0.05 }) => <RB a={a} p={p} rot={rot} r={r} map={m} rough={0.28} />;
  const cono = (p, rot, h = 0.34, r = 0.13, k) => <mesh key={k} position={p} rotation={rot} castShadow><coneGeometry args={[r, h, 7]} /><meshPhongMaterial map={m} shininess={38} specular="#4c4c4c" /></mesh>;
  if (tipo === 'picos') return <group><M a={[0.7, 0.24, 0.7]} p={[0, 0.27, -0.02]} r={0.11} /><M a={[0.68, 0.46, 0.2]} p={[0, 0.1, -0.27]} r={0.09} /><M a={[0.09, 0.26, 0.42]} p={[-0.335, 0.12, -0.08]} /><M a={[0.09, 0.26, 0.42]} p={[0.335, 0.12, -0.08]} />
    {Array.from({ length: 17 }).map((_, i) => { const a = i * 2.4, r = 0.06 + 0.07 * Math.sqrt(i) * 0.95; return cono([Math.cos(a) * r, 0.47 - r * 0.42, Math.sin(a) * r - 0.02], [Math.sin(a) * r * 2.6, 0, -Math.cos(a) * r * 2.6], 0.36, 0.125, i); })}
    {[-0.25, -0.1, 0.06, 0.22].map((x, i) => cono([x, 0.22, 0.32], [2.75, 0, (i - 1.5) * 0.24], 0.27, 0.095, 'f' + i))}</group>;
  if (tipo === 'coletas') return <group><M a={[0.71, 0.24, 0.71]} p={[0, 0.27, -0.01]} r={0.11} /><M a={[0.69, 0.4, 0.2]} p={[0, 0.12, -0.27]} r={0.09} />
    {[-0.24, -0.08, 0.08, 0.24].map((x, i) => <M key={i} a={[0.19, 0.17, 0.11]} p={[x, 0.225 + (i % 2) * 0.02, 0.32]} rot={[0.1, 0, (i - 1.5) * -0.16]} />)}
    {[-1, 1].map((s) => <group key={s} position={[s * 0.38, 0.26, -0.06]} rotation={[0, 0, s * (0.55 + Math.sin(t * 9 + s) * 0.06)]}><Esf r={0.085} p={[0, 0, 0]} c="#17B8E0" rough={0.3} /><M a={[0.21, 0.25, 0.21]} p={[s * 0.02, -0.17, 0]} r={0.09} /><M a={[0.16, 0.22, 0.16]} p={[s * 0.03, -0.35, 0]} r={0.075} />{cono([s * 0.035, -0.5, 0], [Math.PI, 0, 0], 0.16, 0.075)}</group>)}</group>;
  return <group><M a={[0.72, 0.28, 0.72]} p={[0, 0.25, -0.02]} r={0.12} /><M a={[0.72, 0.62, 0.2]} p={[0, 0.02, -0.28]} r={0.09} /><M a={[0.11, 0.6, 0.5]} p={[-0.35, 0.02, -0.06]} /><M a={[0.11, 0.6, 0.5]} p={[0.35, 0.02, -0.06]} />
    {[[-0.22, 0.42, 0.14], [0.0, 0.46, 0.16], [0.22, 0.42, 0.14], [-0.22, 0.44, -0.12], [0.0, 0.48, -0.1], [0.22, 0.44, -0.12], [-0.4, 0.2, 0.05], [0.4, 0.2, 0.05]].map((p, i) => <group key={i} position={p} rotation={[0, 0, Math.PI / 2]}><Cil a={[0.09, 0.09, 0.2, 16]} c={i % 2 ? '#FF8FBF' : '#6FE0D0'} rough={0.4} /><Cil a={[0.05, 0.05, 0.215, 12]} c={c} /></group>)}</group>;
}

// ciclo de carrera/caminata: devuelve pies, manos y rebote
export const corre = (t, v = 2.6, amp = 0.42) => { const f = t * v * 6.283, s = Math.sin(f), c = Math.cos(f); return {
  pI: [-0.17, 0.07 + Math.max(0, c) * amp * 0.75, s * amp], pD: [0.17, 0.07 + Math.max(0, -c) * amp * 0.75, -s * amp],
  mI: [-0.5, 1.12 - s * 0.12, -s * amp * 0.95 + 0.12], mD: [0.5, 1.12 + s * 0.12, s * amp * 0.95 + 0.12], cad: [0, 0.86 + Math.abs(s) * 0.07, 0], tr: [0.2, s * 0.14, 0] }; };

export function Pj({ id, p = [0, 0, 0], ry = 0, rx = 0, rz = 0, t, e = 'calma', mx = 0, my = 0, k = 1, mI, mD, pI, pD, cad = [0, 0.9, 0], tr = [0, 0, 0], cb = [0, 0, 0], esc = 1, enI, enD, puño, suelo = true, enCab, deform = [1, 1, 1], descalzo }) {
  const c = PJ[id]; const cab = c.cab || 1;
  const { cv, tex } = useMemo(() => { const cv = document.createElement('canvas'); cv.width = cv.height = 1024; const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; return { cv, tex }; }, []);
  const g = cv.getContext('2d'); g.setTransform(2, 0, 0, 2, 0, 0); cara(g, { e, t, mx, my, k }); tex.needsUpdate = true;
  const re = Math.sin(t * 3.1 + id.length) * 0.012;
  const hip = V(cad); const eu = new THREE.Euler(tr[0], tr[1], tr[2]); const pto = (a) => V(a).applyEuler(eu).add(hip);
  const camT = telaTx(c.camisa, c.pat), panT = telaTx(c.pant, c.patP || ''); const l = 0.36;
  const brazo = (s, m) => { const S = pto([s * 0.41, 0.63 + re, 0]); const T = V(m || [s * 0.52, 0.86 + Math.sin(t * 2.3) * 0.012, 0.12]); const [C, F] = ik(S, T, l, l, V([s * 0.7, -0.45, -0.6])); return [S, C, F]; };
  const pierna = (s, q) => { const S = pto([s * 0.17, 0.0, 0]); const T = V(q || [s * 0.18, 0.09, 0]); const [C, F] = ik(S, T, 0.43, 0.43, V([s * 0.15, 0, 1])); return [S, C, F]; };
  const br = [[-1, brazo(-1, mI), enI], [1, brazo(1, mD), enD]], pr = [[-1, pierna(-1, pI)], [1, pierna(1, pD)]];
  return <group position={p} rotation={[rx, ry, rz]} scale={esc}>
    {suelo && <mesh rotation={[-Math.PI / 2, 0, 0]} position={[cad[0], 0.012, cad[2]]}><planeGeometry args={[1.5, 1.2]} /><meshBasicMaterial map={sombraTx()} transparent depthWrite={false} polygonOffset polygonOffsetFactor={-2} /></mesh>}
    {pr.map(([s, [S, C, F]]) => <group key={s}><Tramo a={S} b={C}><RB a={[0.27, 0.5, 0.29]} p={[0, -0.21, 0]} map={panT} r={0.09} /></Tramo><Tramo a={C} b={F}><RB a={[0.24, 0.42, 0.26]} p={[0, -0.18, 0]} map={c.falda ? undefined : panT} c={c.piel} r={0.08} /></Tramo>
      <group position={[F.x, F.y, F.z]}><RB a={[0.26, 0.17, 0.42]} p={[0, 0.0, 0.07]} c={descalzo === s ? c.piel : c.zap} r={0.07} rough={0.4} />{descalzo !== s && <RB a={[0.275, 0.055, 0.44]} p={[0, -0.075, 0.07]} c={c.suela} r={0.02} />}</group></group>)}
    <group position={hip} rotation={tr}>
      {c.falda && <Cil a={[0.36, 0.5, 0.62, 24]} p={[0, -0.18, 0]} map={camT} />}
      <RB a={[0.68, 0.36, 0.38]} p={[0, 0.13, 0]} map={camT} r={0.12} /><RB a={[0.78, 0.5, 0.42]} p={[0, 0.46 + re, 0]} map={camT} r={0.14} />
      {id === 'beto' && <><RB a={[0.5, 0.17, 0.4]} p={[0, 0.71, -0.03]} c={tono(c.camisa, -0.08)} r={0.08} /><RB a={[0.03, 0.62, 0.02]} p={[0, 0.36, 0.212]} c="#EDEDED" metal={0.5} /><RB a={[0.42, 0.18, 0.05]} p={[0, 0.14, 0.19]} c={tono(c.camisa, -0.05)} /></>}
      {id === 'nina' && <><RB a={[0.44, 0.4, 0.06]} p={[0, 0.3, 0.2]} map={panT} />{[-0.2, 0.2].map((x) => <group key={x}><RB a={[0.09, 0.34, 0.05]} p={[x, 0.58, 0.2]} map={panT} /><Esf r={0.035} p={[x * 0.9, 0.46, 0.235]} c="#FFD23D" rough={0.3} /></group>)}</>}
      {id === 'mama' && <><RB a={[0.7, 0.1, 0.42]} p={[0, 0.2, 0]} c="#FF8FBF" r={0.04} /><RB a={[0.14, 0.12, 0.08]} p={[0.06, 0.2, 0.22]} c="#FF6FA3" /></>}
      <Cil a={[0.12, 0.13, 0.16, 16]} p={[0, 0.76, 0]} c={c.piel} />
      <group position={[0, 0.8, 0]} rotation={cb} scale={[cab * deform[0], cab * deform[1], cab * deform[2]]}><group position={[0, 0.31, 0]}>
        <RB a={[0.62, 0.62, 0.6]} p={[0, 0, 0]} c={c.piel} r={0.15} sm={6} rough={0.55} />
        <mesh position={[0, -0.01, 0.303]}><planeGeometry args={[0.55, 0.55]} /><meshLambertMaterial map={tex} transparent polygonOffset polygonOffsetFactor={-3} /></mesh>
        <Pelo tipo={c.tipo} c={c.pelo} t={t} />{enCab}
      </group></group>
    </group>
    {br.map(([s, [S, C, F], it]) => <group key={s}><Tramo a={S} b={C}><RB a={[0.23, 0.45, 0.25]} p={[0, -0.17, 0]} map={camT} r={0.09} /></Tramo><Tramo a={C} b={F}><RB a={[0.2, 0.36, 0.22]} p={[0, -0.15, 0]} map={camT} r={0.075} /><group position={[0, -0.34, 0]}><Mano c={c.piel} puño={puño || !!it} /></group></Tramo>
      {it && <group position={[F.x, F.y, F.z]}>{it}</group>}</group>)}
  </group>;
}

// ---------- utilería ----------
export const Maceta = ({ moño = true, c = '#F2F2F2' }) => <group><Cil a={[0.24, 0.17, 0.34, 22]} p={[0, 0.17, 0]} c={c} rough={0.25} /><Cil a={[0.27, 0.27, 0.07, 22]} p={[0, 0.33, 0]} c={c} rough={0.25} /><Cil a={[0.23, 0.23, 0.02, 20]} p={[0, 0.36, 0]} c="#4A2C1A" />
  {moño && <group position={[0, 0.2, 0.23]}>{[-1, 1].map((s) => <RB key={s} a={[0.13, 0.11, 0.05]} p={[s * 0.08, 0, 0]} rot={[0, 0, s * 0.3]} c="#E8263F" r={0.02} rough={0.3} />)}<Esf r={0.04} p={[0, 0, 0.02]} c="#B8142B" /></group>}</group>;
const Hoja = ({ p, rot, s = 1, c = '#2FA84A' }) => <mesh position={p} rotation={rot} scale={[0.5 * s, 1.15 * s, 0.1 * s]} castShadow><sphereGeometry args={[0.2, 14, 10]} /><meshLambertMaterial color={c} /></mesh>;
export const Planta = ({ p, s = 1, estado = 'viva', t = 0, ry = 0 }) => <group position={p} scale={s} rotation={[0, ry, estado === 'viva' ? Math.sin(t * 4) * 0.03 : 0]}><Maceta c={estado === 'viva' ? '#FFFFFF' : '#EFE7DA'} />
  {estado === 'viva' && <><Cil a={[0.025, 0.035, 0.4, 8]} p={[0, 0.54, 0]} c="#3C7A2C" />{Array.from({ length: 11 }).map((_, i) => { const a = i * 2.4, y = 0.48 + (i % 4) * 0.12; return <Hoja key={i} p={[Math.cos(a) * 0.2, y, Math.sin(a) * 0.2]} rot={[Math.sin(a) * 0.85, 0, -Math.cos(a) * 0.85]} c={i % 2 ? '#2FA84A' : '#45C45E'} />; })}
    {[0, 1, 2].map((i) => <group key={i} position={[[-0.18, 0.2, 0.0][i], [0.86, 0.92, 1.06][i], [0.1, 0.05, 0.08][i]]}>{[0, 1, 2, 3, 4].map((q) => <Esf key={q} r={0.062} p={[Math.cos(q * 1.257) * 0.075, Math.sin(q * 1.257) * 0.075, 0]} c="#FF5FA0" rough={0.35} />)}<Esf r={0.05} p={[0, 0, 0.03]} c="#FFD23D" /></group>)}</>}
  {estado !== 'viva' && <><Cil a={[0.02, 0.03, 0.42, 8]} p={[0.02, 0.55, 0]} rot={[0, 0, 0.16]} c="#6B5A2C" />{[0.24, 0.31].map((y) => <RB key={y} a={[0.5, 0.05, 0.5]} p={[0, y - 0.12, 0]} rot={[0, y * 3, 0.2]} c="#C9CDD6" r={0.01} rough={0.3} />)}</>}
  {estado === 'brocoli' && <group position={[-0.03, 0.74, 0]} rotation={[0, 0, 0.16]}><Brocoli /><RB a={[0.13, 0.12, 0.13]} p={[0, -0.04, 0]} c="#C9CDD6" r={0.02} rough={0.3} /></group>}</group>;
export const Brocoli = ({ s = 1 }) => <group scale={s}><Cil a={[0.06, 0.05, 0.22, 10]} p={[0, 0.02, 0]} c="#9CCB6B" />{[[0, 0.22, 0, 0.13], [-0.12, 0.16, 0.02, 0.1], [0.12, 0.16, 0.02, 0.1], [0, 0.16, 0.12, 0.1], [0, 0.17, -0.1, 0.1], [-0.08, 0.27, 0.05, 0.08], [0.08, 0.27, 0.03, 0.08]].map(([x, y, z, r], i) => <mesh key={i} position={[x, y, z]} castShadow><icosahedronGeometry args={[r, 1]} /><meshLambertMaterial color={i % 2 ? '#2E8A35' : '#3CA043'} flatShading /></mesh>)}</group>;
export const Balon = ({ p, t = 0, s = 1 }) => <group position={p} rotation={[t * 7, t * 5, 0]} scale={s}><Esf r={0.18} p={[0, 0, 0]} c="#FFFFFF" rough={0.35} />{[[0, 1, 0], [0, -1, 0], [1, 0, 0], [-1, 0, 0], [0, 0, 1], [0, 0, -1]].map((q, i) => <mesh key={i} position={q.map((v) => v * 0.15)}><icosahedronGeometry args={[0.055, 0]} /><meshLambertMaterial color="#1A1A22" /></mesh>)}</group>;
export const Chancla = ({ p = [0, 0, 0], rot = [0, 0, 0], s = 1 }) => <group position={p} rotation={rot} scale={s}><RB a={[0.27, 0.07, 0.62]} p={[0, 0, 0]} c="#FFFFFF" r={0.03} /><RB a={[0.265, 0.035, 0.6]} p={[0, 0.045, 0]} c="#FF6FA3" r={0.016} />{[-1, 1].map((k) => <RB key={k} a={[0.05, 0.035, 0.27]} p={[k * 0.065, 0.11, 0.1]} rot={[0.32, k * 0.42, 0]} c="#E83E7C" r={0.015} />)}<Esf r={0.035} p={[0, 0.09, 0.22]} c="#E83E7C" /></group>;
export const Regadera = () => <group><Cil a={[0.13, 0.15, 0.24, 18]} p={[0, -0.12, 0.05]} c="#2F8DE8" rough={0.25} /><Cil a={[0.025, 0.035, 0.36, 8]} p={[0, -0.06, 0.28]} rot={[1.0, 0, 0]} c="#2F8DE8" /><Cil a={[0.075, 0.03, 0.06, 14]} p={[0, 0.04, 0.44]} rot={[1.0, 0, 0]} c="#1F6FC0" /></group>;
export const Cinta = () => <mesh rotation={[0.3, 0.6, 0]} castShadow><torusGeometry args={[0.1, 0.045, 10, 22]} /><meshLambertMaterial color="#C9CDD6" /></mesh>;
export const Particulas = ({ t, t0, p, n = 20, v = 3, g = 6, cols, s = 0.06, dur = 1.4, hoja }) => { const u = t - t0; if (u < 0 || u > dur) return null; return <group position={p}>{Array.from({ length: n }).map((_, i) => { const a = i * 2.399, b = 0.3 + rnd(i) * 1.1, w = v * (0.5 + rnd(i * 3) * 0.7); return <mesh key={i} position={[Math.cos(a) * w * u, Math.sin(b) * w * u - g * u * u / 2, Math.sin(a) * w * u * 0.8]} rotation={[u * 8 + i, u * 6, i]} castShadow scale={hoja ? [1, 1.9, 0.25] : 1}>{hoja ? <sphereGeometry args={[s, 8, 6]} /> : <boxGeometry args={[s * (0.6 + rnd(i * 5)), s * (0.6 + rnd(i * 6)), s]} />}<meshLambertMaterial color={cols[i % cols.length]} /></mesh>; })}</group>; };
export const Gotas = ({ t, p, n = 22, alto = 1 }) => <group position={p}>{Array.from({ length: n }).map((_, i) => { const u = (t * 2.2 + rnd(i)) % 1; return <mesh key={i} position={[(rnd(i * 3) - 0.5) * 0.24 * (0.6 + u), -u * u * alto, (rnd(i * 5) - 0.5) * 0.24]} scale={[1, 2.4, 1]}><sphereGeometry args={[0.018, 8, 6]} /><meshLambertMaterial color="#8FD8FF" emissive="#2A7FBF" emissiveIntensity={0.3} /></mesh>; })}</group>;

// ---------- escenarios ----------
const Cuadro = ({ p, k, w = 0.8, h = 0.62 }) => <group position={p}><RB a={[w + 0.1, h + 0.1, 0.06]} p={[0, 0, 0]} c="#F4F0E6" r={0.02} /><mesh position={[0, 0, 0.034]}><planeGeometry args={[w, h]} /><meshLambertMaterial map={lienzo('cu' + k, 256, 200, (x) => { x.fillStyle = ['#FFC94A', '#8FD3FF', '#FF9EB8'][k]; x.fillRect(0, 0, 256, 200); x.fillStyle = ['#E8543A', '#3C9A4A', '#7A4FD0'][k]; x.beginPath(); x.arc(128, 220, 96, 0, 7); x.fill(); x.fillStyle = '#FFF'; x.beginPath(); x.arc(196, 46, 22, 0, 7); x.fill(); })} /></mesh></group>;
export function Sala({ puerta = 0, noche }) {
  return <group>
    <hemisphereLight args={['#FFFFFF', '#F0B79A', 1.75]} /><directionalLight position={[3.5, 6, 5.5]} intensity={1.9} color="#FFF3E0" castShadow shadow-mapSize={[1024, 1024]} shadow-camera-left={-5} shadow-camera-right={5} shadow-camera-top={5} shadow-camera-bottom={-3} shadow-bias={-0.0007} shadow-radius={2} /><directionalLight position={[-2.5, 2.2, 6]} intensity={0.8} color="#F3F6FF" />
    <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[16, 16]} /><meshLambertMaterial map={alfombraTx('#F0582E')} /></mesh>
    {[[-2.725, 2, 8.55, 4.4], [4.9, 2, 4.2, 4.4], [2.175, 3.35, 1.26, 1.7]].map(([x, y, w, h], i) => <mesh key={i} position={[x, y, -3]} receiveShadow><planeGeometry args={[w, h]} /><meshLambertMaterial map={paredTx('#12A5A0', '#F4FBFA', +(w * 0.157).toFixed(3))} /></mesh>)}
    <mesh position={[2.2, 2.2, -9]}><planeGeometry args={[14, 9]} /><meshBasicMaterial map={cieloTx()} /></mesh><mesh rotation={[-Math.PI / 2, 0, 0]} position={[2.2, 0.012, -6]} receiveShadow><planeGeometry args={[14, 6]} /><meshLambertMaterial map={pastoTx()} /></mesh>
    <mesh position={[-4, 2, 0]} rotation={[0, Math.PI / 2, 0]} receiveShadow><planeGeometry args={[14, 4.4]} /><meshLambertMaterial map={paredTx('#12A5A0', '#F4FBFA')} /></mesh>
    <mesh position={[4, 2, 0]} rotation={[0, -Math.PI / 2, 0]} receiveShadow><planeGeometry args={[14, 4.4]} /><meshLambertMaterial map={paredTx('#12A5A0', '#F4FBFA')} /></mesh>
    <mesh position={[0, 4.1, 0]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[16, 16]} /><meshLambertMaterial map={maderaTx('#E9E2D6')} emissive="#5A5148" /></mesh>
    <RB a={[8.5, 0.26, 0.08]} p={[-2.75, 0.13, -2.96]} c="#FFFFFF" r={0.02} /><RB a={[4.2, 0.26, 0.08]} p={[4.93, 0.13, -2.96]} c="#FFFFFF" r={0.02} /><RB a={[0.08, 0.26, 12]} p={[-3.96, 0.13, 0]} c="#FFFFFF" r={0.02} /><RB a={[0.08, 0.26, 12]} p={[3.96, 0.13, 0]} c="#FFFFFF" r={0.02} />
    {/* sofá */}
    <group position={[-1.9, 0, -2.25]}><RB a={[2.7, 0.45, 1.05]} p={[0, 0.28, 0]} c="#F7C325" r={0.12} /><RB a={[2.7, 0.85, 0.34]} p={[0, 0.82, -0.4]} c="#F2B90F" r={0.15} />{[-1.36, 1.36].map((x) => <RB key={x} a={[0.34, 0.72, 1.08]} p={[x, 0.45, 0]} c="#EDB106" r={0.15} />)}{[-0.62, 0.62].map((x) => <RB key={x} a={[1.18, 0.22, 0.84]} p={[x, 0.55, 0.08]} c="#FFD03A" r={0.09} />)}<RB a={[0.5, 0.5, 0.18]} p={[-0.95, 0.88, -0.1]} rot={[-0.25, 0.2, 0.2]} c="#7B49C9" r={0.08} /></group>
    {/* ventana */}
    <group position={[-1.9, 2.45, -2.96]}><RB a={[1.7, 1.35, 0.1]} p={[0, 0, 0]} c="#FFFFFF" r={0.03} /><mesh position={[0, 0, 0.06]}><planeGeometry args={[1.5, 1.15]} /><meshBasicMaterial map={cieloTx()} /></mesh><RB a={[0.06, 1.15, 0.05]} p={[0, 0, 0.08]} c="#FFF" r={0.01} />{[-1, 1].map((s) => <RB key={s} a={[0.42, 1.75, 0.14]} p={[s * 0.98, -0.06, 0.12]} c="#8A55D6" r={0.06} />)}</group>
    {/* puerta */}
    <group position={[2.15, 0, -2.96]}>{[-0.66, 0.68].map((x) => <RB key={x} a={[0.12, 2.6, 0.14]} p={[x, 1.3, 0]} c="#FFFFFF" r={0.03} />)}<RB a={[1.46, 0.14, 0.14]} p={[0.01, 2.56, 0]} c="#FFFFFF" r={0.03} /><group position={[-0.58, 0, 0.08]} rotation={[0, -puerta * 1.7, 0]}><RB a={[1.16, 2.44, 0.09]} p={[0.58, 1.22, 0]} map={maderaTx('#A8552B')} r={0.02} />{[[0.58, 1.75, 0.8], [0.58, 0.68, 0.85]].map(([x, y, h], i) => <RB key={i} a={[0.82, h, 0.03]} p={[x, y, 0.05]} c="#8F4422" r={0.02} />)}<Esf r={0.06} p={[1.02, 1.15, 0.1]} c="#FFD23D" rough={0.2} /></group></group>
    <Cuadro p={[0.35, 2.65, -2.95]} k={0} /><Cuadro p={[3.35, 2.4, -2.95]} k={2} w={0.55} h={0.7} />
    {/* lámpara y juguetes */}
    <group position={[-3.55, 0, -1.2]}><Cil a={[0.2, 0.24, 0.06, 20]} p={[0, 0.03, 0]} c="#33333C" /><Cil a={[0.025, 0.025, 1.7, 8]} p={[0, 0.88, 0]} c="#33333C" /><Cil a={[0.2, 0.34, 0.4, 20]} p={[0, 1.85, 0]} c="#FFF0C2" em="#8A6A2A" /></group>
    {[[1.2, -2.55, '#E8263F'], [1.42, -2.35, '#2F8DE8'], [-3.2, 0.4, '#5CC24A']].map(([x, z, c], i) => <RB key={i} a={[0.2, 0.2, 0.2]} p={[x, 0.1, z]} rot={[0, i, 0]} c={c} r={0.03} />)}
  </group>;
}
export const Pedestal = ({ p }) => <group position={p}><RB a={[0.62, 0.07, 0.62]} p={[0, 0.72, 0]} c="#FFFFFF" r={0.03} />{[[-0.24, -0.24], [0.24, -0.24], [-0.24, 0.24], [0.24, 0.24]].map(([x, z], i) => <Cil key={i} a={[0.03, 0.025, 0.7, 10]} p={[x, 0.35, z]} c="#D9A15A" />)}<Cil a={[0.27, 0.27, 0.015, 24]} p={[0, 0.76, 0]} c="#FFC0D6" /></group>;
export const Nube = ({ p, s = 1 }) => <group position={p} scale={s}>{[[0, 0, 0.7], [0.75, -0.1, 0.5], [-0.75, -0.08, 0.52], [0.3, 0.35, 0.5], [-0.35, 0.28, 0.45]].map(([x, y, r], i) => <Esf key={i} r={r} p={[x, y, 0]} c="#FFFFFF" basic />)}</group>;
export const Casa = ({ aplasta = 0 }) => <group scale={[1 + aplasta * 0.35, 1 - aplasta * 0.8, 1 + aplasta * 0.35]}><RB a={[5, 2.7, 3.6]} p={[0, 1.35, 0]} c="#F6D9A8" r={0.05} />
  <mesh position={[0, 3.45, 0]} rotation={[0, Math.PI / 4, 0]} scale={[1.05, 1, 0.8]} castShadow><coneGeometry args={[4.1, 1.7, 4]} /><meshLambertMaterial color="#C4392F" flatShading /></mesh><RB a={[0.5, 1.2, 0.5]} p={[1.4, 3.9, -0.3]} c="#A8452F" />
  <RB a={[1.0, 1.9, 0.1]} p={[0.9, 0.95, 1.82]} map={maderaTx('#A8552B')} />{[-1.35].map((x) => <group key={x} position={[x, 1.5, 1.82]}><RB a={[1.5, 1.1, 0.08]} p={[0, 0, 0]} c="#FFFFFF" /><mesh position={[0, 0, 0.05]}><planeGeometry args={[1.3, 0.9]} /><meshBasicMaterial map={cieloTx()} /></mesh><RB a={[0.06, 0.9, 0.05]} p={[0, 0, 0.06]} c="#FFF" r={0.01} /></group>)}<RB a={[1.7, 0.14, 0.8]} p={[0.9, 0.07, 2.2]} c="#C9C2B4" /></group>;
export function Barrio({ children, aplasta = 0 }) {
  return <group><mesh position={[0, 22, -24]}><planeGeometry args={[130, 74]} /><meshBasicMaterial map={cieloTx()} /></mesh><hemisphereLight args={['#EEF7FF', '#9ABF7A', 1.6]} /><directionalLight position={[7, 11, 9]} intensity={2.3} color="#FFF2DC" castShadow shadow-mapSize={[1024, 1024]} shadow-camera-left={-9} shadow-camera-right={9} shadow-camera-top={9} shadow-camera-bottom={-5} shadow-bias={-0.001} />
    <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[90, 60]} /><meshLambertMaterial map={pastoTx()} /></mesh><mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.02, 5.6]} receiveShadow><planeGeometry args={[90, 3.6]} /><meshLambertMaterial map={asfaltoTx()} /></mesh>{[-9, -6, -3, 0, 3, 6, 9].map((x) => <mesh key={x} rotation={[-Math.PI / 2, 0, 0]} position={[x, 0.03, 5.6]}><planeGeometry args={[1.3, 0.16]} /><meshBasicMaterial color="#F6E05A" /></mesh>)}
    <Casa aplasta={aplasta} /><group position={[-9, 0, -4]} scale={0.9}><Casa /></group><group position={[9.4, 0, -4.5]} scale={0.95}><Casa /></group>
    {[[-4.4, 0.4], [4.3, -0.6], [-5.6, -3]].map(([x, z], i) => <group key={i} position={[x, 0, z]}><Cil a={[0.16, 0.2, 1.5, 10]} p={[0, 0.75, 0]} c="#8A5A34" />{[[0, 2.1, 0.85], [0.5, 1.75, 0.6], [-0.5, 1.8, 0.62]].map(([a, b, r], q) => <Esf key={q} r={r} p={[a, b, 0]} c={['#3FA33C', '#55B84A', '#348F33'][q]} rough={0.95} />)}</group>)}
    <Nube p={[-6, 11, -20]} s={2} /><Nube p={[5, 13.5, -21]} s={2.4} />{children}</group>;
}
export const Auto = ({ p, t, ry = 0 }) => <group position={[p[0], p[1] + Math.sin(t * 40) * 0.015, p[2]]} rotation={[0, ry, 0]}><RB a={[2.6, 0.62, 1.25]} p={[0, 0.62, 0]} c="#FF5FA0" r={0.17} rough={0.25} /><RB a={[1.45, 0.6, 1.1]} p={[-0.1, 1.12, 0]} c="#FF5FA0" r={0.2} rough={0.25} /><RB a={[1.25, 0.4, 1.13]} p={[-0.1, 1.14, 0]} c="#9FD8F5" r={0.1} rough={0.1} />
  {[[-0.85, 0.6], [0.85, 0.6], [-0.85, -0.6], [0.85, -0.6]].map(([x, z], i) => <group key={i} position={[x, 0.32, z]} rotation={[Math.PI / 2, t * -14, 0]}><Cil a={[0.32, 0.32, 0.2, 20]} c="#22222A" /><Cil a={[0.15, 0.15, 0.22, 6]} c="#D8DCE4" /></group>)}<Esf r={0.13} p={[1.27, 0.68, 0.4]} c="#FFF6C8" em="#FFE9A0" /><Esf r={0.13} p={[1.27, 0.68, -0.4]} c="#FFF6C8" em="#FFE9A0" /></group>;
const BOLA = new THREE.IcosahedronGeometry(1, 3);
// Hongo: anillo de polvo en el suelo, tallo y sombrero, hechos con 230 bocanadas pequeñas que pasan de fuego a humo
export const Explosion = ({ u, p, s = 1 }) => { if (u < 0) return null; const k = EOUT(clamp(u * 1.6)); return <group position={p} scale={s}>{Array.from({ length: 230 }).map((_, i) => { const a = i * 2.399, q = rnd(i * 3), w = rnd(i * 7), giro = u * (1.5 + w); let x, y, r, calor;
  if (i < 70) { const R = (0.7 + q * 1.9) * k; x = Math.cos(a) * R; y = 0.12 + w * 0.42 * k; r = 0.2 + w * 0.22; calor = 0.75 - q * 0.75; }
  else if (i < 115) { const h = (i - 70) / 45; const R = 0.34 + 0.2 * Math.abs(h - 0.5) + q * 0.12; x = Math.cos(a) * R; y = h * 2.1 * k; r = 0.2 + w * 0.13; calor = 1.0 - w * 0.4; }
  else { const f = w * 6.283 + giro, R = (0.72 + 0.5 * Math.cos(f)) * k; x = Math.cos(a) * R; y = 2.25 * k + Math.sin(f) * 0.5 * k + 0.12; r = 0.24 + q * 0.2; calor = 0.95 - 0.55 * (Math.sin(f) * 0.5 + 0.5); }
  const z = i < 70 ? Math.sin(a) * (0.7 + q * 1.9) * k : Math.sin(a) * Math.abs(x / (Math.cos(a) || 1e-3)); const c0 = clamp(calor + 0.35 - u * 0.75); const c = c0 > 0.62 ? new THREE.Color('#FF8A14').lerp(new THREE.Color('#FFE46A'), (c0 - 0.62) / 0.38) : c0 > 0.3 ? new THREE.Color('#C2320E').lerp(new THREE.Color('#FF8A14'), (c0 - 0.3) / 0.32) : new THREE.Color('#4A413D').lerp(new THREE.Color('#C2320E'), c0 / 0.3);
  return <mesh key={i} geometry={BOLA} position={[x, y, z]} scale={r * (0.55 + 0.6 * k)}><meshLambertMaterial color={c} emissive={c} emissiveIntensity={0.15 + c0 * 0.55} /></mesh>; })}</group>; };

// ---------- cámara y marco ----------
function Camara({ p, tg, fov, roll = 0 }) {
  const { camera, invalidate } = useThree(); useLayoutEffect(() => { invalidate(); }); camera.position.set(...p); if (camera.fov !== fov) { camera.fov = fov; camera.updateProjectionMatrix(); }
  camera.up.set(Math.sin(roll), Math.cos(roll), 0); camera.lookAt(...tg); return null;
}
// SH: [{ t, f(lt, t, d) => { cam: { p, tg, fov, roll, sac }, el: <JSX 3D/>, ov: <SVG opcional/> } }]
export function Pelicula({ SH, dur, titulo, marca }) {
  const t = useCurrentFrame() / FPS; let i = 0; while (i + 1 < SH.length && t >= SH[i + 1].t - 1e-6) i++;
  const lt = t - SH[i].t, d = (i + 1 < SH.length ? SH[i + 1].t : dur) - SH[i].t; const { cam, el, ov } = SH[i].f(lt, t, d);
  const s = cam.sac || 0; const h = [Math.sin(t * 2.1) * 0.012 + Math.sin(t * 91) * s, Math.cos(t * 1.7) * 0.01 + Math.cos(t * 77) * s, 0]; const mas = (a) => [a[0] + h[0], a[1] + h[1], a[2]];
  return <div style={{ width: W, height: H, background: '#000', position: 'relative', overflow: 'hidden' }}>
    <div style={{ position: 'absolute', left: 0, top: VENTANA.y, width: W, height: VENTANA.h, overflow: 'hidden' }}>
      <ThreeCanvas frameloop="demand" width={W} height={VENTANA.h} dpr={1} flat shadows="percentage" gl={{ antialias: true, preserveDrawingBuffer: true }} camera={{ fov: 50, position: [0, 2, 5], near: 0.04, far: 90 }}>
        <Camara p={mas(cam.p)} tg={mas(cam.tg)} fov={cam.fov || 58} roll={cam.roll} /><color attach="background" args={['#12A5A0']} /><group key={i}>{el}</group></ThreeCanvas>
      {ov && <svg width={W} height={VENTANA.h} viewBox={`0 0 ${W} ${VENTANA.h}`} style={{ position: 'absolute', inset: 0 }}>{ov}</svg>}
      {marca && <div style={{ position: 'absolute', left: 0, right: 0, bottom: 390, textAlign: 'center', color: 'rgba(255,255,255,0.42)', font: '700 40px "Liberation Sans"', textShadow: '0 2px 4px rgba(0,0,0,.35)' }}>{marca}</div>}
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 92, textAlign: 'center', color: '#FFF', font: '800 62px/76px "Montserrat POV","Noto Color Emoji"' }}>{titulo.map((l, k) => <div key={k}>{l}</div>)}</div>
  </div>;
}
export function useFuente(staticFile) { const [h] = useState(() => delayRender('fuente')); const [ok, set] = useState(false);
  useEffect(() => { new FontFace('Montserrat POV', `url(${staticFile('fonts/montserrat800.woff2')})`, { weight: '800' }).load().then((f) => { document.fonts.add(f); set(true); }); }, []); useEffect(() => { if (ok) continueRender(h); }, [ok]); return ok; }
