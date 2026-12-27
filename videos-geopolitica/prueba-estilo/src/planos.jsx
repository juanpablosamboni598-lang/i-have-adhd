// Los 8 planos. Cada uno recibe props con el estado que se anima; los valores por defecto son el cuadro de muestra.
// Cámara: zoom, dx y dy mueven cada capa según su profundidad (fondo ×1 · medio ×1,15 · personaje ×1,3 · cerca ×1,5).
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { enSuelo } from './mundo';
import { Fondo, HazDelante, Cerca, CAM, PROF } from './Fondo';
import { Cinta, CintaSuelo } from './Cinta';
import { Capa, Vineta, Motas, Parpados, OjoGigante, HazLinterna, Anillo, Aguada, Pulso } from './efectos';
import { BordeLuz, SombraSuelo, VIOLETA } from './sombras';
import { trazo } from './mano';
import { Nico, DonRamiro, Manolo, OUT, COLOR } from './personajes';

const Escena = ({ children, fondo = '#1C1A26' }) => <AbsoluteFill style={{ backgroundColor: fondo, overflow: 'hidden', isolation: 'isolate' }}>{children}</AbsoluteFill>;
const Contacto = ({ x, y, r }) => <ellipse cx={x} cy={y} rx={r} ry={r * 0.17} fill="#5A5078" opacity="0.8" style={{ filter: 'blur(5px)' }} />;
// Mano de Manolo por delante de alguien: la misma elipse del diseño (18×22), a la escala que toque
const ManoManolo = ({ x, y, e, giro = 0, lado = 1 }) => <g transform={`translate(${x} ${y}) rotate(${giro}) scale(${e})`}><ellipse rx="18" ry="22" fill="#EADBC4" stroke={OUT} strokeWidth="4" /><path d="M-10 -12 Q-2 -18 8 -14" stroke="#FFF6E8" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M3 20 Q19 10 16 -8 Q9 8 -6 19Z" transform={`scale(${lado} 1)`} fill={VIOLETA.noche} style={{ mixBlendMode: 'multiply' }} /></g>;

// P1 · "No parpadees." Peligro en el cuadro 0: Manolo detrás y arriba, con las garras en alto; Nico delante y abajo, de espaldas.
// avance 0…1 = se le viene encima (crece y se inclina) · manos 0…1 = bajan hasta la cabeza de Nico. A oscuras le brillan los ojos.
// Ningún tramo del brazo queda horizontal: un degradado sobre una línea horizontal sale como barra negra.
const Brillo = ({ cx, cy, e, giro, op = 1 }) => { const g = (giro * Math.PI) / 180; return <g opacity={op}>{[-34, 34].map((ox) => { const X = cx + e * (ox * Math.cos(g) + 76 * Math.sin(g)), Y = cy + e * (110 + ox * Math.sin(g) - 76 * Math.cos(g)); return <g key={ox}><circle cx={X} cy={Y} r={e * 9} fill="#FFF3C4" opacity="0.28" /><circle cx={X} cy={Y} r={e * 4.2} fill="#FFF9DC" /></g>; })}</g>; };
export const P1 = ({ zoom = 1, dx = 0, dy = 0, avance = 1, manos = 1, foco = 1, giroCabeza = -10, giroCuerpo = 0, giroNico = 0, yNico = 0 }) => {
  const c = { zoom, dx, dy }, y = 560 + avance * 95, e = 1.63 + avance * 0.29, luz = foco < 1 ? `brightness(${(0.36 + 0.64 * foco).toFixed(3)})` : undefined, S = { lado: 1, color: VIOLETA.noche };
  const m = manos, mk = Math.min(1, Math.max(0, m)), codo = [170 - 6 * m, 74 + 2 * m], mano = [200 - 106 * m + 48 * Math.sin(Math.PI * mk), -52 + 312 * m], em = e * (1.12 + 0.3 * m + 0.35 * Math.sin(Math.PI * mk)), gc = (giroCuerpo * Math.PI) / 180;
  const pose = [-1, 1].map((s) => [[s * 86, 150], [s * codo[0], codo[1]], [s * mano[0], mano[1]]]);
  const px = ([X, Y]) => [540 + e * (X * Math.cos(gc) - (Y + 40) * Math.sin(gc)), y + e * (X * Math.sin(gc) + (Y + 40) * Math.cos(gc))];
  return <Escena>
    <Fondo g="g1" luz="noche" foco={foco} {...c} desenfoque={4} brillo={1.18} />
    <Capa {...c} prof={PROF.medio}><defs><BordeLuz id="l1" ang={-125} px={6} escala={e} color="#FFD596" op={0.9 * foco} /></defs>
      <g style={{ filter: luz }}><Manolo id="m1" x={540} y={y} escala={e} giro={giroCuerpo} giroCabeza={giroCabeza} luz="l1" sombra={S} pose={pose} /></g>
      {foco < 0.7 ? <Brillo cx={540} cy={y} e={e} giro={giroCabeza + giroCuerpo} op={Math.min(1, (0.7 - foco) * 3)} /> : null}
    </Capa>
    <Capa {...c} prof={PROF.personaje}><defs><BordeLuz id="l1n" ang={-95} px={5} escala={1.3} color="#FFD596" op={0.9 * foco} /></defs>
      <g style={{ filter: luz }}><Nico id="n1" deEspaldas x={540} y={1325 + yNico} escala={1.3} giroCabeza={giroNico} luz="l1n" sombra={{ ...S, modo: 'contra', color: '#A89EC4' }} pose="normal" /></g></Capa>
    <Capa {...c} prof={PROF.medio}><g style={{ filter: luz }}>{[-1, 1].map((s, i) => { const [X, Y] = px(pose[i][2]); return <ManoManolo key={s} x={X} y={Y} e={em} giro={s * (10 + 22 * m)} lado={1} />; })}</g></Capa>
    <Vineta op={0.5} />
  </Escena>;
};

