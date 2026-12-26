// Los 8 planos. Cada uno recibe props con el estado que se anima; los valores por defecto son el cuadro de muestra.
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { camara, enSuelo } from './mundo';
import { Pasillo, Foco, PALETA } from './Pasillo';
import { Cinta, CintaSuelo } from './Cinta';
import { Capa, Tinte, LuzPersonaje, Vineta, Motas, Parpados, OjoGigante, HazLinterna, Golpe } from './efectos';
import { Nico, DonRamiro, Manolo, OUT, COLOR } from './personajes';

const Sombra = ({ cam, X = 0, Z, r = 0.42 }) => { const [x, y] = cam.p(X, 0, Z), e = cam.esc(Z); return <ellipse cx={x} cy={y} rx={e * r} ry={e * r * 0.17} fill="#0A0C22" opacity="0.55" />; };
const Escena = ({ children, fondo = '#141A3C' }) => <AbsoluteFill style={{ backgroundColor: fondo, overflow: 'hidden' }}>{children}</AbsoluteFill>;

// P1 · "No parpadees." Peligro en el cuadro 0: Manolo ya está encima.
// Inquietud: la cabeza se ladea muy despacio con el cuerpo clavado; solo se acerca cuando la lámpara falla. A oscuras le brillan los ojos.
export const P1 = ({ zoom = 1, avance = 0, foco = 1, giroCabeza = -7, giroNico = 0 }) => {
  const cam = camara({ h: 1.5, f: 1000, vy: 760, z: -1 });
  const y = 690 + avance * 30, e = 1.95 + avance * 0.13, hx = 140 - avance * 9, hy = 254, luz = `brightness(${(0.36 + 0.64 * foco).toFixed(3)})`;
  const g = (giroCabeza * Math.PI) / 180, ojo = (ox, oy) => [540 + e * (ox * Math.cos(g) - (oy - 110) * Math.sin(g)), y + e * (110 + ox * Math.sin(g) + (oy - 110) * Math.cos(g))];
  return <Escena>
    <div style={{ position: 'absolute', inset: 0, filter: foco < 1 ? `brightness(${(0.5 + 0.5 * foco).toFixed(3)})` : undefined }}><Capa zoom={zoom} desenfoque={5}><Pasillo cam={cam} focos={[{ z: 3.6, r: 2.6, i: 0.12 + 0.88 * foco, sinLampara: foco < 0.5 }]} /><Foco cam={cam} z={3.6} ancho={1.3} op={foco} /></Capa></div>
    <Capa zoom={zoom}>
      <defs><LuzPersonaje id="l1" borde="#FFC65A" dxB={-8} dyB={7} dxS={26} opS={0.42} opB={0.95 * foco} /><LuzPersonaje id="l1n" borde="#FFC65A" dxB={0} dyB={12} dxS={0} dyS={-26} opS={0.34} opB={0.95 * foco} /></defs>
      <g style={{ filter: foco < 1 ? luz : undefined }}><Manolo id="m1" x={540} y={y} escala={e} giroCabeza={giroCabeza} luz="l1" pose={[[[-86, 150], [-176, 184], [-hx, hy]], [[86, 150], [176, 184], [hx, hy]]]} /></g>
      {foco < 0.6 ? [[-34, 34], [34, 34]].map(([a, b]) => { const [X, Y] = ojo(a, b); return <g key={a}><circle cx={X} cy={Y} r={e * 9} fill="#FFF3C4" opacity="0.28" /><circle cx={X} cy={Y} r={e * 4.2} fill="#FFF9DC" /></g>; }) : null}
      <g style={{ filter: foco < 1 ? luz : undefined }}><Nico id="n1" deEspaldas x={540} y={1330} escala={1.78} giroCabeza={giroNico} luz="l1n" pose="normal" />
        {/* manos de Manolo en escorzo, por delante del pelo de Nico */}
        {[-1, 1].map((s) => <g key={s} transform={`translate(${540 + s * hx * e} ${y + (hy + 40) * e}) rotate(${s * (24 + avance * 8)}) scale(${e / 1.95})`}><ellipse rx="50" ry="62" fill="#EADBC4" stroke={OUT} strokeWidth="9" /><path d="M-28 -34 Q-6 -52 20 -40" stroke="#FFF6E8" strokeWidth="11" fill="none" strokeLinecap="round" /><path d={s > 0 ? 'M14 54 Q48 34 44 -10 Q30 26 14 54Z' : 'M-14 54 Q-48 34 -44 -10 Q-30 26 -14 54Z'} fill="#C9B494" /></g>)}</g>
    </Capa>
    <Vineta op={0.85} />
  </Escena>;
};

