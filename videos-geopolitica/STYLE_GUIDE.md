# STYLE_GUIDE: estilo "¿Qué pasaría si… tu crush?" (Navidad)

Fuente: los 8 videos de la carpeta de Dropbox (guardada en `referencias/jxseng.md`). Lo medido viene de "¿Qué PASARÍA si tu CRUSH te diera el REGALO de Navidad más INESPERADO?" (16:44, 1280×720, 30 fps) y lo visto, de sus hojas de contacto. **Medido** = sale de ffmpeg o de un análisis de píxeles. **Visto** = mirado en los cuadros. **Estimado** = no se puede medir sin escucharlo o sin el archivo original.

> Regla: copiamos el **estilo** (dibujo, cámara, ritmo, textos, sonido), no a los **personajes de ese canal**. Los personajes son los nuestros (Xeno, Sofía y compañía), dibujados con la misma construcción.
>
> **Ya existen fichas aprobadas de esta misma referencia** (MasterBlox, Navidad): `estilo-nuevo/FICHA_ESTILO_REFERENCIA.md` (dibujo y colores) y `estilo-nuevo/FICHA_MOVIMIENTO.md` (movimiento). **Si algo choca, mandan esas fichas.** Esta guía agrega lo que les faltaba: estadística de cortes del video completo, los 6 tipos de texto, las transiciones (rebobinar), el sonido por acción y la adaptación a 9:16.

## 1. Formato
- Las referencias son 16:9. **El dueño pidió (19 dic) video largo de 8–10 min, sin Shorts: 16:9, 1920×1080, 60 fps (motor N4)**, todo lo importante centrado y nada en los bordes. Lo de 9:16 de abajo queda solo para si algún día se hacen Shorts.
- Zona segura: lo importante va entre y=290 y y=1630 y entre x=90 y x=990. Los textos fijos van a ≥ 200 px de arriba y de abajo.
- Adaptación: el plano de dos personajes pasa de "lado a lado" a "un personaje más grande delante y el otro detrás", o se resuelve con un corte entre los dos. Los planos de un personaje (lo más común) quedan casi iguales.

## 2. Paleta (HEX, medida)
| Uso | HEX |
|---|---|
| Piel / cara | `#FDFBF9`, sombra `#E4D9DA` (ficha; en la piscina se ve más fría por la luz azul) |
| Rubor (difuso, sin borde) | `#FF9DB4` al 70 % (ficha) |
| Contorno de personajes | `#5A4446` café oscuro (ficha; mi muestra en la escena azul salió contaminada por el pelo) |
| Halo de recorte (sticker) | `#FFF1E8` y brillo `#FFE3D6` (ficha) |
| Iris violeta / brillo | `#6B5AA8` / `#FFFFFF` |
| Pelo negro (con brillo azulado) | `#1E1E2A`, brillo `#5A6680` |
| Rojo navideño (gorro, moños, vestido) | `#D7262E`, sombra `#9E1A22` |
| Verde suéter | `#2E8B4E`, sombra `#1F6A3A` |
| Dorado (moños, medallas) | `#F2C230`, sombra `#C8961E` |
| Escena de piscina (noche) | `#2A7C97`, `#419DB1`, `#52AFBE`, `#D9F3F6`, cielo `#2B3352` |
| Escena de cabaña o sala (cálida) | `#56251B`, `#824F4E`, `#7D2622`, `#D69EA9`, sombras `#260F15` |
| Textos: etiqueta de lugar | fondo `#1C2238` al 85 %, letra `#FFFFFF` |
| Textos: señalador | fondo `#FFD43B`, borde y letra `#111111` |
| Textos: lista numerada | tabla `#7A4A2A`, círculo `#E8541E`, letra `#FFFFFF` |
| Textos: palabra de impacto ("¡NO!") | `#F2506E` (rosa coral) con borde oscuro grueso `#2B1B24` (corregido en la prueba lado a lado) |

