---
name: roblox-video
description: Hacer un Short vertical estilo Roblox viral (título "POV", hermanos y mamá en 3D, caras de meme, sin diálogo, final absurdo) con historia y personajes propios. Úsala cuando pidan un video, Short, historia, drama o reto de Roblox.
---
# Video de Roblox viral

Formato medido en 5 Shorts de 70 a 176 M de vistas. Datos y fuentes: `videos-geopolitica/shorts-virales/REFERENCIAS_JUEGOS_2026-12-23.md`.
Ejemplo completo: `r01` ("Mamá te dejó cuidando su planta"). Copia el formato; **nunca** personajes, clips, audios, voces ni caras de memes de otros.

## Patrón viral
- **Duración:** 39–44 s. **Cortes:** normalmente 22–33 planos (uno cada 1,2–1,8 s); el más visto usa unos 14.
- **Tema:** un apuro de familia o amigos que todos han vivido, llevado al absurdo. Se entiende sin idioma.
- **Título fijo todo el video:** "POV: " + la situación, en 2 líneas y con 💀 o 😭.
- **Sin diálogo ni narrador:** gruñidos, risitas, gritos y efectos. Sin subtítulos.
- **Reparto fijo:** hermano mayor, hermana menor (mide la mitad) y mamá, cada uno con su color.

## Estructura (41 s)
| Tiempo | Qué pasa |
| --- | --- |
| 0–3 s | La situación ya está pasando. Cara enorme cerca del lente en el cuadro 1 |
| 3–9 s | Juegan y lo arruinan |
| 9–12 s | Tres planos seguidos de caras de horror |
| 12–18 s | Arreglo ridículo que empeora todo |
| 18–24 s | Llega la autoridad; plan peor todavía |
| 24–34 s | Tensión: casi los descubren (oler, regar, aguantar el estornudo) |
| 34–39 s | Los descubren: furia, objeto amenazante |
| 39–41 s | Final desproporcionado (explosión) y corte seco, sin despedida |

## Estilo visual exacto
- Lienzo 1080x1920 negro; ventana de video de y = 270 a 1710. Título blanco de 62 px (Montserrat 800) en y ≈ 92–244.
- 3D brillante y saturado: pared turquesa con rayas blancas, alfombra naranja, sofá amarillo. Colores planos por personaje.
- Cabeza de cubo redondeado, pelo en mechones con brillo, manos con dedos, ropa con pliegues.
- **Caras de tinta negra** en 2D sobre la cabeza; cambian de golpe, sin transición: `calma angel beso horror shock malvado sospecha furia orgullo silba aguanta estornudo`.
- Cámara gran angular (54–70°), baja y cerca, con empuje suave. Temblor solo en golpes. Corte seco siempre.
- Marca `@jxseng` semitransparente, centrada y abajo.

## Sonido
- Un efecto por acción, exacto en el corte. Aquí los efectos son protagonistas: picos de −4 a −16 dB.
- Voces inventadas con `voz_disenada.py`: sílabas y gritos cortos, nunca frases.
- Música cómica baja (−17 a −25 dB) que **se calla** en el accidente, en la entrada de la autoridad y en la explosión.

## Versión Blender (la más fiel; pedida por el dueño)
Ejemplo: `r02`. Tabla segundo a segundo contra la referencia: `videos-geopolitica/shorts-virales/TABLAS_M02_R02.md`.
- Código: `videos-geopolitica/blender/juegos/` (`base.py`, `roblox.py` con los personajes, `r02.py` con los planos). Python con `bpy`, `pillow` y `numpy` en un venv.
- Orden: voces con Qwen → `<v>_tiempos.json` → 3 fotogramas junto a la referencia y OK del dueño → `lanza.sh <v> <cuadros> <voces> <python>` → `herramientas/montar_blender.py <v> <cuadros> <voces> <salida>`.
- Cycles con 4 muestras y limpieza de ruido se ve casi como con 16. EEVEE no arranca en este entorno.
- Revisa primero cada plano a baja resolución con pocos cuadros. Para corregir un plano, borra solo su carpeta de cuadros y relanza.
- Look: muñecos lisos de Roblox, cuarto claro, cámara a la altura del personaje y cara de susto muy grande. Sin música, como la referencia. Sin subir contraste: endurece la alfombra.

## Paso a paso
Todo desde `videos-geopolitica/`. `ID` = r02, r03…; `T` = carpeta temporal fuera del repo.
1. **Historia:** una frase "POV: …" y 28–32 planos con acción, cara y sonido. Comprueba que se entiende sin sonido.
2. **Escenas:** copia `remotion/src/juegos/R01.jsx` a `R02.jsx`. Cada plano es `(l, t, d) => ({ cam, el, ov })`. El motor es `roblox3d.jsx`.
   - Brazos y piernas: solo di dónde van la mano (`mI`, `mD`) y el pie (`pI`, `pD`).
   - Altura del centro de la cabeza: adulto 2,0; niña (esc 0,72) 1,5. Apunta la cámara ahí para no cortar cabezas.
3. **Tiempos:** `r02_tiempos.json` = `{dur, planos: [segundo de inicio de cada plano]}`.
4. **Voces:** copia `r01/gestos.json` y `r01/gritos.json`; luego
   `python shorts-virales/herramientas/voz_disenada.py <gestos> <gritos> T/voz 1` (venv con `qwen-tts` y torch CPU; ~15 s por grito).
5. **Mezcla:** copia `r01/sonidos.json` y corre `python3 shorts-virales/herramientas/audio_juegos.py shorts-virales/ID <tiempos.json> T/voz T/audio.wav`.
6. **Compilar:** en `remotion/`, `npx remotion bundle src/juegos/R02.jsx --out-dir=T/b`.
7. **Fotos de cada plano** (segundos) y míralas todas:
   `NODE_PATH=$(npm root -g) node shorts-virales/herramientas/render_rapido.cjs T/b R02 T/f fotos=0.9,2.2,… 4`
8. **Render:** `… render_rapido.cjs T/b R02 T/r02.mp4 T/audio.wav 4` (unos minutos; reanuda si se corta). No uses `remotion render`: redibuja el 3D ~10 veces por cuadro.
9. **Comparar** con las miniaturas públicas de los virales (`https://i.ytimg.com/vi/<id>/maxres1.jpg`, `2`, `3` = 25, 50 y 75 %) contra los mismos momentos del nuestro. Si no se parecen, corrige. Esas imágenes no se suben al repo.

## Lista antes de entregar
- [ ] La situación se entiende en 3 s y sin sonido.
- [ ] 38–45 s, 22 planos o más, ninguno pasa de 2 s sin acción nueva.
- [ ] Ninguna cabeza cortada sin querer; lo importante, centrado.
- [ ] 6 caras distintas o más, y 3 primerísimos planos o más.
- [ ] Cada golpe suena en su cuadro; la música se calla antes del accidente y del final.
- [ ] Ninguna palabra entendible, ni subtítulos.
- [ ] Final desproporcionado y corte seco.
- [ ] Personajes, dibujos, voces y música propios. Nada sexual ni sangre.
- [ ] 1080x1920, 30 fps, −14 LUFS, "sin dibujo 3D: 0" en el render.
- [ ] Comparado con los virales al 25, 50 y 75 %.
- [ ] No se publica ni se programa sin permiso del dueño.
