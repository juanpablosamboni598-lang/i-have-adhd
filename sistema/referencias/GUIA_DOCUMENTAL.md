# Guía de estilo "Documental rápido" (23/12/2026)

Sale de 6 videos de referencia que mandó el usuario. Esta guía copia la **técnica**. La historia, el guion, las imágenes, la música y los efectos son siempre propios o con licencia.

**Cómo leer los datos.** *Medido* = calculado con ffmpeg/numpy o visto cuadro a cuadro (hojas cada 0.2 s). *Inferido* = deducido del espectro o del volumen; nadie lo escuchó.

**Los videos no están en el repo** (son de otros creadores y el repo es público). Para comparar fotogramas hay que tenerlos: pedir al usuario que los adjunte. Mientras tanto sirve la línea de tiempo de la sección 9. No subir nunca esos videos ni sus fotogramas.

---

## 0. Las 6 referencias y los 3 formatos

| Ref | Tema | Formato | Medidas | Duración | Plano mediano | Volumen / LRA |
|---|---|---|---|---|---|---|
| R1 | La foto de los fundadores de startups | A | 16:9, 24 fps | 80 s | 0.58 s | −15.0 / 4.4 |
| R2 | "Dijeron que no se podía" | B | 16:9, 30 fps | 64 s | 1.50 s | −15.2 / 13.4 |
| R3 | El edificio más grande del mundo | A | **9:16**, 30 fps | 76 s | 0.77 s | −16.4 / 1.5 |
| R4 | Cómo dejar de procrastinar | C | 16:9, 24 fps | 213 s | 2-5 s (ráfaga a 0.33 s) | −18.9 / 7.5 |
| R5 | La paradoja de Salomón | C | 16:9, 24 fps | 164 s | 2.52 s | −16.3 / 5.0 |
| R6 | El fundador despedido que volvió | A | 16:9, 24 fps | 110 s | 0.46 s | −14.8 / 6.6 |

- **Formato A, historia documental.** Voz en off, material real, cortes muy rápidos. **Es el formato por defecto** para historias de marcas.
- **Formato B, manifiesto tipográfico.** Sin narrador: música, texto sobre blanco y fotos que se amontonan.
- **Formato C, creador a cámara.** Una persona real en un cuarto oscuro, con objetos y metáforas físicas.

**Orientación:** 5 de 6 son horizontales, pero TikTok es vertical. Entregar en **1080×1920, 30 fps** y usar R3 como modelo de composición. Hacer 16:9 solo si el usuario lo pide.

---

## 1. Estilo visual

### Personajes
- Las 6 son de **imagen real. No hay dibujos ni personajes animados, y por lo tanto no hay contorno ni sombreado de ilustración.** No añadirlos.
- **A:** el protagonista de la historia aparece cada 3-6 s, en fotos y clips distintos (joven, actual, hablando, caminando). Alrededor, manos, máquinas, edificios, billetes y público.
- **C:** un chico con camiseta negra lisa, siempre igual, sin logos. Todo lo demás es utilería: libreta, reloj, taza, bombilla, muñeco de juguete, tapete verde de corte.
- Una persona clave dentro de una foto de grupo se señala **dejándola a color y pasando el resto a blanco y negro** (R1 9.4 s, 27 s, 37 s, 51 s). Es la firma visual de R1.

### Fondos (medidos)
| Fondo | Color | Uso |
|---|---|---|
| Gris claro con viñeta | centro `#E7E4E8`, bordes `#CAC7CB` (R1); `#ECECEC` → `#D5D5D5` (R6) | Pausa con texto, fotos en tarjeta |
| Blanco puro | `#FFFFFF` | Todo el formato B; documentos y mapas en R3 |
| Negro puro | `#000000` | Pausa con texto antes de un dato |
| Estudio claro (C) | centro `#D5D5D5`, bordes `#ABABAB` | Inicio de R4 |

Los planos vacíos (blanco o negro con 1-5 palabras) son **1 de cada 6-8 planos** en A. Duran 0.8-1.6 s, y son el descanso entre ráfagas.

