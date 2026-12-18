# Ficha de estilo: caricatura "cutout" (referencia ceuHCv9OVQs, Zost, 879 k vistas, 55 s)

Objetivo: que un fotograma nuestro, puesto al lado de uno de la referencia en el mismo segundo, no se distinga en estilo.
Solo cambian la historia, el guion y los personajes (propios, dibujados exactamente así).
Prohibido copiar su marca de agua (@Zost_AI), sus personajes, su historia o subir sus fotogramas al repo.

Fuentes de esta ficha (14 dic 2026):
- La portada pública (1080x1920) y los 3 fotogramas automáticos públicos de YouTube (480x360, ~25/50/75 %), vistos a mano.
- El análisis de Gemini del video (13 dic).
- El análisis a 5 fps (cada 0,2 s) de Gemini, 14 dic 2026: ver la sección 12.

## 1. Personajes
- **Proporción:**
  - la cabeza es un círculo enorme: en primer plano ocupa el 60–70 % del ancho del cuadro;
  - el cuerpo es una "judía" o cápsula alta, del 55 % del ancho de la cabeza;
  - cabeza : cuerpo (sin piernas) ≈ 1 : 1,1;
  - las piernas son dos palos finos (≈ 3 % del ancho del cuadro), sin rodillas visibles;
  - los brazos son tubos finos con la mano como bolita oscura.
- **Contorno:** grueso y uniforme, ≈ 10–12 px a 1080 de ancho, color ciruela casi negro `#1B1020` (no negro puro). Las esquinas son redondeadas y no hay líneas internas finas.
- **Piel:** lila muy pálido `#D9D7EF`, con degradado suave tipo aerógrafo: más claro arriba a la izquierda y sombra azul lavanda `#A9A6D6` abajo a la derecha. No es color plano.
- **Ojos:**
  - dos óvalos verticales negros, sólidos, sin brillo; cada uno mide ≈ 7 % del ancho del cuadro de ancho y 12 % de alto;
  - separados entre sí por ≈ 1 ancho de ojo y algo debajo del centro de la cabeza;
  - expresiones: se cierran como arcos (risa), cerrados con dientes (mueca) y con gafas redondas finas.
- **Boca:**
  - pequeña, ovalada, rojo vino `#5A0A14` con contorno;
  - variantes: "o" de sorpresa, línea, sonrisa de arco y mueca con dientes blancos rectangulares.
- **Sin** nariz ni orejas; las cejas solo aparecen en expresiones fuertes.
- **Pelo:**
  - bloque sólido marrón `#5A3420` que cubre el 35–45 % superior de la cabeza;
  - borde inferior ondulado en festón (3–5 ondas); el moño va como círculo encima.
- **Ropa:** colores saturados (rojo `#D9362B`, morado `#6A3C8F`, verde, marrón cuero), con un logo grande en el pecho. Cinturón o pantalón como banda azul marino `#2C3266` al final de la cápsula.
- **Sombreado de ropa:**
  - degradado suave oscureciendo los bordes de la cápsula (efecto volumen);
  - sombra proyectada blanda del brazo sobre el pecho.

## 2. Encuadre
- La mayoría son planos medios o primeros planos: la parte alta de la cabeza al 17–20 % del alto y la cabeza ocupando hasta el 50 % del alto.
- El cuerpo baja hasta el borde inferior, sin piernas completas.
- Los planos generales son raros (estatua, calle) y aun así el personaje ocupa ≥ 35 % del alto.
- Cámara a la altura de los ojos, personaje centrado o ligeramente desplazado.

## 3. Fondos
- **Ilustración:** vectorial detallada, con el mismo contorno grueso que los personajes (≈ 6–8 px) y objetos reconocibles (ventanal con ciudad nocturna, sofá, cocina con azulejos, nevera, calle con balcones).
- **Luz:** cálida y direccional, con degradados suaves, brillo de ventanas y luz de atardecer naranja `#F0A040` o noche morada `#3B2A6E`.
- **Paleta:** saturada y cálida; los rojos y naranjas dominan los interiores.
- **Profundidad:**
  - desenfoque de profundidad: los elementos de primer plano a los lados se desenfocan fuerte;
  - el fondo va nítido o con un leve desenfoque detrás del personaje.
- **Viñeta oscura** suave en bordes (≈ 35–45 %), **grano** leve uniforme y un ligero brillo o bloom en luces.

## 4. Movimiento de personajes
- Rig de marioneta 2D: giro sutil de cabeza, brazos, boca (2–3 formas de lip-sync), parpadeo y cejas.
- Animación a ~12–24 fps aparentes, con poses clave exageradas en los chistes. El cuerpo respira poco y casi no camina.

