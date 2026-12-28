// Planos nuevos de "No parpadees". Los valores por defecto son el cuadro de muestra. zoom, dx, dy = cámara con paralaje, como en la prueba.
// En pantalla: ojo izquierdo = el que se ve a la izquierda.
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { CARAS, Panuelo, ManoNico, Rayitas, Soplo, Mota, aPant, aLocal, lim } from './base';
import { Fondo, HazDelante, CAM, PROF } from '../../prueba-estilo/src/Fondo';
import { enPantalla, enSuelo } from '../../prueba-estilo/src/mundo';
import { trazo, ruido1 } from '../../prueba-estilo/src/mano';
import { Cinta, Tiza } from '../../prueba-estilo/src/Cinta';
import { Capa, Vineta, Motas, Parpados, Anillo, Congelado, Gotas } from '../../prueba-estilo/src/efectos';
import { BordeLuz, SombraSuelo, VIOLETA } from '../../prueba-estilo/src/sombras';
import { Nico, DonRamiro, Manolo, OUT } from '../../prueba-estilo/src/personajes';
import { Escena, Contacto, ManoManolo, Planta, Brillo, brazoN, mix, P8 } from '../../prueba-estilo/src/planos';

const NOCHE = { lado: 1, color: VIOLETA.noche }, DIA = { lado: 1, color: VIOLETA.dia };
const BAJA = [[-86, 150], [-104, 280], [-100, 400]], BAJA_D = [[86, 150], [104, 280], [100, 400]];
const PASO = [[[-40, 640], [-44, 800]], [[104, 590], [72, 736]]], QUIETO = [[[-40, 640], [-44, 800]], [[40, 640], [44, 800]]];
const pasoM = (t) => PASO.map((p, i) => p.map((q, j) => mix(QUIETO[i][j], q, t)));

// 2b · "cuando nadie lo mira." Nico mira a otro lado; detrás, Manolo cambia de pose en un corte seco (pose 0 → 1).
export const N2b = ({ pose = 1, apagado = 1, mirada = [-12, -3], vuelta = -1, parpadeo = 0, giroCabeza = 0, zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy }, cam = CAM.g6, m = pose ? enPantalla(cam, 'manolo', 775, 2.75) : enPantalla(cam, 'manolo', 800, 4.3);
  const pm = pose ? [[[-86, 150], [-196, 74], [-150, -60]], [[86, 150], [190, 40], [128, -120]]] : [BAJA, BAJA_D];
  return <Escena><Congelado a={apagado}>
    <Fondo g="g6" {...c} brillo={1.3} haz={0.2} desenfoque={1.5} suelo={<Contacto x={m.x} y={m.pie} r={130 * m.escala} />} />
    <Capa {...c} prof={PROF.medio}><defs><BordeLuz id="b2m" ang={-160} px={5} escala={m.escala} /></defs><Manolo id="n2m" x={m.x} y={m.y} escala={m.escala} giro={pose ? -5 : 0} giroCabeza={pose ? 12 : 0} vuelta={-0.8} pose={pm} luz="b2m" sombra={NOCHE} /></Capa>
    <Capa {...c} prof={PROF.personaje}><defs><BordeLuz id="b2n" ang={-170} px={8} escala={1.9} /></defs><Nico id="n2n" x={395} y={965} escala={1.9} giro={-3} giroCabeza={giroCabeza - 5} exp="normal" cejas={['alto', 'normal']} vuelta={vuelta} mirada={mirada} parpadeo={parpadeo} luz="b2n" sombra={NOCHE} pose={[brazoN([-86, 150, -150, 262, -120, 394, -116, 414]), brazoN([86, 150, 150, 262, 118, 394, 114, 414])]} /></Capa>
    <Vineta op={0.25} /></Congelado>
  </Escena>; };

// 3 · "Y estás encerrado con él hasta que abran." reja 0 arriba … 1 abajo · candado 0…1 cae y se cierra · asoma 0…1 = Manolo entra en cuadro.
const ZE = 3.66, PX = 1.3, PH = 2.1;
const Reja = ({ cam, reja }) => { const y0 = PH * (1 - reja), q = (x, y) => cam.p(x, y, ZE), V = [], Hz = [];
  for (let x = -PX + 0.13; x < PX; x += 0.2) V.push([q(x, y0), q(x, PH)]); for (let y = y0 + 0.36; y < PH - 0.05; y += 0.42) Hz.push([q(-PX, y), q(PX, y)]);
  const B = [q(-PX, y0), q(PX, y0), q(PX, y0 + 0.15), q(-PX, y0 + 0.15)];
  return <g>{[...V, ...Hz].map((p, i) => <path key={i} d={trazo(p, 17, i, { amp: 1, punta: 1 })} fill={OUT} />)}{[...V, ...Hz].map((p, i) => <path key={`a${i}`} d={trazo(p, 9, i, { amp: 1, punta: 1 })} fill="#8C86A0" />)}
    {V.map((p, i) => <path key={`l${i}`} d={trazo(p.map(([a, b]) => [a - 3, b]), 3, i, { amp: 1, punta: 1 })} fill="#E9C99A" />)}
    <path d={`M${B.join('L')}Z`} fill="#6F6A88" stroke={OUT} strokeWidth="7" strokeLinejoin="round" /><path d={trazo([[B[3][0] + 8, B[3][1] + 9], [B[2][0] - 8, B[2][1] + 9]], 5, 3)} fill="#E9C99A" /></g>; };