### Color y luz
- **A:** cada clip conserva su color; contraste alto y negros profundos. No hay un filtro único. Alternar plano cálido, plano frío y plano neutro.
- **C, cuarto oscuro:** luma media 28-55 de 255. Sombras verde-negras `#040C0B`-`#121814`; piel y pared cálidas `#B49580`, `#7F6656`. El centro es 3-7 veces más claro que las esquinas. Una sola lámpara fuerte desde un lado, sombra grande en la pared, viñeta ovalada muy marcada y un punto de color frío (tubo LED, pantalla).
- **C, dormitorio:** lámpara naranja `#D4A678` detrás y relleno azul verdoso.
- **C, doble de uno mismo:** la segunda copia de la persona va teñida de verde y semitransparente (opacidad aprox. 60-70 %); la real queda a color.

### Tarjetas, collages y gráficos
- **Tarjeta (R1 1.4 s, 32.4 s; R6 24.6 s, 80.6 s):** foto o video al 45-60 % del ancho, sobre gris o negro. **Esquinas rectas**, borde blanco fino (4-6 px) y sombra suave.
- **Foto sobre sí misma (R1 58 s, R6 38.6 s):** la misma foto a pantalla completa, desenfocada y en B/N, y encima la foto nítida con borde blanco. Texto sobre la tarjeta.
- **Pila de fotos (R2 20.6-25.6 s):** las fotos caen una encima de otra **cada 0.2 s**, 4-6 fotos, un poco desplazadas, sin rotar o casi.
- **Collage alrededor del texto (R2 48 s, 60 s; R6 32.6 s):** el texto no se mueve y las fotos entran en los bordes, una cada 0.2-0.4 s.
- **Cuadrícula de 4 videos (R1 49 s)** con el logotipo grande encima.
- **División en 3 con diagonales (R6 75-77 s):** cada competidor entra en su cuña, uno cada 0.4-0.5 s.
- **Titulares de prensa (R3 1.4-2.0 s, R2 35.4 s, 38.6 s):** noticia en serif negra sobre blanco con **marcador amarillo `#FDF54D`** que se pinta de izquierda a derecha en 0.4-0.6 s. Los titulares deben ser reales y verificados.
- **Datos (R3 35.6-38.8 s):** globo gris oscuro sobre negro con puntos azules → los puntos se juntan → cuadrícula de 100 cuadros con 2 en azul → "2 %". Fondo casi negro, un solo color de acento.
- **Mapa (R3 15.8 s):** recorte sobre blanco que hace zoom hacia fuera, con pin rojo.
- **Etiqueta con flecha (R3 4.8-6 s):** cajita negra con nombre y cargo, flecha blanca curva dibujada a mano.
- **Buscador (R2 34.6 s):** la frase se escribe en una barra de búsqueda. Diseñar una genérica, sin el logo de nadie.

---

## 2. Técnica de animación

- **Movimiento de personajes:** el de los clips reales. Elegir clips en los que **ya pasa algo** (gira la cabeza, levanta la mano, camina). No animar fotos de personas reales con IA ni cambiarles la cara o los gestos.
- **Expresiones:** se usan como puntuación. Cara de sorpresa justo en la frase absurda (R3 53-55 s), mirada seria en el dato duro.
- **Sincronía de boca:** solo existe donde alguien habla de verdad:
  - R6 0-11.5 s y R2 0-8 s abren con una **declaración real** en inglés y el texto traducido al español.
  - C: la persona habla a cámara con su propia voz.
  - En el resto hay voz en off, y **quien sale en pantalla no debe parecer que dice la narración**: usar planos cortos, de perfil o sin hablar.
  - No generar labios falsos sobre personas reales.
- **Fotos fijas:** nunca quietas. Zoom lento constante de 1.00 → 1.04-1.08 durante el plano, o deriva lateral de 1-2 % del ancho.
- **Entrada de tarjetas:** escala 0.85 → 1 en 0.2-0.3 s con frenado, con desenfoque de movimiento. En R6 25 s la tarjeta **sale girando por arriba y la siguiente entra girando desde abajo** (0.8 s en total, unos 15-20° de giro).
- **Recortes que se activan por partes:** en R1 0-1 s la foto de grupo se divide en rectángulos y cada uno destella en un momento distinto (uno cada 0.15-0.2 s). En R1 5-6 s esos mismos rectángulos van **cambiando una foto por otra** trozo a trozo.
- **Texto detrás de la persona (R5 0.8-7.4 s, R1 10.6 s):** la frase está pegada a la pared y la persona pasa por delante y la tapa. Requiere recorte (rembg) por cuadro.
- **C, trucos físicos:** taza que se derrama congelada en el aire mientras la cámara gira (R4 106-128 s); muñeco que recorre las 4 casillas de un diagrama de papel (R4 51-76 s); esqueleto → persona en la misma postura (R4 4.8-5.2 s).

