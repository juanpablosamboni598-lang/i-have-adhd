# Elenco de «Sin resolver»
Diseño propio, vectorial y animable. **APROBADO por el dueño el 28 dic 2026: caras, pelo, colores, prendas y proporciones no cambian.** Hojas en `hojas/`, código en `src/`.

| | Quién es | Qué lo identifica (también en silueta) | Colores clave | Proporción y escala |
|---|---|---|---|---|
| **Nico** | 14 años, curioso | Rizos altos con el mechón «?», lados rapados, cuello grande abierto, bolso cruzado, chapa «?» | Mostaza `#E0A336`, puños ciruela `#7A3E54`, pantalón petróleo `#4E6A72`, zapatillas `#C5503C` | 4,2 cabezas; `esc` 0.93 |
| **Don Ramiro** | Unos 60, vigilante mandón y tierno | Gorra ancha, bigote de morsa, abrigo de doble botonadura en barril, aro de llaves | Verde `#4A7566` / `#345549`, corbata `#8E3442`, latón `#E3B34F` | 4,3 cabezas, muy ancho; `esc` 1.06 |
| **Manolo** | Maniquí de sastrería, lo imposible | Muy alto y estrecho, cuello de madera, mandíbula de muñeco, manos articuladas, cinta métrica, pajarita | Ciruela `#74496E`, madera `#E9D3AE`, plata `#C4C8D6`, coral `#E2694A` | 5,2 cabezas; `esc` 1.1 |

**Regla de contraste:** Nico es el simple (ojos de una pieza, trazo 6,2). Ramiro y Manolo llevan más detalle y trazo 5,6. Línea `#1F1733`, nunca negra. Una sola sombra violeta de borde duro por volumen. Sin degradados.

## Uso
```jsx
<Luz.Provider value={crearLuz('noche')}>   {/* dia | tarde | noche | {dir, sombra, tinte, borde, fuerzaBorde, linea} */}
  <Nico x={960} y={1000} esc={0.93} {...conVida(poseGuion('nico', 'sostiene_boleto'), t, 1)} boca={bocaDe(labios, t)} />
</Luz.Provider>
```
- `x, y` = suelo entre los pies (la suela de Don Ramiro queda 8 px por encima de `y` a esc 1; la de Nico, 5 por debajo). `izq` / `der` = lado de la **pantalla**.
- `giro` de −180 a 180 (0 frente, 45, 90 perfil, 180 espalda); se interpola. La cabeza gira aparte. Al pasar de 118° los brazos cambian de nombre: el que estaba cerca pasa a ser `der`.
- **Brazos:** `hombro` 0 cuelga, + se abre. `codo` + sube hacia fuera, − hacia dentro. En perfil, + es hacia delante en los dos lados. `delante: true` pasa la mano por encima de la cara. `voltea` invierte el pulgar. `esc: [1, 0.8]` acorta en perspectiva. `pliega: true` dobla la manga en dos piezas (codo a más de 120°).
- **Piernas:** `cadera`, `rodilla` (− dobla hacia atrás en perfil), `giroPie`.
- **Cuerpo:** `torso`, `sube`, `mueve` (cadera a los lados), `hombros`, `caderas`, `respira` (−1..1), `inclina` (gira entero sobre los pies), `sentado` (faldón de Don Ramiro), `piernasDelante`. **Cabeza:** `giro`, `ladeo`, `cabeceo`, `baja`, `x`; Manolo, además, `agacha`.
- **Manos:** relajada, abierta, punno, senalar, agarrar, sostener, pulgar, cadera, **palma, pinza, alcanza**. Objetos con `objetoIzq` / `objetoDer`, en agarrar, sostener, palma y pinza.
- **Expresión:** nombre, u `{ de, a, t }`. Nuevas: brillantes, conmovido, ternura, sonrisa_valiente, culpable, verguenza, susurro, ofendido, orgulloso, esfuerzo, carcajada.
- **Manolo:** expresiones propias (neutra, curioso, tierno, inquietante, asustado, apagado, brillante, ofendido, avergonzado, dormido). La cara no se deforma: `boca` baja la mandíbula en 4 escalones y cambia **de golpe**. `base` le pone su soporte.

## Movimiento (`src/poses.js`)
| Función | Para qué |
|---|---|
| `poseGuion(quien, nombre, { izquierda })` | Pose con el nombre de `PLANOS.md`. Las de detalle de mano están en `DETALLE_MANO`; las equivalencias, en `EQUIVALE` |
| `poseIK(quien, { giro, base, pieIzq, pieDer, manoIzq, manoDer })` | Lleva pies y manos a un punto: `[x, alto]` desde el suelo, a esc 1. Escribir siempre mirando a la derecha; con giro negativo se refleja |
| `camina(quien, fase)`, `corre(quien, fase)` | Ciclos de 8 claves, giro 90 (`{ haciaIzq: true }` para −90). Avanzar `x` en `AVANCE.camina[quien] * esc` por fase entera: el pie no resbala |
| `sentadoSilla(quien, { asiento })` | `asiento` = alto en pantalla / esc |
| `contraposto(quien, { peso, k, giro })` | De pie sin rigidez. Opcional: no se aplica solo |
| `vida(t, semilla)`, `conVida(props, t, semilla, k)` | Respirar, parpadear, micro-miradas. `t` en segundos |
| `entre(a, b, t)`, `espejoProps(p)`, `sacudeRisa(t)` | Mezclar poses, reflejar, risa |
| `bocaDe([{ t0, t1, boca }], t, { seca })` | Labios. `seca: true` para Manolo |

