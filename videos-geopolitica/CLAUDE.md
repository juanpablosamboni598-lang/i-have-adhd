# Reglas del proyecto: canal jxseng (YouTube) y Quatoom (Facebook)

Videos animados "¿Qué pasaría si…?" con Xeno, Sofía y compañía. Las respuestas al dueño van en español, cortas y directas.

**ANTES DE HACER CUALQUIER VIDEO, leer completo el análisis de virales del canal: `ANALISIS-VIRALES.md` (jxseng) o `ANALISIS-VIRALES-SIN-RESOLVER.md` (Sin resolver).**

**Tareas diarias (pedido del dueño, 13 dic 2026):** las instrucciones vigentes están en `TAREA-DIARIA-JXSENG.md` y `TAREA-DIARIA-SIN-RESOLVER.md`. Antes de empezar un video, baja siempre los cambios (`git fetch origin videos-geopolitica` y `git merge origin/videos-geopolitica`). Si el prompt de tu tarea programada no coincide con ese archivo, actualízalo con `update_trigger` desde esta misma sesión, poniendo todo lo que va debajo de la línea `---`.

## Gancho e intro
- Gancho fuerte en los primeros 3 segundos, basado en videos virales de motion graphics.
- Introducción dinámica que deje claro de qué va el video.

## Inicio de los videos largos (OBLIGATORIO desde v45, pedido del dueño el 10 dic 2026)
Prueba: del 20 nov al 9 dic la gente vio en promedio 64 s (17 %) de los videos largos; 0 vistas desde Inicio. Los virales dicen la premisa en el segundo 1. Informe completo con curvas de retención y plan de prueba v45–v47: `INFORME_VIRAL.md`.
- Frase 1 (0–3 s): ver "Cambios del análisis de virales" (13 dic): una escena en presente que ya está pasando, en "tú". Ya no se usa "Imagina que…".
- Antes del segundo 15: el problema o peligro grande que se va a resolver (lo que hace quedarse).
- SIN tarjeta de título ni bloque de adelantos (se quita la escena `tit` y los 3 teasers). El título va como texto (`kw:`) encima de un plano con acción, sin parar la historia.
- Saltos en el tiempo: ver la regla 3 del 13 dic (no volver atrás antes de pagar lo que promete la miniatura; en Sin resolver, nunca "volver al día uno").
- Un misterio abierto desde el inicio que se resuelve al final (y si se puede, un gancho de "parte 2").
- Ritmo: un cambio (chiste, giro, número que sube) cada 10–15 s; frases cortas.
- Al publicar: idioma del título y del audio en español (`default_language: es`, `default_audio_language: es` con `posts_update_post_metadata`).

## Cambios del análisis de virales (13 dic 2026, OBLIGATORIO desde v49 y sr06, en los dos canales)
Detalle completo, con links y segundos: `ANALISIS-VIRALES.md` (jxseng) y `ANALISIS-VIRALES-SIN-RESOLVER.md` (Sin resolver). Con el inicio nuevo, v45 siguió en 58 % a los 30 s y 37 % al 1:00. sr02 perdió la mitad en 16 s: el 79 % de sus vistas vino de Brasil.
1. **Idioma (Sin resolver, causa n.º 1):** al publicar, `posts_update_post_metadata` con `default_language: es` y `default_audio_language: es`, igual que jxseng. Sin eso YouTube traduce el título y lo muestra en Brasil y EE. UU.
2. **Frase 1 = escena en presente que ya está pasando** (qué ves, qué oyes y qué está en juego). Prohibido "Imagina que…" y el resumen "Día treinta. Llevas un mes…".
3. **No volver atrás antes de pagar lo que promete la miniatura** (v48 lo hacía a los 0:23 y v45 a los 0:27; el viral V1 vuelve atrás recién a los 0:51, después del pago). En Sin resolver, nada de "hay que volver al día uno": historia lineal con el contador DÍA N DE 30.
4. **Antes de 0:40:** se paga lo que promete la miniatura, se dice la regla y una hoja de ruta con número y plazo ("el viernes lo oye todo el colegio", "comida para 9 días de 30").
5. **Lo que está en juego, grande:** peligro real, ridículo público o escala masiva (el salón → el colegio → la ciudad). Nunca solo "saber qué piensa alguien".
6. **Mundo:** 4 decorados o más en el primer minuto y 10 o más en el video (el motor tiene 24); máximo 5 planos seguidos en el mismo decorado; un plano general (`gp`) por escena; un objeto (`obj:`) o nota (`nota:`) por minuto; `gente` en lugares públicos.
7. **Siembra y paga:** 3 detalles o más antes del minuto 3 que se explican en el clímax.
8. **Final:** giro + gancho concreto de parte 2. En Sin resolver, suspenso de serie, no cierre redondo.
9. **Miniatura:** el MISMO dibujo del video (render `THUMB` del motor o un dibujo idéntico a los personajes del video); 2 personajes grandes y como mucho 2 etiquetas ("TÚ / TU CRUSH"), o en Sin resolver la amenaza a escala; 2–4 palabras que se entiendan solas ("¿ME PIENSA?" y "¿0 MENTIRAS?" no se entendían). El color no es el problema: las de jxseng ya miden 53–66 % de saturación, como los virales, y V4 (680 mil vistas) mide 31 %, igual que Sin resolver.
10. **Medir a los 3 días** (Zernio: `analytics_get_you_tube_video_retention` y `analytics_get_you_tube_demographics`): % a los 30 s (meta: más de 70 %), % al 1:00 (meta: más de 50 %), países (90 % o más hispanohablantes) y vistas del día 2. Anotarlo en `INFORME_VIRAL.md`.

