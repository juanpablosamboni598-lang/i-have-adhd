// Hojas de personaje y del elenco. Se dibujan con: node foto.mjs <nombre> <salida.png>
import React from 'react';
import { Luz, crearLuz, useLuz, Giro, Recorte, Contorno, Vol, Linea, Plano } from './luz.jsx';
import { suave, recta, circ } from './geo.js';
import { Mano, NOMBRES_MANOS } from './manos.jsx';
import { expresion, BOCAS, VISEMAS } from './cara.jsx';
import { Nico, CabezaNico, POSES_NICO, COLOR_NICO } from './nico.jsx';
import { Ramiro, CabezaRamiro, POSES_RAMIRO, COLOR_RAMIRO } from './ramiro.jsx';
import { Manolo, CabezaManolo, POSES_MANOLO, COLOR_MANOLO, EXPRESIONES_MANOLO, MANDIBULA } from './manolo.jsx';
import { Libreta, Linterna } from './objetos.jsx';
import { Escenario } from './escenario.jsx';
import { HOJAS_EXTRA } from './extras.jsx';
import { HOJA_SECUNDARIOS } from './hoja_secundarios.jsx';

export const ESCALA = { nico: 0.93, ramiro: 1.06, manolo: 1.1 };
const W = 2700, PAPEL = '#EDE7F0', TINTA = '#2A1F42', GRIS = '#6D6288';
const Txt = ({ x, y, t, s = 30, b = 600, c = TINTA, a = 'middle', ls = 0 }) => <text x={x} y={y} fontFamily="Inter Display, Inter, sans-serif" fontSize={s} fontWeight={b} fill={c} textAnchor={a} letterSpacing={ls}>{t}</text>;
const Caja = ({ x, y, w, h, c = '#DDD4E4' }) => <rect x={x} y={y} width={w} height={h} rx="26" fill={c} />;
const redondo = (x, y, w, h, r) => `M${x + r} ${y}H${x + w - r}Q${x + w} ${y} ${x + w} ${y + r}V${y + h - r}Q${x + w} ${y + h} ${x + w - r} ${y + h}H${x + r}Q${x} ${y + h} ${x} ${y + h - r}V${y + r}Q${x} ${y} ${x + r} ${y}Z`;
const Sec = ({ y, t }) => <g><Txt x={70} y={y} t={t} s={34} b={800} a="start" /><path d={`M70 ${y + 16}H${W - 70}`} stroke="#B9AECB" strokeWidth="3" /></g>;
const MANO_ES = { relajada: 'Relajada', abierta: 'Abierta', punno: 'Puño', senalar: 'Señalar', agarrar: 'Agarrar', sostener: 'Sostener', pulgar: 'Pulgar', cadera: 'En la cadera' };
const BOCA_ES = { M: 'Cerrada · M B P', A: 'A', E: 'E', I: 'I', O: 'O', U: 'U', F: 'F V', L: 'L', S: 'S', sonrisaHabla: 'Sonrisa' };