---

## 3. Cámara

| Recurso | Dónde | Valores |
|---|---|---|
| Acercamiento lento | Casi todos los planos | 4-8 % por plano |
| Salto de escala | Misma persona, dos encuadres seguidos (R1 22-23 s, R6 41-42 s) | De plano medio a primer plano, aprox. 1.4-1.8× |
| Zoom de golpe | R1 6.8-7.0 s | Desenfoque radial de 5-6 cuadros, llega a la misma foto más cerca |
| Barrido lateral | R1 52.6-55.4 s: 4 empresas seguidas | 0.2 s de barrido y 0.5-0.6 s de reposo por parada, desenfoque horizontal fuerte |
| Acercamiento de tarjeta a pantalla completa | R3 2.2-2.6 s, R2 10.6 → 10.8 s y 33.4 → 34 s | 0.15-0.4 s |
| Toma aérea o cenital | R3 13 s, 18.6 s, 42.4 s | Deriva lenta |
| Primerísimo plano | R5 17-26 s (boca), 38-42 s (ojo); R4 63-66 s | Llena el cuadro, foco muy corto |
| Cámara inclinada | R5 44-48 s | El reloj gira unos 25° en 4 s |

- **Sacudidas: casi no hay.** El golpe se consigue con destello y zoom, no temblando.
- Variar el tamaño entre planos vecinos: general → detalle → cara. Nunca dos generales seguidos del mismo lugar.
- **C:** cámara fija en trípode, plano frontal centrado y simétrico, 4-15 s por plano. Entre medias, insertos de detalle de 1-2 s.

---

## 4. Edición

### Ritmo de cortes (medido)
- **A:** 101 planos en 80 s (R1), 84 en 76 s (R3), 178 en 110 s (R6).
  - 80 % de los planos entre 0.2 y 1.6 s. Reparto por cada 10 s: 8-19 cortes en R1, 8-14 en R3, 16-27 en R6.
  - **No es constante:** 4-6 planos de 0.3-0.6 s y luego uno de 1.2-2 s.
  - Un plano por palabra clave: si la frase nombra 4 cosas, hay 4 imágenes, cada una en su palabra.
- **B:** 31 planos en 64 s; lento hasta el segundo 33 y después el doble de rápido.
- **C:** planos de 4-15 s y **una sola ráfaga**. En R4 86-104.6 s repasa todos los planos anteriores en trozos de 0.4 s separados por 0.3-0.6 s de negro, cada vez más seguidos.

### Transiciones (cuadro a cuadro)
1. **Corte seco:** más del 80 %.
2. **Destello sobreexpuesto (firma del estilo).** El primer cuadro del plano nuevo entra quemado, casi blanco, con bordes de color, y vuelve a normal en **5-7 cuadros (0.2-0.28 s)**. R1 1.2 s, 15.4 s, 42.2 s; R6 82.6 s; R3 2.8 s, 19.6 s. A veces quema también 1-2 cuadros antes del corte.
3. **Negativo de 1 cuadro.** Imagen invertida, un solo cuadro antes del corte. R6 38.4 s, 87.2 s, 105.6 s; R1 65.2 s.
4. **Zoom de golpe** y **barrido lateral** (ver Cámara).
5. **Paso por negro** de 2-4 cuadros al entrar o salir de los planos negros.
6. **Sustitución por rectángulos** (R1 5-6 s).

**Dosis:** destellos o negativos, entre 8 y 12 por minuto, solo en: giro de la historia, cifra, nombre propio. Nunca más de 3 en un segundo (molesta a personas fotosensibles).

### Subtítulos
Medidas de R1/R3/R6 llevadas a 1080×1920:

| Uso | Fuente | Tamaño | Color | Posición |
|---|---|---|---|---|
| Subtítulo normal | Inter SemiBold/Bold, espaciado −2 % | **54 px** | blanco sobre imagen y negro, `#111` sobre claro | centro, y ≈ 50 % |
| Palabras de enlace (R3) | serif itálica (`InstrumentSerif-Italic`) | 58 px | igual | misma línea |
| Palabra clave (R3) | Inter Bold | 54 px | blanco | misma línea |
| Cifra y nombre estrella (R3) | Inter Bold | 54 px | **azul `#2F85FF`** | misma línea |
| Palabra grande ("clientes", "$43 millones", "locura") | Inter Bold/ExtraBold, −4 % | **110-130 px** | blanco | centro |
| Pantalla final | Inter ExtraBold | 90-110 px | según fondo | centro |

- **Aparición acumulada:** las palabras se **suman** al ritmo de la voz ("Cinco" → "Cinco mil" → "Cinco mil más vinieron"). Máximo 1-6 palabras y una sola línea; luego se borra todo y empieza el grupo siguiente. La línea se centra según lo que hay escrito, así que se va recolocando.
- **Entrada de cada palabra:** opacidad 0 → 1 en 2-3 cuadros con un poco de desenfoque lateral. Las palabras grandes entran con barrido horizontal (la primera letra nítida, la última todavía borrosa) y salen igual.
- **El texto sigue vivo a través de los cortes:** la frase no se reinicia cuando cambia la imagen.
- **Sombra suave** sobre imagen (desenfoque 16-22, opacidad 0.6-0.9). **Sin contorno ni caja.**
- **Palabras repartidas a lo ancho:** "historia · de las · startups" en tres puntos de la pantalla (R1 2.4 s); "toda tu vida puede cambiar esta **noche**" con la última en azul `#0F3CFF` (R5 0.8 s).
- **Texto alrededor de la tarjeta:** "importante [foto] en la" (R1 1.4 s), "nuestro [cuaderno] perfil" (R6 106 s).
- **Traducción de una declaración (R6 0-11 s):** 2-4 líneas alineadas a la derecha en el hueco libre, Inter Bold 80-90 px, interlineado muy apretado (0.95). La persona queda al otro lado.
- **Formato B:** Inter Regular con **solo la clave en Bold y a veces MAYÚSCULAS** ("alguien dice que es **IMPOSIBLE.**"). 56-60 px normal, 85 px en las frases de impacto. Se escribe **letra a letra** (unas 20-25 letras por segundo).
- **Título de C (R4):** Inter Bold muy apretado (−6 %), palabras de tamaños distintos en escalera, clave en **rojo puro `#FF0000`** al doble o triple de tamaño ("3:33", "volver").
- **C:** después de los primeros 7 s casi no hay texto en pantalla. Solo el nombre del concepto ("Paradoja [reloj] de Salomón").

**Nuestra zona segura manda:** x 8-84 %, y 12-76 %, centro en x ≈ 46 %. Si una línea a 54 px no cabe en 760 px de ancho, partir el grupo, no achicar la letra.

### Marca fija
Usuario pequeño arriba y centrado, 50-60 % de opacidad, durante todo el video. Para nosotros `@juavxf`, 26 px, y ≈ 12.5 % (dentro de la zona segura).

---

## 5. Música y sonido

### Voz
- **A:** narrador masculino, seguro, cercano, sin gritar y sin pausas largas. Medido: 2.7 palabras por segundo en R1 y 3.0 en R3 (225 palabras en 75 s), pausas incluidas.
- **Nuestra voz es siempre Will** (ElevenLabs, ver CLAUDE.md), speed 1.2. La voz de la referencia no se copia ni se clona.
- **C:** habla más lento (1.9-2.4 palabras por segundo), con pausas de 1-3 s entre ideas.