// P2 · "Ese maniquí se mueve." Cara de Nico; a mitad de plano entra el congelado (apagado 0 → 1).
export const P2 = ({ apagado = 1, zoom = 1.0, mirada = [0, -3], parpadeo = 0, deriva = 0, giroCabeza = 0, sube = 0 }) => {
  const cam = camara({ h: 1.45, f: 1250, vy: 820, z: 1 });
  return <Escena>
    <Capa apagado={apagado} desenfoque={9} zoom={zoom}><Pasillo cam={cam} focos={[{ z: 6, r: 3, i: 0.8 }]} /></Capa>
    <Tinte op={0.5 * apagado} /><Capa apagado={apagado}><Motas deriva={deriva} n={30} /></Capa>
    <Capa zoom={1 + (zoom - 1) * 1.6}>
      <defs><LuzPersonaje id="l2" borde="#FFD98A" dxB={-9} dyB={10} dxS={34} dyS={-14} opS={0.3} /></defs>
      <Nico id="n2" x={540} y={880 + sube} escala={2.85} giroCabeza={giroCabeza} exp="asustado" pose="normal" mirada={mirada} parpadeo={parpadeo} luz="l2" />
    </Capa>
    {/* los hombros y las manos de Manolo, fuera de foco, a los dos lados: el espectador está en su sitio */}
    <Capa apagado={apagado * 0.6} desenfoque={14}>{[-1, 1].map((s) => <g key={s} transform={`translate(540 0) scale(${s} 1)`}><path d="M620 1500 Q500 1420 450 1290" stroke={OUT} strokeWidth="150" fill="none" strokeLinecap="round" /><path d="M620 1500 Q500 1420 450 1290" stroke="#C9B494" strokeWidth="118" fill="none" strokeLinecap="round" /><ellipse cx="436" cy="1216" rx="78" ry="98" fill="#EADBC4" stroke={OUT} strokeWidth="14" /></g>)}</Capa>
    <Vineta op={0.8} />
  </Escena>;
};

// P3 · "Estaba a diez metros." General de espaldas con la distancia real en el suelo.
export const P3 = ({ metros = 10, zoom = 1, rebote = 1, cinta = 1, deriva = 0, respira = 0, giroNico = 0 }) => {
  const cam = camara({ h: 2.15, f: 1650, vy: 700, z: -2.5 }); const zM = 10;
  return <Escena>
    <Capa apagado={1} zoom={zoom}><Pasillo cam={cam} focos={[{ z: 10, r: 1.7, i: 1.25 }]} /><Foco cam={cam} z={10} op={1} ancho={0.8} /></Capa><Tinte />
    <Capa zoom={zoom}><CintaSuelo cam={cam} zA={0.1} zB={0.1 + (zM - 0.35) * cinta} /></Capa>
    <Capa apagado={0.4} zoom={zoom} brillo={1}><Sombra cam={cam} Z={zM} /><defs><LuzPersonaje id="l3" borde="#FFE0A0" dxB={-2.5} dyB={2.5} dxS={7} dyS={-3} /></defs><Manolo id="m3" {...enSuelo(cam, 'manolo', 0, zM)} pose="normal" luz="l3" /></Capa>
    <Capa apagado={1}><Motas n={18} deriva={deriva} /></Capa>
    <Capa zoom={1 + (zoom - 1) * 1.8}><defs><LuzPersonaje id="l3n" borde="#FFE0A0" dxB={0} dyB={9} dxS={18} dyS={-8} opS={0.34} /></defs><Nico id="n3" deEspaldas {...(({ y, ...r }) => ({ ...r, y: y + respira }))(enSuelo(cam, 'nico', 0, 0))} giroCabeza={giroNico} pose="normal" luz="l3n" /></Capa>
    <Vineta op={0.75} /><Capa><Cinta metros={metros} rebote={rebote} rojo={false} /></Capa>
  </Escena>;
};