// P2 · "Ese maniquí se mueve." Cara de Nico; a mitad de plano entra el congelado (apagado 0 → 1).
export const P2 = ({ apagado = 1, zoom = 1.0, dx = 0, dy = 0, mirada = [0, -3], parpadeo = 0, deriva = 0, giroCabeza = 0, sube = 0, manos = 0 }) => { const c = { zoom, dx, dy };
  return <Escena>
    <Fondo g="g1" luz="noche" {...c} apagado={apagado} desenfoque={10} brillo={1.05 + 0.35 * apagado} reencuadre="scale(1.12)" />
    <Capa apagado={apagado}><Motas deriva={deriva} n={30} color="#EFE4D2" /></Capa>
    <Capa {...c} prof={PROF.personaje}><defs><BordeLuz id="l2" ang={-130} px={6} escala={2.85} color="#FFDFA6" /></defs>
      <Nico id="n2" x={540} y={880 + sube} escala={2.85} giroCabeza={giroCabeza} exp="asustado" pose="normal" mirada={mirada} parpadeo={parpadeo} luz="l2" sombra={{ lado: 1, color: '#9C92B8' }} /></Capa>
    {/* los hombros y las manos de Manolo, fuera de foco, a los dos lados: el espectador está en su sitio */}
    <Capa {...c} prof={PROF.cerca} apagado={apagado} desenfoque={12} brillo={0.62}>{[-1, 1].map((s) => <g key={s} transform={`translate(540 ${-46 * manos}) scale(${s} 1) translate(${-84 * manos} 0)`}><path d="M620 1500 Q500 1420 450 1290" stroke={OUT} strokeWidth="150" fill="none" strokeLinecap="round" /><path d="M620 1500 Q500 1420 450 1290" stroke="#C9B494" strokeWidth="118" fill="none" strokeLinecap="round" /><ellipse cx="436" cy="1216" rx="78" ry="98" fill="#EADBC4" stroke={OUT} strokeWidth="14" /></g>)}</Capa>
    <Vineta op={0.5} />
  </Escena>;
};

