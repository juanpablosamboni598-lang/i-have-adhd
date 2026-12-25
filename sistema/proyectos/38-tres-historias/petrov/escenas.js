// El hombre que evitó la guerra nuclear. Todos los tiempos en segundos del video (words.json).
import * as M from '/motor.js';
const { c, W, H, cl, mix, pr, oe, oc, ic, io, ob, rnd, ruido, clip, cubre, fondo, velo, rad, banda, letra, bloque, arco, ancho, plano, globo, ruta, proy, marca, fronteras, estrellas, polvo, icono, sub, filtro, sacude, croma, zum, destello, esquinas, rebanadas, silueta, AJ } = M;
const R = '#ff2a1c', V = '#8effb4', US = [-111.2, 47.5], MO = [37.6, 55.75]; let ENV;
export async function prepara() {
  await M.carga('petrov'); await M.globoListo(); await M.mapaListo('50m');
  await M.iconos(['bell-ringing', 'medal', 'satellite', 'urgent', 'phone', 'radioactive']); ENV = await (await fetch('/h/petrov/env.json')).json(); Object.assign(AJ, { grano: .17, vineta: .5, florece: .24 }); planos();
}
const N0 = async (k, u, z = 1, dx = 0, dy = 0, rot = 0) => cubre(await clip(k, u), z, dx, dy, rot);
const env = t => ENV[Math.max(0, Math.min(ENV.length - 1, Math.round(t * 120)))] || 0;

