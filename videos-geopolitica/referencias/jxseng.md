# Referencias: jxseng ("¿Qué pasaría si…?" con tu crush, estilo 2.5D del motor v42+)

Guías que mandan (no se repiten aquí): `../ANALISIS-VIRALES.md` (virales y qué cambiar) y `../GUIA_ANIMACION.md` (estilo aprobado por el dueño).
Formato: largos de 16:9 (10–12 min) más Shorts. Las plantillas (`../remotion/src/plantillas/`) funcionan en 1080x1920 y en 1920x1080: usar `canal="jxseng"`.

## Virales nuevos de esta semana (búsqueda en YouTube del 14 dic 2026, filtro "esta semana")
| Video | Vistas / duración | Qué copiar |
|---|---|---|
| [D7vcPhtebDM](https://www.youtube.com/watch?v=D7vcPhtebDM) BramiVerso "¿Qué pasaría si tu crush fuera FRÍA con todos... menos contigo?" | 63 k / 14:47 | Premisa de exclusividad ("menos contigo"): sube la tensión romántica sin poderes |
| [ZFHkGKmvooA](https://www.youtube.com/watch?v=ZFHkGKmvooA) Ojalandia "...Crush Sat on Your Lap for 9 Hours?" | 69 k / 10:15 | Número concreto en el título (9 horas) y una situación física incómoda |
| [DWGFxvooK0o](https://www.youtube.com/watch?v=DWGFxvooK0o) SantiVerso "¿Qué pasaría si tu CRUSH se MUDARA a tu CASA?" | 43 k / 22:23 | Convivencia forzada: muchos decorados de casa, que el motor ya tiene |
| [kd19vsE-4cA](https://www.youtube.com/watch?v=kd19vsE-4cA) Sipher So "¿Qué Pasaría si te Esposaran a tu Crush por 7 Días?" | 33 k / 14:52 | Cuenta de días ("7 días"), igual que el sticker DÍA N |
| [vfAHO6LwIlc](https://www.youtube.com/watch?v=vfAHO6LwIlc) Kokishin "¿Qué pasaría si fueras el más fuerte pero fingieras ser débil?" | 153 k / 17:56 | Poder oculto más secreto: combinar con crush, como pide el análisis (crush + poder) |
| [kxKKlCtuEwI](https://www.youtube.com/watch?v=kxKKlCtuEwI) Y Si Fuera Yo "¿Y si aparecieras junto a tu crush cada vez que piensa en ti? (30 días)" | 45 k / 13:34 | Regla mágica sencilla, cuenta de 30 días y escaladas |

Lo que repiten:
- Título "¿Qué pasaría si…" con crush, en MAYÚSCULAS parciales y con un número (horas o días).
- Convivencia o encierro forzado; escaladas cada pocos minutos.

Las vistas son las de la búsqueda (datos de una sola vez); no se vieron los videos.

## Prueba de estilo con fal: 8 ilustraciones (Nano Banana 3 Edit)
Objetivo: ver si las ilustraciones generadas mejoran los fondos 2.5D del motor sin cambiar a los personajes, que el dueño ya aprobó (la ropa no se cambia).
- **Costo:** unos US$0,07 por imagen, así que **unos US$0,56 las 8** (aproximado). Pedir el sí antes.
- **Modelo:** `google/nano-banana-3/edit`, `aspect_ratio: "16:9"` para largos o `"9:16"` para Shorts, `resolution: "2K"`.
- **Referencia** (`image_urls`): `videos-geopolitica/v44/v44_referencia_personajes.png`; súbela antes con `upload_file` de fal.

Bloque de estilo:
```
Match the exact character design, colors and outline style of the reference sheet (same characters, same clothes).
Colorful cartoon 2.5D look: flat 2D vector cutout characters with dark outline, standing in a softly lit 3D-feeling set.
Saturated gradients, key light plus colored rim light, soft shadows, light film grain, subtle vignette. No text, no watermark.
```
Los 8 prompts:
1. `Background only: teenage bedroom at night, neon cyan rim light from window, desk with lamp, posters without text.`
2. `Background only: school hallway with lockers, warm afternoon light, depth of field.`
3. `Background only: kitchen of a family house, morning light, fridge, table with breakfast.`
4. `Background only: rooftop at sunset with city skyline, warm orange and pink sky.`
5. `Xeno (protagonist from the reference) standing, front view, nervous smile, transparent background.`
6. `Xeno looking at his phone, shocked, transparent background.`
7. `The girl character from the reference, arms crossed, cold expression but slight smile, transparent background.`
8. `Xeno and the girl side by side on a sofa, awkward distance, transparent background.`

## Carpeta de referencias en Dropbox (19 dic 2026)
- https://www.dropbox.com/scl/fo/zalvebx344yakt27u7t2x/AOgt34BgzKUbfK7BOrG7juM?rlkey=ott1dqs29yl3ihqm9tkhs08zs&st=gilc0oe2&dl=0
- Capturas que mandó el dueño junto al link: pareja crush (chico de lentes y gorro + chica de pelo negro largo y moño rojo) en episodios navideños: piscina de invierno con regalo "VALE", Santa en el sofá con pudín y vestido rojo, y los dos de duendes en el mostrador "ENVOLVEMOS TU REGALO".
- Guía de estilo sacada de estos videos: `../STYLE_GUIDE.md` (complementa `../estilo-nuevo/FICHA_ESTILO_REFERENCIA.md`).
