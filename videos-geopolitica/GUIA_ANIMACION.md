# Guía de animación: estilo jxseng (motor v42)

Esta guía explica cómo se hacen los videos animados con el estilo aprobado por el dueño (v41 aprobado el 5 dic 2026 y v42 el 6 dic 2026: "Si eso es me encanta"). Con ella, una sesión nueva puede hacer un video igual sin preguntar nada. Las reglas generales del proyecto están en `CLAUDE.md` (misma carpeta) y se cumplen siempre.

Regla de oro del dueño: **"no rompas lo que funciona"**. No cambies el motor (`remotion/src/index42.jsx`) sin necesidad. Para un video nuevo se copia el motor (`index43.jsx`, `pipeline43.sh`) y se cambia solo el guion, los datos y lo que pida el video.

---

## 1. Resumen del estilo

- **2.5D a 60 fps:** personajes 2D planos (recortes vectoriales con contorno oscuro) parados dentro de un escenario 3D (CSS 3D): pared, piso, capa del público y primer plano. La cámara 3D se mueve distinto según el tipo de plano.
- **Look cartoon colorido:** fondos con degradados saturados, luz principal más contraluz por lugar, sombras suaves, grano, gradación de color y viñeta.
- **Nada quieto:** cada plano dura unos 2,3 s, la cámara se mueve siempre (empuje, paneo y cámara en mano sutil), los personajes respiran, parpadean, gesticulan, caminan y miran, y el fondo tiene detalles que se mueven.
- **Corte con desenfoque en cada cambio de escena y de plano:** 0,12 s de salida y 0,34 s de entrada, con barrido lateral y un zoom leve. No hay fundido a negro.
- **Narración en segunda persona ("tú")** con voz de narrador, más diálogos cortos de los personajes con voces propias.
- **Etiqueta de neón sobre la cabeza** (el número o la pila de cada personaje), palabras que golpean en pantalla (`kw:`), nubes de pensamiento (`th:`) y efectos (`fx:`).
- **Sin subtítulos quemados** en los videos largos (`NOSUBS=1`).

## 2. Archivos y para qué sirven

Todo vive en `videos-geopolitica/`:

| Archivo | Para qué sirve |
| --- | --- |
| `vNN/guion.py` | El guion: escenas y planos en la gramática de la sección 4. Al ejecutarlo escribe `vNN/escenas.json`. |
| `pipeline42.sh` | Todo el proceso: voces → recorte → tiempos por palabra → prep → datos → render por escena → ensamblado → QC → revisión. |
| `tts/multivoz.py` | Las voces: `narr` (narrador con Qwen3-TTS), `pers` (personajes con edge-tts), `enfasis` (palabras clave) y `unir` (iguala a -20 LUFS). |
| `tts/palabras.py` | Tiempos por palabra con faster-whisper (para la boca, los gestos y los textos sincronizados). |
| `prep.py` | Aplica tempo y pausas a cada escena y escribe `vNN/timeline.json` (inicio de cada escena y total). |
| `remotion/mkdata_words.py NN` | Escribe `remotion/src/dataNN.json` (frames por escena más palabras con tiempo). Lo importa el motor. |
| `remotion/src/index42.jsx` | El motor de animación (escenarios, personajes, cámara, transiciones y efectos). |
| `remotion/src/chars36.json` | Los personajes en SVG: cabeza por expresión (`h`) y cuerpo por pose (`b`). |
| `remotion/src/kit2d.jsx`, `piezas27.jsx` | Utilidades: grano, gradación, viñeta, desenfoque, tipografía y brillo. |
| `ensamblar_cartoon.sh` | Une las escenas, codifica a 1400 kbps en 2 pasadas y mezcla voz, música, SFX y ambiente. |
| `musica_escenas.py` | Música sintetizada por escena según `p.mus`. |
| `sfx.py`, `sfx_real.py`, `sfx_lib/` | Efectos de sonido. Los reales son CC0 (ver `sfx_lib/indice.json`). |
| `ambiente36.py` | Cama de ambiente por escena (`amb`). |
| `qc_video.py` | Busca tramos congelados (un cuadro cada 2 s; marca 3 cuadros seguidos casi iguales). |
| `revisar42.py` | Busca personajes quietos o fondos vacíos y escribe `revision.txt`. |
| `vNN/pubNN.py` | Escribe el título, la descripción con capítulos y los datos reales en `vNN/publicacion.json`. |