const Candado = ({ x, y, t = 1, e = 1 }) => { const c = lim(t * 1.6), s = 1 - lim((t - 0.7) / 0.3); return <g transform={`translate(${x} ${y - 260 * (1 - c) ** 2}) rotate(${(1 - c) * 24}) scale(${e})`} opacity={t > 0 ? 1 : 0}>
  <path d={`M-22 -8 V${-34 - 16 * s} A22 24 0 0 1 22 ${-34 - 16 * s} V${s > 0.4 ? -22 : -8}`} stroke={OUT} strokeWidth="21" fill="none" /><path d={`M-22 -8 V${-34 - 16 * s} A22 24 0 0 1 22 ${-34 - 16 * s} V${s > 0.4 ? -22 : -8}`} stroke="#B9B6C8" strokeWidth="11" fill="none" />
  <path d="M-42 -12 Q0 -18 42 -12 L44 54 Q0 62 -44 54Z" fill="#E2A93C" stroke={OUT} strokeWidth="6" strokeLinejoin="round" /><path d="M14 -14 L42 -11 L44 54 L20 57 Q26 20 14 -14Z" fill="#A9743A" /><path d="M-30 -2 V36" stroke="#FFE08A" strokeWidth="6" strokeLinecap="round" /><path d="M0 10 a8 8 0 1 1 .1 0 M0 12 V34" stroke={OUT} strokeWidth="8" fill={OUT} strokeLinecap="round" /></g>; };
export const N3 = ({ reja = 1, candado = 1, asoma = 1, giroManolo = 0, giroNico = 0, manos = 1, zoom = 1, dx = 0, dy = 0 }) => { const cam = CAM.g5, c = { zoom, dx, dy }, o = `540px ${cam.vy}px`, n = enPantalla(cam, 'nico', 345, 2.75), m = enPantalla(cam, 'manolo', 775 + 620 * (1 - asoma), 2.15), [cx, cy] = cam.p(0.1, 0.92, ZE), [sx, sy] = cam.p(0.66, 2.84, 3.7);
  return <Escena>
    <Fondo g="g5" {...c} brillo={1.3} haz={0.16} suelo={<><Contacto x={n.x} y={n.pie} r={100} />{asoma > 0 ? <SombraSuelo id="s3m" x={m.x} y={m.pie} k={-0.5} alto={-0.2}><Manolo id="s3mm" x={m.x} y={m.y} escala={m.escala} /></SombraSuelo> : null}</>} />
    <Capa {...c} origen={o}><Reja cam={cam} reja={reja} /><Candado x={cx} y={cy} t={candado} e={1.25} />
      {/* pizarra de la tienda */}
      <g transform={`translate(${sx} ${sy}) rotate(-2)`}><path d="M-70 -86 L0 -136 L70 -86" stroke={OUT} strokeWidth="6" fill="none" /><circle cy="-138" r="8" fill={OUT} /><path d="M-168 -88 Q0 -94 168 -88 L170 92 Q0 98 -170 92Z" fill="#8A5636" stroke={OUT} strokeWidth="6" strokeLinejoin="round" /><path d="M-150 -70 Q0 -75 150 -70 L151 74 Q0 79 -151 74Z" fill="#2B3040" stroke={OUT} strokeWidth="4" />
        <Tiza texto="ABRIMOS" y={-56} alto={50} grosor={5.5} id="t3a" /><Tiza texto="9:00" y={8} alto={56} grosor={6.5} id="t3b" color="#FFE08A" /></g></Capa>
    <Capa {...c} prof={PROF.medio} origen={o}><defs><BordeLuz id="b3n" ang={-60} px={5} escala={n.escala} /></defs><Nico id="n3n" deEspaldas x={n.x} y={n.y} escala={n.escala} giro={2} giroCabeza={giroNico} luz="b3n" sombra={{ lado: -1, color: VIOLETA.noche }} pose={[brazoN(mix([-86, 150, -122, 270, -104, 394, -102, 414], [-86, 150, -186, 150, -150, 14, -148, -8], manos)), brazoN(mix([86, 150, 122, 270, 104, 394, 102, 414], [86, 150, 186, 150, 150, 14, 148, -8], manos))]} /></Capa>
    <Capa {...c} prof={PROF.personaje} origen={o}><defs><BordeLuz id="b3m" ang={-160} px={6} escala={m.escala} /></defs><Manolo id="n3m" x={m.x} y={m.y} escala={m.escala} giro={-3} giroCabeza={giroManolo - 8} vuelta={-1} pose={[[[-86, 150], [-150, 252], [-96, 344]], BAJA_D]} luz="b3m" sombra={NOCHE} /></Capa>
    <Vineta op={0.35} />
  </Escena>; };

