# Ficha de estilo: referencia MasterBlox (Navidad), 19 dic 2026

Pedido del dueño: que nuestros personajes y escenas se vean exactamente como la referencia (capturas que mandó el 19 dic y el video de Navidad de MasterBlox), manteniendo la ropa, los accesorios y los colores de Xeno y Sofía. Esta ficha vale para TODOS los personajes y escenas. Motor: `remotion/src/nuevo/estiloN4.jsx`; prueba: composición `PRUEBA-XENO` (Xeno con gorro de Navidad en la sala navideña).

Colores medidos con cuentagotas sobre las capturas del dueño (1792×828).

## 1. Línea
- Contorno café oscuro cálido **#5A4446** (no negro). Se midieron entre #5A4446 y #654D4B en el borde de la cara.
- Grosor constante: **3.5–4 px** en 1080p (cabeza y cuerpo), 2.5–3 px en detalles internos (costuras, pestañas de abajo).
- Borde exterior tipo sticker: halo crema **#FFF1E8** de unos 4 px, suavizado (desenfoque 2 px), más un brillo amplio **#FFE3D6** al 40 % (desenfoque 11 px). Es un brillo suave, no una línea blanca dura. En el motor es el filtro `rim3`.

## 2. Piel y cara
- Piel blanca cálida **#FDFBF9**, con sombra cálida **#E4D9DA** en los bordes (degradado radial con la luz arriba a la izquierda).
- Rubor grande y difuminado **#FF9DB4** al 70 % (desenfoque 5 px), con rayitas finas en vergüenza.
- Sombra suave del gorro o del pelo sobre la frente (franja gris rosada al 35 %).
- Boca abierta con dientes de arriba y lengua **#FF8095**. Cejas finas y expresivas.

## 3. Ojos
- Grandes, con esclera blanca y sombra azul grisácea arriba.
- Iris en degradado vertical, oscuro arriba y claro abajo: Xeno **#2E1A73 → #8E6CF2** (morado); Sofía **#6A3A10 → #E0A453** (miel).
- Pupila oscura, **dos brillos blancos** (uno grande arriba a la izquierda y uno pequeño abajo a la derecha) y **contorno grueso arriba** (6–7.5 px). Sofía con 2 pestañas sueltas en la punta.

## 4. Sombras y luz
- Luz principal arriba a la izquierda, siempre.
- Ropa con degradado (claro arriba, oscuro abajo) y sombra cilíndrica: borde izquierdo claro y borde derecho más oscuro (`cil`). Caída de sombra en la parte de abajo (`caidaV`).
- Brillos de plástico en diagonal sobre gorros, moños y objetos rojos (franjas blancas al 30–55 %) y una curva de brillo en la copa del gorro.
- Pelo con degradado, mechas oscuras y una banda de brillo.

## 5. Proporciones del cuerpo (rehechas el 19 dic: "no me convence el cuerpo")
- **Sofía (chicas), pedido del dueño el 19 dic con capturas de la referencia:** cuerpo delgado, más angosto que la cabeza. Torso, cintura y piernas al 72 % de ancho; cintura alta y marcada justo bajo el pecho y cadera que se abre como en la referencia (sin busto: es adolescente), brazos un poco separados del cuerpo para que se vea la cintura, hombros a ±75, mangas de 36 px, manos al 80 % y el pelo largo cayendo detrás hasta la cintura. Xeno conserva el cuerpo robusto.
En unidades del motor, con los pies en y=0 y la cabeza (radio 146) centrada en y=-560:
- **Torso:** un bloque suave casi del ancho de la cabeza (252 de ancho, de y -432 a -202), con hombros redondeados altos y pretina acanalada abajo.
- **Mangas:** gruesas (54 de relleno y 62 con contorno). Cuelgan casi rectas, pegadas al torso, desde el hombro (±104, -402), con el codo en ±124 y la mano a la altura de la cadera (y -228). Puño ancho y pliegue en el codo.
- **Manos:** puño redondo blanco con pulgar y nudillos (unos 50 de ancho); abierta con 4 dedos para saludar.
- **Piernas:** gruesas (62 de ancho cada una) y casi juntas (hueco de 6), de y -210 a -40, con costura, rodilla y dobladillo.
- **Zapatos:** redondos y gruesos (80 de ancho), con suela.
- **Cuello:** corto (28 de alto); en Xeno la capucha queda detrás del cuello.

## 6. Manos y detalles
- Manos blancas con dedos marcados y contorno.
- Accesorios con detalle: pompón y borde esponjoso del gorro, cordones con puntas, bolsillo pespunteado, puños acanalados. En escenas: regalos con moño y cinta, adornos con brillo, luces que parpadean.

## 7. Fondos
Sala navideña de referencia (`SalaFondo`, `Sofa`, `Arbol`, `Regalo`):
- Pared naranja cálida en degradado **#CC7442 → #A2522F**, con rayas verticales **#DE8A55** al 32 % (como papel tapiz).
- Piso de madera **#8E4434 → #5E2524**, con tablones y zócalo **#5A2A1E**.
- Ventana de noche **#1A1F4E → #3A3F7A** con edificios **#232861**, ventanitas amarillas **#F7D46A**, nieve en el marco **#F4EEE6** y nieve cayendo. Cortinas **#DF6657** con amarres dorados **#E8B23C**.
- Puerta verde **#2F4A3A** con corona y moño **#E23043**.
- Sofá verde **#5DA585 → #3F7A60** (medido **#4E9075** en la referencia).
- Árbol **#5CAE62 → #286636** con bolas de colores con brillo, guirnalda dorada **#E9C254**, luces que parpadean y estrella **#FFD84A** con resplandor.
- Profundidad de campo: el fondo va desenfocado 2.5 px, el sofá 1 px; el personaje y los regalos del primer plano van nítidos.
- Luz cálida **#FFC27A** al 38 % (en modo pantalla) desde el centro, viñeta cálida **#2A0E08** al 60 %, bokeh crema **#FFE2C8** y grano suave.

## 8. Encuadre
- El personaje ocupa del 70 al 85 % del alto en planos enteros, y más en planos medios y primeros planos.
- Prohibido el plano general con el personaje pequeño en medio del decorado.
- Objetos en primer plano (regalos, mesa) para dar profundidad.

## Comparación
La comparación lado a lado con la referencia se hace en la carpeta temporal y NO se sube (fotogramas de terceros).
Primera ronda (19 dic): proporciones, línea, halo, piel, rubor, pared y piso corregidos. Falta: Sofía con este nivel, el resto de los decorados con la ficha y conectar el motor al pipeline.