Ejemplos completos para copiar: `v42/guion.py` (el más reciente) y `v41/guion.py`.

## 3. Personajes

### 3.1 Elenco (claves de `chars36.json`)

Ropa y estilo **fijos** en todos los videos: se mejora el detalle, pero nunca se cambia la ropa.

| Clave | Personaje | Color del nombre | Voz (edge-tts: voz, tono, velocidad) |
| --- | --- | --- | --- |
| `X` | Xeno, protagonista ("tú") | `#38E8FF` | `es-CO-GonzaloNeural`, `+14Hz`, `+4%` |
| `S` | Sofía, la chica que le gusta | `#FF7AC8` | `es-CO-SalomeNeural`, `+12Hz`, `+6%` |
| `MT` | Mateo, el mejor amigo (gag que vuelve) | `#7CF0A0` | `es-MX-JorgeNeural`, `+18Hz`, `+12%` |
| `K` | Bruno, el rival creído | `#FF6F6F` | `es-VE-SebastianNeural`, `+6Hz`, `+6%` |
| `M` | Mamá de Xeno | `#FFB347` | `es-US-PalomaNeural`, `-2Hz`, `+0%` |
| `SM` | Mamá de Sofía | `#FFB347` | `es-AR-ElenaNeural`, `-4Hz`, `+0%` |
| `T` | Profesor | `#C9B8FF` | `es-ES-AlvaroNeural`, `-10Hz`, `-4%` |
| `H` | Leo (Shorts) | — | `es-US-AlonsoNeural`, `+4Hz`, `+2%` |
| `C`, `D`, `P` | Extras (`P` tiene menos expresiones y poses) | — | — |

Las voces están en `PERS` dentro de `tts/multivoz.py`. Para un personaje nuevo se agrega ahí su voz, en `HABLA` del motor su nombre y color, y en `chars36.json` su dibujo. Se dibuja copiando la estructura de otro personaje: `h` es un SVG por expresión y `b` un SVG por pose.

### 3.2 Expresiones (cabeza)

`normal`, `sorprendido`, `sonrojado`, `riendo`, `llorando`, `enojado`, `pensando`, `preocupado`, `asustado`, `decidido`, `triste`, `picaro`, `sonrisa`.

Las "fuertes" (`sorprendido`, `asustado`, `decidido`, `enojado`, `llorando`, `picaro`) son las únicas que pueden llevar plano de ojos (`ojos`).

### 3.3 Poses (cuerpo)

`normal`, `saluda`, `abraza` (X, H, MT, T, K) o `manos` (S, C, M, D), `senala`, `cruzado` y `menton`. En el guion se fuerzan con `!pose` (ver la sección 4). Las poses del guion siempre mandan sobre los gestos automáticos.

### 3.4 Movimiento automático (ya está en el motor; no tocar)

- **Respiración:** unas 16 por minuto (ciclo de 3,8 s).
- **Parpadeo:** el párpado baja con el color de piel. A veces queda a media asta (mirada de "ajá", de duda o de cansancio).
- **Cuerpo casi quieto, la actuación en la cara:** cambio de peso (`hold` de 2,8 s), hombros y cabeza con giros sutiles, y cabeceo en las palabras acentuadas.
- **Boca sincronizada** con los tiempos por palabra de quien habla.
- **Gestos solos (`gestoN`), cada 1,4 s (`GW`):**
  - Quien habla señala (`senala`) o abre las manos en las palabras largas o con ¡! ¿?.
  - Si la expresión es `pensando`, pone la mano en el mentón.
  - Quien escucha cruza los brazos o se toca el mentón de vez en cuando.
  - Con `triste`, `preocupado`, `sonrojado`, `llorando`, `asustado` o `riendo` nunca señala.
  - Con el narrador, los gestos son suaves y menos seguidos.
  - Al cambiar de pose hay un pequeño estiramiento (squash) de 0,2 s.
- **Miradas:** quien escucha gira la cabeza y los hombros hacia quien habla (`face`), mira alrededor (`mira`, `hold` de 3,6 s) y asiente en las palabras fuertes.
- **Caminar:**
  - En los planos abiertos (`gp`, `pm`, `low`, `sil`), el personaje entra caminando desde ±300 px en unos 1,05 s, con rebote y balanceo. Pasa en el primer plano de la escena y en uno de cada tres de los demás.
  - En los planos medios de más de 2,6 s, da un paso de 90 px a mitad del plano.
