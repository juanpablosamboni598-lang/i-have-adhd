// Los 8 planos. Cada uno recibe props con el estado que se anima; los valores por defecto son el cuadro de muestra.
// Cámara: zoom, dx y dy mueven cada capa según su profundidad (fondo ×1 · medio ×1,15 · personaje ×1,3 · cerca ×1,5).
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { enSuelo, enPantalla } from './mundo';
import { Fondo, HazDelante, Cerca, CAM, PROF } from './Fondo';
import { Cinta, CintaSuelo } from './Cinta';
import { Capa, Vineta, Motas, Parpados, OjoGigante, HazLinterna, Anillo, Aguada, Pulso, Congelado, Gotas, Nubecita } from './efectos';
import { BordeLuz, SombraSuelo, VIOLETA } from './sombras';
import { trazo } from './mano';
import { Nico, DonRamiro, Manolo, OUT, COLOR } from './personajes';

export const Escena = ({ children, fondo = '#1C1A26' }) => <AbsoluteFill style={{ backgroundColor: fondo, overflow: 'hidden', isolation: 'isolate' }}>{children}</AbsoluteFill>;
export const Contacto = ({ x, y, r }) => <ellipse cx={x} cy={y} rx={r} ry={r * 0.17} fill="#5A5078" opacity="0.8" style={{ filter: 'blur(5px)' }} />;
// Mano de Manolo por delante de alguien: la misma elipse del diseño (18×22), a la escala que toque
export const ManoManolo = ({ x, y, e, giro = 0, lado = 1 }) => <g transform={`translate(${x} ${y}) rotate(${giro}) scale(${e})`}><ellipse rx="18" ry="22" fill="#EADBC4" stroke={OUT} strokeWidth="4" /><path d="M-10 -12 Q-2 -18 8 -14" stroke="#FFF6E8" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M3 20 Q19 10 16 -8 Q9 8 -6 19Z" transform={`scale(${lado} 1)`} fill={VIOLETA.noche} style={{ mixBlendMode: 'multiply' }} /></g>;

// Todo lo que hay dentro se inclina y se aplasta con los pies clavados en (x,y): q > 0 aplasta, q < 0 estira
export const Planta = ({ x, y, q = 0, giro = 0, children }) => <g transform={`translate(${x} ${y}) rotate(${giro}) scale(${1 + q * 0.55} ${1 - q}) translate(${-x} ${-y})`}>{children}</g>;
export const planta = ([X, Y], x, y, q, giro) => { const g = (giro * Math.PI) / 180, u = (X - x) * (1 + q * 0.55), v = (Y - y) * (1 - q); return [x + u * Math.cos(g) - v * Math.sin(g), y + u * Math.sin(g) + v * Math.cos(g)]; };
export const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
export const brazoN = (n) => [`M${n[0]} ${n[1]} Q${n[2]} ${n[3]} ${n[4]} ${n[5]}`, [n[6], n[7]]];   // brazo de Nico o Ramiro en 8 números: se pueden mezclar dos poses

