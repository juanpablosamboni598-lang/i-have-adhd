// Punto de entrada: carga letra, arma el video pedido y expone window.cuadro(f) -> canvas listo.
import { THREE, W, H, FPS, crea, luzea, letra, LUZ, SITIOS, cl, mix, suave, sale, entra, grupo, ponHabla, rnd } from './motor.js';
export async function arranca({ planos, dur, subs, habla, nivelSub }) {
  await Promise.all(['800', '900'].map((w) => new FontFace('Mont', `url(fuentes/montserrat${w}.woff2)`, { weight: w }).load().then((f) => document.fonts.add(f))));
  ponHabla(habla); const M = crea(); const hechos = new Map(); const v = new THREE.Vector3(), l = new THREE.Vector3(); const fondo = {};
  const cielo = (L) => fondo[L.cielo] || (fondo[L.cielo] = (() => { const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'), g = x.createLinearGradient(0, 0, 0, H * 0.72); g.addColorStop(0, L.cielo[0]); g.addColorStop(1, L.cielo[1]); x.fillStyle = g; x.fillRect(0, 0, W, H); if (L === LUZ.noche) for (let i = 0; i < 90; i++) { x.fillStyle = `rgba(255,255,255,${0.3 + rnd(i) * 0.6})`; x.beginPath(); x.arc(rnd(i * 3) * W, rnd(i * 7) * H * 0.5, 1.5 + rnd(i * 5) * 2.5, 0, 7); x.fill(); } return c; })());
  const e3 = { suave, sale, entra, lin: (k) => cl(k) };
  window.total = Math.round(dur * FPS); window.nplanos = planos.map((p) => [p.id, p.t0, p.t1]);
  window.cuadro = (f, sinTexto) => { const T = (f + 0.001) / FPS; let i = planos.findIndex((p) => T < p.t1); if (i < 0) i = planos.length - 1; const p = planos[i], s = T - p.t0, d = p.t1 - p.t0, k = cl(s / d);
    const clave = p.usa || p.id; let S = hechos.get(clave); if (!S) { if (hechos.size > 5) { const q = hechos.keys().next().value; hechos.get(q).esc.traverse((o) => { if (o.isMesh && o.material.map && o.material.map.image instanceof HTMLCanvasElement && o.material.map.image.width === 1024 && o.material.map.image.height === 820) o.material.map.dispose(); }); hechos.delete(q); } S = { esc: new THREE.Scene() }; const sit = p.sitio; if (sit) SITIOS[Array.isArray(sit) ? sit[0] : sit](S.esc, Array.isArray(sit) ? sit[1] : { noche: p.luz === 'noche' }); p.arma && p.arma(S.esc, S); hechos.set(clave, S); }
    const C = { ...p.cam }; p.anima && p.anima(S, s, k, T, C, d);
    const ek = (e3[C.e || 'suave'])(k); const kk = C.e ? ek : mix(k, ek, 0.55); // nunca quieta; frena al final
    v.set(...C.p).lerp(l.set(...(C.p2 || C.p)), kk); const L0 = new THREE.Vector3(...C.l).lerp(l.set(...(C.l2 || C.l)), kk); if (C.tiembla) { const q = C.tiembla; v.x += Math.sin(T * 71) * q; v.y += Math.cos(T * 83) * q; } if (C.d) { v.add(l.set(...C.d)); L0.add(l.set(...C.d)); }
    M.cam.position.copy(v); M.cam.up.set(0, 1, 0); M.cam.lookAt(L0); M.cam.rotateZ((mix(C.g || 0, C.g2 ?? (C.g || 0), kk) * Math.PI) / 180); M.cam.fov = mix(C.f || 36, C.f2 || C.f || 36, kk); M.cam.updateProjectionMatrix();
    const L = luzea(M, S.esc, C.luz || p.luz || 'dia', C.foco ? new THREE.Vector3(...C.foco) : L0, C.som || 9); const X = M.X; X.globalAlpha = 1; X.filter = 'none';
    X.drawImage(cielo(L), 0, 0);
    const lej = C.dof; if (lej) { // fondo desenfocado: primero lo lejano, después lo cercano con el fondo borroso detrás
      const far = M.cam.far; M.cam.near = lej[0]; M.cam.updateProjectionMatrix(); M.R.render(S.esc, M.cam); X.filter = `blur(${lej[1]}px)`; X.drawImage(M.R.domElement, -14, -24, W + 28, H + 48); X.filter = 'none'; M.cam.near = 0.05; M.cam.far = lej[0] + 0.02; M.cam.updateProjectionMatrix(); const g = S.esc.fog; S.esc.fog = null; M.R.render(S.esc, M.cam); S.esc.fog = g; X.drawImage(M.R.domElement, 0, 0); M.cam.far = far; M.cam.updateProjectionMatrix(); } else { M.R.render(S.esc, M.cam); X.drawImage(M.R.domElement, 0, 0); }
    p.encima && p.encima(X, s, k, S); const g = X.createRadialGradient(W / 2, H / 2, H * 0.36, W / 2, H / 2, H * 0.72); g.addColorStop(0, 'rgba(20,8,30,0)'); g.addColorStop(1, 'rgba(20,8,30,.2)'); X.fillStyle = g; X.fillRect(0, 0, W, H);
    if (C.blanco) { X.fillStyle = `rgba(255,250,235,${cl(C.blanco)})`; X.fillRect(0, 0, W, H); }
    if (!sinTexto) letra(X, subs(T), p.ys || 0.755); return M.out; };
  window.jpg = (f, q, esc, sinT) => { const c = window.cuadro(f, sinT); if (!esc || esc === 1) return c.toDataURL('image/jpeg', q || 0.95); const m = document.createElement('canvas'); m.width = W * esc; m.height = H * esc; const x = m.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(c, 0, 0, m.width, m.height); return m.toDataURL('image/jpeg', 0.88); };
  window.listo = true;
}