`escenas.jsx`: `Abrazo` (`t` 0..1), `Carga`, `EmpujaCarrito`. `objetos.jsx`: boletos, moneda, periódico, `Silla`, `Carrito`.

## Accesorios (props)
- **Don Ramiro:** `boleto`, `joven`, `gorra` = `'puesta'` | `'mano'` | `'manoIzq'` | `'manos'` | `'no'` | `{ ladeo: 9 }` | `{ reves: true }`. Suelta: `GorraSuelta`.
- **Nico:** `boletoBoca`, `pintura` 0..1 (rodillas 0.22, cintura 0.38, pecho 0.56, cuello 0.66) y `pinturaAncho` si estira los brazos.
- **Manolo:** `panuelo`, `bufanda`, `lentes`, `periodico`, `pintura` (agachado, `pinturaAlto: 800`).

## Secundarios (`src/secundarios.jsx`, `src/retratos_sec.jsx`)
**POR APROBAR.** Hoja: `hojas/secundarios.png`. Mismos props que Nico (`giro`, `pose`, `cabeza`, `expresion`, `mirada`, `boca`, `parpadeo`, objetos).

| Componente | Quién | Seña y silueta | Colores clave |
|---|---|---|---|
| `Mujer` | La mujer del sombrero verde, unos 45, de otra época | Sombrero de ala ancha con pluma, melena recta con un mechón cano, cuello de piel, abrigo largo con cinturón. Mira fijo, sonríe con media boca | Abrigo `#2F7D55`, fieltro `#3A8F5E`, cinta `#E0B34A`, pelo `#8C4029` |
| `Senor` | Señor que solo venía al baño | Calvo con dos mechones y dos pelos, nariz de bola, boca en zigzag, rodillas cruzadas, dedo que pide permiso | Saco `#8A6E4A`, corbata `#B4533F` |
| `SenoraFila` | La señora de la fila, actual, con prisa | Moño alto con lápiz, chaqueta acolchada, bolso, reloj | Chaqueta `#C4587A`, vaqueros `#6F8DB4` |
| `Visitante quien=` | `abuelo`, `alto`, `vestido`, `nina` | Encorvado con bastón y gorra; altísimo con afro, audífonos y mochila; ancha con vestido de lunares; pequeña con coletas y dinosaurio | Ojos de punto, trazo 4,8 |

- **Boleto de la mujer:** `boleto` = `true` (entero), `false` o un dibujo centrado en 0,0 (el del motor); se escribe siempre al derecho. `sombrero={false}` se lo quita. `silueta` = `true` o `{ color, filo }`: quedan encendidos los brillos de los ojos. `SenoraFila` acepta `boleto` igual.
- **Poses:** `POSES_SEC.mujer` (`reposo`, `tresCuartos`, `sale`), `.senor.aguanta`, `.fila` (`mete_boleto`, `reloj`). Andar: `caminaSec(quien, fase, { haciaIzq })` y `AVANCE.camina[quien]`; correr: `correSec`. Los nombres para medidas son `mujer`, `senor`, `fila`, `abuelo`, `alto`, `vestido`, `nina`.
- **Retratos, lienzo 400×520** (el de `motor/objetos/retratos.jsx`, con las mismas señas): `RetratoMujer` (`mirada`, `mano` 0..1, `boleto`, `sombrero`, `vacio`, `brillo`, `grietas`) y `RetratoSenor` (`plano` `'entero'` | `'busto'`, `aprieta` 0..1). Ojos bajos: `mirada={[0.1, 1]}`. `MarcoDorado` aparte.
- `MujerSale` (`t` 0..1): de pintada en un marco de cuerpo entero a de pie delante.
- `ManoFila`: plano detalle de la mano con el boleto.

## Sentados de tres cuartos y cáscara
- `POSES_EXTRA.nico.sentadoTresCuartos` y `.ramiro.sentadoTresCuartos`, o `sentadoTresCuartos(quien, { asiento, giro: ±45, manoIzq, manoDer })`. Van con `<SillaTresCuartos asiento voltea />` en el mismo `x, y`. El pie de cerca pisa 28 por debajo de `y`.
- `<Nico pintura={1} cuartea={0..1} cascara={0..1} vivo={{ expresion: 'sorprendido' }} />`: se abren las grietas y luego caen los trozos. `vivo` = props de lo que hay debajo; `cascaraDesde` = dónde empieza; `restos={false}` quita el montón. Para otro personaje: `Cascara` en `accesorios.jsx`, con sus `colores`.

## Dibujar
`node_modules` es un enlace a `../videos-geopolitica/remotion/node_modules` (ignorado por git).
- Hoja: `node foto.mjs nico hojas/nico.png` (también ramiro, manolo, elenco, siluetas, extras, secundarios; `guion` → `hojas/guion_poses.png`).
- Clip: `node clip.mjs salida.mp4 [prueba|vida]` (`vida`: 216 cuadros en 1 min).

## Límites
- Sentado: de perfil y a 45°. De frente no está hecho, y entre 45° y 90° no se interpola bien.
- Entre 54° y 66° el brazo izquierdo cambia de lado: ahí `poseIK` no es exacta con `manoIzq`.
- `pintura` dibuja al personaje tres veces: es más lenta. `cascara` lo dibuja hasta cuatro.
- Los trozos que caen llevan color plano según la altura, no el dibujo exacto que tapaban.
- Los secundarios no se sientan. Sus ciclos de andar se revisaron en claves sueltas, no en video.
