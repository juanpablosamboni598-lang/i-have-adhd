// Short a10: motor 3D de bloques v2 (bordes suavizados, más resolución, sombra de contacto, contraluz, respiración, caras a 1024).
// Personajes de bloques con cara dibujada en un lienzo (ojos, cejas, boca, rubor) y la BATERÍA en la frente. Cortes secos, zoom de golpe
// en las revelaciones, temblor en caídas, subtítulos blancos con palabra clave amarilla. Animación de personajes a 12 fps aparentes.
import React, { useMemo, useState, useEffect } from 'react';
import { registerRoot, Composition, useCurrentFrame, Easing, spring, staticFile, delayRender, continueRender } from 'remotion';
import { ThreeCanvas } from '@remotion/three';
import { useThree } from '@react-three/fiber';
import { RoundedBox } from '@react-three/drei';
import * as THREE from 'three';
import D from './dataA10.json';

const FPS = 30, W = 1080, H = 1920;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const EIO = Easing.bezier(0.65, 0, 0.35, 1), EOUT = Easing.bezier(0.16, 1, 0.3, 1), EIN = Easing.bezier(0.7, 0, 0.84, 0);
const tw = (t, t0, t1, a, b, e = EIO) => a + (b - a) * e(clamp((t - t0) / Math.max(1e-6, t1 - t0)));
const mix = (a, b, k) => a + (b - a) * k;
const rnd = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const sp = (t, t0, config = { damping: 10, stiffness: 180, mass: 1 }) => (t < t0 ? 0 : spring({ frame: (t - t0) * FPS, fps: FPS, config }));
const q12 = (t) => Math.floor(t * 12) / 12;
const L = D.lineas;
const A = (i, fr = 0) => L[i].ini + fr * (L[i].fin - L[i].ini);
const norm = (w) => w.toLowerCase().replace(/[^a-záéíóúñü0-9]/g, '');
const WS = (i, s, fb = 0.5) => { const p = L[i].palabras.find((w) => norm(w.w).startsWith(s)); return p ? p.ini : A(i, fb); };
const WE = (i, s, fb = 0.5) => { const p = L[i].palabras.find((w) => norm(w.w).startsWith(s)); return p ? p.fin : A(i, fb); };
const enLinea = (i) => (t) => L[i].palabras.some((p) => t >= p.ini && t < p.fin);
const KK = '#1E1A24';
const DPR = 1.5;
const AM = '#FFD23D';

let fuentesP = null;
const cargaFuentes = () => fuentesP || (fuentesP = Promise.all([['Lilita', 'fonts/lilita400.woff2', '400'], ['Fredoka', 'fonts/fredoka700.woff2', '700']].map(([n, f, w]) =>
  new FontFace(n, `url(${staticFile(f)})`, { weight: w }).load().then((ff) => document.fonts.add(ff)))));

// ---------- texturas hechas a mano en lienzo (cacheadas) ----------
const TX = {};
const lienzo = (key, w, h, draw, rep) => {
  if (TX[key]) return TX[key];
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); }
  return (TX[key] = t);
};
const rr = (x, a, b, w, h, r) => { x.beginPath(); x.moveTo(a + r, b); x.arcTo(a + w, b, a + w, b + h, r); x.arcTo(a + w, b + h, a, b + h, r); x.arcTo(a, b + h, a, b, r); x.arcTo(a, b, a + w, b, r); x.closePath(); };
const tono = (hex, k) => { const c = new THREE.Color(hex); const hsl = {}; c.getHSL(hsl); c.setHSL(hsl.h, hsl.s, clamp(hsl.l + k)); return '#' + c.getHexString(); };
const yeso = (col) => lienzo('yeso' + col, 256, 256, (x, w, h) => { x.fillStyle = col; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 900; i++) { x.fillStyle = rnd(i) > 0.5 ? tono(col, 0.04) : tono(col, -0.04); x.globalAlpha = 0.5; x.fillRect(rnd(i * 3) * w, rnd(i * 7) * h, 2 + rnd(i) * 5, 2 + rnd(i * 5) * 5); } x.globalAlpha = 1; }, [2, 2]);
const adoquin = () => lienzo('adoquin', 1024, 1024, (x, w, h) => { x.fillStyle = '#9E8B72'; x.fillRect(0, 0, w, h);
  const cols = ['#D9C8AE', '#CDBA9C', '#E3D4BD', '#C6B293', '#D3C2A6'];
  for (let r = 0; r < 16; r++) { let a = (r % 2) * -32; while (a < w) { const ww = 56 + rnd(r * 31 + a) * 40; x.fillStyle = cols[Math.floor(rnd(r * 7 + a * 3) * cols.length)];
    rr(x, a + 4, r * 64 + 4, ww - 8, 56, 16); x.fill(); x.strokeStyle = 'rgba(80,60,40,0.35)'; x.lineWidth = 3; x.stroke(); a += ww; } } }, [5, 5]);
const piedra = () => lienzo('piedra', 512, 256, (x, w, h) => { x.fillStyle = '#8F8A80'; x.fillRect(0, 0, w, h);
  for (let r = 0; r < 4; r++) for (let k = 0; k < 6; k++) { x.fillStyle = ['#C9C1B2', '#BDB4A3', '#D4CDBF'][(r + k) % 3]; rr(x, k * 86 + (r % 2) * 40 - 20, r * 64 + 4, 80, 56, 10); x.fill(); } }, [3, 1]);
const tablas = (col) => lienzo('tablas' + col, 256, 512, (x, w, h) => { x.fillStyle = col; x.fillRect(0, 0, w, h);
  for (let k = 0; k < 5; k++) { x.fillStyle = tono(col, (rnd(k) - 0.5) * 0.08); x.fillRect(k * 51 + 2, 0, 47, h); x.fillStyle = tono(col, -0.12); x.fillRect(k * 51, 0, 3, h);
    for (let v = 0; v < 6; v++) { x.strokeStyle = tono(col, -0.06); x.lineWidth = 2; x.beginPath(); x.moveTo(k * 51 + 10 + rnd(k * 9 + v) * 30, rnd(v + k) * h); x.lineTo(k * 51 + 12 + rnd(k * 9 + v) * 30, rnd(v + k) * h + 60); x.stroke(); } } });
const damero = (a, b) => lienzo('dam' + a + b, 512, 512, (x, w, h) => { for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { x.fillStyle = (i + j) % 2 ? a : b; x.fillRect(i * 64, j * 64, 64, 64); }
  x.strokeStyle = 'rgba(0,0,0,0.12)'; x.lineWidth = 2; for (let i = 0; i <= 8; i++) { x.beginPath(); x.moveTo(i * 64, 0); x.lineTo(i * 64, h); x.stroke(); x.beginPath(); x.moveTo(0, i * 64); x.lineTo(w, i * 64); x.stroke(); } }, [6, 6]);
const rayas = (a, b, n = 8) => lienzo('ray' + a + b + n, 512, 64, (x, w) => { for (let i = 0; i < n; i++) { x.fillStyle = i % 2 ? a : b; x.fillRect(i * w / n, 0, w / n, 64); } });
const letrero = (txt, bg, fg) => lienzo('let' + txt, 1024, 256, (x, w, h) => { x.fillStyle = bg; rr(x, 0, 0, w, h, 40); x.fill(); x.lineWidth = 16; x.strokeStyle = tono(bg, -0.2); x.stroke();
  x.font = '150px Lilita'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineWidth = 14; x.strokeStyle = KK; x.strokeText(txt, w / 2, h / 2 + 8); x.fillStyle = fg; x.fillText(txt, w / 2, h / 2 + 8); });
const vidrio = (noche) => lienzo('vid' + noche, 256, 256, (x, w, h) => { const g = x.createLinearGradient(0, 0, w, h); if (noche) { g.addColorStop(0, '#1B2558'); g.addColorStop(1, '#2C3C86'); } else { g.addColorStop(0, '#7FB2DA'); g.addColorStop(1, '#4E7FA8'); }
  x.fillStyle = g; x.fillRect(0, 0, w, h); x.fillStyle = 'rgba(255,255,255,0.22)'; x.beginPath(); x.moveTo(30, 0); x.lineTo(110, 0); x.lineTo(20, 256); x.lineTo(-60, 256); x.fill();
  if (noche) { x.fillStyle = '#FFF6D8'; x.beginPath(); x.arc(180, 70, 32, 0, 7); x.fill(); x.fillStyle = '#FFF'; for (let i = 0; i < 14; i++) x.fillRect(rnd(i) * w, rnd(i * 3) * h * 0.7, 3, 3); } });
const cuadroArte = (k) => lienzo('arte' + k, 256, 200, (x, w, h) => { x.fillStyle = ['#8FD3C8', '#F6C9A8', '#C9D88F'][k % 3]; x.fillRect(0, 0, w, h);
  x.fillStyle = ['#2F7D6B', '#D9644A', '#6A8F3A'][k % 3]; x.beginPath(); x.moveTo(0, h); x.lineTo(w * 0.35, h * 0.35); x.lineTo(w * 0.6, h * 0.7); x.lineTo(w * 0.8, h * 0.45); x.lineTo(w, h); x.fill(); x.fillStyle = '#FFF3B0'; x.beginPath(); x.arc(w * 0.75, h * 0.25, 22, 0, 7); x.fill(); });

// ---------- cara dibujada (lienzo por personaje, se redibuja cada cuadro) ----------
function bateria(x, v, t, y0) {
  const bx = 132, bw = 228, bh = 76, by = y0;
  const col = v > 50 ? '#3FD46A' : v > 15 ? '#F4C430' : '#F2463C';
  const parp = v <= 2 && v > 0 && Math.floor(t * 4) % 2 === 0;
  rr(x, bx, by, bw, bh, 16); x.fillStyle = 'rgba(24,20,30,0.6)'; x.fill(); x.lineWidth = 16; x.strokeStyle = KK; x.stroke(); x.lineWidth = 7; x.strokeStyle = '#FFFFFF'; x.stroke();
  rr(x, bx + bw + 6, by + 22, 20, 32, 6); x.fillStyle = '#FFF'; x.fill(); x.lineWidth = 5; x.strokeStyle = KK; x.stroke();
  const fw = (bw - 22) * clamp(v / 100); if (fw > 0.5) { rr(x, bx + 11, by + 11, Math.max(fw, 12), bh - 22, 8); x.fillStyle = parp ? '#FFB3AC' : col; x.fill(); }
  x.font = '66px Lilita'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineJoin = 'round'; x.lineWidth = 14; x.strokeStyle = KK; x.strokeText(`${Math.round(v)}%`, bx + bw / 2, by + bh / 2 + 5);
  x.fillStyle = '#FFFFFF'; x.fillText(`${Math.round(v)}%`, bx + bw / 2, by + bh / 2 + 5);
}
function dibujaCara(x, o) {
  x.clearRect(0, 0, 512, 512); x.lineCap = 'round'; x.lineJoin = 'round';
  const ey = 268, EX = [174, 338];
  x.fillStyle = 'rgba(245,105,120,0.42)'; [[112, 344], [400, 344]].forEach(([a, b]) => { x.beginPath(); x.ellipse(a, b, 44, 26, 0, 0, 7); x.fill(); });
  const exp = o.exp;
  const cerr = o.blink || exp === 'cerrados' || exp === 'apagado' || exp === 'duerme';
  EX.forEach((ex, k) => {
    const sg = k ? 1 : -1;
    if (cerr) {
      x.strokeStyle = KK; x.lineWidth = 13; x.beginPath();
      if (exp === 'apagado') { x.moveTo(ex - 34, ey); x.lineTo(ex + 34, ey); } else x.arc(ex, ey - 16, 34, 0.18 * Math.PI, 0.82 * Math.PI);
      x.stroke();
    } else if (exp === 'feliz') {
      x.strokeStyle = KK; x.lineWidth = 14; x.beginPath(); x.arc(ex, ey + 18, 36, 1.15 * Math.PI, 1.85 * Math.PI); x.stroke();
    } else {
      const big = exp === 'sorpresa' ? 1.28 : 1; const rx = 40 * big, ry = 47 * big;
      x.fillStyle = '#FFFFFF'; x.beginPath(); x.ellipse(ex, ey, rx, ry, 0, 0, 7); x.fill(); x.lineWidth = 8; x.strokeStyle = KK; x.stroke();
      const pr = exp === 'sorpresa' ? 17 : 25; const jit = exp === 'sorpresa' ? (rnd(Math.floor(o.t * 24)) - 0.5) * 5 : 0;
      const px = ex + o.mx * 13 + jit, py = ey + o.my * 13 + (exp === 'triste' ? 12 : 0) + (exp === 'aburrido' ? 10 : 0);
      x.save(); x.beginPath(); x.ellipse(ex, ey, rx - 3, ry - 3, 0, 0, 7); x.clip();
      x.fillStyle = KK; x.beginPath(); x.arc(px, py, pr, 0, 7); x.fill(); x.fillStyle = '#FFF'; x.beginPath(); x.arc(px - 8, py - 9, pr * 0.33, 0, 7); x.fill();
      if (exp === 'enojo' || exp === 'aburrido' || exp === 'sospecha') { x.fillStyle = o.piel; x.beginPath(); const tilt = exp === 'enojo' ? sg * -14 : 0; const lid = exp === 'aburrido' ? 6 : exp === 'sospecha' ? -4 : -14;
        x.moveTo(ex - 60, ey + lid - tilt); x.lineTo(ex + 60, ey + lid + tilt); x.lineTo(ex + 60, ey - 80); x.lineTo(ex - 60, ey - 80); x.fill(); x.strokeStyle = KK; x.lineWidth = 9; x.beginPath(); x.moveTo(ex - 46, ey + lid - tilt * 0.8); x.lineTo(ex + 46, ey + lid + tilt * 0.8); x.stroke(); }
      x.restore();
      if (o.pest) { x.strokeStyle = KK; x.lineWidth = 7; x.beginPath(); x.moveTo(ex + sg * 32, ey - 34); x.lineTo(ex + sg * 50, ey - 48); x.moveTo(ex + sg * 38, ey - 22); x.lineTo(ex + sg * 58, ey - 30); x.stroke(); }
    }
    // cejas
    x.strokeStyle = o.cCeja || KK; x.lineWidth = 13; x.beginPath();
    const by = exp === 'sorpresa' ? 178 : 200;
    if (exp === 'triste') { x.moveTo(ex - sg * 34, by + 4); x.lineTo(ex + sg * 30, by + 18); } // interior arriba
    else if (exp === 'enojo') { x.moveTo(ex - sg * 34, by + 22); x.lineTo(ex + sg * 32, by + 2); }
    else { x.moveTo(ex - 32, by + 6); x.quadraticCurveTo(ex, by - 8, ex + 32, by + 6); }
    x.stroke();
  });
  if (o.lentes) { x.strokeStyle = KK; x.lineWidth = 8; EX.forEach((ex) => { x.beginPath(); x.arc(ex, ey, 58, 0, 7); x.stroke(); }); x.beginPath(); x.moveTo(232, ey - 6); x.lineTo(280, ey - 6); x.stroke(); }
  if (o.llora) { x.fillStyle = '#6FC6FF'; x.strokeStyle = KK; x.lineWidth = 4; EX.forEach((ex, k) => { const u = (o.t * 1.6 + k * 0.5) % 1; const yy = ey + 50 + u * 120; x.globalAlpha = 1 - u * 0.6;
    x.beginPath(); x.moveTo(ex + 30, yy - 22); x.quadraticCurveTo(ex + 50, yy + 6, ex + 30, yy + 12); x.quadraticCurveTo(ex + 10, yy + 6, ex + 30, yy - 22); x.fill(); x.stroke(); x.globalAlpha = 1; }); }
  // boca
  const m = o.boca; const my = 398;
  x.strokeStyle = KK; x.lineWidth = 12;
  if (m === 'sonrisa') { x.beginPath(); x.arc(256, my - 44, 56, 0.22 * Math.PI, 0.78 * Math.PI); x.stroke(); }
  else if (m === 'grande') { x.beginPath(); x.moveTo(196, my - 18); x.quadraticCurveTo(256, my - 10, 316, my - 18); x.quadraticCurveTo(306, my + 52, 256, my + 52); x.quadraticCurveTo(206, my + 52, 196, my - 18); x.closePath(); x.fillStyle = '#6E1F2F'; x.fill(); x.lineWidth = 9; x.stroke();
    x.save(); x.clip(); x.fillStyle = '#F07888'; x.beginPath(); x.ellipse(256, my + 48, 34, 20, 0, 0, 7); x.fill(); x.fillStyle = '#FFF'; x.fillRect(206, my - 22, 100, 14); x.restore(); }
  else if (m === 'abierta') { x.beginPath(); x.ellipse(256, my + 6, 46, 34, 0, 0, 7); x.fillStyle = '#6E1F2F'; x.fill(); x.lineWidth = 9; x.stroke(); x.save(); x.clip(); x.fillStyle = '#F07888'; x.beginPath(); x.ellipse(256, my + 34, 28, 16, 0, 0, 7); x.fill(); x.restore(); }
  else if (m === 'O') { x.beginPath(); x.ellipse(256, my + 4, 24, 30, 0, 0, 7); x.fillStyle = '#6E1F2F'; x.fill(); x.lineWidth = 9; x.stroke(); }
  else if (m === 'grito') { x.beginPath(); x.ellipse(256, my + 10, 50, 58, 0, 0, 7); x.fillStyle = '#6E1F2F'; x.fill(); x.lineWidth = 9; x.stroke(); x.save(); x.clip(); x.fillStyle = '#F07888'; x.beginPath(); x.ellipse(256, my + 56, 32, 22, 0, 0, 7); x.fill(); x.restore(); }
  else if (m === 'triste') { x.beginPath(); x.arc(256, my + 46, 50, 1.22 * Math.PI, 1.78 * Math.PI); x.stroke(); }
  else if (m === 'plana') { x.beginPath(); x.moveTo(222, my); x.lineTo(290, my); x.stroke(); }
  else if (m === 'mueca') { x.beginPath(); x.moveTo(210, my + 6); x.lineTo(234, my - 6); x.lineTo(256, my + 6); x.lineTo(278, my - 6); x.lineTo(302, my + 6); x.stroke(); }
  if (o.bigote) { x.fillStyle = o.bigote; x.strokeStyle = KK; x.lineWidth = 5; x.beginPath(); x.ellipse(220, 346, 44, 20, -0.22, 0, 7); x.fill(); x.stroke(); x.beginPath(); x.ellipse(292, 346, 44, 20, 0.22, 0, 7); x.fill(); x.stroke(); }
  if (o.sudor) { x.fillStyle = '#8FD8FF'; x.strokeStyle = KK; x.lineWidth = 4; x.beginPath(); x.moveTo(430, 190); x.quadraticCurveTo(452, 236, 430, 246); x.quadraticCurveTo(408, 236, 430, 190); x.fill(); x.stroke(); }
  if (o.bat != null) bateria(x, o.bat, o.t, 82);
}

