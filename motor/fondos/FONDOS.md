# Decorados de «El museo cuenta tres»

Cinco lugares en 3D sencillo, pintados por código: `pintor.py` (motor), `lugares.py` (geometría y luces), `camaras.py` (encuadres), `texturas.jsx` (retratos, rótulos, carteles).
Se hornean en `pintura/` por capas de profundidad, a 2860 px de ancho (el cuadro ocupa 2698), y se arman en React con `Fondo.jsx`.

## Uso
```jsx
import { Fondo, En, Pegado, Rendija } from 'motor/fondos/Fondo.jsx';
<Fondo camara="V1" luz="vestibulo_noche" mov={{ x: 0, y: 0, z: 0.4, zoom: 1.05 }} desenfoque={0}
  estado={{ letrero: 3, contador: 2, reloj: 10 }}>
  <En plano={{ x: 600, y: 880, esc: 0.428 }} quien="nico">{(p) => <Nico {...poseGuion('nico', 'reposo')} {...p} />}</En>  {/* posición de planos.json */}
  <En x={0.6} z={4.7} quien="ramiro">{(p) => <Ramiro {...p} />}</En>                                                     {/* o en metros */}
  <En x={1} y={0.5} z={4} sombra={0}><Taza /></En>                       {/* objeto: 100 unidades = 1 m, escálalo dentro */}
</Fondo>
```
- **Orden:** capas y personajes se ordenan solos por profundidad. `encima` corrige un caso suelto.
- **mov:** `x, y, z` = metros que se mueve la cámara (derecha, arriba, adelante): hay paralaje y el suelo gira como plano, así que los pies no patinan. Hasta ±0,12 m de lado; si además avanza 0,6 m, hasta ±0,25. Más allá se ve el borde de las capas cercanas. `zoom, cx, cy, rot` = recorte sin paralaje, hasta 1,4.
- **desenfoque** en px, con **foco** en metros. Úsalo en PP y PM: 5–9.
- **Cambio de luz:** `luz2` y `mezcla` 0…1. **haz** 0…1 = luz en el aire.
- **La luz llega sola al personaje:** `En` pone el `Luz.Provider` con dirección, tinte de ese punto del suelo y sombra proyectada. `luzPropia` lo cambia; `proyectada={false}` deja solo la de contacto.
- **Pegado:** dibuja sobre un plano del decorado (`ancla` o `puntos` en metros), con su perspectiva y su luz.
- **encuadra(camara, ancla, ancho)** devuelve `{ zoom, cx, cy }` para acercarse a un objeto.
- Probado en Remotion: 61 cuadros con puerta, reja, contador y paralaje en 37 s, contando el empaquetado.
- Remotion espera las imágenes porque usa `<Img>`. Para fotos sueltas: `node foto.mjs muestras.jsx salida.png 1 NOMBRE`.

### `estado`
| Clave | Valor |
|---|---|
| `letrero`, `encendido` | número; 0…1 |
| `contador` | número, o `{ de, a, t }` para que caiga la paleta. `tiembla` px, `mosca` [x, y], `f` cuadro |
| `reloj` | minutos desde las 11:00 (−10 = 10:50; 60 = medianoche). Admite decimales para el salto |
| `puerta`, `reja` | 0 cerrada … 1 abierta. Con la puerta abierta usa la luz `puerta_luz`; `<Rendija ancho>` pinta la franja en el suelo |
| `barra` | giro del molinete en grados (90 = una persona) |
| `polvo`, `limpia` | placa de la regla: polvo 0…1; `limpia: 6` deja leer solo la última línea |
| `etiqueta`, `letras` | texto de la placa del marco y cuántas letras lleva talladas |
| `mirada`, `mujer` | ojos de los doce [x, y]; props de la mujer: `{ mano, mirada, vacio, boleto }` |
| `nitido` | anclas que no se desenfocan: `['contador']`. Para insertos: `desenfoque={6} foco={99}` y el objeto en `nitido` |