// P4 · "Parpadeaste dos veces." Desde los ojos de Nico. cierre 0→1→0.3 y al abrir Manolo ya está en `distancia`.
const camPOV = camara({ h: 1.5, f: 1650, vy: 830, z: 0 });
export const P4 = ({ distancia = 5, metros = 5, cierre = 0.3, rebote = 1, pose = 'acecha', giroCabeza = 9 }) => <Escena>
  <Capa apagado={1}><Pasillo cam={camPOV} focos={[{ z: distancia, r: 1.7, i: 1.25, sinLampara: true }]} /><Foco cam={camPOV} z={distancia} ancho={0.75} /></Capa><Tinte />
  <Capa apagado={0.4} brillo={1}><Sombra cam={camPOV} Z={distancia} /><defs><LuzPersonaje id="l4" borde="#FFE0A0" dxB={-4} dyB={4} dxS={13} dyS={-5} opS={0.36} /></defs><Manolo id="m4" {...enSuelo(camPOV, 'manolo', 0, distancia)} pose={pose} giroCabeza={giroCabeza} luz="l4" /></Capa>
  <Vineta op={0.6} /><Capa><Parpados cierre={cierre} /></Capa>
  <Capa><Cinta metros={metros} rebote={rebote} /></Capa>
</Escena>;

// P5 · "Está a uno." Cara de Manolo a un metro. Quieto del todo: solo empuja la cámara.
export const P5 = ({ metros = 1, zoom = 1, rebote = 1, giroCabeza = -8, cierre = -1 }) => <Escena>
  <Capa apagado={1} desenfoque={8} zoom={zoom}><Pasillo cam={camPOV} focos={[{ z: 4.5, r: 2.6, i: 1 }]} /></Capa><Tinte />
  <Capa apagado={0.35} brillo={1} zoom={1 + (zoom - 1) * 2} origen="540px 950px"><defs><LuzPersonaje id="l5" borde="#FFE0A0" dxB={-10} dyB={11} dxS={54} dyS={-16} opS={0.4} /></defs>
    <Manolo id="m5" x={540} y={985} escala={2.75} giroCabeza={giroCabeza} pose={[[[-86, 150], [-150, 210], [-128, 330]], [[86, 150], [150, 210], [128, 330]]]} luz="l5" /></Capa>
  <Vineta op={0.8} />{cierre > -0.6 ? <Capa><Parpados cierre={cierre} /></Capa> : null}<Capa><Cinta metros={metros} rebote={rebote} /></Capa>
</Escena>;