### Música (niveles medidos; género inferido)
- **R1:** base rítmica con bajo, desde el segundo 0. El bajo sube fuerte en huecos y golpes: segundos 7-10, 42-44 y 58-60 (graves de −26 a −9 dB). El resto queda debajo de la voz.
- **R3:** casi constante, sin graves fuertes (LRA 1.5). Fondo discreto.
- **R6:**
  - 0-11.5 s: declaración real, música muy baja.
  - **11.5-22 s: montaje sin voz con el ritmo a todo volumen** (−7 dB frente a −14 a −18 dB de la parte hablada). Un corte cada 0.6-0.8 s.
  - 22 s: el ritmo baja y entra el narrador.
  - Vuelve a subir en 54 s ("lo sacan") y 71 s (nombra la empresa).
- **R2:**
  - 0-25 s: apenas un fondo tonal, sin graves.
  - 25-28 s: crece.
  - 30-33 s: se retira casi todo ("Es tu turno.").
  - **33.0 s: entra el golpe de bajo** (de −40 a −17 dB) con "Pero el juego es distinto". Todo se acelera desde ahí.
  - 50-51 s y 55-56 s: puntos más altos. 63 s: corte.
- **R4:** graves constantes los primeros 8 s, luego ambiente. 90-104.6 s: **pulso regular que se acelera** con un sonido que crece, y corte a **silencio de 1.5 s** antes de la solución (106 s).
- **R5:** pausas de casi silencio (9-10 s, 33 s, 77-78 s, 94 s), crecida sin voz en 63-70 s, y **silencio total de 5 s** tras la última frase (153.9-158.9 s).

### Reglas de mezcla
- Voz a −14 / −16 LUFS integrados; entregar a **−14 LUFS**, pico −1 dBTP.
- Música bajo la voz: 12-16 dB por debajo. Sin voz: sube a la altura de la voz.
- **Al menos un hueco por video sin voz con la música arriba** (3-10 s en videos de más de 60 s, 1.5-3 s en los de 50 s).
- **Silencio de 0.3-1.5 s antes del giro principal** y entrada del bajo justo en el corte.

### Efectos
- **Medido: los cortes no llevan un sonido cada uno.** La coincidencia entre cortes y golpes de sonido es la misma que por azar. No poner un "whoosh" en cada corte.
- Ponerlos en: destellos y negativos (golpe seco + brillo corto), barridos (aire), fotos que caen (clic de papel o cámara), texto que se escribe (teclas suaves), marcador (roce), cifra final (golpe grave). Total: 10-15 por minuto. (Elección inferida.)
- **C:** sonidos reales de lo que se ve: puerta, taza, hoja, bolígrafo, pasos.

### Licencias
- Música: Robbero (ccMixter, CC BY), con crédito en el post. Probar *Trap Monopoly* o *Spheres* para A, y *The Power of Will* para B. Kevin MacLeod no.
- Efectos: `engine/sfx_synth.py`, `engine/motor/mezcla.py` (`boom`, `riser`) o Pixabay.
- Nunca usar el audio de las referencias.

---

## 6. Estructura

### Formato A (R1, R3, R6)
| Tramo | % | Qué pasa |
|---|---|---|
| **Gancho** | 0-7 % | Superlativo o contradicción sobre algo que se ve: "Quizá la foto más importante de la historia de…", "X va a construir el … más grande de la historia". Alternativa: una declaración real de 10 s. **La imagen del gancho es el sujeto, no un genérico.** |
| **Por qué importa** | 7-12 % | Una comparación o un rival. |
| **Inicio** | 12-35 % | Origen con detalles humildes y cifras ("arreglaba iPhones por plata"). Plano gris con "Todo empieza…". |
| **Conflicto** | 35-65 % | Lo echan, lo rechazan, lo copian. Aquí van los planos negros y la mayor densidad de destellos. |
| **Giro** | 65-80 % | Hace lo que nadie quería hacer. El ritmo vuelve a subir. |
| **Final** | 80-93 % | Resultado en cifras y **vuelta al inicio**: la empresa que lo echó lo necesita; la foto del principio reaparece. |
| **Cierre** | 93-100 % | Pantalla lisa, 3-5 s. |

- Frases de 6-14 palabras. Un dato por frase. Cifras escritas completas en pantalla.
- Encadenar con "y aun así", "hasta que", "luego", "por eso", "de X a Y".
- Las referencias cierran con "Síguenos". **Nosotros no** (regla del canal): cierre = vuelta al gancho + "¿Qué marca te cuento después?", con el mismo diseño de pantalla lisa.