## Escala y horizonte
- **1 metro = 540,6 unidades del elenco** con su `ESCALA`. Nico mide 1,60 m, Don Ramiro 1,96 m y Manolo 2,28 m.
- `esc = ESCALA[quien] × (px por metro) / 540,6`. `pie(camara, x, z, quien)` da `{ x, y, esc, pxm }`; `suelo(camara, px, py)` hace lo contrario; `horizonte(camara)` da la línea de los ojos.
- Las cámaras están puestas para que `x, y, esc` de `planos.json` caigan en el suelo: PG 249 px/m con el pie en 880; PC 367 en 925; grupo 605 en 1370; PA 545 en 1110; PM 725–730; PP 1135.
- El hueco del marco dorado mide 0,95 × 1,60 m. Manolo solo cabe con `en_marco`.

## Cámaras
| Id | Qué es | Horizonte (px) | Foco (m) | px/m en el foco | Luces |
|---|---|---|---|---|---|
| V1 | General frontal | 506 | 5.55 | 249 | vestibulo_calida, vestibulo_noche, puerta_luz, recuerdo |
| V2 | Torniquete y reja | 393 | 4.71 | 367 | vestibulo_calida, vestibulo_noche, vestibulo_unica, puerta_luz, recuerdo |
| V3 | Contrapicado al letrero | 872 | 2.29 | 545 | vestibulo_noche |
| V4 | Medio frontal | 450 | 3.44 | 725 | vestibulo_calida, vestibulo_noche, vestibulo_unica, puerta_luz, recuerdo |
| V5i | Primer plano, hacia la derecha | 494 | 2.88 | 1135 | vestibulo_calida, vestibulo_noche, vestibulo_unica, puerta_luz |
| V5d | Primer plano, hacia la izquierda | 494 | 2.88 | 1135 | vestibulo_calida, vestibulo_noche, vestibulo_unica, puerta_luz |
| V6 | Picado hacia la galería (el reloj de primer término se pone encima, como en la muestra) | -324 (fuera) | 5.55 | 249 | vestibulo_calida, vestibulo_noche, vestibulo_unica |
| V7 | Letrero y contador | 540 | 4.90 | 329 | vestibulo_calida, vestibulo_noche, vestibulo_unica |
| V8 | Ranura, urna y poste | -663 (fuera) | 2.23 | 1036 | vestibulo_calida, vestibulo_noche, vestibulo_unica, puerta_luz, recuerdo |
| R1 | General frontal | 506 | 5.55 | 249 | retratos_fria, retratos_linterna, retratos_dorada |
| R2 | Fila en fuga y pasillo | 393 | 4.71 | 367 | retratos_fria, retratos_linterna, retratos_silueta, retratos_fuga |
| R3 | Medio de grupo | 523 | 3.65 | 605 | retratos_fria, retratos_silueta, retratos_dorada, retratos_confesion, retratos_fuga |
| R4 | Contrapicado al marco | 876 | 2.61 | 545 | retratos_fria, retratos_dorada, retratos_fuga |
| R4m | Contrapicado a la mujer | 1249 (fuera) | 2.18 | 837 | retratos_fria, retratos_linterna |
| R4b | Contrapicado al señor del baño | 1247 (fuera) | 2.19 | 835 | retratos_fria |
| R5i | Primer plano | 494 | 2.88 | 1135 | retratos_fria, retratos_linterna, retratos_silueta, retratos_dorada, retratos_confesion, retratos_fuga |
| R5d | Primer plano | 494 | 2.88 | 1135 | retratos_fria, retratos_linterna, retratos_silueta, retratos_dorada, retratos_confesion, retratos_fuga |
| R6 | Placa del marco | -20 (fuera) | 1.18 | 2191 | retratos_fria |
| R7 | Desde dentro del marco | 393 | 4.71 | 367 | retratos_fria, retratos_silueta, retratos_dorada, retratos_fuga |
| R8 | Pie del marco, picado | -934 (fuera) | 1.75 | 1155 | retratos_fria, retratos_linterna, retratos_silueta, retratos_dorada, retratos_fuga |
| D1 | General con Gladys | 506 | 5.55 | 249 | dinosaurio_noche, dinosaurio_calida |
| D2 | Bajo las costillas | 393 | 4.71 | 367 | dinosaurio_noche, apagon |
| D3 | Contrapicado al cráneo | 929 | 2.57 | 552 | dinosaurio_noche |
| D4i | Primer plano | 494 | 2.88 | 1135 | dinosaurio_noche, dinosaurio_calida |
| D4d | Primer plano | 494 | 2.88 | 1135 | dinosaurio_noche |
| D5 | Vitrina | -475 (fuera) | 1.82 | 1073 | dinosaurio_noche, apagon |
| D6 | Detalle: pata y tarima | -556 (fuera) | 2.89 | 731 | dinosaurio_noche, dinosaurio_calida |
| D7 | Medio de perfil | 523 | 3.65 | 605 | dinosaurio_noche |
| O1 | General | 506 | 5.55 | 249 | oficina_calida, recuerdo |
| O2 | Mesa frontal | 453 | 3.42 | 730 | oficina_calida, recuerdo |
| O3i | Primer plano | 494 | 2.88 | 1135 | oficina_calida |
| O3d | Primer plano | 494 | 2.88 | 1135 | oficina_calida |
| O4 | Mesa desde arriba | -19263 (fuera) | 1.53 | 1195 | oficina_calida, recuerdo |
| O5 | Monitores | 432 | 2.03 | 898 | oficina_calida |
| O6 | Puerta y ventana | 393 | 4.71 | 367 | oficina_calida, recuerdo |
| B1 | General en fuga | 506 | 5.55 | 249 | deposito_azul |
| B2 | Fila de abrigos | 393 | 3.24 | 367 | deposito_azul |
| B3 | Entre abrigos | 494 | 2.12 | 1135 | deposito_azul |
| B4 | Estante | -122 (fuera) | 1.69 | 1138 | deposito_azul |
| B5 | Umbral | 540 | 3.42 | 730 | deposito_azul |
| C1 | Desde la calle | 393 | 4.71 | 367 | calle_noche, puerta_luz |
| C2 | Los tres de frente | 523 | 3.65 | 605 | calle_noche |
| C4i | Primer plano | 494 | 2.88 | 1135 | calle_noche |
| C4d | Primer plano | 494 | 2.88 | 1135 | calle_noche |
| C5 | Detalle tras el vidrio | -169 (fuera) | 2.89 | 665 | calle_noche, puerta_luz |
| C6 | General con farol | -149 (fuera) | 5.55 | 249 | calle_noche |
| V1v | Vertical | 1005 | 3.44 | 330 | vestibulo_calida, vestibulo_noche, puerta_luz |
| V2v | Vertical | 940 | 2.83 | 400 | vestibulo_calida, vestibulo_noche, vestibulo_unica |
| R1v | Vertical | 920 | 2.70 | 400 | retratos_fria, retratos_dorada |
| D1v | Vertical | 1065 | 3.11 | 330 | dinosaurio_noche |
| O1v | Vertical | 870 | 2.70 | 420 | oficina_calida |
| B1v | Vertical | 980 | 2.85 | 360 | deposito_azul |
| C1v | Vertical | 920 | 2.83 | 400 | calle_noche |

