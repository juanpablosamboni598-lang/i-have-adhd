# HANDOFF: rama `videos-niko` (28 dic 2026)

Todo lo necesario para hacer los videos verticales con los personajes de jxseng y la técnica del canal Niko (@NikoIf), en una sesión nueva y sin memoria previa.
Sale de `produccion-videos` (que salió de `estilo-niko`); esas ramas no se tocan. Reglas del dueño: `CLAUDE.md`. Detalle fino: `analisis/`.

**Marcas:** [M] medido · [G] solo lo dice Gemini · [E] estimado · [P] propuesta mía que el dueño todavía no aprobó.

> **CAMBIO DEL DUEÑO (28 dic 2026): «no hagas Shorts, haz los videos largos de jxseng».** Los Shorts quedan parados: no rendir, programar ni publicar ninguno, y el plan de 3 diarios queda anulado. Los tiempos por fase de los videos largos están en `analisis/plantilla_niko.md` (tabla «Cuánto dura cada fase»).

## 0. Dónde vamos
| Paso | Estado |
|---|---|
| Análisis de 5 videos y del canal | Hecho. Solo 2 medidos con archivo; los otros 3, incluido el principal, solo con Gemini |
| Personajes | **APROBADOS por el dueño el 28 dic 2026:** Xeno y Sofía con cabeza lisa; Mateo, Bruno y la mamá con cara detallada |
| Tema, voz y canal | El dueño aprobó los personajes sin objetar la propuesta: poderes e injusticia en el colegio, voz real, canal jxseng. La prueba va sin su voz porque aún no la ha grabado |
| Prueba de 5 a 10 s | **ESTILO APROBADO por el dueño el 28 dic 2026** con la prueba 1, «Tres segundos» (`produccion/escenas/prueba1.py`). Todo video nuevo tiene que verse así |
| Plantilla de narración | `analisis/plantilla_niko.md`: estructura, tiempos, moldes de frase, hoja en blanco y 15 comprobaciones. **Leerla antes de escribir un guion** |
| Short «Tres segundos» | **Parado por el dueño.** Guion, voces, sonido y escena hechos; render sin terminar. Sirve de base para un video largo |
| 3 Shorts diarios | **Anulado.** Nunca se programó |

**Estado (31 dic 2026):** el primer video largo, «Tres segundos» (4:39, 16:9), está **TERMINADO y enviado al dueño; falta su aprobación. No publicar.** Guion aprobado: `largos/tres_segundos/GUION.md`; escena: `produccion/escenas/tres_segundos_largo.py` (156 planos); motor: `produccion/largo.py`; sonido: `largos/tres_segundos/sonido.py`. Medido: −14,4 LUFS, pico −1,2 dB, 1080p a 30 cuadros. El mp4 no está en el repo.

**Render de un largo:** `python produccion/animar.py ESCENA SALIDA.mp4 --pct=67 --muestras=6 --audio=MEZCLA.wav --alto=1080`. Tarda de 3,2 a 4,5 s por cuadro (~9 h para 4:39). Cada orden en segundo plano se corta a las 2 h: repetir la misma, reanuda sola, y programar una revisión cada hora porque el contenedor se duerme. Antes, borrador al 22 % y 6 cuadros por segundo.

**Detalles por mejorar en el próximo:** el número que flota roza el pelo de Sofía en sus primeros planos (3:22, 4:31, 4:33); subirlo o apartarlo.

**Segundo largo, «¿Y si todas tus MENTIRAS se volvieran verdad?» (2 ene 2027, 3:38):** TERMINADO y enviado al dueño; falta su aprobación. No publicar. Medido: −14,2 LUFS, pico −1,3 dB, 1080p a 30 cuadros. Por revisar: «Xeno» en voz de Bruno suena a «Sheno». Carpeta `largos/cinco_mentiras/` (`GUION.md`, `tiempos.py`, `musica.py` = música y efectos con código, `sonido.py`, `foto.py`); escena `produccion/escenas/cinco_mentiras.py` (123 planos). El dueño dijo «has la mejor historia y empieza de una vez el video».
- **Voces:** narrador = Marco copiado. Los cinco amigos dieron permiso para usar su voz en el canal, pero **no para copiarla con IA**: los personajes llevan voces inventadas (Bruno ~126 Hz, Xeno ~189, Mateo ~222, Sofía ~244, mamá ~220). `voces/elige_tomas.py` transcribe y elige la mejor toma de cada frase.
- **Revisar sin rendir:** `herramientas/muestra.py ESCENA HOJA.jpg --en=.06,.95` saca cuadros sueltos de cada plano; 4 partes a la vez (`--planos=a-b`) tardan ~7 min.
- **Memoria (16 GB):** el modelo de voz usa ~9 GB y cada proceso de Blender ~2. No correr voces junto con 3 o más renders: el sistema mata las voces.

