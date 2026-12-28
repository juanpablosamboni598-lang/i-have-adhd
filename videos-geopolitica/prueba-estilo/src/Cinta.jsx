// Gráfico propio: la CINTA MÉTRICA DE SASTRE. Se recoge cada vez que Manolo se acerca: 10 → 5 → 1. El número va escrito a tiza.
import React from 'react';
import { trazo, ruido1 } from './mano';
import { AGUADA } from './Fondo';
const AM = '#F2C541', LIN = '#4A3216', BLANCO = '#F3EADF', ROJO = '#F0606A';

// Letra de tiza propia: cada signo es una o dos pasadas, en una caja de 1 de alto
export const G = {
  0: [.62, [[.36, .03], [.12, .16], [.02, .5], [.1, .86], [.32, .99], [.54, .84], [.61, .48], [.5, .14], [.3, .02]]], 1: [.34, [[.02, .24], [.24, .01], [.23, .5], [.25, 1]]],
  2: [.62, [[.04, .22], [.2, .03], [.46, .05], [.56, .26], [.4, .56], [.03, .98], [.32, .95], [.62, .98]]], 3: [.58, [[.04, .1], [.32, .01], [.52, .18], [.42, .4], [.2, .47], [.46, .53], [.57, .76], [.36, .98], [.03, .9]]],
  4: [.64, [[.42, .01], [.02, .66], [.64, .63]], [[.46, .36], [.45, 1]]], 5: [.58, [[.54, .02], [.13, .04], [.08, .44], [.34, .38], [.57, .62], [.46, .92], [.2, 1], [.02, .9]]],
  6: [.58, [[.48, .02], [.16, .3], [.02, .7], [.2, .98], [.48, .9], [.55, .66], [.36, .5], [.06, .68]]], 7: [.56, [[.02, .05], [.56, .03], [.3, .5], [.18, 1]]],
  8: [.58, [[.46, .12], [.24, .02], [.1, .2], [.28, .46], [.52, .7], [.4, .97], [.12, .92], [.06, .7], [.34, .42], [.48, .14]]], 9: [.56, [[.5, .2], [.26, .02], [.04, .24], [.18, .48], [.48, .3], [.5, .2], [.48, .62], [.34, 1]]],
  m: [.86, [[.02, .42], [.05, .7], [.04, 1]], [[.05, .62], [.22, .42], [.39, .5], [.42, 1]], [[.42, .62], [.6, .42], [.79, .52], [.84, 1]]],
};
const curva = (P) => { let d = `M${P[0]}`; for (let i = 0; i < P.length - 1; i++) { const a = P[i - 1] || P[i], b = P[i], c = P[i + 1], e = P[i + 2] || c; d += `C${b[0] + (c[0] - a[0]) / 6} ${b[1] + (c[1] - a[1]) / 6} ${c[0] - (e[0] - b[0]) / 6} ${c[1] - (e[1] - b[1]) / 6} ${c}`; } return d; };
// escrito 0…1: se traza signo a signo (stroke-dashoffset)
export const Tiza = ({ texto, y = 0, alto = 168, color = BLANCO, grosor = 11, escrito = 1, id = 'tz' }) => {
  const S = []; let x = 0; for (const c of texto) { if (c === ' ') { x += .34; continue; } const [w, ...P] = G[c]; P.forEach((p) => S.push(p.map(([a, b]) => [(a + x) * alto, b * alto]))); x += w + .13; }
  const an = (x - .13) * alto, X = -an / 2, n = S.length;
  const trazos = (g, dx = 0) => S.map((p, i) => { const t = Math.min(1, Math.max(0, escrito * n - i)); return t > 0 ? <path key={`${i}_${g}`} d={curva(p.map(([a, b]) => [a + X + dx, b + y]))} pathLength="1" strokeDasharray="1 1.1" strokeDashoffset={1 - t} strokeWidth={g} /> : null; });
  // la barrita de tiza va en la punta del trazo mientras se escribe
  const ia = Math.min(n - 1, Math.floor(escrito * n)), pa = S[ia].map(([a, b]) => [a + X, b + y]), L = [0]; for (let i = 1; i < pa.length; i++) L.push(L[i - 1] + Math.hypot(pa[i][0] - pa[i - 1][0], pa[i][1] - pa[i - 1][1]));
  const d = (escrito * n - ia) * L[L.length - 1]; let j = 0; while (j < L.length - 2 && L[j + 1] < d) j++; const u = Math.min(1, (d - L[j]) / Math.max(1e-6, L[j + 1] - L[j])), bx = pa[j][0] + (pa[j + 1][0] - pa[j][0]) * u, by = pa[j][1] + (pa[j + 1][1] - pa[j][1]) * u;
  return <g>
    <defs><filter id={`${id}f`} x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.14" numOctaves="2" seed="4" result="n" /><feDisplacementMap in="SourceGraphic" in2="n" scale="2.6" xChannelSelector="R" yChannelSelector="G" /></filter></defs>
    {/* trazo continuo y seco: solo el borde es áspero. Una sombra leve por detrás para que se lea, sin contorno */}
    <g fill="none" stroke="#15101E" strokeLinecap="round" opacity="0.28" style={{ filter: 'blur(9px)' }}>{trazos(grosor * 2.2)}</g>
    <g filter={`url(#${id}f)`} fill="none" stroke={color} strokeLinecap="round" strokeLinejoin="round">{trazos(grosor)}</g>
    {escrito > 0 && escrito < 1 ? <path d={`M${bx} ${by} l24 -40`} stroke="#FFFDF6" strokeWidth="17" strokeLinecap="round" /> : null}
  </g>;
};
const H = 46, onda = (x, k) => ruido1(k, x / 130) * 7;
// HUD centrado. metros puede ser decimal mientras rueda; rebote = escala del número (1 → 1,12 → 1)
export const Cinta = ({ metros = 10, y = 385, rebote = 1, opacidad = 1, rojo, escrito = 1, numero }) => {
  const largo = 72 * metros, x0 = 540 - largo / 2, x1 = 540 + largo / 2, cerca = rojo ?? metros <= 1.5, yb = y + 78, n = Math.max(2, Math.ceil(largo / 24));
  const X = Array.from({ length: n + 1 }, (_, i) => x0 + (largo * i) / n), arr = X.map((x) => [x, yb + onda(x, 3)]), aba = X.map((x) => [x, yb + H + onda(x, 3) + onda(x, 8) * 0.35]);
  const cuerpo = `M${arr.join('L')}L${[...aba].reverse().join('L')}Z`, tapa = (x, s) => { const d = onda(x, 3), P = [[x - 12, yb - 9 + d], [x + 11, yb - 7 + d], [x + 12, yb + H + 9 + d], [x - 11, yb + H + 7 + d], [x - 12, yb - 9 + d]]; return <g key={s}><path d={`M${P.join('L')}Z`} fill="#B9B3AE" /><path d={`M${[[x + 1, yb - 8 + d], P[1], P[2], [x + 3, yb + H + 8 + d]].join('L')}Z`} fill="#8A7F92" /><path d={trazo(P, 5, s, { amp: 1.2 })} fill={LIN} /></g>; };
  return <g opacity={opacidad}>
    <g transform={`translate(540 ${y}) scale(${rebote})`}><Tiza texto={`${Math.round(numero ?? metros)} m`} y={-112} color={cerca ? ROJO : BLANCO} escrito={escrito} id="tzH" /></g>
    <defs><clipPath id="ciC"><path d={cuerpo} /></clipPath></defs>
    <path d={cuerpo} fill="#15101E" opacity="0.35" transform="translate(5 9)" style={{ filter: 'blur(5px)' }} />
    <path d={cuerpo} fill={AM} />
    <g clipPath="url(#ciC)"><path d={cuerpo} fill={AM} /><path d={`M${X.map((x) => [x, yb + H * 0.66 + onda(x, 3) + onda(x, 12) * 0.8]).join('L')}L${x1} ${yb + 90}L${x0} ${yb + 90}Z`} fill="#C08A2E" opacity="0.75" /><image href={AGUADA} x={x0 - 40} y="200" width="1080" height="1920" style={{ mixBlendMode: 'multiply' }} preserveAspectRatio="none" /></g>
    {Array.from({ length: Math.floor(metros) * 2 + 1 }, (_, i) => i).slice(1, -1).map((i) => { const x = x0 + i * 36, d = onda(x, 3); return <path key={i} d={trazo([[x, yb + 2 + d], [x + ruido1(i, 0.5) * 3, yb + (i % 2 ? 15 : 27) + d]], 5, i, { amp: 0.8, punta: 4 })} fill={LIN} />; })}
    <path d={trazo(arr, 5, 21, { amp: 0.8 })} fill={LIN} /><path d={trazo(aba, 6, 33, { amp: 0.8 })} fill={LIN} />{tapa(x0 - 2, 1)}{tapa(x1 + 2, 2)}
  </g>;
};
// La misma cinta, tirada en el suelo del pasillo entre zA y zB (metros).
export const CintaSuelo = ({ cam, zA, zB, x = 0.42, ancho = 0.075, sesgo = 0 }) => {
  const marcas = []; for (let z = Math.ceil(zA * 2) / 2; z < zB; z += 0.5) marcas.push(z);
  const dx = (z) => ruido1(5, z / 1.7) * 0.07, q = (X, z) => cam.p(X + sesgo * z + dx(z), 0, z), Z = Array.from({ length: 41 }, (_, i) => zA + (zB - zA) * (i / 40) ** 2.1), I = Z.map((z) => q(x - ancho, z)), D = Z.map((z) => q(x + ancho, z)), M = Z.map((z) => q(x + ancho * 0.45, z)), d = `M${I.join('L')}L${[...D].reverse().join('L')}Z`;
  return <g><defs><clipPath id="csC"><path d={d} /></clipPath></defs>
    <path d={d} fill="#1B1626" opacity="0.4" transform="translate(9 5)" style={{ filter: 'blur(4px)' }} /><path d={d} fill={AM} />
    <g clipPath="url(#csC)"><path d={d} fill={AM} /><path d={`M${M.join('L')}L${[...D].reverse().join('L')}Z`} fill="#C08A2E" opacity="0.7" /><image href={AGUADA} width="1080" height="1920" style={{ mixBlendMode: 'multiply' }} /></g>
    {marcas.map((z) => <path key={z} d={trazo([q(x - ancho, z), q(x + (z % 1 ? -ancho * 0.1 : ancho * 0.5), z)], Math.max(1.4, cam.esc(z) * 0.013), z * 2, { amp: 0.7, punta: 3 })} fill={LIN} />)}
    <path d={trazo(I, 4.5, 9, { amp: 1 })} fill={LIN} /><path d={trazo(D, 5, 14, { amp: 1 })} fill={LIN} /></g>;
};
