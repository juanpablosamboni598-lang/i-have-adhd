# Referencias: Sin resolver ("¿Qué pasaría si quedaras encerrado/atrapado…?", supervivencia)

Guía que manda: `../ANALISIS-VIRALES-SIN-RESOLVER.md`. Personajes propios aprobados: Nico, Don Ramiro y Manolo (`../sr01/`). Nada derivado de jxseng.
Plantillas: `../remotion/src/plantillas/` con `canal="sinresolver"`. El sticker "DÍA N" encaja con el formato de días encerrado.

## Virales nuevos de esta semana (búsqueda en YouTube del 14 dic 2026)
| Video | Duración | Qué copiar |
|---|---|---|
| [bVK9-ihC0A4](https://www.youtube.com/watch?v=bVK9-ihC0A4) "¿Qué Pasaría si Te Quedaras Atrapado en el Metro de Madrid…?" | 13:36 | Lugar real y reconocible como encierro (el análisis pide 4 decorados o más en el primer minuto) |
| [ddLDIRTLjA4](https://www.youtube.com/watch?v=ddLDIRTLjA4) "¿Qué pasaría si quedaras ATRAPADO 24 horas en un ascensor…?" | 10:27 | Espacio mínimo y reloj (24 horas): tensión con pocos decorados |
| [eswM4JbxVoQ](https://www.youtube.com/watch?v=eswM4JbxVoQ) "30 Días de Guardia en un Puesto de Control Durante un Apocalipsis Zombi" | 13:24 | Diario por días (DÍA 1 → DÍA 30) con escaladas |
| [UxnNhy9imI4](https://www.youtube.com/watch?v=UxnNhy9imI4) Your Other Life "¿Qué pasaría si vivieras dentro de una turbina eólica durante 10 años?" (47 k) | 32:04 | Lugar insólito y una cifra larga (10 años) |
| [DcGEDMzBwIU](https://www.youtube.com/watch?v=DcGEDMzBwIU) "How to Survive 30 Days in an Airport Zombie Apocalypse" | 10:25 | El mismo tema que sr01–sr03 (aeropuerto); comparar el ritmo |

Ya analizados antes (en `ANALISIS-VIRALES-SIN-RESOLVER.md`): "Trapped In Walmart After Closing 1 Year" (5,2 M) y "1 Year Trapped in a Billionaire's Underwater Bunker" (410 k), los dos sin confirmar.

Lo que repiten: un lugar concreto, una duración en el título (24 horas, 30 días, 1 año), un diario por días y un problema nuevo en cada etapa.

## Prueba de estilo con fal: 8 ilustraciones (Nano Banana 3 Edit)
- **Costo:** unos US$0,07 por imagen, así que **unos US$0,56 las 8** (aproximado). Pedir el sí antes.
- **Modelo:** `google/nano-banana-3/edit`, `aspect_ratio: "16:9"` (o `"9:16"` para Shorts), `resolution: "2K"`.
- **Referencia** (`image_urls`): `videos-geopolitica/sr01/nico_preview.png` y `sr01/guardia_maniqui_preview.png`; súbelas antes con `upload_file` de fal.

Bloque de estilo:
```
Same character design and outline style as the reference images (Nico with the question-mark curl, the guard). Original scenes.
Colorful cartoon 2.5D look, flat vector cutout characters with dark outline, detailed sets, dramatic but warm lighting,
moody rim light, light film grain, vignette. No text, no watermark.
```
Los 8 prompts:
1. `Background only: empty shopping mall after closing, night, emergency lights, escalator, long shadows.`
2. `Background only: underground metro station at night, flickering lights, empty platform.`
3. `Background only: stuck elevator interior, red emergency light, buttons panel.`
4. `Background only: airport terminal at dawn, empty seats, big windows with planes.`
5. `Nico from the reference, exhausted, sitting on the floor, transparent background.`
6. `Nico from the reference, scared, flashlight in hand, transparent background.`
7. `The guard from the reference, suspicious look, flashlight, transparent background.`
8. `Nico celebrating with a makeshift bed made of cardboard, transparent background.`