// P1 · "No parpadees." Peligro en el cuadro 0: Manolo detrás y arriba, con las garras en alto; Nico delante y abajo, de espaldas. Lámpara a la derecha.
// avance 0…1 = se le viene encima (crece y se inclina) · manos 0…1 = bajan hasta la cabeza de Nico. A oscuras le brillan los ojos.
// Ningún tramo del brazo queda horizontal: un degradado sobre una línea horizontal sale como barra negra.
export const Brillo = ({ cx, cy, e, giro, op = 1 }) => { const g = (giro * Math.PI) / 180; return <g opacity={op}>{[-34, 34].map((ox) => { const X = cx + e * (ox * Math.cos(g) + 76 * Math.sin(g)), Y = cy + e * (110 + ox * Math.sin(g) - 76 * Math.cos(g)); return <g key={ox}><circle cx={X} cy={Y} r={e * 9} fill="#FFF3C4" opacity="0.28" /><circle cx={X} cy={Y} r={e * 4.2} fill="#FFF9DC" /></g>; })}</g>; };
export const P1 = ({ zoom = 1, dx = 0, dy = 0, avance = 1, manos = 1, foco = 1, giroCabeza = -10, giroCuerpo = 0, giroNico = 0, yNico = 0, hombros = 0, gotas = -1 }) => {
  const c = { zoom, dx, dy }, xm = 545 - 10 * avance, y = 590 + avance * 60, e = 1.36 + avance * 0.16, gg = giroCuerpo + 5 + 2 * avance, luz = foco < 1 ? `brightness(${(0.36 + 0.64 * foco).toFixed(3)})` : undefined, S = { lado: -1, color: VIOLETA.noche };
  const m = manos < 1 ? manos * Math.abs(manos) : manos, mk = Math.min(1, Math.max(0, m)), gc = (gg * Math.PI) / 180, XN = 505, YN = 1230 + yNico, EN = 1.02;
  const px = ([X, Y]) => [xm + e * (X * Math.cos(gc) - (Y + 40) * Math.sin(gc)), y + e * (X * Math.sin(gc) + (Y + 40) * Math.cos(gc))], inv = (X, Y) => { const u = (X - xm) / e, v = (Y - y) / e; return [u * Math.cos(gc) + v * Math.sin(gc), -u * Math.sin(gc) + v * Math.cos(gc) - 40]; };
  // dos gestos distintos: una mano cae sobre la coronilla, la otra le rodea la cabeza por fuera
  const meta = [inv(XN - 92, YN - 72), inv(XN + 112, YN - 14)], alto = [[-152, -22], [156, -158]], codoA = [[-216, 84], [214, -8]], codoB = [[-150, 168], [196, 118]];
  const pose = [-1, 1].map((s, i) => { const h = mix(alto[i], meta[i], m), arc = Math.sin(Math.PI * mk); return [[s * 86, 150], mix(codoA[i], codoB[i], m), [h[0] + s * 44 * arc, h[1]]]; });
  const em = e * (1.3 - 0.1 * mk + 0.2 * Math.sin(Math.PI * mk));
  return <Escena>
    <Fondo g="g1" foco={foco} {...c} desenfoque={2} brillo={1.12} haz={0.16} />
    <Capa {...c} prof={PROF.medio}><defs><BordeLuz id="l1" ang={-40} px={7} escala={e} op={foco} /></defs>
      <g style={{ filter: luz }}><Manolo id="m1" x={xm} y={y} escala={e} giro={gg} giroCabeza={giroCabeza} luz="l1" sombra={S} pose={pose} /></g>
      {foco < 0.7 ? <Brillo cx={xm} cy={y} e={e} giro={giroCabeza + gg} op={Math.min(1, (0.7 - foco) * 3)} /> : null}
    </Capa>
    <Capa {...c} prof={PROF.personaje}><defs><BordeLuz id="l1n" ang={-40} px={7} escala={EN} op={foco} /></defs>
      <g style={{ filter: luz }}><Nico id="n1" deEspaldas x={XN} y={YN} escala={EN} giro={-4} giroCabeza={giroNico + 7} luz="l1n" sombra={S} pose={[brazoN(mix([-86, 150, -176, 226, -170, 318, -172, 342], [-86, 138, -206, 196, -200, 262, -206, 284], hombros)), brazoN(mix([86, 150, 168, 236, 122, 372, 116, 394], [86, 138, 204, 200, 192, 270, 196, 292], hombros))]} /></g></Capa>
    <Capa {...c} prof={PROF.medio}><g style={{ filter: luz }}>{[-1, 1].map((s, i) => { const [X, Y] = px(pose[i][2]); return <ManoManolo key={s} x={X} y={Y} e={em} giro={s * (10 + 22 * m)} lado={-1} />; })}</g><Gotas x={XN} y={YN - 120} t={gotas} e={1.5} abre={1.2} /></Capa>
    <Vineta op={0.3} />
  </Escena>;
};

