---
name: minecraft-video
description: Hacer un Short vertical estilo Minecraft viral (muñecos 2D de trazo negro sobre mundo 3D de bloques, diálogo rápido, subtítulos por palabras, chiste con una mecánica del juego) con historia y personajes propios. Úsala cuando pidan un video, Short, historia, drama o reto de Minecraft.
---
# Video de Minecraft viral

Formato medido en 5 Shorts de 12 a 37 M de vistas, **todos de BlobbyClips**: es el patrón de ese canal, no de todo Minecraft. Datos: `videos-geopolitica/shorts-virales/REFERENCIAS_JUEGOS_2026-12-23.md`.
Ejemplo completo: `m01` ("Monstruos cuando tienes cama"). Copia el formato; **nunca** personajes, texturas del juego, clips, audios ni voces de otros.

## Patrón viral
- **Duración:** 16–25 s. **Cortes:** 11–17 planos (uno cada 1,2–1,8 s).
- **Tema:** una mecánica del juego que todos conocen, vista con lógica humana (dormir salta la noche → los monstruos pierden su turno).
- **Diálogo actuado de 2 o 3 personajes, sin narrador.** Frases de 2 a 6 palabras.
- **Título:** franja blanca arriba con "[Algo de Minecraft] cuando…:" (también vale "ahora:" / "antes:").
- **Remate:** la mecánica gana. Si se puede, la última frase enlaza con la primera.

## Estructura (22–27 s)
| Tiempo | Qué pasa |
| --- | --- |
| 0–2 s | Un personaje entra gritando lo que quiere |
| 2–9 s | Se ilusiona; chiste pequeño y tierno |
| 9–14 s | La mecánica lo arruina en un segundo |
| 14–18 s | Tristeza exagerada con un dato absurdo ("van 47 noches") |
| 18–22 s | Segunda oportunidad: euforia |
| 22–27 s | Giro en contra y salida cobarde que reinicia la historia |

## Estilo visual exacto
- 1080x1920. Franja blanca de y = 0 a 384 (20 %), título negro Liberation Sans Bold de 61 px.
- **Fondo:** mundo 3D de bloques con texturas propias de 16 px, sin luces ni sombras; desenfocado en primeros planos. Horas: `tarde`, `noche`, `dia`.
- **Muñecos 2D:** contorno negro parejo de 11 px, cabeza grande, cuerpo de un color, extremidades de línea. Se mueven **a 12 cuadros por segundo**.
- Un rasgo propio por personaje: Zombi oficinista con corbata, Hueso con corbatín, Palito naranja con tres pelos.
- **Subtítulos:** 1–3 palabras en y ≈ 505, 80 px, blanco o color del personaje con borde negro de 17 px. Los gritos, en MAYÚSCULAS y a 92 px.
- Cámara fija por plano, zoom de 1–3 %; temblor y líneas de velocidad solo en gritos.

## Sonido
- Voces inventadas con `voz_disenada.py`, una descripción por personaje y una emoción por línea.
- La boca sigue el volumen real de la voz (lo calcula `tiempos_minecraft.py`).
- Música muy baja (−24 a −28 dB) que cambia con la emoción; silencio en el chiste tierno. Efectos bajitos (−13 a −24 dB), sin tapar la voz.

## Versión Blender (la más fiel; pedida por el dueño)
Ejemplo: `m02`. Tabla segundo a segundo contra la referencia: `videos-geopolitica/shorts-virales/TABLAS_M02_R02.md`.
- Código: `videos-geopolitica/blender/juegos/` (`base.py`, `minecraft.py` con los personajes, `m02.py` con los planos). Python con `bpy`, `pillow` y `numpy` en un venv.
- Orden: voces con Qwen → `<v>_tiempos.json` → 3 fotogramas junto a la referencia y OK del dueño → `lanza.sh <v> <cuadros> <voces> <python>` → `herramientas/montar_blender.py <v> <cuadros> <voces> <salida>`.
- Cycles con 4 muestras y limpieza de ruido se ve casi como con 16. EEVEE no arranca en este entorno.
- Revisa primero cada plano a baja resolución con pocos cuadros. Para corregir un plano, borra solo su carpeta de cuadros y relanza.
- Look: cuerpos de bloques con textura de tela por píxeles, ojos grandes con brillo, fondo desenfocado, luz suave de interior y un solo color de "peligro" que brilla.
- Encuadre: la cara ocupa cerca de medio cuadro. Si hay dos personajes, abre la lente hasta que ninguna cabeza toque el borde.

## Paso a paso
Todo desde `videos-geopolitica/`. `ID` = m02, m03…; `T` = carpeta temporal fuera del repo.
1. **Historia:** mecánica + deseo del personaje + cómo la mecánica se lo quita. Unas 45–65 palabras en total.
2. **Guion:** copia `shorts-virales/m01/guion.json` y `voces.json`. `lineas` lleva id, personaje, texto y emoción; `planos` lleva `[plano, línea o null, silencio antes, silencio después]`.
3. **Voces:** `python shorts-virales/herramientas/voz_disenada.py <voces> <guion> T/voz/tomas 2` (venv con `qwen-tts` y torch CPU). Verifica con Whisper que se entienda cada toma y anota la elegida en `tomas`.
4. **Tiempos y boca:** `python3 shorts-virales/herramientas/tiempos_minecraft.py shorts-virales/ID T/voz/tomas remotion/src/juegos/m02_tiempos.json`.
5. **Escenas:** copia `remotion/src/juegos/M01.jsx` a `M02.jsx`; hay una función por plano. El motor es `mine2d.jsx`: `pradera()`, `cuarto()` y el muñeco `M2` (pies en `x, y`; manos relativas al hombro).
6. **Mezcla:** copia `m01/sonidos.json` y corre `python3 shorts-virales/herramientas/audio_juegos.py shorts-virales/ID <tiempos.json> T/voz/tomas T/audio.wav`.
7. **Compilar:** en `remotion/`, `npx remotion bundle src/juegos/M02.jsx --out-dir=T/b`.
8. **Fotos de cada plano** y míralas todas: `NODE_PATH=$(npm root -g) node shorts-virales/herramientas/render_rapido.cjs T/b M02 T/f fotos=0.9,2.9,… 4`
9. **Render:** `… render_rapido.cjs T/b M02 T/m02.mp4 T/audio.wav 4` (unos 2 min).
10. **Comparar** con las miniaturas públicas (`https://i.ytimg.com/vi/<id>/maxres1.jpg`, `2`, `3` = 25, 50 y 75 %) en los mismos momentos. Si no se parecen, corrige. Esas imágenes no se suben al repo.

## Lista antes de entregar
- [ ] Quien juega Minecraft reconoce la mecánica; quien no, entiende el chiste.
- [ ] 16–27 s, 11 planos o más, sin silencios de más de 0,6 s salvo a propósito.
- [ ] Voz clara: Whisper entiende cada línea y cada personaje suena distinto.
- [ ] Subtítulo igual a lo que se dice, de 1–3 palabras, sin tapar caras.
- [ ] La boca se mueve solo cuando el personaje habla.
- [ ] Cielo visible y personajes grandes; nada importante en los bordes.
- [ ] El final enlaza con el inicio o remata con la mecánica.
- [ ] Personajes, texturas, voces y música propios. Sin sangre.
- [ ] 1080x1920, 30 fps, −14 LUFS, "sin dibujo 3D: 0" en el render.
- [ ] Comparado con los virales al 25, 50 y 75 %.
- [ ] No se publica ni se programa sin permiso del dueño.