### Equivalencias
| Catálogo | Se resuelve con |
|---|---|
| V7 contador, letrero, reloj, placa | V7 abarca letrero y contador. Para uno solo: `mov={encuadra('V7', 'contador', 1300)}` con `desenfoque`, `foco={99}` y `nitido`; el dibujo es vectorial y no pierde. Reloj y placa: V3 o V1 con `encuadra` |
| V7 tres boletos, línea punteada, mandíbula; V8 manos, gorra, moneda, cuaderno | V8 o V6 con `desenfoque={9}` detrás del objeto |
| V8 ranura, barra, urna, hueco | V8 (`encuadra('V8', 'urna', 700)`) |
| R4 «un cuadro entero» | R4 es el marco dorado; R4m la mujer; R4b el señor del baño |
| R6 placas de los doce | R4m o R4b con `encuadra(…, 'placa_…')` |
| D6 vitrina o manos | D6 con desenfoque; D5 para la vitrina |
| O5 teléfono, cafetera, celular | O4 u O2 con el objeto delante; O5 son los monitores (`monitor_1…3`) |
| V3, V6 y V7 con luz `retratos_fria` | `vestibulo_noche` |
| V5 con luz `apagon` | `vestibulo_unica` con `brillo={0.6}` |
| V5, R5, D4, O3, C4 lado i o d | cámaras terminadas en `i` y `d`; B3 solo un lado |
| C3 | C1 con `encuadra` y desenfoque, y el objeto encima con `Pegado` (desde la calle el contador real queda de espaldas) |
| X1–X3 | `Hoja` y compañía en `motor/objetos/papel.jsx` |
| Verticales | V1v, V2v, R1v, D1v, O1v, B1v, C1v (1080×1920) |

