// Short a09: mismo motor 3D de bloques; la regla es un foco que se prende en la cabeza cuando alguien piensa en ti.
// Personajes de bloques con cara dibujada en un lienzo (ojos, cejas, boca, rubor) y la BATERÍA en la frente. Cortes secos, zoom de golpe
// en las revelaciones, temblor en caídas, subtítulos blancos con palabra clave amarilla. Animación de personajes a 12 fps aparentes.
import React, { useMemo, useState, useEffect } from 'react';
import { registerRoot, Composition, useCurrentFrame, Easing, spring, staticFile, delayRender, continueRender } from 'remotion';
import { ThreeCanvas } from '@remotion/three';
import { useThree } from '@react-three/fiber';
import { RoundedBox } from '@react-three/drei';
import * as THREE from 'three';
import D from './dataA09.json';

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
const POSES = {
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

function Muneco({ id, p = [0, 0, 0], ry = 0, t, exp = 'normal', boca, habla, pose = 'abajo', camina = 0, bat, mirar = [0, 0], cae = 0, caeEje = 'x', salto = null, item = null, gorra = 0, llora = false, sentado = false, dim = 0, sudor = false, giro = 0, sinBat = true, verdad = null, tv = -9, esc = 1, vAncho = 1.02, foco = null, focoCol = '#FFD96A', focoEsc = 1, luzF = 0, roto = -1 }) {
  const c = PJ[id]; const tq = q12(t); const seed = id.charCodeAt(0) * 1.7 + id.length * 3.1 + p[0] * 5;
  const { cv, tex } = useMemo(() => { const cv = document.createElement('canvas'); cv.width = 512; cv.height = 512; const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; return { cv, tex }; }, []);
  const talking = typeof habla === 'function' ? habla(t) : !!habla;
  const blink = ((tq + rnd(seed) * 3) % 3.3) < 0.1;
  const def = { normal: 'sonrisa', feliz: 'grande', triste: 'triste', sorpresa: 'O', enojo: 'plana', apagado: 'plana', duerme: 'O', aburrido: 'plana', sospecha: 'mueca', cerrados: 'sonrisa' };
  let m = boca || def[exp] || 'sonrisa';
  if (talking) { const fb = Math.floor(t * 8); m = ['abierta', 'O', 'grande', 'abierta', 'sonrisa', 'grito'][Math.floor(rnd(fb + seed) * 6)]; }
  const bv = sinBat ? null : (bat != null ? bat : c.bat);
  const ctx = cv.getContext('2d');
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
  const col = (h) => (dim ? '#' + new THREE.Color(h).lerp(new THREE.Color('#4A4A55'), dim * 0.55).getHexString() : h);
  const caeR = cae * 1.45;
  return <group position={[p[0], (p[1] || 0) + bob, p[2]]} rotation={[0, ry, 0]} scale={esc}>
    <group rotation={caeEje === 'x' ? [caeR, 0, 0] : [0, 0, -caeR]}>
      {[-1, 1].map((s) => <group key={s} position={[s * 0.19, 0.5, 0]} rotation={[sentado ? -1.45 : (s < 0 ? legA : -legA), 0, 0]}>
        <RB a={[0.32, 0.5, 0.34]} p={[0, -0.25, 0]} c={col(c.pant)} />
        <RB a={[0.34, 0.11, 0.44]} p={[0, -0.47, 0.05]} c={col(c.zap)} r={0.04} />
      </group>)}
      {c.falda && <RB a={[0.92, 0.36, 0.54]} p={[0, 0.45, 0]} c={col(tono(c.camisa, -0.05))} r={0.06} />}
      <RB a={[0.8, 0.66, 0.44]} p={[0, 0.83, 0]} c={col(c.camisa)} r={0.07} />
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
  <hemisphereLight args={['#E4F2FF', '#B38E68', 1.05]} />
  <directionalLight position={[4.5, 8, 6]} intensity={2.2} color="#FFF0D8" castShadow shadow-mapSize={[1536, 1536]}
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
    <directionalLight position={[2, 6, 4]} intensity={osc ? 0.5 : noche ? 0.9 : 1.2} color={osc ? '#8EA2FF' : noche ? '#FFD9A0' : '#FFF4E4'} castShadow shadow-mapSize={[1024, 1024]} shadow-camera-left={-5} shadow-camera-right={5} shadow-camera-top={5} shadow-camera-bottom={-2} shadow-bias={-0.0008} shadow-radius={4} />
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 1]} receiveShadow><planeGeometry args={[14, 12]} /><meshStandardMaterial map={piso} roughness={0.8} /></mesh>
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
// momentos clave
const V = { prende: WS(0, 'prende', 0.65), disco: WS(1, 'discoteca', 0.85), ex: WS(2, 'prendi', 0.85), boom: WS(3, 'revienta', 0.85), cena: WS(4, 'prendi', 0.3), quien: WS(4, 'quién', 0.85), apag: WS(9, 'apagado', 0.8), luz: WS(11, 'prendi', 0.6), sera: WS(12, 'quién', 0.7) };
SACU.push([V.ex, 0.04], [V.boom, 0.13], [V.quien, 0.06]);
const on = (t, t0) => (t < t0 ? 0 : Math.min(1, 0.55 + 0.45 * Math.sin(Math.min(1, (t - t0) / 0.3) * Math.PI * 2.5) ** 2 + (t - t0)));
const DISCO = ['#FF3B6B', '#35D0FF', '#FFE04A', '#7CFF5A', '#C46BFF'];
const dc = (t) => DISCO[Math.floor(t * 7) % 5];
const SOFA = '#3F5FA8';
const Uniforme = ({ p, t }) => <group position={p}><RB a={[0.62, 0.07, 0.5]} p={[0, 0, 0]} c="#F7F7F2" r={0.03} /><RB a={[0.3, 0.05, 0.12]} p={[0, 0.05, -0.17]} c="#2F5FC4" r={0.02} /><B a={[0.12, 0.02, 0.12]} p={[0.14, 0.045, 0.08]} c="#2F5FC4" />
  <mesh position={[0.1, 0.16 + Math.abs(Math.sin(t * 3)) * 0.14, 0.1]} rotation={[0, 0, 0.5]}><cylinderGeometry args={[0.008, 0.008, 0.2, 6]} /><meshStandardMaterial color="#E8E8F0" metalness={0.6} roughness={0.2} /></mesh></group>;