## Personajes
- Mejorar el diseño y el detalle en cada video, pero siempre con la misma ropa y el mismo estilo.
- Movimiento natural: ni tiesos ni exagerados. Respiración, parpadeo, gestos y giros sutiles, con aceleración y frenado suaves.
- Usar como guía los videos de referencia de movimiento que envió el dueño (no se suben al repo).

## Planos y animación
- Planos variados (generales, medios, primeros planos, detalles) con movimiento de cámara.
- Mucho movimiento: transiciones, zooms, textos animados y efectos. Nada quieto mucho tiempo.

## Fondos
- Fondos detallados: objetos, profundidad, texturas e iluminación.
- Movimientos sutiles en el fondo (luces, partículas, humo) sin distraer de los personajes, que siguen centrados.

## Narración y audio
- Narración con emoción en cada escena, variando tono, ritmo e intensidad.
- Sin silencios incómodos: solo pausas cortas a propósito, y llenar los espacios con música o ambiente.
- SFX siempre bajos, que nunca tapen la voz.

## Formato vertical
- Bordes prohibidos: todo lo importante va centrado, lejos de los botones y textos de TikTok, Reels y Shorts.

## Forma de trabajar
- Planear escenas y planos antes de hacer el video.
- Revisar el propio trabajo y corregir lo mediocre antes de entregar.
- Descargar solo lo necesario y no usar herramientas inútiles.
- Respuestas cortas y directas: primero la acción, listas cortas y un "Siguiente paso".
- Si el dueño dice "no hagas más", parar todo.

## Voz
- Narrador: solo la voz de Marco (clonada con su permiso, vale para jxseng y Quatoom) o la del dueño. Nunca clonar voces de terceros.
- Personajes: voces de stock de edge-tts (no son clones).
- No usar ElevenLabs.
- Las grabaciones de voz no se suben al repo (`tts/amigo/*.wav`, `*.mp3`, `comp/` están en .gitignore).
- Revisar que la voz no se trabe repitiendo palabras (pasó en Qwen). Hay un límite de duración por frase en `tts/multivoz.py`.

## Control de calidad (obligatorio antes de publicar)
- Video largo 16:9, de 5 a 9 min. Datos reales, sin marcas de agua, menos de 100 MB y 0 tramos congelados (`qc_video.py`).
- Revisar también el audio: sin bucles de voz ni frases repetidas.
- Si no pasa el control de calidad, no se sube y se avisa al dueño.

## Publicación
- Autorización vigente: programar automáticamente lo que pase el control de calidad y avisar con el enlace.
- Nunca 2 publicaciones a la misma hora. Dejar de 5 a 6 h entre publicaciones, sumando YouTube y Facebook. El video largo sale a las 12:00 pm (hora Bogotá).
- YouTube: con Zernio (`posts_create_post` y después la descripción). `containsSyntheticMedia` siempre en true, porque la narración usa voz clonada.
- Facebook (Quatoom): con Buffer, tipo "post".
- No cambiar títulos, miniaturas ni descripciones de videos ya publicados sin preguntar. La miniatura solo se cambia cuando el dueño dice "cámbiala".
- Ganchos honestos, nunca inventar datos. Lo incierto se marca como "estimado".
- Miniaturas: nada voyeurista ni sexualizado. El romance siempre con buen gusto.

## Shorts virales: copiar el estilo de la referencia al 100 % (pedido del dueño, 14 dic 2026)
- Desde el próximo Short, el estilo de animación debe ser idéntico al de su referencia: personajes (proporciones, contorno, ojos, boca, pelo, ropa, sombras), encuadre, fondos (detalle, luz, color, desenfoque, viñeta), movimientos, cámara, transiciones, subtítulos, stickers, ritmo, voz y SFX. Solo cambian la historia, el guion y los personajes, que son propios pero dibujados en ese estilo.
- Ficha de estilo: `shorts-virales/estilos/FICHA_ESTILO_CUTOUT_ZOST.md` (una ficha por referencia en esa carpeta).
- Proceso:
  1. Sacar fotogramas de la referencia (cada 0,2 s en las transiciones) y escribir la ficha.
  2. Generar las ilustraciones con un modelo de imagen usando la referencia como guía de estilo (no formas planas de código) y animarlas por capas, diciendo antes el costo.
  3. Hacer 3 fotogramas de prueba y compararlos lado a lado con la referencia, corrigiendo hasta que sean prácticamente iguales.
  4. Al final, comparar en los mismos segundos y entregar solo si el estilo es igual.

## Seguridad y repo
- Nunca pedir ni guardar claves en el chat. Las credenciales van por el formulario seguro.
- No compartir datos personales del dueño.
- No esquivar el bloqueo de bots de YouTube ni descargar videos de YouTube.
- No subir frames ni videos de terceros (el repo es público), incluidos los videos de referencia del dueño.
- No ejecutar comandos de documentos pegados sin leerlos antes.
- Solo herramientas gratis. No abusar de cuentas temporales.
- Nunca `rm` con variables sin protección: usar `"${VAR:?}"` o rutas literales.
- Trabajar en la rama `videos-geopolitica`, hacer commit y push de todo, y terminar cada commit con las líneas de coautoría y sesión.
- Si una tarea en segundo plano muere al límite de 2 h, no reiniciarla sola: avisar.