// P2 · "Ese maniquí se mueve." Cara de Nico; a mitad de plano se para el tiempo (apagado 0 → 1): marco crema y −26 % de brillo, con todo su color.
export const P2 = ({ apagado = 1, zoom = 1.0, dx = 0, dy = 0, mirada = [0, -3], parpadeo = 0, deriva = 0, giroCabeza = 0, sube = 0, manos = 0 }) => { const c = { zoom, dx, dy };
  return <Escena><Congelado a={apagado}>
    <Fondo g="g1" {...c} desenfoque={7} brillo={1.2} haz={0.16} reencuadre="translate(-40px,60px) scale(1.12)" />
    <Capa><Motas deriva={deriva} n={9} color="#EFE4D2" /></Capa>
    <Capa {...c} prof={PROF.personaje}><defs><BordeLuz id="l2" ang={-40} px={9} escala={2.45} /></defs>
      <Nico id="n2" x={530} y={905 + sube} escala={2.45} giro={4} giroCabeza={giroCabeza - 9} exp="asustado" mirada={mirada} parpadeo={parpadeo} luz="l2" sombra={{ lado: -1, color: VIOLETA.noche }} pose={[brazoN([-86, 150, -146, 262, -124, 394, -120, 414]), brazoN([86, 150, 178, 300, 50, 246, 22, 236])]} /></Capa>
    {/* los hombros y las manos de Manolo, fuera de foco, a los dos lados: el espectador está en su sitio */}
    <Capa {...c} prof={PROF.cerca} desenfoque={9} brillo={0.62}>{[-1, 1].map((s) => <g key={s} transform={`translate(540 ${-46 * manos + (s > 0 ? -70 : 20)}) scale(${s} 1) translate(${-84 * manos} 0)`}><path d="M660 1560 Q540 1470 486 1330" stroke={OUT} strokeWidth="150" fill="none" strokeLinecap="round" /><path d="M660 1560 Q540 1470 486 1330" stroke="#B9A48C" strokeWidth="122" fill="none" strokeLinecap="round" /><ellipse cx="470" cy="1250" rx="78" ry="98" fill="#DCCBB2" stroke={OUT} strokeWidth="13" /></g>)}</Capa>
    <Vineta op={0.25} /></Congelado>
  </Escena>;
};

// P3 · "Estaba a diez metros." General de espaldas, galería en tres cuartos, con la distancia real en el suelo. Todo nítido: es un general.
export const P3 = ({ metros = 10, zoom = 1, dx = 0, dy = 0, rebote = 1, cinta = 1, escrito = 1, deriva = 0, respira = 0, giroNico = 0, giroM = 0, apagado = 1 }) => {
  const cam = CAM.g2, zM = 10, c = { zoom, dx, dy, origen: `540px ${CAM.g2.vy}px` }, m = enSuelo(cam, 'manolo', 0, zM), [px, py] = cam.p(0, 0, zM), n = enSuelo(cam, 'nico', 0.47, 0), [nx, ny] = cam.p(0.47, 0, 0), pm = [[[-86, 150], [-128, 262], [-84, 356]], [[86, 150], [150, 74], [172, -26]]], pn = [brazoN([-86, 150, -190, 250, -96, 366, -84, 378]), brazoN([86, 150, 140, 270, 128, 392, 126, 412])];
  return <Escena><Congelado a={apagado}>
    <Fondo g="g2" {...c} brillo={1.3} haz={0.2} suelo={<><Contacto x={px} y={py} r={36} /><SombraSuelo id="n3" x={nx} y={ny} k={-0.5} alto={-0.32}><Nico id="n3s" deEspaldas {...n} pose={pn} /></SombraSuelo></>} />
    <Capa {...c}><CintaSuelo cam={cam} x={0.98} sesgo={-0.062} zA={0.1} zB={0.1 + (zM - 0.35) * cinta} /></Capa>
    <Capa {...c}><defs><BordeLuz id="l3" ang={-110} px={2.6} escala={m.escala} /></defs><Manolo id="m3" {...m} pose={pm} giro={2} giroCabeza={giroM - 9} luz="l3" sombra={{ lado: 1 }} /></Capa>
    <HazDelante g="g2" op={0.07} {...c} />
    <Capa><Motas n={6} deriva={deriva} color="#EFE4D2" /></Capa>
    <Capa {...c} prof={PROF.personaje}><defs><BordeLuz id="l3n" ang={-150} px={6} escala={n.escala} /></defs><Nico id="n3" deEspaldas {...n} y={n.y + respira} giro={3} giroCabeza={giroNico - 6} pose={pn} luz="l3n" sombra={{ lado: 1 }} /></Capa>
    <Vineta op={0.25} /></Congelado><Capa>{metros > 0.3 ? <Cinta metros={metros} numero={10} rebote={rebote} rojo={false} escrito={escrito} /> : null}</Capa>
  </Escena>;
};