// 5b · "Saca la cuenta." escrito 0…1 las dos líneas · subraya 0…1 la barrita de tiza · traga 0…1 traga saliva
export const N5b = ({ apagado = 1, escrito = 1, subraya = 1, traga = 0.5, parpadeo = 0, mirada = [0, -11], zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy }, k = Math.sin(Math.PI * lim(traga)), a = lim(escrito / 0.55), b = escrito >= 1 ? 1 : lim((escrito - 0.55) / 0.45), R = Array.from({ length: 25 }, (_, i) => [230 + (620 * i) / 24, 716 + ruido1(4, i / 5) * 16]), nR = Math.max(2, Math.round(subraya * 25));
  return <Escena><Congelado a={apagado}>
    <Fondo g="g7" {...c} desenfoque={6} brillo={1.25} haz={0.12} reencuadre="translate(150px,60px) scale(1.25)" /><Capa><Motas n={7} color="#EFE4D2" /></Capa>
    <Capa {...c} prof={PROF.personaje}><defs><BordeLuz id="b5b" ang={-150} px={8} escala={1.75} /></defs><Nico id="n5b" x={540} y={1135 + 12 * k} escala={1.75} giro={0} giroCabeza={5} exp="asustado" mirada={mirada} parpadeo={parpadeo} boca={k > 0.5 ? 'triste' : 'ondulada'} luz="b5b" sombra={NOCHE}
      pose={[brazoN(mix([-86, 150, -140, 262, -120, 394, -118, 414], [-86, 140, -150, 240, -124, 380, -120, 400], k)), brazoN([86, 150, 176, 290, 60, 214, 34, 190])]} /></Capa>
    <Vineta op={0.3} /></Congelado>
    <Capa>{a > 0 ? <g transform="translate(540 0)"><Tiza texto="10 m ÷ 15" y={318} alto={158} escrito={a} id="t5a" /></g> : null}{b > 0 ? <g transform="translate(540 0)"><Tiza texto="parpadeos" y={512} alto={130} grosor={9.5} escrito={b} id="t5b" /></g> : null}
      {subraya > 0 ? <><path d={trazo(R.slice(0, nR), 13, 8, { amp: 1.5 })} fill="#F0606A" />{subraya < 1 ? <path d={`M${R[nR - 1]} l24 -40`} stroke="#FFFDF6" strokeWidth="17" strokeLinecap="round" /> : null}</> : null}</Capa>
  </Escena>; };

// 6a · "Entonces se te ocurre algo:" idea 0…1: de preocupado a ceja arriba y media sonrisa, con la mano en la barbilla
export const N6a = ({ idea = 1, parpadeo = 0, mirada, giroCabeza = 0, zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy }, si = idea > 0.5;
  return <Escena>
    <Fondo g="g7" {...c} desenfoque={8} brillo={1.35} haz={0.16} reencuadre="translate(-60px,120px) scale(1.5)" />
    <Capa {...c} prof={PROF.personaje}><defs><BordeLuz id="b6a" ang={-160} px={10} escala={2.75} /></defs><Nico id="n6a" x={550} y={880} escala={2.75} giro={-4} giroCabeza={giroCabeza + 9 * idea - 2} vuelta={0.75 * idea} {...(si ? CARAS.idea : { exp: 'preocupado' })} mirada={mirada || (si ? [9, -7] : [0, 5])} parpadeo={parpadeo} luz="b6a" sombra={NOCHE}
      pose={[brazoN([-86, 150, -140, 262, -120, 394, -118, 414]), brazoN(mix([86, 150, 122, 270, 104, 394, 102, 414], [86, 150, 186, 300, 70, 190, 34, 128], idea))]} /></Capa>
    <Vineta op={0.25} /></Escena>; };

// 6b y 6c · guiños. izq, der 0…1 por separado (en pantalla)
export const N6n = ({ izq = 1, der = 0, orgullo = 0, giroCabeza, zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy }, d = der - izq;
  return <Escena>
    <Fondo g="g7" {...c} desenfoque={6} brillo={1.35} haz={0.14} reencuadre="translate(-90px,40px) scale(1.28)" />
    <Capa {...c} prof={PROF.personaje}><defs><BordeLuz id="b6n" ang={-150} px={9} escala={2.15} /></defs><Nico id="n6n" x={540} y={900} escala={2.15} giro={d * 2} giroCabeza={giroCabeza ?? d * 8} {...CARAS.guino(izq, der)} boca={orgullo > 0.5 ? 'sonrisa' : 'chueca'} luz="b6n" sombra={NOCHE} pose={[brazoN([-86, 150, -196, 250, -96, 366, -84, 384]), brazoN([86, 150, 196, 250, 96, 366, 84, 384])]} /></Capa>
    <Vineta op={0.25} /></Escena>; };
