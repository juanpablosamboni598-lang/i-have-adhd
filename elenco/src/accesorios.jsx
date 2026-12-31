// Accesorios que van pegados al personaje, y el efecto de quedar pintado (cuadro).
import React from 'react';
import { K, suave, recta, circ, lerp, lim, cinta } from './geo.js';
import { Vol, Linea, Contorno, Plano, Recorte, Luz, useLuz } from './luz.jsx';
import { BOLETO } from './objetos.jsx';
const F = 2.2;

// boleto entre los dientes de Nico (coordenadas de su cabeza). De frente cuelga; de perfil sale hacia delante
export const BoletoCara = ({ g, x, y, k }) => { const l = useLuz(), a = Math.min(g, 100);
  const Q = K(a, [[[-31, 1], [31, -3], [33, 27], [-29, 31]], [[-22, 1], [34, -1], [42, 27], [-14, 31]], [[-6, -2], [50, 4], [47, 27], [-8, 20]]]).map(([p, q]) => [x + p, y + q]), m = (t, s) => { const A = [lerp(Q[0][0], Q[1][0], t), lerp(Q[0][1], Q[1][1], t)], B = [lerp(Q[3][0], Q[2][0], t), lerp(Q[3][1], Q[2][1], t)]; return [lerp(A[0], B[0], s), lerp(A[1], B[1], s)]; }, d = recta(Q);
  const labio = g < 75 ? recta([[x - 15 * k, y - 4], [x + 15 * k, y - 4], [x + 14 * k, y + 4], [x - 14 * k, y + 4]]) : null;
  return <g><Contorno ds={[d]} w={F * 1.4} /><Vol d={d} fill={BOLETO.papel} s={4} borde={2} />
    <Linea d={recta([m(0.06, 0.82), m(0.44, 0.82)], false)} w={2.4} color={BOLETO.tinta} /><Linea d={recta([m(0.56, 0.82), m(0.94, 0.82)], false)} w={2.4} color={BOLETO.tinta} /><Linea d={recta([m(0.1, 0.55), m(0.36, 0.55)], false)} w={2} color={BOLETO.tinta} op={0.75} />
    <path d={recta([m(0.5, 0.2), m(0.5, 1)], false)} stroke={l.linea} strokeWidth="1.8" strokeDasharray="3.4 3.4" fill="none" />
    {labio && <g><Vol d={labio} fill="#FBF6EF" s={0} borde={0} /><path d={suave([[x - 17 * k, y + 1], [x - 12 * k, y - 5], [x + 12 * k, y - 5], [x + 17 * k, y + 1]], false)} fill="none" stroke={l.linea} strokeWidth="3.6" strokeLinecap="round" /><Linea d={`M${x - 14 * k} ${y + 4}H${x + 14 * k}M${x - 5 * k} ${y - 3}v6M${x + 5 * k} ${y - 3}v6`} w={1.6} op={0.7} /></g>}
    {!labio && <Linea d={`M${x - 8} ${y - 3}q8 2 12 1`} w={3.6} />}</g>; };

export const Lentes = ({ oI, oD, y, g, oreja }) => { const l = useLuz(), c = '#8E3442', R = 25; const ar = (o) => circ(o[0], y, R * o[1], R); return <g>
  {g > 8 && <g><Linea d={`M${oI[0] - R * oI[1]} ${y - 4}L${oreja[0] - 2} ${oreja[1] - 12}`} w={7.5} /><Linea d={`M${oI[0] - R * oI[1]} ${y - 4}L${oreja[0] - 2} ${oreja[1] - 12}`} w={3.6} color={c} /></g>}
  {[oI, oD].map((o, i) => o[1] > 0.25 && <g key={i}><path d={ar(o)} fill="#DDEBFF" opacity=".28" /><Recorte d={ar(o)}><path d={`M${o[0] - 30} ${y + 20}L${o[0] + 14} ${y - 30}h11L${o[0] - 18} ${y + 20}Z`} fill="#fff" opacity=".4" /></Recorte><path d={ar(o)} fill="none" stroke={l.linea} strokeWidth="8.4" /><path d={ar(o)} fill="none" stroke={l.c(c)} strokeWidth="4.2" /></g>)}
  {oD[1] > 0.25 && [[8.4], [4.2, c]].map(([w, q], i) => <Linea key={i} d={`M${oI[0] + R * oI[1]} ${y - 3}Q${(oI[0] + oD[0]) / 2} ${y - 11} ${oD[0] - R * oD[1]} ${y - 3}`} w={w * 0.9} color={q} />)}</g>; };