- **Quien habla gesticula más** (factor 1). Los demás reaccionan poco (0,3), y con el narrador el factor es 0,55.

### 3.5 Etiqueta de neón

Se escribe `et:CLAVE=TEXTO#color`, por ejemplo `et:X=3%#r` o `et:K=100%#v`. Aparece sobre la cabeza con brillo y suena un "ding".

- **Colores:** `v` verde `#5CFF9A`, `r` rojo `#FF4F5E`, `a` azul `#5CE8FF`, `d` dorado `#FFD23F` y `m` magenta.
- **Pila:** si el texto es `NN%`, sale el icono de una pila con el nivel de llenado. Con `NN%+`, la pila sale cargando, con un rayito. Con 10 % o menos, parpadea.
- **Uso según el patrón viral:** cada personaje lleva su número todo el video y hay un rival con el número opuesto.

## 4. Guion: gramática de planos

`guion.py` llama a `esc(voz, planos, chip=None, sfx=None, amb='cuarto', seed=0, **p)` una vez por escena. `planos` es una lista de `(código, frase)`.

- **La frase** es lo que dice el narrador. Si empieza con `@CLAVE`, la dice ese personaje (por ejemplo `'@MT ¡Sobrecargado!'`).
- **El código** tiene la forma `lugar;token;token;...`.

### 4.1 Lugares (`SETS`)

`cuarto`, `noche`, `cocina`, `calle`, `entrada`, `salon`, `pasillo`, `comedor`, `patio`, `biblio`, `londres`, `refugio`, `bletchley`, `museo`, `balcon`, `fiesta`, `gimnasio`, `azotea`, `lab`, `enfermeria`, `musica`, `conserje`, `escalera` y `neutro`.

- **Con capa de detalle propia (`DET`):** `cuarto`, `noche`, `pasillo`, `comedor`, `patio`, `biblio`, `gimnasio`, `azotea`, `fiesta`, `balcon`, `cocina`, `salon`, `escalera` y `neutro`. Los demás usan `DET_GEN` (textura más tubo de luz).
- **Lugar nuevo:**
  1. Agregar su fondo en `SETS` (`bg` y `fg`).
  2. Agregar su capa de detalle en `DET`.
  3. Agregar su luz en `LOOK`.
  4. Agregar la altura de la línea del piso en `PISO`, entre 640 y 920 px.
  5. Comprobar con `revisar42.py` que no quede vacío.

### 4.2 Tokens

| Token | Qué hace |
| --- | --- |
| `X=expr@0.5` | Personaje `X` con esa expresión, en la posición horizontal 0,5 (de 0 a 1). También admite `!pose` y `~inv`, por ejemplo `S=decidido@0.5!senala`. |
| `gp` `pm` `pp` `ojos` `low` `ots` `sil` | Tipo de plano: general, medio, primer plano, ojos, contrapicado, sobre el hombro y silueta (`sil` solo de noche, en la azotea o en el balcón). Si no se pone, el motor alterna solo sin repetir. |
| `et:X=45%#v` | Etiqueta de neón (ver 3.5). |
| `kw:¡VEN!` | Palabra que golpea en pantalla, con impacto y un leve temblor. |
| `th:¿batería de qué?` | Nube de pensamiento. |
| `sh` | Temblor de cámara (golpe). |
| `gente` | Gente al fondo. |
| `nite` | Versión nocturna del lugar. |
| `fx:NOMBRE` | Efecto: `confeti`, `brillo`, `rebobinar` (VHS hacia atrás, para el "volvamos al lunes"), `impacto`, `lluvia`, `rayo`, `alarma`, `reflectores`, `moneda`, `monedas`, `deseo`, `cambio`, `mente`, `espejo`, `foto`, `chat`, `carta`, `examen`, `mapa`, `cuenta` y otros (ver `o.fx ===` en el motor). |
| `obj:NOMBRE` | Objeto en primer plano: `pastel`, `reloj`, `reloj10`, `reloj1`, `reloj0`, `celu`, `puerta`, `abierta`, `plano`, `maquina`, `maquina0` y `linterna`. |
| `ui:TEXTO` | Píldora de texto arriba. |
| `nota:...`, `info:...`, `chat:...`, `n:X=valor`, `dia:N` | Notas, datos, chat, contador y día. |
| `tr:flash` o `tr:latigo` | Fuerza un tipo de corte. Si no se pone, el motor decide y en cada corte agrega el desenfoque. |
| `cu` | Fuerza un acercamiento. |
| `tit` (como código completo) | Plano de título cinético (ver `p.titulo`). |