// contraplano: lo que ve el ojo abierto. ojo −1 = está cerrado el izquierdo, 1 = el derecho, 0 = los dos abiertos. tapa 0…1 = se cierra ese ojo · cierre = párpado del que mira. paso 0…1 = pie en el aire
// un solo ojo abierto: los párpados redondeados de P4 a pantalla completa; la mitad del ojo que se cierra queda tapada por SU párpado cerrado, en sombra. tapa 0…1 = se cierra
const UnOjo = ({ s, tapa, cierre }) => { const id = s > 0 ? 'uoD' : 'uoI'; return <g><Parpados cierre={cierre} />{tapa > 0 ? <g transform={s > 0 ? 'translate(1080 0) scale(-1 1)' : undefined}><defs><linearGradient id={`${id}g`} x1="400" x2="500" y1="0" y2="20" gradientUnits="userSpaceOnUse"><stop offset="0" stopColor="#fff" /><stop offset="1" stopColor="#000" /></linearGradient><mask id={id} maskUnits="userSpaceOnUse" x="-60" y="-60" width="1200" height="2040"><rect x="-60" y="-60" width="1200" height="2040" fill={`url(#${id}g)`} /></mask></defs><g mask={`url(#${id})`}><Parpados cierre={tapa} /><rect x="-60" y="-60" width="1200" height="2040" fill="#120C18" opacity={0.42 * tapa} /></g></g> : null}</g>; };
export const N6m = ({ ojo = -1, cierre = 0, tapa = 1, paso = 1, distancia = 8, giro = 0, giroCabeza = 0, zoom = 1, dx = 0, dy = 0 }) => { const cam = CAM.g3, z = 1.75 * zoom, m = enSuelo(cam, 'manolo', 0, distancia), X = dx - 120 * ojo - (m.x - 540) * 1.75, c = { zoom: z, dx: X, dy: dy - 40, origen: '540px 880px' }, [px, py] = cam.p(0, 0, distancia);
  return <Escena>
    <AbsoluteFill style={{ transform: `translate(${X}px,${dy - 40}px) scale(${z})`, transformOrigin: '540px 880px' }}><Fondo g="g3" luz={distancia > 8.5 ? 9 : 8} brillo={1.35} haz={0.22} suelo={<><Contacto x={px} y={py} r={cam.esc(distancia) * 0.42} /><SombraSuelo id="s6m" x={px} y={py} k={-0.3} alto={-0.2}><Manolo id="s6mm" {...m} /></SombraSuelo></>} /></AbsoluteFill>
    <Capa {...c}><defs><BordeLuz id="b6m" ang={-110} px={3} escala={m.escala} /></defs><Manolo id="n6m" {...m} giro={giro - 4 * paso} giroCabeza={giroCabeza + 8 * paso} piernas={pasoM(paso)} pose={[[[-86, 150], mix([-104, 280], [-170, 226], paso), mix([-100, 400], [-128, 326], paso)], [[86, 150], mix([104, 280], [186, 96], paso), mix([100, 400], [158, -20], paso)]]} luz="b6m" sombra={{ lado: 1 }} /></Capa>
    <Vineta op={0.3} /><Capa>{ojo ? <UnOjo s={ojo} tapa={tapa} cierre={cierre} /> : <Parpados cierre={cierre} />}</Capa>
  </Escena>; };

// 7 · "Funciona." Dos viñetas: arriba Manolo clavado a 8 m con la cinta quieta; abajo Nico alterna los guiños. abre 0…1 = entra la viñeta de abajo
const recorte = (y0, y1, a, b) => `polygon(52px ${y0}px, 1028px ${y0 + a}px, 1028px ${y1}px, 52px ${y1 + b}px)`;
export const N7 = ({ izq = 0, der = 1, abre = 1, metros = 8, rebote = 1, paso = 1, giroCabeza, zoom = 1, dx = 0, dy = 0 }) => { const d = der - izq, y = 955 + 940 * (1 - abre), cam = CAM.g3, m = enSuelo(cam, 'manolo', 0, 8), [px, py] = cam.p(0, 0, 8), marco = [[56, y - 6], [1024, y - 42], [1024, 1822], [56, 1824], [56, y - 6]], alza = 935 - m.y - 870 * m.escala;
  return <Escena fondo="#232B50">
    <AbsoluteFill style={{ filter: 'brightness(0.95)' }}>
      <AbsoluteFill style={{ transform: `translate(${dx}px,${dy + alza}px) scale(${1.15 * zoom})`, transformOrigin: `540px ${m.y + 870 * m.escala}px` }}><Fondo g="g3" luz={8} brillo={1.3} haz={0.2} suelo={<Contacto x={px} y={py} r={75} />} /><Capa><defs><BordeLuz id="b7m" ang={-110} px={3} escala={m.escala} /></defs><Manolo id="n7m" {...m} giro={-4 * paso} giroCabeza={8 * paso} piernas={pasoM(paso)} pose={[[[-86, 150], [-170, 226], [-128, 326]], [[86, 150], [186, 96], [158, -20]]]} luz="b7m" sombra={{ lado: 1 }} /></Capa></AbsoluteFill></AbsoluteFill>
    <Vineta op={0.2} /><Capa><g transform="translate(540 500) scale(0.78) translate(-540 -500)"><Cinta metros={metros} rojo={false} rebote={rebote} y={417} /></g></Capa>
    <AbsoluteFill style={{ clipPath: recorte(y, 1822, -36, 0), backgroundColor: '#1C1A26', isolation: 'isolate' }}>
      <Fondo g="g7" zoom={zoom} desenfoque={6} brillo={1.45} haz={0.14} reencuadre="translate(60px,420px) scale(1.2)" />
      <Capa><defs><BordeLuz id="b7n" ang={-150} px={8} escala={1.72} /></defs><Nico id="n7n" x={540} y={y + 372} escala={1.72} giro={d * 2} giroCabeza={giroCabeza ?? d * 9} {...CARAS.guino(izq, der)} boca="sonrisa" luz="b7n" sombra={NOCHE} pose={[brazoN([-86, 150, -196, 250, -96, 366, -84, 384]), brazoN([86, 150, 196, 250, 96, 366, 84, 384])]} /></Capa></AbsoluteFill>
    <Capa><path d={trazo(marco, 24, 9, { amp: 4, paso: 120, punta: 1 })} fill="#F4EADB" /></Capa>
  </Escena>; };