const Hoja = ({ cfg }) => { const { P, nombre, lema, esc, base, giros, exps, Cab, poses, mano, colores, altoG, yo, altoP, escP, sep } = cfg, Y1 = 200, Y2 = Y1 + altoG + 130, Y3 = Y2 + 480, Y4 = Y3 + altoP + 120, Y5 = Y4 + 330, Y6 = Y5 + 350;
  return <Luz.Provider value={crearLuz('dia')}><rect width={W} height={cfg.alto} fill={PAPEL} />
    <Txt x={70} y={118} t={nombre} s={92} b={900} a="start" ls={-1} /><Txt x={W - 70} y={112} t={lema} s={32} b={500} a="end" c={GRIS} />
    <Sec y={Y1} t="Giro" />
    {['Frente', 'Tres cuartos', 'Perfil', 'Espalda'].map((t, i) => { const x = 370 + i * 653; return <g key={t}><ellipse cx={x} cy={Y1 + altoG + 8} rx={230} ry={20} fill="#C6BAD3" /><P x={x} y={Y1 + altoG + 6} esc={esc} {...giros[i]} /><Txt x={x} y={Y1 + altoG + 68} t={t} /></g>; })}
    <Sec y={Y2} t="Expresiones" />
    {exps.map(([k, t, g = 0], i) => { const n = exps.length, paso = (W - 140) / n, x = 70 + paso * (i + 0.5); return <g key={k}><Caja x={x - paso / 2 + 9} y={Y2 + 44} w={paso - 18} h={336} /><Giro x={x} y={Y2 + 44 + yo} esc={cfg.escC}>{Cab(k, g)}</Giro><Txt x={x} y={Y2 + 424} t={t} s={29} /></g>; })}
    <Sec y={Y3} t="Poses" />
    {Object.entries(poses).map(([k, p], i) => { const x = sep[i]; return <g key={k}><ellipse cx={x + (p.sx || 0)} cy={Y3 + altoP + 4} rx={150} ry={14} fill="#C6BAD3" /><P x={x} y={Y3 + altoP} esc={escP} {...p} /><Txt x={x} y={Y3 + altoP + 56} t={cfg.nomP[k]} s={29} /></g>; })}
    <Sec y={Y4} t={cfg.tBocas} />
    {VISEMAS.map((v, i) => { const w = (W - 140) / 10, x = 70 + w * (i + 0.5); return <g key={v}><Caja x={x - w / 2 + 8} y={Y4 + 42} w={w - 16} h={180} c="#DDD4E4" /><Recorte d={redondo(x - w / 2 + 8, Y4 + 42, w - 16, 180, 26)}><Giro x={x} y={Y4 + 42 - (cfg.bajaB || 0)} esc={1.7}>{cfg.CabB(v)}</Giro></Recorte><Txt x={x} y={Y4 + 266} t={BOCA_ES[v]} s={28} b={700} /></g>; })}
    <Sec y={Y5} t="Manos" />
    {NOMBRES_MANOS.map((t, i) => { const w = (W - 140) / 8, x = 70 + w * (i + 0.5); return <g key={t}><Mano {...mano} tipo={t} x={x - (t === 'pulgar' || t === 'sostener' ? 30 : 0)} y={Y5 + 52} esc={1.6} trazo={6.5} fino={2.8} objeto={t === 'sostener' ? cfg.objeto : t === 'agarrar' ? cfg.objeto2 : null} /><Txt x={x} y={Y5 + 290} t={MANO_ES[t]} s={29} /></g>; })}
    <Sec y={Y6} t="Colores" />
    {colores.map(([t, h], i) => { const w = (W - 140) / colores.length, x = 70 + w * i; return <g key={t}><rect x={x + 7} y={Y6 + 44} width={w - 14} height="100" rx="16" fill={h} stroke={TINTA} strokeWidth="4" /><Txt x={x + w / 2} y={Y6 + 182} t={t} s={25} /><Txt x={x + w / 2} y={Y6 + 214} t={h} s={24} b={500} c={GRIS} /></g>; })}
  </Luz.Provider>; };

const perfilBrazos = { izq: { hombro: -4, codo: 18 }, der: { hombro: 12, codo: 14 }, piernaDer: { cadera: 9, rodilla: -4 }, piernaIzq: { cadera: -3, rodilla: -3 } };
const alto = (g, p) => 200 + g + 130 + 480 + p + 120 + 330 + 350 + 250;
const leve = { piernaIzq: { cadera: 6, rodilla: -3 }, piernaDer: { cadera: 3, rodilla: -1 }, izq: { hombro: 11, codo: -12 }, der: { hombro: 8, codo: -8 } };
const nico = { P: Nico, nombre: 'Nico', lema: '14 años. Pregunta todo, mira donde no debe y anota las pistas.', esc: 1, altoG: 950, altoP: 860, escP: 0.84, yo: 196, escC: 1.16, sep: [225, 630, 1120, 1540, 1900, 2440],
  giros: [{ pose: leve }, { giro: 45, pose: leve }, { giro: 90, pose: perfilBrazos }, { giro: 180 }],
  exps: [['neutra', 'Neutra'], ['feliz', 'Feliz', 14], ['riendo', 'Riendo', -16], ['curioso', 'Curioso', 26], ['sorprendido', 'Sorprendido'], ['asustado', 'Asustado', -20], ['enojado', 'Enojado', 16], ['triste', 'Triste', -12]],
  Cab: (k, g) => { const e = expresion(k); return <Giro voltea={g < 0}><CabezaNico giro={Math.abs(g)} ex={e} bocaForma={e.boca} /></Giro>; }, CabB: (v) => <CabezaNico giro={0} ex={expresion('neutra')} bocaForma={BOCAS[v]} />, bajaB: 60,
  poses: POSES_NICO, nomP: { saludo: 'Saluda', senala: 'Señala', piensa: 'Piensa', corre: 'Corre', linterna: 'Alumbra', jarras: 'Se planta' }, tBocas: 'Bocas para hablar', mano: { piel: COLOR_NICO.piel, unna: COLOR_NICO.unna }, objeto: <Libreta />, objeto2: <Linterna haz={false} />,
  colores: [['Piel', 'piel'], ['Pelo', 'pelo'], ['Rizo «?»', 'rizo'], ['Ojos', 'ojo'], ['Cortavientos', 'chaqueta'], ['Cuello', 'chaqueta2'], ['Puños', 'forro'], ['Chapa', 'chapa'], ['Bolso', 'bolso'], ['Pantalón', 'pantalon'], ['Vuelta', 'vuelta'], ['Zapatillas', 'zapato']].map(([t, k]) => [t, COLOR_NICO[k]]) };