### Formato B (R2)
Declaración real que se equivocó (0-8 s) → "Dijeron que no se podía." → "pero…" → prueba (10-15 s) → regla general → 3 ejemplos → "Es tu turno" → **caída del ritmo** → datos → contraste viejo/nuevo → 3 verbos en mayúsculas → logotipo.

### Formato C (R4, R5)
Promesa con cifra o plazo ("toda tu vida puede cambiar esta noche") → escena cotidiana → **nombre del fenómeno** → explicación con objetos → "¿cómo se sale?" + silencio → solución en 1-3 pasos → vuelta a la primera escena → orden corta ("Empieza ahora").

### Duración
- Nuestro objetivo: **50-75 s** (A), 45-60 s (B), 60-90 s (C). En A, 135-150 palabras para 50 s y 200-215 para 75 s.

---

## 7. Herramientas y configuración exactas

### Preparar
```bash
pip install rembg onnxruntime faster-whisper scipy pillow numpy
```
```bash
mkdir -p /home/user/tiktok-marcas && cp -r sistema/engine sistema/fonts sistema/musica /home/user/tiktok-marcas/
```
- La fuente Inter se busca en `/usr/share/fonts/opentype/inter/`. Si falta: `apt-get install -y fonts-inter`.
- `$PIXABAY_KEY` ya está en el entorno. **No imprimirla ni subirla.**

### Paso a paso
1. **Guion** con datos verificados en dos fuentes.
2. **Voz:** ElevenLabs, flow y nodo del CLAUDE.md, `generations_count` 1. Si Will no está disponible: parar y avisar.
3. **Tiempos:** `python3 sistema/herramientas/words.py voz.mp3 words.json`.
4. **Lista de planos** antes de editar: palabra de entrada, imagen, encuadre, movimiento, transición, texto. Mínimo **un plano por cada 0.8 s** en A.
5. **Material:**
   - `python3 -I sistema/herramientas/pix.py <carpeta> foto|video <nombre> "<búsqueda>" [n]` (Pixabay; esperar 6 s entre descargas).
   - Personas, tiendas y productos reales: Wikimedia Commons (CC BY, CC BY-SA o dominio público) con autor anotado en `creditos.txt`.
   - **No** usar escenas de películas, noticieros ni clips de otros canales, aunque las referencias lo hagan. Reemplazarlos por material libre con el mismo encuadre y la misma luz.
6. **Montaje:** motor de capas `engine/motor` (`render.py`, `mezcla.py`). Ejemplo completo: `sistema/proyectos/34-salvarte-estrategia/build.py`.
7. **Vista previa:** `python3 render.py timeline.json -o previa.mp4 --preview 0.5`.
8. **Revisar** con la sección 8 y corregir.
9. **Codificar:** H.264, 1080×1920, 30 fps, `-crf 23 -maxrate 4M -bufsize 8M`, AAC 192k, `+faststart`.

### Qué tiene ya el motor y qué falta
| Recurso | Estado |
|---|---|
| Capas, keyframes, tarjetas, sombra, B/N, brillo, desenfoque, texto por palabra | Ya está |
| **Destello, negativo, barrido y zoom de golpe** | Ya están: `engine/motor/efectos.py`. Se ponen en cualquier capa: `"fx": [{"tipo": "destello", "t": 0}]` (`negativo`, `barrido` con `px`, `golpe`) |
| **Persona a color con el resto en B/N, texto detrás, letra a letra, marcador amarillo, subtítulo acumulado** | Ya están como plantillas en `sistema/proyectos/35-offwhite-documental/doc.py` |
| **Música que sube en el hueco sin voz** | Ya está: `musica.sube: [[t0, t1, veces]]` en `mezcla.py` |
| **Render en paralelo** | Ya está: `render.py timeline.json -o out.mp4 --partes 4 --final` (72 s de video en unos 2.5 min) |

Los efectos se probaron con pruebas y con el video 35, no contra los videos de referencia (no estaban en la sesión).