// ---------- letrero de la verdad (salta de la frente) ----------
const texVerdad = (txt) => lienzo('v' + txt, 1024, 352, (x, w, h) => {
  rr(x, 14, 14, w - 28, h - 28, 54); x.fillStyle = AM; x.fill(); x.lineWidth = 26; x.strokeStyle = KK; x.stroke();
  x.lineWidth = 7; x.strokeStyle = '#FFF3BF'; rr(x, 38, 38, w - 76, h - 76, 34); x.stroke();
  const ls = txt.split('|'); let fs = ls.length > 1 ? 138 : 210; x.textAlign = 'center'; x.textBaseline = 'middle';
  const mide = () => { x.font = `${fs}px Lilita`; return Math.max(...ls.map((l) => x.measureText(l).width)); };
  while (mide() > w - 130) fs -= 4;
  x.fillStyle = KK; ls.forEach((l, i) => x.fillText(l, w / 2, h / 2 + 8 + (i - (ls.length - 1) / 2) * fs * 1.0)); });
function Letrero({ txt, t, tv, w }) {
  const k = tv < 0 ? 1 : sp(t, tv, { damping: 8, stiffness: 300 }); const wob = Math.sin((t - tv) * 22) * 0.12 * Math.exp(-Math.max(0, t - tv) * 5);
  return <mesh position={[0, 0.29, 0.47]} rotation={[-0.06, 0, tv < 0 ? 0 : wob]} scale={Math.max(0.001, k)} renderOrder={5}>
    <planeGeometry args={[w, w * 352 / 1024]} /><meshBasicMaterial map={texVerdad(txt)} transparent toneMapped={false} /></mesh>;
}

