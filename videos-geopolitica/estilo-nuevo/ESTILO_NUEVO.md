# Personajes profesionales (19 dic 2026) — DESCARTADO: el dueño pidió volver al estilo anterior (N4 del commit 853e9b2). Se guarda como referencia.

**Fuente única:** `remotion/src/nuevo/personajes.jsx` (exporta `Cabeza`, `Cuerpo`, `Mano`, `DefsPJ`, `EXPR`, `POSE`). Todas las escenas dibujan a Xeno y Sofía desde ahí: misma cara, ojos, pelo, proporciones, ropa y colores en cualquier escena. Hojas de control en `estiloN4.jsx`: `HOJA-EXPR` (cuerpo + 7 expresiones de cada uno) y `HOJA-POSES` (5 poses de cada uno).

Defectos que tenía y cómo se corrigieron:
| Defecto | Corrección |
| --- | --- |
| Expresiones pobres: solo ojos abiertos o cerrados; las cejas casi no se movían | Tabla `EXPR` con párpado superior inclinado (enojo, tristeza), párpado inferior (sonrisa), pupila que cambia, mirada, cejas asimétricas y extras (lágrima, vena, sudor, "?"). Expresiones: normal, sonrisa, feliz, sorprendido, avergonzado, triste, confundido, enojado, nervioso, enamorado |
| Xeno y Sofía tenían la misma cara | Xeno: cara redonda, ojos redondos y grandes, cejas gruesas y rectas. Sofía: mentón más suave, ojos almendrados con pestañas, cejas finas y arqueadas, labio rosado |
| Cejas de Xeno tapadas por la gorra | La gorra sube un poco y las cejas se dibujan por encima del pelo |
| Manos de una sola pieza | `Mano` con 4 dedos separados y pulgar (abierta) o dedos recogidos (relajada) |
| Brazos como tubos del mismo grosor | Dos tramos (brazo más grueso que antebrazo), hombro marcado, pliegue en el codo, sombra, brillo y puño acanalado |
| Piernas como rectángulos | Pierna que se afina hacia el tobillo, rodilla marcada, costura, dobladillo y zapatos con suela |
| Pelo quieto; Sofía sin mechón lateral; Xeno con pelo oscuro | El pelo se mueve con el tiempo; Sofía tiene mechón lateral al frente con brillo; Xeno tiene pelo claro (caramelo) en mechones |
| Piel blanca azulada | Piel gris clara (`#EDEDF2`), como el original |
| Borde blanco grueso (aspecto de recorte) | Borde de 3 px con halo suave (`pjBorde`) |
| Gorro de Navidad en lugar de la gorra | La gorra habitual va por defecto; el gorro de Navidad queda como opción (`gorro="navidad"`) solo para escenas navideñas |
| Ropa plana | Pliegues discretos, sombra cilíndrica, puños y pretina acanalados, bolsillo con pespunte; chaqueta de Sofía con solapas, costuras y botones |

Luz coherente en todo: viene de arriba a la izquierda (brillos del pelo, la cara y la ropa a la izquierda; sombras a la derecha).

---

# Estilo N4: N3 con personajes dibujados al detalle (18 dic 2026, el que va)

El dueño vio N3: "el video es más detallado, los personajes son mejores ilustrados, revisa el personaje entero y copia su diseño". Se estudiaron los personajes de MasterBlox (Navidad) en tamaño completo y se redibujaron Xeno y Sofía. Motor: `remotion/src/nuevo/estiloN4.jsx` (demo `DEMO-N4`).

| Diseño de MasterBlox | En N4 |
| --- | --- |
| Cabeza grande (1/3 del alto), blanca con sombra suave y contorno fino | `Cabeza` con degradado `pielG` y contorno `OL` de 5 px |
| Sombra del gorro sobre la cara | sombra bajo la visera de Xeno |
| Ojos con esclera, iris en degradado con borde, pupila, 2 brillos, línea de pestañas gruesa y pestaña de abajo; la chica con pestañas sueltas | `OjoD` (Sofía con pestañas) |
| Cejas finas, rubor con rayitas, boca con dientes y lengua | `CEJAS`, rubor rayado, `BocaD` |
| Mechones de pelo que salen por los lados del gorro; pelo largo con mechas y brillo | mechones de Xeno; pelo de Sofía en dos capas (atrás del cuerpo y flequillo delante) |
| Gorro con costuras, botón y brillo de plástico | gorra con 6 paneles, botón, brillo y visera con degradado |
| Ropa con detalle: cuello y puños acanalados, costuras, estampado | buzo con capucha, cordones con puntas, "?" con contorno, bolsillo con pespunte, puños y pretina acanalados, arrugas; chaqueta de Sofía con solapas, botones y costuras |
| Jean con costura y dobladillo; zapatos con suela | piernas con costura, dobladillo y tenis con suela y cordones |
| Manos de piel con dedos; brazos con codo; poses naturales (mano en la cadera, saludar) | `Mano` con dedos (abierta o cerrada), `Brazo` de 2 tramos con puño acanalado; poses abajo, cadera, saluda, arriba, cara, celu, señala |