// P3 · "Estaba a diez metros." General de espaldas con la distancia real en el suelo. Todo nítido: es un general.
export const P3 = ({ metros = 10, zoom = 1, dx = 0, dy = 0, rebote = 1, cinta = 1, escrito = 1, deriva = 0, respira = 0, giroNico = 0 }) => {
  const cam = CAM.g2, zM = 10, c = { zoom, dx, dy, origen: `540px ${CAM.g2.vy}px` }, m = enSuelo(cam, 'manolo', 0, zM), [px, py] = cam.p(0, 0, zM), n = enSuelo(cam, 'nico', 0, 0), [nx, ny] = cam.p(0, 0, 0);
  return <Escena>
    <Fondo g="g2" {...c} apagado={1} brillo={1.62} haz={0.24} suelo={<><Contacto x={px} y={py} r={44} /><SombraSuelo id="m3" x={px} y={py} k={-0.16} alto={-0.55}><Manolo id="m3s" {...m} pose="normal" /></SombraSuelo><SombraSuelo id="n3" x={nx} y={ny} k={0.1} alto={-0.3}><Nico id="n3s" deEspaldas {...n} pose="normal" /></SombraSuelo></>} />
    <Capa {...c}><CintaSuelo cam={cam} zA={0.1} zB={0.1 + (zM - 0.35) * cinta} /></Capa>
    <Capa {...c} apagado={1}><defs><BordeLuz id="l3" ang={-110} px={2.2} escala={m.escala} color="#FFF3DC" /></defs><Manolo id="m3" {...m} pose="normal" luz="l3" sombra={{ lado: 1 }} /></Capa>
    <HazDelante g="g2" op={0.1} apagado={1} {...c} />
    <Capa apagado={1}><Motas n={18} deriva={deriva} color="#EFE4D2" /></Capa>
    <Capa {...c} prof={PROF.personaje}><defs><BordeLuz id="l3n" ang={-92} px={5} escala={n.escala} color="#FFE9C4" /></defs><Nico id="n3" deEspaldas {...n} y={n.y + respira} giroCabeza={giroNico} pose="normal" luz="l3n" sombra={{ modo: 'contra', color: '#B2A9CA' }} /></Capa>
    <Cerca g="g2" {...c} apagado={1} brillo={0.42} />
    <Vineta op={0.4} /><Capa><Cinta metros={metros} rebote={rebote} rojo={false} escrito={escrito} /></Capa>
  </Escena>;
};

// P4 · "Parpadeaste dos veces." Desde los ojos de Nico. cierre 0→1→0.3 y al abrir Manolo ya está en `distancia` (10 o 5: la luz cambia con él).
export const P4 = ({ distancia = 5, metros = 5, cierre = 0, rebote = 1, pose = 'acecha', giroCabeza = 9, giro = 0, zoom = 1, dx = 0, dy = 0 }) => { const cam = CAM.g3, c = { zoom, dx, dy, origen: `540px ${CAM.g3.vy}px` }, m = enSuelo(cam, 'manolo', 0, distancia), [px, py] = cam.p(0, 0, distancia), luz = distancia > 7 ? 10 : 5;
  return <Escena>
    <Fondo g="g3" luz={luz} {...c} apagado={1} brillo={1.5} haz={0.24} suelo={<><Contacto x={px} y={py} r={cam.esc(distancia) * 0.4} /><SombraSuelo id="m4" x={px} y={py} k={-0.2} alto={-0.32}><Manolo id="m4s" {...m} pose={pose} /></SombraSuelo></>} />
    <Capa {...c} prof={PROF.medio} apagado={1}><defs><BordeLuz id="l4" ang={-115} px={4} escala={m.escala} color="#FFF3DC" /></defs><Manolo id="m4" {...m} pose={pose} giro={giro} giroCabeza={giroCabeza} luz="l4" sombra={{ lado: 1 }} /></Capa>
    <HazDelante g="g3" luz={luz} op={0.1} apagado={1} {...c} />
    <Capa><Parpados cierre={cierre} /></Capa><Vineta op={0.4} />
    <Capa><Cinta metros={metros} rebote={rebote} /></Capa>
  </Escena>; };

