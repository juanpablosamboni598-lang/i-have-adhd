---
name: video
description: Ver, escuchar, analizar, bajar y editar videos con FFmpeg, Whisper, OCR, Gemini y yt-dlp mediante el comando vk. Úsala para cualquier pedido sobre un video o audio — analizar referencias, transcribir, encontrar un momento, quitar silencios, subtitular, pasar a 9:16 o 16:9, miniaturas, bajar de YouTube/TikTok/Instagram o recrear la edición de otro video.
---

# Kit audiovisual (`vk`)

Claude no ve video ni oye audio de forma nativa. Este kit lo convierte en cosas que sí puede leer:
fotogramas (imágenes), transcripciones con tiempos y mediciones exactas. Gemini cubre movimiento + sonido.

Ruta: `python3 ~/.claude/skills/video/vk.py` (o `vk` si existe el enlace). Si algo falla: `vk doctor`.

## Recetas según el pedido

| Pedido | Hacer |
|---|---|
| "Analiza este video completo" | `vk analizar VIDEO_o_URL` → leer `reporte.md` → **mirar TODAS las hojas con Read** → si importa movimiento/sonido: `vk gemini VIDEO "describe escena por escena con MM:SS: acciones, cámara, transiciones, texto, música, SFX"` |
| "Escucha todo lo que dicen" | `vk transcribir VIDEO` (local) o `--groq` (rápido, si hay GROQ_API_KEY) → `.palabras.json`, `.srt`, `.ass` |
| "Qué pasa en cada escena" | `vk escenas` + `vk hoja` + Read; para detalle `vk frame VIDEO t1 t2…` |
| "Momento exacto donde…" | texto en pantalla → `vk ocr`; palabra dicha → buscar en `.palabras.json`; acción visual → `vk gemini` para el rango y luego `vk frame` cada 0.1 s alrededor para fijar el fotograma |
| "Recrea la estructura de edición" | `vk analizar` + `vk gemini` → tabla: tiempo, duración de toma, tipo de plano/transición, texto, SFX (golpes de `vk audio`), música (BPM/beats) → plan de edición con los mismos ritmos |
| "Elimina las partes innecesarias" | `vk quitar-silencios VIDEO SALIDA`; muletillas/repeticiones: usar `.palabras.json` y cortar con FFmpeg trim/concat |
| Subtítulos | `vk transcribir` genera `.ass` karaoke centrado → `vk subtitular VIDEO X.ass SALIDA` |
| Formatos | `vk vertical` (9:16, fondo desenfocado o `--modo crop`), `vk horizontal` (16:9) |
| YouTube/TikTok/IG | `vk bajar URL` (`--audio` solo audio). Si YouTube bloquea la nube: `vk gemini URL "…"` analiza sin bajar |
| Miniatura | `vk frame` del mejor momento + FFmpeg drawtext grande con borde |

Zoom, velocidad, transiciones, música con ducking, logos y SFX: FFmpeg directo (ver ejemplos probados en `autoprueba.py`: zoompan, setpts/atempo, xfade/acrossfade, overlay, amix, sidechaincompress, loudnorm).

## Reglas de Juan (obligatorias)
- Vertical: **nada pegado a los bordes**; todo lo importante centrado (entre más centrado, mejor).
- SFX bajos: 15% menos que el mix anterior.
- Revisar el resultado antes de entregar: `vk hoja SALIDA` + Read, y `ffprobe`. Nunca decir que algo funciona sin verlo.
- NexLev / vidIQ cuestan créditos: solo de respaldo y avisando antes. Gemini gratis: Google puede usar lo enviado → no subir videos de clientes sin permiso.

## Límites honestos
- Mis ojos ven muestras (hojas), no los 30 fps; los algoritmos (escenas, OCR, silencios) sí recorren cada fotograma.
- No identifico personas reales por su cara ni la canción exacta. Separar voces es aproximado (Gemini).
- YouTube suele bloquear IPs de nube; Instagram exige cookies (`~/.config/kit-video/cookies.txt`, cuenta secundaria).
- Sin GPU: Whisper `large-v3-turbo` en CPU tarda; para videos largos usar `--groq` o `--modelo small`.

## Verificar el kit
`vk doctor --completo` (herramientas, claves, red, YouTube, TikTok, Whisper, Gemini) y
`python3 ~/.claude/skills/video/autoprueba.py /tmp/autoprueba` (15 pruebas de edición/análisis).
