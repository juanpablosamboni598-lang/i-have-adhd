// Pasillo de la tienda por departamentos, desde cero. Capas: techo, suelo, paredes, percheros, luz.
import React from 'react';
import { camara, mezcla, azar } from './mundo';

export const PALETA = {
  noche: '#141A3C', linea: '#12132B',
  techo: '#C9BFD0', techoViga: '#A99FB8', lampara: '#FFF3C4', lamparaOff: '#6E6C92',
  baldosaA: '#EBDCC0', baldosaB: '#D3BB9A', alfombra: '#A8324A', alfombraB: '#8C2440', ribete: '#F0B93A',
  pared: '#E3A184', pilar: '#F3E3C8', zocalo: '#7C3B45', marco: '#2B6F78', letrero: '#234E63', letreroB: '#F4E4C4',
  vitrina: '#F2C375', vitrinaB: '#6FB7B2', cortina: '#93A2B6', cortinaB: '#7687A0', toldoA: '#D9463F', toldoB: '#F8EBD0',
  ropa: ['#3F8F8B', '#D9574A', '#E9B44C', '#5E6FB5', '#8F5BA6', '#EFE3CF'], metal: '#8E96AE', salida: '#3BE08F', luzCalida: '#FFC65A',
};
const C = PALETA;
const SEMI = 1.9, ALTO = 3.15, FONDO = 17, MOD = 2.4;
const pts = (a) => a.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(' ');

