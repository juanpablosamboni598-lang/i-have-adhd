# Fichas de referencia: estilo "estrategia de negocio" (18/12/2026)

Referencias: 4 videos verticales en español, de 41 a 52 s:
- **A:** pestañas, "primera visita".
- **B:** hamburguesa, "25 centavos más".
- **C:** urgencia.
- **D:** regalar una muestra.

Medido con `engine/motor/analizar.py`:

| | A | B | C | D |
|---|---|---|---|---|
| Plano mediano | 1.28 s | 1.23 s | 1.67 s | 1.07 s |
| Cortes por segundo | 0.69 | 0.64 | 0.44 | 0.72 |
| Volumen | −18 LUFS | −18 LUFS | −18 LUFS | −17 LUFS |

En los cuatro, casi todo se mueve (95-100 %) y no hay destellos.

Es mucho más calmado que las referencias documentales R2, R5 y R6. La personalidad sale de la tipografía y de la limpieza, no de la velocidad.

---

## 1. Subtítulos

- **Dos capas de texto, con funciones distintas:**
  1. **Palabra guía.** Sale una sola palabra a la vez, la que se está diciendo, pequeña: unos 70 px a 1080 de ancho (≈20 % del ancho). Va al centro exacto (x 0.5, y 0.50).
     - Sobre imagen, va en blanco: en las referencias está en serif itálica, en algunas con sombra suave y en otras sin sombra.
     - Sobre fondo de color, va en sans regular pequeña.
     - Aparece en corte, sin animación, y cambia con cada palabra. Es casi un metrónomo: acompaña sin tapar la imagen.
  2. **Bloque titular.** Solo en las frases clave (1 de cada 3 o 4 frases). Es un texto armado de 2-4 líneas, alineado a la izquierda o centrado, en el tercio central (y 0.40-0.55). Mezcla tres pesos:
     - Serif fina y condensada en minúsculas para el contexto ("Yo aplicaría una estrategia / que llamaría").
     - Sans geométrica negrita muy grande para la palabra clave ("Primera / VISITA", "Diseño de CEJAS", "Antes que los DEMÁS"), a veces en mayúsculas.
     - A veces una serif itálica para dar tono ("Te dan DOBLE", "no es REGALAR").
- **Cómo se arma el bloque:** línea por línea, al ritmo de la voz. La palabra clave entra al final, con un pequeño empuje de escala (1.08 → 1).
- **Cómo resalta:**
  - Sobre todo por tamaño y peso: la clave es 3-4 veces más grande que el contexto.
  - Casi nunca por color. Las excepciones son las cifras: "$25" y "$4,75" van en verde dinero sobre fondo blanco.
  - Sombra dura corta solo cuando el texto va sobre una foto con mucho detalle.
- **Colores:** blanco sobre foto o negro, negro sobre blanco. Sin contorno ni caja.
- **Nunca:** bloques largos, más de 4 palabras grandes a la vez, ni emojis.
- **Para el motor:**
  - Palabra guía: `serif` 74 px blanca con sombra 0.8 sobre imagen; `pop_r` 50 px negra sobre blanco.
  - Bloque: `medium` 40 (contexto) + `black` 120-150 (clave).
  - Bloque: contexto `serif_r` 74 (Instrument Serif Regular) + clave `pop_xb` 150-230 (Poppins ExtraBold). Fuentes OFL en sistema/fonts.
  - Ejemplo aplicado: sistema/proyectos/32-burberry-estrategia/build.py.

## 2. Estructura de la narración

- **Inicio (0-3 s).**
  - Una promesa concreta en primera persona: "Si yo tuviera X y quisiera vender más, aplicaría esto." "¿Quieres vender más? Entonces empieza a regalar."
  - O una frase que contradice lo esperado: "La urgencia no te hace perder ventas, hace algo mucho más peligroso."
  - Imagen del sujeto en primerísimo plano, muy apetecible (ojo con pestañas, hamburguesa chorreando).
  - Promete una estrategia que se puede aplicar ya.