**Siguientes videos largos:** se hacen en una sesión nueva (lo pidió el dueño), en esta rama y empezando por este archivo. Primero, proponer historias y esperar su sí. Necesita que el dueño mande otra vez el audio de Marco.

## 1. PERSONAJES
Solo cinco: Xeno, Sofía, Mateo, Bruno y la mamá de Xeno. Todo está en `personajes/`; colores exactos, medidas, huesos y claves, en `analisis/diseno.md`. Imágenes: `personajes/hojas/` (`elenco_nuevo.png`, `<nombre>.png`, `<nombre>_caras.png`).

| | Quién es | Lo identifica | Archivo |
|---|---|---|---|
| Xeno | protagonista, 15 años, nervioso y tierno | gorra negra con «?» y visera amarilla, buzo verde, ojos ámbar | `xeno.py` |
| Sofía | le gusta a Xeno; dulce, lista y pícara | pelo negro largo, estrella amarilla, saco lila, ojos verdes | `sofia.py` |
| Mateo | mejor amigo, exagerado y gracioso | gorro morado con parche de pizza, rizos, buzo celeste | `mateo.py` |
| Bruno | rival presumido, en el fondo inseguro | cresta roja, curita, arete, chaqueta de cuero, camiseta con rayo | `bruno.py` |
| Mamá | alegre y metida en todo | mechón blanco, aros dorados, lunar, delantal verde con corazón | `mama.py` |

- **Construcción:** Xeno y Sofía, cabeza de bola lisa y cara de trazo, ~4 cabezas de alto. Mateo, Bruno y la mamá, proporción humana y cara detallada, 6–7 cabezas. Es el contraste «simple contra detallado» de la referencia. Las claves de expresión son **distintas** en cada grupo (ver `diseno.md`).
- **Expresiones listas** (`CARAS` en `hoja.py`): Xeno nervioso, susto, feliz, decidido · Sofía dulce, pícara, risa, preocupada · Mateo contento, asombro, carcajada, sospecha · Bruno presumido, burla, furia, inseguro · Mamá alegre, sorpresa, regaño, ternura. Con las mismas claves se arman más.
- **Poses listas:** `natural()`, `pose_frente`, `pose_tres`; 8 manos: relajada, abierta, puno, senala, garra, cadera, agarra, pulgar.

**Cómo animarlos.** Una escena es un archivo con `DUR`, `prepara(muestras)` (crea personajes, luz y fondo) y `cuadro(E, t)` (pone todo en el segundo `t`). Copiar `produccion/escenas/ejemplo.py`. `produccion/movimiento.py` ya trae los tiempos medidos:

| Función | Para qué |
|---|---|
| `gesto(t, t0, dur)` | brazo, giro o golpe con anticipación de 3 cuadros, rebase de 3 % y asiento. Golpe: 3–6 cuadros. Gesto: 12–18 |
| `parpadeo(t, semilla)` | multiplica `ab`; dura 5 cuadros y es irregular. Semilla distinta por personaje |
| `boca(t, [(t0, t1)])` | Xeno y Sofía: abre y cierra cada 2–4 cuadros solo mientras habla |
| `habla(t, [(t0, t1)])` | Mateo, Bruno y mamá: grados de `mandibula` mientras habla |
| `respira(t, fase)` | movimiento mínimo de espalda; nadie queda congelado |
| `empuje(t, t0, t1, .05)` | cámara que se acerca 5 % por segundo |
| `suave`, `lerp` | mezclas con entrada y salida suaves |

La cara cambia **de golpe, en 1 cuadro**; el cuerpo tarda. Los ojos y cejas se mueven unos 4 cuadros antes que el cuerpo.

## 2. ESTILO
Guía completa con números: `analisis/guia_estilo.md`. Quince reglas para revisar: su sección 12.