// luz: 0 noche … 1 encendida · focos: [{z, r}] charcos de luz cálida (en metros) cuando está de noche
export const Pasillo = ({ cam: k, luz = 0, focos = [], salida = true, percheros = true }) => {
  const cam = k.p ? k : camara(k); const { p, esc } = cam;
  const osc = (Z) => { const g = focos.reduce((m, f) => Math.max(m, (f.i ?? 1) * Math.exp(-(((Z - f.z) / f.r) ** 2))), 0); return (1 - luz) * (0.76 - 0.62 * g) + luz * Math.min(0.2, Math.max(0, Z - cam.z) * 0.013); };
  const t = (c, Z, extra = 0) => mezcla(c, C.noche, osc(Z) + extra * (1 - luz * 0.5));
  const gr = (Z) => Math.min(5, Math.max(1.2, esc(Z) * 0.012));
  const Poli = ({ v, c, z, e = 0, sin }) => <polygon points={pts(v.map((q) => p(...q)))} fill={t(c, z, e)} stroke={sin ? 'none' : C.linea} strokeWidth={gr(z)} strokeLinejoin="round" />;
  const near = cam.z + 0.36, mods = [];
  for (let i = Math.floor(cam.z / MOD); i * MOD < FONDO; i++) mods.push(i);
  mods.reverse(); // de lejos a cerca
  const visible = (z1) => z1 > near;
  const c0 = (z) => Math.max(near, Math.min(z, FONDO));

  const Pared = ({ s, i }) => {
    const z0 = i * MOD, X = s * SEMI, zm = z0 + MOD / 2; if (!visible(z0 + MOD)) return null;
    const q = (a, b, y0, y1, x = X) => [[x, y0, c0(z0 + a)], [x, y0, c0(z0 + b)], [x, y1, c0(z0 + b)], [x, y1, c0(z0 + a)]];
    const tipo = (((i * 2 + (s > 0 ? 1 : 0)) % 3) + 3) % 3; const n = i * 7 + (s > 0 ? 3 : 0);
    const a0 = 0.45, a1 = 2.25, u = (v) => a0 + (a1 - a0) * v;
    const forma = (lista, c, e = 0.1) => <Poli v={lista.map(([a, y]) => [X, y, c0(z0 + u(a))])} c={c} z={zm} e={e} />;
    return (
      <g>
        <Poli v={q(0, MOD, 0, ALTO)} c={C.pared} z={zm} />
        <Poli v={q(0.3, MOD, 2.42, 2.92)} c={i % 2 ? C.letrero : C.zocalo} z={zm} />
        {[0, 1, 2, 3, 4].map((j) => <Poli key={j} sin v={q(0.75 + j * 0.27, 0.93 + j * 0.27, 2.58, 2.58 + (j % 2 ? 0.17 : 0.22))} c={C.letreroB} z={zm} e={0.08} />)}
        <Poli v={q(0.36, 2.34, 0.4, 2.3)} c={C.marco} z={zm} />
        {tipo === 0 ? (<>
          <Poli v={q(a0, a1, 0.5, 2.2)} c={C.cortina} z={zm} />
          {[0.72, 0.94, 1.16, 1.38, 1.6, 1.82, 2.04].map((y) => <Poli key={y} sin v={q(a0, a1, y, y + 0.05)} c={C.cortinaB} z={zm} e={0.12} />)}
        </>) : (<>
          <Poli v={q(a0, a1, 0.5, 2.2)} c={tipo === 1 ? C.vitrina : C.vitrinaB} z={zm} e={-0.12} />
          {tipo === 1 ? (<>
            {/* vestido y abrigo colgados */}
            {forma([[0.18, 1.85], [0.36, 1.85], [0.38, 1.45], [0.48, 0.72], [0.06, 0.72], [0.16, 1.45]], C.ropa[n % 5 < 0 ? 0 : n % 5])}
            {forma([[0.62, 1.9], [0.84, 1.9], [0.92, 1.2], [0.86, 0.9], [0.6, 0.9], [0.54, 1.2]], C.ropa[(n + 2) % 5 < 0 ? 1 : (n + 2) % 5])}
          </>) : (<>
            {/* estantes con cajas y sombreros */}
            {[0.95, 1.4, 1.85].map((y, j) => <g key={y}>
              {forma([[0, y], [1, y], [1, y - 0.06], [0, y - 0.06]], C.letreroB)}
              {forma([[0.1, y], [0.38, y], [0.38, y + 0.24], [0.1, y + 0.24]], C.ropa[(j + 1) % 5])}
              {forma([[0.5, y], [0.92, y], [0.8, y + 0.06], [0.78, y + 0.22], [0.64, y + 0.22], [0.62, y + 0.06]], C.ropa[(j + 3) % 5])}
            </g>)}
          </>)}
          {/* reflejo duro en el cristal */}
          <polygon points={pts([[X, 2.2, c0(z0 + u(0.42))], [X, 2.2, c0(z0 + u(0.6))], [X, 0.5, c0(z0 + u(0.3))], [X, 0.5, c0(z0 + u(0.12))]].map((v) => p(...v)))} fill="#FFFFFF" opacity={0.08 + 0.1 * luz} />
          {/* toldo */}
          {[0, 1, 2, 3, 4, 5].map((j) => { const b0 = 0.32 + j * 0.345, b1 = b0 + 0.345, xs = X - s * 0.42; return <Poli key={j} v={[[X, 2.46, c0(z0 + b0)], [X, 2.46, c0(z0 + b1)], [xs, 2.14, c0(z0 + b1)], [xs, 2.0, c0(z0 + (b0 + b1) / 2)], [xs, 2.14, c0(z0 + b0)]]} c={j % 2 ? C.toldoB : tipo === 1 ? C.toldoA : C.marco} z={zm} />; })}
        </>)}
        <Poli v={q(0, MOD, 0, 0.22)} c={C.zocalo} z={zm} />
        {/* pilar con volumen */}
        <Poli v={[[X, 0, c0(z0)], [X - s * 0.14, 0, c0(z0)], [X - s * 0.14, ALTO, c0(z0)], [X, ALTO, c0(z0)]]} c={C.pilar} z={zm} e={0.02} />
        <Poli v={q(0, 0.3, 0, ALTO, X - s * 0.14)} c={C.pilar} z={zm} e={0.16} />
      </g>
    );
  };

  const Perchero = ({ X, Z, n }) => {
    const e = esc(Z); if (Z - cam.z < 1.2) return null; const [x, y] = p(X, 0, Z); const g = Math.max(1.4, e * 0.011);
    return (
      <g transform={`translate(${x} ${y})`} stroke={C.linea} strokeWidth={g} strokeLinejoin="round" strokeLinecap="round">
        <ellipse cx="0" cy="0" rx={e * 0.5} ry={e * 0.06} fill={C.noche} opacity="0.45" stroke="none" />
        <path d={`M${-e * 0.4} 0 V${-e * 1.45} H${e * 0.4} V0 M${-e * 0.52} 0 H${-e * 0.28} M${e * 0.28} 0 H${e * 0.52}`} fill="none" stroke={C.linea} strokeWidth={e * 0.05 + g} />
        <path d={`M${-e * 0.4} 0 V${-e * 1.45} H${e * 0.4} V0 M${-e * 0.52} 0 H${-e * 0.28} M${e * 0.28} 0 H${e * 0.52}`} fill="none" stroke={t(C.metal, Z)} strokeWidth={e * 0.05} />
        {[0, 1, 2, 3, 4].map((j) => { const a = -0.3 + j * 0.145, l = 0.72 + 0.22 * azar(n + j); return (
          <g key={j}><path d={`M${e * (a - 0.03)} ${-e * 1.36} L${e * (a + 0.09)} ${-e * 1.36} L${e * (a + 0.15)} ${-e * (1.36 - l)} H${e * (a - 0.07)}Z`} fill={t(C.ropa[(n + j) % 6], Z)} />
            <path d={`M${e * (a + 0.05)} ${-e * 1.3} L${e * (a + 0.09)} ${-e * (1.38 - l)} H${e * (a + 0.14)} L${e * (a + 0.085)} ${-e * 1.33}Z`} fill={C.noche} opacity="0.25" stroke="none" /></g>); })}
      </g>);
  };

  // suelo
  const suelo = []; const T = 0.62;
  for (let iz = Math.floor(FONDO / T); iz >= Math.floor(near / T); iz--) for (let ix = -3; ix < 3; ix++) {
    const a = c0(iz * T), b = c0((iz + 1) * T); if (b <= a) continue;
    suelo.push(<polygon key={`${iz}_${ix}`} points={pts([[ix * T, 0, a], [(ix + 1) * T, 0, a], [(ix + 1) * T, 0, b], [ix * T, 0, b]].map((v) => p(...v)))} fill={t((ix + iz) % 2 ? C.baldosaA : C.baldosaB, a)} />);
  }
  const AF = 0.72, alfombra = [];
  for (let z = Math.floor(FONDO); z >= Math.floor(near); z--) { const a = c0(z), b = c0(z + 1); if (b <= a) continue;
    alfombra.push(<g key={z}>
      <polygon points={pts([[-AF, 0, a], [AF, 0, a], [AF, 0, b], [-AF, 0, b]].map((v) => p(...v)))} fill={t(C.ribete, a)} />
      <polygon points={pts([[-AF + 0.07, 0, a], [AF - 0.07, 0, a], [AF - 0.07, 0, b], [-AF + 0.07, 0, b]].map((v) => p(...v)))} fill={t(C.alfombra, a)} />
      <polygon points={pts([[0, 0, a + (b - a) * 0.15], [0.3, 0, a + (b - a) * 0.5], [0, 0, a + (b - a) * 0.85], [-0.3, 0, a + (b - a) * 0.5]].map((v) => p(...v)))} fill={t(C.alfombraB, a)} />
    </g>); }

  return (
    <g>
      <rect width="1080" height="1920" fill={t(C.pared, FONDO)} />
      {/* techo */}
      <Poli v={[[-SEMI, ALTO, near], [SEMI, ALTO, near], [SEMI, ALTO, FONDO], [-SEMI, ALTO, FONDO]]} c={C.techo} z={FONDO} e={0.05} />
      {mods.map((i) => { const a = c0(i * MOD), b = c0(i * MOD + 0.25); const on = luz > 0.5 || focos.some((f) => !f.sinLampara && Math.abs(f.z - (i * MOD + 1.25)) < MOD / 2);
        const l0 = c0(i * MOD + 0.8), l1 = c0(i * MOD + 1.7);
        return <g key={i}>{b > a ? <Poli v={[[-SEMI, ALTO, a], [SEMI, ALTO, a], [SEMI, ALTO, b], [-SEMI, ALTO, b]]} c={C.techoViga} z={a} e={0.08} /> : null}
          {l1 > l0 ? <><polygon points={pts([[-0.5, ALTO, l0], [0.5, ALTO, l0], [0.5, ALTO, l1], [-0.5, ALTO, l1]].map((v) => p(...v)))} fill={on ? C.lampara : t(C.lamparaOff, l0, 0.1)} stroke={C.linea} strokeWidth={gr(l0)} /></> : null}</g>; })}
      {/* fondo: puerta cerrada, reja y SALIDA */}
      <Poli v={[[-SEMI, 0, FONDO], [SEMI, 0, FONDO], [SEMI, ALTO, FONDO], [-SEMI, ALTO, FONDO]]} c={C.pared} z={FONDO} />
      <Poli v={[[-1.1, 0, FONDO], [1.1, 0, FONDO], [1.1, 2.3, FONDO], [-1.1, 2.3, FONDO]]} c={C.cortina} z={FONDO} />
      {[0.3, 0.6, 0.9, 1.2, 1.5, 1.8, 2.1].map((y) => <Poli key={y} sin v={[[-1.1, y, FONDO], [1.1, y, FONDO], [1.1, y + 0.07, FONDO], [-1.1, y + 0.07, FONDO]]} c={C.cortinaB} z={FONDO} e={0.1} />)}
      {salida ? (() => { const [x, y] = p(0, 2.72, FONDO), e = esc(FONDO); return <g><rect x={x - e * 0.62} y={y - e * 0.2} width={e * 1.24} height={e * 0.4} rx={e * 0.05} fill="#0E3B34" stroke={C.linea} strokeWidth="2" /><text x={x} y={y + e * 0.12} fontSize={e * 0.33} textAnchor="middle" fontFamily="MontserratX" fontWeight="900" fill={C.salida}>SALIDA</text></g>; })() : null}
      {suelo}{alfombra}
      {/* reflejo de cada lámpara encendida en el suelo */}
      {mods.map((i) => <React.Fragment key={i}><Pared s={-1} i={i} /><Pared s={1} i={i} /></React.Fragment>)}
      {percheros ? [[-1.35, 13.4], [1.4, 11.2], [-1.4, 8.1], [1.42, 5.9], [-1.42, 3.4]].map(([X, Z], j) => <Perchero key={j} X={X} Z={Z} n={j * 5 + 1} />) : null}
    </g>
  );
};

// Haz de luz de una lámpara del techo hasta el suelo + charco, con bordes duros en dos tonos.
export const Foco = ({ cam, z, x = 0, ancho = 0.95, op = 1, color = C.luzCalida }) => {
  const { p, esc } = cam; const [a, ya] = p(x - 0.45, ALTO, z), [b] = p(x + 0.45, ALTO, z), [c, y] = p(x, 0, z), r = esc(z) * ancho, ry = Math.max(8, (p(x, 0, z - 0.55)[1] - p(x, 0, z + 0.55)[1]) / 2);
  const haz = (m) => `${a + (b - a) * (0.5 - m / 2)},${ya} ${a + (b - a) * (0.5 + m / 2)},${ya} ${c + r * m},${y} ${c - r * m},${y}`;
  return <g opacity={op}><ellipse cx={c} cy={y} rx={r} ry={ry} fill={color} opacity="0.38" /><ellipse cx={c} cy={y} rx={r * 0.68} ry={ry * 0.68} fill={color} opacity="0.4" />
    <polygon points={haz(1)} fill={color} opacity="0.13" /><polygon points={haz(0.62)} fill={color} opacity="0.13" /></g>;
};