const Hilo = ({ p }) => <group position={p}><mesh castShadow><cylinderGeometry args={[0.07, 0.07, 0.14, 14]} /><meshStandardMaterial color="#D8434F" /></mesh><mesh position={[0, 0.08, 0]}><cylinderGeometry args={[0.09, 0.09, 0.02, 14]} /><meshStandardMaterial color="#D9B27A" /></mesh></group>;
const SH = [
  // gancho: foco encendido en la cabeza desde el primer cuadro
  { t0: 0, set: 'plaza', cam: { p0: [0.05, 1.95, 3.0], p1: [0.03, 1.9, 2.5], tg0: [0, 1.72, 0.2], tg1: [0, 1.78, 0.2], fov: 38, m: 1.5 },
    chars: (t) => <><Muneco id="santi" p={[0, 0, 0.2]} t={t} exp="sorpresa" mirar={[0, -0.9]} pose="encoge" foco={0.75 + 0.25 * Math.sin(t * 14)} />
      <Muneco id="v3" p={[-1.5, 0, -0.9]} ry={0.5} t={t} exp="feliz" pose="senala" foco={0} /><Muneco id="v4" p={[1.5, 0, -0.9]} ry={-0.5} t={t} exp="feliz" foco={0} /></> },
  { t0: V.prende - 0.1, set: 'plaza', cam: { p0: [0, 2.6, 5.4], p1: [0, 2.3, 4.7], tg0: [0, 1.4, -0.2], tg1: [0, 1.5, -0.2], fov: 42, m: 1.55 },
    chars: (t) => <><Muneco id="v1" p={[-0.95, 0, 0.5]} ry={0.15} t={t} exp={t < V.prende ? 'normal' : 'sorpresa'} mirar={[0, -0.7]} foco={on(t, V.prende)} salto={V.prende} />
      <Muneco id="v2" p={[0.95, 0, 0.45]} ry={-0.15} t={t} exp={t < V.prende + 0.25 ? 'normal' : 'feliz'} foco={on(t, V.prende + 0.25)} salto={V.prende + 0.25} />
      <Muneco id="panadero" p={[0, 0, -0.85]} t={t} exp={t < V.prende + 0.5 ? 'normal' : 'sorpresa'} mirar={[0, -0.7]} foco={on(t, V.prende + 0.5)} salto={V.prende + 0.5} /></> },
  // Rubén el deudor
  { t0: A(1) - 0.05, set: 'mercado', cam: { p0: [0.2, 1.95, 3.6], p1: [0.1, 1.9, 3.0], tg0: [0, 1.5, 0.2], tg1: [0, 1.6, 0.2], fov: 40, m: 1.5 },
    chars: (t) => <><Muneco id="ruben" p={[0, 0, 0.5]} t={t} exp="sospecha" mirar={[Math.sin(t * 6) > 0 ? 0.8 : -0.8, 0]} sudor pose="encoge" foco={t > A(1, 0.3) ? 1 : 0} />
      <Muneco id="panadero" p={[-1.25, 0, -0.35]} ry={0.55} t={t} exp="enojo" pose="cadera" /><Muneco id="v2" p={[1.25, 0, -0.35]} ry={-0.55} t={t} exp="enojo" pose="senala" /></> },
  { t0: V.disco - 0.35, set: 'mercado', cam: { p0: [0, 1.95, 2.9], p1: [0, 1.95, 2.6], tg0: [0, 1.75, 0.3], tg1: [0, 1.78, 0.3], fov: 38, snap: true, m: 1.5 },
    chars: (t) => <Muneco id="ruben" p={[Math.sin(t * 13) * 0.08, 0, 0.3]} ry={Math.sin(t * 13) * 0.18} t={t} exp="feliz" pose={Math.floor(t * 4) % 2 ? 'senalaArriba' : 'saluda'} foco={1} focoCol={dc(t)} luzF={5} />,
    ov: (t) => <><rect width={W} height={H} fill={dc(t)} opacity={0.17} />{[0, 1, 2, 3, 4, 5].map((k) => <polygon key={k} points="540,560 420,-200 660,-200" fill={DISCO[(k + Math.floor(t * 7)) % 5]} opacity={0.2} transform={`rotate(${k * 60 + t * 70} 540 560)`} />)}</> },
  // el amigo y su ex
  { t0: A(2) - 0.05, set: 'pieza', cam: { p0: [0.25, 1.8, 1.9], p1: [0.15, 1.76, 1.5], tg0: [0, 1.66, -0.5], tg1: [0, 1.7, -0.5], fov: 34, m: 1.85 },
    chars: (t) => <Muneco id="beto" p={[0, 0, -0.5]} t={t} exp="cerrados" pose="cadera" habla={(tt) => tt > WS(2, 'ya') && tt < WE(2, 'olvid')} foco={0} /> },
  { t0: WS(2, 'su', 0.62) - 0.25, set: 'plaza', cam: { p0: [0, 1.85, 2.2], p1: [0, 1.82, 1.85], tg0: [0, 1.7, 0], tg1: [0, 1.74, 0], fov: 34, snap: true, m: 1.95 },
    chars: (t) => <Muneco id="v4" p={[0, 0, 0]} t={t} exp={t < V.ex ? 'normal' : 'aburrido'} mirar={[0, t < V.ex ? 0 : -0.9]} pose={t < V.ex ? 'abajo' : 'cadera'} foco={on(t, V.ex)} />,
    ov: (t) => <Chispas t={t} t0={V.ex} x={540} y={520} r={300} /> },
  // el profesor, domingo en la noche
  { t0: A(3) - 0.05, set: 'noche', cam: { p0: [0.1, 1.95, 2.9], p1: [0, 1.85, 2.0], tg0: [0, 1.45, -1.1], tg1: [0, 1.65, -1.1], fov: 38, m: 1.45 },
    chars: (t) => { const u = clamp((t - A(3)) / (V.boom - A(3))); const x = t > V.boom ? 0 : u * 1.6; return <><Sofa p={[0, 0, -1.4]} c="#B3463A" />
      <Muneco id="profe" p={[Math.sin(t * 40) * 0.012 * u, 0.1, -1.2]} t={t} sentado pose={t > V.boom ? 'cara' : 'sienta'} exp={t > V.boom ? 'apagado' : u > 0.45 ? 'sorpresa' : 'normal'} mirar={[0, -0.9]} sudor={u > 0.5}
        foco={x * (0.7 + 0.3 * Math.sin(t * (12 + u * 40)))} focoCol={u > 0.7 ? '#FF7A4A' : '#FFD96A'} focoEsc={1 + u * 0.55} roto={t > V.boom ? t - V.boom : -1} /></>; },
    ov: (t) => <><Flash t={t} t0={V.boom} dur={0.4} col="#FFFFFF" /><Chispas t={t} t0={V.boom} x={540} y={560} r={420} n={14} /></> },
  // la hermana cenando
  { t0: A(4) - 0.05, set: 'comedor', cam: { p0: [0, 2.35, 3.7], p1: [0, 2.2, 3.2], tg0: [0, 1.4, -0.5], tg1: [0, 1.45, -0.5], fov: 40, m: 1.45 },
    chars: (t) => <><Mesa p={[0, 0, -0.4]} />
      <Muneco id="papa" p={[-0.55, 0, -1.2]} ry={t > V.cena + 0.4 ? 0.5 : 0} t={t} sentado pose="sienta" exp={t > V.cena + 0.4 ? 'sospecha' : 'normal'} mirar={[t > V.cena + 0.4 ? 0.9 : 0, 0]} />
      <Muneco id="vale" p={[0.55, 0, -1.2]} t={t} sentado pose="sienta" exp={t > V.cena ? 'sorpresa' : 'normal'} mirar={[0, t > V.cena ? -0.8 : 0.5]} foco={on(t, V.cena)} focoCol="#FF8AB8" /></>,
    ov: (t) => <Corazones t={t} t0={V.cena} x={700} y={560} /> },
  { t0: V.quien - 0.12, set: 'comedor', cam: { p0: [0, 1.66, 1.5], p1: [0, 1.64, 1.05], tg0: [0, 1.58, -0.9], tg1: [0, 1.58, -0.9], fov: 34, snap: true, m: 1.4 },
    chars: (t) => <Muneco id="papa" p={[0, 0, -0.9]} t={t} exp="enojo" pose="cadera" habla={(tt) => tt > V.quien && enLinea(4)(tt)} /> },
  // el mío nunca se apaga
  { t0: A(5) - 0.05, set: 'plaza', cam: { p0: [0.2, 2.0, 3.0], p1: [0.1, 1.9, 2.4], tg0: [0, 1.7, 0], tg1: [0, 1.75, 0], fov: 36, m: 1.6 },
    chars: (t) => <Muneco id="santi" p={[0, 0, 0]} t={t} exp="aburrido" mirar={[0, -0.9]} pose="senalaArriba" foco={1} /> },
  { t0: A(6) - 0.05, set: 'pieza_n', cam: { p0: [0.8, 1.95, 2.6], p1: [0.6, 1.9, 2.1], tg0: [0, 1.4, -1.1], tg1: [0, 1.45, -1.1], fov: 38, m: 1.45 },
    chars: (t) => { const des = t > WE(6, 'dormido', 0.35) + 0.12; return <><Cama p={[0, 0, -1.1]} u={1} />
      <Muneco id="santi" p={[0, 0.16, -1.35]} t={t} sentado pose="sienta" exp={des ? 'aburrido' : 'duerme'} mirar={[0, -0.6]} foco={1} luzF={4} />
      <RB a={[1.34, 0.16, 1.25]} p={[0, 0.78, -0.55]} c="#F2B630" r={0.06} /></>; },
    ov: (t) => t < WE(6, 'dormido', 0.35) + 0.1 ? <Zzz t={t} x={700} y={760} /> : null },
  { t0: A(7) - 0.05, set: 'sala_n', cam: { p0: [0.9, 1.95, 4.0], p1: [0.5, 1.9, 3.4], tg0: [-0.4, 1.35, 0], tg1: [0.25, 1.4, 0], fov: 40, m: 1.4 },
    chars: (t) => <Muneco id="santi" p={[-0.75 + (t - A(7)) * 0.62, 0, 0]} ry={0.95} t={t} camina={1} exp="sospecha" mirar={[0.7, 0]} foco={1} luzF={4.5} /> },
  // mamá cosiendo
  { t0: A(8) - 0.05, set: 'cocina_n', cam: { p0: [0.5, 2.25, 3.7], p1: [0.2, 2.1, 2.9], tg0: [0, 1.25, -0.5], tg1: [0, 1.3, -0.5], fov: 40, m: 1.4 },
    chars: (t) => <><Cocina p={[0, 0, -1.95]} t={t} vapor={false} /><Mesa p={[0, 0, -0.4]} platos={false} /><Uniforme p={[0, 0.9, -0.22]} t={t} /><Hilo p={[0.55, 0.93, -0.2]} /><Vela p={[-0.6, 0.86, -0.2]} t={t} />
      <Muneco id="mama" p={[0, 0, -1.2]} t={t} sentado pose="lava" exp="triste" boca="sonrisa" mirar={[0, 0.8]} foco={0} /></> },
  { t0: A(9) - 0.05, set: 'cocina_n', cam: { p0: [0, 1.75, 1.9], p1: [0, 1.8, 1.7], tg0: [0, 1.45, -0.8], tg1: [0, 1.62, -0.8], fov: 34, m: 1.95 },
    chars: (t) => <><Cocina p={[0, 0, -1.95]} t={t} vapor={false} /><pointLight position={[-0.7, 1.3, 0.4]} intensity={1.7 + Math.sin(t * 13) * 0.15} distance={5} decay={1.5} color="#FFB060" /><Muneco id="mama" p={[0, 0, -0.8]} t={t} exp="triste" boca="plana" mirar={[0, 0.8]} foco={0} /></> },
  { t0: A(10) - 0.05, set: 'cocina_n', cam: { p0: [0, 2.1, 3.3], p1: [0, 1.95, 2.5], tg0: [0, 1.4, -0.8], tg1: [0, 1.55, -0.8], fov: 40, m: 1.4 },
    chars: (t) => { const f = t > WS(10, 'pens', 0.4); return <><Cocina p={[0, 0, -1.95]} t={t} vapor={false} /><Mesa p={[0, 0, -0.2]} platos={false} /><Uniforme p={[-0.42, 0.9, 0]} t={t} />
      <Muneco id="mama" p={[-0.5, 0, -0.95]} t={t} sentado pose="lava" exp="triste" boca="plana" mirar={[0, 0.8]} foco={0} />
      <Muneco id="santi" p={[0.5 + (f ? Math.sin(t * 45) * 0.01 : 0), 0, -0.95]} ry={f ? -0.25 : -0.4} t={t} sentado pose={f ? 'cara' : 'sienta'} exp={f ? 'cerrados' : 'normal'} boca={f ? 'mueca' : 'sonrisa'} mirar={[-0.8, 0]} foco={0.8} luzF={3} /></>; } },
  // se prende
  { t0: A(11) - 0.05, set: 'cocina_n', cam: { p0: [0, 1.9, 1.75], p1: [0, 1.88, 1.45], tg0: [0, 1.75, -0.8], tg1: [0, 1.78, -0.8], fov: 34, m: 1.75 },
    chars: (t) => <><Cocina p={[0, 0, -1.95]} t={t} vapor={false} /><Muneco id="mama" p={[0, 0, -0.8]} t={t} exp={t < V.luz + 0.15 ? 'triste' : 'sorpresa'} boca={t < V.luz + 0.15 ? 'plana' : 'O'} mirar={[0, t < V.luz + 0.15 ? 0.7 : -0.9]} foco={on(t, V.luz)} luzF={6} /></>,
    ov: (t) => <><Flash t={t} t0={V.luz} dur={0.5} col="#FFE9A0" /><Chispas t={t} t0={V.luz} x={540} y={520} r={380} n={12} /></> },
  { t0: A(12) - 0.05, set: 'cocina_n', cam: { p0: [0, 1.95, 2.9], p1: [0, 1.9, 2.4], tg0: [0, 1.6, -0.6], tg1: [0, 1.65, -0.6], fov: 38, m: 1.6 },
    chars: (t) => <><Cocina p={[0, 0, -1.95]} t={t} vapor={false} /><Muneco id="mama" p={[-0.5, 0, -0.6]} ry={0.1} t={t} exp={t < V.sera ? 'sorpresa' : 'feliz'} mirar={[0, -0.9]} pose="cadera" habla={(tt) => tt > WS(12, 'y', 0.6) && enLinea(12)(tt) && tt > V.sera - 0.3} foco={1} luzF={4} />
      <Muneco id="santi" p={[0.55, 0, -0.5]} ry={-0.1} t={t} exp={t < V.sera + 0.3 ? 'normal' : 'sospecha'} boca="sonrisa" mirar={[t < V.sera + 0.3 ? 0.9 : -0.9, -0.2]} pose="esconde" foco={0.8} esc={0.9} /></> },
  { t0: A(13) - 0.05, set: 'cocina_n', cam: { p0: [0, 1.9, 2.5], p1: [0, 1.95, 3.1], tg0: [0, 1.55, -0.6], tg1: [0, 1.65, -0.6], fov: 38, m: 1.5 },
    chars: (t) => <><Cocina p={[0, 0, -1.95]} t={t} vapor={false} /><Muneco id="mama" p={[-0.36, 0, -0.65]} ry={0.45} t={t} exp="feliz" llora pose="abrazo" foco={0.85 + 0.15 * Math.sin(t * 5)} luzF={4} />
      <Muneco id="santi" p={[0.42, 0, -0.35]} ry={-0.6} t={t} exp="feliz" pose="abrazo" foco={0.85 + 0.15 * Math.sin(t * 5)} esc={0.88} /></>,
    ov: (t) => <Corazones t={t} t0={A(13) + 0.4} x={540} y={560} /> },
];
SH.forEach((s, i) => { s.t1 = i + 1 < SH.length ? SH[i + 1].t0 : D.dur + 1; });