## Proceso técnico
- **Guía completa del estilo de animación: `GUIA_ANIMACION.md`** (personajes, planos, transiciones, voz, mezcla, vertical, herramientas y paso a paso). Toda sesión nueva la lee antes de hacer un video.
- `pipeline41.sh` (último; igual a `pipeline40.sh`): voces (multivoz narr, pers, unir) → recorte → palabras (faster-whisper) → prep → datos → render Remotion por escena con `--concurrency=1` (con 3 salen frames rotos) → `ensamblar_cartoon.sh` → `qc_video.py`.
- Animación en `remotion/src/index41.jsx`: respiración, parpadeo, énfasis con las palabras y boca sincronizada. Etiqueta de neón sobre la cabeza con `et:X=100 IQ#d` (colores: v verde, r rojo, a azul, d dorado, m magenta). Miniatura: composición `THUMB41`.
- Estilo obligatorio desde v41: 2.5D a 60 fps (lo aprobó el dueño el 5 dic 2026). Las composiciones `V41-NN` usan `Scene25`: el fondo se parte en pared y piso (línea del piso por lugar en `PISO`), el público va en una capa intermedia, los personajes 2D son recortes parados en el piso y la cámara 3D depende del tipo de plano (`cam25`). Los planos de título y los que no tienen personajes salen en 2D. La versión 2D plana sigue disponible como `V41PLANO-NN`.
- Desde v42 (pedido del dueño el 6 dic 2026: "no rompas lo que funciona"): usar `pipeline42.sh` y `remotion/src/index42.jsx` (index41 queda igual). Agrega:
  - Transición con cámara borrosa en cada corte: 0,12 s de salida y 0,34 s de entrada, con barrido y leve zoom, sin fundido a negro (`transB`, `MB`).
  - Personajes que entran caminando en planos abiertos y dan pasos a mitad de los planos largos. Gesticulan solos cada ~1,4 s (`gestoN`: señalan en las palabras fuertes, mano al mentón si piensan, brazos cruzados al escuchar), miran a quien habla, miran alrededor y asienten. Las poses del guion (`!pose`) mandan.
  - Más detalle en los fondos (`DET` por lugar: textura, zócalo, reloj, tubos de luz, afiches, vapor, cortinas, pájaros, gente lejana, banderines), bokeh y polvo delante de la cámara, primer plano con paralaje y cámara en mano sutil.
  - Voz: ritmo y altura según el tono de cada frase (`PROSODIA`, porque con XVEC=1 la muestra no transmite la emoción), énfasis en palabras clave con respiro antes de las más importantes (`multivoz.py enfasis`) y personajes de edge-tts con tono según su expresión (`EXP_VOZ`).
  - `revisar42.py`: marca tramos con personajes quietos o fondos vacíos. Corre al final del pipeline (`revision.txt`) y se revisa antes de entregar.
- Entornos: `/home/user/tools/qwen-venv` (Qwen3-TTS), `tts-venv` (edge-tts) y `stt-venv` (faster-whisper; pasarle el audio como array numpy).

## Herramientas instaladas
| Herramienta | Para qué sirve |
| --- | --- |
| Zernio (MCP) | Publicar y programar en YouTube, editar metadatos y ver estadísticas. |
| Buffer (MCP) | Programar publicaciones en la página de Facebook Quatoom. |
| NexLev (MCP) | Buscar canales y nichos, outliers y transcripciones. El plan gratis tiene límites (5 consultas de outliers al día, sin "ver video"). |
| vidIQ (MCP) | Estadísticas del canal, retención, ver y analizar videos (cuesta créditos; quedan pocos hasta el 24 dic). |
| fal (MCP) | Generar imágenes y medios con IA (de pago, solo si el dueño lo pide). |
| ElevenLabs (MCP) | Instalado pero PROHIBIDO usarlo. |
| Speko (MCP) | Voz e IA conversacional. No se usa en el canal. |
| Claude Docs (MCP) | Crear documentos compartibles. |
| raveanima (MCP) | Herramienta de animación (vista previa y exportación). |
| Playwright / Chrome DevTools | Navegador para revisar páginas y tomar capturas. |
| Shopify, Bolna | Instalados, no se usan en este proyecto. |
| claude-code-remote (MCP) | Sesiones en la nube, tareas programadas y acceso a repos. |
| Skill `remotion-video-creation` | Guía para animar con Remotion. |
| Skill `video-editing` | Edición y montaje de video. |
| Skill `tts` | Texto a voz y clonación de voz con permiso. |
| Skills `social-media-skills` | Miniaturas, títulos, ganchos, guiones, publicación en YouTube y Facebook. |
| Skill `voice-bridge` / voice | Resumen hablado (📢) al final de las respuestas. |
| Locales | Remotion, ffmpeg, Qwen3-TTS, edge-tts, faster-whisper, Pillow (miniaturas). |