const ramiro = { P: Ramiro, nombre: 'Don Ramiro', lema: '60 años. Vigilante de noche: da órdenes a gritos y cuida a todos.', esc: 0.98, altoG: 1010, altoP: 890, escP: 0.82, yo: 212, escC: 1.02, sep: [250, 815, 1300, 1625, 2055, 2410],
  giros: [{ pose: leve }, { giro: 45, pose: leve }, { giro: 90, pose: perfilBrazos }, { giro: 180 }],
  exps: [['neutra', 'Neutra'], ['tierno', 'Tierno', 14], ['riendo', 'Riendo', -16], ['pensativo', 'Desconfiado', 24], ['sorprendido', 'Sorprendido'], ['asustado', 'Asustado', -20], ['enojado', 'Mandón', 16], ['triste', 'Triste', -12]],
  Cab: (k, g) => { const e = expresion(k); return <Giro voltea={g < 0}><CabezaRamiro giro={Math.abs(g)} ex={e} bocaForma={e.boca} /></Giro>; }, CabB: (v) => <CabezaRamiro giro={0} ex={expresion('neutra')} bocaForma={BOCAS[v]} />, bajaB: 84,
  poses: POSES_RAMIRO, nomP: { ordena: 'Ordena', jarras: 'Vigila', alto: '¡Alto ahí!', saluda: 'Saluda', duda: 'Sospecha', camina: 'Hace la ronda' }, tBocas: 'Bocas para hablar (el bigote sube con la boca)', mano: { piel: COLOR_RAMIRO.piel, unna: COLOR_RAMIRO.unna }, objeto: <Libreta color="#8E3442" />, objeto2: <Linterna haz={false} />,
  colores: [['Piel', 'piel'], ['Canas', 'cana'], ['Ojos', 'ojo'], ['Abrigo', 'abrigo'], ['Solapas', 'abrigo2'], ['Banda', 'banda'], ['Visera', 'visera'], ['Corbata', 'corbata'], ['Camisa', 'camisa'], ['Latón', 'laton'], ['Pantalón', 'pantalon'], ['Botas', 'bota']].map(([t, k]) => [t, COLOR_RAMIRO[k]]) };