// 8 · "Hasta que te pica la nariz." mota 0…1 baja y se posa · pica 0…1 rubor y rayitas · tiembla en px · aguanta 0…1 = el estornudo viene
export const N8 = ({ mota = 1, pica = 1, tiembla = 0, bizco = 1, aguanta = 0, zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy, origen: '540px 900px' }, e = 6.2, X = 540, Y = 535, NX = X + (2 + tiembla) * e, NY = Y + 58 * e, t = lim(mota), mx = NX + 14 + Math.sin(t * 9) * 170 * (1 - t), my = NY - 62 - 640 * (1 - t);
  const cara = aguanta > 0.02 ? CARAS.aguanta(aguanta) : CARAS.pica(bizco);
  return <Escena>
    <Fondo g="g7" desenfoque={9} brillo={1.35} haz={0.14} reencuadre="translate(-40px,0px) scale(1.4)" />
    <Capa {...c}><Nico id="n8" x={X} y={Y} escala={e} giroCabeza={0} {...cara} nariz={[tiembla, 0]} extra={`<ellipse cx="${2 + tiembla}" cy="57" rx="19" ry="12" fill="#FF7E93" opacity="${0.62 * pica}"/><path d="M${-4 + tiembla} 56 q6 8 12 0" stroke="#8E4A34" stroke-width="4.5" fill="none" stroke-linecap="round"/>`} sombra={{ lado: 1, color: VIOLETA.noche, op: 0.8 }} pose="normal" />
      {[-1, 1].map((s) => <Rayitas key={s} x={NX} y={NY + 4} r={165} l={56} n={3} desde={s > 0 ? 4 : 134} hasta={s > 0 ? 46 : 176} t={pica} g={10} color="#8E4A34" />)}
      {t > 0 ? <><ellipse cx={NX + 16} cy={NY - 12} rx={50} ry={13} fill="#A0583C" opacity={0.5 * t * t} /><Mota x={mx} y={my} e={3.1} giro={(1 - t) * 160 + tiembla * 4} /></> : null}</Capa>
    <Vineta op={0.3} color="#5A2A3E" /></Escena>; };

// 10 · silencio: solo el párpado cerrado. aire 0…1 = coge aire (el párpado se tensa y sube unos píxeles)
export const N10 = ({ aire = 0 }) => <Escena fondo="#34232F"><Capa zoom={1 + 0.03 * aire} dy={-14 * aire}><Parpados cierre={1} /></Capa><Vineta op={0.75} color="#120C18" /></Escena>;

// 11 · ¡achís! golpe 0…1 = la cabeza sale hacia delante · soplo 0…1 = nubes y gotas · anillo 0…1 · destello 0,6→0
export const N11 = ({ golpe = 1, soplo = 0.55, anillo = 0.35, destello = 0, aguanta = 0, zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy }, f = { x: 540 - 20 * golpe, y: 720 + 90 * golpe, escala: 1.5 + 0.22 * golpe, giro: -7 * golpe };
  return <Escena>
    <Fondo g="g7" {...c} desenfoque={3} brillo={1.45} haz={0.2} destello={destello} reencuadre="translate(0px,-20px) scale(1.12)" />
    <Capa><Anillo cx={520} cy={940} t={anillo} /></Capa>
    <Capa {...c} prof={PROF.personaje}><defs><BordeLuz id="b11" ang={-150} px={7} escala={f.escala} /></defs><Nico id="n11" {...f} giroCabeza={-12 * golpe + 8 * (1 - golpe)} {...(golpe > 0.3 ? CARAS.estornudo : CARAS.aguanta(aguanta))} luz="b11" sombra={NOCHE} pose={[brazoN(mix([-86, 150, -160, 240, -120, 130, -112, 116], [-86, 150, -190, 150, -218, 40, -224, 18], golpe)), brazoN(mix([86, 150, 160, 240, 120, 130, 112, 116], [86, 150, 190, 150, 212, 14, 216, -10], golpe))]} />
      <Soplo x={f.x - 10 + 100 * Math.sin(0.33) * f.escala * golpe * 0.6} y={f.y + 118 * f.escala * 0.95} t={soplo} e={1.05} /></Capa>
    <Vineta op={0.2} /></Escena>; };