export const Bufanda = ({ g, cx }) => { const c = '#3E7C82', c2 = '#F4E9D6', q = K(g, [0, 8, 12, 0, 0]), an = K(g, [1, 0.96, 0.86, 0.96, 1]);
  const v = suave([[-50, -372], [0, -362], [50, -372], [60, -346], [54, -318], [0, -304], [-54, -318], [-60, -346]].map(([a, b]) => [cx + q + a * an, b])), tx = K(g, [-30, -12, 26, 0, 0]);
  const cola = suave([[tx - 20, -326, 0.5], [tx + 18, -322, 0.5], [tx + 22, -240], [tx + 18, -170, 0.7], [tx - 24, -174, 0.7], [tx - 18, -244]]), fl = [-20, -10, 0, 10].map((a) => `M${tx + a} -172l-1 14`).join('');
  return <g>{g < 118 && <g><Contorno ds={[cola]} w={4.4} /><Linea d={fl} w={8} /><Linea d={fl} w={3.6} color={c} /><Vol d={cola} fill={c} s={8} borde={2.5}><Plano d={`M${tx - 40} -214h80v14h-80zM${tx - 40} -192h80v8h-80z`} fill={c2} /></Vol><Linea d={`M${tx - 6} -310Q${tx - 2} -270 ${tx - 8} -226`} w={F} op={0.6} /></g>}
    <Contorno ds={[v]} w={5} /><Vol d={v} fill={c} s={11} borde={3} /><Recorte d={v}><Linea d={`M${cx + q - 60} -350Q${cx + q} -326 ${cx + q + 62} -354M${cx + q - 40} -330Q${cx + q} -316 ${cx + q + 30} -324`} w={F} op={0.75} /></Recorte></g>; };

export const PeriodicoAbierto = ({ x, y, k, v }) => { const h = 150, w = 128, iz = recta([[-w, -8], [0, 6], [0, h + 6], [-w, h - 6]]), de = recta([[w, -8], [0, 6], [0, h + 6], [w, h - 6]]), lin = (s) => [58, 72, 86, 100, 114, 128].map((b, i) => `M${s * 14} ${b + 3}L${s * (i > 1 ? 58 : 112)} ${b - 5}` + (i > 1 ? `M${s * 70} ${b - 4}L${s * 114} ${b - 10}` : '')).join('');
  return <g transform={`translate(${x} ${y}) scale(${k} 1)`}><Contorno ds={[iz, de]} w={5.6} /><Vol d={iz} fill="#EFE8DA" s={0} fino={F} /><Vol d={de} fill="#DDD3CB" s={0} fino={F} /><g transform={v ? 'scale(-1 1)' : undefined}><text x={0} y={42} fontFamily="Georgia, 'DejaVu Serif', serif" fontWeight="900" fontSize="42" textAnchor="middle" fill="#2A1F42">AYER</text></g><Linea d={lin(-1) + lin(1)} w={2.4} op={0.45} /><Linea d={`M0 6V${h + 6}`} w={F} /></g>; };