- **Dibujo:** 3D con sombreado de cómic: 2 tonos por material, sombra de borde duro y sombra proyectada. Contorno `#1C142E`, nunca negro puro. Cabeza: trazo de 0,028 de su diámetro. Las sombras van a morado o azul, nunca gris.
- **Fondos:** `produccion/fondos.py` (`pasillo()` de colegio y `cafeteria()`; `Cajas` para construir otros). Reglas: propios, altos, con fuga detrás de la cabeza; líneas moradas o marrones de 3–6 px; una familia de color en ~80 % y un acento de hasta 10 %. En primer plano, desenfoque sigma 6–12 px; en general, nítidos. Mínimo 4 capas de profundidad.
- **Letra** [P]: Cabin Sketch Bold (OFL, en `assets/letras/`) para contadores y tiza, con borde `#1C142E`. Se usa con `acabado.tiza`.
- **Acabado** (`produccion/acabado.py`): si la escena define `acabado(gente, fondo, t)`, `animar.py` rinde dos capas y ahí se añaden desenfoque del fondo, mundo congelado sin color, pincel, luz cálida, haz, motas, tiza, líneas de velocidad, destello y viñeta.
- **Subtítulos:** la referencia **no usa** [M]. Si el dueño los pide: una línea de 2–4 palabras en y 1300–1420.
- **Textos en pantalla:** ficha congelada con marco de papel `#F7F1E5` y tiza (4 cuadros por letra, unos 3 s), contadores, etiquetas de fecha. Son objetos del mundo, no carteles pegados.
- **Cámara:** se acerca en 8 de cada 10 planos, +3 a +7 % por segundo, y se queda quieta antes del corte. Inclinada 5–12° solo en peligro. En vertical, usar movimientos de cara a manos y de suelo a cara.
- **Movimiento:** 30 cuadros reales por segundo, sin repetir. Anticipa 2–4 cuadros, ejecuta, asienta 6–10 y sigue respirando.
- **Ritmo** [M]: plano medio de 1,5–1,7 s en la referencia. En vertical: 1,0–1,4 s en el gancho y 1,2–1,8 después; ninguno de más de 4,5 s. Un plano de detalle cada 6–8 s.
- **Transiciones:** 85–92 % cortes secos. El resto: latigazo (10 cuadros), destello blanco (2 + 12), iris, zoom por un hueco (20), un cuadro en tinta invertida (1 por video como mucho). Más de 3 destellos por segundo, nunca.
- **Encuadre:** todo lo importante en x 130–950, y 260–1460.

## 3. FÓRMULA
Medida en `profesor_sin_magia` y `vigilante`; los otros tres coinciden según Gemini. Fichas en `analisis/fichas/`.

| Parte | Video de 45–60 s [E] | Referencia larga (~21 min) |
|---|---|---|
| **Gancho** | 0–2 s: el peligro ya está pasando y una frase corta, en «tú» y presente. Movimiento antes de 0,15 s | 0:00–0:14 |
| **Introducción** | 2–8 s: la regla con un número (testigos, segundos, días) y qué se pierde. El objeto humilde sale antes del segundo 10 | 0:14–1:30 |
| **Desarrollo** | 8–25 s: dos intentos que fallan, con contador en pantalla. 25–32 s: el peor momento | 1:30–15:00 |
| **Clímax** | 32–50 s: silencio, y el objeto del principio lo resuelve. Se explica en 1 o 2 frases por qué funcionó | 15:00–22:00 |
| **Final** | 50–58 s: eco de la primera frase, para que haga bucle; pregunta o parte 2 | últimos 30–60 s |

Reglas de historia: gana por **saber cómo funciona algo**, no por fuerza · el villano cae por su propia regla · una frase vuelve con otro sentido · cada escena es «por eso» o «pero», nunca «y luego».
Tema: en Niko, poder o injusticia tiene mediana de 529 mil vistas y romance 208 mil. Son 13 videos de menos de un mes: es tendencia, no prueba.
Guion: 75–85 palabras para 30 s, 145–160 para 60 s; frases de 2 a 9 palabras; 10–30 % de diálogo.

## 4. VOCES
**Narrador: la voz de Marco.** El dueño mandó su audio como narrador el 28 dic 2026; el permiso cubre solo jxseng y Quatoom. Copia local con `voces/voz_copiada.py` (la muestra no va al repo: en una sesión nueva hay que pedir otra vez el audio). Marcar siempre «contenido sintético».
**Personajes:** voces inventadas. Para que un personaje suene igual en todos los Shorts, se inventa una toma y las demás frases se copian de ella (`SOLO_TIMBRE=1 voz_copiada.py toma.wav ...`).