// P5 · "Está a uno." Cara de Manolo a un metro. Quieto del todo: solo empuja la cámara.
export const P5 = ({ metros = 1, zoom = 1, dx = 0, dy = 0, rebote = 1, giroCabeza = -8, cierre = -1 }) => { const c = { zoom, dx, dy };
  return <Escena>
    <Fondo g="g3" luz={5} {...c} apagado={1} desenfoque={10} brillo={1.35} haz={0.2} reencuadre="translateY(-190px) scale(1.3)" />
    <Capa {...c} prof={PROF.personaje} apagado={1} brillo={0.97} origen="540px 950px"><defs><BordeLuz id="l5" ang={-130} px={6} escala={2.75} color="#FFF6E6" /></defs>
      <Manolo id="m5" x={540} y={985} escala={2.75} giroCabeza={giroCabeza} pose={[[[-86, 150], [-122, 274], [-112, 392]], [[86, 150], [122, 274], [112, 392]]]} luz="l5" sombra={{ lado: 1, color: '#7D7399' }} /></Capa>
    <Vineta op={0.55} />{cierre > -0.45 ? <Capa><Parpados cierre={cierre} /></Capa> : null}<Capa><Cinta metros={metros} rebote={rebote} /></Capa>
  </Escena>; };

// P6 · "Y te arden los ojos." Gag literal: dos Nicos diminutos sostienen el párpado como si fuera un techo.
const RIZOS = [[-20, 30, 230], [330, -10, 250], [700, -10, 245], [1060, 40, 230]];
export const P6 = ({ caida = 0.07, rojez = 1, tiembla = 0, lagrima = 0, esfuerzo = 0, zoom = 1, dx = 0, dy = 0 }) => {
  const cy = 900, r = 15.6, hundido = (caida - 0.07) * 2 * 27 * r, [SA, SB, SC] = COLOR.NICO.SK;
  const pie = cy - 240 + 870 * 0.55, sy = Math.max(0.24, 1 - hundido / 530), baja = Math.min(95, Math.max(0, hundido - 530 * 0.87)); // los pies no se mueven: el párpado los aplasta
  const mini = (id, x, s, exp) => <g transform={`translate(${x} ${pie + baja}) scale(${1 + (1 - sy) * 0.45} ${sy}) translate(${-x} ${-pie})`}><Nico id={id} x={x} y={cy - 240} escala={0.55} pose="empuja" exp={exp} giro={s * 3 + tiembla * 0.4 + s * esfuerzo * 1.6} giroCabeza={s * (6 + esfuerzo * 5)} sombra={{ lado: 1, color: VIOLETA.dia }} /></g>;
  return <Escena fondo={SB}>
    <Capa zoom={zoom} dx={dx} dy={dy} origen="540px 900px">
      <defs><Pulso id="p6" escala={26} frec={0.006} /><clipPath id="p6r">{RIZOS.map(([x, y, R]) => <circle key={x} cx={x} cy={y} r={R} />)}</clipPath></defs>
      <rect x="-60" y="-60" width="1200" height="2040" fill={SB} />
      {/* piel en tres tonos de borde duro, los del diseño: luz arriba a la izquierda, sombra abajo a la derecha */}
      <g filter="url(#p6)"><path d="M-60 300 Q200 420 420 360 Q250 700 210 1000 Q190 1400 330 1700 Q120 1640 -60 1700Z" fill={SA} opacity="0.75" /><path d="M1140 420 Q1010 800 1010 1120 Q980 1480 700 1700 Q560 1830 420 1990 L1140 1990Z" fill={SC} opacity="0.62" /><path d="M1140 900 Q1090 1300 930 1620 Q850 1790 760 1990 L1140 1990Z" fill={VIOLETA.dia} opacity="0.75" style={{ mixBlendMode: 'multiply' }} />
        <path d="M-60 -60 H1140 V230 Q960 420 760 315 Q560 440 330 325 Q140 420 -60 300Z" fill={SC} opacity="0.95" /><path d="M-60 -60 H1140 V200 Q960 350 760 270 Q560 380 330 280 Q140 350 -60 250Z" fill={VIOLETA.dia} style={{ mixBlendMode: 'multiply' }} /></g>
      <Aguada /><Aguada y={-150} op={0.5} />
      {/* arrugas y poros: la misma piel, trazo fino */}
      {[[[210, 1330], [330, 1420], [520, 1452]], [[250, 1385], [370, 1462], [500, 1492]], [[905, 640], [960, 600], [1000, 540]], [[915, 1150], [965, 1190], [1000, 1250]]].map((p, i) => <path key={i} d={trazo(p, 7, i + 3, { amp: 3 })} fill="#9A5A3C" opacity="0.6" />)}
      {[[210, 1560, 27, 22], [420, 1640, 24, 25], [640, 1590, 28, 23], [860, 1650, 23, 26], [330, 1760, 25, 21], [740, 1770, 27, 24]].map(([x, y, a, b]) => <g key={x} filter="url(#p6)"><ellipse cx={x} cy={y} rx={a} ry={b} fill="#B5683E" opacity="0.5" /><ellipse cx={x + 3} cy={y + 3} rx={a * 0.6} ry={b * 0.55} fill="#A2552E" opacity="0.4" /></g>)}
      {/* ceja y rizos del diseño, ampliados */}
      <g filter="url(#p6)"><path d="M170 392 Q520 292 900 330" stroke={COLOR.NICO.HAIR2} strokeWidth="78" fill="none" strokeLinecap="round" />
        {Array.from({ length: 15 }, (_, i) => { const t = i / 14, x = 180 + 700 * t, y = 392 - 150 * t * (1 - t) - 62 * t; return <path key={i} d={trazo([[x - 70, y + 16 - (i % 4) * 14], [x, y + 2 - (i % 4) * 14], [x + 90, y - 8 - (i % 4) * 12]], 6, i, { amp: 2, punta: 60 })} fill={i % 3 ? COLOR.NICO.HAIR : COLOR.NICO.HAIRH} opacity="0.8" />; })}</g>
      <g filter="url(#p6)">{RIZOS.map(([x, y, R]) => <g key={x}><circle cx={x} cy={y} r={R} fill={COLOR.NICO.HAIR} stroke={OUT} strokeWidth="20" /><path d={`M${x + R * 0.3} ${y - R} Q${x + R * 1.3} ${y} ${x + R * 0.1} ${y + R} Q${x + R * 0.8} ${y + R * 0.2} ${x + R * 0.3} ${y - R}Z`} fill={COLOR.NICO.HAIR2} /><path d={`M${x - R * 0.5} ${y + R * 0.35} q${R * 0.5} ${-R * 0.4} ${R} 0`} stroke={COLOR.NICO.HAIRH} strokeWidth="24" fill="none" strokeLinecap="round" />
        {[0.55, 0.72, 0.86].map((k, i) => <path key={k} d={trazo(Array.from({ length: 9 }, (_, j) => { const a = 0.5 + j * 0.26; return [x + Math.cos(a) * R * k, y + Math.sin(a) * R * k]; }), 6, i + x, { amp: 3 })} fill={i % 2 ? COLOR.NICO.HAIRH : COLOR.NICO.HAIR2} opacity="0.75" />)}</g>)}</g>
      <Aguada clip="p6r" />
      <OjoGigante cy={cy} r={r} caida={caida} rojez={rojez} tiembla={tiembla} reflejo={<g><rect x="380" y="800" width="320" height="320" fill="#1B2050" /><Manolo id="m6" x={540 + tiembla} y={925} escala={0.42} giroCabeza={-8} pose="acecha" sombra={{ lado: 1 }} /></g>}>
        {caida < 0.84 ? <>{mini('na', 312, -1, 'llorando')}{mini('nb', 768, 1, 'asustado')}</> : null}
      </OjoGigante>
      {/* lágrima del diseño (llorando), ampliada */}
      <g transform={`translate(560 ${1322 + lagrima * 240}) scale(${3.4 + lagrima})`}><path d="M3 4 q-17 25 0 38 q17 -13 0 -38Z" fill={VIOLETA.dia} style={{ mixBlendMode: 'multiply' }} /><path d="M0 0 q-17 25 0 38 q17 -13 0 -38Z" fill="#8FD8FF" stroke={OUT} strokeWidth="4" /><path d="M2 6 q12 18 0 29 q-4 -2 -6 -5 q9 -8 6 -24Z" fill="#5FA8DC" /><path d="M-4 22 q0 7 5 9" stroke="#FFFFFF" strokeWidth="3" fill="none" strokeLinecap="round" /></g>
    </Capa>
    <Vineta op={0.3} color="#5A2A3E" />
  </Escena>;
};