- **Problema (3-12 s).** Lo que hace todo el mundo, mostrado literal y con desprecio ligero: "La mayoría solo publica: Extensiones, $25. Agenda tu cita. Aburrido."
  - Es la tensión: "así lo haces tú y no funciona".
- **Estrategia con nombre (12-35 s).**
  - Se bautiza ("Primera visita", "Fidelización").
  - Ejemplo concreto con números o con lista (set + cejas + cepillo + hidratación).
  - Luego el porqué psicológico ("efecto de reciprocidad", "el cliente no piensa X, piensa Y").
  - Frases de 1.5-3 s; cada frase, un plano.
  - Mantiene la tensión con giros "Pero…", "¿Ves la diferencia?", "Y aquí entra el ego".
- **Segundo nivel (35-45 s).** "Y si la oferta está buena, pasa algo más", "viene la segunda parte": un beneficio extra (referidos, amigos).
- **Cierre (45-50 s).**
  - Una frase de transformación con contraste: "No estás buscando una venta, estás convirtiendo una primera visita en una clienta recurrente."
  - Remate de una línea grande en pantalla ("COMPRARLO se vuelve mucho más fácil"). Sin pedir likes.
  - Solo C cierra con producto: "Adquiérelo".
- **Duración:** unas 130-150 palabras. La voz es natural, cercana, segura y con tuteo.

## 3. Uso de imágenes y videos

- **Qué imagen en cada momento:**
  - **Gancho:** macro del producto o del sujeto, muy sensorial.
  - **"Lo que hace todo el mundo":** fondo blanco o gris liso con el texto plano del anuncio malo. Lo malo se muestra como un cartel sin gracia.
  - **Nombre de la estrategia:** fondo negro y bloque tipográfico grande.
  - **Ejemplo:**
    - Tarjetas con esquinas redondeadas (radio ~40 px) sobre blanco, una por elemento de la lista ("Cepillito", "Hidratación"), cada una con su palabra encima.
    - O producto recortado sobre blanco que se va armando (combo → precio → "Hacéla DOBLE").
  - **Explicación psicológica:** imágenes metafóricas: un maniquí usando el celular, un cerebro, una figura con la cara tapada, una ilustración. O lifestyle en blanco y negro con el texto encima.
  - **Cierre:** gente real disfrutando (amigas en el salón, chico comiendo) y un último bloque grande.
- **Ritmo:**
  - Un plano por frase, de 1-2.5 s.
  - Dentro del plano, el texto cambia cada 0.3-0.5 s: la palabra guía mantiene el ojo ocupado.
  - Los cortes caen en el inicio de cada frase.
- **Transformaciones (pocas):**
  1. Paneo o zoom lento constante sobre el video: casi nunca hay imagen quieta.
  2. Paso a blanco y negro cuando el texto es lo importante ("Viene la segunda parte", "Agregaría valor").
  3. Tarjeta redondeada sobre fondo liso para los ejemplos.
  4. Producto recortado sobre blanco.
  5. Desenfoque del fondo detrás de un texto (el captcha borroso con "Ego").
  6. Pantalla vacía (blanca o negra) con una frase corta para respirar.
  - No usa collages saturados, destellos, corchetes ni sacudidas.
- **Personalidad:** paleta limpia (blanco, negro y la foto) y tipografía editorial de revista (serif fina + sans gruesa). Mucho aire alrededor del texto. Las imágenes son de vida real y aspiracionales, no de stock frío. El ejemplo es tan concreto que se puede copiar.

## Reglas para nuestros videos

- Usar esta estructura: gancho en primera persona → lo que hace todo el mundo → estrategia con nombre → ejemplo concreto → porqué → segundo nivel → frase de transformación.
- Un plano por frase. Dentro del plano, palabra guía al centro. Bloque titular solo en 1 de cada 3-4 frases.
- Fondos: foto o video (60 %), blanco (20 %), negro (20 %). B/N solo cuando manda el texto.
- Quitar todo lo que no ayude a entender o sentir: nada de destellos, corchetes ni ráfagas.