## 5. Cámara y transiciones (con tiempos del análisis de Gemini)
- **00:00–00:01:** zoom rápido de entrada.
- **00:02:** zoom punch o corte.
- **00:06–00:07:** sacudida ligera de asombro.
- **00:10:** whip pan.
- **00:13 y 00:18–00:22:** corte, y luego paneo rápido con zoom punch.
- **00:30:** fundido corto.
- **00:40–00:42:** tilt hacia arriba lento.
- **Entre transiciones:** deriva lenta (push in) dentro de cada plano.
- Líneas de velocidad en cortes de énfasis.

## 6. Subtítulos
- **Letra:** Montserrat Black/ExtraBold redondeada, ≈ 90–100 px de alto de mayúscula a 1080 de ancho.
- **Color:** blanco `#FFFFFF`; la palabra clave va en amarillo `#F6C531`.
- **Contorno:** negro ≈ 6 px, más sombra suave.
- **Bloques:** 1–3 palabras por bloque y 1–2 líneas, centrado en x; el centro del bloque queda al 73–75 % del alto (≈ y 1420), encima del cuerpo del personaje.
- **Entrada:** pop elástico por palabra.

## 7. Sticker de calendario "DÍA N"
- **Forma:** rectángulo redondeado crema `#FBF3E6` con cabecera roja anaranjada `#E5533D`, dos anillas blancas arriba y contorno oscuro.
- **Texto:** "DÍA 12" en `#2A1E2E` Montserrat Black.
- **Tamaño:** ≈ 330x210 px en primer plano.
- **Posición:** arriba a la derecha (x ≈ 620–950, y ≈ 250–460), pegado a la cabeza del personaje, inclinado +4°, con sombra.
- **Animación:** rebota (bounce) al cambiar de día y en los planos generales se reduce.

## 8. Ritmo
- 55 s con ~16 planos (≈ 2,5–3,5 s por plano).
- Micro-sketch: gancho de pregunta, días que avanzan y un remate con llamada a compartir.

## 9. Voz, música y SFX
- **Voz:** narrador joven masculino en español, cercano y con humor, ritmo rápido (≈ 170–190 palabras por minuto), con emoción en cada línea.
- **Música:** base ligera de fondo, baja.
- **SFX:** caricaturescos (pop, whoosh, boing, golpe) en cada transición o gesto, siempre bajitos.
- Pendiente: confirmar tiempos exactos con Gemini a 5 fps.

## 10. Cómo producirlo (obligatorio desde el próximo video)
1. **Decisión del dueño, 14 dic 2026: sin IA de imágenes.**
   - Las ilustraciones se dibujan a mano en SVG, copiando todo lo de esta ficha: degradado de piel, contorno, festón, cuerpo huevo, fondos con contorno, desenfoque, viñeta, grano, bloom y gradación morada.
   - Motor de referencia: `remotion/src/zostA03.jsx`.
   - Nada de formas planas sin degradado ni sombra.
2. Se anima por capas: cabeza, ojos, boca, brazos, cuerpo y fondo con desenfoque, en Remotion.
3. Si algún día se usa un modelo de imagen, antes decirle al dueño el costo.
4. Hacer 3 fotogramas de prueba y compararlos lado a lado con la referencia. Si el estilo no es prácticamente igual, se corrige antes de seguir.
5. Al terminar, comparar fotogramas en los mismos segundos (`comparar.py`) y entregar solo si el estilo es igual.

## 11. Reglas imprescindibles para que no se note la diferencia
1. La cabeza enorme pálida lila con degradado y contorno ciruela de 10–12 px.
2. Los ojos son óvalos negros verticales sin brillo y no hay nariz.
3. El pelo es un bloque con borde en festón.
4. El cuerpo es una cápsula con un logo grande y las piernas son palos.
5. Encuadre de primer plano: la cabeza llena el cuadro.
6. Fondos detallados con contorno, luz cálida y desenfoque de primer plano a los lados.
7. Viñeta, grano y bloom.
8. Subtítulos blancos con la palabra clave amarilla al 74 % del alto, 1–3 palabras.
9. Calendario "DÍA N" arriba a la derecha, inclinado y con rebote.
10. Un corte cada ~3 s, con zoom punch o whip pan, y SFX de caricatura bajitos.

## 12. Análisis a 5 fps (Gemini 3.5 Flash, 14 dic 2026)
**Cortes y transiciones (16 planos en 55 s):**

