# Reglas del proyecto: canal jxseng (YouTube) y Quatoom (Facebook)

Videos animados "¿Qué pasaría si…?" con Xeno, Sofía y compañía. Las respuestas al dueño van en español, cortas y directas.

## Gancho e intro
- Gancho fuerte en los primeros 3 segundos, basado en videos virales de motion graphics.
- Introducción dinámica que deje claro de qué va el video.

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
- `pipeline40.sh`: voces (multivoz narr, pers, unir) → recorte → palabras (faster-whisper) → prep → datos → render Remotion por escena con `--concurrency=1` (con 3 salen frames rotos) → `ensamblar_cartoon.sh` → `qc_video.py`.
- Animación en `remotion/src/index40.jsx`: respiración, parpadeo, énfasis con las palabras y boca sincronizada.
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
- Desde v41: aplicar las reglas de fondos, planos y gancho de este archivo.
- Investigación de canales virales (5 dic 2026, sin terminar): Zetta Data (UCUPsfuWLpBni9GKbAQfdckQ, Colombia, creado el 30 oct 2026), What If Hero (UCAKHpKPS8gcxnRu_sR7Rl7g), Then What? (UC0ff0BE0FwdLOrb1PDzWXSg) y StoryBox Animated (UCTo5eS7vsk-stGqAO6_0bHg).
  - Lo que se vio: "tú" como protagonista y una regla clara al inicio. Contador, reloj o barra de riesgo en pantalla todo el video. Un dato real dentro de la historia ("Eso es real"). Planos de 3 a 5 s (12 a 18 cortes por minuto). 30 a 40 SFX por minuto. Gancho que arranca en plena acción y luego retrocede. Giro final con pregunta a los comentarios.
  - Límites ya gastados ese día: NexLev outliers 5 de 5 (se renueva cada 24 h). vidIQ: quedan unos 12 créditos hasta el 24 dic.