// ---------- foco en la cabeza ----------
const ALTO = { santi: 0.56, beto: 0.56, panadero: 0.84, ruben: 0.34, profe: 0.34 };
const halo = () => lienzo('halo', 256, 256, (x) => { x.clearRect(0, 0, 256, 256); const g = x.createRadialGradient(128, 128, 8, 128, 128, 126); g.addColorStop(0, 'rgba(255,255,255,0.95)'); g.addColorStop(0.3, 'rgba(255,255,255,0.4)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 256, 256); });
function Foco({ i, col, esc, luzF, roto, y }) {
  const k = clamp(i, 0, 1.6); const vid = '#' + new THREE.Color('#8E96A0').lerp(new THREE.Color(col), clamp(k)).getHexString();
  return <group position={[0, y, 0]}>
    <mesh position={[0, 0.03, 0]} castShadow><cylinderGeometry args={[0.13, 0.15, 0.07, 18]} /><meshStandardMaterial color="#3A3A44" roughness={0.5} /></mesh>
    <mesh position={[0, 0.12, 0]} castShadow><cylinderGeometry args={[0.095, 0.095, 0.13, 16]} /><meshStandardMaterial color="#B9BEC8" metalness={0.5} roughness={0.3} /></mesh>
    {[0.09, 0.13, 0.17].map((h) => <mesh key={h} position={[0, h, 0]} rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[0.097, 0.012, 6, 18]} /><meshStandardMaterial color="#8C929E" /></mesh>)}
    {roto < 0 ? <group position={[0, 0.2, 0]} scale={esc}>
      <mesh position={[0, 0.05, 0]}><cylinderGeometry args={[0.17, 0.095, 0.14, 20]} /><meshStandardMaterial color={vid} emissive={col} emissiveIntensity={k * 0.9} roughness={0.25} /></mesh>
      <mesh position={[0, 0.24, 0]} castShadow><sphereGeometry args={[0.215, 24, 18]} /><meshStandardMaterial color={vid} emissive={col} emissiveIntensity={k * 0.9} roughness={0.2} /></mesh>
      <mesh position={[-0.08, 0.32, 0.17]} rotation={[-0.4, -0.3, 0.5]}><planeGeometry args={[0.05, 0.12]} /><meshBasicMaterial color="#FFFFFF" transparent opacity={0.75} depthTest={false} /></mesh>
      {k > 0.02 && <mesh position={[0, 0.24, 0.05]} renderOrder={6}><planeGeometry args={[1.7, 1.7]} /><meshBasicMaterial map={halo()} color={col} transparent opacity={Math.min(0.8, 0.55 * k)} depthWrite={false} blending={THREE.AdditiveBlending} toneMapped={false} /></mesh>}
    </group> : <group position={[0, 0.3, 0]}>{Array.from({ length: 16 }).map((_, n) => { const a = n * 2.4, v = 1.4 + rnd(n) * 1.6; return <mesh key={n} position={[Math.cos(a) * v * roto, v * roto * 1.3 - 4 * roto * roto, Math.sin(a) * v * roto * 0.7]} rotation={[roto * 9 + n, roto * 7, n]}><boxGeometry args={[0.09, 0.012, 0.07]} /><meshStandardMaterial color="#FFE3A0" emissive="#FFB347" emissiveIntensity={Math.max(0, 0.8 - roto)} /></mesh>; })}<Vapor t={roto * 2} n={6} y0={-0.1} esc={1} /></group>}
    {luzF > 0 && <pointLight position={[0, 0.45, 0.75]} intensity={luzF * clamp(k)} distance={6} decay={1.4} color={col} />}
  </group>;
}
const Vela = ({ p, t, luz = true }) => <group position={p}><mesh position={[0, 0.1, 0]} castShadow><cylinderGeometry args={[0.06, 0.07, 0.2, 14]} /><meshStandardMaterial color="#FFF4DC" /></mesh>
  <mesh position={[0, 0.26, 0]} scale={[1, 1.7 + Math.sin(t * 17) * 0.2, 1]}><sphereGeometry args={[0.035, 10, 8]} /><meshStandardMaterial color="#FFC04A" emissive="#FF9A2A" emissiveIntensity={1} /></mesh>
  {luz && <pointLight position={[0, 0.4, 0.3]} intensity={1.7 + Math.sin(t * 13) * 0.15} distance={5} decay={1.5} color="#FFB060" />}</group>;

// ---------- personajes ----------
const PJ = {
  santi: { piel: '#F3C9A1', pelo: 'despeinado', cPelo: '#F2B630', camisa: '#7B55D6', pant: '#2E3F78', zap: '#F4F4F4', bat: 76 },
  mama: { piel: '#EDB58C', pelo: 'melena', cPelo: '#5A2E1C', camisa: '#E0474F', pant: '#EDB58C', falda: true, zap: '#7A2232', bat: 2, pest: true },
  papa: { piel: '#D99A6C', pelo: 'gorra', cPelo: '#3A2416', cGorra: '#2F6FD6', camisa: '#3FA86B', pant: '#5B4430', zap: '#2B2B2B', bigote: '#3A2416', bat: 1 },
  vale: { piel: '#F0BE96', pelo: 'coleta', cPelo: '#2B1B14', camisa: '#F5A03A', pant: '#3C6FB0', zap: '#E85A8A', bat: 64, pest: true },
  panadero: { piel: '#E8B088', pelo: 'chef', cPelo: '#6B3A22', camisa: '#F7F3EA', pant: '#3B3B4A', zap: '#2B2B2B', bigote: '#6B3A22', bat: 100 },
  ruben: { piel: '#D9A27E', pelo: 'calvo', cPelo: '#BDBDBD', camisa: '#8A5A3A', pant: '#4A3A2E', zap: '#2B2B2B', bigote: '#BDBDBD', bat: 1, lentes: true },
  v1: { piel: '#C98B62', pelo: 'corto', cPelo: '#1E1410', camisa: '#E8D24A', pant: '#3A4A8A', zap: '#FFFFFF', bat: 88 },
  v2: { piel: '#F1C7A3', pelo: 'melena', cPelo: '#C9832F', camisa: '#4FB3C9', pant: '#F1C7A3', falda: true, zap: '#3A3A3A', bat: 45, pest: true },
  v3: { piel: '#A86F4C', pelo: 'corto', cPelo: '#2A1A12', camisa: '#D96BA8', pant: '#2B2B3B', zap: '#E8E8E8', bat: 12 },
  v4: { piel: '#EDC09A', pelo: 'coleta', cPelo: '#7A3A1A', camisa: '#8BC34A', pant: '#5A3E8A', zap: '#F06A3A', bat: 100, pest: true },
};
PJ.abuela = { piel: '#E9B791', pelo: 'melena', cPelo: '#D9D6D0', camisa: '#9B6BC9', pant: '#E9B791', falda: true, zap: '#5A3A6A', lentes: true, pest: true };
PJ.bebe = { piel: '#C99A5E', pelo: 'nada', cPelo: '#5A3A1C', camisa: '#F4E6C8', pant: '#F4E6C8', zap: '#F4E6C8' };
PJ.profe = { piel: '#E3AE86', pelo: 'calvo', cPelo: '#4A3626', camisa: '#5E7F6B', pant: '#6B5A48', zap: '#2B2B2B', bigote: '#4A3626', lentes: true };
PJ.beto = { piel: '#D8A47A', pelo: 'despeinado', cPelo: '#3A2012', camisa: '#4FA3D9', pant: '#F2F2F2', zap: '#E8E8E8' };
PJ.maestra = { piel: '#EDBE98', pelo: 'melena', cPelo: '#22202A', camisa: '#3F9A7A', pant: '#EDBE98', falda: true, zap: '#2B2B2B', lentes: true, pest: true };
PJ.abuela.camisa = '#D9668C';
PJ.barre = { ...PJ.papa, camisa: '#F07A2E', pant: '#3A4A6A' };
PJ.tia = { piel: '#EDB58C', pelo: 'coleta', cPelo: '#5A2E1C', camisa: '#FFFFFF', pant: '#EDB58C', falda: true, zap: '#FFFFFF', pest: true };
PJ.abuelo = { piel: '#DDA67C', pelo: 'gorra', cPelo: '#F2F0EA', cGorra: '#6A4A34', camisa: '#7A5A3A', pant: '#4A4A5A', zap: '#2B2B2B', bigote: '#F2F0EA', lentes: true };
PJ.abu2 = { piel: '#E3B08C', pelo: 'melena', cPelo: '#F2F0EA', camisa: '#3F9A8A', pant: '#E3B08C', falda: true, zap: '#5A3A2A', pest: true };
PJ.suegra = { piel: '#E3AE8A', pelo: 'melena', cPelo: '#8A8A98', camisa: '#8A2F5A', pant: '#E3AE8A', falda: true, zap: '#2B2B2B', lentes: true, pest: true };
PJ.viejo = { ...PJ.panadero, bigote: '#F2F0EA', cPelo: '#F2F0EA', lentes: true, piel: '#DDA67C' };
const POSES = {
  baila1: [-0.6, -2.4, -0.5, 0.9], baila2: [-0.5, -0.9, -0.6, 2.4], corazon: [-1.15, 0.55, -0.1, 0.12], victoria: [0, -2.4, 0, 2.4],
  telefono: [0, -0.1, -2.35, -0.28], brinda: [-1.35, 0.12, -1.35, -0.12],
  abajo: [0, -0.1, 0, 0.1], arriba: [0, -2.7, 0, 2.7], senala: [0, -0.1, -1.6, 0.12], senalaArriba: [0, -0.1, -2.9, 0.1], cadera: [0, -0.75, 0, 0.75],
  carga: [-1.25, -0.08, -1.25, 0.08], abrazo: [-1.45, 0.5, -1.45, -0.5], encoge: [-0.5, -1.0, -0.5, 1.0], saluda: [0, -0.1, 0, 2.55], esconde: [0.75, -0.1, 0.75, 0.1],
  cara: [-2.55, 0.32, -2.55, -0.32], escoba: [-0.95, 0.25, -0.95, -0.25], taza: [0, -0.1, -1.25, 0.05], frente: [0, -0.1, -2.55, 0.42], cable: [0, -0.1, -1.95, 0.25],
  lava: [-1.1, 0.15, -1.1, -0.15], sienta: [-0.3, -0.12, -0.3, 0.12],
};
const RB = ({ a, p, c, r = 0.05, rot, sh = true }) => <RoundedBox args={a} radius={r} smoothness={3} position={p} rotation={rot} castShadow={sh} receiveShadow>
  <meshStandardMaterial color={c} roughness={0.78} metalness={0} /></RoundedBox>;
const B = ({ a, p, c, rot, map, sh = true, rough = 0.85, em }) => <mesh position={p} rotation={rot} castShadow={sh} receiveShadow>
  <boxGeometry args={a} /><meshStandardMaterial color={map ? '#FFFFFF' : c} map={map} roughness={rough} emissive={em || '#000000'} /></mesh>;

function Pelo({ tipo, c, cG, t, gorra }) {
  if (tipo === 'despeinado') return <group>
    <RB a={[0.76, 0.16, 0.76]} p={[0, 0.39, 0]} c={c} r={0.05} />
    {[[-0.22, 0.5, 0.12, 0.4], [0.02, 0.53, 0.2, -0.2], [0.24, 0.5, 0.05, -0.5], [-0.08, 0.52, -0.18, 0.15], [0.2, 0.49, -0.22, 0.3]].map(([x, y, z, r], i) =>
      <RB key={i} a={[0.22, 0.2, 0.22]} p={[x, y, z]} c={c} r={0.04} rot={[r * 0.6, r, r]} />)}
    {[-0.2, 0.04, 0.26].map((x, i) => <RB key={'f' + i} a={[0.22, 0.12, 0.08]} p={[x, 0.33, 0.37]} c={c} r={0.03} rot={[0, 0, (i - 1) * 0.25]} />)}
    <RB a={[0.08, 0.3, 0.6]} p={[-0.38, 0.22, -0.05]} c={c} r={0.03} /><RB a={[0.08, 0.3, 0.6]} p={[0.38, 0.22, -0.05]} c={c} r={0.03} />
  </group>;
  if (tipo === 'melena') return <group>
    <RB a={[0.8, 0.14, 0.8]} p={[0, 0.4, 0]} c={c} r={0.05} />
    <RB a={[0.11, 0.66, 0.8]} p={[-0.4, 0.06, -0.01]} c={c} r={0.04} /><RB a={[0.11, 0.66, 0.8]} p={[0.4, 0.06, -0.01]} c={c} r={0.04} />
    <RB a={[0.8, 0.7, 0.11]} p={[0, 0.04, -0.4]} c={c} r={0.04} />
    <RB a={[0.8, 0.11, 0.08]} p={[0, 0.31, 0.375]} c={c} r={0.03} />
  </group>;
  if (tipo === 'coleta') return <group>
    <RB a={[0.78, 0.15, 0.78]} p={[0, 0.39, 0]} c={c} r={0.05} />
    <RB a={[0.6, 0.11, 0.08]} p={[0.08, 0.31, 0.375]} c={c} r={0.03} rot={[0, 0, -0.12]} />
    <RB a={[0.78, 0.4, 0.1]} p={[0, 0.2, -0.39]} c={c} r={0.04} />
    <RB a={[0.22, 0.46, 0.22]} p={[0, 0.12, -0.55]} c={c} r={0.06} rot={[0.35 + Math.sin(q12(t) * 5) * 0.05, 0, 0]} />
    <RB a={[0.14, 0.1, 0.14]} p={[0, 0.36, -0.5]} c="#E85A8A" r={0.03} />
  </group>;
  if (tipo === 'corto') return <group>
    <RB a={[0.76, 0.15, 0.76]} p={[0, 0.39, 0]} c={c} r={0.05} />
    <RB a={[0.76, 0.1, 0.08]} p={[0, 0.32, 0.37]} c={c} r={0.03} />
    <RB a={[0.08, 0.3, 0.7]} p={[-0.38, 0.22, -0.03]} c={c} r={0.03} /><RB a={[0.08, 0.3, 0.7]} p={[0.38, 0.22, -0.03]} c={c} r={0.03} />
  </group>;
  if (tipo === 'gorra') {
    const u = gorra || 0;
    return <group>
      <RB a={[0.08, 0.22, 0.42]} p={[-0.38, 0.05, -0.08]} c={c} r={0.03} /><RB a={[0.08, 0.22, 0.42]} p={[0.38, 0.05, -0.08]} c={c} r={0.03} />
      {u < 1 && <group position={[u * 0.6, u * 2.6, -u * 0.4]} rotation={[-u * 2.2, u * 3.5, u * 0.8]}>
        <RB a={[0.76, 0.26, 0.76]} p={[0, 0.24, 0]} c={cG} r={0.07} />
        <RB a={[0.62, 0.05, 0.34]} p={[0, 0.12, 0.5]} c={cG} r={0.02} />
        <RB a={[0.12, 0.06, 0.12]} p={[0, 0.39, 0]} c={tono(cG, -0.15)} r={0.02} />
        <mesh position={[0, 0.25, 0.386]}><circleGeometry args={[0.07, 16]} /><meshStandardMaterial color="#FFD23D" /></mesh>
      </group>}
    </group>;
  }
  if (tipo === 'chef') return <group>
    <RB a={[0.78, 0.14, 0.78]} p={[0, 0.39, 0]} c="#FFFFFF" r={0.04} />
    <RB a={[0.86, 0.4, 0.86]} p={[0, 0.66, 0]} c="#FFFFFF" r={0.16} />
    <RB a={[0.08, 0.24, 0.5]} p={[-0.38, 0.18, -0.05]} c={c} r={0.03} /><RB a={[0.08, 0.24, 0.5]} p={[0.38, 0.18, -0.05]} c={c} r={0.03} />
  </group>;
  if (tipo === 'calvo') return <group>
    <RB a={[0.08, 0.2, 0.42]} p={[-0.38, 0.05, -0.1]} c={c} r={0.03} /><RB a={[0.08, 0.2, 0.42]} p={[0.38, 0.05, -0.1]} c={c} r={0.03} />
    <RB a={[0.76, 0.2, 0.08]} p={[0, 0.05, -0.38]} c={c} r={0.03} />
  </group>;
  return null;
}

function Item({ k, t, rx }) {
  const up = [-rx, 0, 0];
  if (k === 'bolsa') return <group position={[0, -0.86, 0.05]} rotation={up}>
    <B a={[0.34, 0.4, 0.22]} p={[0, -0.12, 0]} c="#C9965A" />
    {[[-0.08, 0.14, 0.4], [0.06, 0.16, -0.3]].map(([x, y, r], i) => <mesh key={i} position={[x, y, 0]} rotation={[0, 0, r]} castShadow><capsuleGeometry args={[0.05, 0.22, 4, 8]} /><meshStandardMaterial color="#D9A050" roughness={0.8} /></mesh>)}
    <mesh position={[0.1, 0.12, 0.05]} castShadow><sphereGeometry args={[0.07, 12, 10]} /><meshStandardMaterial color="#E8452E" /></mesh>
  </group>;
  if (k === 'control') return <group position={[0, -0.7, 0.06]}><B a={[0.1, 0.05, 0.28]} p={[0, 0, 0.06]} c="#2A2A30" /><B a={[0.03, 0.02, 0.03]} p={[0, 0.03, 0.14]} c="#E33" /></group>;
  if (k === 'taza') return <group position={[0, -0.72, 0.1]} rotation={up}>
    <mesh castShadow><cylinderGeometry args={[0.1, 0.09, 0.16, 18]} /><meshStandardMaterial color="#FFFFFF" roughness={0.5} /></mesh>
    <mesh position={[0, 0.075, 0]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[0.088, 18]} /><meshStandardMaterial color="#5A3416" /></mesh>
    <mesh position={[0.11, 0, 0]} rotation={[0, 0, Math.PI / 2]}><torusGeometry args={[0.045, 0.016, 8, 14]} /><meshStandardMaterial color="#FFFFFF" /></mesh>
    <Vapor t={t} n={5} y0={0.1} esc={0.5} />
  </group>;
  if (k === 'cargador') return <group position={[0, -0.7, 0.05]} rotation={up}>
    <B a={[0.12, 0.12, 0.14]} p={[0, 0, 0]} c="#F4F4F4" /><B a={[0.02, 0.06, 0.02]} p={[-0.03, 0.09, 0]} c="#B8B8B8" /><B a={[0.02, 0.06, 0.02]} p={[0.03, 0.09, 0]} c="#B8B8B8" />
    <mesh><tubeGeometry args={[new THREE.CatmullRomCurve3([new THREE.Vector3(0, -0.06, 0), new THREE.Vector3(0.1, -0.5, 0.1), new THREE.Vector3(0.3, -0.9, -0.3), new THREE.Vector3(0.9, -1.0, -1.2)]), 24, 0.015, 6]} /><meshStandardMaterial color="#F4F4F4" /></mesh>
  </group>;
  if (k === 'licuadora') { const sh = Math.sin(t * 70) * 0.012; return <group position={[sh, -0.78, 0.1 + sh]} rotation={up}>
    <B a={[0.24, 0.14, 0.24]} p={[0, 0, 0]} c="#C8C8D0" /><B a={[0.04, 0.04, 0.02]} p={[0, 0, 0.125]} c="#E33" em="#AA0000" />
    <mesh position={[0, 0.22, 0]}><cylinderGeometry args={[0.12, 0.09, 0.3, 16, 1, true]} /><meshStandardMaterial color="#BFE6FF" transparent opacity={0.45} side={THREE.DoubleSide} /></mesh>
    <mesh position={[0, 0.14, 0]}><cylinderGeometry args={[0.1, 0.085, 0.13, 16]} /><meshStandardMaterial color="#F07A9A" /></mesh>
    <B a={[0.26, 0.04, 0.26]} p={[0, 0.38, 0]} c="#3A3A44" />
  </group>; }
  if (k === 'escoba') return <group position={[0, -0.66, 0.06]} rotation={[0.3, 0, 0]}>
    <mesh position={[0, -0.2, 0]} castShadow><cylinderGeometry args={[0.025, 0.025, 1.4, 8]} /><meshStandardMaterial color="#C98A3A" /></mesh>
    <B a={[0.42, 0.18, 0.12]} p={[0, -0.92, 0]} c="#E8C25A" />
  </group>;
  if (k === 'celular') return <group position={[-0.06, -0.62, 0.1]}><B a={[0.12, 0.3, 0.05]} p={[0, 0, 0]} c="#22222A" /></group>;
  if (k === 'plato') return <group position={[0, -0.72, 0.12]} rotation={up}><mesh castShadow><cylinderGeometry args={[0.17, 0.13, 0.03, 20]} /><meshStandardMaterial color="#FFFFFF" /></mesh></group>;
  return null;
}

function Muneco({ id, p = [0, 0, 0], ry = 0, t, exp = 'normal', boca, habla, pose = 'abajo', camina = 0, bat, mirar = [0, 0], cae = 0, caeEje = 'x', salto = null, item = null, gorra = 0, llora = false, sentado = false, dim = 0, sudor = false, giro = 0, sinBat = true, verdad = null, tv = -9, esc = 1, vAncho = 1.02, foco = null, focoCol = '#FFD96A', focoEsc = 1, luzF = 0, roto = -1, oro = 0 }) {
  const c = PJ[id]; const tq = q12(t); const seed = id.charCodeAt(0) * 1.7 + id.length * 3.1 + p[0] * 5;
  const { cv, tex } = useMemo(() => { const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 1024; const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; return { cv, tex }; }, []);
  const talking = typeof habla === 'function' ? habla(t) : !!habla;
  const blink = ((tq + rnd(seed) * 3) % 3.3) < 0.1;
  const def = { normal: 'sonrisa', feliz: 'grande', triste: 'triste', sorpresa: 'O', enojo: 'plana', apagado: 'plana', duerme: 'O', aburrido: 'plana', sospecha: 'mueca', cerrados: 'sonrisa' };
  let m = boca || def[exp] || 'sonrisa';
  if (talking) { const fb = Math.floor(t * 8); m = ['abierta', 'O', 'grande', 'abierta', 'sonrisa', 'grito'][Math.floor(rnd(fb + seed) * 6)]; }
  const bv = sinBat ? null : (bat != null ? bat : c.bat);
  const ctx = cv.getContext('2d'); ctx.setTransform(2, 0, 0, 2, 0, 0);
  dibujaCara(ctx, { exp, boca: m, blink: blink && exp !== 'feliz', t, mx: mirar[0], my: mirar[1], piel: c.piel, pest: c.pest, lentes: c.lentes, bigote: c.bigote, llora, bat: bv, sudor });
  tex.needsUpdate = true;
  const ph = tq * 2 * Math.PI * 1.7;
  const legA = camina ? Math.sin(ph) * 0.55 : 0;
  const armSw = camina ? -Math.sin(ph) * 0.45 : Math.sin(tq * 2.1 + seed) * 0.04;
  const jump = salto != null && t >= salto && t < salto + 0.36 ? Math.sin((t - salto) / 0.36 * Math.PI) * 0.28 : 0;
  const bob = (camina ? Math.abs(Math.sin(ph)) * 0.05 : 0) + (talking && Math.floor(t * 8) % 2 ? 0.03 : 0) + jump;
  const [ax, az, bx, bz0] = POSES[pose] || POSES.abajo;
  const bz = pose === 'saluda' ? bz0 + Math.sin(tq * 12) * 0.35 : bz0;
  const tilt = talking ? (rnd(Math.floor(t * 4) + seed) - 0.5) * 0.1 : 0;
  const col = (h) => (oro ? '#' + new THREE.Color(h).lerp(new THREE.Color('#FFD873'), 0.3 * oro).getHexString() : dim ? '#' + new THREE.Color(h).lerp(new THREE.Color('#4A4A55'), dim * 0.55).getHexString() : h);
  const caeR = cae * 1.45; const resp = Math.sin(t * 2.6 + seed) * 0.011;
  return <group position={[p[0], (p[1] || 0) + bob, p[2]]} rotation={[0, ry, 0]} scale={[esc * (1 - resp * 0.5 - jump * 0.12), esc * (1 + resp + jump * 0.25), esc * (1 - resp * 0.5 - jump * 0.12)]}>
    {!sentado && !cae && <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.02 - bob / esc, 0.02]}><planeGeometry args={[1.5, 1.15]} /><meshBasicMaterial map={sombraTx()} transparent opacity={0.9 - jump * 1.5} depthWrite={false} polygonOffset polygonOffsetFactor={-3} /></mesh>}
    <group rotation={caeEje === 'x' ? [caeR, 0, 0] : [0, 0, -caeR]}>
      {[-1, 1].map((s) => <group key={s} position={[s * 0.19, 0.5, 0]} rotation={[sentado ? -1.45 : (s < 0 ? legA : -legA), 0, 0]}>
        <RB a={[0.32, 0.5, 0.34]} p={[0, -0.25, 0]} c={col(c.pant)} />
        <RB a={[0.34, 0.11, 0.44]} p={[0, -0.47, 0.05]} c={col(c.zap)} r={0.04} />
      </group>)}
      {c.falda && <RB a={[0.92, 0.36, 0.54]} p={[0, 0.45, 0]} c={col(tono(c.camisa, -0.05))} r={0.06} />}
      <RB a={[0.8, 0.66, 0.44]} p={[0, 0.83, 0]} c={col(c.camisa)} r={0.07} />
      {!c.falda && c.pelo !== 'chef' && <><RB a={[0.36, 0.09, 0.05]} p={[0, 1.13, 0.215]} c={col(tono(c.camisa, 0.12))} r={0.02} /><RB a={[0.82, 0.08, 0.46]} p={[0, 0.53, 0]} c={col(tono(c.pant, -0.1))} r={0.03} /><B a={[0.11, 0.08, 0.02]} p={[0, 0.53, 0.235]} c="#E8C04A" sh={false} /></>}
      {c.falda && <><RB a={[0.84, 0.07, 0.48]} p={[0, 0.63, 0]} c={col(tono(c.camisa, -0.16))} r={0.03} />{[0.75, 0.88, 1.01].map((y) => <mesh key={y} position={[0, y, 0.225]}><sphereGeometry args={[0.026, 10, 8]} /><meshStandardMaterial color={col('#FFF4E0')} /></mesh>)}</>}
      {id === 'barre' && <><B a={[0.815, 0.09, 0.455]} p={[0, 0.88, 0]} c={col('#F4F06A')} sh={false} em="#3A3800" />{[-0.24, 0.24].map((x) => <B key={x} a={[0.1, 0.665, 0.455]} p={[x, 0.832, 0]} c={col('#F4F06A')} sh={false} em="#3A3800" />)}</>}
      {c.pelo === 'chef' && <B a={[0.5, 0.5, 0.02]} p={[0, 0.78, 0.225]} c="#FFFFFF" sh={false} />}
      {id === 'papa' && <B a={[0.3, 0.16, 0.02]} p={[0, 1.08, 0.225]} c={tono(c.camisa, -0.12)} sh={false} />}
      {[[-1, ax, az], [1, bx, bz]].map(([s, rx, rz]) => { const rxx = rx + (s < 0 ? armSw : -armSw); return <group key={s} position={[s * 0.51, 1.12, 0]} rotation={[rxx, 0, rz]}>
        <RB a={[0.22, 0.56, 0.24]} p={[0, -0.26, 0]} c={col(c.camisa)} />
        <RB a={[0.2, 0.15, 0.22]} p={[0, -0.6, 0]} c={col(c.piel)} r={0.04} />
        {s > 0 && item && <Item k={item} t={t} rx={rxx} />}
      </group>; })}
      <group position={[0, 1.52, 0]} rotation={[0, giro, tilt]}>
        <RB a={[0.7, 0.7, 0.7]} p={[0, 0, 0]} c={col(c.piel)} r={0.08} />
        <mesh position={[0, 0, 0.352]}><planeGeometry args={[0.66, 0.66]} /><meshStandardMaterial map={tex} transparent roughness={0.8} color={dim ? col('#FFFFFF') : '#FFFFFF'} polygonOffset polygonOffsetFactor={-2} /></mesh>
        <Pelo tipo={c.pelo} c={col(c.cPelo)} cG={c.cGorra} t={t} gorra={gorra} />
        {verdad && t >= tv && <Letrero txt={verdad} t={t} tv={tv} w={vAncho} />}
        {foco != null && <Foco i={foco} col={focoCol} esc={focoEsc} luzF={luzF} roto={roto} y={ALTO[id] || 0.44} />}
      </group>
    </group>
  </group>;
}

