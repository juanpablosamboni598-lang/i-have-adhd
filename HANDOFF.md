# HANDOFF: rama `estilo-referencia` (26 dic 2026)

Lee esto antes de todo. Después, el inicio de `videos-geopolitica/CLAUDE.md` y las dos guías de `videos-geopolitica/analisis/`.
Al dueño se le responde en español, corto y directo, con un resumen 📢 de 50 palabras o menos al final, sin rutas ni IDs.

## 1. Encargo del dueño (vigente)

**Objetivo:** videos verticales que copien el estilo del canal de Niko (@NikoIf) y de estas referencias:

| Video | Título | Papel |
|---|---|---|
| https://youtu.be/KucxF6NyP8k | What If You Were the Strongest Assassin Hiding as a School Nerd? | **Principal** |
| https://youtu.be/NYP8P8fESJE | What If You Became a MAGIC Teacher WITHOUT Magic? | Referencia |
| https://youtu.be/I2k4pmuK2es | What If You Became the Vigilante the Rich FEARED? | Referencia |
| https://youtu.be/V7LOl7Q1atI | What If You Were Born With MORE POWER Than A Human Body Can HOLD? | Referencia |
| https://youtu.be/l_QqNhLzw7k | What If You Were the ONLY SOLDIER in Your Country? | Referencia |

El primer intento falló porque usó el estilo viejo. **No reutilizarlo.**

**Qué se copia:** gancho, introducción, final, ritmo, cortes, tipo de animación, movimientos, cámara, transiciones, subtítulos, tipo de voz, música y el momento de cada efecto. 2D fluido con sensación 3D, nada mediocre.

**Qué es nuestro:** Nico, Don Ramiro y Manolo, sin cambiar su diseño, colores ni proporciones. Guion y fondos propios. Sin clips, audio ni voces de otros, ni clonarlas.

**Subagentes** (`.claude/agents/`): `analista-virales` y `analista-audio` analizan; `disenador` y `programador` diseñan y programan; al final los dos analistas comparan con la referencia y se corrige.

**Reglas:** todo centrado, nada en los bordes. Efectos bajos. Herramientas gratis; si algo cobra, decir cuánto antes. NexLev solo de respaldo. No esquivar bloqueos. Claves, videos descargados y enlaces privados nunca van al repo, que es público. No subir nada a redes.

**Prueba que hay que entregar:** 3 cosas concretas por video con su segundo; `analisis/guia_estilo.md` y `analisis/guia_audio.md`; prueba de 5 a 10 s con fotogramas lado a lado. Después, esperar la aprobación del dueño.

**Preguntas ya respondidas por el dueño (no repetirlas):** tema = la fórmula de la referencia con historia propia; voz = la suya; canal = Sin resolver.

## 2. Dónde vamos

1. Hecho: rama, reglas nuevas y los cuatro agentes.
2. Hecho: primera versión de las dos guías, con lo que vio y oyó Gemini (sin medir).
3. Hecho: prueba 1, "No parpadees" (`prueba-estilo/`). **No sirve como estilo final**, ver sección 5.
4. Hecho: el dueño entregó 10 videos por Dropbox. Dos son de Niko.
5. Hecho: las dos guías rehechas con fotogramas y audio reales de los dos videos de Niko. Lo medido lleva la marca [M].
6. Falta: rediseñar y reanimar la prueba con la lista de diferencias de la guía de estilo.
7. Falta: comparación lado a lado, corrección y envío al dueño. Esperar su aprobación.

## 3. Qué se vio

**Canal de Niko:** historias "What If You…" en inglés, de 20 a 24 minutos, horizontales, narradas en segunda persona. El protagonista es siempre el mismo: cabeza blanca, redonda y mínima, en un mundo de gente dibujada con detalle. Dibujo con aspecto de hecho a mano: línea irregular, sombras duras, fondos pintados y otros a medio colorear.