## Pendientes
- v40 (lotería): revisar si la voz se traba repitiendo "y tú" en la última escena (no se ha confirmado). No tocar el video publicado sin permiso.
- v41 (IQ de todos): programado el 5 dic 2026. YouTube (Zernio, post 6b1494f726c4226079311afd) el 6 dic a las 8:00 am Bogotá (el dueño pidió esa hora) y Facebook Quatoom (Buffer, post 6b1495241835e1e9e9f2ffed) el 6 dic a la 1:30 pm. Título y descripción en `v41/pub41.py` → `v41/publicacion.json`.
- v42 (batería social, motor nuevo): programado el 7 dic 2026. YouTube (Zernio, post 6b16d6fae521b5f7f54092c4) el 7 dic a las 12:00 pm Bogotá y Facebook Quatoom (Buffer, post 6b16d718c6a419312f11aa6c) el 7 dic a las 5:30 pm. Sin miniatura propia todavía (se le dio al dueño un prompt). QC: 7:00 min, 85 MB, 0 congelados, 0 quietos; los 12 "fondos vacíos" de `revision.txt` son primeros planos con el fondo desenfocado a propósito. El dueño pidió no marcar nada al subir: se dejó "no es para niños" y la etiqueta de IA sí se mantiene (voz clonada de Marco; YouTube la exige).
- v43 (mentiras de todos): publicado el 8 dic 2026 a las 7:17 pm Bogotá (la sesión se reinició y Zernio lo publicó al instante, no a las 4 pm). YouTube https://www.youtube.com/watch?v=dK5iMqiZnXA (Zernio, post 6b189e2cffb661311a45355b). Facebook Quatoom (Buffer, post 6b189e55c3b2b8bca2040834) el 9 dic a las 7:00 am. QC: 5:20 min, 65 MB, 0 congelados, 0 quietos. Datos: DePaulo 1996 y Serota, Levine y Boster 2010. Título y descripción en `v43/pub43.py`. Miniatura del dueño ("¿0 MENTIRAS?", 47 vs 0) puesta en YouTube el 8 dic.
- v44 (encerrado 24 h con tu crush): publicado el 9 dic 2026 a las 12:00 pm Bogotá. YouTube https://www.youtube.com/watch?v=ljL4Zvxe4cY (Zernio, post 6b1919659698bd122f574d00), con la miniatura del dueño. Facebook Quatoom (Buffer, post 6b1a2fd6ea9a707d39443761) el 10 dic a la 1:30 pm (el primer intento falló porque la sesión se reinició y la hora ya había pasado). QC: 5:12 min, 63 MB, 0 congelados, 0 quietos. Datos: Aron 1997 y Dutton y Aron 1974. Título y descripción en `v44/pub44.py`. Por el Facebook de la 1:30 pm, v45 sale en YouTube a las 8:00 am.
- Tarea programada diaria "Video largo diario jxseng" (trig_01QgeX6hbxmh1WsEHHSmWMAU, pedida el 8 dic 2026): corre todos los días a la 1:17 am Bogotá en esta misma sesión (aquí están las muestras de voz de Marco y las herramientas, que no van al repo). Instrucciones vigentes (13 dic): `TAREA-DIARIA-JXSENG.md`. Publica a las 8:00 am Bogotá en YouTube (Facebook 5–6 h después). Para pararla: desactivar la tarea.
- Tema elegido por el dueño para v44 (8 dic 2026, cambió el anterior): "¿Qué pasaría si quedaras ENCERRADO 24 HORAS con tu crush? 😳". La tarea diaria usa este tema en vez de elegir con NexLev. Pícaro = nervios, sonrojos, malentendidos y vergüenza, nunca sexual (los personajes son adolescentes): el lugar es la bodega/sala de música del colegio (la puerta se traba en una excursión de fin de semana), nunca un dormitorio. Etiquetas de neón: reloj "HORA 1 → HORA 24" y "NERVIOS %" sobre Xeno (gag que sube y baja). Beats: gancho en frío (hora 23, Sofía a punto de decir algo y se abre la puerta); X se traba al hablar, el estómago le ruge en silencio total; reparten la última barra de chocolate; Mateo llamando por la ventana cada pocas horas (gag que vuelve); apagón y miedo compartido; juego de las preguntas; Bruno los encuentra y quiere hacer rumor; giro: al salir, Sofía admite que pudo salir por la ventana a la hora 3 y se quedó. Datos reales: Aron 1997 (36 preguntas, cercanía en unos 45 min) y Dutton y Aron 1974 (puente colgante: la adrenalina compartida se confunde con atracción). Pregunta doble: "¿Aguantarías 24 horas? ¿Y qué le preguntarías primero?". Miniatura: X y Sofía sentados contra la puerta, X rojo de nervios, Sofía mirándolo de reojo con sonrisa; neón "HORA 23" arriba y "NERVIOS 99%" sobre X; texto "24 HORAS". MINIATURA LISTA (la hizo el dueño el 9 dic): `v44/miniatura_v44.jpg` (1280x720). Al publicar v44, ponerla en YouTube con `posts_update_post_metadata` (thumbnail_url, subiéndola antes con media_get_media_presigned_url).
- Tema para v45 (elegido el 10 dic 2026 para tener la miniatura antes): "¿Qué pasaría si pudieras ver los CELOS de todos? 😤". La tarea diaria usa este tema en vez de elegir con NexLev. Etiqueta de neón "CELOS N%" (verde → rojo). Llega una alumna nueva (Valeria, edge-tts) que le pide ayuda a Xeno; el CELOS de Sofía sube cada vez que ella se ríe con él (de 0% a 97%), aunque Sofía jura que "no le importa" (gag que vuelve). Rival: Bruno con celos de Xeno al 100% todo el tiempo. Giro: el contador de Xeno también sube cuando Sofía habla con Bruno. Pícaro con buen gusto, nunca sexual. 2 datos reales con fuente verificada (investigar). Miniatura del dueño: Sofía de brazos cruzados con "CELOS 97%" rojo y Xeno nervioso al lado de la chica nueva; texto "¿CELOSA?". MINIATURA LISTA (del dueño, 10 dic): `v45/miniatura_v45.jpg` (1280x720). Pasarla como `thumbnail` en media_items al crear el post de YouTube y confirmarla después con `posts_update_post_metadata`.
- v45 (celos de todos, primer video con el inicio nuevo): publicado el 10 dic 2026 a las 8:00 am Bogotá. YouTube https://www.youtube.com/watch?v=h3OE9UEsCrg (Zernio, post 6b1a768e33af7bb4c5e46eaf), con la miniatura del dueño e idioma es. Facebook Quatoom (Buffer, post 6b1af07e469d3ea2d4f2ec4e) el 10 dic a las 7:00 pm. QC: 5:01 min, 61 MB, 0 congelados, 0 quietos. Datos: Hart et al. 2002 (Infancy) y Harris y Prouvost 2014 (PLOS ONE). Título y descripción en `v45/pub45.py`. Medir hacia el 13 dic: % a los 30 s y vistas del día 2 (plan de prueba en `INFORME_VIRAL.md`).
- v48 (retroceder 10 segundos, voz Qwen3-TTS de Marco): publicado el 13 dic 2026 a las 8:00 am Bogotá. YouTube https://www.youtube.com/watch?v=SeJGEOxmb04 (Zernio, post 6b1e74a69790e0728cf19df0), con la miniatura del dueño (`v48/miniatura_v48.jpg`) e idioma es. Facebook Quatoom (Buffer, post 6b1eb0e1cc218f1d97af2057) el 13 dic a la 1:30 pm. QC: 5:20.4 min, 65 MB, 1920x1080 a 60 fps, audio media -17.4 dB / máx -0.8 dB, 0 congelados, 0 quietos; 5 "fondos vacíos" (tomas del patio con cielo, bien). Voz: 320.4 s con 948 palabras; repeticiones de 4 palabras solo en el chiste de la pizza (a propósito). Contador QUEDAN: 3 (gancho), 9, 5, 4, 3, 2, 0. Datos: Gilovich, Medvec y Savitsky 2000 (efecto foco) y Gilovich y Medvec 1995 (arrepentimiento). Título y descripción en `v48/pub48.py`. Gancho de parte 2: Bruno recuerda el charco. Para v49 copiar `pipeline48.sh` e `indexV48.jsx` (misma voz) y escribir unas 900–950 palabras. Hubo dos reinicios del contenedor (se relanzó el lote 2; ~4 h de espera antes de Facebook, sin pérdida). Medir v45–v48 hacia el 14–15 dic.
- v47 (leer la mente, primer video con la voz Qwen3-TTS de Marco): publicado el 12 dic 2026 a las 8:00 am Bogotá. YouTube https://www.youtube.com/watch?v=bhGEUcRUi9Q (Zernio, post 6b1d126ad7be6a6bb6854a6d), con la miniatura del dueño e idioma es. Facebook Quatoom (Buffer, post 6b1e1c342efac0defcf5e244) el 13 dic a las 7:30 am: iba el 12 a la 1:30 pm pero el trabajador se reinició y se perdieron unas 19 h; quedó a las 7:30 para dejar 6 h hasta el Facebook del v48. QC: 5:19.6 min, 65 MB, 1920x1080 a 60 fps, 0 congelados, 0 quietos; 2 "fondos vacíos" (primeros planos). Voz: 319.5 s con 910 palabras (unas 171 palabras por minuto); las únicas repeticiones de 4 palabras están en el guion a propósito. Datos: Gilovich, Savitsky y Medvec 1998 y Stinson e Ickes 1992. Título y descripción en `v47/pub47.py`. Para v48 copiar `pipeline47.sh` y `indexV47.jsx` (misma voz) y escribir unas 900–950 palabras. Medir v45, v46 y v47 hacia el 14–15 dic.
- v46 (cuánto te quieren, segundo video con el inicio nuevo): publicado el 11 dic 2026 a las 8:00 am Bogotá. YouTube https://www.youtube.com/watch?v=uzX756nLOxE (Zernio, post 6b1bc4174b9dfcdf4c412bdb), con la miniatura del dueño e idioma es. Facebook Quatoom (Buffer, post 6b1c130dacf568b9ba3a4a2c) el 11 dic a las 2:00 pm. QC: 5:25 min, 66 MB, 0 congelados, 0 quietos; 6 "fondos vacíos" son primeros planos. Datos: Boothby et al. 2018 y Hall 2019. Título y descripción en `v46/pub46.py`. Medir hacia el 14 dic junto con v45.
- Tema para v46 (aprobado por el dueño el 10 dic 2026: "hazlo como dijimos"): "¿Qué pasaría si pudieras ver cuánto te QUIEREN todos? 💗". La tarea diaria usa este tema en vez de elegir con NexLev, con las reglas de "Inicio de los videos largos" (premisa en el segundo 1, sin tarjeta de título ni adelantos, peligro antes del segundo 15, misterio que se resuelve al final, cambio cada 10–15 s). Etiqueta de neón "TE QUIERE N%" sobre cada persona, según cuánto quiere a Xeno (rosa alto, verde bajo). Frase 1, ej.: "Imagina que puedes ver cuánto te quiere cada persona… y tu mejor amigo está al tres por ciento." Misterio: Mateo (mejor amigo) en 3 % y bajando; se resuelve al final con un malentendido (cree que Xeno le contó su secreto a Bruno), lo arreglan y sube a 100 %. Sofía en 99 % pero Xeno cree que es un error del poder (gag que vuelve: cada vez que la mira, sube un punto). Gags: el profe en 0 % que sube a 1 % cuando Xeno entrega la tarea; Bruno en 50 % porque "te odio pero te respeto". Valeria puede volver. Pícaro con buen gusto, nunca sexual (son adolescentes). Datos reales a verificar antes de usar: Boothby et al. 2018 (Psychological Science, "liking gap": tras una conversación la gente subestima cuánto le cayó bien al otro) y Hall 2019 (Journal of Social and Personal Relationships: unas 50 h para pasar de conocido a amigo casual, unas 90 h a amigo y más de 200 h a mejor amigo). Pregunta doble: "¿Qué número crees que tienes con tu crush? ¿Y con tu mejor amigo?". MINIATURA LISTA (del dueño, 10 dic, versión "más atrevida"): `v46/miniatura_v46.jpg` (1280x720): Sofía en pose kabedon con "TE QUIERE 100%" rosa, Xeno rojo echando humo contra los casilleros, Mateo enojado al fondo con "TE QUIERE 3%", texto "¿100%?!". Para que coincida, en el video el número de Sofía llega a 100 % (se rompe el contador) en el clímax, y hay un plano de Sofía apoyando la mano en el casillero junto a Xeno (con buen gusto, sin beso). Pasarla como `thumbnail` en media_items y confirmarla con `posts_update_post_metadata`.
- Tema para v47 (11 dic 2026; el dueño mandó la miniatura): "¿Qué pasaría si pudieras LEER LA MENTE de todos? 🧠". La tarea diaria usa este tema en vez de elegir con NexLev, con las reglas de "Inicio de los videos largos". Frase 1, ej.: "Imagina que puedes leer la mente de todos… y la chica que te gusta está pensando en ti ahora mismo." Burbujas de pensamiento (`th:`) sobre cada persona. Misterio: la burbuja de Sofía dice "XENO…" y el resto sale pixelado; Xeno no logra leer qué piensa de él y se resuelve al final (algo tierno, con buen gusto, nunca sexual: son adolescentes). Gags: Mateo solo piensa en pizza (vuelve), el profe piensa en dormir, Bruno piensa "que no me vea". Peligro antes del segundo 15 (ej.: el poder se apaga a medianoche, o alguien también puede leer la mente de Xeno). Datos reales a verificar antes de usar (ej.: sesgo de transparencia, Gilovich 1998; ilusión de transparencia). Pregunta doble: "¿Qué querrías leer primero? ¿Y qué NO querrías que te leyeran?". MINIATURA LISTA (del dueño, 11 dic): `v47/miniatura_v47.jpg` (1280x720): Xeno rojo con las manos en la cabeza y aura morada, Sofía sonriendo de lado con libros morados, burbuja "XENO…" pixelada, Mateo al fondo pensando en pizza, texto "¿ME PIENSA?". En el video debe haber un plano parecido (pasillo de casilleros, Mateo con burbuja de pizza). Pasarla como `thumbnail` en media_items y confirmarla con `posts_update_post_metadata`. VOZ (pedido del dueño el 11 dic 2026, "esa voz es la que necesitamos"): la de la prueba con Qwen3-TTS 1.7B Base y la muestra `marco3_narr` sola, sin tonos, sin PROSODIA, sin énfasis y a velocidad natural. Ya está en `pipeline47.sh` (`VOZUNICA=1 TONOS=0 PROSODIA=0`, `TEMPO=1.0`) y `remotion/src/indexV47.jsx` (= indexV46 con data47). Guion en `v47/guion.py` (copiar el formato de `v46/guion.py`); con velocidad natural, escribir unas 850–900 palabras para pasar de 5 min. Desde v47 usar esta voz en los siguientes videos salvo que el dueño diga otra cosa.
- Shorts de historias cortas al azar (pedido del dueño el 7 dic 2026: "algo aleatorio de cualquier cosa que se cuente en 1:30"). Motor `indexS02.jsx` + `pipelineS02.sh` (motor v42 recortado a 9:16). s02 "Aposté que aguantaba 3 DÍAS sin dormir" programado en YouTube (Zernio, post 6b1711099a381da01003de4e) el 8 dic a las 6:30 am Bogotá. Para el siguiente: copiar `s02/` a `s03/` y cambiar F, OUTF, S02- y datas02.
- Canal Sin resolver (@sinresolver-q, Zernio 6aeba0b147b98eddfb330b06): lo maneja la sesión "Sin resolver: canal nuevo con el estilo jxseng". La voz de Marco no está autorizada para ese canal.