/* ---------- Pintado ----------
Convierte en cuadro lo que envuelve, de los pies hacia arriba. nivel 0 = normal, 1 = entero.
x, y = suelo entre los pies del personaje; alto = su altura en pantalla. Dibuja al personaje dos o tres veces: usar solo cuando haga falta. */
const PLANA = (l) => ({ ...l, sombra: '#C9BBD6', borde: null, dir: [l.dir[0] * 0.55, l.dir[1] * 0.55] });
const azar = (i) => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
export const Pintado = ({ nivel = 0, x = 0, y = 0, alto = 900, ancho = 460, t = 0, fuerza = 1, children }) => { const l = useLuz(), id = 'p' + React.useId().replace(/[^\w]/g, ''), n = lim(nivel, 0, 1); if (n <= 0) return children;
  const Y = n >= 1 ? y - alto * 1.2 : y - alto * n, x0 = x - ancho / 2, x1 = x + ancho / 2, N = 14, u = alto / 900;
  const ola = Array.from({ length: N + 1 }, (_, i) => [x0 + ((x1 - x0) * i) / N, Y + (Math.sin(i * 1.9 + t * 1.3) * 5 + (azar(i) - 0.5) * 10) * u]), abajo = suave(ola, false) + `L${x1} ${y + 90 * u}L${x0} ${y + 90 * u}Z`, arriba = suave(ola, false) + `L${x1} ${y - alto * 1.6}L${x0} ${y - alto * 1.6}Z`;
  const trazos = Array.from({ length: Math.round((ancho / u) * 0.62) }, (_, i) => { const px = x0 + ancho * azar(i), py = y - alto * 1.12 * azar(i + 500) + 20, L = (46 + 70 * azar(i + 900)) * u, a = -0.5 + (azar(i + 1300) - 0.5) * 0.9, c = Math.cos(a) * L, s = Math.sin(a) * L; return { d: cinta([[px, py], [px + c * 0.5, py + s * 0.5 - 5 * u], [px + c, py + s]], (q) => (1.6 + 6.5 * Math.sin(Math.PI * (0.12 + 0.8 * q)) * (0.4 + azar(i + 70) * 0.6)) * u), claro: i % 2 }; });
  return <g>
    <defs><clipPath id={id + 'a'}><path d={arriba} /></clipPath><clipPath id={id + 'b'}><path d={abajo} /></clipPath>
      <filter id={id + 'f'} x="-10%" y="-10%" width="120%" height="120%"><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1 0" /></filter>
      <mask id={id + 'm'} maskUnits="userSpaceOnUse" x={x0} y={y - alto * 1.6} width={ancho} height={alto * 2}><g filter={`url(#${id}f)`}>{children}</g></mask></defs>
    {n < 1 && <g clipPath={`url(#${id}a)`}>{children}</g>}
    <g clipPath={`url(#${id}b)`}><Luz.Provider value={PLANA(l)}>{children}</Luz.Provider>
      <g mask={`url(#${id}m)`}>
        <rect x={x0} y={y - alto * 1.6} width={ancho} height={alto * 2} fill="#D9A24A" opacity=".17" style={{ mixBlendMode: 'multiply' }} />
        {trazos.map((q, i) => <path key={i} d={q.d} fill={q.claro ? '#FFF1CF' : '#3A2348'} opacity={(q.claro ? 0.21 : 0.15) * fuerza} />)}
        {/* barniz: reflejos rectos y duros */}
        {[[-0.36, 0.1], [-0.2, 0.035], [0.24, 0.06]].map(([a, w], i) => <path key={i} d={`M${x + ancho * a} ${y + 60 * u}L${x + ancho * (a + 0.42)} ${y - alto * 1.2}h${ancho * w}L${x + ancho * (a + w)} ${y + 60 * u}Z`} fill="#fff" opacity={fuerza === 1 ? '.15' : 0.15 * fuerza} />)}
      </g></g>
    {n < 1 && <g mask={`url(#${id}m)`}><path d={suave(ola, false)} fill="none" stroke={l.linea} strokeWidth={13 * u} /><path d={suave(ola, false)} fill="none" stroke={l.c('#F0C24B')} strokeWidth={8 * u} /><path d={suave(ola.map(([a, b]) => [a, b - 1.6 * u]), false)} fill="none" stroke="#FFF3C9" strokeWidth={1.6 * u} />
      {ola.map(([a, b], i) => (azar(i + 40) > 0.45 ? <path key={i} d={`M${a} ${b}v${(14 + 26 * azar(i + 60)) * u}`} stroke={l.c('#F0C24B')} strokeWidth={6.5 * u} strokeLinecap="round" /> : null))}</g>}
  </g>; };