// Televisor real con otra imagen dentro. (x,y) = centro de su pantalla; e = escala
async function tele(t, e, x, y, dentro, brillo = 1) {
  const m = await clip('tv', t % 3.3); c.save(); c.translate(x, y); c.scale(e, e); c.translate(-967, -540); c.drawImage(m, 0, 0, 1920, 1080);
  if (e < 1.2) { const g = c.createLinearGradient(0, 0, 1920, 0); g.addColorStop(0, '#000'); g.addColorStop(.1, 'rgba(0,0,0,.25)'); g.addColorStop(.9, 'rgba(0,0,0,.25)'); g.addColorStop(1, '#000'); c.fillStyle = g; c.fillRect(0, 0, 1920, 1080); const v = c.createLinearGradient(0, 0, 0, 1080); v.addColorStop(0, '#000'); v.addColorStop(.1, 'rgba(0,0,0,0)'); v.addColorStop(.92, 'rgba(0,0,0,0)'); v.addColorStop(1, '#000'); c.fillStyle = v; c.fillRect(0, 0, 1920, 1080); }
  c.save(); c.beginPath(); c.moveTo(402, 122); c.quadraticCurveTo(960, 84, 1530, 120); c.quadraticCurveTo(1580, 540, 1528, 952); c.quadraticCurveTo(960, 996, 408, 958); c.quadraticCurveTo(356, 540, 402, 122); c.clip();
  c.fillStyle = '#000'; c.fillRect(340, 60, 1260, 960); await dentro(); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
  c.fillStyle = 'rgba(0,0,0,.16)'; for (let k = 90; k < 1000; k += 5) c.fillRect(340, k, 1260, 2); const y0 = 60 + ((t * 420) % 1300) - 200, g = c.createLinearGradient(0, y0, 0, y0 + 200); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(.5, 'rgba(255,255,255,.07)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(340, y0, 1260, 200);
  const s = c.createRadialGradient(967, 540, 380, 967, 540, 780); s.addColorStop(0, 'rgba(0,0,0,0)'); s.addColorStop(1, 'rgba(0,0,0,.75)'); c.fillStyle = s; c.fillRect(340, 60, 1260, 960); const l = c.createLinearGradient(400, 100, 1000, 700); l.addColorStop(0, 'rgba(255,255,255,.13)'); l.addColorStop(.4, 'rgba(255,255,255,.02)'); l.addColorStop(.41, 'rgba(255,255,255,0)'); c.fillStyle = l; c.fillRect(340, 60, 1260, 960); c.restore(); c.restore();
}
const enTV = (f) => { c.save(); c.translate(967, 540); c.scale(1 / 2.3, 1 / 2.3); f(); c.restore(); };      // coordenadas de pantalla completa dentro del televisor
function fondoGlobo(t, lo, la, d, o = {}) { fondo('#030208'); estrellas(200, t, .8); globo(lo, la, d, { noche: 1, tinte: o.tinte || [.75, .05, .03], aire: o.aire || [1, .12, .06], halo: .9, cy: o.cy ?? .5, cx: o.cx ?? .5, rot: o.rot || 0, lum: o.lum ?? 1.15 }); fronteras(o.lin || 'rgba(255,120,100,.75)', o.g || 1.7); }
function misil(p0, p1, i = 0, o = {}) { const A = [US[0] + (i % 3) * 3 - 3, US[1] - (i % 2) * 3], Z = [MO[0] + (rnd(i) - .5) * 14, MO[1] + (rnd(i + 5) - .5) * 8]; const p = ruta(A, Z, p0, p1, .16 + .04 * (i % 3), o.col || '#ff5a3a', o.g || 4.5, { cola: true }); if (p && p.ve) destello(p.x, p.y, 90, '255,210,170', 1); return p; }
const MIS = new Path2D('M0 -50 C9 -40 13 -28 13 -14 L13 24 L27 44 L27 52 L10 46 L7 54 L-7 54 L-10 46 L-27 52 L-27 44 L-13 24 L-13 -14 C-13 -28 -9 -40 0 -50 Z');
function cabeza(x, y, s, col, o = {}) { c.save(); c.translate(x, y); c.rotate(o.rot || 0); c.scale(s / 100, s / 100); c.fillStyle = col; if (o.brillo) { c.shadowColor = o.bcol || col; c.shadowBlur = o.brillo; c.fill(MIS); } c.fill(MIS); c.restore(); }
function numero(s, t, t0, y, tam, col = '#fff', o = {}) { const g = oe(pr(t, t0 - .034, t0 + .22)); if (t < t0 - .034) return; letra(s, 540, y, 'P', tam, col, { esc: mix(2.1, 1, g), blur: 26 * (1 - g), a: cl((t - t0 + .034) * 14), ...o }); }

function planos() {
  // 1 · Gancho: la explosión llena la pantalla… y resulta ser un televisor
  plano(0, 3.2, async (t, u) => {
    const k = io(pr(t, 2.12, 2.95)), e = mix(2.34 + u * .05, .80, k), y = mix(960, 800, k); fondo('#050304'); if (k > 0) rad(540, 800, 1000, [[0, `rgba(255,120,30,${.30 * k})`], [1, 'rgba(255,60,0,0)']]);
    await tele(t, e, 540, y, async () => {
      const m = await clip('hongo', u); cubre2(m, 340, 60, 1260, 960, 1.02 + u * .03); c.fillStyle = 'rgba(30,0,0,.30)'; c.fillRect(340, 60, 1260, 960);
      enTV(() => { const g = 1 + .10 * Math.exp(-Math.max(0, t - 1.5) * 9) * (t > 1.5 ? 1 : 0); bloque(t, [[['Una', 0, 'S', 96], ['noche,', .1, 'S', 96]], [['un', .85, 'S', 96], ['hombre', 1.0, 'S', 96], ['vio', 1.24, 'S', 96]]], { x: 0, y: -330, sombra: .9 }); c.scale(g, g); letra('EL FIN', 0, -88, 'P', 214, '#fff', { sombra: .8 }); letra('DEL MUNDO', 0, 88, 'P', 128, t > 1.9 ? '#fff' : '#fff', { sombra: .8 }); });
    });
    if (k > .1) bloque(t, [[['en', 2.14, 'S', 104], ['una', 2.28, 'S', 104]], [['pantalla.', 2.40, 'P', 124]]], { y: 1290, sombra: .6 });
    filtro('tubo', .55 * (1 - k), t);
  }, { aj: { florece: .3 }, sal: ['falla', 3] });
  // 2 · La silueta contra la luz
  plano(3.2, 4.66, async (t, u) => {
    await N0('hombre', u, 1.03 + u * .05); const g = oe(pr(t, 3.65, 3.9)); if (t > 3.65) { c.save(); c.globalCompositeOperation = 'multiply'; letra('NO', 540, 850, 'P', mix(900, 430, g), R, { blur: 30 * (1 - g), sy: 1.32 }); c.restore(); }
    bloque(t, [[['y', 3.22, 'S', 120], ['decidió', 3.29, 'S', 120]]], { y: 385 }); bloque(t, [[['creerlo.', 3.9, 'P', 132]]], { y: 1392 });
  }, { ent: ['golpe', 5], aj: { vineta: .6 } });
  // 3 · 1983
  plano(4.66, 6.72, async (t, u) => {
    await N0('bandera', u, 1.32 + u * .05, 40, 40, -.03); velo('#7a0000', .35, 'multiply'); velo('#1a0000', .25); const k = pr(t, 4.68, 5.02), n = Math.round(mix(2026, 1983, oc(k))), q = t > 5.02 ? Math.exp(-(t - 5.02) * 12) : 0;
    letra(String(n), 540, 860, 'P', 292, '#fff', { sy: 2.05 + q * .25, sx: 1 + q * .06, sombra: .6, blur: k < 1 ? 5 : 0 }); sub(t, [['26', 5.62], ['de', 5.70], ['septiembre', 5.78]], 1260, { e: 'S', tam: 92 }); if (q > .05) croma(18 * q);
  }, { ent: ['sube', 5], sal: ['zoom', 4] });
  // 4 · Búnker y Moscú
  plano(6.72, 7.64, async (t, u) => { await N0('pasillo', u, 1.02 + u * .12); bloque(t, [[['un', 6.74, 'S', 104]], [['BÚNKER', 6.87, 'P', 172]], [['secreto', 7.14, 'S', 150, R]]], { y: 900, sombra: .9 }); }, { ent: ['zoom', 6], sal: ['zoom', 3], aj: { florece: .4 } });
  plano(7.64, 8.62, async (t, u, d) => {
    const k = io(u / d * 1.05); fondo('#02030a'); estrellas(200, t); globo(mix(10, 37.6, k), mix(35, 55, k), mix(7.5, 3.1, k), { noche: 1, cy: .5, halo: 1 }); fronteras('rgba(140,190,255,.55)', 1.8); marca(...MO, t);
    bloque(t, [[['cerca', 7.66, 'S', 110], ['de', 7.88, 'S', 110]], [['MOSCÚ', 8.06, 'P', 176]]], { y: 1230 });
  }, { ent: ['zoom', 5], sal: ['izq', 4] });
  // 5 · Petrov
  plano(8.62, 10.42, async (t, u) => {
    const m = await clip('control', u); cubre(m, 1.02, mix(150, -150, u / 1.8)); velo('#061018', .45); banda(900, 620, .55); const g = oe(pr(t, 9.17, 9.6)); esquinas(150, 560, 930 - 0, 1240, `rgba(255,255,255,${.9 * g})`, 70 * g, 6);
    bloque(t, [[['De', 8.66, 'S', 86], ['guardia', 8.71, 'S', 86], ['está', 9.0, 'S', 86]]], { y: 655 }); bloque(t, [[['Stanislav', 9.17, 'S', 176]], [['PETROV', 9.68, 'P', 186]]], { y: 900 });
    if (t > 9.8) { const s = 'TENIENTE CORONEL', n = Math.floor((t - 9.8) * 40); letra(s.slice(0, n) + (n < s.length ? '_' : ''), 540, 1130, 'M', 74, V, { brillo: 18 }); }
  }, { ent: ['izq', 6] });
  // 6 · Alarma
  plano(10.42, 12.32, async (t, u) => {
    fondo('#050000'); const on = t > 11.55, w = t * 5.2; if (on) { const s = .5 + .5 * Math.sin((t - 11.55) * 13 + 1.57); rad(540, 760, 1500, [[0, `rgba(255,30,12,${.45 + .5 * s})`], [.5, `rgba(170,0,0,${.35 + .4 * s})`], [1, 'rgba(40,0,0,0)']]); for (const o of [0, Math.PI]) { c.save(); c.translate(540, 700); c.rotate(w + o); const g = c.createLinearGradient(0, 0, 1500, 0); g.addColorStop(0, 'rgba(255,190,160,.75)'); g.addColorStop(1, 'rgba(255,40,20,0)'); c.fillStyle = g; c.globalCompositeOperation = 'screen'; c.beginPath(); c.moveTo(0, 0); c.lineTo(1500, -330); c.lineTo(1500, 330); c.fill(); c.restore(); } }
    if (t < 11.16) bloque(t, [[['De', 10.44, 'S', 150], ['pronto,', 10.49, 'S', 150]]], { y: 930 });
    if (t >= 11.16) { icono('bell-ringing', 540, 700 + ruido(t * 20) * (on ? 10 : 2), 300, '#fff', { brillo: 60, bcol: R, p: pr(t, 11.16, 11.55), rot: on ? Math.sin(t * 42) * .12 : 0, g: 1.3 }); bloque(t, [[['suena', 11.18, 'S', 116], ['la', 11.47, 'S', 116]]], { y: 975 }); numero('ALARMA', t, 11.59, 1135, 176, '#fff', { sombra: .5 }); }
    if (on) sacude(13 * Math.exp(-(t - 11.55) * 3) + 3, t);
  }, { sal: ['golpe', 3], aj: { florece: .4 } });
  // 7 · La pantalla roja
  plano(12.32, 13.06, async (t, u) => { await N0('tvroja', u, 1.05 + u * .5, 0, -40 * u); velo('#ff1500', .25 + .5 * u, 'multiply'); bloque(t, [[['La', 12.35, 'S', 124], ['pantalla', 12.42, 'S', 124]]], { y: 420 }); bloque(t, [[['se', 12.73, 'P', 104], ['pone', 12.93, 'P', 104]]], { y: 1370 }); }, { ent: ['golpe', 5] });
  plano(13.06, 13.94, async (t, u) => { fondo(R); rad(540, 850, 1100, [[0, 'rgba(255,120,80,.65)'], [1, 'rgba(150,0,0,.75)']]); const g = oe(pr(t, 13.03, 13.3)); c.save(); c.translate(540, 850); c.scale(mix(1.7, 1, g) + u * .06, mix(1.7, 1, g) + u * .06); c.font = '800 330px InterCir'; c.letterSpacing = '-10px'; c.textAlign = 'center'; c.fillStyle = '#140000'; c.fillText('ПУСК', 0, 116); c.restore(); bloque(t, [[['ROJA.', 13.1, 'P', 150]]], { y: 545, sombra: .25 }); sub(t, [['«Lanzamiento»', 13.36]], 1110, { e: 'S', tam: 96, sombra: .2 }); filtro('tubo', .9, t); sacude(10 * Math.exp(-u * 6), t); }, { sal: ['falla', 3], aj: { vineta: .3, florece: .15 } });
  // 8 · Lanzamiento desde Estados Unidos
  plano(13.94, 15.30, async (t, u) => { const k = oc(u / 1.4); fondoGlobo(t, mix(-100, -78, k), mix(44, 58, k), mix(4.0, 6.4, k), { cy: .42 }); marca(...US, t); misil(0, mix(0, .42, ic(pr(t, 14.6, 15.4))), 0); bloque(t, [[['Estados', 13.98, 'P', 118], ['Unidos', 14.28, 'P', 118]], [['acaba', 14.62, 'S', 112], ['de', 14.89, 'S', 112], ['lanzar', 15.06, 'S', 112]]], { y: 1265 }); }, { ent: ['zoom', 6], sal: ['golpe', 3] });
  plano(15.30, 16.52, async (t, u) => {
    const z = 1.04 + u * .10, m = await clip('cohete', u + .35), f = g => cubre(m, z, 0, 0, 0, g); f(c); velo('#000', .15); bloque(t, [[['un', 15.32, 'S', 110], ['misil', 15.39, 'S', 110]]], { y: 360 }); numero('NUCLEAR', t, 15.66, 690, 168, R); if (t > 15.6) c.drawImage(silueta(f, 150, 60, true), 0, 0, W, H); sacude(9 * Math.exp(-u * 1.5), t);
  }, { ent: ['golpe', 5], aj: { florece: .45 } });
  // 9 · Otro, y otro, y otro
  plano(16.52, 17.44, async (t, u) => { fondoGlobo(t, -70 + u * 14, 62, 6.2 - u * .5, { cy: .5, rot: -.15 }); misil(.0, .5 + u * .06, 0); misil(0, ic(pr(t, 16.68, 17.6)) * .55, 1); bloque(t, [[['Luego', 16.54, 'S', 120]]], { y: 560 }); numero('OTRO.', t, 16.72, 740, 190); letra('2', 540, 1235, 'P', 300, R, { brillo: 50, a: cl((t - 16.72) * 20) }); }, { ent: ['izq', 5], sal: ['golpe', 2] });
  plano(17.44, 18.26, async (t, u) => { await N0('fuego', u, 1.25 + u * .25, -60, 60); bloque(t, [[['Y', 17.49, 'S', 130]]], { y: 520 }); numero('OTRO.', t, 17.61, 700, 214); letra('3', 540, 1235, 'P', 330, R, { brillo: 50, a: cl((t - 17.61) * 20) }); sacude(7, t); }, { ent: ['golpe', 5], sal: ['golpe', 2], aj: { florece: .5 } });
  plano(18.26, 19.14, async (t, u) => { fondoGlobo(t, 20 - u * 10, 66, 4.6 - u * .6, { cy: .55, rot: .3 }); for (let i = 0; i < 4; i++) misil(.25, .62 + .1 * ((i * 3) % 4) / 4 + u * .12 - (i === 3 ? .1 : 0), i, { g: 6 }); marca(...MO, t, '255,255,255', 18); bloque(t, [[['Y', 18.29, 'S', 140]]], { y: 480 }); numero('OTRO.', t, 18.41, 670, 240); letra('4', 540, 1240, 'P', 360, R, { brillo: 60, a: cl((t - 18.41) * 20) }); }, { ent: ['golpe', 5], sal: ['negro', 2] });
  // 10 · Cinco
  plano(19.14, 20.30, async (t, u) => {
    fondo('#000'); if (t < 19.18) return; const g = oe(pr(t, 19.18, 19.45)), e = mix(1.7, 1, g) + (t - 19.2) * .05; const X = M.lz(W, H), x = X.getContext('2d'); x.save(); x.translate(540, 760); x.scale(e, e); letra('5', 0, 0, 'P', 980, '#fff', {}, x); x.restore(); x.globalCompositeOperation = 'source-in'; const m = await clip('hongo', .6 + u); cubre(m, 1.1, 0, -40, 0, x); c.save(); c.shadowColor = '#ff6a1a'; c.shadowBlur = 90; c.drawImage(X, 0, 0); c.restore();
    for (let i = 0; i < 5; i++) { const q = ob(pr(t, 19.3 + i * .07, 19.55 + i * .07)); if (q > 0) cabeza(300 + i * 120, 1330, 120 * q, R, { brillo: 40 }); } if (u < .3) croma(16 * (1 - u / .3));
  }, { aj: { florece: .4 } });
  // 11 · Avisar
  plano(20.30, 21.62, async (t, u) => { await N0('tel', .1 + u * .8, 1.02 + u * .10, 0, -30); banda(480, 300, .5); bloque(t, [[['Su', 20.32, 'S', 122], ['trabajo', 20.43, 'S', 122], ['es', 20.79, 'S', 122]], [['AVISAR.', 21.02, 'P', 170]]], { y: 520 }); const g = oe(pr(t, 21.1, 21.45)); c.fillStyle = R; c.fillRect(200, 655, 680 * g, 12); }, { ent: ['baja', 6], aj: { florece: .35 } });
  // 12 · Responder con todo
  plano(21.62, 23.16, async (t, u) => {
    fondoGlobo(t, mix(70, 30, u / 1.6), 58, mix(4.2, 6.4, oc(u / 1.5)), { cy: .45 }); const q = pr(t, 22.55, 23.3); for (let i = 0; i < 46; i++) { const s = rnd(i) * .45, p = cl((q - s) / .55); if (p <= 0) continue; const A = [mix(32, 95, rnd(i + 3)), mix(51, 62, rnd(i + 4))], Z = [mix(-120, -75, rnd(i + 5)), mix(32, 47, rnd(i + 6))]; ruta(A, Z, Math.max(0, p * .9 - .5), p * .9, .1 + .18 * rnd(i + 7), i % 4 ? '#ff4a30' : '#ffd9c8', 3, { cola: true, n: 34 }); }
    marca(...MO, t); bloque(t, [[['Y', 21.68, 'S', 104], ['si', 21.75, 'S', 104], ['avisa,', 21.85, 'S', 104]], [['su', 22.26, 'S', 104], ['país', 22.38, 'S', 104], ['puede', 22.57, 'S', 104]], [['RESPONDER', 22.81, 'P', 128]]], { y: 1220 });
  }, { ent: ['zoom', 6] });
  plano(23.16, 24.10, async (t, u) => { const q = ['cohete', 'fuego', 'calle', 'cohete', 'hongo', 'fuego', 'hongo2'][Math.min(6, Math.floor(u / .134))]; await N0(q, q === 'hongo2' ? 1.35 : q === 'calle' ? .4 + u : .2 + u, 1.1 + (u % .134) * 1.2); velo('#ff1400', .28, 'multiply'); bloque(t, [[['CON', 23.18, 'P', 190]], [['TODO.', 23.35, 'P', 236]]], { y: 860, sombra: .8 }); if (Math.floor(u / .067) % 4 === 1) M.niega(); sacude(8, t); }, { ent: ['golpe', 4], sal: ['luz', 5], aj: { florece: .4 } });
  // 13 · No queda nada
  plano(24.10, 25.76, async (t, u) => {
    if (t < 24.95) { await N0('ciudad', u, 1.05 + u * .06); velo('#02060f', .35); banda(860, 420, .5); bloque(t, [[['Y', 24.15, 'S', 124], ['después', 24.21, 'S', 124]], [['de', 24.48, 'S', 124], ['eso,', 24.67, 'S', 124]]], { y: 860 }); }
    else { await N0('hongo2', .95 + (t - 24.95) * .8, 1.02 + (t - 24.95) * .1); velo('#fff', Math.exp(-(t - 24.95) * 5)); bloque(t, [[['no', 25.48, 'S', 150, '#1a0500'], ['queda', 25.6, 'S', 150, '#1a0500']]], { y: 860, sombra: 0 }); sacude(16 * Math.exp(-(t - 24.95) * 1.6), t); }
  }, { ent: ['luz', 8], aj: { florece: .4 } });
  plano(25.76, 26.92, async (t, u) => { fondo('#000'); polvo(t, 70, '255,190,150', .55, -40); letra('nada.', 540, 900, 'S', 130, '#fff', { a: 1 - ic(pr(t, 26.5, 26.92)), brillo: 12 }); }, { aj: { florece: .2 } });
  // 14 · Algo no encaja
  plano(26.92, 28.12, async (t, u) => {
    fondo('#f4f1ea'); bloque(t, [[['Pero', 26.95, 'S', 150, '#111'], ['algo', 27.06, 'S', 150, '#111']]], { y: 720, sombra: 0 }); if (t > 27.22) { const g = oe(pr(t, 27.22, 27.45)); letra('NO', 540, 890, 'P', 150, '#111', { a: g, esc: mix(1.2, 1, g) }); }
    if (t > 27.34) { const L = 'ENCAJA', w = [...L].map(k => ancho(k, 'P', 168) + 8), T = w.reduce((a, b) => a + b, 0); let x = 540 - T / 2; [...L].forEach((k, i) => { const cae = i === 2, q = ob(pr(t, 27.34 + i * .025, 27.6 + i * .025)), f = cae ? io(pr(t, 27.58, 27.9)) : 0; letra(k, x + w[i] / 2 + f * 10, 1060 + 50 * (1 - q) + f * 96, 'P', 168, cae ? R : '#111', { a: cl(q * 2), rot: f * .42 + (cae ? Math.sin(t * 9) * .02 : 0) }); if (cae && f > .2) { c.save(); c.globalAlpha = f; c.setLineDash([12, 10]); M.caja(x - 2, 990, w[i] + 2, 140, 10, 'rgba(255,42,28,.8)', 4); c.restore(); } x += w[i]; }); }
  }, { ent: ['neg', 2], claro: true, aj: { vineta: .18, florece: 0, grano: .12 } });
  // 15 · Solo cinco misiles
  plano(28.12, 31.44, async (t, u) => {
    fondo('#07070a'); const k = io(pr(t, 29.7, 30.5)), esc = mix(1.0, 1.55, k) + u * .012; c.save(); c.translate(540, 960); c.scale(esc, esc); c.translate(-540, mix(-960, -1130, k)); const rojos = [[5, 14], [7, 15], [6, 16], [8, 17], [5, 17]];
    for (let f = 0; f < 27; f++) for (let j = 0; j < 14; j++) { const on = rojos.some(([a, b]) => a === j && b === f), d = Math.hypot(j - 6.5, (f - 13) * .8), q = cl((u - d * .035) * 7); if (q <= 0) continue; const enc = on && t > 30.08; if (enc) continue; cabeza(72 + j * 72, 40 + f * 72, 52 * q, `rgba(255,255,255,${mix(.42, .13, k)})`); }
    if (t > 30.08) rojos.forEach(([j, f], i) => { const q = ob(pr(t, 30.08 + i * .06, 30.35 + i * .06), 3); if (q > 0) cabeza(72 + j * 72, 40 + f * 72, 66 * q, R, { brillo: 50 }); }); c.restore();
    if (t < 29.86) { banda(900, 460, .92 * oe(u * 3), '7,7,10'); bloque(t, [[['¿Quién', 28.17, 'S', 128], ['empieza', 28.32, 'S', 128]], [['una', 28.58, 'S', 128], ['guerra', 28.77, 'S', 128]], [['NUCLEAR...', 28.94, 'P', 138]]], { y: 900 }); }
    else { banda(560, 300, .85, '7,7,10'); bloque(t, [[['con', 29.4, 'S', 112], ['solo', 29.9, 'S', 112]], [['CINCO', 30.13, 'P', 176, R], ], [['misiles?', 30.43, 'S', 150]]], { y: 560 }); }
  }, { ent: ['luz', 4], aj: { florece: .3 } });
  // 16 · La computadora insiste
  plano(31.44, 32.74, async (t, u) => {
    fondo('#01140a'); rad(540, 860, 1000, [[0, 'rgba(30,150,80,.5)'], [1, 'rgba(0,20,10,0)']]); const L = [['> ATAQUE DETECTADO', 31.46], ['> OBJETIVOS: 5', 31.72], ['> FIABILIDAD: MÁXIMA', 31.95]]; L.forEach(([s, a], i) => { const n = Math.floor((t - a) * 70); if (n > 0) letra(s.slice(0, n) + (n < s.length ? '█' : ''), 178, 640 + i * 108, 'M', 88, V, { al: 'i', brillo: 26 }); });
    if (t > 32.02 && Math.floor((t - 32.02) * 9) % 2 === 0) { M.caja(170, 1000, 740, 140, 4, V); letra('CONFIRMADO', 540, 1070, 'M', 120, '#01140a'); } sub(t, [['La', 31.51], ['computadora', 31.56], ['insiste.', 32.02]], 1310, { e: 'S', tam: 104 }); filtro('tubo', 1, t);
  }, { ent: ['falla', 4], sal: ['falla', 3], aj: { florece: .5 } });
  // 17 · El radar no ve nada
  plano(32.74, 34.06, async (t, u) => {
    fondo('#010a07'); const x = 540, y = 830, r = 400, a = u * 4.4 - 1.2; rad(x, y, 620, [[0, 'rgba(20,120,70,.35)'], [1, 'rgba(0,20,10,0)']]); c.save(); c.strokeStyle = 'rgba(120,255,180,.5)'; c.lineWidth = 2.5; for (const k of [.25, .5, .75, 1]) { c.beginPath(); c.arc(x, y, r * k, 0, 7); c.stroke(); } for (let k = 0; k < 72; k++) { const g = k / 72 * Math.PI * 2, l = k % 6 ? 14 : 30; c.beginPath(); c.moveTo(x + Math.cos(g) * r, y + Math.sin(g) * r); c.lineTo(x + Math.cos(g) * (r + l), y + Math.sin(g) * (r + l)); c.stroke(); } c.beginPath(); c.moveTo(x - r, y); c.lineTo(x + r, y); c.moveTo(x, y - r); c.lineTo(x, y + r); c.stroke();
    const g = c.createConicGradient(a - 1.3, x, y); g.addColorStop(0, 'rgba(90,255,160,0)'); g.addColorStop(1.3 / (2 * Math.PI) - .001, 'rgba(120,255,180,.75)'); g.addColorStop(1.3 / (2 * Math.PI), 'rgba(90,255,160,0)'); c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.strokeStyle = '#d6ffe6'; c.lineWidth = 6; c.shadowColor = V; c.shadowBlur = 30; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r); c.stroke(); c.restore();
    letra('nada.', x, y, 'S', 190, '#fff', { a: cl((t - 33.44) * 12), brillo: 30, bcol: V }); bloque(t, [[['El', 32.78, 'S', 112], ['radar', 32.88, 'P', 112], ['no', 33.12, 'S', 112], ['ve', 33.36, 'S', 112]]], { y: 1345 });
  }, { ent: ['falla', 3], sal: ['zoom', 4], aj: { florece: .45 } });
  // 18 · Tiene minutos
  plano(34.06, 35.44, async (t, u) => {
    fondo('#0a0000'); rad(540, 850, 1000, [[0, 'rgba(190,14,6,.6)'], [1, 'rgba(20,0,0,0)']]); const x = 540, y = 850, r = 330, p = 1 - u / 1.5; c.save(); for (let k = 0; k < 60; k++) { const g = k / 60 * Math.PI * 2 - Math.PI / 2, on = k / 60 < p; c.strokeStyle = on ? '#fff' : 'rgba(255,255,255,.18)'; c.lineWidth = k % 5 ? 5 : 11; c.beginPath(); c.moveTo(x + Math.cos(g) * r, y + Math.sin(g) * r); c.lineTo(x + Math.cos(g) * (r - (k % 5 ? 26 : 46)), y + Math.sin(g) * (r - (k % 5 ? 26 : 46))); c.stroke(); } c.shadowColor = R; c.shadowBlur = 40; c.strokeStyle = R; c.lineWidth = 12; c.lineCap = 'round'; const g = -Math.PI / 2 + p * Math.PI * 2; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(g) * r * .78, y + Math.sin(g) * r * .78); c.stroke(); c.strokeStyle = '#fff'; c.lineWidth = 16; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(-1.2 + u * .1) * r * .5, y + Math.sin(-1.2 + u * .1) * r * .5); c.stroke(); c.fillStyle = '#fff'; c.beginPath(); c.arc(x, y, 18, 0, 7); c.fill(); c.restore();
    bloque(t, [[['Y', 34.1, 'S', 124], ['él', 34.2, 'S', 124], ['tiene', 34.31, 'S', 124]]], { y: 400 }); numero('MINUTOS.', t, 34.55, 1310, 148);
  }, { ent: ['zoom', 5], aj: { florece: .4 } });
  // 19 · El teléfono
  plano(35.44, 37.14, async (t, u) => { await N0('tel', 2.1 + u * 1.25, 1.10 + u * .10, 0, -20); banda(420, 330, .55); if (t < 36.38) bloque(t, [[['Toma', 35.49, 'P', 160]], [['el', 35.66, 'S', 128], ['teléfono', 35.72, 'S', 128]]], { y: 470 }); else bloque(t, [[['y', 36.1, 'S', 150], ['dice:', 36.41, 'S', 150]]], { y: 470 }); }, { ent: ['baja', 6], aj: { florece: .35 } });
  plano(37.14, 38.62, async (t, u) => {
    fondo('#000'); c.save(); c.strokeStyle = '#fff'; c.lineCap = 'round'; c.lineWidth = 9; c.shadowColor = '#fff'; c.shadowBlur = 18; const n = 41; for (let i = 0; i < n; i++) { const k = i - (n - 1) / 2, e = env(t - Math.abs(k) * .017), h = 14 + 250 * Math.pow(e, .8) * Math.exp(-Math.pow(k / 15, 2)); c.globalAlpha = 1 - Math.abs(k) / 30; c.beginPath(); c.moveTo(540 + k * 17.5, 1240 - h / 2); c.lineTo(540 + k * 17.5, 1240 + h / 2); c.stroke(); } c.restore();
    letra('“', 230, 590, 'P', 260, R); bloque(t, [[['Es', 37.2, 'S', 140], ['una', 37.3, 'S', 140]], [['FALSA', 37.44, 'P', 218]], [['ALARMA', 37.78, 'P', 178]]], { y: 830, sombra: 0 });
  }, { ent: ['luz', 4], aj: { florece: .3 } });
  // 20 · No estaba seguro
  plano(38.62, 39.54, async (t, u) => { await N0('luzp', u, 1.05 + u * .08); const f = .5 + .5 * Math.sin(t * 31) * Math.sin(t * 13); velo('#000', .35 + .35 * f); bloque(t, [[['No', 38.65, 'S', 160], ['estaba', 38.73, 'S', 160]], [['SEGURO.', 38.95, 'P', 164, '#fff', { blur: 9 * Math.abs(Math.sin((t - 38.9) * 5.2)) }]]], { y: 900, sombra: .8 }); }, { ent: ['negro', 4], sal: ['negro', 3] });
  // 21 · Los misiles en camino
  plano(39.54, 42.04, async (t, u) => {
    const k = u / 2.5; fondoGlobo(t, mix(-40, 20, io(k)), mix(76, 62, k), mix(6.4, 3.9, io(k)), { cy: mix(.56, .40, io(k)), rot: mix(-.5, -.1, k) }); for (let i = 0; i < 5; i++) misil(.02, mix(.30, .88, k) - (i % 3) * .035, i, { g: 6 }); marca(...MO, t, '255,255,255', 20);
    if (t < 40.34) bloque(t, [[['Si', 39.58, 'S', 120], ['se', 39.7, 'S', 120]], [['EQUIVOCABA,', 39.83, 'P', 124]]], { y: 460 }); else bloque(t, [[['los', 40.38, 'S', 112], ['misiles', 40.45, 'P', 112]], [['ya', 40.79, 'S', 112], ['venían', 40.99, 'S', 112]], [['EN', 41.27, 'P', 140, R], ['CAMINO.', 41.39, 'P', 140, R]]], { y: 1230 }); if (t > 41.39) sacude(8, t);
  }, { ent: ['zoom', 6], sal: ['negro', 2] });
  // 22 · Cuelga y espera
  plano(42.04, 43.78, async (t, u) => { await N0('tel', 8.6 - u * 1.2, 1.12 + u * .05, 0, -20); velo('#000', .15 + .8 * ic(pr(t, 42.9, 43.78))); banda(420, 330, .5); bloque(t, [[['Cuelga', 42.07, 'P', 168]], [['y', 42.4, 'S', 150], ['espera.', 42.73, 'S', 150]]], { y: 480 }); }, { ent: ['golpe', 5] });
  // 23 · Un minuto. Otro. Silencio.
  plano(43.78, 46.34, async (t, u) => {
    fondo('#000'); const s = t < 45.05 ? Math.min(60, 60 * oc(pr(t, 43.9, 44.75))) : 60 + 60 * oc(pr(t, 45.05, 45.9)), m = Math.floor(s / 60), q = Math.floor(s % 60), on = Math.exp(-Math.max(0, (t - 43.85) % 1.24) * 2.2); rad(540, 860, 900, [[0, `rgba(150,10,4,${.18 + .30 * on})`], [1, 'rgba(0,0,0,0)']]);
    c.save(); c.lineWidth = 7; c.strokeStyle = 'rgba(255,255,255,.14)'; c.beginPath(); c.arc(540, 860, 330, 0, 7); c.stroke(); c.strokeStyle = R; c.shadowColor = R; c.shadowBlur = 40; c.lineCap = 'round'; c.beginPath(); c.arc(540, 860, 330, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * ((s % 60) / 60 || (s > 0 ? 1 : .001))); c.stroke(); c.restore(); letra(`${m}:${String(q).padStart(2, '0')}`, 540, 860, 'P', 210, '#fff', { brillo: 14 });
    if (t < 45.05) bloque(t, [[['Un', 43.85, 'S', 130], ['minuto.', 43.96, 'S', 130]]], { y: 1300 }); else bloque(t, [[['Otro.', 45.09, 'S', 130]]], { y: 1300 });
  }, { aj: { florece: .35 } });
  plano(46.34, 47.70, async (t, u) => { fondo('#000'); c.save(); c.strokeStyle = '#fff'; c.lineWidth = 5; c.shadowColor = '#fff'; c.shadowBlur = 22; c.beginPath(); for (let i = 0; i <= 200; i++) { const x = 173 + i * 3.67, k = i / 200, h = 170 * Math.exp(-u * 9) * Math.sin(i * .9) * Math.exp(-Math.pow((k - .5) * 5, 2)); i ? c.lineTo(x, 1050 + h) : c.moveTo(x, 1050 + h); } c.stroke(); c.restore(); letra('Silencio.', 540, 880, 'S', 170, '#fff', { a: cl((t - 46.38) * 8) * (1 - ic(pr(t, 47.3, 47.7))), brillo: 10 }); }, { aj: { florece: .25 } });
  // 24 · No cayó nada
  plano(47.70, 49.08, async (t, u) => { await N0('moscu', u, 1.10 - u * .04, 0, 40); banda(1290, 260, .6); bloque(t, [[['No', 47.74, 'S', 190], ['cayó', 47.85, 'S', 190]], [['NADA.', 48.09, 'P', 190]]], { y: 1250, sombra: .7 }); }, { ent: ['luz', 14], aj: { florece: .4, vineta: .3 } });
  // 25 · El satélite
  plano(49.08, 50.86, async (t, u) => { await N0('sat', u, 1.08 + u * .05); const g = oe(pr(t, 49.9, 50.2)); if (t > 49.88) esquinas(540 - 370 * g, 960 - 360 * g, 540 + 350 * g, 960 + 270 * g, '#fff', 70, 6); bloque(t, [[['¿Sabes', 49.12, 'S', 118], ['qué', 49.36, 'S', 118]], [['había', 49.48, 'S', 118], ['visto', 49.58, 'S', 118]]], { y: 420 }); banda(1325, 220, .7); bloque(t, [[['el', 49.82, 'S', 118]], [['SATÉLITE?', 49.92, 'P', 142]]], { y: 1325 }); }, { ent: ['der', 6], sal: ['luz', 6], aj: { florece: .35 } });
  // 26 · El sol
  plano(50.86, 51.66, async (t, u) => { await N0('sol', u, 1.2 + u * .15, -120, 0); velo('#e08a3c', .75, 'multiply'); destello(600, 800, 800, '255,215,150', .55); bloque(t, [[['El', 50.91, 'S', 260]], [['SOL.', 51.02, 'P', 300]]], { y: 860, sombra: .45 }); }, { ent: ['luz', 9], aj: { florece: .6, vineta: .25 } });
  plano(51.66, 53.28, async (t, u) => {
    const m = await clip('nubes', u), z = 1.06 + u * .05; cubre(m, z); velo('#8d8fa6', .85, 'multiply'); destello(470, 610, 700, '255,235,205', .22); const X = M.lz(W, H), x = X.getContext('2d'), y = mix(1240, 900, oe(pr(t, 52.02, 52.9))); if (t > 52.02) { letra('NUBES.', 540, y, 'P', 236, '#fff', { sombra: .25, sy: 1.25 }, x); x.globalCompositeOperation = 'destination-out'; const g = x.createLinearGradient(0, 960, 0, 1110); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, '#000'); x.fillStyle = g; x.fillRect(0, 960, W, H); c.drawImage(X, 0, 0); }
    bloque(t, [[['reflejado', 51.69, 'S', 170]], [['en', 52.12, 'S', 130], ['las', 52.19, 'S', 130]]], { y: 560, sombra: .5 });
  }, { ent: ['zoom', 6], aj: { florece: .45, vineta: .3 } });
  // 27 · Secreto
  plano(53.28, 55.26, async (t, u) => {
    fondo('#1a0d08'); rad(540, 800, 1200, [[0, 'rgba(120,70,40,.6)'], [1, 'rgba(10,4,2,0)']]); const g = oe(pr(t, 53.28, 53.7)), h = pr(t, 53.8, 53.9); c.save(); c.translate(540, mix(2100, 868, g)); c.rotate(-.045 + u * .012); c.scale(.80 + u * .015, .80 + u * .015); c.shadowColor = 'rgba(0,0,0,.7)'; c.shadowBlur = 80; c.shadowOffsetY = 30; M.caja(-370, -540, 740, 1080, 6, '#e9dfc8'); c.shadowColor = 'transparent';
    for (let i = 0; i < 300; i++) { c.fillStyle = `rgba(90,60,20,${.05 * rnd(i)})`; c.fillRect(-370 + rnd(i + 1) * 740, -540 + rnd(i + 2) * 1080, 3, 3); } letra('INFORME 26·09·83', -310, -460, 'M', 64, '#2a2118', { al: 'i' }); c.fillStyle = '#2a2118'; c.fillRect(-310, -415, 620, 5); for (let i = 0; i < 13; i++) { const y = -350 + i * 62; let x = -310; for (let j = 0; x < 300; j++) { const w = Math.min(310 - x, 60 + rnd(i * 9 + j) * 150), neg = rnd(i * 5 + j * 3) > .45; if (neg) { const q = oe(pr(t, 53.35 + i * .03, 53.55 + i * .03)); c.fillStyle = '#0c0a08'; c.fillRect(x, y, w * q, 34); } else { c.fillStyle = 'rgba(42,33,24,.42)'; c.fillRect(x, y + 9, w, 5); c.fillRect(x, y + 23, w * .8, 5); } x += w + 14; } }
    if (h > 0) { const q = mix(2.6, 1, oe(h * 1.4)); c.save(); c.translate(0, -20); c.rotate(-.2); c.scale(q, q); c.globalAlpha = cl(h * 3) * .94; c.globalCompositeOperation = 'multiply'; M.caja(-330, -105, 660, 210, 14, '#c3140a', 16); letra('SECRETO', 0, 0, 'P', 142, '#c3140a'); c.restore(); } c.restore();
    sub(t, [['Lo', 53.31], ['guardaron', 53.4], ['en', 53.73]], 345, { e: 'S', tam: 112 }); bloque(t, [[['durante', 54.2, 'S', 118], ['AÑOS.', 54.36, 'P', 118]]], { y: 1395, sombra: .6 }); if (t > 53.86) sacude(15 * Math.exp(-(t - 53.86) * 8), t);
  }, { ent: ['sube', 5], aj: { florece: .15 } });
  // 28 · Nadie lo premió
  plano(55.26, 56.66, async (t, u) => { fondo('#000'); const ap = 1 - io(pr(t, 55.75, 56.3)); rad(540, 700, 700, [[0, `rgba(255,190,80,${.28 * ap})`], [1, 'rgba(0,0,0,0)']]); icono('medal', 540, 700, 430, ap > .5 ? '#ffd27a' : '#fff', { p: pr(t, 55.26, 55.7), brillo: 60 * ap + .1, bcol: '#ffb43a', a: mix(.16, 1, ap), g: 1.1 }); bloque(t, [[['NADIE', 55.31, 'P', 176]], [['lo', 55.62, 'S', 140], ['premió.', 55.73, 'S', 140]]], { y: 1190, sombra: 0 }); }, { ent: ['negro', 4], aj: { florece: .35 } });
  // 29 · El mundo siguió durmiendo
  plano(56.66, 58.74, async (t, u) => { fondo('#01020a'); estrellas(320, t, 1); globo(mix(20, 48, u / 2.1), 34, mix(6.6, 7.6, u / 2.1), { noche: 1, cy: .56, aire: [.25, .5, 1], halo: 1.1, lum: 1.25 }); bloque(t, [[['Esa', 56.71, 'S', 118], ['noche', 56.9, 'S', 118]], [['el', 57.09, 'S', 118], ['MUNDO', 57.22, 'P', 124]], [['siguió', 57.43, 'S', 118], ['durmiendo...', 57.8, 'S', 118]]], { y: 960, sombra: .95 }); }, { ent: ['negro', 6], aj: { florece: .4 } });
  // 30 · Dudó de una pantalla
  plano(58.74, 60.98, async (t, u) => {
    fondo('#050304'); const q = pr(t, 60.32, 60.52); rad(540, 800, 1000, [[0, `rgba(255,120,30,${.28 * (1 - q)})`], [1, 'rgba(255,60,0,0)']]); await tele(t, .80 + u * .02, 540, 800, async () => { if (q <= 0) { cubre2(await clip('hongo', .8 + u), 340, 60, 1260, 960, 1.05); } else if (q < 1) { c.fillStyle = '#fff'; c.shadowColor = '#fff'; c.shadowBlur = 60; const w = q < .5 ? 1200 : mix(1200, 0, (q - .5) * 2), h = q < .5 ? mix(900, 8, q * 2) : 8; c.fillRect(967 - w / 2, 540 - h / 2, w, h); c.shadowBlur = 0; } });
    if (t < 59.62) bloque(t, [[['porque', 58.78, 'S', 112], ['un', 58.93, 'S', 112], ['hombre', 59.06, 'S', 112]], [['DUDÓ', 59.3, 'P', 196]]], { y: 1300, sombra: .6 }); else bloque(t, [[['de', 59.65, 'S', 112], ['una', 59.77, 'S', 112]], [['PANTALLA.', 59.89, 'P', 138]]], { y: 1300, sombra: .6 });
  }, { ent: ['quema', 7], aj: { florece: .35 } });
  // 31 · Cierre
  plano(60.98, 64.2, async (t, u) => {
    fondo('#040405'); rad(540, 800, 900, [[0, 'rgba(150,170,210,.20)'], [1, 'rgba(0,0,0,0)']]); const k = oe(pr(t, 60.98, 61.3)); await tele(t, mix(.95, .84, k) + u * .012, 540, 850, async () => { c.globalAlpha = 1; c.drawImage(await clip('tv', t % 3.3), 0, 0, 1920, 1080); c.fillStyle = `rgba(4,6,12,${mix(.1, .66, k)})`; c.fillRect(340, 60, 1260, 960);
      c.save(); c.translate(967, 540); c.scale(1.18, 1.18); bloque(t, [[['¿Qué', 61.04, 'S', 150], ['historia', 61.09, 'S', 150]], [['te', 61.38, 'P', 120], ['cuento', 61.54, 'P', 120]], [['después?', 61.74, 'S', 170, '#ffd9d3']]], { x: 0, y: 0, sombra: 0, max: 800 }); c.restore(); });
  }, { ent: ['falla', 4], sal: ['negro', 10], aj: { florece: .4 } });
}
function cubre2(m, x, y, w, h, z = 1) { const s = Math.max(w / m.width, h / m.height) * z; c.drawImage(m, x + w / 2 - m.width * s / 2, y + h / 2 - m.height * s / 2, m.width * s, m.height * s); }