- sr01 (canal Sin resolver, @sinresolver-q, Zernio 6aeba0b147b98eddfb330b06): "¿Qué pasaría si quedaras encerrado 1 año en un centro comercial?". Guion en `sr01/guion.py`, motor `remotion/src/index43.jsx` (= index42 + set `mall`), `pipelinesr01.sh` (narrador = voz del propio dueño, `VOZPRE=dueno`, muestras en `tts/mivoz/sr_*.wav` sin subir; Marco no vale aquí; sin intro y sin decir el nombre del canal). Regla del dueño (6 dic 2026): mismo estilo de animación, pero personajes NUEVOS dibujados desde cero (nada derivado de jxseng) y mostrarlos antes de usarlos. Personajes aprobados e instalados (7 dic 2026): Nico `N` (`sr01/personaje_nico.py`, rizo en forma de "?"), Don Ramiro `G` y Manolo `MQ` (`sr01/personajes_sr.py`); hojas en `sr01/*_preview.png`. Los renders en segundo plano mueren cuando el contenedor se pausa. ⚠️ NUNCA renderizar con `--concurrency` mayor que 1: Chrome mezcla cuadros y salen mosaicos rotos (le pasó a sr01 desde 1:13, ya publicado, y a la primera versión de sr02). Usar `F=srNN V=V44 R=render44 B=<bundle> ./render_limpio.sh ESCENA 4 300`: partes de 120 cuadros, cada una en su propio proceso con concurrency 1 (4 a la vez), revisa cada parte con un detector de mosaicos y la repite si sale rota; cada llamada < 10 min y reanuda sola. `render_partes.sh` quedó obsoleto. Etiqueta del guardia: «SOSPECHA N%» (un N% solo se dibuja como batería). PUBLICADO el 9 dic 2026 (Zernio post 6b189fef19d39b0da8df7858): https://www.youtube.com/watch?v=detnbCnY14s — título y descripción en `sr01/publicacion.json`. Limpieza del canal hecha el 9 dic 2026 (confirmada por el dueño): 63 videos en privado (10 largos + 53 Shorts de menos de 1000 vistas); no se borró nada.
- sr02 (Sin resolver): "¿Qué pasaría si quedaras ATRAPADO 30 días en un aeropuerto? ✈️". Guion `sr02/guion.py`, motor `remotion/src/index44.jsx` (= index43 + set `aero` y miniatura `THUMBSR02`), `pipelinesr02.sh`, render con `render_limpio.sh`. PUBLICADO el 9 dic 2026 a las 10:00 am Bogotá (Zernio, post 6b194a6809a715dda880bf53): https://www.youtube.com/watch?v=pVlidyu-WrA QC: 6:30 min, 79 MB, 0 congelados, 0 quietos, 0 cuadros en mosaico. Datos: Nasseri (Charles de Gaulle 1988–2006) y Atlanta (>100 M pasajeros/año, ACI 2023). Título y descripción en `sr02/publicacion.json`.
- sr03 (Sin resolver): "¿Qué pasaría si quedaras ATRAPADO 7 días en tu colegio? 🏫". Guion `sr03/guion.py`, motor `remotion/src/index45.jsx` (= index44 con datos de sr03 y miniatura `THUMBSR03`), `pipelinesr03.sh` (con SOLOPREP=1 solo hace voz, datos y bundle), render con `render_limpio.sh`. PUBLICADO el 11 dic 2026 a la 1:46 pm Bogotá (Zernio, post 6b1c450570adfdd7bf15dd0b): https://www.youtube.com/watch?v=4yEmuW7S0VQ. QC: 6:01 min, 73 MB, 0 congelados, 0 mosaicos; 1 s "quieto" = la nota del dato (sin personajes, a propósito). Datos: tormenta de Atlanta (enero 2014) y o-soji en Japón. Ojo: las notas (`nota:`) de más de ~22 caracteres se cortan; escribirlas cortas.
- sr04 (Sin resolver): "¿Qué pasaría si quedaras ATRAPADO 30 días en un museo? 🏛️". Guion `sr04/guion.py`, motor `remotion/src/index46.jsx` (= index45 + set `museo2`: galería con cuadros, dinosaurio, armadura y cordones; miniatura `THUMBSR04`), `pipelinesr04.sh`, render con `render_limpio.sh`. PUBLICADO el 12 dic 2026 a la 1:00 pm Bogotá (Zernio, post 6b1d2e15afd8748dce0afd85): https://www.youtube.com/watch?v=cCOmMANuAN0 QC: 6:16 min, 76 MB, 0 congelados, 0 mosaicos; 1 s "quieto" = la nota de la Mona Lisa. Datos: robo de la Mona Lisa (1911–1913) y visitantes del Louvre (~8,9 M en 2023, estimado).
- sr05 (Sin resolver): "¿Qué pasaría si quedaras ATRAPADO 30 días en un búnker bajo el mar? 🌊". Guion `sr05/guion.py`, motor `remotion/src/index47.jsx` (= index46 + set `bunker`: paneles, ojos de buey con peces, panel de luces, cama de agua; miniatura `THUMBSR05`), `pipelinesr05.sh`, render con `render_limpio.sh`. PUBLICADO el 13 dic 2026 a la 1:00 pm Bogotá (Zernio, post 6b1e7c1b67bbe791e2ce9249): https://www.youtube.com/watch?v=wcDCKTfozYk QC: 5:53 min, 71 MB, 0 congelados, 0 quietos, 0 mosaicos. Datos: Aquarius (~19 m) y Misión 31 de Fabien Cousteau (2014).
- Tema para v49 (13 dic 2026, análisis de virales): "¿Qué pasaría si tu CRUSH pudiera escuchar tu CORAZÓN? 💓". GUION LISTO en `v49/guion.py` (907 palabras, 22 diálogos, 14 decorados; escenas ya generadas en `v49/escenas.json`). La tarea diaria lo usa tal cual (solo corrige errores técnicos): copiar `pipeline48.sh` → `pipeline49.sh` e `indexV48.jsx` → `indexV49.jsx` (data49), misma voz que v48. Usa el efecto `latido` de `sfx.py` (ya con armónicos para que se oiga en celular). Datos a verificar antes de publicar: están en el docstring del guion. Miniatura: la hace el dueño con el mismo dibujo del video (concepto en el docstring); si no llega, render `THUMB` con ese concepto.
- Tema para sr06 (13 dic 2026, análisis de virales): "Brote zombi: 30 días ATRAPADO en tu colegio 🧟". GUION LISTO en `sr06/guion.py` (858 palabras; escenas ya generadas en `sr06/escenas.json`). La sesión de Sin resolver lo usa tal cual: crea `index48.jsx` (= index47 + token `zombi` + miniatura `THUMBSR06`, descritos en el docstring) y `pipelinesr06.sh`; antes del render completo revisa los zombis en una hoja de cuadros (caricatura, sin sangre). Al publicar: idioma `es`/`es` (regla 1 del 13 dic).
- Idioma de Sin resolver (el dueño lo aprobó el 13 dic a las 11:35): sr01, sr02, sr03 y sr04 ya tienen `es`/`es` (13 dic, 11:36). sr05 también (13 dic, 1:08 pm). Desde sr06, ponerlo al publicar (regla 1 del 13 dic).
- ⚠️ sr01 publicado tiene cuadros en mosaico desde 1:13 (render con concurrency 4). Pendiente que el dueño decida: re-renderizar limpio y subirlo de nuevo (el original quedaría en privado) o dejarlo.
- Tarea programada diaria "Video diario Sin resolver (en esta sesión)" (trig_01LjnjwBdzidZwmeyNC6Bjnk, 11 dic 2026): 3:37 am Bogotá, corre en la sesión "Sin resolver" (ahí están las muestras de voz del dueño y los venvs), hace un srNN con los personajes aprobados y lo publica a la 1:00 pm Bogotá. Instrucciones vigentes (13 dic): `TAREA-DIARIA-SIN-RESOLVER.md`. La tarea anterior (trig_0166ehTpiH2Xto2PDHfgtLg7, sesión nueva cada día) quedó DESACTIVADA: en una sesión nueva no hay muestras de voz y se detenía.