// 13a · frente a frente. mano 0…1 sube despacio · encoge 0…1 Nico se encoge · ofrece 0…1 la mano baja con el pañuelo · calma 0…1 Nico pasa de asustado a perplejo · coge 0…1 estira la mano
export const N13a = ({ mano = 1, encoge = 1, ofrece = 0, calma = ofrece, coge = 0, ondea = 0, parpadeo = 0, ladea = 0, giroNico = 0, zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy }, cam = CAM.g7, n = enPantalla(cam, 'nico', 352, 1.78), m = enPantalla(cam, 'manolo', 756, 1.78), fm = { x: m.x, y: m.y, escala: m.escala, giro: -4 }, En = encoge * (1 - calma);
  const h = ofrece > 0 ? mix([-206, -92], [-214, 208], ofrece) : mix([-100, 400], [-206, -92], mano), codo = ofrece > 0 ? mix([-214, 72], [-172, 286], ofrece) : mix([-104, 280], [-214, 72], mano), [hx, hy] = aPant(fm, h), pan = ofrece > 0.12, q = En * 0.13, gN = -4 * En, fn = { x: n.x, y: n.y, escala: n.escala, giro: 0 }, ML = aLocal(fn, [hx - 34, hy + 96 * m.escala]);
  const dn = brazoN(mix([86, 150, 178, 226, 138, 66, 130, 44], [86, 150, 142, 270, 126, 392, 124, 412], calma)), bn = coge > 0 ? brazoN(mix([86, 150, 142, 270, 126, 392, 124, 412], [86, 150, 130, 280, ML[0] - 22, ML[1] + 10, ML[0], ML[1]], coge)) : dn;
  return <Escena>
    <Fondo g="g7" {...c} desenfoque={2} brillo={1.35} haz={0.2} suelo={<><SombraSuelo id="s13n" x={n.x} y={n.pie} k={0.4} alto={-0.2}><Nico id="s13nn" x={n.x} y={n.y} escala={n.escala} /></SombraSuelo></>} />
    <Capa {...c} prof={PROF.medio}><defs><BordeLuz id="b13m" ang={-150} px={7} escala={m.escala} /></defs><Manolo id="n13m" {...fm} giroCabeza={-6 - 12 * ladea} vuelta={-1} pose={[[[-86, 150], codo, h], BAJA_D]} luz="b13m" sombra={NOCHE} /></Capa>
    <Capa {...c} prof={PROF.medio}><defs><BordeLuz id="b13n" ang={-150} px={7} escala={n.escala} /></defs><Planta x={n.x} y={n.pie} q={q} giro={gN}><Nico id="n13n" x={n.x} y={n.y} escala={n.escala} giroCabeza={giroNico - 8 * En + 4 * calma} vuelta={1} {...(calma > 0.5 ? { ...CARAS.perplejo, mirada: [11, 9] } : { exp: 'asustado', mirada: [9, -10] })} parpadeo={parpadeo} luz="b13n" sombra={NOCHE} pose={[brazoN(mix([-86, 150, -178, 226, -138, 66, -130, 44], [-86, 150, -142, 270, -126, 392, -124, 412], calma)), bn]} /></Planta>
      {pan ? <Panuelo id="p13" x={hx} y={hy + 14} e={m.escala * 1.12} ondea={ondea} sombra={VIOLETA.noche} /> : null}<ManoManolo x={hx} y={hy} e={m.escala * (1 + 0.15 * ofrece)} giro={20 * (1 - ofrece)} lado={1} />{coge > 0.6 ? <ManoNico x={hx - 34} y={hy + 96 * m.escala} e={n.escala} /> : null}</Capa>
    <Vineta op={0.25} /></Escena>; };