/* ---------- Cascara ---------- La pintura se cuartea y cae como cáscara; debajo queda el personaje vivo (`vivo`, o los mismos children).
cuartea 0..1 = grietas que se abren; cae 0..1 = trozos que se sueltan (a 1 ya cayó todo y queda el montón en el suelo; `restos={false}` lo quita).
nivel = hasta dónde estaba pintado (como en Pintado). desde = [x en fracción del ancho -0.5..0.5, alto 0..1] donde empieza. colores = [[alto 0..1, color]...] de abajo arriba. */
export const COLORES_CASCARA = { nico: [[0.055, '#C5503C'], [0.1, '#8FA9A6'], [0.355, '#4E6A72'], [0.385, '#7A3E54'], [0.7, '#E0A336'], [0.88, '#F2C6A0'], [2, '#7B4A30']] };
export const Cascara = ({ cuartea = 0, cae = 0, nivel = 1, x = 0, y = 0, alto = 900, ancho = 460, desde = [0.2, 0.42], colores = COLORES_CASCARA.nico, medio = (a) => (a < 0.36 ? 0.11 : a < 0.66 ? 0.165 : 0.125), restos = true, vivo, children }) => {
  const l = useLuz(), id = 'c' + React.useId().replace(/[^\w]/g, ''), c = lim(Math.max(cuartea, cae > 0 ? 1 : 0), 0, 1), k = lim(cae, 0, 1); if (k >= 1 && !restos) return vivo || children;
  const u = alto / 900, paso = 58 * u, x0 = x - ancho / 2, nx = Math.ceil(ancho / paso), ny = Math.ceil((alto * 1.16) / paso), V = (i, j) => [x0 + (i + (i > 0 && i < nx ? (azar(i * 31 + j * 7) - 0.5) * 0.78 : 0)) * paso, y + 14 * u - (j + (j > 0 && j < ny ? (azar(i * 13 + j * 57 + 9) - 0.5) * 0.78 : 0)) * paso];
  const cel = []; for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const [a, b, d, e] = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]], q = azar(i * 5 + j * 91); (q > 0.46 ? [[a, b, d, e]] : q > 0.23 ? [[a, b, d], [a, d, e]] : [[a, b, e], [b, d, e]]).forEach((v) => cel.push(v)); }
  const ox = x + desde[0] * ancho, oy = y - desde[1] * alto, D = Math.hypot(ancho * 0.6, alto * 0.72);
  const C = cel.map((v, n) => { const P = v.map(([i, j]) => V(i, j)), m = P.reduce((s, p) => [s[0] + p[0] / P.length, s[1] + p[1] / P.length], [0, 0]), o = lim((Math.hypot(m[0] - ox, m[1] - oy) / D) * 0.72 + azar(n + 3) * 0.28, 0, 1); return { n, v, P, m, o, d: recta(P) }; });
  // ritmo parejo: el orden cuenta solo los trozos que caen sobre el cuerpo
  const cuerpo = C.filter((q) => { const a = (y - q.m[1]) / alto; return a > 0 && a < 1.08 && Math.abs(q.m[0] - x) < medio(a) * alto; }).map((q) => q.o).sort((a, b) => a - b); C.forEach((q) => { q.o = cuerpo.filter((z) => z <= q.o).length / Math.max(1, cuerpo.length); q.t0 = q.o * 0.66; });
  const lados = {}; C.forEach((q) => q.v.forEach((a, i) => { const b = q.v[(i + 1) % q.v.length], key = [a.join(), b.join()].sort().join('|'); (lados[key] ||= { a: V(...a), b: V(...b), c: [] }).c.push(q); }));
  const quedan = C.filter((q) => k <= q.t0), L = Object.values(lados), tope = y - alto * Math.min(1.1, nivel);
  const grieta = L.filter((e) => e.c.every((q) => k <= q.t0) && Math.max(e.a[1], e.b[1]) > tope).map((e) => { const o = Math.min(...e.c.map((q) => q.o)), t = lim((c * 1.25 - o) / 0.25, 0, 1); if (t <= 0) return null; const m = [(e.a[0] + e.b[0]) / 2 + (azar(e.a[0] + e.b[1]) - 0.5) * 9 * u, (e.a[1] + e.b[1]) / 2 + (azar(e.a[1]) - 0.5) * 9 * u], f = [lerp(e.a[0], e.b[0], t), lerp(e.a[1], e.b[1], t)]; return { d: recta(t > 0.5 ? [e.a, m, f] : [e.a, f], false), w: (1.4 + 2.6 * c * azar(e.a[0])) * u }; }).filter(Boolean);
  const filo = k > 0 ? L.filter((e) => e.c.length === 2 && (k <= e.c[0].t0) !== (k <= e.c[1].t0)).map((e) => recta([e.a, e.b], false)).join('') : '';
  const trozo = C.filter((q) => { const a = (y - q.m[1]) / alto; return k > q.t0 && a > 0 && a < Math.min(nivel, 1.08) && Math.abs(q.m[0] - x) < medio(a) * alto; }).map((q) => {
    const a = (y - q.m[1]) / alto, s = lim((k - q.t0) / 0.33, 0, 1), dura = 0.45 + 0.5 * Math.sqrt(a), p = lim(s / dura, 0, 1), piso = y + (azar(q.n + 7) * 26 - 4) * u, Y = lerp(q.m[1], piso, p * p), lado = azar(q.n + 21) - 0.5, X = q.m[0] + lado * 190 * u * p + Math.sin(p * 7 + q.n) * 10 * u * (1 - p), giro = lado * 420 * p, vuelta = p >= 1 ? 0.3 : Math.cos(p * (5 + azar(q.n) * 5)), color = l.c((colores.find((z) => a < z[0]) || colores[colores.length - 1])[1]), reves = vuelta < 0 || (p >= 1 && azar(q.n + 4) > 0.55), P = q.P.flatMap(([m, n], i) => { const [m2, n2] = q.P[(i + 1) % q.P.length], h = 0.8 + azar(q.n + i * 3) * 0.24; return [[(m - q.m[0]) * 0.88, (n - q.m[1]) * 0.88, 0.75], [((m + m2) / 2 - q.m[0]) * h, ((n + n2) / 2 - q.m[1]) * h, 0.5]]; }), D2 = suave(P);
    if (p >= 1 && !restos) return null; return { q, el: <g key={q.n} transform={`translate(${X} ${Y}) scale(1 ${Math.max(0.16, Math.abs(vuelta))}) rotate(${giro})`}><path d={D2} fill="#8A6A4C" stroke={l.linea} strokeWidth={6.5 * u} strokeLinejoin="round" transform={`translate(${1.5 * u} ${4 * u})`} /><path d={D2} fill={reves ? l.c('#F1E2C2') : color} stroke={l.linea} strokeWidth={2.4 * u} strokeLinejoin="round" />{!reves && <path d={suave([P[0], P[1], P[2], P[2].map((z) => z * 0.45), P[1].map((z) => z * 0.4), P[0].map((z) => z * 0.45)].map(([m, n]) => [m * 0.86, n * 0.86, 0.6]))} fill="#FFF1CF" opacity=".28" />}</g>, y: Y }; }).filter(Boolean).sort((a, b) => a.y - b.y);
  return <g>
    {k > 0 && (vivo || children)}
    {quedan.length > 0 && <g><defs><g id={id}><Pintado nivel={nivel} x={x} y={y} alto={alto} ancho={ancho}>{children}</Pintado></g><clipPath id={id + 'q'}><path d={quedan.map((q) => q.d).join('')} /></clipPath>
      <filter id={id + 'f'} x="-10%" y="-10%" width="120%" height="120%"><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1 0" /></filter><mask id={id + 'm'} maskUnits="userSpaceOnUse" x={x0} y={y - alto * 1.6} width={ancho} height={alto * 2}><g filter={`url(#${id}f)`}><use href={`#${id}`} /></g></mask></defs>
      <g clipPath={k > 0 ? `url(#${id}q)` : undefined}><use href={`#${id}`} /></g>
      <g mask={`url(#${id}m)`} fill="none" strokeLinecap="round" strokeLinejoin="round">{grieta.map((g, i) => <g key={i}><path d={g.d} stroke="#FFF1CF" strokeWidth={g.w * 0.8} opacity=".6" transform={`translate(${1.8 * u} ${2 * u})`} /><path d={g.d} stroke={l.linea} strokeWidth={g.w} /></g>)}
        {filo && <g><path d={filo} stroke={l.linea} strokeWidth={8 * u} /><path d={filo} stroke={l.c('#F1E2C2')} strokeWidth={3.6 * u} /></g>}</g></g>}
    {trozo.map((q) => q.el)}
  </g>; };