## Patrón de los virales "What If" (investigación del 5 dic 2026, terminada)
Fuentes: NexLev, 314 videos virales de canales con menos de 50 mil suscriptores (últimos 90 días). Ejemplos: ConChaser "What If You Could See Everyone's IQ?" (3,5 M), Minute Zero (2,5 M), What If Effect (1,9 M), Ifinite (1,9 M), IFNation (1,7 M). También Zetta Data, What If Hero, Then What? y StoryBox Animated.
- Título: "What If You Could See Everyone's X?". Un superpoder de percepción, con "tú" de protagonista, de 6 a 9 palabras.
- Gancho en frío: arranca en el clímax ("el más listo tenía 70 de IQ y se reía de mi examen") y retrocede ("déjame explicarte, todo empezó esa mañana"). (Cambiado el 13 dic: en v45 el salto atrás de 0:27 coincide con la caída de 62 % a 50 %; ahora no se vuelve atrás antes del pago de la miniatura.)
- Un número de neón sobre la cabeza de cada personaje durante todo el video. Hay un rival con el número opuesto.
- Gags que vuelven (el amigo con 94 de IQ) y un chiste cada 10 a 15 s.
- Duración de 9 a 14 min, con 3 escaladas y una moraleja sin sermón. Termina con una pregunta doble a los comentarios.
- Miniatura: 2 personajes y 2 números de neón enfrentados (160 vs 70, DÍA 1 vs DÍA 30), con 1 a 3 palabras. Sin barras de texto. Fondo con luz y saturado.
- Prioridades para nuestros videos: 1) gancho en frío desde el clímax, 2) etiqueta de neón y rival, 3) miniatura con 2 números y sin barra, 4) títulos más cortos, 5) gag que vuelve, 6) acercarse a 8 o 9 min (máximo permitido).
- Estilo 2.5D pedido por el dueño (5 dic 2026, referencia: canal YsiVerso, @Ysi-Verso): personajes 2D planos dentro de un espacio 3D a 60 fps. Prueba en `index41.jsx`, composición `P25` (CSS 3D; cada capa recibe la cámara por separado y se pinta de atrás hacia adelante, porque si Chrome ordena la profundidad, el piso tapa las piernas). Clip: `v41/prueba_25d_60fps.mp4` (los .mp4 no se suben al repo; se renderiza de nuevo con `npx remotion render src/index41.jsx P25`). No se copian sus personajes ni sus miniaturas (son sexualizadas y van contra la regla). No se pudieron ver sus videos: NexLev gratis no extrae cuadros y vidIQ no tiene créditos.
- Límites del plan gratis de NexLev: 5 outliers y 5 transcripciones al día. "Ver video" no está incluido. vidIQ: quedaban 2 créditos el 13 dic (se renuevan el 24 dic); ver un video cuesta 25. Cómo buscar virales: punto "Dónde buscar virales" de la sección 5 de cada análisis.