// 13b · "y te da un pañuelo." Por encima del hombro de Nico: el pañuelo en el centro. ofrece 0…1 llega a su sitio · coge 0…1 entra la mano de Nico
export const N13b = ({ ofrece = 1, coge = 0, ladea = 1, ondea = 0.15, giroNico = 0, zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy }, fm = { x: 620, y: 620, escala: 1.62, giro: 4 }, hx = 560 - 10 * coge, hy = 1010 + 360 * (1 - ofrece), h = aLocal(fm, [hx, hy]), codo = [-178, 300], [nx, ny] = mix([400, 1960], [470, 1250], coge), cq = Math.max(0, ny - 1480) * 0.6;
  return <Escena>
    <Fondo g="g7" {...c} desenfoque={5} brillo={1.35} haz={0.18} reencuadre="translate(-150px,-10px) scale(1.3)" />
    <Capa {...c} prof={PROF.medio}><defs><BordeLuz id="b13b" ang={-150} px={8} escala={fm.escala} /></defs><Manolo id="n13b" {...fm} giroCabeza={-16 * ladea} vuelta={-0.5} pose={[[[-86, 150], codo, h], [[86, 150], [112, 280], [100, 400]]]} luz="b13b" sombra={NOCHE} /></Capa>
    <Capa {...c} prof={PROF.personaje}><Panuelo id="p13b" x={hx} y={hy + 22} e={2.35} ondea={ondea} giro={-3} sombra={VIOLETA.noche} /><ManoManolo x={hx} y={hy} e={2.15} giro={14} lado={1} />
      <defs><BordeLuz id="b13c" ang={-150} px={7} escala={1.5} /></defs><Nico id="n13c" deEspaldas x={225} y={1375} escala={1.42} giro={4} giroCabeza={giroNico + 6} luz="b13c" sombra={NOCHE} pose={[brazoN([-86, 150, -122, 270, -104, 394, -102, 414]), brazoN([86, 150, 122, 270, 104, 394, 102, 414])]} />
      {coge > 0 ? <g><path d={`M370 1660 Q${nx - 10} ${1560 + cq} ${nx} ${ny + 40}`} stroke={OUT} strokeWidth="80" fill="none" strokeLinecap="round" /><path d={`M370 1660 Q${nx - 10} ${1560 + cq} ${nx} ${ny + 40}`} stroke="#F5B90F" strokeWidth="63" fill="none" strokeLinecap="round" /><path d={`M386 1664 Q${nx + 8} ${1566 + cq} ${nx + 17} ${ny + 48}`} stroke={VIOLETA.noche} strokeWidth="30" fill="none" strokeLinecap="round" style={{ mixBlendMode: 'multiply' }} /><ManoNico x={nx} y={ny} e={1.5} giro={10} /></g> : null}</Capa>
    <Vineta op={0.25} /></Escena>; };

// 14 · P8 de la prueba con el pañuelo en la mano de Nico (enManoNico) y Manolo en pose normal
export const N14 = (p) => <P8 asoma={1} tocar={0} giroM={0} cabM={0} brazoNico={0.9} brazoNico2={0.35} brazo={1} ramiroTarde={false} nicoTarde={false} expNico="normal" bocaNico="ondulada" miradaNico={[11, 0]} {...p}
  enManoNico={({ x, y, escala, giro, mano }) => { const [a, b] = aPant({ x, y, escala, giro }, mano); return <g><Panuelo id="p14" x={a} y={b + 8} e={escala * 1.05} ondea={p.ondea || 0} /><ManoNico x={a} y={b} e={escala} /></g>; }} />;

// 15 · "¡Ese muñeco no se mueve!" golpe 0 separado … 1 nudillos en la cabeza · toc 0…1 rayitas · sacude en grados · boca de Ramiro
export const N15 = ({ golpe = 1, toc = golpe, sacude = 0, boca = 'risa', miradaRamiro = [-3, 1], parpadeoRamiro = 0, giroRamiro = 0, zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy }, fm = { x: 385, y: 790, escala: 1.4, giro: -1 }, fr = { x: 770, y: 830, escala: 1.32, giro: 3 }, P = [478 + 62 * (1 - golpe), 664 - 74 * (1 - golpe)], h = aLocal(fr, P), cod = [-196, 36 - 20 * (1 - golpe)];
  const L = [`M-94 156 L${cod} L${h}`, h], S = [`M94 156 Q196 262 100 372`, [90, 384]];
  return <Escena fondo="#B7A08A">
    <Fondo g="g9" luz="dia" {...c} haz={0.2} desenfoque={2} reencuadre="translate(-40px,20px) scale(1.1)" />
    <Capa {...c} prof={PROF.medio}><Manolo id="n15m" {...fm} giroCabeza={-3 * golpe + sacude} sombra={DIA} pose={[BAJA, BAJA_D]} /></Capa>
    <Capa {...c} prof={PROF.medio}><DonRamiro id="n15r" {...fr} exp="normal" cejas={['alto', 'alto']} boca={boca} vuelta={-0.35} mirada={miradaRamiro} parpadeo={parpadeoRamiro} giroCabeza={giroRamiro - 6} sombra={DIA} pose={[L, S]} />
      {/* el brazo pasa por delante de Manolo y de la gorra */}
      <Rayitas x={P[0] - 6} y={P[1] - 4} r={74} l={60} n={5} desde={-146} hasta={-38} t={toc} g={12} /></Capa>
    <Vineta op={0.18} color="#5A3A2E" /></Escena>; };