const manolo = { P: Manolo, nombre: 'Manolo', lema: 'Maniquí de sastrería. No debería moverse. Se mueve.', esc: 0.98, altoG: 1130, altoP: 970, escP: 0.8, yo: 178, escC: 1.06, sep: [195, 495, 1085, 1585, 2045, 2395],
  giros: [{ pose: leve }, { giro: 45, pose: leve }, { giro: 90, pose: perfilBrazos }, { giro: 180 }],
  exps: [['neutra', 'Neutra'], ['curioso', 'Curioso', 26], ['tierno', 'Tierno', -14], ['inquietante', 'Inquietante'], ['asustado', 'Asustado', 20], ['apagado', 'Apagado']],
  Cab: (k, g) => { const e = EXPRESIONES_MANOLO[k]; return <Giro voltea={g < 0}><CabezaManolo giro={Math.abs(g)} ex={e} quijada={e.quijada} /></Giro>; }, CabB: (v) => <CabezaManolo giro={0} ex={EXPRESIONES_MANOLO.neutra} quijada={MANDIBULA[v]} />, bajaB: 60,
  poses: POSES_MANOLO, nomP: { quieto: 'Quieto en su base', reverencia: 'Reverencia', marioneta: 'Marioneta', mide: 'Mide a alguien', corazon: 'Mano al pecho', camina: 'Camina y te mira' }, tBocas: 'Mandíbula para hablar (4 escalones, cambia de golpe)', mano: { piel: COLOR_MANOLO.madera, madera: true }, objeto: <Libreta color="#74496E" />, objeto2: <Linterna haz={false} />,
  colores: [['Madera', 'madera'], ['Juntas', 'junta'], ['Pelo', 'plata'], ['Ojos', 'ojo'], ['Rubor', 'rubor'], ['Chaleco', 'chaleco'], ['Espalda', 'espalda'], ['Camisa', 'camisa'], ['Pajarita', 'pajarita'], ['Cinta métrica', 'cinta'], ['Pantalón', 'pantalon'], ['Zapatos', 'zapato']].map(([t, k]) => [t, COLOR_MANOLO[k]]) };
const hoja = (c) => { c.alto = alto(c.altoG, c.altoP); return { w: W, h: c.alto, C: () => <Hoja cfg={c} /> }; };

const Trio = ({ luz, x }) => <Escenario x={x} luz={luz} w={1350} h={1320}>
  <Ramiro x={300} y={1170} esc={ESCALA.ramiro * 0.86} giro={18} pose={{ izq: { hombro: 40, codo: -80, tipo: 'cadera' }, der: { hombro: 12, codo: -12 } }} cabeza={{ giro: 30, ladeo: 2 }} expresion={luz === 'dia' ? 'enojado' : 'asustado'} mirada={[0.5, 0]} />
  <Nico x={700} y={1195} esc={ESCALA.nico * 0.86} pose={{ torso: -2, der: { hombro: 40, codo: 106, tipo: 'abierta' }, izq: { hombro: 12, codo: -14 } }} cabeza={{ giro: 8, ladeo: 4 }} expresion={luz === 'dia' ? 'feliz' : 'curioso'} />
  <Manolo x={1080} y={1165} esc={ESCALA.manolo * 0.86} giro={-20} pose={{ izq: { hombro: 9, codo: -8 }, der: { hombro: 8, codo: -8 } }} cabeza={{ giro: -4, ladeo: luz === 'dia' ? -9 : 12 }} expresion={luz === 'dia' ? 'tierno' : 'inquietante'} mirada={luz === 'dia' ? [-0.5, 0] : [0, 0]} />
</Escenario>;
const Elenco = () => <g><rect width={W} height="1500" fill={PAPEL} /><Trio luz="dia" x={0} /><Trio luz="noche" x={1350} /><rect x="1346" width="8" height="1320" fill={PAPEL} />
  {[0, 1350].map((x) => [['Don Ramiro', 300], ['Nico', 700], ['Manolo', 1080]].map(([t, a]) => <Txt key={t + x} x={x + a} y={1378} t={t} s={38} b={800} />))}<Txt x={675} y={1448} t="De día" s={32} c={GRIS} /><Txt x={2025} y={1448} t="De noche" s={32} c={GRIS} /></g>;
const Siluetas = () => <g style={{ filter: 'brightness(0)' }}><Luz.Provider value={crearLuz('dia')}><Ramiro x={300} y={1290} esc={ESCALA.ramiro} /><Nico x={750} y={1290} esc={ESCALA.nico} /><Manolo x={1200} y={1290} esc={ESCALA.manolo} pose={{ izq: { hombro: 14 }, der: { hombro: 14 } }} /></Luz.Provider></g>;

export const HOJAS = { nico: hoja(nico), ramiro: hoja(ramiro), manolo: hoja(manolo), elenco: { w: W, h: 1500, C: Elenco }, siluetas: { w: 1500, h: 1330, C: Siluetas }, ...HOJAS_EXTRA, ...HOJA_SECUNDARIOS };