Los SFX se ponen solos según los tokens (`esc()` en `guion.py`): `kw:` o `sh` dan "impacto", `et:` da "ding", `obj:`, `nota:` y `ui:` dan "pop", `fx:brillo`, `fx:confeti` y `fx:monedas` dan "brillo", y `ojos` o `sil` dan "whoosh".

### 4.3 Parámetros de escena (`**p`)

- **`voz`**, primer argumento: `narr`, `susp` (el gancho), `dato`, etc.
- **`mus`**: `epico`, `tension`, `comedia`, `magia`, `triste`, `romance`, `fiesta` o `suave` (música de la escena).
- **`amb`**: `silencio`, `cuarto`, `colegio`, `ciudad`, `noche`, `viento` o `tormenta` (cama de ambiente).
- **`chip`**: contador fijo arriba, por ejemplo `['FALTAN', '5', 'DÍAS · FIESTA']`.
- **`gancho=True`** en la escena 0.
- **`seed`**: varía la elección automática de planos (uno distinto por escena).
- **`titulo=['¿QUÉ PASARÍA SI', 'PUDIERAS VER', 'LA BATERÍA SOCIAL DE TODOS?']`**: el título. La última línea sale grande y dorada.
- **Acompañan al título:** `titLugar='fiesta'` y `titChars=[['X','sorprendido',0.14],['S','pensando',0.86]]`.

### 4.4 Estructura del video (patrón viral, ver `CLAUDE.md`)

1. **Escena 0, gancho en frío desde el clímax** (de 5 a 6 planos, unos 40 s). Termina con `fx:rebobinar` y "para entender esto, hay que volver al lunes".
2. **Escena 1, título y 3 adelantos** con `tr:flash`.
3. **Escenas 2 a 9, la historia:** 3 escaladas, un rival, un gag que vuelve y un chiste cada 10 a 15 s, con 1 o 2 datos reales con año y autor ("Y esto es real: …").
4. **Escena final:** el remate del gag y una pregunta doble para los comentarios.
- **Longitud:** unas 1000 a 1100 palabras, unos 7 min (el control de calidad pide de 5 a 9 min). 11 escenas y unos 75 planos.
- **Datos:** siempre reales, y lo incierto se marca como "estimado".

## 5. Cámara, planos y transiciones

### 5.1 Plano y cámara

- **Duración:** cada frase se parte en planos de unos 2,3 s (`Math.ceil(dur / 2.3)`).
- **Cámara 3D por tipo de plano (`cam25`):** `gp` se aleja (dz de -1050 a -940) con paneo y giro leve; `pp` se acerca (dz de 170 a 250); `ojos` se acerca mucho (dz de 610 a 660) con barras de cine; `low` es un contrapicado con rx de -9; `sil` es un plano abierto a contraluz.
- **Cámara en mano (`mano()`):** un vaivén sutil, siempre activo. Suma `px` (de ±7 a ±2), `py` (±5) y rotaciones de 0,5° y 0,3°.
- **Desenfoque de fondo:** en `pp`, `ojos` y `low` el fondo se desenfoca (`BlurG` de 7 o 3), como una lente con poca profundidad de campo.
- **Primer plano con paralaje (`set.fg`):** objetos cerca de la cámara en los planos abiertos, en dos de cada tres planos.
- **Bokeh y polvo** flotando delante de la cámara en todos los planos.

### 5.2 Transición con desenfoque (pedido del dueño, obligatoria)

```js
const TIN = 0.34, TOUT = 0.12;
const transB = (i, pl, lt, ld, dir) => { const first = i === 0 && pl.i === 0 && pl.j === 0;
  const bin = first ? 0 : lt < TIN ? 1 - eio(cl(lt / TIN)) : 0, rem = ld - lt, bout = rem < TOUT ? cl(1 - rem / TOUT) : 0;
  return { b: 16 * bin + 12 * bout, dx: dir * 80 * bin * bin - dir * 46 * bout * bout, z: 1 + 0.05 * bin + 0.03 * bout }; };
```