Los dos caminos, gratis:

**A. Voz real (recomendada).** El dueño o un amigo, con permiso grabado que nombre el canal. Hojas para grabar: `python herramientas/hojas_frases.py guion.json CARPETA "Título"`. Los audios **nunca** van al repo.

**B. Voz inventada por descripción** con Qwen3-TTS VoiceDesign (local, sin clonar a nadie). Descripciones en `voces/reparto.json`:

| Personaje | Voz [P] | Tono buscado |
|---|---|---|
| Narrador | hombre, ~30, media-grave, cercana, algo irónica | 100–165 Hz |
| Xeno | chico, ~15, media, nerviosa | por encima del narrador |
| Sofía | chica, ~15, dulce y pícara | 200–260 Hz |
| Mateo | chico, ~15, fuerte y exagerada | más agudo que Xeno |
| Bruno | chico, ~16, algo grave, lenta y burlona | más grave que Xeno |
| Mamá | mujer, ~40, cálida y rápida | 180–230 Hz |

Comandos (entorno `voces` de `instalar.sh`; `ENT=$HOME/entornos`):
```bash
# guion.json: {"lineas":[{"id":"n1","q":"narrador","t":"Frase.","e":"Con tensión."}]}   ver voces/ejemplo.json
$ENT/voces/bin/python voces/voz_disenada.py voces/reparto.json guion.json TMP/tomas 3        # 3 tomas por frase
$ENT/medir/bin/python voces/oir_voces.py TMP/tomas                                          # transcribe: repetir lo que no se entienda
$ENT/voces/bin/python voces/limpia_voces.py TMP/voz '{"n1":["TMP/tomas/n1_0.wav",1.0]}'     # recorta silencios; 2.º valor = velocidad
$ENT/medir/bin/python analisis/medidores/medir_audio.py TMP/voz/n1.wav es                   # tono y ritmo
```
**Prueba real (28 dic):** se generaron las 6 frases de `voces/ejemplo.json`, una toma cada una, y una transcripción automática las entendió casi palabra por palabra. Nadie las ha escuchado todavía. Tono medido: narrador 105 Hz (bien), Xeno 135, Sofía 280, mamá 205, **Mateo 432 (demasiado agudo)** y **Bruno 97 (suena más grave que el narrador)**: hay que ajustar la descripción de esos dos y hacer más tomas antes de mostrarlas.

- **Velocidad final:** 145–170 palabras por minuto con pausas, 185–215 sin ellas; el final baja a ~130.
- **Pausas** (se ponen en el montaje, no se le piden al modelo): 0,30–0,45 s entre frases; 0,6–0,9 s antes de la palabra clave; 1–2,5 s al cambiar de escena.
- Frases de 4 palabras o más: los gritos muy cortos salen mal. El modelo corta a unos 7 s por frase (`max_new_tokens=90`).
- La semilla es fija (100 + número de toma): la misma frase vuelve a dar la misma toma. Entre frases la voz puede cambiar un poco: elegir tomas parecidas.
- **Permisos ya dados** por los 5 amigos (y el narrador) para v55 y v56: solo canal **jxseng**; solo el narrador nombra también Quatoom; **ninguno permite copias con IA**. Si alguno es menor, falta el permiso del acudiente.
- **Narrador de «Tres segundos»: el dueño mandó el 28 dic la muestra larga de Marco** (6:39, texto de entrenamiento; no va al repo). Se copia con `voces/voz_copiada.py`. Su permiso de copia vale solo para jxseng y Quatoom: **no publicar este video en otro canal** y marcar contenido sintético. Hecho: 36 tomas entendidas sin errores (81–114 Hz). Muestra usada: segundos 172 a 192 del audio. Tomas elegidas, de la frase 1 a la 12: 2, 2, 0, 1, 0, 0, 0, 1, 1, 1, 2, 0, a velocidad 1,0. La misma semilla las repite. Falta que el dueño las oiga.
- Voz de Marco: solo jxseng y Quatoom. ElevenLabs, prohibido.

## 5. SONIDO
Guía completa: `analisis/guia_audio.md` (efectos segundo a segundo en la sección 4, receta en la 6).