## 3. Líneas (medidas en un zoom de la cara)
- Contorno de personajes: 2,5–3 px a 720p → **4–5 px a 1080×1920** (×1,5). Gris muy oscuro, no negro puro, con las puntas redondeadas.
- Rasgos interiores (pestañas, boca, nariz): un poco más finos, unos 3 px a 1080. La nariz es una curva gris clara sin contorno.
- **Halo blanco de recorte** alrededor de todo el personaje: unos 6 px a 1080 más un brillo suave de 10 px (parecen stickers).
- Los fondos tienen contornos más finos (unos 2 px), menos contraste y un leve desenfoque frente al personaje.

## 4. Construcción de los personajes (visto)
- **Chibi:** la cabeza ocupa un 40 % de la altura total. La cara es un círculo casi perfecto y blanco, con la mandíbula apenas plana.
- **Cuerpo:** un tronco rectangular redondeado, brazos como tubos con manos de 4 dedos (enguantadas, blancas) y piernas cortas con zapatos ovalados.
- **Ojos de él:** pequeños, de puntito o de línea, a veces detrás de lentes redondos grandes. **Ojos de ella:** grandes, con iris de color, dos brillos, 3 pestañas por lado y una ceja fina.
- **Expresiones:** boca abierta en "D" con lengua rosa, ojos cerrados "^ ^", gota de sudor azul, rubor siempre visible, ojos de corazón o de espiral en los clímax.
- **Sombreado:** degradado suave en la ropa (no cel shading duro) y un brillo especular en el pelo.
- **Ropa:** cambia por escena (suéter feo navideño, traje de baño, vestido rojo, disfraz de duende o de Santa), pero el peinado y el accesorio fijo se mantienen.
- **Personajes secundarios** (familia, abuela, rival): la misma construcción con otra altura y otro peinado. El rival es más corpulento y tiene ojos verdes.

## 5. Animación (visto y estimado)
- Es animación de recortes (cut-out o rig 2D, no cuadro por cuadro): las piezas rotan sobre pivotes (cabeza, brazos) y la cabeza se cambia entera por expresión.
- **Respiración:** escala Y de 1,00 a 1,015 en un ciclo de unos 2 s, `easeInOutSine`.
- **Gestos:** brazos de 0 a 25–40° en 6–8 cuadros con `easeOutBack` (rebota un poco). Vuelven en 10 cuadros con `easeInOutQuad`.
- **Cambio de expresión:** corte seco de la cabeza más un "pop" de escala 1,00 → 1,06 → 1,00 en 4 cuadros.
- **Sustos:** sacudida lateral de ±6 px a 12 Hz durante 8–10 cuadros y líneas de temblor "(( ))" junto al cuerpo.
- **Parpadeo:** cada 2,5–4 s, en 3 cuadros.
- **Partículas** siempre activas: nieve que cae despacio, destellos y corazones flotando en los momentos románticos.

## 6. Cámara (visto)
- Cada plano tiene un **empuje lento**: escala de 1,00 a 1,04–1,06 a lo largo del plano, en línea casi recta (`linear` o `easeOutSine`).
- **Punch-in por corte:** el mismo encuadre salta de plano general a plano medio o primer plano, sin transición (por ejemplo, el corte en 2,37 s).
- Hay paneos laterales cortos al presentar a un segundo personaje (unos 0,6 s, `easeInOutCubic`).
- **Sacudida de cámara** en los golpes cómicos: ±8 px, 6 cuadros, que se apaga sola.
- No hay rotaciones de cámara ni 3D.

## 7. Duración de los planos (medido: 408 cortes en 16:44)
- Media **2,45 s**, mediana **2,07 s**, el 10 % más corto **0,77 s** y el 10 % más largo **4,53 s**.
- En las ráfagas cómicas hay cortes cada 0,15–0,3 s (por ejemplo, de 54,4 a 55,6 s: el efecto "rebobinando").

## 8. Transiciones (visto)
- Casi todo es **corte seco**.
- Hay **saltos de lugar** con la etiqueta de lugar más un fundido corto (unos 6 cuadros) en el primer plano general.
- Efecto **"◄◄ REBOBINANDO"**: líneas VHS horizontales, lavado azul, cortes muy rápidos hacia atrás y la etiqueta arriba a la izquierda.
- Los **flashbacks y planos de fantasía** llevan un velo más claro y desenfoque en los bordes.