// P4 · "Parpadeaste dos veces." Desde los ojos de Nico. cierre 0→1→0.3 y al abrir Manolo ya está en `distancia` (10 o 5: la luz cambia con él).
const ACECHA = [[[-86, 150], [-182, 206], [-150, 322]], [[86, 150], [190, 96], [164, -22]]];
export const P4 = ({ distancia = 5, metros = 5, cierre = 0, rebote = 1, numero, escrito = 1, apagado = 1, pose = 'acecha', giroCabeza = 9, giro = 0, zoom = 1, dx = 0, dy = 0, luz = distancia > 7 ? 10 : 5 }) => { const cam = CAM.g3, c = { zoom, dx, dy, origen: `540px ${CAM.g3.vy}px` }, m = enSuelo(cam, 'manolo', 0, distancia), [px, py] = cam.p(0, 0, distancia), P = pose === 'acecha' ? ACECHA : pose, G = pose === 'acecha' ? 5 : 0;
  return <Escena><Congelado a={apagado}>
    <Fondo g="g3" luz={luz} {...c} brillo={1.25} haz={0.2} suelo={<><Contacto x={px} y={py} r={cam.esc(distancia) * 0.4} /><SombraSuelo id="m4" x={px} y={py} k={-0.3} alto={-0.2}><Manolo id="m4s" {...m} pose={P} /></SombraSuelo></>} />
    <Capa {...c} prof={PROF.medio}><defs><BordeLuz id="l4" ang={-125} px={5} escala={m.escala} /></defs><Manolo id="m4" {...m} pose={P} giro={giro + G} giroCabeza={giroCabeza - 2 * G} luz="l4" sombra={{ lado: 1 }} /></Capa>
    <HazDelante g="g3" luz={luz} op={0.08} {...c} /><Vineta op={0.25} /><Capa><Parpados cierre={cierre} /></Capa></Congelado>
    <Capa><Cinta metros={metros} numero={numero} escrito={escrito} rojo={false} rebote={rebote} /></Capa>
  </Escena>; };

// P5 · "Está a uno." Cara de Manolo a un metro. Quieto del todo: solo empuja la cámara.
export const P5 = ({ metros = 1, zoom = 1, dx = 0, dy = 0, rebote = 1, escrito = 1, apagado = 1, giro = 0, sube = 0, giroCabeza = -8, cierre = -1 }) => { const c = { zoom, dx, dy };
  return <Escena><Congelado a={apagado}>
    <Fondo g="g3" luz={5} {...c} desenfoque={8} brillo={1.3} haz={0.16} reencuadre="translate(60px,-120px) scale(1.25)" />
    <Capa {...c} prof={PROF.personaje} origen="540px 950px"><defs><BordeLuz id="l5" ang={-140} px={9} escala={2.6} /></defs>
      <Manolo id="m5" x={545} y={965 + sube} escala={2.6} giro={giro - 7} giroCabeza={giroCabeza - 2} pose={[[[-86, 150], [-132, 270], [-120, 392]], [[86, 150], [112, 276], [92, 392]]]} luz="l5" sombra={{ lado: 1, modo: 'media', color: '#7D7399' }} /></Capa>
    <Vineta op={0.3} />{cierre > -0.45 ? <Capa><Parpados cierre={cierre} /></Capa> : null}</Congelado><Capa><Cinta metros={metros} numero={1} escrito={escrito} rojo rebote={rebote} /></Capa>
  </Escena>; };