- **Música:** no va continua. Piezas cortas que entran y salen con la escena; se aparta antes de la frase o el golpe clave; el motivo del inicio vuelve al final. Notas en re. Hecha con código: `nota()` (caja de música) y `dron()` (tensión) en `sonido/efectos.py`. Una melodía propia todavía no existe.
- **Efectos:** van con la **acción**, no con el corte; el pico cae en el cuadro del contacto. Golpe en los primeros 0,2 s.
- **Volumen frente a la voz:** fuertes −6 dB, medianos −14, leves −20. Música −20 dB al hablar y −15 en los huecos. Ningún efecto fuerte encima de una palabra.
- **Silencio** de 0,5–1 s y luego un solo sonido, justo antes del giro.
- **Final:** −14 LUFS (±0,5), pico real de −1 dB o menos.

| Fuente | Licencia |
|---|---|
| `sonido/efectos.py` (golpe, clic, whoosh, nota, dron, cristal, subida) | propios, generados con código |
| `assets/sfx/` (295 sonidos por categoría) | CC0 1.0, SFXMint; enlace de cada uno en `assets/sfx/MANIFEST.csv` |

```bash
python sonido/efectos.py TMP/efectos                 # genera los 7 de base
python sonido/mezclar.py plan.json TMP/mezcla.wav    # formato del plan: al principio de mezclar.py. Avisa si un golpe tapa la voz
```

## 6. PRODUCCIÓN
**Programas:** ffmpeg y `vk` los instala el setup del entorno «Everithing» (rama `kit-video`). Lo demás: `bash instalar.sh` (Blender 5.3.1 como módulo en Python 3.13, Qwen3-TTS 0.1.1 y medidores en Python 3.12). `ENT` cambia la carpeta de entornos (por defecto `~/entornos`). Probado en un contenedor limpio: `animacion` y `medir`.

**Variables de entorno y secretos (solo nombres):**
| Nombre | Para qué |
|---|---|
| `GEMINI_API_KEY` | la pide `vk gemini`. La clave real está guardada como secreto de red del entorno (cabecera `x-goog-api-key`); aquí se pone el relleno `puesta-por-el-proxy`, y ya lo hace `herramientas/gemini.sh` |
| `KIT_GEMINI_MODEL` | elegir modelo de Gemini |
| `MODELOS`, `T` | lista de modelos y segundos por intento en `gemini.sh` |
| `ENT` | carpeta de entornos |
| `HILOS` | núcleos para las voces |
| `HOJA_TMP` | carpeta temporal de `hoja.py` |
| `HF_HUB_OFFLINE=1` | usar Whisper ya bajado sin pedir nada a internet |
| `GROQ_API_KEY` | opcional, `vk transcribir --groq`; no está puesta |

**Pasos** (`TMP` = carpeta temporal fuera del repo):
1. **Idea.** Tema del dueño. Rol extremo + contradicción + número («el más X, escondido de Y»). Elegir el objeto humilde y la regla.
2. **Guion** `guion.json` con el segundo de cada frase, siguiendo la sección 3. Pasarlo por `critico-viral`. Mostrarlo al dueño si es un video completo.
3. **Voces** (sección 4). Medir la duración real de cada una: manda sobre los tiempos.
4. **Escenas:** un archivo por plano o grupo de planos en `produccion/escenas/`, con los `t` sacados de las voces.
5. **Cuadros fijos primero:** 3 momentos con `--desde` y `--hasta`, comparados con la referencia.
6. **Borrador:** `$ENT/blender/bin/python produccion/animar.py produccion/escenas/X.py TMP/x.mp4 --pct=30 --muestras=4`
7. **Sonido:** `plan.json` y `mezclar.py`.
8. **Revisar:** `analista-virales` y `analista-audio` comparan. `python herramientas/comparar.py TMP/x.mp4 REFERENCIA.mp4 TMP/lado.jpg 0:0 1.5:2.1`, `medir_video.py` y `medir_audio.py`. Corregir.
9. **Final:** la misma orden de `animar.py` sin `--pct` ni `--muestras` y con `--audio=TMP/mezcla.wav`. Sale 1080x1920, 30 fps, H.264, bt709, AAC.
10. **Unir escenas:** `ffmpeg -f concat -safe 0 -i lista.txt -c copy TMP/todo.mp4`; en ese caso el audio se pone al final, no por escena.
11. **Control:** hoja de cuadros mirada con Read, 0 cuadros repetidos, zona segura, −14 LUFS, duración. Luego se manda al dueño **y se espera su sí**.
12. **Publicar solo con permiso.** YouTube con Zernio (cuenta jxseng), idioma es/es, «no es para niños», contenido sintético sí si hay voz de IA. Facebook con Buffer solo si lo pide.