// ---------- partículas y utilería ----------
function Vapor({ t, n = 6, y0 = 0, esc = 1 }) {
  return <group>{Array.from({ length: n }).map((_, i) => { const u = (t * 0.6 + i / n) % 1; return <mesh key={i} position={[Math.sin(u * 6 + i) * 0.06 * esc, y0 + u * 0.7 * esc, 0]}>
    <sphereGeometry args={[(0.05 + u * 0.09) * esc, 10, 8]} /><meshStandardMaterial color="#FFFFFF" transparent opacity={0.55 * (1 - u)} depthWrite={false} /></mesh>; })}</group>;
}
function Hojas({ t, n = 14, t0 = 0 }) {
  return <group>{Array.from({ length: n }).map((_, i) => { const u = ((t - t0) * 0.7 + rnd(i)) % 1; return <mesh key={i} position={[-4 + u * 8, 0.6 + rnd(i * 3) * 2.5 + Math.sin(u * 12 + i) * 0.2, -0.5 + rnd(i * 7) * 2.5]} rotation={[u * 9 + i, u * 7, i]}>
    <planeGeometry args={[0.12, 0.08]} /><meshStandardMaterial color={['#E8A030', '#C9542E', '#8DBA3C'][i % 3]} side={THREE.DoubleSide} /></mesh>; })}</group>;
}
function Burbujas({ t, p, n = 8 }) {
  return <group position={p}>{Array.from({ length: n }).map((_, i) => { const u = (t * 0.5 + rnd(i)) % 1; return <mesh key={i} position={[(rnd(i * 5) - 0.5) * 0.6, u * 0.6, (rnd(i * 9) - 0.5) * 0.3]}>
    <sphereGeometry args={[0.03 + rnd(i) * 0.04, 10, 8]} /><meshStandardMaterial color="#FFFFFF" transparent opacity={0.7 * (1 - u)} roughness={0.2} /></mesh>; })}</group>;
}

// ---------- escenarios ----------
function Ventana({ p, w = 0.8, h = 1.0, noche, post = '#2E7D4F', abierta = 0.35 }) {
  return <group position={p}>
    <B a={[w + 0.14, h + 0.14, 0.1]} p={[0, 0, 0]} c="#F2EADB" />
    <mesh position={[0, 0, 0.055]}><planeGeometry args={[w, h]} /><meshStandardMaterial map={vidrio(noche)} roughness={0.3} emissive={noche ? '#000000' : '#223344'} /></mesh>
    <B a={[0.04, h, 0.04]} p={[0, 0, 0.07]} c="#F2EADB" /><B a={[w, 0.04, 0.04]} p={[0, 0.05, 0.07]} c="#F2EADB" />
    <B a={[w + 0.3, 0.08, 0.22]} p={[0, -h / 2 - 0.08, 0.08]} c="#E2D6C0" />
    {post && [-1, 1].map((s) => <group key={s} position={[s * (w / 2 + 0.07), 0, 0.06]} rotation={[0, s * abierta, 0]}><B a={[w / 2, h, 0.05]} p={[s * w / 4, 0, 0]} c={post} map={tablas(post)} /></group>)}
  </group>;
}
function Puerta({ p, c = '#7A4A26', w = 1.0, h = 1.9 }) {
  return <group position={p}>
    <B a={[w + 0.24, h + 0.14, 0.1]} p={[0, h / 2, 0]} map={piedra()} />
    <B a={[w, h, 0.08]} p={[0, h / 2, 0.04]} map={tablas(c)} />
    <mesh position={[w * 0.34, h * 0.5, 0.1]} castShadow><sphereGeometry args={[0.04, 10, 8]} /><meshStandardMaterial color="#E8C04A" metalness={0.4} roughness={0.3} /></mesh>
  </group>;
}
function Fachada({ x, w = 3, h = 4.4, col, z = -2.4, puerta = 0, cPuerta, ventanas = [-0.7, 0.7], post, cartel, noche }) {
  return <group position={[x, 0, z]}>
    <mesh position={[0, h / 2, 0]} receiveShadow castShadow><boxGeometry args={[w, h, 0.4]} /><meshStandardMaterial map={yeso(col)} roughness={0.95} /></mesh>
    <mesh position={[0, 0.42, 0.205]} receiveShadow><boxGeometry args={[w, 0.84, 0.03]} /><meshStandardMaterial map={piedra()} roughness={1} /></mesh>
    <B a={[w + 0.06, 0.14, 0.6]} p={[0, h + 0.07, 0.08]} c={tono(col, -0.18)} />
    <B a={[w, 0.08, 0.1]} p={[0, 2.35, 0.24]} c={tono(col, 0.08)} />
    {puerta !== null && puerta !== false && <Puerta p={[puerta, 0, 0.2]} c={cPuerta || '#7A4A26'} />}
    {ventanas.map((vx, i) => <Ventana key={i} p={[vx, 3.25, 0.22]} noche={noche} post={post || '#2E7D4F'} />)}
    {cartel && <group position={[cartel.x || 0, cartel.y || 2.65, 0.3]}><B a={[cartel.w || 2.2, 0.56, 0.08]} p={[0, 0, 0]} c={cartel.bg} />
      <mesh position={[0, 0, 0.045]}><planeGeometry args={[(cartel.w || 2.2) - 0.06, 0.5]} /><meshStandardMaterial map={letrero(cartel.txt, cartel.bg, cartel.fg)} roughness={0.7} /></mesh></group>}
  </group>;
}
function Maceta({ p, c = '#C8643C' }) {
  return <group position={p}><B a={[0.34, 0.3, 0.34]} p={[0, 0.15, 0]} c={c} /><mesh position={[0, 0.42, 0]} castShadow><sphereGeometry args={[0.24, 10, 8]} /><meshStandardMaterial color="#5FA04A" roughness={0.9} flatShading /></mesh>
    {[0, 1, 2].map((i) => <mesh key={i} position={[Math.cos(i * 2) * 0.15, 0.55, Math.sin(i * 2) * 0.15]}><sphereGeometry args={[0.05, 8, 6]} /><meshStandardMaterial color={['#F2546A', '#FFD23D', '#FFFFFF'][i]} /></mesh>)}</group>;
}
function Farol({ p }) {
  return <group position={p}><mesh position={[0, 1.3, 0]} castShadow><cylinderGeometry args={[0.04, 0.05, 2.6, 8]} /><meshStandardMaterial color="#2E2E34" /></mesh>
    <B a={[0.24, 0.32, 0.24]} p={[0, 2.7, 0]} c="#FFE7A0" em="#6A5520" /><B a={[0.32, 0.06, 0.32]} p={[0, 2.88, 0]} c="#2E2E34" /></group>;
}
const LuzDia = () => <>
  <hemisphereLight args={['#EAF4FF', '#C79C74', 1.2]} /><directionalLight position={[-5, 5, -6]} intensity={1.1} color="#BFE0FF" />
  <directionalLight position={[4.5, 8, 6]} intensity={2.4} color="#FFF0D8" castShadow shadow-mapSize={[2048, 2048]}
    shadow-camera-left={-7} shadow-camera-right={7} shadow-camera-top={7} shadow-camera-bottom={-3} shadow-camera-near={0.5} shadow-camera-far={30} shadow-bias={-0.0006} shadow-radius={5} />
</>;
function Calle({ t, tipo = 'plaza', viento = false }) {
  const gr = useMemo(() => adoquin(), []);
  return <group>
    <LuzDia />
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 2]} receiveShadow><planeGeometry args={[30, 16]} /><meshStandardMaterial map={gr} roughness={0.95} /></mesh>
    <B a={[30, 0.12, 0.5]} p={[0, 0.06, -1.95]} c="#BFB29C" />
    {tipo === 'plaza' && <>
      <Fachada x={-4.6} w={3.2} col="#E8C98E" puerta={0.4} ventanas={[-0.6, 0.8]} post="#2E7D4F" />
      <Fachada x={-1.4} w={3.2} col="#E7A27A" puerta={-0.5} cPuerta="#3E6E8E" ventanas={[-0.7, 0.8]} post="#3E6E8E" />
      <Fachada x={1.8} w={3.2} col="#F2DFA8" puerta={0.5} ventanas={[-0.8, 0.6]} post="#B3463A" />
      <Fachada x={5.0} w={3.2} col="#9FC8A8" puerta={-0.3} cPuerta="#6E4A2E" ventanas={[-0.6, 0.8]} post="#E8C04A" />
      <Maceta p={[-2.9, 0, -1.9]} /><Maceta p={[3.4, 0, -1.9]} c="#4A7AB8" /><Farol p={[0.2, 0, -1.6]} />
    </>}
    {tipo === 'panaderia' && <>
      <Fachada x={-3.3} w={3.2} col="#E7A27A" puerta={0} ventanas={[-0.7, 0.7]} />
      <Fachada x={0} w={3.6} col="#F2DFA8" puerta={null} ventanas={[]} post="#B3463A" cartel={{ txt: 'PANADERÍA', bg: '#B3463A', fg: '#FFF2C2', w: 2.6, y: 2.9 }} />
      <Fachada x={3.4} w={3.2} col="#9FC8A8" puerta={-0.3} ventanas={[-0.6, 0.8]} post="#E8C04A" />
      <Mostrador p={[0, 0, -1.25]} />
    </>}
    {tipo === 'banco' && <>
      <Fachada x={-3.4} w={3.2} col="#E8C98E" puerta={0.4} ventanas={[-0.6, 0.8]} />
      <Fachada x={0.2} w={4} col="#D8D2C4" puerta={1.1} cPuerta="#4A4A52" ventanas={[-1.2, 0, 1.2]} post="#4A5A7A" cartel={{ txt: 'BANCO', bg: '#2F4A7A', fg: '#FFFFFF', w: 2.0, x: -0.5 }} />
      <Fachada x={4.2} w={3.6} col="#E7A27A" puerta={-0.3} ventanas={[-0.6, 0.8]} />
      {[-1.8, -0.3, 1.2, 2.7].map((x, i) => <group key={i} position={[x, 0, -0.6]}><mesh position={[0, 0.45, 0]} castShadow><cylinderGeometry args={[0.05, 0.05, 0.9, 8]} /><meshStandardMaterial color="#C9A23A" metalness={0.5} roughness={0.3} /></mesh>
        <mesh position={[0, 0.06, 0]}><cylinderGeometry args={[0.16, 0.16, 0.12, 12]} /><meshStandardMaterial color="#C9A23A" metalness={0.5} /></mesh></group>)}
      {[-1.8, -0.3, 1.2].map((x, i) => <mesh key={'c' + i} position={[x + 0.75, 0.78, -0.6]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.025, 0.025, 1.5, 6]} /><meshStandardMaterial color="#B3263A" /></mesh>)}
    </>}
    {tipo === 'mercado' && <>
      <Fachada x={-3.3} w={3.2} col="#9FC8A8" puerta={0.4} ventanas={[-0.6, 0.8]} post="#E8C04A" />
      <Fachada x={0} w={3.6} col="#E8C98E" puerta={null} ventanas={[]} cartel={{ txt: 'MERCADO', bg: '#2E7D4F', fg: '#FFF2C2', w: 2.4, y: 3.3 }} />
      <Fachada x={3.4} w={3.2} col="#E7A27A" puerta={-0.3} ventanas={[-0.6, 0.8]} post="#3E6E8E" />
      <Puesto p={[-1.6, 0, -1.2]} /><Puesto p={[1.6, 0, -1.2]} c2="#2E7D4F" />
    </>}
    {viento && <Hojas t={t} />}
  </group>;
}
function Mostrador({ p }) {
  return <group position={p}>
    <RB a={[3.0, 1.0, 0.7]} p={[0, 0.5, 0]} c="#8A5A34" r={0.04} />
    <RB a={[3.1, 0.08, 0.78]} p={[0, 1.04, 0]} c="#E8D9BC" r={0.02} />
    {Array.from({ length: 9 }).map((_, i) => <mesh key={i} position={[-1.3 + i * 0.32, 1.16, (i % 2) * 0.15 - 0.08]} rotation={[0, 0, Math.PI / 2 + (rnd(i) - 0.5) * 0.4]} castShadow>
      <capsuleGeometry args={[0.07, 0.18, 4, 10]} /><meshStandardMaterial color={['#D9A050', '#C07A34', '#E6B868'][i % 3]} roughness={0.8} /></mesh>)}
    {[-1, 1].map((s) => <mesh key={s} position={[s * 1.25, 1.18, 0.15]} castShadow><sphereGeometry args={[0.13, 14, 10]} /><meshStandardMaterial color="#C98A44" /></mesh>)}
  </group>;
}
function Puesto({ p, c2 = '#E8452E' }) {
  const fr = ['#E8452E', '#F59A2A', '#FFD23D', '#7BC043', '#B3263A'];
  return <group position={p}>
    <RB a={[2.2, 0.9, 0.9]} p={[0, 0.45, 0]} c="#B07A48" r={0.03} />
    {[-0.75, 0, 0.75].map((x, k) => <group key={k}><B a={[0.62, 0.18, 0.7]} p={[x, 0.99, 0]} c="#D9B27A" />
      {Array.from({ length: 6 }).map((_, i) => <mesh key={i} position={[x - 0.2 + (i % 3) * 0.2, 1.13, -0.17 + Math.floor(i / 3) * 0.3]} castShadow><sphereGeometry args={[0.1, 12, 10]} /><meshStandardMaterial color={fr[(k * 2 + i) % 5]} roughness={0.6} /></mesh>)}</group>)}
    {[-1.05, 1.05].map((x) => <mesh key={x} position={[x, 1.2, 0.4]} castShadow><cylinderGeometry args={[0.04, 0.04, 2.4, 8]} /><meshStandardMaterial color="#6A4426" /></mesh>)}
    <mesh position={[0, 2.35, 0.25]} rotation={[0.35, 0, 0]} castShadow><boxGeometry args={[2.4, 0.04, 1.0]} /><meshStandardMaterial map={rayas(c2, '#FFFFFF')} /></mesh>
  </group>;
}