| Tiempo | Transición | Dura | De → a | Cámara |
| --- | --- | --- | --- | --- |
| 1,8 | zoom punch | 0,2 | plano medio → pantalla del móvil | zoom in lineal |
| 2,4 | corte seco | 0 | móvil → plano medio (sofá, DÍA 1) | quieta |
| 3,4 | zoom a pantalla | 0,2 | plano medio → móvil | ease in-out |
| 6,4 | corte seco | 0 | móvil → personaje | quieta |
| 7,8 | zoom a pantalla | 0,2 | personaje → móvil (DÍA 2) | ease in-out |
| 10,8 | corte seco | 0 | móvil → cocina con otro personaje | paneo corto ease-out |
| 13,0 | corte seco | 0 | cocina → sofá (DÍA 3) | quieta |
| 14,8 | zoom punch | 0,2 | personaje → móvil | lineal |
| 18,0 | fundido rápido | 0,3 | móvil → plano general absurdo (escalada) | zoom out lento |
| 24,6 | desplazamiento | 0,3 | general → gráfico | paneo a la derecha |
| 30,6 | fundido a negro | 0,3 | gráfico → detalle (póster) | quieta |
| 34,6 | corte seco | 0 | póster → sofá (DÍA 12) | quieta |
| 39,0 | tilt arriba | 0,4 | personaje → general (estatua) | ease-out |
| 43,0 | fundido rápido | 0,2 | placa → medidor | quieta |
| 50,0 | corte seco | 0 | medidor → personaje final (llamada a seguir) | quieta |

**Fórmula:**
- Cada día sigue el mismo patrón: plano medio del personaje con el móvil, zoom de 0,2 s a la pantalla del chat, reacción.
- La escalada pasa a planos generales absurdos y largos (4–7 s).
- Planos de 0,6–3 s al principio y de 4–7 s en la escalada.

**Animación:**
- Cutout a 12–15 fps aparentes, con brazos y cabeza girando sobre pivotes fijos.
- Lip-sync de 2–3 bocas (cerrada, abierta, óvalo) y un parpadeo de 2 cuadros cada 3–4 s.
- Poses: sorpresa, confusión (cejas inclinadas), enojo (cejas en V) y solemne (ojos cerrados).

**Subtítulos:**
- 1–3 palabras, con un pop rápido que escala un poco al aparecer y contorno negro con sombra.
- La palabra en amarillo es la del énfasis de la voz: el número del día, el dato o la palabra del remate.

**Stickers:**
- El calendario entra con un pop elástico al empezar cada día.
- Las insignias rojas sobre las burbujas rebotan.
- Los titulares bajan deslizando desde arriba.
- Al final, una tarjeta "Seguir" baja desde arriba con un cursor de mano que hace clic.

**SFX:**
- whoosh en cada zoom al móvil (medio);
- pop o notificación en cada mensaje (es el más fuerte; en el nuestro, bajito igual);
- campanita celestial en un gesto religioso;
- ambiente de asamblea;
- "ta-dum" de documental;
- tick y aguja de medidor;
- clic final.

**Voz y música:**
- Voz de 3,5–4 palabras por segundo, cómica y con intensidad que sube.
- Música electrónica suave de pulso constante, muy baja.

## 13. Ajustes del 18 dic 2026: copiar aún más (motor `zostA05.jsx`)

El dueño pidió "copiar más". Se compararon a03/a04 con la referencia en los mismos segundos y se corrigió:

| Diferencia con la referencia | Antes (a03/a04) | Ahora (a05) |
| --- | --- | --- |
| Fondos | desenfocados (dof) | nítidos, sin desenfoque, como en la referencia |
| Primer plano (plato, taza, mesa) | muy desenfocado | nítido |
| Cara | lila oscuro en los bordes | casi blanca con borde lavanda (luz arriba a la izquierda) |
| Pelo | degradado, brillo y remolino | color plano oscuro, solo festón abajo |
| Cejas en cara de sorpresa | sí | no (ojos ovalados solos) |
| Contorno | 11 px | 14 px, más grueso |
| Ropa | degradado marcado | casi plana con sombra solo en el borde |
| Mamá y abuela | cuerpo de huevo | abrigo largo con botones y piernas finas |
| Tinte morado | 17 % | 7 %, viñeta más suave |
| Encuadre | casi todo primeros planos | se alternan primeros planos con planos abiertos de cuerpo entero (escala 0,62) |
| Cocina | naranja y roja | paleta de la referencia: pared beige, alacenas verdes, azulejo claro, nevera blanca con imanes propios |