// P6 · "Y te arden los ojos." Gag literal: dos Nicos diminutos sostienen el párpado como si fuera un techo.
export const P6 = ({ caida = 0.07, rojez = 1, tiembla = 0, lagrima = 0, zoom = 1 }) => {
  const cy = 900, r = 15.6, hundido = (caida - 0.07) * 2 * 27 * r;
  const pie = cy - 240 + 870 * 0.55, sy = Math.max(0.13, 1 - hundido / 530), baja = Math.min(95, Math.max(0, hundido - 530 * 0.87)); // los pies no se mueven: el párpado los aplasta
  const mini = (id, x, s, exp) => <g transform={`translate(${x} ${pie + baja}) scale(${1 + (1 - sy) * 0.45} ${sy}) translate(${-x} ${-pie})`}><Nico id={id} x={x} y={cy - 240} escala={0.55} pose="empuja" exp={exp} giro={s * 3 + tiembla * 0.4} luz="l6" /></g>;
  return <Escena fondo={COLOR.NICO.SK[1]}>
    <Capa zoom={zoom} origen="540px 900px">
      <defs><LuzPersonaje id="l6" borde="#FFE0A0" dxB={-3} dyB={3} dxS={9} dyS={-3} opS={0.28} /><linearGradient id="piel6" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={COLOR.NICO.SK[0]} /><stop offset="0.6" stopColor={COLOR.NICO.SK[1]} /><stop offset="1" stopColor={COLOR.NICO.SK[2]} /></linearGradient></defs>
      <rect x="-60" y="-60" width="1200" height="2040" fill="url(#piel6)" />
      {/* sombra dura del flequillo, ceja triste y rizos: los mismos del diseño, ampliados */}
      <path d="M-60 -60 H1140 V230 Q960 400 760 300 Q560 420 330 310 Q140 400 -60 280Z" fill={COLOR.NICO.SK[2]} opacity="0.8" />
      <path d="M170 392 Q520 292 900 330" stroke={COLOR.NICO.HAIR2} strokeWidth="78" fill="none" strokeLinecap="round" />
      {[[-20, 30, 230], [330, -10, 250], [700, -10, 245], [1060, 40, 230]].map(([x, y, R]) => <g key={x}><circle cx={x} cy={y} r={R} fill={COLOR.NICO.HAIR} stroke={OUT} strokeWidth="20" /><path d={`M${x - R * 0.5} ${y + R * 0.35} q${R * 0.5} ${-R * 0.4} ${R} 0`} stroke={COLOR.NICO.HAIRH} strokeWidth="24" fill="none" strokeLinecap="round" /></g>)}
      {[[210, 1560], [420, 1640], [640, 1590], [860, 1650], [330, 1760], [740, 1770]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="26" fill="#B5683E" opacity="0.6" />)}
      <OjoGigante cy={cy} r={r} caida={caida} rojez={rojez} tiembla={tiembla} reflejo={<g><rect x="380" y="800" width="320" height="320" fill="#1B2050" /><Manolo id="m6" x={540 + tiembla} y={925} escala={0.42} giroCabeza={-8} pose="acecha" /></g>}>
        {mini('na', 312, -1, 'llorando')}{mini('nb', 768, 1, 'asustado')}
      </OjoGigante>
      {/* lágrima del diseño (llorando), ampliada */}
      <g transform={`translate(560 ${1322 + lagrima * 240}) scale(${3.4 + lagrima})`}><path d="M0 0 q-17 25 0 38 q17 -13 0 -38Z" fill="#8FD8FF" stroke={OUT} strokeWidth="4" /><path d="M-4 22 q0 7 5 9" stroke="#FFFFFF" strokeWidth="3" fill="none" strokeLinecap="round" /></g>
    </Capa>
    <Vineta op={0.35} color="#5A2A1E" />
  </Escena>;
};

// P7 · silencio. Nico parpadeó: el mismo pasillo de P4, vacío. Solo queda la cinta suelta.
export const P7 = ({ cierre = 0.2 }) => <Escena>
  <Capa apagado={1} brillo={0.95}><Pasillo cam={camPOV} focos={[{ z: 4, r: 1.7, i: 1.1 }]} /><Foco cam={camPOV} z={4} ancho={0.75} op={0.9} /></Capa><Tinte />
  <Capa><g transform="translate(-72 50)"><CintaRizada /></g></Capa>
  <Vineta op={0.8} /><Capa><Parpados cierre={cierre} /></Capa>
</Escena>;
const CintaRizada = () => { const d = 'M470 1385 C560 1330 690 1372 650 1424 C612 1470 530 1428 590 1398 C650 1370 740 1392 770 1420';
  return <g fill="none" strokeLinecap="round"><path d={d} stroke={OUT} strokeWidth="34" /><path d={d} stroke="#FFD23F" strokeWidth="23" /><path d={d} stroke={OUT} strokeWidth="13" strokeDasharray="3 19" strokeLinecap="butt" /></g>; };

