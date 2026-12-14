# Plantillas Remotion (todas probadas a 1080x1920 y 60 fps)
| Archivo | Qué hace |
|---|---|
| `Subtitulos.jsx` | Palabra por palabra en bloques de 1–3 palabras, blancas con borde oscuro, `clave: true` en amarillo y pop por palabra. Recibe el JSON de Whisper (`datos.py`). |
| `Planos.jsx` | Planos con transición de entrada (`zoomPunch`, `whipPan` con desenfoque de movimiento, `lineas`, `corte`, `fundido`) y un SFX en cada corte (`SFX_CORTE`, volumen 0.3). |
| `Camara.jsx` | Deriva lenta (push-in), sacudidas (`sacudidas=[{seg, fuerza}]`) y tilt. Deja un 5 % de margen para que no se vean los bordes. |
| `Parallax.jsx` | Capas fondo / personaje / primer plano a distinta profundidad, con desenfoque del primer plano. |
| `PasoColor.jsx` | Saturación, contraste, calidez, bloom, viñeta y grano animado, según `estilos.js`. |
| `CalendarioSticker.jsx` | Sticker rojo "DÍA N" que rebota al cambiar de día (solo para los Shorts estilo Zost). |
| `estilos.js` | Colores y medidas por canal (`shorts`, `jxseng`, `sinresolver`). |
| `Demo.jsx` + `index.jsx` | Demo de 7 s con capas de prueba hechas con código. |

Render de la demo:
`npx remotion render src/plantillas/index.jsx DemoPlantillas ../demo.mov --codec=prores --prores-profile=hq --concurrency=1 --browser-executable=/opt/pw-browsers/chromium`
y luego `../../scripts/av/render_shorts.sh ../demo.mov ../demo.mp4`, que exporta en H.264 a 60 fps y -14 LUFS.

Los SFX salen de `public/sfx-cc0`, un enlace a `assets/sfx` en la raíz del repo, con sonidos CC0.
Concurrency 1: con más, Chrome mezcla cuadros (ver CLAUDE.md del canal).