// interior de la casa
function Casa({ t, noche = false, cuarto = 'sala', osc = false }) {
  const piso = damero('#9A6A44', '#B5845A');
  const pared = ({ pieza: '#8FC3E0', comedor: '#A9CF9A', cocina: '#F1D79A', sala2: '#B9A5DC' })[cuarto] || '#EFA889';
  return <group>
    <hemisphereLight args={[noche ? '#9AA8E0' : '#FFF2E0', '#8A5A3A', osc ? 0.42 : noche ? 0.55 : 1.0]} />
    <pointLight position={[0, 2.7, 0.4]} intensity={osc ? 0.22 : noche ? 1.6 : 0.8} decay={0} distance={0} color={osc ? '#7F95FF' : '#FFD9A0'} />
    <directionalLight position={[2, 6, 4]} intensity={osc ? 0.5 : noche ? 0.9 : 1.2} color={osc ? '#8EA2FF' : noche ? '#FFD9A0' : '#FFF4E4'} castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-5} shadow-camera-right={5} shadow-camera-top={5} shadow-camera-bottom={-2} shadow-bias={-0.0008} shadow-radius={4} />
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 1]} receiveShadow><planeGeometry args={[14, 12]} /><meshStandardMaterial map={piso} roughness={0.8} /></mesh>
    <directionalLight position={[-4, 4, -5]} intensity={osc ? 0.5 : 0.8} color={osc ? '#7F9BFF' : '#FFE6C0'} />
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.012, 0]} receiveShadow><circleGeometry args={[2.1, 48]} /><meshStandardMaterial color="#C7564A" roughness={1} /></mesh><mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.02, 0]} receiveShadow><ringGeometry args={[1.62, 1.8, 48]} /><meshStandardMaterial color="#FFE3A8" roughness={1} /></mesh>
    <group position={[-2.75, 0, -1.75]}><RB a={[0.46, 0.42, 0.46]} p={[0, 0.21, 0]} c="#E8DCC4" r={0.05} />{[0, 1, 2, 3, 4, 5].map((i) => <mesh key={i} position={[Math.cos(i * 1.05) * 0.2, 0.85 + (i % 2) * 0.16, Math.sin(i * 1.05) * 0.2]} rotation={[Math.sin(i * 1.05) * 0.5, 0, -Math.cos(i * 1.05) * 0.5]} scale={[0.6, 1.7, 0.28]} castShadow><sphereGeometry args={[0.24, 12, 10]} /><meshStandardMaterial color={i % 2 ? '#4E9A4A' : '#62B058'} /></mesh>)}</group>
    <mesh position={[0, 2, -2.4]} receiveShadow><boxGeometry args={[14, 4.2, 0.2]} /><meshStandardMaterial map={yeso(pared)} roughness={0.95} /></mesh>
    <B a={[14, 0.9, 0.06]} p={[0, 0.45, -2.28]} c={tono(pared, -0.16)} />
    <B a={[14, 0.08, 0.1]} p={[0, 0.92, -2.26]} c="#F6E9D8" />
    <mesh position={[-3.6, 2, 0]} rotation={[0, Math.PI / 2, 0]} receiveShadow><boxGeometry args={[8, 4.2, 0.2]} /><meshStandardMaterial map={yeso(tono(pared, -0.04))} roughness={0.95} /></mesh>
    <Ventana p={[1.7, 2.1, -2.27]} w={1.2} h={1.3} noche={noche} post={null} />
    {[[-1.6, 2.2, 0], [-0.4, 2.5, 1]].map(([x, y, k]) => <group key={k} position={[x, y, -2.27]}><B a={[0.8, 0.64, 0.06]} p={[0, 0, 0]} c="#8A5A34" />
      <mesh position={[0, 0, 0.035]}><planeGeometry args={[0.68, 0.52]} /><meshStandardMaterial map={cuadroArte(k)} /></mesh></group>)}
    <group position={[0, 3.0, 0.4]}><mesh position={[0, 0.5, 0]}><cylinderGeometry args={[0.01, 0.01, 1, 4]} /><meshStandardMaterial color="#222" /></mesh>
      <mesh><coneGeometry args={[0.32, 0.26, 16, 1, true]} /><meshStandardMaterial color="#F2C14E" side={THREE.DoubleSide} emissive="#6A4A10" /></mesh></group>
  </group>;
}
function Mesa({ p, platos = true }) {
  return <group position={p}>
    <RB a={[2.0, 0.1, 1.1]} p={[0, 0.8, 0]} c="#8A5A34" r={0.03} />
    <mesh position={[0, 0.857, 0]} rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[1.7, 0.9]} /><meshStandardMaterial map={damero('#E8453A', '#FFF4EA')} /></mesh>
    {[[-0.9, -0.45], [0.9, -0.45], [-0.9, 0.45], [0.9, 0.45]].map(([x, z], i) => <B key={i} a={[0.1, 0.78, 0.1]} p={[x, 0.39, z]} c="#6A4426" />)}
    {platos && [[-0.55, 0.22], [0.55, 0.22], [0, -0.25], [-0.55, -0.25], [0.55, -0.25]].map(([x, z], i) => <group key={i} position={[x, 0.87, z]}>
      <mesh castShadow><cylinderGeometry args={[0.16, 0.13, 0.03, 20]} /><meshStandardMaterial color="#FFFFFF" roughness={0.4} /></mesh>
      <mesh position={[0, 0.04, 0]}><sphereGeometry args={[0.08, 10, 8]} /><meshStandardMaterial color={['#E8A030', '#7BC043', '#C9542E'][i % 3]} /></mesh></group>)}
  </group>;
}
const Silla = ({ p, ry = 0 }) => <group position={p} rotation={[0, ry, 0]}><RB a={[0.6, 0.08, 0.55]} p={[0, 0.5, 0]} c="#A8743F" r={0.02} /><RB a={[0.6, 0.7, 0.08]} p={[0, 0.9, -0.26]} c="#A8743F" r={0.02} />
  {[[-0.25, -0.22], [0.25, -0.22], [-0.25, 0.22], [0.25, 0.22]].map(([x, z], i) => <B key={i} a={[0.06, 0.5, 0.06]} p={[x, 0.25, z]} c="#7A4E28" />)}</group>;
const Sofa = ({ p, ry = 0, c = '#4F78C9' }) => <group position={p} rotation={[0, ry, 0]}>
  <RB a={[2.4, 0.45, 0.9]} p={[0, 0.3, 0]} c={c} r={0.08} /><RB a={[2.4, 0.75, 0.28]} p={[0, 0.75, -0.38]} c={tono(c, -0.06)} r={0.1} />
  {[-1.2, 1.2].map((x) => <RB key={x} a={[0.26, 0.62, 0.9]} p={[x, 0.42, 0]} c={tono(c, -0.08)} r={0.08} />)}
  {[-0.55, 0.55].map((x) => <RB key={'c' + x} a={[1.04, 0.16, 0.7]} p={[x, 0.6, 0.06]} c={tono(c, 0.06)} r={0.07} />)}
</group>;
function Tele({ p, ry = 0, t, on = true }) {
  const cs = ['#5FC6F0', '#F2B630', '#7BC043', '#F25A6A'];
  return <group position={p} rotation={[0, ry, 0]}>
    <RB a={[1.6, 0.6, 0.5]} p={[0, 0.3, 0]} c="#6A4426" r={0.03} />
    <RB a={[1.4, 0.82, 0.1]} p={[0, 1.08, 0]} c="#24242A" r={0.03} />
    <mesh position={[0, 1.08, 0.055]}><planeGeometry args={[1.28, 0.7]} /><meshStandardMaterial color={on ? cs[Math.floor(t * 1.5) % 4] : '#101014'} emissive={on ? cs[Math.floor(t * 1.5) % 4] : '#000'} emissiveIntensity={0.6} /></mesh>
  </group>;
}
function Cama({ p, ry = 0, u = 1 }) {
  return <group position={p} rotation={[0, ry, 0]}>
    <RB a={[1.4, 0.4, 2.2]} p={[0, 0.2, 0]} c="#8A5A34" r={0.04} /><RB a={[1.4, 1.0, 0.12]} p={[0, 0.5, -1.06]} c="#7A4E28" r={0.04} />
    <RB a={[1.3, 0.2, 2.0]} p={[0, 0.5, 0]} c="#FFFFFF" r={0.06} />
    <RB a={[0.9, 0.14, 0.4]} p={[0, 0.66, -0.75]} c="#F6F0E4" r={0.07} />
    <group position={[0, 0.62, 0.2]} rotation={[0, 0, (1 - u) * 0.25]} scale={[1, 1 + (1 - u) * 1.5, 1]}>
      <RB a={[1.36, 0.06 + (1 - u) * 0.1, 1.5]} p={[0, 0, 0]} c="#F2B630" r={0.03} />
      <mesh position={[0, 0.036 + (1 - u) * 0.05, 0]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[1.3, 1.44]} /><meshStandardMaterial map={rayas('#F2B630', '#F6D36A', 6)} /></mesh>
    </group>
  </group>;
}
function Cocina({ p, t, vapor = true }) {
  return <group position={p}>
    <RB a={[3.2, 0.9, 0.7]} p={[0, 0.45, 0]} c="#6FB7A0" r={0.03} /><RB a={[3.3, 0.08, 0.76]} p={[0, 0.94, 0]} c="#F0E8DA" r={0.02} />
    {[-1.2, -0.4, 0.4, 1.2].map((x) => <group key={x}><B a={[0.74, 0.7, 0.02]} p={[x, 0.45, 0.36]} c="#7CC4AC" /><B a={[0.16, 0.04, 0.04]} p={[x, 0.72, 0.38]} c="#E8E2D4" /></group>)}
    <B a={[0.9, 0.04, 0.6]} p={[0.8, 0.99, 0]} c="#2A2A30" />
    {[[0.6, -0.12], [1.0, 0.12]].map(([x, z], i) => <mesh key={i} position={[x, 1.015, z]} rotation={[-Math.PI / 2, 0, 0]}><ringGeometry args={[0.07, 0.11, 16]} /><meshStandardMaterial color="#555" /></mesh>)}
    <group position={[0.7, 1.02, -0.08]}>
      <mesh position={[0, 0.14, 0]} castShadow><cylinderGeometry args={[0.15, 0.18, 0.28, 18]} /><meshStandardMaterial color="#E8453A" roughness={0.35} metalness={0.2} /></mesh>
      <mesh position={[0, 0.3, 0]}><sphereGeometry args={[0.06, 10, 8]} /><meshStandardMaterial color="#2A2A30" /></mesh>
      <mesh position={[0.2, 0.2, 0]} rotation={[0, 0, -0.9]}><cylinderGeometry args={[0.025, 0.04, 0.22, 8]} /><meshStandardMaterial color="#E8453A" /></mesh>
      {vapor && <group position={[0.3, 0.3, 0]}><Vapor t={t} n={7} y0={0} esc={0.9} /></group>}
    </group>
    <RB a={[3.2, 0.8, 0.4]} p={[0, 2.3, -0.15]} c="#6FB7A0" r={0.03} />
    <B a={[0.6, 0.12, 0.5]} p={[-0.9, 0.93, 0]} c="#C8CED6" rough={0.3} />
    <mesh position={[-0.9, 1.15, -0.24]} castShadow><cylinderGeometry args={[0.025, 0.025, 0.4, 8]} /><meshStandardMaterial color="#C8CED6" metalness={0.6} roughness={0.25} /></mesh>
  </group>;
}

function Pan({ p, s = 1, k = 'entero' }) {
  const M = <meshStandardMaterial color="#D9963E" roughness={0.75} />;
  if (k === 'entero') return <group position={p} scale={s}><mesh rotation={[0, 0, Math.PI / 2]} castShadow><capsuleGeometry args={[0.13, 0.36, 6, 16]} />{M}</mesh>
    {[-0.16, 0, 0.16].map((x) => <mesh key={x} position={[x, 0.115, 0]} rotation={[0, 0.5, 0]}><boxGeometry args={[0.035, 0.03, 0.17]} /><meshStandardMaterial color="#F5DDA6" /></mesh>)}</group>;
  return <group position={p} scale={s}><mesh castShadow><sphereGeometry args={[0.13, 14, 10]} />{M}</mesh><mesh position={[0, 0, 0.07]}><sphereGeometry args={[0.105, 14, 10]} /><meshStandardMaterial color="#FBEBC6" /></mesh></group>;
}
const Plato = ({ p }) => <mesh position={p} castShadow receiveShadow><cylinderGeometry args={[0.3, 0.22, 0.04, 28]} /><meshStandardMaterial color="#FFFFFF" roughness={0.4} /></mesh>;
const Florero = ({ p }) => <group position={p}>{[[0, 0, 0.3, 0.2], [0.28, 0.1, 1.2, 0.16], [-0.26, 0.12, 2.2, 0.15], [0.1, 0.3, 0.8, 0.12], [-0.12, -0.2, 2.8, 0.13]].map(([x, z, r, s], i) => <B key={i} a={[s, 0.04, s * 1.2]} p={[x, 0.05, z]} rot={[0.3 * (i % 2), r, 0.2]} c="#3E8FC9" />)}
  {[0, 1, 2].map((i) => <group key={'f' + i} position={[-0.2 + i * 0.22, 0.06, 0.3 - i * 0.12]} rotation={[0, i, 0]}><B a={[0.3, 0.025, 0.025]} p={[0, 0, 0]} c="#4E9A3E" /><mesh position={[0.18, 0.03, 0]}><sphereGeometry args={[0.07, 10, 8]} /><meshStandardMaterial color={['#F2546A', '#FFD23D', '#FFFFFF'][i]} /></mesh></group>)}</group>;