// P8 · golpe: se encienden las luces, vuelve el color. mano 0…1 = Manolo se asoma y le toca el hombro (chiste tarde).
// brazo = 0 linterna en alto … 1 brazo abajo · nicoTarde / ramiroTarde = cada uno reacciona a su tiempo
const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
export const P8 = ({ golpe = 0, asoma = 0, temblor = 0, bocaRamiro = 'abierta', ramiroTarde = asoma > 0.5, nicoTarde = asoma > 0.5, brazo = asoma > 0.5 ? 1 : 0, giroRamiro = 0, yRamiro = 0, ang = -15, miradaNico, parpadeoNico = 0, giroNico = 0, yNico = 0, parpadeoRamiro = 0, polvo = 1, zoom = 1, expNico, bocaNico }) => {
  const cam = camara({ h: 1.5, f: 1150, vy: 760, z: -1 });
  const H0 = [-94, 156], codo = mix([-202, 160], [-160, 268], brazo), mano = mix([-306, 62], [-128, 384], brazo), palma = mix(mano, codo, -0.17), px = (p, k = 0) => [655 + 1.28 * p[0], 640 + yRamiro + 1.28 * (p[1] + 40) + k];
  const A = (ang * Math.PI) / 180, [mx, my] = px(palma), lx = mx - Math.sin(A) * 92, ly = my + Math.cos(A) * 92, tx = lx - Math.sin(A) * 340, ty = ly + Math.cos(A) * 340, luzOn = Math.max(0, 1 - brazo * 2.5);
  return <Escena fondo={PALETA.pared}>
    <Capa dx={temblor} desenfoque={2} zoom={zoom}><Pasillo cam={cam} luz={1} /></Capa>
    <Capa dx={temblor} zoom={zoom}><ellipse cx="655" cy="1748" rx="230" ry="34" fill="#3A1030" opacity="0.4" /></Capa>
    <Capa dx={temblor}><Golpe fuerza={golpe} /></Capa>
    <Capa dx={temblor} zoom={zoom}>
      <defs><LuzPersonaje id="l8" sombra="#3A2350" borde="#FFF3C4" dxB={-5} dyB={7} dxS={20} dyS={-9} opS={0.25} /></defs>
      <DonRamiro id="g8" x={655} y={640 + yRamiro} escala={1.28} exp={ramiroTarde ? 'sorprendido' : 'decidido'} giroCabeza={giroRamiro} parpadeo={parpadeoRamiro} boca={ramiroTarde ? undefined : bocaRamiro} mirada={ramiroTarde ? [-9, 6] : [-6, 5]} luz="l8" linterna={{ ang: ang + brazo * 35 }} pose={[[`M${H0} L${codo} L${mano}`, palma, codo, H0], ['M94 156 Q170 290 104 380', [96, 392]]]} />
      {luzOn > 0 ? <HazLinterna id="hz1" x={lx} y={ly} x2={tx} y2={ty} r1={18} r2={215} op={luzOn} polvo={polvo} /> : null}
      <Manolo id="m8" x={300 - (1 - asoma) * 520} y={800} escala={1.22} giro={5} giroCabeza={8} luz="l8" pose={[[[-86, 150], [-104, 280], [-100, 400]], [[86, 150], [120, 250], [150, 300]]]} />
      <Nico id="n8" x={450} y={1130 + yNico} escala={1.36} exp={expNico || (nicoTarde ? 'asustado' : 'sorprendido')} giroCabeza={giroNico} parpadeo={parpadeoNico} mirada={miradaNico || (nicoTarde ? [-12, 0] : [8, -9])} boca={nicoTarde ? 'ondulada' : bocaNico} pose="normal" luz="l8" />
      {asoma > 0 ? <g transform={`translate(${352 - (1 - asoma) * 520} 1352) rotate(14)`}><ellipse rx="26" ry="33" fill="#EADBC4" stroke={OUT} strokeWidth="6" /><path d="M-13 -18 Q0 -26 13 -18" stroke="#FFF6E8" strokeWidth="6" fill="none" strokeLinecap="round" /></g> : null}
      {luzOn > 0 ? <HazLinterna id="hz2" x={lx} y={ly} x2={tx} y2={ty} r1={18} r2={215} op={0.24 * luzOn} /> : null}
    </Capa>
  </Escena>;
};

export const PLANOS = [
  { id: 'P1', C: P1, desde: 0, hasta: 27 }, { id: 'P2', C: P2, desde: 27, hasta: 60 }, { id: 'P3', C: P3, desde: 60, hasta: 101 }, { id: 'P4', C: P4, desde: 101, hasta: 132 },
  { id: 'P5', C: P5, desde: 132, hasta: 162 }, { id: 'P6', C: P6, desde: 162, hasta: 212 }, { id: 'P7', C: P7, desde: 212, hasta: 239 },
  { id: 'P8a', C: P8, desde: 239, hasta: 282, props: {} }, { id: 'P8b', C: P8, desde: 282, hasta: 300, props: { asoma: 1 } },
];