**Cuidados aprendidos con el video 35:**
- Dentro de un `grupo`, `t0` y `t1` de las capas son tiempo absoluto; los keyframes y los `fx`, locales a la capa.
- Recortes: usar `rembg` con `isnet-general-use`. El modelo de fábrica (BRIA) no permite uso comercial.
- Robbero: muchas pistas son BY-NC y no sirven. Mirar la licencia de cada una. CC BY 3.0 confirmadas: Trap Monopoly, Spheres, The Power of Will, Whisper.
- No poner el nombre de una persona real sobre la foto de un desconocido.
- Zona segura: `python3 sistema/proyectos/35-offwhite-documental/segura.py` desde la carpeta del video.
- Reescribir `timeline.json` mientras se renderiza corta el video: no hacerlo.

### Formato C
Necesita una persona grabada. Opciones: que el usuario se grabe (la mejor), o contarlo solo con manos, objetos y siluetas de archivo. No generar una persona falsa ni gastar créditos de IA sin que el usuario lo apruebe.

---

## 8. Control antes de entregar

```bash
python3 sistema/herramientas/hoja.py ref.mp4 0 16 0.2 12 158 ref.jpg
```
```bash
python3 sistema/herramientas/hoja.py nuestro.mp4 0 16 0.2 12 158 nuestro.jpg
```

Comparar ambas hojas **en los mismos momentos**: gancho (0-3 s), primer destello, primer plano vacío, una ráfaga, el giro y el cierre. Corregir y repetir hasta que todo esto se cumpla:

- [ ] El segundo 0 ya tiene imagen del sujeto y texto.
- [ ] Plano mediano: 0.5-0.8 s (A), 1.2-1.6 s (B), 2-5 s (C). Se mide con `engine/motor/analizar.py`.
- [ ] Hay ráfagas y descansos: no todos los planos duran lo mismo.
- [ ] 8-12 destellos o negativos por minuto, y cada uno coincide con un giro, una cifra o un nombre.
- [ ] 1 de cada 6-8 planos es un fondo vacío con texto.
- [ ] El texto se acumula por palabra, mide 54 px, sin contorno, y sobrevive a los cortes.
- [ ] Hay al menos 4 composiciones distintas (tarjeta, pila, collage, cuadrícula, B/N selectivo, dato…).
- [ ] Ninguna imagen queda quieta.
- [ ] Hay un hueco sin voz con la música arriba y un silencio antes del giro.
- [ ] Todo dentro de la zona segura. −14 LUFS.
- [ ] Todos los recursos tienen licencia y crédito. Nada de las referencias.
- [ ] Decirle al usuario qué no se parece todavía.

---

## 9. Línea de tiempo de las referencias

**R1.** 0.0 foto de grupo a color, rectángulos que destellan · 1.2 destello → tarjeta sobre gris con texto a los lados · 2.4 negro, tres palabras repartidas · 3.6 foto con acercamiento · 5.0-6.0 una foto reemplaza a otra por rectángulos · 6.8 zoom de golpe · 7.6-8.2 las dos fotos lado a lado, barrido · 8.4 gris "Todo empieza" · 9.2 foto en B/N, el protagonista a color, nombre grande a la derecha · 11.0 escenario · 12.4 tarjeta sobre negro · 13.0 "clientes" grande · 15.4 destello verde, "$43 millones" · 20.6 logotipo grande sobre escenario · 24.4 negro · 25.8 gris · 26.8 foto en B/N, segundo protagonista · 32.2 destello → tarjeta · 36.2 tercer protagonista a color · 42.2 destello ("la mató") · 45.0 negro · 46.0 gris · 49.0 cuadrícula de 4 + logotipo · 50.8 los dos de los extremos a color · 52.0 negro · 52.6-55.4 barridos por 4 empresas · 55.8 gris · 58.0 tarjeta sobre su propia foto desenfocada · 59.2 collage de caras sobre negro · 65.2 negativo · 69.6 gris · 73.8 pantalla de perfil · 76.0 gris, cierre.

**R2.** 0-8 declaración real, subtítulo de 85 px · 8.0 blanco, frase · 9.0 "pero…" · 9.8 tarjeta → 10.8 pantalla completa · 14.8-20.2 texto letra a letra sobre blanco · 20.4-25.6 tres pilas de fotos, texto a la derecha · 25.8 el video entra deslizándose desde la derecha · 29.4-32.8 blanco casi vacío · 33.0 caída, tarjeta → 34.0 pantalla completa · 34.6 buscador · 35.4 titular → 35.8 marcador · 36.8 logotipos alrededor · 39.0 marcador que se pinta · 43.2 foto tapando el texto · 47.6-56.6 collages en los bordes · 56.8-60.0 blanco · 60.2-62.0 12 fotos alrededor del texto · 62.2 logotipo.