// ---------- utilería y escenarios v2 ----------
const ESC = (t, t0, a, b, d = 9) => (t < t0 ? a : a + (b - a) * sp(t, t0, { damping: d, stiffness: 170 }));
const sombraTx = () => lienzo('sombra', 128, 128, (x) => { x.clearRect(0, 0, 128, 128); const g = x.createRadialGradient(64, 64, 4, 64, 64, 63); g.addColorStop(0, 'rgba(20,8,30,0.62)'); g.addColorStop(0.5, 'rgba(20,8,30,0.3)'); g.addColorStop(1, 'rgba(20,8,30,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); });
const Nube = ({ p, s = 1 }) => <group position={p} scale={s}>{[[0, 0, 0.6], [0.6, -0.1, 0.45], [-0.6, -0.08, 0.48], [0.25, 0.3, 0.45]].map(([x, y, r], i) => <mesh key={i} position={[x, y, 0]}><sphereGeometry args={[r, 16, 12]} /><meshBasicMaterial color="#FFFFFF" /></mesh>)}</group>;
const Arbolito = ({ p, s = 1 }) => <group position={p} scale={s}><mesh position={[0, 0.6, 0]} castShadow><cylinderGeometry args={[0.13, 0.17, 1.2, 10]} /><meshStandardMaterial color="#8A5A34" /></mesh>
  {[[0, 1.6, 0, 0.75], [0.45, 1.35, 0.1, 0.5], [-0.45, 1.4, 0, 0.52], [0.05, 2.15, 0, 0.52]].map(([x, y, z, r], i) => <RB key={i} a={[r * 1.7, r * 1.5, r * 1.6]} p={[x, y, z]} c={['#5FAE4A', '#6FBE55', '#529E42', '#7BCB5E'][i]} r={0.12} />)}</group>;
const Globo = ({ p, c, t, k = 0 }) => <group position={[p[0] + Math.sin(t * 1.4 + k) * 0.05, p[1] + Math.sin(t * 1.9 + k * 2) * 0.05, p[2]]}><mesh scale={[1, 1.18, 1]} castShadow><sphereGeometry args={[0.24, 20, 16]} /><meshStandardMaterial color={c} roughness={0.25} /></mesh>
  <mesh position={[-0.08, 0.1, 0.19]}><sphereGeometry args={[0.035, 8, 6]} /><meshBasicMaterial color="#FFFFFF" /></mesh><mesh position={[0, -0.75, 0]}><cylinderGeometry args={[0.006, 0.006, 1, 4]} /><meshBasicMaterial color="#F4F4F4" /></mesh></group>;
const COLS = ['#F2546A', '#FFD23D', '#3FA9E0', '#7BC043', '#F59A2A', '#B06BE0'];
const Papel = ({ y = 3, z = 0, x0 = -4, x1 = 4, n = 15, t }) => <group>{Array.from({ length: n }).map((_, i) => { const u = i / (n - 1); const yy = y - Math.sin(u * Math.PI) * 0.45; return <mesh key={i} position={[x0 + (x1 - x0) * u, yy - 0.17, z]} rotation={[Math.sin(t * 2.4 + i) * 0.18, 0, 0]}><planeGeometry args={[(x1 - x0) / n * 0.82, 0.36]} /><meshStandardMaterial color={COLS[i % 6]} side={THREE.DoubleSide} roughness={0.9} /></mesh>; })}</group>;
const Luces = ({ y = 3, z = 0, x0 = -4, x1 = 4, n = 13, t, caida = 0.5 }) => <group>{Array.from({ length: n }).map((_, i) => { const u = i / (n - 1); const b = 0.65 + 0.35 * Math.sin(t * 4 + i * 2.1); return <group key={i} position={[x0 + (x1 - x0) * u, y - Math.sin(u * Math.PI) * caida, z]}>
  <mesh><sphereGeometry args={[0.055, 10, 8]} /><meshStandardMaterial color={COLS[i % 6]} emissive={COLS[i % 6]} emissiveIntensity={b} /></mesh>
  <mesh><planeGeometry args={[0.42, 0.42]} /><meshBasicMaterial map={halo()} color={COLS[i % 6]} transparent opacity={0.5 * b} depthWrite={false} blending={THREE.AdditiveBlending} /></mesh></group>; })}</group>;
const Lupa = ({ p, r = [0, 0, 0] }) => <group position={p} rotation={r}><mesh><torusGeometry args={[0.2, 0.03, 10, 24]} /><meshStandardMaterial color="#3A3A44" /></mesh><mesh><circleGeometry args={[0.19, 24]} /><meshStandardMaterial color="#CDEBFF" transparent opacity={0.4} /></mesh><mesh position={[0, -0.38, 0]}><cylinderGeometry args={[0.035, 0.045, 0.36, 10]} /><meshStandardMaterial color="#8A4B2A" /></mesh></group>;
const Escoba = ({ p, r = [0, 0, 0] }) => <group position={p} rotation={r}><mesh position={[0, 0.95, 0]} castShadow><cylinderGeometry args={[0.03, 0.03, 1.6, 8]} /><meshStandardMaterial color="#C98A3A" /></mesh><B a={[0.5, 0.24, 0.14]} p={[0, 0.12, 0]} c="#E8C25A" /><B a={[0.4, 0.07, 0.15]} p={[0, 0.25, 0]} c="#D8434F" /></group>;
const pizarra = () => lienzo('pizarra', 1024, 512, (x, w, h) => { x.fillStyle = '#2F6B52'; x.fillRect(0, 0, w, h); x.fillStyle = 'rgba(255,255,255,0.05)'; for (let i = 0; i < 40; i++) x.fillRect(rnd(i) * w, rnd(i * 3) * h, 180, 14); x.fillStyle = '#F4F4EC'; x.font = '150px Lilita'; x.textAlign = 'center'; x.fillText('2 + 2 = 4', w / 2, 200); x.font = '90px Lilita'; x.fillStyle = '#FFE27A'; x.fillText('A  B  C  D  E', w / 2, 390); });
function Aula() {
  return <group><hemisphereLight args={['#FFF6E4', '#8A6A4A', 1.05]} /><directionalLight position={[3, 6, 5]} intensity={1.7} color="#FFF1D8" castShadow shadow-mapSize={[1024, 1024]} shadow-camera-left={-5} shadow-camera-right={5} shadow-camera-top={5} shadow-camera-bottom={-2} shadow-bias={-0.0008} shadow-radius={5} />
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 1]} receiveShadow><planeGeometry args={[14, 12]} /><meshStandardMaterial map={tablas('#C98F5A')} roughness={0.8} /></mesh>
    <mesh position={[0, 2, -2.4]} receiveShadow><boxGeometry args={[14, 4.6, 0.2]} /><meshStandardMaterial map={yeso('#F4DC94')} /></mesh><B a={[14, 0.9, 0.06]} p={[0, 0.45, -2.28]} c="#5FA8C9" /><B a={[14, 0.08, 0.1]} p={[0, 0.92, -2.26]} c="#FFFFFF" />
    <RB a={[3.5, 1.75, 0.1]} p={[0, 2.15, -2.24]} c="#9A6434" r={0.03} /><mesh position={[0, 2.15, -2.18]}><planeGeometry args={[3.3, 1.55]} /><meshStandardMaterial map={pizarra()} roughness={0.95} /></mesh>
    {[-2.6, 2.6].map((x, i) => <group key={i}><Ventana p={[x, 2.3, -2.27]} w={0.95} h={1.2} post={null} /></group>)}
    <Papel y={3.75} z={-2.1} x0={-3} x1={3} t={0} /></group>;
}
function PatioEscuela({ t, fiesta = true }) {
  return <group><LuzDia /><mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]} receiveShadow><planeGeometry args={[60, 50]} /><meshStandardMaterial color="#8CCB62" roughness={1} /></mesh>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.012, 2.2]} receiveShadow><planeGeometry args={[7.4, 9]} /><meshStandardMaterial map={adoquin()} roughness={0.95} /></mesh>
    <Fachada x={0} w={6.4} h={3.6} col="#F6D27A" puerta={0} cPuerta="#2F6FB0" ventanas={[-2.4, -1.1, 1.1, 2.4]} post="#2F6FB0" />
    <group position={[0, 4.0, -2.3]}><B a={[3.2, 0.9, 0.3]} p={[0, 0, 0]} c="#C7473B" /><mesh position={[0, 0, 0.16]}><planeGeometry args={[3.0, 0.76]} /><meshStandardMaterial map={letrero('ESCUELA', '#C7473B', '#FFF2C2')} /></mesh></group>
    {[-2.2, 2.2].map((x) => <group key={x} position={[x, 0, -2.16]}><B a={[0.9, 0.7, 0.05]} p={[0, 1.55, 0]} c="#FFFFFF" /><mesh position={[0, 1.55, 0.03]}><planeGeometry args={[0.8, 0.6]} /><meshStandardMaterial map={vidrio(false)} /></mesh></group>)}
    <Arbolito p={[-4.6, 0, -2.2]} s={1.3} /><Arbolito p={[4.7, 0, -2.0]} s={1.45} /><Arbolito p={[-6.4, 0, -3.6]} s={1.6} /><Arbolito p={[6.7, 0, -3.8]} s={1.5} />
    <Nube p={[-3.4, 7.6, -9]} s={1.3} /><Nube p={[3.8, 9.4, -10]} s={1.6} /><Nube p={[0.5, 12.2, -11]} s={1.5} />
    {fiesta && <><Papel y={3.35} z={0.2} x0={-3.2} x1={3.2} t={t} />{[[-1.75, 2.2, -1.5], [-2.1, 2.0, -1.4], [1.75, 2.2, -1.5], [2.15, 2.02, -1.4]].map((p, i) => <Globo key={i} p={p} c={COLS[i]} t={t} k={i} />)}</>}
  </group>;
}
function Boda({ t }) {
  return <group><hemisphereLight args={['#C9B8FF', '#7A4A5A', 0.75]} /><pointLight position={[0, 3.4, 1.5]} intensity={1.4} decay={0} color="#FFD9A0" /><directionalLight position={[3, 6, 5]} intensity={1.15} color="#FFE0B0" castShadow shadow-mapSize={[1024, 1024]} shadow-camera-left={-5} shadow-camera-right={5} shadow-camera-top={5} shadow-camera-bottom={-2} shadow-bias={-0.0008} shadow-radius={5} />
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 1]} receiveShadow><planeGeometry args={[16, 12]} /><meshStandardMaterial map={damero('#5A3F8A', '#6D50A2')} roughness={0.45} /></mesh>
    <mesh position={[0, 2.2, -2.6]}><boxGeometry args={[16, 5, 0.2]} /><meshStandardMaterial map={yeso('#3C2F6E')} /></mesh>
    {[-3, -1.8, 1.8, 3].map((x) => <RB key={x} a={[0.8, 4.4, 0.12]} p={[x, 2.2, -2.42]} c="#E88AB0" r={0.05} />)}
    <Luces y={3.5} z={-2.1} t={t} n={15} /><Luces y={3.9} z={-0.6} t={t + 1} n={13} caida={0.8} />
    <group position={[-1.75, 0, -1.7]}><RB a={[1.1, 0.85, 0.8]} p={[0, 0.42, 0]} c="#FFFFFF" r={0.05} />{[[0.36, 1.0], [0.27, 1.25], [0.18, 1.5]].map(([r, y], i) => <mesh key={i} position={[0, y, 0]} castShadow><cylinderGeometry args={[r, r, 0.25, 24]} /><meshStandardMaterial color={i % 2 ? '#FFC7DA' : '#FFF6EC'} /></mesh>)}</group></group>;
}
const Gato = ({ p, c = '#F0A040', t, k = 0, s = 1, ry = 0 }) => { const cola = Math.sin(t * 3 + k) * 0.4; return <group position={p} scale={s} rotation={[0, ry, 0]}>
  <RB a={[0.3, 0.36, 0.3]} p={[0, 0.18, 0]} c={c} r={0.06} /><RB a={[0.4, 0.34, 0.34]} p={[0, 0.5, 0.05]} c={c} r={0.06} />
  {[-1, 1].map((q) => <group key={q}><mesh position={[q * 0.13, 0.72, 0.05]} rotation={[0, Math.PI / 4, 0]} castShadow><coneGeometry args={[0.09, 0.16, 4]} /><meshStandardMaterial color={c} /></mesh><mesh position={[q * 0.1, 0.53, 0.225]} scale={[1, ((t + k) % 2.7) < 0.12 ? 0.15 : 1, 0.3]}><sphereGeometry args={[0.045, 12, 10]} /><meshStandardMaterial color={KK} /></mesh><RB a={[0.1, 0.09, 0.14]} p={[q * 0.09, 0.045, 0.14]} c="#FFF4E0" r={0.03} /></group>)}
  <mesh position={[0, 0.45, 0.23]}><sphereGeometry args={[0.025, 8, 6]} /><meshStandardMaterial color="#F07888" /></mesh>
  <mesh position={[0.05 + cola * 0.25, 0.4, -0.22]} rotation={[0, 0, -cola]} castShadow><capsuleGeometry args={[0.035, 0.38, 4, 8]} /><meshStandardMaterial color={c} /></mesh></group>; };
const AlturaPino = [[0.95, 0.55], [0.76, 1.05], [0.56, 1.52], [0.36, 1.95]];
const Pino = ({ p, s = 1, t }) => <group position={p} scale={s}><mesh position={[0, 0.15, 0]}><cylinderGeometry args={[0.13, 0.13, 0.4, 10]} /><meshStandardMaterial color="#7A4E28" /></mesh>
  {AlturaPino.map(([r, y], i) => <mesh key={i} position={[0, y, 0]} castShadow><coneGeometry args={[r, 0.8, 8]} /><meshStandardMaterial color={i % 2 ? '#2F8A4E' : '#277A44'} roughness={0.9} flatShading /></mesh>)}
  {Array.from({ length: 20 }).map((_, i) => { const y = 0.42 + (i / 20) * 1.75, r = 0.93 * (1 - (y - 0.3) / 2.25), a = i * 2.4; const b = 0.5 + 0.5 * Math.sin(t * 4 + i * 1.7); return <mesh key={'l' + i} position={[Math.cos(a) * r, y, Math.sin(a) * r]}><sphereGeometry args={[0.055, 10, 8]} /><meshStandardMaterial color={COLS[i % 6]} emissive={COLS[i % 6]} emissiveIntensity={b * 0.9} /></mesh>; })}
  <mesh position={[0, 2.42, 0]} rotation={[0, t * 0.6, 0]}><octahedronGeometry args={[0.17]} /><meshStandardMaterial color="#FFD23D" emissive="#FFC020" emissiveIntensity={0.8} /></mesh><mesh position={[0, 2.42, 0.05]}><planeGeometry args={[0.95, 0.95]} /><meshBasicMaterial map={halo()} color="#FFE08A" transparent opacity={0.6} depthWrite={false} blending={THREE.AdditiveBlending} /></mesh>
  {[[-0.5, 0.55, '#D8434F', '#FFD23D'], [0.5, 0.62, '#3FA9E0', '#FFFFFF'], [0.02, 0.85, '#7BC043', '#D8434F']].map(([x, z, a, b], i) => <group key={'r' + i} position={[x, 0.16, z]}><RB a={[0.38, 0.32, 0.36]} p={[0, 0, 0]} c={a} r={0.03} /><B a={[0.07, 0.33, 0.37]} p={[0, 0.002, 0]} c={b} /><B a={[0.39, 0.33, 0.07]} p={[0, 0.002, 0]} c={b} /></group>)}</group>;