- **Desenfoque:** de hasta 16 px al entrar y de 12 px al salir, direccional (filtro SVG `#mb42` en 2.5D y `#bin` en 2D).
- **Movimiento:** barrido lateral de 80 px y un zoom de +5 %.
- **Duración total:** unos 0,46 s, dentro del rango de 0,3 a 0,5 s que pidió el dueño.
- **Sin fundido a negro** (`negro = 0`). El flash queda en 0,6.

## 6. Fondos e iluminación

- **Capas de cada lugar:** fondo base (`SETS.bg`), detalle (`DET`), luz (`LOOK`: luz principal, contraluz, color de sombra) y primer plano (`SETS.fg`).
- **Detalles que se mueven:** reloj de pared con segundero (`RelojP`), tubos de luz que titilan (`Tubo`), afiches (`Afiche`), vapor (`Vapor`), cortinas al viento (`Cortina`), guirnaldas de luces (`Luces`), pájaros (`Pajaros`), gente lejana (`Lejano`), banderines (`Banderin`), plantas (`Planta`), texturas de pared y zócalo (`Textura`), barrido de luces de carro de noche, bola de disco, globos, estrella fugaz, luna y luces de ciudad.
- **El fondo nunca va vacío:** `revisar42.py` mide el detalle de la mitad de arriba del cuadro (umbral 2.2). Si un lugar sale marcado, se le agregan objetos en su `DET`.
- **Personajes en el centro:** el detalle va en las orillas y al fondo, sin distraer.
- **Encima de todo:** grano (`Grain`), gradación (`Grade`) y viñeta (`Vignette`).

## 7. Narración, voz, música y SFX (configuración exacta)

### 7.1 Narrador

- **Voces permitidas:** solo la del dueño o la de Marco (clonada con su permiso, **válida únicamente para jxseng y Quatoom**). Para cualquier otro canal (por ejemplo, Sin resolver) hay que preguntarle al dueño qué voz usar antes de generar audio. Nunca se clonan voces de terceros y nunca se usa ElevenLabs.
- **Modelo:** Qwen3-TTS (`Qwen/Qwen3-TTS-12Hz-1.7B-Base`, CPU, float32) en modo `XVEC=1`, que copia solo el timbre de la muestra.
- **Muestras:** se leen de `tts/amigo/` (`ref3_narr.wav`, `ref3_emo.wav`, `ref3_susp.wav`, `ref3_dato.wav`). No están en el repo (.gitignore), así que una sesión nueva tiene que pedirle la muestra al dueño.
- **Tono por frase (`tono_frase`):**
  - Con año, estudio o % → `dato`.
  - Con ¡! → `emo` o `tension`.
  - Con palabras de peligro → `tension`.
  - Con "nunca", "increíble"… → `emo`.
  - Con ¿?, "…" o "de repente" → `susp`.
  - Con abuela, sonrisa, corazón… → `tierno`.
  - El gancho nunca va en tono tierno.
- **Prosodia después de generar (`PROSODIA`, rubberband con `formant=preserved`), en (tempo, semitonos):** `emo` (1.06, +0.8), `tension` (1.08, +0.4), `susp` (0.92, -0.7), `tierno` (0.94, -0.4), `dato` (0.98, 0) y `narr` (1, 0). Ganancia: emo ×1.12, tension ×1.08, susp y tierno ×0.9.
- **Énfasis (`multivoz.py enfasis`):** sube 3,5 dB los números, las `kw:` y las palabras fuertes, y 2 dB las palabras de 5 letras o más al final de frase. Deja 0,12 s de respiro antes de las más importantes, como máximo 2 por tramo.
- **Silencios:** al recortar, los silencios internos de más de 0,35 s quedan en 0,22 s (sin huecos incómodos).
- **Revisión:** que la voz no se trabe repitiendo palabras. Hay un límite de duración por frase, y se transcribe todo con faster-whisper para comprobar que no haya frases repetidas.

### 7.2 Personajes