**Volumen tipo 3D (18 dic, pedido del dueño: "es como estilo 3D"):** cara con luz arriba a la izquierda, sombra abajo a la derecha, brillo suave en la frente y luz de borde (`volCara`); ropa y piernas con sombra cilíndrica (`cil`) y caída abajo (`caidaV`); brazos con brillo y sombra a lo largo; sombra del mentón sobre el cuello; brillo en el pelo.

---

# Estilo N3: el estilo NUEVO de MasterBlox (18 dic 2026; base de N4)

El dueño aclaró que quería el estilo del video más nuevo de MasterBlox (["¿Qué PASARÍA si tu CRUSH te diera el REGALO de Navidad más INESPERADO?"](https://www.youtube.com/watch?v=dZlUBBvvezU), 477 mil vistas en 2 días), no el de caras negras. Lo mandó por Dropbox. Motor: `remotion/src/nuevo/estiloN3.jsx` (demo `DEMO-N3`, 6 tomas de 2 s).

Lo que hace ese video y copiamos:
| Rasgo de MasterBlox (Navidad) | En N3 |
| --- | --- |
| Piel blanca azulada, contorno oscuro, cabeza grande y redonda | Piel `#EEF4FA` con sombra, contorno `INK`, cabeza de N1 |
| Manos de guante blanco de 4 dedos | `Guante` |
| Brillo de plástico en diagonal sobre gorros, pelo y objetos | `Gloss` y brillos en la gorra y el pelo |
| Borde blanco fino alrededor del personaje | filtro `rim3` |
| Fondos planos con contorno, ventanas con nieve, luces | decorados `Cuarto` y `Salon` con contorno |
| Destellos de luz que cruzan la pantalla | `Destellos` |
| Cortes muy rápidos: 69 en 2 min (los nuestros, 38) | tomas de 2 s con golpe de zoom al entrar (`Cam3`) |
| Etiquetas amarillas con flecha ("LA MANO DE TU CRUSH") | `Etiqueta` |
| Título verde con contorno ("¡TRATO HECHO!") | `Titulo` |
| Rótulo de lugar y hora abajo a la izquierda | `Rotulo` |
| Planos medios de dos personajes y primeros planos | tomas A4/A6 y A2/A5 |

Se mantiene la ropa de Xeno y Sofía. La comparación lado a lado con el video de Navidad no se sube (fotogramas de terceros).

---

# Estilo N2: siluetas tipo MasterBlox (18 dic 2026, descartado: el dueño quería el estilo nuevo de MasterBlox)

El dueño vio N1 y pidió "Otro estilo"; entre las opciones eligió "Siluetas tipo MasterBlox". El motor es `remotion/src/nuevo/estiloN2.jsx` (demo `DEMO-N2`), hecho desde cero.

| Recurso | Para qué está |
| --- | --- |
| Cara oscura redonda con ojos blancos enormes (pupila y 2 brillos), rubor rosa y boca abierta con lengua | Igual que MasterBlox: la emoción se lee desde lejos |
| Cuerpo simple: torso con la ropa del personaje, brazos de manga gruesa, manos oscuras, piernas finas y tenis blancos | Siluetas limpias; poses: abajo, arriba, cara, señala, celu |
| Borde blanco tipo sticker con sombra suave (filtro `sticker`) | Separa al personaje del fondo, como ellos |
| Fondos pintados sin contorno y desenfocados (`dof`) | Profundidad: el personaje nítido, el fondo suave |
| Brillo general (bloom), rayos de sol, brillos de lámpara y partículas | La "luz bonita" de MasterBlox |
| Letras Lilita One (títulos y palabra grande) y Fredoka (subtítulos y chat) | Letras redondas y gruesas como las de ellos. Licencia OFL, en `remotion/public/fonts` |
| Rótulo de hora, palabra grande amarilla, inserto del celular en vacío morado | Igual que N1 |

**Personajes v2 (18 dic):** el dueño dijo que lo que no le gustaba eran los personajes. Se redibujaron más cerca de MasterBlox: cabeza azul oscuro con volumen (degradado y brillo), ojos blancos ovalados más grandes con pupila negra grande y 2 brillos, sin cejas ni párpados gruesos, pelo con rizos y brillos, gorra más pequeña para que se vea la cara, ropa con degradado, cuello corto, borde blanco fino con halo suave y sombra en el piso.

Se mantiene la ropa: Xeno con gorra negra, visera amarilla y "?", flequillo castaño, buzo verde con cordones y "?"; Sofía con pelo largo castaño, broche de estrella, blusa blanca y chaqueta lila.
Comparación lado a lado con MasterBlox (cuarto de noche, primer plano, celular, patio): mismo nivel. Se corrigió la cara tapada por la cobija y los brazos escondidos detrás de la cabeza. La hoja de comparación no se sube (lleva fotogramas de terceros).

---

# Estilo N1 (18 dic 2026, descartado por el dueño: "Otro estilo")

Motor: `remotion/src/nuevo/estiloN1.jsx`. Está hecho desde cero y no importa nada de los motores viejos. Por ahora solo trae la demo `DEMO-N1` (4 tomas de 3 s).
Para verlo: `npx remotion still src/nuevo/estiloN1.jsx DEMO-N1 out.png --frame=120 --browser-executable=/opt/pw-browsers/chromium`.
Se basa en `FICHA_COMPETENCIA.md`. Cada recurso tiene una razón de estar:

| Recurso | Para qué está | Diferencia de la ficha |
| --- | --- | --- |
| Luz por escena (`Luz`: tinte que oscurece y brillos que iluminan) | Que la emoción se vea: noche azul, lámpara cálida, sol del salón | n.º 1 |
| Brillo suave en todo (bloom) y viñeta | La imagen se ve "pintada" y no plana | n.º 1 |
| Decorados en perspectiva de borde a borde (`Cuarto`, `Salon`) | Sin pared vacía; da profundidad | n.º 2 |
| El personaje hace algo (en la cama con el celular, en el pupitre) | Que no esté parado y quieto | n.º 3 |
| Ojos grandes con 2 brillos, rubor, sudor y ojos de corazón (`Cabeza`) | Que la emoción se lea desde lejos | n.º 4 |
| Primer plano del 60–80 % del alto | Para los momentos de emoción | n.º 4 |
| Inserto del celular en un vacío morado con partículas | Contar la historia sin un personaje en pantalla | n.º 5 |
| Rótulo de lugar y hora arriba a la izquierda (`Rotulo`) | Ubicar sin una tarjeta de título | n.º 6 |
| Palabra grande amarilla solo en el momento clave (`Palabra`) | Remarcar el giro; ya no van etiquetas de neón | n.º 6 |
| Subtítulo blanco con la palabra clave en amarillo (`Sub`) | Para quien ve sin sonido | se mantiene |
| Cámara: empuje lento en cada toma (`Camara`) y fundido de 0,2 s entre tomas | Movimiento suave, sin barrido borroso | n.º 7 |

Personajes redibujados (misma ropa y accesorios):
- **Xeno:** gorra negra con visera amarilla y "?", flequillo castaño en puntas, buzo verde con capucha, cordones y "?".
- **Sofía:** pelo largo castaño con flequillo, broche de estrella, blusa blanca y chaqueta lila.
- Piel clara con sombra en degradado, luz de borde del color de la escena y contorno grueso.

Expresiones: normal, sonrisa, feliz, sorprendido, nervioso, avergonzado, enamorado y enojado. Habla con la boca animada y parpadea solo.

Comparación lado a lado con MasterBlox (18 dic): se hizo en la carpeta temporal de la sesión y NO se sube, porque lleva fotogramas de terceros. Resultado: en el cuarto de noche, el primer plano, el celular y el salón, el nuestro tiene el mismo nivel de luz y detalle. Donde quedaba más simple (Xeno pequeño en la cama y sin almohada, alfombra flotando, letra del pizarrón, pared vacía del salón, falta de brillo general) ya se corrigió.

## Falta (después de que el dueño apruebe)
1. Cuerpo entero sentado y caminando, con brazos que actúan.
2. Más decorados en el mismo estilo (pasillo, patio, azotea de noche, fiesta) y más personajes (Mateo, Bruno, profe, mamá).
3. Conectar el motor al pipeline (voz, datos y guion por tomas) y hacer un video completo de 8–10 min.
4. Música y efectos nuevos (nada de los mismos SFX).