// P7 · silencio. Nico parpadeó: el mismo pasillo de P4, vacío. Solo queda la cinta suelta.
export const P7 = ({ cierre = 0, zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy, origen: `540px ${CAM.g3.vy}px` };
  return <Escena>
    <Fondo g="g3" luz={5} {...c} apagado={1} brillo={1.38} haz={0.26} suelo={<g transform="translate(24 -8) scale(0.86)" opacity="0.8" style={{ filter: 'blur(5px)' }}><path d={RIZADA} stroke="#5A5078" strokeWidth="34" fill="none" strokeLinecap="round" /></g>} />
    <Capa {...c}><g transform="translate(24 -18) scale(0.86)"><CintaRizada /></g></Capa>
    <Capa><Parpados cierre={cierre} /></Capa><Vineta op={0.45} />
  </Escena>; };
const RIZADA = 'M470 1385 C560 1330 690 1372 650 1424 C612 1470 530 1428 590 1398 C650 1370 740 1392 770 1420';
const CintaRizada = () => <g fill="none" strokeLinecap="round"><defs><Pulso id="cr" escala={7} frec={0.03} /></defs><g filter="url(#cr)"><path d={RIZADA} stroke="#4A3216" strokeWidth="33" /><path d={RIZADA} stroke="#F2C541" strokeWidth="23" /><path d={RIZADA} stroke="#C08A2E" strokeWidth="7" transform="translate(0 7)" opacity="0.8" /><path d={RIZADA} stroke="#4A3216" strokeWidth="12" strokeDasharray="3 19" strokeLinecap="butt" /></g></g>;