- **Motor:** edge-tts (voces de stock, no son clones), con las voces de la tabla 3.1.
- **Tono según la expresión del plano:** `EXP_VOZ` ajusta pitch y rate (se apaga con `EXPVOZ=0`).

### 7.3 Ritmo

- **Tempo:** `TEMPO = min(1.1, max(0.88, 150 / palabras_por_minuto))`, la meta es unas 150 ppm.
- **Pausas:** `LEAD=0.05` y `TAIL=0.25` por escena (`prep.py`).
- **Volumen:** todo se iguala a -20 LUFS (`unir`).

### 7.4 Mezcla (`ensamblar_cartoon.sh`, variables del pipeline)

```
MUSVOL=0.4 SFXREL=1.3 RENDER=render42 VBITRATE=1400k SFXREAL=1 SFXDENS=1.1 AMB=1 SFXVOL=0.5 NOSUBS=1 ./ensamblar_cartoon.sh vNN salida.mp4 5
```

- **Voz:** paso alto de 80 Hz, -2 dB a 250 Hz, +3 dB a 3,2 kHz, compresor 3:1 y limitador a 0,95.
- **Música:** sintetizada por escena (`musica_escenas.py`, transposición 5), 11 dB por debajo de la voz (`MUSDB=11`) y con sidechain (baja cuando hay voz: ratio 8, release 450 ms).
- **SFX siempre bajos:**
  - Son reales y CC0 (`sfx_lib`), con densidad de 1.1.
  - Suenan a la misma sonoridad que los sintéticos ×1.3 y luego ×0.85 y ×0.5.
  - Llevan sidechain contra la voz (ratio 3).
  - El whoosh de cada cambio de escena es ruido rosa filtrado de 800 a 4000 Hz, con volumen 0.5.
- **Ambiente:** `ambiente36.py`, según el `amb` de cada escena.
- **Salida final:** `loudnorm` a -14 LUFS (TP -1.5, LRA 11), AAC a 192 kbps y `+faststart`.
- **Video:** H.264 en 2 pasadas a 1400 kbps y yuv420p. Así un video de 7 min pesa unos 75 MB, por debajo del límite de 100 MB.

## 8. Formato vertical (Shorts, Reels, TikTok)

- **Tamaño:** 1080×1920. Ejemplo: `pipelineS01.sh` con `remotion/src/indexS01.jsx`, que es index39 con una cámara vertical que sigue al personaje (`SceneV`).
- **Todo lo importante va en una franja central de 1080 px de ancho, lejos de los bordes:**
  - Arriba: dejar libres unos 220 px (nombre del canal y buscador).
  - Abajo: dejar libres unos 420 px (título, botones y descripción).
  - Derecha: dejar libres unos 140 px (botones de me gusta, comentar y compartir).
  - Personajes, etiquetas, `kw:` y subtítulos van centrados.
- **Subtítulos:** grandes y en el centro. En vertical sí se usan (no lleva `NOSUBS`).
- **Desde s02 (7 dic 2026): usar `indexS02.jsx` y `pipelineS02.sh`.** Es index42 completo (2.5D, transición borrosa, caminar, gestos, DET, bokeh): la escena se pinta a 1920×1080 y `VWrap` la recorta a 9:16 siguiendo al personaje del plano. Encima pone `SubsV` (subtítulos grandes en y 1220), la palabra `kw:` arriba de la cabeza (y ≈ 600), la nube `th:` pequeña junto a la cabeza y el banner del gancho (`banner=` en la escena 0, los primeros 3,5 s). En vertical: planos `pp` y `pm` con 1 o 2 personajes juntos (x 0.42/0.58), sin `tit`, sin `gp` y sin `fx:` que tapen el centro (como `espejo`). Shorts de unos 230 palabras = 1:30.
- **Antes (s01):** indexS01 no tiene las mejoras de v42. Para un Short con este estilo hay que portar a `SceneV` el `transB`, el `gestoN`, el caminar, el `DET` y el bokeh. Se hace copiando esas funciones de index42, sin reescribirlas.

## 9. Herramientas y cómo instalarlas en una sesión nueva

En una sesión nueva el contenedor viene limpio:

1. **Remotion:** `cd videos-geopolitica/remotion && npm install`. Usa Remotion 4 y React 18. El render se hace con el Chromium que ya viene instalado: `--browser-executable=/opt/pw-browsers/chromium`.
2. **ffmpeg:** comprobar con `ffmpeg -version`. Si no está, `apt-get install -y ffmpeg`. Necesita los filtros rubberband, loudnorm, sidechaincompress y ebur128.
3. **Entornos de Python** en `/home/user/tools/`:
   - `qwen-venv`: `qwen_tts` 0.1.1, torch 2.9.0 CPU, transformers 4.57.3, soundfile y numpy.
   - `tts-venv`: `edge-tts` 7.4.2.
   - `stt-venv`: `faster-whisper` 1.2.1, ctranslate2 4.9.2, soundfile y numpy. Al modelo se le pasa el audio como array numpy.
4. **Python del sistema:** numpy, Pillow y soundfile (`pip install numpy pillow soundfile`), para la música, los SFX, el QC y las miniaturas.

## 10. Proceso de un video, paso a paso

1. **Plan:** idea, título (6 a 9 palabras, "¿Qué pasaría si…?" o el formato del canal), escenas y planos. Datos reales con fuente.
2. **Carpeta y guion:** `mkdir vNN`, escribir `vNN/guion.py` copiando `v42/guion.py` y ejecutarlo para generar `escenas.json`.
3. **Pipeline nuevo:** copiar `pipeline42.sh` a `pipelineNN.sh` y cambiar `F=vNN`, `OUTF`, `V42-` y `data42` (y el índice si se copió el motor).
4. **Motor (si se copia):** en `index43.jsx` cambiar `import D from './data43.json'` y los ids `V43-NN`.
5. **Prueba primero:** hacer el render de un solo plano o escena, mirar cuadros sueltos (`ffmpeg -ss T -frames:v 1`) y una hoja de contacto, y corregir antes del render completo.
6. **Render por tandas** de 3 escenas como máximo: `SCRATCH=<scratchpad> SKIPPREP=1 ESCENAS="00 01 02" ./pipelineNN.sh > vNN/pipe_a.log`, en segundo plano. Cada escena tarda unos 20 a 25 min a 60 fps, y una tarea en segundo plano muere a las 2 h. Siempre con `--concurrency=1`, porque con 3 salen cuadros rotos.
7. **Cierre:** la última tanda ensambla sola y corre `qc_video.py` y `revisar42.py`.
8. **Revisión antes de entregar:**
   - 0 tramos congelados.
   - 0 tramos con personajes quietos sin razón y 0 fondos vacíos. Los planos de título pueden salir marcados como vacíos: se miran a mano.
   - Audio sin bucles ni frases repetidas (transcribir con faster-whisper y buscar repeticiones).
   - Duración de 5 a 9 min y menos de 100 MB.
   - Mirar una hoja de cuadros del video completo.
9. **Miniatura:** 2 personajes y 2 números de neón enfrentados, de 1 a 3 palabras, sin barras de texto, con fondo con luz y saturado. Se hace con la composición `THUMB41` del motor como base, o se le da al dueño un prompt para que la haga.
10. **Publicación:** según `CLAUDE.md` (Zernio para YouTube y Buffer para Facebook, horarios, 5 a 6 h entre publicaciones). Lo que pase el QC se programa y se avisa con el enlace.
11. **Repo:** commit y push en la rama `videos-geopolitica`, con las líneas de coautoría. Los .mp4 y las voces no se suben.

## 11. Errores conocidos y cómo evitarlos

- **`--concurrency` mayor que 1:** salen cuadros rotos. Usar siempre 1.
- **Tarea en segundo plano de más de 2 h:** se corta. Renderizar en tandas de 3 escenas. Si una se corta, no reiniciarla sola: avisar al dueño.
- **Qwen con texto de referencia (`XVEC=0`):** salía en jerga. Usar `XVEC=1` y dar la emoción con `PROSODIA`.
- **Emojis dentro del SVG:** no se ven. Usar símbolos simples o dibujarlos.
- **Etiquetas tapadas** por pancartas o nubes: la nube se corre +240 en x y +90 en y cuando hay etiqueta. Al agregar objetos al fondo, revisar que no tapen las etiquetas ni las caras.
- **Gestos fuera de lugar:** no señalar con expresiones tristes (ya está filtrado en `gestoN`).
- **Fondos oscuros de noche que salen vacíos:** agregar luna, luces y ventanas.