const retrato = () => lienzo('retrato', 512, 512, (x) => { const c2 = document.createElement('canvas'); c2.width = c2.height = 512; dibujaCara(c2.getContext('2d'), { exp: 'feliz', boca: 'sonrisa', t: 0, mx: 0, my: 0, piel: '#DDA67C', bigote: '#F2F0EA', lentes: true });
  x.fillStyle = '#9CC7B8'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#7A5A3A'; rr(x, 90, 400, 332, 200, 30); x.fill(); x.fillStyle = '#DDA67C'; rr(x, 116, 130, 280, 280, 30); x.fill(); x.drawImage(c2, 116, 120, 280, 280); x.fillStyle = '#6A4A34'; rr(x, 104, 88, 304, 84, 30); x.fill(); rr(x, 90, 150, 332, 28, 12); x.fill(); });
const Retrato = ({ p, s = 1 }) => <group position={p} scale={s}><RB a={[0.9, 0.9, 0.08]} p={[0, 0, 0]} c="#C99A3A" r={0.03} /><mesh position={[0, 0, 0.045]}><planeGeometry args={[0.76, 0.76]} /><meshStandardMaterial map={retrato()} /></mesh></group>;
const Mecedora = ({ p, ry = 0, a = 0, boina = true }) => <group position={p} rotation={[0, ry, 0]}><group rotation={[a, 0, 0]}>
  <RB a={[0.85, 0.09, 0.75]} p={[0, 0.5, 0]} c="#9A5E30" r={0.03} /><RB a={[0.72, 0.12, 0.62]} p={[0, 0.59, 0.02]} c="#B3463A" r={0.05} />
  {[-0.32, -0.11, 0.11, 0.32].map((x) => <RB key={x} a={[0.11, 0.95, 0.06]} p={[x, 1.02, -0.36]} c="#A86A38" r={0.02} />)}<RB a={[0.88, 0.16, 0.08]} p={[0, 1.5, -0.37]} c="#8A5028" r={0.03} />
  {[-0.4, 0.4].map((x) => <group key={x}><RB a={[0.09, 0.07, 0.72]} p={[x, 0.86, 0]} c="#8A5028" r={0.02} /><B a={[0.06, 0.4, 0.06]} p={[x, 0.68, 0.3]} c="#8A5028" /><B a={[0.07, 0.42, 0.07]} p={[x, 0.27, 0.25]} c="#8A5028" /><B a={[0.07, 0.42, 0.07]} p={[x, 0.27, -0.25]} c="#8A5028" />
    {[-0.44, -0.15, 0.15, 0.44].map((z, i) => <B key={i} a={[0.08, 0.07, 0.33]} p={[x, 0.05 + z * z * 0.32, z]} rot={[-z * 0.6, 0, 0]} c="#7A4220" />)}</group>)}
  {boina && <group position={[0, 0.72, 0.05]}><RB a={[0.5, 0.17, 0.5]} p={[0, 0.03, 0]} c="#6A4A34" r={0.08} /><RB a={[0.42, 0.05, 0.22]} p={[0, -0.03, 0.31]} c="#5A3E2A" r={0.02} /></group>}</group></group>;
const Reloj = ({ p, s = 1, h = 12, m = 0 }) => <group position={p} scale={s}><mesh rotation={[Math.PI / 2, 0, 0]} castShadow><cylinderGeometry args={[0.5, 0.5, 0.12, 36]} /><meshStandardMaterial color="#8A5028" /></mesh><mesh position={[0, 0, 0.065]}><circleGeometry args={[0.42, 36]} /><meshStandardMaterial color="#FFF8E8" /></mesh>
  {Array.from({ length: 12 }).map((_, i) => <mesh key={i} position={[Math.sin(i * Math.PI / 6) * 0.35, Math.cos(i * Math.PI / 6) * 0.35, 0.072]} rotation={[0, 0, -i * Math.PI / 6]}><planeGeometry args={[0.025, i % 3 ? 0.05 : 0.09]} /><meshBasicMaterial color={KK} /></mesh>)}
  {[[(h + m / 60) * Math.PI / 6, 0.2, 0.04], [m * Math.PI / 30, 0.3, 0.028]].map(([a, l, w], i) => <mesh key={'m' + i} position={[Math.sin(a) * l / 2, Math.cos(a) * l / 2, 0.08 + i * 0.004]} rotation={[0, 0, -a]}><planeGeometry args={[w, l]} /><meshBasicMaterial color={i ? '#C7473B' : KK} /></mesh>)}</group>;
const Oro = ({ p, s = 1, k = 1, f = 0.3 }) => <group position={p}>
  <mesh renderOrder={1}><planeGeometry args={[3.6 * s, 4.0 * s]} /><meshBasicMaterial map={halo()} color="#FFC94A" transparent opacity={0.95 * k} depthWrite={false} blending={THREE.AdditiveBlending} toneMapped={false} /></mesh>
  <mesh position={[0, 0, 1.0]} renderOrder={7}><planeGeometry args={[2.5 * s, 2.9 * s]} /><meshBasicMaterial map={halo()} color="#FFB52E" transparent opacity={f * k} depthWrite={false} depthTest={false} blending={THREE.AdditiveBlending} toneMapped={false} /></mesh>
  <pointLight position={[0, 0.9, 1.9]} intensity={2.4 * k} distance={5} decay={1.3} color="#FFD27A" /></group>;
function Navidad({ t, cuarto = 'comedor', osc = false }) {
  return <group><Casa t={t} noche osc={osc} cuarto={cuarto} /><Luces y={3.55} z={-2.1} x0={-3.4} x1={3.4} t={t} n={17} caida={0.35} />
    {Array.from({ length: 13 }).map((_, i) => <mesh key={i} position={[-3.3 + i * 0.55, 3.68 - Math.abs(Math.sin(i * 0.9)) * 0.12, -2.2]}><sphereGeometry args={[0.2, 8, 6]} /><meshStandardMaterial color={i % 2 ? '#2F8A4E' : '#277A44'} flatShading /></mesh>)}
    {Array.from({ length: 16 }).map((_, i) => { const u = (t * 0.22 + rnd(i)) % 1; return <mesh key={'n' + i} position={[1.15 + rnd(i * 7) * 1.1, 2.7 - u * 1.25, -2.17]}><circleGeometry args={[0.022, 8]} /><meshBasicMaterial color="#FFFFFF" /></mesh>; })}</group>;
}
const Cena = ({ p, t }) => <group position={p}><Mesa p={[0, 0, 0]} platos={false} /><mesh position={[0, 0.93, 0]} castShadow><sphereGeometry args={[0.2, 20, 14]} /><meshStandardMaterial color="#B8692E" roughness={0.45} /></mesh><Plato p={[0, 0.87, 0]} />{[-0.68, 0.68].map((x) => <group key={x}><Plato p={[x, 0.87, 0.12]} /><mesh position={[x, 0.94, 0.12]}><sphereGeometry args={[0.09, 12, 10]} /><meshStandardMaterial color={x < 0 ? '#D8434F' : '#7BC043'} /></mesh></group>)}<Vela p={[-0.33, 0.86, -0.22]} t={t} luz={false} /><Vela p={[0.33, 0.86, -0.22]} t={t} luz={false} /></group>;

// ---------- cámara ----------
function Camara({ p, tg, fov }) {
  const { camera } = useThree();
  camera.position.set(p[0], p[1], p[2]);
  if (camera.fov !== fov) { camera.fov = fov; camera.updateProjectionMatrix(); }
  camera.lookAt(tg[0], tg[1], tg[2]);
  return null;
}
const lerp3 = (a, b, u) => [mix(a[0], b[0], u), mix(a[1], b[1], u), mix(a[2], b[2], u)];
// golpe de cámara (temblor) en caídas e impactos
const SACU = [];
const sacudida = (t) => { let sx = 0, sy = 0; for (const [t0, a] of SACU) { if (t > t0 && t < t0 + 0.35) { const d = Math.pow(1 - (t - t0) / 0.35, 2) * a; sx += Math.sin(t * 95) * d; sy += Math.cos(t * 81) * d; } } return [sx, sy]; };

// ---------- capas 2D encima ----------
const Zzz = ({ t, x, y }) => <g>{[0, 1, 2].map((i) => { const u = (t * 0.8 + i / 3) % 1; return <text key={i} x={x + u * 90 + i * 10} y={y - u * 200} fontFamily="Lilita" fontSize={60 + i * 18} fill="#FFFFFF" stroke={KK} strokeWidth={10} paintOrder="stroke" opacity={1 - u}>Z</text>; })}</g>;
const Chispas = ({ t, t0, x, y, r = 240, n = 8, col = AM }) => { if (t < t0 || t > t0 + 0.8) return null; const u = (t - t0) / 0.8;
  return <g>{Array.from({ length: n }).map((_, i) => { const a = i / n * 6.283 + 0.3; const d = r * EOUT(u); const s = (1 - u) * 34;
    return <path key={i} transform={`translate(${x + Math.cos(a) * d} ${y + Math.sin(a) * d}) scale(${s / 20})`} d="M0,-20 L5,-5 L20,0 L5,5 L0,20 L-5,5 L-20,0 L-5,-5 Z" fill={col} stroke={KK} strokeWidth={3} />; })}</g>; };
const Brillos = ({ t, pts }) => <g>{pts.map(([x, y], i) => { const u = (t * 1.4 + i * 0.37) % 1; const s = Math.sin(u * Math.PI);
  return <path key={i} transform={`translate(${x} ${y}) scale(${s * 1.6})`} d="M0,-20 L5,-5 L20,0 L5,5 L0,20 L-5,5 L-20,0 L-5,-5 Z" fill="#FFFFFF" stroke={KK} strokeWidth={3} />; })}</g>;
const Rayo = ({ t, t0, x, y, s = 1 }) => { if (t < t0) return null; const k = sp(t, t0, { damping: 7, stiffness: 260 }); const fl = Math.floor(t * 10) % 2;
  return <g transform={`translate(${x} ${y}) scale(${k * s}) rotate(${fl ? -6 : 6})`}><path d="M20,-120 L-60,20 L-5,20 L-25,120 L60,-25 L5,-25 Z" fill={AM} stroke={KK} strokeWidth={12} strokeLinejoin="round" /></g>; };
const Flash = ({ t, t0, col = '#FF2A2A', dur = 0.45 }) => { if (t < t0 || t > t0 + dur) return null; const u = (t - t0) / dur;
  return <rect width={W} height={H} fill={col === '#FF2A2A' ? 'url(#flashR)' : 'url(#flashA)'} opacity={(1 - u) * 0.9} style={{ mixBlendMode: 'screen' }} />; };
const Corazones = ({ t, t0, x, y }) => { if (t < t0) return null; return <g>{[0, 1, 2, 3].map((i) => { const u = ((t - t0) * 0.7 + i * 0.25) % 1;
  return <path key={i} transform={`translate(${x + (i - 1.5) * 70 + Math.sin(u * 6) * 20} ${y - u * 260}) scale(${1.2 - u * 0.4})`} opacity={1 - u} d="M0,15 C-30,-10 -25,-35 0,-22 C25,-35 30,-10 0,15 Z" fill="#F2546A" stroke={KK} strokeWidth={5} />; })}</g>; };
const Interroga = ({ t, t0, x, y }) => { if (t < t0) return null; const k = sp(t, t0, { damping: 8, stiffness: 300 });
  return <text x={x} y={y} transform={`rotate(${Math.sin(t * 6) * 6} ${x} ${y})`} fontFamily="Lilita" fontSize={150 * k} fill="#FFFFFF" stroke={KK} strokeWidth={14} paintOrder="stroke" textAnchor="middle">?</text>; };

// ---------- planos ----------
const V = { chi: WS(0, 'chiquito', 0.85), mama: WS(1, 'mamá', 0.3), todav: WS(1, 'todavía', 0.6), ahora: WS(2, 'ahora', 0.65), noenc: WS(3, 'encogi', 0.9), risas: A(7), yo: WS(7, 'chiquito', 0.85), entend: WS(8, 'entendi', 0.6), papchi: WS(9, 'chiquito', 0.85), ese: WS(10, 'ese', 0.55), crec: WS(11, 'crecimos', 0.5) };
SACU.push([V.mama, 0.03], [V.noenc, 0.03], [V.crec, 0.06], [V.crec + 0.5, 0.08], [A(12) - 0.02, 0.12]);
const risa = (t, k) => Math.abs(Math.sin(t * 9 + k)) * 0.05;
const Publico = ({ t, exp = 'feliz', pose = 'abajo', mirar = [0, 0], z = -0.5, sep = 1, salta }) => <>{[['v1', -1.75, 0.55], ['v4', 1.75, -0.55], ['beto', -0.95, 0.3], ['v2', 0.95, -0.3]].map(([id, x, r], k) => <Muneco key={id} id={id} p={[x * sep, salta ? risa(t, k) : 0, z - (k > 1 ? 0.5 : 0)]} ry={r} t={t} exp={exp} pose={pose} mirar={mirar} boca={exp === 'feliz' ? 'grande' : undefined} />)}</>;
const Taza = ({ p, s = 1 }) => <group position={p} scale={s}><mesh castShadow receiveShadow><cylinderGeometry args={[0.36, 0.31, 0.62, 36, 1, true]} /><meshStandardMaterial color="#F4F7FF" side={THREE.DoubleSide} roughness={0.35} /></mesh><mesh position={[0, 0.31, 0]} rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[0.36, 0.022, 10, 36]} /><meshStandardMaterial color="#3FA9E0" /></mesh><mesh position={[0, -0.1, 0]}><cylinderGeometry args={[0.345, 0.33, 0.1, 36, 1, true]} /><meshStandardMaterial color="#3FA9E0" /></mesh>
  <mesh position={[0.42, 0, 0]}><torusGeometry args={[0.17, 0.045, 12, 26]} /><meshStandardMaterial color="#F4F7FF" /></mesh><mesh position={[0, 0.12, 0]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[0.345, 32]} /><meshStandardMaterial color="#7A4A22" /></mesh></group>;
const SH = [
  // gancho: Santi ya chiquito entre gigantes
  { t0: 0, set: 'plaza', cam: { p0: [0, 0.95, 3.5], p1: [0, 0.8, 2.75], tg0: [0, 1.0, 0], tg1: [0, 0.82, 0], fov: 42, m: 1.42 },
    chars: (t) => <><Muneco id="v1" p={[-0.95, 0, 0]} ry={0.45} t={t} exp="sorpresa" mirar={[0.8, 0.9]} pose="abajo" /><Muneco id="v2" p={[0.95, 0, 0]} ry={-0.45} t={t} exp="feliz" pose="cara" />
      <Muneco id="santi" p={[0, 0, 0.75]} t={t} exp="sorpresa" mirar={[Math.sin(t * 5) > 0 ? 0.8 : -0.8, -0.8]} sudor pose="encoge" esc={ESC(t, -0.12, 0.62, 0.36)} /></> },
  { t0: V.chi - 0.45, set: 'plaza', cam: { p0: [0.35, 0.75, 2.5], p1: [0.2, 0.5, 1.75], tg0: [0, 0.4, 0.2], tg1: [0, 0.06, 0.2], fov: 36, m: 1.4 },
    chars: (t) => <><Muneco id="santi" p={[-0.05, 0, 0.3]} t={t} exp="triste" mirar={[0, -0.7]} pose="encoge" esc={ESC(t, V.chi, 0.5, 0.2)} /><Maceta p={[0.5, 0, 0.1]} /><Muneco id="v1" p={[-0.95, 0, -0.35]} t={t} exp="normal" /></>,
    ov: (t) => <Chispas t={t} t0={V.chi} x={520} y={1080} r={260} /> },
  // le dijo mamá a la maestra
  { t0: A(1) - 0.05, set: 'aula', cam: { p0: [0.2, 1.75, 3.6], p1: [0.1, 1.7, 3.0], tg0: [0, 1.35, 0], tg1: [0, 1.3, 0], fov: 40, m: 1.68 },
    chars: (t) => <><Muneco id="maestra" p={[-0.62, 0, -0.35]} ry={0.3} t={t} exp={t > V.mama + 0.35 ? 'sorpresa' : 'normal'} mirar={[0.7, 0.2]} pose="abajo" />
      <Muneco id="beto" p={[0.62, 0, 0.1]} ry={t < V.mama + 0.45 ? -0.35 : 0} t={t} exp={t > V.mama + 0.45 ? 'sorpresa' : 'feliz'} pose={t < V.mama + 0.45 ? 'senalaArriba' : 'encoge'} habla={(tt) => tt > V.mama && tt < V.mama + 0.45} esc={ESC(t, V.mama + 0.6, 0.92, 0.12, 11)} /></>,
    ov: (t) => t > V.mama && t < V.mama + 1.1 ? <g transform={`translate(720 470) rotate(-6) scale(${sp(t, V.mama, { damping: 9, stiffness: 300 })})`}><path d="M-215 -110 h430 a45 45 0 0 1 45 45 v110 a45 45 0 0 1 -45 45 h-190 l-55 80 l-10 -80 h-175 a45 45 0 0 1 -45 -45 v-110 a45 45 0 0 1 45 -45z" fill="#FFF" stroke={KK} strokeWidth="13" strokeLinejoin="round" /><text x="0" y="28" textAnchor="middle" fontFamily="Lilita" fontSize="118" fill="#E8453A">¡MAMÁ!</text></g> : null },
  { t0: V.todav - 0.05, set: 'aula', cam: { p0: [0.1, 1.0, 3.2], p1: [0, 0.75, 2.4], tg0: [0, 0.75, 0], tg1: [0, 0.5, 0.1], fov: 40, m: 1.8 },
    chars: (t) => <><Muneco id="maestra" p={[-0.3 + Math.sin(t * 1.4) * 0.12, 0, -0.55]} cae={0.24} t={t} exp="sospecha" mirar={[Math.sin(t * 2.4), 0.9]} pose="esconde" /><Lupa p={[-0.42 + Math.sin(t * 1.4) * 0.12, 1.02, 0.28]} r={[-0.2, 0, 0.35]} />
      <Muneco id="beto" p={[0.5, 0.25, 0.4]} ry={-0.2} t={t} exp="cerrados" boca="mueca" pose="cara" esc={0.24} /><RB a={[0.55, 0.13, 0.42]} p={[0.5, 0.07, 0.42]} c="#D8434F" r={0.02} /><RB a={[0.5, 0.11, 0.4]} p={[0.5, 0.19, 0.4]} c="#3FA9E0" r={0.02} rot={[0, 0.25, 0]} /></> },
  // la hermana saluda
  { t0: A(2) - 0.05, set: 'plaza', cam: { p0: [0, 1.95, 4.0], p1: [0, 1.85, 3.4], tg0: [0, 1.3, 0], tg1: [0, 1.35, 0], fov: 40, m: 1.42 },
    chars: (t) => { const g = t > A(2, 0.42); return <><Muneco id="vale" p={[-0.72, 0, 0.35]} ry={0.35} t={t} exp={g ? 'sorpresa' : 'feliz'} pose={g ? 'encoge' : 'saluda'} />
      <Muneco id="v1" p={[0.35, 0, -0.25]} ry={0.35} t={t} exp="feliz" pose="saluda" mirar={[0.9, 0]} /><Muneco id="v4" p={[1.35, 0, -1.0]} ry={-0.6} t={t} exp="feliz" pose="saluda" mirar={[-0.8, 0]} /></>; } },
  { t0: V.ahora - 0.05, set: 'comedor', cam: { p0: [0.2, 1.75, 1.75], p1: [0.1, 1.5, 1.2], tg0: [0, 1.25, -0.4], tg1: [0, 1.22, -0.4], fov: 36, snap: true, m: 1.35 },
    chars: (t) => <><Mesa p={[0, 0, -0.4]} platos={false} /><Taza p={[0, 1.17, -0.4]} s={0.95} /><Muneco id="vale" p={[0, 1.1 + ESC(t, V.ahora + 0.2, -0.4, 0, 9), -0.4]} t={t} exp="triste" boca="mueca" mirar={[Math.sin(t * 3) > 0 ? 0.7 : -0.7, 0]} esc={0.37} pose="cara" sentado /></> },
  // la boda
  { t0: A(3) - 0.05, set: 'boda', cam: { p0: [0.3, 1.9, 4.2], p1: [-0.2, 1.75, 3.3], tg0: [0, 1.3, 0], tg1: [0, 1.3, 0], fov: 40, m: 1.4 },
    chars: (t) => { const b = Math.floor(t * 4) % 2; return <><Muneco id="tia" p={[1.35, 0, -0.9]} ry={-0.5} t={t} exp="sorpresa" pose="cara" /><Muneco id="v3" p={[-1.2, 0, -0.9]} ry={0.4} t={t} exp="sorpresa" />
      <Muneco id="papa" p={[Math.sin(t * 6.3) * 0.28, Math.abs(Math.sin(t * 12.6)) * 0.12, 0.35]} ry={Math.sin(t * 6.3) * 0.55} t={t} exp="feliz" pose={b ? 'baila1' : 'baila2'} giro={Math.sin(t * 12.6) * 0.2} /></>; },
    ov: (t) => <Brillos t={t} pts={[[220, 520], [860, 460], [180, 900], [900, 860], [540, 330]]} /> },
  { t0: V.noenc - 0.35, set: 'boda', cam: { p0: [0, 1.45, 2.4], p1: [0, 1.5, 2.0], tg0: [0, 1.45, 0], tg1: [0, 1.5, 0], fov: 36, snap: true, m: 1.55 },
    chars: (t) => <Muneco id="papa" p={[0, Math.abs(Math.sin(t * 12.6)) * 0.08, 0]} ry={Math.sin(t * 12.6) * 0.3} t={t} exp="feliz" pose="victoria" /> },
  { t0: A(4) - 0.05, set: 'boda', cam: { p0: [0, 0.75, 2.1], p1: [0, 0.6, 1.75], tg0: [0, 0.32, 0.2], tg1: [0, 0.2, 0.2], fov: 38, snap: true, m: 1.85 },
    chars: (t) => <><Muneco id="mama" p={[-0.42, 0, 0.2]} ry={0.1} t={t} exp="cerrados" boca="mueca" pose="cara" esc={0.33} /><Muneco id="vale" p={[0, 0, 0.3]} t={t} exp="cerrados" boca="mueca" pose="cara" esc={0.27} /><Muneco id="santi" p={[0.4, 0, 0.2]} ry={-0.1} t={t} exp="aburrido" pose="frente" esc={0.3} />
      <Muneco id="papa" p={[Math.sin(t * 6.3) * 0.2, 0, -1.5]} ry={Math.sin(t * 6.3) * 0.5} t={t} exp="feliz" pose={Math.floor(t * 4) % 2 ? 'baila1' : 'baila2'} /></> },
  // fiesta en la escuela
  { t0: A(5) - 0.05, set: 'patio', cam: { p0: [0.6, 2.7, 6.6], p1: [0.2, 2.3, 5.2], tg0: [0, 1.9, -0.4], tg1: [0, 1.65, -0.2], fov: 42, m: 1.35 },
    chars: (t) => <><Publico t={t} /><Muneco id="santi" p={[0, 0, 0.75]} t={t} exp="feliz" pose="saluda" salto={A(5) + 0.4} /></> },
  { t0: A(6) - 0.05, set: 'patio', cam: { p0: [0.2, 1.8, 3.8], p1: [0.05, 1.75, 2.9], tg0: [-0.1, 1.15, 0.3], tg1: [-0.15, 1.2, 0.3], fov: 40, m: 1.8 },
    chars: (t) => { const u = clamp((t - A(6)) / 1.1); return <><Muneco id="barre" p={[-1.1 + 1.1 * u, 0, 0.3]} ry={u < 1 ? 0.7 : 0} t={t} camina={u < 1 ? 1 : 0} exp="feliz" pose={u < 1 ? 'abajo' : 'saluda'} /><Escoba p={[-1.72 + 1.1 * u, 0.12, 0.42]} r={[0, 0, 0.06]} /></>; } },
  // risas y Santi se encoge
  { t0: A(7) - 0.05, set: 'patio', cam: { p0: [0, 1.75, 3.9], p1: [0, 1.35, 3.0], tg0: [0, 1.2, 0], tg1: [0, 0.72, 0.2], fov: 42, m: 1.6 },
    chars: (t) => <><Publico t={t} pose="senala" salta sep={0.88} /><Muneco id="santi" p={[0, 0, 0.75]} t={t} exp={t < V.yo ? 'sorpresa' : 'triste'} boca="triste" mirar={[t < V.yo ? 0.7 : 0, t < V.yo ? 0 : 0.7]} pose="encoge" esc={ESC(t, V.yo - 0.25, 0.92, 0.3)} /></> },
  // él me vio
  { t0: A(8) - 0.05, set: 'patio', cam: { p0: [0, 1.7, 2.1], p1: [0, 1.66, 1.6], tg0: [0, 1.52, 0], tg1: [0, 1.55, 0], fov: 34, m: 1.75 },
    chars: (t) => <><Muneco id="barre" p={[0, 0, 0]} t={t} exp={t < V.entend ? 'normal' : 'triste'} boca={t < V.entend ? 'sonrisa' : 'plana'} mirar={[0, 0.8]} pose="abajo" /><Escoba p={[-0.66, 0.12, 0.1]} r={[0, 0, 0.05]} /></> },
  { t0: A(9) - 0.05, set: 'patio', cam: { p0: [0, 1.6, 3.8], p1: [0, 0.85, 2.7], tg0: [-0.1, 1.05, 0], tg1: [-0.15, 0.32, 0], fov: 40, m: 1.35 },
    chars: (t) => <><Muneco id="barre" p={[0.12, 0, 0]} t={t} exp="triste" mirar={[0, 0.9]} pose="abajo" esc={ESC(t, V.papchi - 0.15, 1, 0.3, 14)} /><Escoba p={[-0.62, 0, 0.05]} r={[0, 0, ESC(t, V.papchi + 0.2, 0.05, 0.08)]} /></> },
  // corrí y grité
  { t0: A(10) - 0.05, set: 'patio', cam: { p0: [0.2, 0.75, 2.4], p1: [0.1, 0.7, 2.1], tg0: [-0.1, 0.3, 0.3], tg1: [0.05, 0.25, 0.3], fov: 38, m: 1.75 },
    chars: (t) => { const u = clamp((t - A(10)) / Math.max(0.6, V.ese - A(10) - 0.2)); return <><Muneco id="santi" p={[-0.95 + 0.72 * u, 0, 0.45]} ry={0.95} t={t * 1.7} camina={u < 1 ? 1 : 0} exp="enojo" pose="abajo" esc={0.32} /><Muneco id="barre" p={[0.42, 0, 0.3]} ry={-0.5} t={t} exp="sorpresa" mirar={[-0.8, 0]} esc={0.32} /></>; } },
  { t0: V.ese - 0.12, set: 'patio', cam: { p0: [0, 0.72, 1.6], p1: [0, 0.68, 1.35], tg0: [0, 0.36, 0.3], tg1: [0, 0.36, 0.3], fov: 38, snap: true, m: 2.1 },
    chars: (t) => <><Muneco id="santi" p={[-0.22, 0, 0.42]} ry={0.12} t={t} exp="enojo" boca="grito" pose="senala" esc={0.34} habla={(tt) => tt > V.ese && enLinea(10)(tt)} /><Muneco id="barre" p={[0.24, 0, 0.25]} ry={-0.3} t={t} exp="sorpresa" llora={t > V.ese + 0.4} mirar={[-0.9, 0]} esc={0.36} /></> },
  // los dos crecimos
  { t0: A(11) - 0.05, set: 'patio', cam: { p0: [0, 0.8, 2.6], p1: [0, 2.7, 6.2], tg0: [0, 0.6, 0.2], tg1: [0, 2.1, 0.2], fov: 42, m: 1.3 },
    chars: (t) => { const e = 0.34 + ESC(t, A(11) + 0.1, 0, 0.55, 10) + ESC(t, V.crec + 0.25, 0, 0.75, 10); return <><Muneco id="barre" p={[0.33 * e, 0, 0.1]} ry={-0.45} t={t} exp="feliz" pose="abrazo" esc={e} llora /><Muneco id="santi" p={[-0.4 * e, 0, 0.35]} ry={0.45} t={t} exp="feliz" pose="abrazo" esc={e * 0.86} />
      <Muneco id="v1" p={[-1.7, 0, -0.2]} ry={0.6} t={t} exp="sorpresa" mirar={[0.6, -0.9]} /><Muneco id="v4" p={[1.75, 0, -0.2]} ry={-0.6} t={t} exp="sorpresa" mirar={[-0.6, -0.9]} /></>; },
    ov: (t) => <Chispas t={t} t0={V.crec} x={540} y={900} r={420} n={12} /> },
  { t0: A(12) - 0.05, set: 'patio', cam: { p0: [0, 2.6, 13.5], p1: [0, 3.0, 15.5], tg0: [0, 4.6, -2], tg1: [0, 4.5, -2], fov: 40, m: 1 },
    chars: (t) => { const e = ESC(t, A(12) - 0.1, 3.0, 4.3, 10); return <><Muneco id="barre" p={[1.75, 0, -5.4]} ry={-0.12} t={t} exp="feliz" pose="saluda" esc={e} /><Muneco id="santi" p={[-1.75, 0, -5.0]} ry={0.12} t={t} exp="feliz" pose="victoria" esc={e * 0.86} />
      {[['v1', -1.9], ['v2', -0.8], ['maestra', 0.35], ['beto', 1.3], ['v4', 2.2]].map(([id, x], k) => <Muneco key={id} id={id} p={[x, 0, 0.6 + (k % 2) * 0.5]} ry={Math.PI + (k - 2) * 0.1} t={t} pose={k % 2 ? 'victoria' : 'senalaArriba'} salto={A(12) + 0.3 + k * 0.13} />)}</>; },
    ov: (t) => <Corazones t={t} t0={A(12) + 0.3} x={540} y={430} /> },
];
SH.forEach((s, i) => { s.t1 = i + 1 < SH.length ? SH[i + 1].t0 : D.dur + 1; });

function Escena({ s, t }) {
  const set = s.set;
  const bg = set === 'noche' || set.endsWith('_n') || set.startsWith('nav') || set === 'boda' ? '#1A1830' : (set === 'casa' || set === 'pieza') ? '#F4E3C8' : '#9FD0F2';
  return <>
    <color attach="background" args={[bg]} />
    {set === 'plaza' && <Calle t={t} tipo="plaza" />}
    {set === 'viento' && <Calle t={t} tipo="plaza" viento />}
    {set === 'panaderia' && <Calle t={t} tipo="panaderia" />}
    {set === 'banco' && <Calle t={t} tipo="banco" />}
    {set === 'mercado' && <Calle t={t} tipo="mercado" />}
    {set === 'casa' && <Casa t={t} />}
    {set === 'pieza' && <Casa t={t} cuarto="pieza" />}
    {set === 'noche' && <Casa t={t} noche />}
    {set === 'comedor' && <Casa t={t} cuarto="comedor" />}
    {set === 'pieza_n' && <Casa t={t} noche osc cuarto="pieza" />}
    {set === 'sala_n' && <Casa t={t} noche osc cuarto="sala2" />}
    {set === 'cocina_n' && <Casa t={t} noche osc cuarto="cocina" />}
    {set === 'aula' && <Aula />}
    {set === 'patio' && <PatioEscuela t={t} />}
    {set === 'boda' && <Boda t={t} />}
    {set === 'nav' && <Navidad t={t} />}
    {set === 'nav2' && <Navidad t={t} cuarto="sala2" />}
    {set === 'nav3' && <Navidad t={t} cuarto="cocina" />}
    {set === 'nav_n' && <Navidad t={t} osc />}
    <group>{s.chars(t)}</group>
  </>;
}

// ---------- subtítulos: 1–3 palabras, blancos con borde negro, palabra clave amarilla, pop ----------
const BLOQ = []; L.forEach((l, li) => { let cur = []; const push = () => { if (cur.length) BLOQ.push({ li, w: cur }); cur = []; };
  l.palabras.forEach((p) => { const len = cur.reduce((s, q) => s + q.w.length + 1, 0); if (cur.length >= 3 || len + p.w.length > 14) push(); cur.push(p); if (/[.,;:?!…]$/.test(p.w)) push(); }); push(); });
const SY = 1360;
function Subs({ t }) {
  let b = null; for (let i = 0; i < BLOQ.length; i++) { const nx = BLOQ[i + 1]; const fin = nx && nx.li === BLOQ[i].li ? nx.w[0].ini : L[BLOQ[i].li].fin + 0.15; if (t >= BLOQ[i].w[0].ini - 0.04 && t < fin) b = BLOQ[i]; }
  if (!b) return null;
  const words = b.w.map((p) => p.w.replace(/[.,;:…]+$/, '')); const tot = words.join(' ').length; const fs = tot > 11 ? 100 : 116;
  const k0 = sp(t, b.w[0].ini - 0.05, { damping: 9, stiffness: 320 });
  return <g transform={`translate(540 ${SY}) scale(${0.6 + 0.4 * k0}) translate(-540 ${-SY})`}>
    <text x={540} y={SY + 40} textAnchor="middle" fontFamily="Lilita" fontSize={fs} stroke={KK} strokeWidth={20} paintOrder="stroke" strokeLinejoin="round" style={{ filter: 'drop-shadow(0 8px 0 rgba(0,0,0,0.35))' }}>
      {words.map((w, n) => <tspan key={n} fill={b.w[n].kw ? AM : '#FFFFFF'}>{(n ? ' ' : '') + w}</tspan>)}</text></g>;
}

function plano(t) {
  let i = 0; while (i + 1 < SH.length && t >= SH[i + 1].t0) i++;
  const s = SH[i]; const lt = t - s.t0; const d = s.t1 - s.t0;
  const u = EIO(clamp(lt / Math.max(0.5, d)));
  let p = lerp3(s.cam.p0, s.cam.p1, u), tg = lerp3(s.cam.tg0, s.cam.tg1, u); let fov = s.cam.fov;
  const m = s.cam.m ?? (fov <= 36 ? 1.75 : 1.3); p = [tg[0] + (p[0] - tg[0]) * m, tg[1] + (p[1] - tg[1]) * m, tg[2] + (p[2] - tg[2]) * m];
  if (s.cam.snap && lt < 0.18) fov *= 1 + 0.35 * (1 - EOUT(clamp(lt / 0.18)));
  const [sx, sy] = sacudida(t); p = [p[0] + sx, p[1] + sy, p[2]]; tg = [tg[0] + sx, tg[1] + sy, tg[2]];
  return { i, s, p, tg, fov };
}

function Video() {
  const frame = useCurrentFrame(); const t = frame / FPS;
  const [h] = useState(() => delayRender('fuentes'));
  const [ok, setOk] = useState(false);
  useEffect(() => { cargaFuentes().then(() => setOk(true)); }, []);
  useEffect(() => { if (ok) continueRender(h); }, [ok]);
  if (!ok) return null;
  const c = plano(t);
  return <div style={{ width: W, height: H, position: 'relative', background: '#000' }}>
    <ThreeCanvas width={W} height={H} dpr={DPR} flat shadows="soft" gl={{ antialias: true, preserveDrawingBuffer: true }} camera={{ fov: 40, position: [0, 2, 5], near: 0.05, far: 80 }}>
      <Camara p={c.p} tg={c.tg} fov={c.fov} />
      <Escena key={c.i} s={c.s} t={t} />
    </ThreeCanvas>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: 'absolute', inset: 0 }}>
      <defs><radialGradient id="flashR" cx="0.5" cy="0.5" r="0.75"><stop offset="0.45" stopColor="#FF2A2A" stopOpacity="0" /><stop offset="1" stopColor="#FF2A2A" stopOpacity="0.85" /></radialGradient>
        <radialGradient id="flashA" cx="0.5" cy="0.5" r="0.75"><stop offset="0.4" stopColor="#FFE04A" stopOpacity="0" /><stop offset="1" stopColor="#FFE04A" stopOpacity="0.9" /></radialGradient>
        <radialGradient id="vin" cx="0.5" cy="0.48" r="0.78"><stop offset="0.55" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity="0.2" /></radialGradient></defs>
      {c.s.ov && c.s.ov(t, c.s.t0)}
      <rect width={W} height={H} fill="url(#vin)" />
      <Subs t={t} />
    </svg>
  </div>;
}

registerRoot(() => <Composition id="ZA10" component={Video} durationInFrames={Math.ceil(D.dur * FPS)} fps={FPS} width={W} height={H} />);