## 9. Texto en pantalla (no hay subtítulos corridos)
Las referencias **no tienen subtítulos palabra por palabra**. Usan 6 tipos de texto, todos en mayúsculas, con una sans gruesa y redondeada (tipo **Lilita One** o **Luckiest Guy**; la fuente exacta no se puede saber) y una manuscrita para las notas.
1. **Etiqueta de lugar y hora:** "• PISCINA DE LA CASA · 11:04 PM", en una pastilla oscura abajo a la izquierda (en vertical irá arriba, dentro de la zona segura). Aparece letra por letra (efecto máquina de escribir) en unos 0,8 s y dura unos 3 s.
2. **Señalador amarillo con flecha** ("LOS LENTES… ENCIMA", "LA MANO DE TU CRUSH"): entra con pop de escala 0 → 1,1 → 1 en 6 cuadros y dura 1,5–2 s.
3. **Palabra de impacto** ("¡NO!"): grande (unos 170 px en 1080p), rosa coral con borde oscuro grueso e inclinada −8°. Entra con pop y sacudida.
4. **Cartel inferior** ("TÚ Y EL AGUA: ES COMPLICADO", "IGUALITOS"): pastilla azul oscura con borde claro, centrada abajo.
5. **Lista numerada** ("① AGÁRRATE DE MÍ"): tabla de madera arriba, con un círculo naranja y el número. Baja desde arriba con rebote.
6. **Notas y pantallas** (papel manuscrito, tablet con "historial de videos"): un objeto que entra deslizándose desde abajo.
- En 9:16 el tamaño base es de 64–80 px para las etiquetas y de 140–180 px para las palabras de impacto.
- *Pregunta para ti:* ¿agregamos subtítulos corridos para Shorts aunque las referencias no los tengan? Eso se aleja de "idéntico".

## 10. Sonido
- **Medido:** −15,5 LUFS integrados, rango LRA de 2,9 LU (muy comprimido: la voz manda).
- **Voz:** narrador en segunda persona ("tú") y diálogos cortos de los personajes, cada uno con su voz.
- **Música:** fondo navideño suave y constante (campanitas y pizzicato), muy bajo bajo la voz.
- **SFX por acción** (*estimado*: deducido de lo que pasa en pantalla, sin oírlo; hay que confirmarlo de oído):

| Acción | SFX (`assets/sfx/`) |
|---|---|
| Entra un texto o una etiqueta (pop) | pop corto |
| Escribe la etiqueta de lugar | tecleo suave |
| Cambio de expresión o susto | "boing" o golpe cómico |
| Palabra de impacto o sacudida | golpe grave más whoosh |
| Paneo o deslizamiento de objeto | whoosh suave |
| Rebobinar | cinta hacia atrás (rewind) |
| Momento romántico o corazones | brillo o campanita |
| Revelación o regalo | ding más destellos |
| Gota de sudor o momento incómodo | grillo o "gulp" |

## 11. Ritmo de la historia (visto)
- Premisa "¿Qué pasaría si…?" con la crush, en escenas que escalan cada 1–2 minutos.
- Cada escena empieza con un plano general, la etiqueta de lugar y una ráfaga de planos medios y primeros planos.
- Hay un remate cómico cada 10–15 s (palabra de impacto, sacudida, señalador).

## 12. Prueba de 5 s (19 dic)
- Composición `PRUEBA-5S` en `remotion/src/nuevo/estiloN4.jsx` (la escena 1 corregida; `ESCENA-1` queda igual).
- Corregido contra la referencia: fondo más oscuro y cálido, viñeta fuerte, rótulo de lugar con máquina de escribir y más grande, señalador amarillo 1,45 veces más grande, corazones flotando, palabra de impacto rosa coral con borde oscuro, sacudida de cámara y líneas de temblor en el susto, y fondo casi nítido en los planos medios.
- Pendiente: la fuente exacta de los títulos (la de la referencia es más gruesa) y confirmar los SFX de oído.