// P6 · "Y te arden los ojos." Gag literal: dos Nicos diminutos sostienen el párpado como si fuera un techo.
const RIZOS = [[-20, 30, 230], [330, -10, 250], [700, -10, 245], [1060, 40, 230]];
export const P6 = ({ caida = 0.07, rojez = 1, tiembla = 0, lagrima = 0, esfuerzo = 0, sudor = -1, zoom = 1, dx = 0, dy = 0 }) => {
  const cy = 900, r = 15.6, hundido = (caida - 0.07) * 2 * 27 * r, [SA, SB, SC] = COLOR.NICO.SK;
  const pie = cy - 240 + 870 * 0.55, sy = Math.max(0.24, 1 - hundido / 530), baja = Math.min(95, Math.max(0, hundido - 530 * 0.87)); // los pies no se mueven: el párpado los aplasta
  const mini = (id, x, s, exp) => <g transform={`translate(${x + (s > 0 ? 1 : -1) * tiembla * 0.9} ${pie + baja}) scale(${1 + (1 - sy) * 0.45} ${sy}) translate(${-x} ${-pie})`}><Gotas x={x} y={cy - 240 - 40} t={sudor < 0 ? -1 : (sudor + (s > 0 ? 4 : 0)) % 11} e={0.8} n={4} abre={0.7} /><Nico id={id} x={x} y={cy - 240} escala={0.55} pose="empuja" exp={exp} giro={s * 3 + tiembla * 0.4 + s * esfuerzo * 1.6} giroCabeza={s * (6 + esfuerzo * 5)} sombra={{ lado: 1, color: VIOLETA.dia }} /></g>;
  return <Escena fondo={SB}>
    <Capa zoom={zoom} dx={dx} dy={dy} origen="540px 900px">
      <defs><Pulso id="p6" escala={18} frec={0.004} /><clipPath id="p6r">{RIZOS.map(([x, y, R]) => <circle key={x} cx={x} cy={y} r={R} />)}</clipPath></defs>
      <rect x="-60" y="-60" width="1200" height="2040" fill={SB} />
      {/* piel en tres tonos de borde duro, los del diseño: luz arriba a la izquierda, sombra abajo a la derecha */}
      <g filter="url(#p6)"><path d="M-60 300 Q200 420 420 360 Q250 700 210 1000 Q190 1400 330 1700 Q120 1640 -60 1700Z" fill={SA} opacity="0.75" /><path d="M1140 420 Q1010 800 1010 1120 Q980 1480 700 1700 Q560 1830 420 1990 L1140 1990Z" fill={SC} opacity="0.62" /><path d="M1140 900 Q1090 1300 930 1620 Q850 1790 760 1990 L1140 1990Z" fill={VIOLETA.dia} opacity="0.75" style={{ mixBlendMode: 'multiply' }} />
        <path d="M-60 -60 H1140 V230 Q960 420 760 315 Q560 440 330 325 Q140 420 -60 300Z" fill={SC} opacity="0.95" /><path d="M-60 -60 H1140 V200 Q960 350 760 270 Q560 380 330 280 Q140 350 -60 250Z" fill={VIOLETA.dia} style={{ mixBlendMode: 'multiply' }} /></g>
      <Aguada op={0.6} />
      {/* arrugas: la misma piel, trazo fino */}
      {[[[210, 1330], [330, 1420], [520, 1452]], [[250, 1385], [370, 1462], [500, 1492]], [[905, 640], [960, 600], [1000, 540]], [[915, 1150], [965, 1190], [1000, 1250]]].map((p, i) => <path key={i} d={trazo(p, 7, i + 3, { amp: 3 })} fill="#9A5A3C" opacity="0.6" />)}
      {/* ceja y rizos del diseño, ampliados */}
      <g filter="url(#p6)"><path d="M170 392 Q520 292 900 330" stroke={COLOR.NICO.HAIR2} strokeWidth="78" fill="none" strokeLinecap="round" /></g>
      <g filter="url(#p6)">{RIZOS.map(([x, y, R]) => <g key={x}><circle cx={x} cy={y} r={R} fill={COLOR.NICO.HAIR} stroke={OUT} strokeWidth="20" /><path d={`M${x + R * 0.3} ${y - R} Q${x + R * 1.3} ${y} ${x + R * 0.1} ${y + R} Q${x + R * 0.8} ${y + R * 0.2} ${x + R * 0.3} ${y - R}Z`} fill={COLOR.NICO.HAIR2} /><path d={`M${x - R * 0.5} ${y + R * 0.35} q${R * 0.5} ${-R * 0.4} ${R} 0`} stroke={COLOR.NICO.HAIRH} strokeWidth="24" fill="none" strokeLinecap="round" /></g>)}</g>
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

// P7 · silencio. Nico parpadeó: la misma galería de P4, vacía. Solo queda la cinta suelta.
export const P7 = ({ cierre = 0, zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy, origen: `540px ${CAM.g3.vy}px` };
  return <Escena><Congelado>
    <Fondo g="g3" luz={5} {...c} brillo={1.25} haz={0.24} suelo={<g transform="translate(24 -58) scale(0.86)" opacity="0.7"><path d={RIZADA} stroke="#5A5078" strokeWidth="30" fill="none" strokeLinecap="round" /></g>} />
    <Capa {...c}><g transform="translate(24 -68) scale(0.86)"><CintaRizada /></g></Capa><Vineta op={0.25} /><Capa><Parpados cierre={cierre} /></Capa></Congelado>
  </Escena>; };
const RIZADA = 'M470 1385 C560 1330 690 1372 650 1424 C612 1470 530 1428 590 1398 C650 1370 740 1392 770 1420';
const CintaRizada = () => <g fill="none" strokeLinecap="round"><defs><Pulso id="cr" escala={7} frec={0.03} /></defs><g filter="url(#cr)"><path d={RIZADA} stroke="#4A3216" strokeWidth="33" /><path d={RIZADA} stroke="#F2C541" strokeWidth="23" /><path d={RIZADA} stroke="#C08A2E" strokeWidth="7" transform="translate(0 7)" opacity="0.8" /><path d={RIZADA} stroke="#4A3216" strokeWidth="12" strokeDasharray="3 19" strokeLinecap="butt" /></g></g>;

// P8 · golpe: entra el día por el escaparate y vuelve el color. Sastrería en tres cuartos: Nico a la izquierda, Ramiro a la derecha y más atrás. asoma 0…1 = Manolo sale de detrás de Ramiro y le toca el hombro a Nico (chiste tarde).
// brazo = 0 linterna en alto … 1 brazo abajo (y Nico baja las manos) · nicoTarde / ramiroTarde = cada uno reacciona a su tiempo · destello 0,6→0 y anillo 0→1 = golpe
export const P8 = ({ destello = 0, anillo = 0, foco = 1, giroCuerpoR = 0, asoma = 0, tocar = asoma > 0.5 ? 1 : 0, bocaRamiro = 'abierta', ramiroTarde = asoma > 0.5, nicoTarde = asoma > 0.5, brazo = asoma > 0.5 ? 1 : 0, brazoNico = brazo, brazoNico2 = brazoNico, qN = 0, qR = 0, planN = 0, planR = 0, giroM = -3 * asoma, cabM = -9 * asoma, gotas = -1, nubeN = -1, nubeM = -1, giroRamiro = 0, yRamiro = 0, ang = -36, miradaNico, parpadeoNico = 0, giroNico = 0, yNico = 0, parpadeoRamiro = 0, polvo = 1, zoom = 1, dx = 0, dy = 0, expNico, bocaNico, enManoNico }) => {
  const cam = CAM.g4, c = { zoom, dx, dy }, r = enPantalla(cam, 'ramiro', 768, 2.3), n = enPantalla(cam, 'nico', 330, 1.92), mm = enPantalla(cam, 'manolo', 768 - 210 * asoma, 2.42), XR = r.x, YR = r.y + yRamiro, ER = r.escala, XN = n.x, YN = n.y + yNico, EN = n.escala, XM = mm.x, YM = mm.y, EM = mm.escala, gR = giroCuerpoR + 3;
  const gr = (gR * Math.PI) / 180, H0 = [-94, 156], codo = mix([-168, 246], [-158, 270], brazo), mano = mix([-218, 128], [-120, 384], brazo), palma = mix(mano, codo, -0.17), px = (p) => [XR + ER * (p[0] * Math.cos(gr) - (p[1] + 40) * Math.sin(gr)), YR + ER * (p[0] * Math.sin(gr) + (p[1] + 40) * Math.cos(gr))];
  const AL = ang + 100 - brazo * 64, A = ((AL + gR) * Math.PI) / 180, [mx, my] = px(palma), lx = mx - Math.sin(A) * 60, ly = my + Math.cos(A) * 60, tx = lx - Math.sin(A) * 250, ty = ly + Math.cos(A) * 250, luzOn = Math.max(0, 1 - brazo * 2.5);
  const gm = (giroM * Math.PI) / 180, S = { lado: 1, color: VIOLETA.dia }, poseR = [[`M${H0} L${codo} L${mano}`, palma, codo, H0], brazoN([94, 156, 214, 258, 104, 372, 92, 382])], k1 = Math.min(1, tocar / 0.55), k2 = Math.max(0, (tocar - 0.55) / 0.45), sv = (t) => t * t * (3 - 2 * t);
  const hombro = planta([XN + EN * 84, YN + EN * 176], XN, n.pie, qN, planN), u = (hombro[0] - XM) / EM, v = (hombro[1] - YM) / EM, meta = [u * Math.cos(gm) + v * Math.sin(gm), -u * Math.sin(gm) + v * Math.cos(gm) - 40];
  const mL = k2 > 0 ? mix([-96, 236], meta, k2 * k2) : mix([-100, 392], [-96, 236], sv(k1)), poseM = [[[-86, 150], mix([-104, 280], [-150, 236], sv(k1)), mL], [[86, 150], [160, 258], [88, 352]]];
  const poseN = [brazoN(mix([-86, 150, -176, 200, -164, 300, -168, 322], [-86, 150, -194, 250, -98, 366, -86, 378], brazoNico)), brazoN(mix([86, 150, 196, 206, 142, 78, 134, 58], [86, 150, 142, 270, 126, 392, 124, 412], brazoNico2))], luzP = foco < 1 ? { filter: `brightness(${(0.36 + 0.64 * foco).toFixed(3)})` } : undefined;
  return <Escena fondo="#B7A08A">
    <Fondo g="g4" luz="dia" foco={foco} {...c} haz={0.2} destello={destello} suelo={<>
      <SombraSuelo id="g8" x={XR} y={r.pie} k={1.35} alto={0.24}><DonRamiro id="g8s" x={XR} y={r.y} escala={ER} pose={poseR} /></SombraSuelo><SombraSuelo id="n8" x={XN} y={n.pie} k={1.35} alto={0.24}><Nico id="n8s" x={XN} y={n.y} escala={EN} pose={poseN} /></SombraSuelo>
      {asoma > 0.02 ? <SombraSuelo id="m8" x={XM} y={mm.pie} k={1.35} alto={0.24}><Manolo id="m8s" x={XM} y={YM} escala={EM} pose={poseM} /></SombraSuelo> : null}</>} />
    <Capa><Anillo cy={820} t={anillo} /></Capa>
    <Capa {...c} prof={PROF.medio}><g style={luzP}>
      {asoma > 0.02 ? <Manolo id="m8" x={XM} y={YM} escala={EM} giro={giroM} giroCabeza={cabM} sombra={S} pose={poseM} /> : null}
      <Nubecita x={XM + 40} y={mm.pie - 6} t={nubeM} e={0.8} />
      <Planta x={XR} y={r.pie} q={qR} giro={planR}><DonRamiro id="g8" x={XR} y={YR} escala={ER} giro={gR} exp={ramiroTarde ? 'sorprendido' : 'decidido'} giroCabeza={giroRamiro - 7} parpadeo={parpadeoRamiro} boca={ramiroTarde ? undefined : bocaRamiro} mirada={ramiroTarde ? [-9, 4] : [-8, 3]} sombra={S} linterna={{ ang: AL }} pose={poseR} />
      {luzOn > 0 ? <HazLinterna id="hz1" x={lx} y={ly} x2={tx} y2={ty} r1={13} r2={96} op={luzOn * 0.8} polvo={polvo} /> : null}</Planta></g>
      {foco < 0.7 ? <Brillo cx={XM} cy={YM} e={EM} giro={-12 * asoma} op={Math.min(1, (0.7 - foco) * 3)} /> : null}
    </Capa>
    <Capa {...c} prof={PROF.personaje}><g style={luzP}>
      <Nubecita x={XN - 60} y={n.pie - 4} t={nubeN} e={0.9} lado={-1} /><Nubecita x={XN + 60} y={n.pie - 4} t={nubeN} e={0.9} />
      <Planta x={XN} y={n.pie} q={qN} giro={planN}><Nico id="n8" x={XN} y={YN} escala={EN} giro={-5 + 3 * brazoNico} exp={expNico || (nicoTarde ? 'asustado' : 'sorprendido')} giroCabeza={giroNico + 8 - 4 * brazoNico} parpadeo={parpadeoNico} mirada={miradaNico ? [Math.abs(miradaNico[0]), miradaNico[1] * 0.5] : nicoTarde ? [12, 2] : [9, -3]} boca={nicoTarde ? 'ondulada' : bocaNico} sombra={S} pose={poseN} />{enManoNico ? enManoNico({ x: XN, y: YN, escala: EN, giro: -5 + 3 * brazoNico, mano: poseN[1][1] }) : null}<Gotas x={XN} y={YN - 105} t={gotas} e={1.05} abre={0.8} /></Planta>
    </g></Capa>
    {/* la mano pasa por delante justo cuando está al lado de Nico, sin taparlo: así no aparece de golpe */}
    {k2 > 0 ? <Capa {...c} prof={PROF.medio}><g style={luzP}><ManoManolo x={XM + EM * (mL[0] * Math.cos(gm) - (mL[1] + 40) * Math.sin(gm))} y={YM + EM * (mL[0] * Math.sin(gm) + (mL[1] + 40) * Math.cos(gm))} e={EM * (1 + 0.25 * k2)} giro={-12 - 14 * k2} /></g></Capa> : null}
    <Cerca g="g4" foco={foco} {...c} />
  </Escena>;
};

export const PLANOS = [
  { id: 'P1', C: P1, desde: 0, hasta: 27 }, { id: 'P2', C: P2, desde: 27, hasta: 60 }, { id: 'P3', C: P3, desde: 60, hasta: 101 }, { id: 'P4', C: P4, desde: 101, hasta: 132 },
  { id: 'P5', C: P5, desde: 132, hasta: 162 }, { id: 'P6', C: P6, desde: 162, hasta: 212 }, { id: 'P7', C: P7, desde: 212, hasta: 239 },
  { id: 'P8a', C: P8, desde: 239, hasta: 282, props: {} }, { id: 'P8b', C: P8, desde: 282, hasta: 300, props: { asoma: 1 } },
];