// 16 · "Entonces… ¿quién te dio el pañuelo?" mira 0 = al pañuelo … 1 = a cámara · escrito 0…1 = el "?" de tiza
export const N16 = ({ mira = 1, escrito = 1, apagado = 1, ondea = 0, parpadeo = 0, zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy }, f = { x: 402, y: 880, escala: 1.72, giro: 1 }, mano = [208, 138], [hx, hy] = aPant(f, mano);
  return <Escena fondo="#B7A08A"><Congelado a={apagado}>
    <Fondo g="g9" luz="dia" {...c} haz={0.2} desenfoque={6} reencuadre="translate(120px,60px) scale(1.25)" />
    <Capa {...c} prof={PROF.personaje}><Nico id="n16" {...f} giroCabeza={9 - 11 * mira} vuelta={0.95 * (1 - mira)} {...CARAS.perplejo} boca={mira > 0.5 ? CARAS.perplejo.boca : 'ondulada'} mirada={mix([13, 8], [0, 0], mira)} parpadeo={parpadeo} sombra={DIA} pose={[brazoN([-86, 150, -140, 262, -120, 394, -118, 414]), brazoN([86, 150, 150, 226, 194, 150, ...mano])]} /></Capa>
    <Vineta op={0.2} color="#5A3A2E" /></Congelado>
    {/* el pañuelo va fuera del congelado: es lo único que no se oscurece */}
    <Capa {...c} prof={PROF.personaje}><Panuelo id="p16" x={hx} y={hy + 16} e={1.7} ondea={ondea} giro={2} /><ManoNico x={hx} y={hy} e={1.75} giro={8} /></Capa>
    <Capa>{escrito > 0 ? <g transform="translate(540 0)"><Tiza texto="?" y={302} alto={236} grosor={17} escrito={escrito} id="t16" /></g> : null}</Capa>
  </Escena>; };

// 17 · "Ramiro… no parpadees." cierre 0…1 = el parpadeo · aparece 0…1 = Manolo sale por detrás (misma pose y sitio que P1 con avance 0, manos 0) · noche y foco como en P1: empalma con el plano 1
export const N17 = ({ cierre = 0, aparece = 1, noche = false, foco = 1, boca = 'sonrisa', mirada = [0, 0], giroRamiro = 0, zoom = 1, dx = 0, dy = 0 }) => { const c = { zoom, dx, dy }, fm = { x: 545, y: 590 + 620 * (1 - aparece), escala: 1.36, giro: 5 }, S = noche ? { lado: -1, color: VIOLETA.noche } : DIA, luz = foco < 1 ? `brightness(${(0.36 + 0.64 * foco).toFixed(3)})` : undefined;
  return <Escena fondo={noche ? undefined : '#B7A08A'}>
    <Fondo g="g1" luz={noche ? 'noche' : 'dia'} foco={foco} {...c} desenfoque={2} brillo={noche ? 1.12 : 1} haz={noche ? 0.16 : 0.18} />
    <Capa {...c} prof={PROF.medio}><defs><BordeLuz id="b17" ang={-40} px={7} escala={1.36} op={foco} /></defs>{aparece > 0 ? <g style={{ filter: luz }}><Manolo id="n17m" {...fm} giroCabeza={-10} luz={noche ? 'b17' : undefined} sombra={S} pose={[[[-86, 150], [-216, 84], [-152, -22]], [[86, 150], [214, -8], [156, -158]]]} /></g> : null}{foco < 0.7 && aparece > 0 ? <Brillo cx={fm.x} cy={fm.y} e={1.36} giro={-5} op={Math.min(1, (0.7 - foco) * 3)} /> : null}</Capa>
    <Capa {...c} prof={PROF.personaje}><defs><BordeLuz id="b17r" ang={-40} px={7} escala={1.42} op={foco} /></defs><g style={{ filter: luz }}><DonRamiro id="n17r" x={530} y={1120} escala={1.42} giro={-1} giroCabeza={giroRamiro + 3} exp="sonrisa" boca={boca} mirada={mirada} parpadeo={cierre} luz={noche ? 'b17r' : undefined} sombra={S} pose={[brazoN([-94, 156, -214, 258, -104, 372, -92, 382]), brazoN([94, 156, 214, 258, 104, 372, 92, 382])]} /></g></Capa>
    <Vineta op={noche ? 0.3 : 0.15} color={noche ? undefined : '#5A3A2E'} /></Escena>; };

// Cuadros de muestra: [nombre, componente, props]
export const MUESTRAS = [
  ['2b_antes', N2b, { pose: 0 }], ['2b', N2b], ['3', N3], ['5b', N5b], ['6a', N6a], ['6b', N6n], ['6b_contra', N6m], ['6c', N6n, { izq: 0, der: 1 }], ['6c_contra', N6m, { ojo: 1 }], ['7', N7], ['8', N8], ['8_aguanta', N8, { aguanta: 1 }], ['10', N10], ['11', N11],
  ['13a', N13a], ['13a_ofrece', N13a, { ofrece: 1, coge: 1, ladea: 1 }], ['13b', N13b], ['13b_coge', N13b, { coge: 1 }], ['14', N14], ['15', N15], ['16_mira', N16, { mira: 0, escrito: 0, apagado: 0 }], ['16', N16], ['17_antes', N17, { aparece: 0 }], ['17_parpadea', N17, { cierre: 1 }], ['17', N17, { boca: 'risa' }], ['17_noche', N17, { noche: true, foco: 0.25 }],
];