**R3.** 0.0 protagonista, brazos abiertos, corchetes de enfoque en la cara · 0.8 tarjeta sobre blanco · 1.4 titulares con marcador · 2.2 tarjeta → pantalla completa · 2.8 destello: mismo encuadre, otro fondo · 3.4 toma aérea · 4.8 etiqueta con flecha · 5.6 pantalla dividida arriba/abajo · 7.8 cara en ventanilla, zoom lento · 12.2 aérea simétrica, cifra en azul · 15.6 mapa · 18.6 cenital · 19.6 destello · 22.8 obreros · 24.8 cifra en azul sobre billete gigante · 30.2 logotipos que se van sumando · 35.6-38.8 globo → cuadrícula del 2 % · 41.8 robot, luz que parpadea · 44.2 tarjeta sobre negro, texto encima · 47.4 tarjeta sobre blanco, chiste · 53.0 cara de sorpresa · 55.4-60 máquinas y espacio · 61.8 fuego · 68.6-72.0 despegue y aterrizaje, planos largos · 72.2 logotipo que gira, cierre.

**R4.** 0.0 esqueleto con el móvil + título en escalera, cifra roja · 5.2 persona en la misma postura sobre gris · 7.6 habla a cámara · 12.4 cae a la cama · 16.8 dormitorio · 24 pasillo, silueta a contraluz · 30 lista en pantalla · 32-38 desayuno, cenitales · 40 cocina a través de un cristal · 44 mesa con diagrama · 47 muñeco en la mano · 51 cenital del diagrama de 4 pasos · 54-76 el muñeco recorre los pasos, alternando con escenas · 76 pantalla de red social teñida de verde · 86-104.6 repaso en trozos con negros · 106-128 taza congelada en el aire · 130-170 vuelve la rutina · 172 habla a cámara · 192 deja el móvil · 208 diagrama · 210 negro, cierre.

**R5.** 0.0 mesa vacía; la frase aparece en la pared · 3.2 la persona entra y la tapa · 8 plano frontal · 11.6 inserto en el suelo · 14.8 libreta · 17.2 boca · 18.8 picado · 21.2 boca, otro lado · 24 bombilla que se enciende · 27.2 cenital de la libreta en blanco · 38 ojo · 44 reloj que gira, nombre del concepto a los lados · 52 de espaldas · 60 frontal, mirada fija · 63-70 se levanta, crecida · 70.4 aparece el doble verde · 77.2 negro · 78.4 el doble lo observa · 95.6 el doble escribe · 103.6 texto a mano · 109.2 sobre el hombro · 134 portátil · 146-152 el doble vuelve a entrar en la persona · 154-159 silencio, mirada a cámara · 162 negro, cierre.

**R6.** 0-11.6 declaración real, traducción en bloque a la derecha y logotipos de rivales que se suman · 11.6 negro · 11.8-22.0 montaje sin voz · 22.4-24.0 siete retratos en 1.6 s · 24.6 tarjetas que giran sobre negro · 30.4 "iPhones" grande · 31.4 negro · 32.6 collage sobre gris · 34.2 gris "A los 17" · 36.4 "malísimos" grande · 38.4 negativo · 38.6 tarjeta sobre su propia foto · 43.6-45.2 billetes, uno cada 0.2 s · 45.4 negro · 48.2 negativo · 54.6 gris · 58.0 negro · 59.2 tablero verde con foto y "?" · 63.6 negro · 70.4 "autónomas" grande, explosión · 75.0-77.0 tres cuñas con rivales · 79.4 negro · 82.6 destello, "locura" · 83.6 negro · 87.2 negativo · 88.4 plano técnico amarillo · 94.6 negro · 95.2 gris · 96.4 destello · 101.0 tinte verde azulado · 105.6 negativo · 106.4 cuaderno sobre gris que se abre · 108.6 cierre escrito dentro.
