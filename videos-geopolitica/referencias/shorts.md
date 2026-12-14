# Referencias: Shorts (estilo cutout de cabeza grande, ref. @Zost_AI)

Guía de estilo completa (medidas, colores y tiempos): `../shorts-virales/estilos/FICHA_ESTILO_CUTOUT_ZOST.md`. Este archivo no la repite.
Plantillas Remotion: `../remotion/src/plantillas/` (ver `LEEME.md` ahí). Regla: no copiar la marca de agua, los personajes ni las historias; no subir sus fotogramas al repo.

## Links y qué copiar de cada uno
| Video | Datos (14 dic 2026) | Qué copiar |
|---|---|---|
| [ceuHCv9OVQs](https://www.youtube.com/shorts/ceuHCv9OVQs) Zost (referencia principal) | 879 k vistas, 55 s | Todo el estilo: personaje, encuadre (la cabeza llena el 60–70 % del ancho), fondos cálidos, subtítulos y sticker "DÍA N"; ritmo de un corte cada ~3 s |
| [o2yIbHDpngE](https://www.youtube.com/shorts/o2yIbHDpngE) Zost "Nunca le cuentes nada a tu amigo por WhatsApp" | 28,7 k, 43 s, 3 dic | Tema cotidiano de amistad/chat con exageración absurda; el gancho es una frase que todo el mundo reconoce |
| [Uaosr8xTULg](https://www.youtube.com/shorts/Uaosr8xTULg) Zost "Tu amiga sabe más que el FBI" | 24,9 k, 47 s, 11 dic | Comparación exagerada (amiga = FBI) como gancho en el título y en el primer plano |
| Canal [@Zost_AI/shorts](https://www.youtube.com/@Zost_AI/shorts) (últimos 15) | — | Fórmula del título: "Si cada… / Cuando tu… / Tu amigo que…" + 1 emoji; 40–55 s |

Lo que repiten (sacado de los títulos y de la ficha):
- **Gancho:** situación social cotidiana llevada al extremo, en la primera frase (0–2 s), con zoom de entrada rápido.
- **Ritmo:** unos 16 planos en 55 s; zoom punch o whip pan en cada corte; sacudida en el asombro.
- **Encuadre:** primer plano; la cabeza llena el cuadro y el cuerpo sale por abajo.
- **Ilustración:** cutout 2D, contorno ciruela grueso, piel lila con aerógrafo y fondos detallados con luz cálida y desenfoque de primer plano.
- **Subtítulos:** 1–3 palabras, blancas con borde negro y la clave en amarillo, al 74 % del alto, con pop por palabra.
- **Sonido:** narrador rápido y cercano; SFX de caricatura bajitos en cada corte.
- **No usan:** emojis en el video, barra de progreso ni títulos que rebotan (solo el sticker rebota).

Pendiente (no confirmado): tiempos exactos a 5 fps. Usar `vk gemini --fps 5 https://www.youtube.com/shorts/ceuHCv9OVQs "..."` cuando Gemini responda. yt-dlp pide inicio de sesión para la mayoría de los Shorts del canal.

## Prueba de estilo con fal: 8 ilustraciones (Nano Banana 3 Edit)
- **Costo:** unos US$0,07 por imagen en 2K, así que **unos US$0,56 las 8** (precio aproximado de fal: cobra por tokens). Pedir el sí del dueño antes.
- **Modelo:** `google/nano-banana-3/edit`, `aspect_ratio: "9:16"`, `resolution: "2K"`, `num_images: 1`.
- **Referencia de estilo** (`image_urls`): la portada pública `https://i.ytimg.com/vi/ceuHCv9OVQs/oardefault.jpg`. Si no carga, usar `hqdefault.jpg`.
- **Fondos (1–4):** opacos. **Personajes (5–8):** `"background": "transparent"` y `"output_format": "png"`, para animarlos por capas con el parallax.
- **Después:** pasar cada imagen por `python3 scripts/av/upscale.py IN OUT --modelo anime` y comparar con `vk frame` en los mismos segundos de la referencia.

Bloque de estilo (va al inicio de cada prompt):
```
Match the art style of the reference image exactly, but with an original character and scene. 2D cutout cartoon, vector look.
Thick uniform outline (about 1% of image width), dark plum #1B1020, rounded corners, no thin inner lines.
Soft airbrush gradients, not flat color. Warm directional light (sunset orange #F0A040) or purple night (#3B2A6E).
Saturated warm palette, reds and oranges dominate interiors. Soft vignette, subtle film grain, slight bloom on lights.
No text, no watermark, no logo of the reference channel.
```
Personaje (va en 5–8 después del bloque de estilo):
```
Original character: huge round head (fills 60-70% of frame width in close-up), very pale lilac skin #D9D7EF shading to lavender #A9A6D6
at bottom-right, two solid black vertical oval eyes (no highlight) slightly below head center, no nose, no ears, small oval wine-red mouth #5A0A14,
solid brown hair block #5A3420 covering top 40% of head with 4 scalloped waves on its lower edge,
tall capsule body (55% of head width) in saturated red #D9362B hoodie with a big simple original chest logo, navy #2C3266 band at bottom,
thin stick arms with small dark ball hands.
```
Los 8 prompts (cada uno = bloque de estilo + texto):
1. `Background only, no characters: cozy living room at sunset, big window with night city glow, red sofa, warm lamp, blurred plant in foreground on the left edge. Vertical 9:16.`
2. `Background only, no characters: small kitchen with white tiles, fridge with magnets, warm orange light from a window, blurred chair in foreground right. Vertical 9:16.`
3. `Background only, no characters: teenager bedroom at night, purple window light, desk with glowing phone, posters (no text), blurred bed corner in foreground. Vertical 9:16.`
4. `Background only, no characters: street with balconies at golden hour, warm windows, blurred street lamp in foreground left. Vertical 9:16.`
5. `[Personaje] close-up, front view, neutral face, arms down. Isolated on transparent background, body cut at bottom edge.`
6. `[Personaje] close-up, surprised: mouth open "o", arms raised. Isolated on transparent background, body cut at bottom edge.`
7. `[Personaje] close-up, laughing: eyes closed as arcs, wide smile, one hand on belly. Isolated on transparent background.`
8. `[Personaje] medium shot, looking at a smartphone in one hand, annoyed grimace with white rectangular teeth. Isolated on transparent background.`

Llamada (ejemplo para el 1; repetir con 2–8):
`run_model google/nano-banana-3/edit {"prompt": "<bloque de estilo> <prompt 1>", "image_urls": ["https://i.ytimg.com/vi/ceuHCv9OVQs/oardefault.jpg"], "aspect_ratio": "9:16", "resolution": "2K", "num_images": 1}`