function Escena({ s, t }) {
  const set = s.set;
  const bg = set === 'noche' || set.endsWith('_n') ? '#1A1830' : (set === 'casa' || set === 'pieza') ? '#F4E3C8' : '#9FD0F2';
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
    {s.chars(t)}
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
    <ThreeCanvas width={W} height={H} dpr={1} flat shadows="soft" gl={{ antialias: false, preserveDrawingBuffer: true }} camera={{ fov: 40, position: [0, 2, 5], near: 0.05, far: 80 }}>
      <Camara p={c.p} tg={c.tg} fov={c.fov} />
      <Escena key={c.i} s={c.s} t={t} />
    </ThreeCanvas>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: 'absolute', inset: 0 }}>
      <defs><radialGradient id="flashR" cx="0.5" cy="0.5" r="0.75"><stop offset="0.45" stopColor="#FF2A2A" stopOpacity="0" /><stop offset="1" stopColor="#FF2A2A" stopOpacity="0.85" /></radialGradient>
        <radialGradient id="flashA" cx="0.5" cy="0.5" r="0.75"><stop offset="0.4" stopColor="#FFE04A" stopOpacity="0" /><stop offset="1" stopColor="#FFE04A" stopOpacity="0.9" /></radialGradient>
        <radialGradient id="vin" cx="0.5" cy="0.48" r="0.78"><stop offset="0.55" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity="0.32" /></radialGradient></defs>
      {c.s.ov && c.s.ov(t, c.s.t0)}
      <rect width={W} height={H} fill="url(#vin)" />
      <Subs t={t} />
    </svg>
  </div>;
}

registerRoot(() => <Composition id="ZA09" component={Video} durationInFrames={Math.ceil(D.dur * FPS)} fps={FPS} width={W} height={H} />);