## Anclas
| Lugar | Medidas | Anclas |
|---|---|---|
| vestibulo | x −5…5, z −2,6…8, alto 5,4. Puerta en z 8,1; molinete en (−2,7; 2,9); reja en x −5, z 5,2…7,1; perchero en (−3,95; 6,95); calle desde z 8,35 | letrero, reloj, contador, placa_regla, telefono_pared, solo_piezas, hoja_izq, hoja_der, perchero, reja, ranura, urna, barra_punta, eje |
| retratos | x −7,8…7,8, z −4…4, alto 4,3. Cuadros en z 4; marco en (0; 3,62); pasillos en x −7,8 y en z −4 | marco, placa_marco, retrato_… y placa_… (los doce) |
| dinosaurio | x −7…7, z −3,2…8,5, alto 6. Gladys en z 5,2, cabeza a la izquierda; vitrina en (3,5; 1,6) | craneo, costillas, numero_pata, placa_gladys, terciopelo, vitrina_vidrio, vitrina_borde, cobro_1…4 |
| oficina | x −2,9…2,9, z −1,6…4,6, alto 2,9. Escritorio en (0; 2,35), alto 0,78; sillas en (±0,55; 3,15) y (0,62; 0,95) | ventana, extintor, mesa, telefono, taza_1, taza_2, lampara, cafetera, silla_frente, monitor_1…3, marca_1, marca_2 |
| deposito | x −2,1…2,1, z −0,7…8,7, alto 3,7. Abrigos en x 1,35, z 4,4…8,6; el verde es el 9, en z 7,35 | sombrero_falta, abrigo_1…12 |

## Volver a hornear
`pip install numpy opencv-python-headless pillow embreex numba` y `python hornear.py V1 R1 …` (sin nombres, todo). `--ensayo carpeta` saca pruebas rápidas a 960 px. `comunes` rehace anclas, luz de personajes y hojas sueltas.
Cada cámara tarda de 1 a 3 min. Las imágenes son WebP y no PNG: en PNG pesan unas siete veces más y pasarían de los 40 MB.

Después, `python ../video/borrosos.py CAMARA…` rehace los fondos desenfocados y los haces que usa el motor de video.
La mujer del sombrero y el señor del baño se pintan con `RetratoMujer` y `RetratoSenor` del elenco: mismo dibujo en la sala, en el detalle y al salir.

## Límites
- La luz de linterna de `retratos_linterna` está fija sobre el marco; para moverla usa la capa de haz de `LinternaSola`.
- Los reflejos y sombras del decorado no cambian al abrir reja o puerta, salvo con `puerta_luz`.
- Al cruzar una capa muy larga (Gladys, estantes) un personaje va delante o detrás de toda ella.