**Tiempos medidos** (4 núcleos): borrador (30 %, 4 muestras) 1,3 s por cuadro; calidad final con 2 personajes de cuerpo entero, 14,6 s por cuadro con 8 muestras y dos capas. La prueba de 9,5 s tardó 70 min; 45 s ≈ 5 h 30 min [E]: lanzarlo en segundo plano, por escenas.
`animar.py` reanuda solo: si se corta, repetir la misma orden. **Si cambia la escena, añadir `--de-nuevo`** o quedarán cuadros viejos.

**Analizar una referencia nueva:** `herramientas/gemini.sh salida.txt URL "pregunta cerrada por tramos" --baja`. Con archivo: `medir_video.py` y `medir_audio.py`. Guardar la ficha en `analisis/fichas/` y los videos fuera del repo.

## 7. AGENTES (`.claude/agents/`)
Los coordina la sesión principal, en este orden. Ninguno publica por su cuenta.
| Paso | Agente | Entrega |
|---|---|---|
| 1 | `observador-videos` | ficha de la referencia con segundos; nada inventado |
| 2 | `analista-narrativa` | plantilla y revisión del guion con las 15 comprobaciones |
| 3 | `guionista` | `shorts/<nombre>/guion.json` y `GUION.md` |
| 4 | `critico-viral` | frases que hacen irse a la gente, reescritas |
| 5 | `voces` | tomas limpias y `tiempos.json` |
| 6 | `director-escenas` | lista de planos con segundos |
| 7 | `disenador` | fondos, objetos y textos (personajes: solo los aprobados) |
| 8 | `animador`, `programador` | `produccion/escenas/<nombre>.py` |
| 9 | `sonido` | `plan.json` y mezcla a −14 LUFS |
| 10 | `editor` | render y exportación 1080x1920 |
| 11 | `analista-virales`, `analista-audio`, `control-calidad` | comparación con la referencia y PASA / NO PASA |
| 12 | `publicador` | solo con `"aprobado_por_dueno": true` |
| 13 | `analista-resultados` | qué funcionó y qué cambiar en la plantilla |

Si la sesión no los reconoce por nombre, lanzar un agente general que lea primero su `.md`. **Trabajan en la misma carpeta:** no lanzar dos que editen los mismos archivos.

## 8. PENDIENTES
**Falta**
1. Primer video largo: tema y duración con el dueño. Medido: 5–6 s por cuadro al 67 %; 6 min a 30 dibujos por segundo son unas 16 h de cómputo.
2. Para rehacer la prueba 1: voces con `voces/prueba1.json`, plan de sonido en `produccion/planes/prueba1.json` (tomas elegidas: n1_1 a 1,1; n2_0 a 1,08; n3_2; n4_2).
3. Más fondos además del pasillo, ficha de presentación con marco de papel, melodía propia más larga.
4. Pulir personajes: manchitas de brillo en la ropa, bajos del pantalón algo dentados, pliegues de la ropa más simples que en Niko, Bruno se ve algo mayor. Ya arreglado: puntitos del cuello y pelo de Sofía (clave `melena` + `movimiento.arrastre`).
5. Medir el video principal (`KucxF6NyP8k`): hace falta que el dueño ponga el archivo en su carpeta.
6. **v55** «Primera cita que se repite 12 veces» (estilo anterior, aprobado): faltan los audios de sus amigos. Guion, tiempos y decorados en la rama `videos-geopolitica`, carpeta `videos-geopolitica/v55/`. Hojas para grabar, copiadas aquí: `pendientes/v55/hojas/`. Después: cortar audios como `v56/recorta_amigos.py`, música, mezcla, composición V55, miniatura y render (~3 h).
7. **v56** (tu crush recibe lo que borras): terminado y subido **en privado** a YouTube jxseng, https://www.youtube.com/watch?v=QpV8pyWtyR4. Falta que el dueño diga si se hace público (Zernio, post `6b2efe7ee364ed9ccac39cc3`, `posts_update_post_metadata`, `privacy_status: public`). Solo YouTube, no Facebook. Datos en `videos-geopolitica/v56/`.