**Tres cosas por video** (de Gemini; las de los dos entregados se vuelven a comprobar con fotogramas en la guía):
- **Asesino (KucxF6NyP8k):** 0:00 una lata vuela a la nuca, "Don't catch it". 0:12 fondo gris, líneas de mirada y contador "43". 0:22 vuelven de golpe el color y la velocidad.
- **Profesor (NYP8P8fESJE):** 0:12 rótulo "HUMAN MAGIC: 0". 0:26 apagan una bola de fuego con sonido de congelación. 0:35 rótulo "MAGNUS 900 YEARS OF FIRE".
- **Vigilante (I2k4pmuK2es):** 0:03 cerrojos metálicos y aro rojo sobre el juez, "Five bolts. One judge." 0:15 luz blanca en la ventana y vidrios en cámara lenta. 0:35 "NOT GUILTY" en mayúsculas blancas.
- **Más poder (V7LOl7Q1atI):** 0:02 "DAY 1,095" y costillas doradas que se rompen. 0:30 un "10" dorado, destello y el contador vuelve a "DAY 1". 0:44 cartel "WALKING SUPERNOVA / DO NOT APPROACH".
- **Único soldado (l_QqNhLzw7k):** 0:01 zoom desde arriba de la arena a la cara. 0:09 dron con lente rojo, "First blood". 0:57 recuerdo oscuro con bordes gastados.

**Fórmula del principal:** primera frase como orden y con el peligro encima; tiempo congelado y sin color mientras la voz explica el dilema; un solo gráfico propio que mide el peligro; chiste visual mudo; silencio; golpe con vuelta del color; final que repite la primera escena con otro resultado y deja una pregunta. En el principal la voz va a unas 182 palabras por minuto al inicio y 134 al final; en los dos medidos, 134 y 146 de media. El vigilante entregado suena en español, parece doblado: su ritmo no es el del narrador original.

**Los 10 videos de Dropbox:** solo `n02` (profesor) y `n03` (vigilante) son de Niko, comprobado con los títulos en YouTube. Los otros 8 (ropa, amazonas, sauna, crush que copia, regalo de Navidad, dos de "ver todo lo que hace", crush obsesionada) son de otros canales con otro dibujo: se analizan aparte y **no se mezclan en el estilo**. El dueño lo recalcó: "De Niko, acuérdate de eso".

## 4. Qué falta por ver
- El principal, el de "más poder" y el del soldado: no hay archivo, solo lo que vio Gemini. Sus colores y duraciones no están medidos. Si el dueño los sube a su carpeta, se miden.
- Dudas del principal: si la lata golpea a Niko o la esquiva (Gemini se contradice), si lleva subtítulos continuos y el color de las líneas de mirada.
- Audio de los tres anteriores: el principal solo se oyó al inicio y al final; los otros dos, nada.

## 5. Qué falló y qué se aprendió
- **Intento 1 (rama `verticales-sin-resolver`):** usó el estilo viejo. Rechazado. No tomar nada de ahí.
- **Prueba 1, "No parpadees":** la estructura copia la fórmula y pasó la revisión técnica (10,47 s, 1080x1920, 30 fps, −15 LUFS, sin cuadros rotos), pero **el dibujo se ve vectorial y limpio, no hecho a mano como Niko**. Hay que rehacer el acabado: línea, sombras, textura, fondos y secundarios. El dueño la recibió y todavía no ha opinado.
- El plano de la lámpara tenía 4 destellos en medio segundo: se dejó en 2. Más de 3 por segundo puede dañar a personas fotosensibles.
- Nico de espaldas, el ojo gigante y varias poses son dibujos nuevos: el dueño todavía no los ha aprobado.
- **YouTube** no deja descargar desde aquí: pide confirmar que no es un bot. No se esquiva, tampoco con páginas de descarga ni cookies, aunque el dueño dé permiso. `vk bajar` y `vk analizar` con enlaces no sirven; con archivos sí.
- **Gemini** funciona con `GEMINI_API_KEY=puesta-por-el-proxy vk gemini`, pero son unas 20 consultas al día por modelo y a veces da 503. Cambiar de modelo con `KIT_GEMINI_MODEL`. Se contradice en detalles: comprobar siempre con fotogramas o transcripción.
- **Dropbox:** `www.dropbox.com` está permitido, pero los archivos salen de una dirección que cambia en cada pedido (`uc….dl.dropboxusercontent.com`) y hay que pedir permiso para cada una. El dueño puede evitarlo agregando `*.dl.dropboxusercontent.com` en los ajustes de red del entorno.
- **`vk transcribir`** falla aquí (PyAV) y puede llenar el disco bajando un modelo: usar faster-whisper `small` de `/home/user/tools/stt-venv` con el audio como array numpy.
- **Disco:** queda poco (entre 1 y 3 GB). Borrar cuadros y paquetes temporales al terminar.
- **Render:** un navegador por proceso y un cuadro a la vez. Con `--concurrency` mayor que 1 salen mosaicos.