// P8 · golpe: se encienden las luces, vuelve el color. Nico delante y abajo; Ramiro detrás y arriba. asoma 0…1 = Manolo sale de detrás de Ramiro y le toca el hombro a Nico (chiste tarde).
// brazo = 0 linterna en alto … 1 brazo abajo · nicoTarde / ramiroTarde = cada uno reacciona a su tiempo · destello 0,6→0 y anillo 0→1 = golpe
const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
export const P8 = ({ destello = 0, anillo = 0, foco = 1, giroCuerpoR = 0, tocar = asoma > 0.5 ? 1 : 0, asoma = 0, bocaRamiro = 'abierta', ramiroTarde = asoma > 0.5, nicoTarde = asoma > 0.5, brazo = asoma > 0.5 ? 1 : 0, giroRamiro = 0, yRamiro = 0, ang = -36, miradaNico, parpadeoNico = 0, giroNico = 0, yNico = 0, parpadeoRamiro = 0, polvo = 1, zoom = 1, dx = 0, dy = 0, expNico, bocaNico }) => {
  const c = { zoom, dx, dy }, XR = 650, YR = 590 + yRamiro, ER = 1.22, XN = 540, YN = 1190 + yNico, EN = 1.3, XM = 640 - 285 * asoma, YM = 862, EM = 1.15;
  const gr = (giroCuerpoR * Math.PI) / 180, H0 = [-94, 156], codo = mix([-202, 160], [-160, 268], brazo), mano = mix([-306, 62], [-128, 384], brazo), palma = mix(mano, codo, -0.17), px = (p) => [XR + ER * (p[0] * Math.cos(gr) - (p[1] + 40) * Math.sin(gr)), YR + ER * (p[0] * Math.sin(gr) + (p[1] + 40) * Math.cos(gr))];
  const A = ((ang + brazo * 35 + giroCuerpoR) * Math.PI) / 180, [mx, my] = px(palma), lx = mx - Math.sin(A) * 88, ly = my + Math.cos(A) * 88, tx = lx - Math.sin(A) * 400, ty = ly + Math.cos(A) * 400, luzOn = Math.max(0, 1 - brazo * 2.5);
  const gm = (1.5 * asoma * Math.PI) / 180, S = { lado: 1, color: VIOLETA.dia }, pie = (y, e) => y + 870 * e, poseR = [[`M${H0} L${codo} L${mano}`, palma, codo, H0], ['M94 156 Q170 290 104 380', [96, 392]]], k1 = Math.min(1, tocar / 0.55), k2 = Math.max(0, (tocar - 0.55) / 0.45), sv = (t) => t * t * (3 - 2 * t), mR = k2 > 0 ? mix([26, 336], [70, 424], k2 * k2) : mix([100, 392], [26, 336], sv(k1)), poseM = [[[-86, 150], [-104, 280], [-100, 400]], [[86, 150], [128, 270], mR]], luzP = foco < 1 ? { filter: `brightness(${(0.36 + 0.64 * foco).toFixed(3)})` } : undefined;
  return <Escena fondo="#B7A08A">
    <Fondo g="g1" luz="dia" foco={foco} {...c} brillo={1.2} haz={0.2} destello={destello} suelo={<>
      <Contacto x={XR} y={pie(YR, ER)} r={150} /><SombraSuelo id="g8" x={XR} y={pie(YR, ER)} k={0.62} alto={0.3}><DonRamiro id="g8s" x={XR} y={YR} escala={ER} pose={poseR} /></SombraSuelo>
      {asoma > 0.02 ? <><Contacto x={XM} y={pie(YM, EM)} r={140} /><SombraSuelo id="m8" x={XM} y={pie(YM, EM)} k={0.62} alto={0.3}><Manolo id="m8s" x={XM} y={YM} escala={EM} pose={poseM} /></SombraSuelo></> : null}</>} />
    <Capa><Anillo cy={820} t={anillo} /></Capa>
    <Capa {...c} prof={PROF.medio}><g style={luzP}>
      {asoma > 0.02 ? <Manolo id="m8" x={XM} y={YM} escala={EM} giro={1.5 * asoma} giroCabeza={8} sombra={S} pose={poseM} /> : null}
      <DonRamiro id="g8" x={XR} y={YR} escala={ER} giro={giroCuerpoR} exp={ramiroTarde ? 'sorprendido' : 'decidido'} giroCabeza={giroRamiro} parpadeo={parpadeoRamiro} boca={ramiroTarde ? undefined : bocaRamiro} mirada={ramiroTarde ? [-9, 6] : [-6, 5]} sombra={S} linterna={{ ang: ang + brazo * 35 }} pose={poseR} />
      {luzOn > 0 ? <HazLinterna id="hz1" x={lx} y={ly} x2={tx} y2={ty} r1={16} r2={150} op={luzOn} polvo={polvo} /> : null}</g>
      {foco < 0.7 ? <Brillo cx={XM} cy={YM} e={EM} giro={8 + 1.5 * asoma} op={Math.min(1, (0.7 - foco) * 3)} /> : null}
    </Capa>
    <Capa {...c} prof={PROF.personaje}><g style={luzP}>
      <Nico id="n8" x={XN} y={YN} escala={EN} exp={expNico || (nicoTarde ? 'asustado' : 'sorprendido')} giroCabeza={giroNico} parpadeo={parpadeoNico} mirada={miradaNico || (nicoTarde ? [-12, 0] : [5, -9])} boca={nicoTarde ? 'ondulada' : bocaNico} pose="normal" sombra={S} />
      {luzOn > 0 ? <HazLinterna id="hz2" x={lx} y={ly} x2={tx} y2={ty} r1={16} r2={150} op={0.3 * luzOn} foco={false} /> : null}
    </g></Capa>
    {/* la mano pasa por delante justo cuando está al lado de Nico, sin taparlo: así no aparece de golpe */}
    {k2 > 0 ? <Capa {...c} prof={PROF.medio}><g style={luzP}><ManoManolo x={XM + EM * (mR[0] * Math.cos(gm) - (mR[1] + 40) * Math.sin(gm))} y={YM + EM * (mR[0] * Math.sin(gm) + (mR[1] + 40) * Math.cos(gm))} e={EM * (1 + 0.35 * k2)} giro={12 + 14 * k2} /></g></Capa> : null}
  </Escena>;
};

export const PLANOS = [
  { id: 'P1', C: P1, desde: 0, hasta: 27 }, { id: 'P2', C: P2, desde: 27, hasta: 60 }, { id: 'P3', C: P3, desde: 60, hasta: 101 }, { id: 'P4', C: P4, desde: 101, hasta: 132 },
  { id: 'P5', C: P5, desde: 132, hasta: 162 }, { id: 'P6', C: P6, desde: 162, hasta: 212 }, { id: 'P7', C: P7, desde: 212, hasta: 239 },
  { id: 'P8a', C: P8, desde: 239, hasta: 282, props: {} }, { id: 'P8b', C: P8, desde: 282, hasta: 300, props: { asoma: 1 } },
];