**Falló y cómo se arregló**
| Qué pasó | Arreglo |
|---|---|
| Sofía con cara realista se veía rara | cabeza lisa como Xeno. Se probó también en los otros tres y el dueño prefirió dejarlos detallados (los lisos quedan en el historial, commit `bfccc17`) |
| Contorno todo negro en Blender | el factor del casco es (rayo de cámara − cara trasera) |
| EEVEE sin tarjeta gráfica, lentísimo | Cycles, 12 muestras, sin rebotes |
| Líneas del pelo dentadas | puntos interpolados en `hebra()`, no el vértice más cercano |
| Gemini 429 / 502 / 503 | 429 = se acabó el cupo (unas 20 al día por modelo, se renueva hacia las 3:00 am de Colombia); 502 y 503 = saturado, probar otro modelo. Los «lite» se contradicen: no fiarse |
| Hugging Face 429 al bajar el modelo de voz | esperar unos minutos y repetir. `HF_HUB_OFFLINE=1` sirve para Whisper. `voz_disenada.py` usa la copia local si ya se bajó, sin pedir nada |
| YouTube pide confirmar que no es un bot | no se esquiva; se analiza con Gemini o con archivos del dueño |
| Dropbox entrega desde una dirección que cambia | pedir permiso para ese host exacto, bajar y quitarlo. El enlace es privado: no va al repo |
| El control automático bloqueó subir y descargar | explicarlo y esperar el sí del dueño |
| `SendUserFile` no deja mandar mp4 de dentro del proyecto | rendir los videos en la carpeta temporal de la sesión, que es donde deben estar: desde ahí sí se envían |
| `git add -A` metió cachés de Python | ya están en `.gitignore`; mirar `git status` antes del commit |

**Otras líneas de trabajo (no mezclar):** `estilo-referencia` = videos verticales del canal **Sin resolver** con Nico, Don Ramiro y Manolo, estilo ya aprobado allí y voz del dueño. `videos-geopolitica` = videos largos y Shorts con el estilo anterior.

## 9. HORARIO
El plan de 3 Shorts diarios quedó **anulado** por el dueño. Para los largos de este estilo no hay hora fijada ni nada programado. Lo que existe hoy en la cuenta (hora de Colombia):

| Tarea | Hora | Estado |
|---|---|---|
| Video largo diario jxseng | 1:17 am | **pausada** desde el 18 dic |
| Shorts y Reels diarios (jxseng y Quatoom) | 7:43 pm | **pausada** |
| Video diario de Sin resolver | 3:37 am | activa, en otra sesión |

Las horas del plan anterior (12:00 m, 4:00 pm y 8:00 pm) eran de otro estilo; no usarlas aquí. El cupo gratis de Gemini se renueva hacia las 3:00 am.
**Cómputo:** ver «Tiempos medidos» en la sección 6.

## 10. No se pudo pasar al repo
| Qué | Por qué | Cómo recuperarlo |
|---|---|---|
| Los 2 videos de Niko y los otros 8 del dueño, y sus fotogramas | son ajenos y el repo es público | pedir al dueño el enlace de su carpeta |
| Láminas «antes / después / Niko» y comparaciones | llevan fotogramas de Niko | rehacer con `herramientas/comparar.py` |
| Grabaciones y permisos de voz de sus amigos (v56) | regla: las voces no van al repo | pedírselas al dueño; los cortes están en `v56/cortes.json` |
| Muestras de la voz de Marco | igual | solo en la sesión de los videos largos de jxseng |
| Claves | secreto de red del entorno «Everithing» | crear la sesión nueva **en ese mismo entorno** |
| Conexiones de Zernio, Buffer, NexLev y otras | son de la cuenta, no del repo | activarlas en la sesión nueva |
| Modelos de IA (~4,5 GB) y entornos | pesan demasiado | `bash instalar.sh`; se bajan solos |

## 11. Prueba «Si firma, es suyo» (27 dic 2026, hora de Colombia)
Animática 2D de 33 s hecha con las hojas de caras (`pendientes/short_firma/`: `guion.json`, `hacer.py`). Sin Blender ni voces porque el entorno de ese chat no los tenía: **no reemplaza** la prueba 3D. Pendiente: que el dueño la apruebe o pida cambios, y elegir voces.
```bash
# sin soundfile instalado, anteponer PYTHONPATH=pendientes/short_firma/suplente
python pendientes/short_firma/hacer.py TMP/short
```