## 6. Dónde está cada cosa
| Qué | Dónde |
|---|---|
| Guías | `videos-geopolitica/analisis/guia_estilo.md`, `guia_audio.md` |
| Medidores | `videos-geopolitica/analisis/*.py` |
| Prueba 1 | `videos-geopolitica/prueba-estilo/` (`DISENO.md`, `src/`, `montar.sh`, `cuadros/hoja_final.jpg`) |
| Comprobar que los personajes no cambian | `node comprobar_personajes.mjs` en `prueba-estilo/` (57 piezas idénticas) |
| Diseño de personajes | `videos-geopolitica/sr01/personaje_nico.py`, `personajes_sr.py` |

**No están en el repo y se pierden si el contenedor se borra:** los videos de referencia y sus fotogramas, las muestras de voz del dueño (`tts/mivoz/sr_*.wav`), los audios y el mp4 de la prueba, y los entornos de voz (`/home/user/tools/`). En una sesión nueva hay que pedirle al dueño el enlace de la carpeta y las muestras de voz.
Don Ramiro habla con edge-tts `es-MX-JorgeNeural` (−14 Hz, −6 %). El narrador se genera con Qwen3-TTS local.

## 7. Siguiente paso
**27 dic 2026:** prueba 3 enviada al dueño, provisional (9,83 s, sin narrador). **ESTILO APROBADO por el dueño el 27 dic 2026:** es la base de los próximos videos verticales. No implica permiso para publicar. Fondos y animación corregidos comparando con fotogramas reales de n02 y n03. Detalles y comandos en `prueba-estilo/DISENO.md`.
**Decidido por el dueño:** los personajes no se cambian (se quedan sus degradados) y la prueba dura de 5 a 10 s; por eso salió "Y te arden los ojos".
**Voz (27 dic):** el dueño mandó su grabación (51 s, con las cinco frases y su permiso para Sin resolver). Se usa la grabación real, sin clonar; no va al repo. El audio de 6:39 del 22 nov coincide con el de Marco y no vale para este canal. Versión final (9,87 s, −14,8 LUFS) hecha, revisada y enviada al dueño; sin publicar.
**Falta:** el video del asesino, que no está en su carpeta: son los mismos 10 videos.
**Flojo:** los personajes son piezas que giran y Niko redibuja cada pose; se nota en P8.
**Gemini:** la clave sirve (va por la cabecera `x-goog-api-key`), pero ese día dio 503 en el modelo principal y 429 (20 al día) en los otros. No se rehizo el análisis con Gemini.
**Dropbox:** la dirección de descarga cambia en cada pedido; guardar la redirección, pedir permiso para ese host exacto y bajar con la misma dirección.
No publicar nada.
**28 dic 2026:** el dueño pidió "Haz el video": versión larga de "No parpadees" en `videos-geopolitica/no-parpadees/` (`GUION.md`, `DISENO.md`, `montar.sh`). 41,6 s, 28 planos, voz del dueño clonada con Qwen3-TTS desde su grabación (permiso para Sin resolver) y "No parpadees" con su voz real. Enviada; **espera su visto bueno para publicar**. Las voces no van al repo.
Herramientas en un contenedor nuevo: no vienen instaladas. Se crean los entornos en `/home/user/tools/` con pip (`qwen-tts==0.1.1`, `edge-tts`, `faster-whisper` con `av<17`), `npm ci` en `remotion/`, y `vk.py` sale de la rama `kit-video`.
Fuera de esta rama sigue pendiente el video diario del terremoto (sr13, rama `videos-geopolitica`): render parado en 6 de 9 escenas, a la espera del sí del dueño.
