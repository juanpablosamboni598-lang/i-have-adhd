# Ficha de estilo: canal de Blox (MasterBlox), 23 dic 2026

Pedido del dueño (23 dic): que jxseng tenga el mismo estilo que Blox, prácticamente igual, en animación, movimiento, cámara, ritmo, subtítulos y sonido. Solo cambian los personajes, que son nuestros (Xeno, Sofía, Mateo, Bruno y la mamá, con su ropa y sus colores), y la historia.

- **Referencia:** el último video de la carpeta de Dropbox que mandó el dueño el 23 dic, "¿Qué PASARÍA si tu CRUSH te diera el REGALO de Navidad más INESPERADO?" (16:44, 1280×720 a 30 fps, subido el 18 dic). Los otros 7 videos de la carpeta son del mismo canal.
- **Fotogramas:** cada 0,2 s en los primeros 10 s y uno cada 20 s en todo el video. Están en la carpeta temporal y **no se suben** (el repo es público).
- **Complementa a** `FICHA_ESTILO_REFERENCIA.md` (dibujo y colores) y `FICHA_MOVIMIENTO.md` (movimiento), que ya se sacaron de este mismo video el 19 dic. Esta ficha agrega lo que faltaba: estructura, gráficos en pantalla, cámara y sonido.

## 1. Personajes (dibujo)
- **Cabeza:** redonda y muy grande, de un 45 % de la altura total. Contorno café #5A4446 de 4 px y halo crema tipo sticker (filtro `rim3` del motor, ya igual).
- **Ojos:** grandes, con iris en degradado, 2 brillos y pestañas en las chicas. Rubor rosado con rayitas cuando hay vergüenza.
- **Manos:** guantes blancos de 4 dedos con contorno. Mangas con puño a rayas.
- **Ropa:** suéteres navideños con dibujo (galleta de jengibre, renos) y tejido en zigzag. Pantalón de mezclilla o pijama a cuadros.
- **Proporciones:**
  - En los planos generales, cuerpo entero y pequeño: 35–45 % de la altura de la pantalla, con mucho decorado alrededor.
  - En los planos medios, de la cintura para arriba: la cabeza ocupa un tercio de la pantalla.
  - En los primeros planos, del pecho para arriba: la cabeza ocupa la mitad.
- **Elenco:** amplio. Además de la pareja aparecen el hermano/mejor amigo, la mamá, la abuela, un rival adulto y un loro mascota.
  - Nosotros: Mateo, Bruno, la mamá de Xeno y la de Mateo, siempre en buen gusto.
- **Vistas:** hay planos de espaldas (la chica de espaldas con el pelo largo) y de perfil. Cada personaje necesita al menos frente y espalda.

## 2. Movimiento
- **Nadie queda quieto:**
  - Respiran, cabecean y parpadean.
  - La boca se mueve con la voz.
  - Hay un gesto por frase: brazos arriba, mano en la boca, señalar o manos juntas al pecho.
- **Líneas de movimiento:** en los sobresaltos, 3 líneas curvas a cada lado de las manos o la cabeza, que tiemblan.
- **Entradas y salidas:** los personajes caminan y entran por los lados. Al darse la vuelta pasan por el perfil hasta quedar de espaldas.
- **Reacciones:** gotas de sudor, corazones que flotan alrededor de la cabeza, lágrimas en chorro, mareo con estrellitas y cara de piedra en escala de grises.
- **Gestos de manos:** frotarse las manos, contar con los dedos y taparse la cara.

## 3. Cámara y montaje
- **Plano medio:** 2,14 s (468 cortes en 16:44). Nuestro v53 tenía 2,45 s; la meta es 2,1 s.
- **Primer cuadro:** fundido desde negro de 0,2 s, solo al inicio del video.
- **Cada plano se mueve:**
  - Acercamiento lento de 4–8 %, con un golpe de zoom en la reacción.
  - Paneo lateral en los planos generales.
  - Sacudida corta en los sustos.
- **Patrón de una escena:**
  1. General con los dos personajes de cuerpo entero (~1,2 s).
  2. Medio de los dos (~1,2 s).
  3. Medio de quien habla, con acercamiento lento (2–3 s).
  4. Medio del otro, que reacciona.
  5. Vuelta al general.
- **Ángulos especiales:**
  - Cámara cenital (desde arriba).
  - Plano holandés (inclinado).
  - Vista desde dentro de un auto.
  - Bajo el agua o en otro medio.
  - Cámara al revés para el mareo.
- **Planos de objeto:** el objeto grande y centrado sobre el decorado desenfocado.
  - Ejemplos: la tarjeta "VALE…", la etiqueta "Para el de los… lentes" y dos peceras.
  - Para comparar, dos objetos lado a lado (dos botas: una congelada y una caliente).
- **Recuerdos:**
  - Foto tipo Polaroid inclinada con pie de foto escrito a mano ("DE: … · PARA: …").
  - Recuadro de foto pequeño en una esquina con su rótulo.
- **Transiciones:** corte seco casi siempre. El barrido o el destello quedan para el cambio de hora o de lugar.

## 4. Escenarios, luz y color
- **Decorados:** pintados con detalle, profundidad y textura (madera de cabaña, ladrillo, azulejo de piscina con cáusticas que se mueven). Uno distinto cada 20–40 s y unos 15 en el video.
  - Ejemplos: piscina cubierta, cabaña, sala con chimenea, comedor, cocina, auto, entrada con nieve, pesebre y fondo del agua.
- **Luz:** cálida en los interiores (chimenea, velas, guirnaldas de luces) y azul de noche con nieve en los exteriores. Una luz por escena y viñeta suave.
- **Partículas siempre:** nieve, polvo dorado y destellos.
- **Color:** saturado y limpio. Hay escala de grises o tinte azul para la tristeza y la vergüenza.

## 5. Gancho, estructura y ritmo
- **Gancho (0:00–1:05):**
  - La historia arranca en el momento más tenso, en presente y con diálogo de los personajes (no del narrador).
  - Hacia los 0:55, el narrador habla de "tú" y adelanta 3 cosas que van a pasar ("antes de que amanezca vas a…, vas a… y vas a…").
  - Después, "Seis horas antes" (≈1:05).
- **Estructura:**
  - Planteamiento con el reloj: hay hora a la vista y plazo.
  - Escaladas cada 2–3 min (cena familiar, mentira descubierta, juego de regalos).
  - Clímax que vuelve a la escena del gancho, giro y final tierno.
  - Cierra con una pregunta al público en pantalla ("¿TE LANZARÍAS POR TU CRUSH?").
- **Reglas numeradas:** las reglas del juego aparecen como cartel arriba con número ("3 · NUNCA A LA PARTE HONDA SIN MÍ").
- **Ritmo:** un chiste o giro cada 10–15 s. Mucho diálogo entre personajes: el narrador conecta y comenta, no cuenta todo.
- **Duración:** 10–17 min. Nuestro límite sigue siendo de 8 a 10 min (pedido del dueño).

## 6. Textos en pantalla (no hay subtítulos de todo lo que se dice)
- **Rótulo de lugar:** abajo a la izquierda, en una píldora oscura semitransparente con un punto. Se escribe letra por letra ("PISCINA DE LA CASA · 11:04 PM"). Ya está en el motor (`rot`).
- **Etiqueta con flecha:** píldora amarilla #FFD23F con contorno negro y flecha curva hacia el detalle ("LOS LENTES… ENCIMA", "TUYA", "NO SABE"). Ya está en el motor (`etq`).
- **Píldora de frase:** abajo al centro, fondo rosa o morado con letras blancas en mayúsculas ("LA MEJOR NAVIDAD DE TU VIDA", "TALLA L → TALLA BEBÉ", "1 COLADOR").
- **Sello:** palabra grande en rojo, inclinada y con borde de sello, que se estampa con golpe ("MENTIRA", "EQUIVOCADO").
- **Burbuja de pensamiento:** nube blanca con letras negras sobre un personaje ("¡COMPRA OTRO!", "¿POR QUÉ NO SE METIÓ?").
- **Cartel de regla:** arriba, banda de madera o roja con un número en un círculo.
- **Pregunta final:** arriba al centro, en una píldora oscura.
- **Notas y tarjetas:** papel con letra a mano para lo que escriben los personajes.
- **Tipografía:**
  - Títulos y píldoras: redondeada y gruesa (Lilita One o similar; en el motor, `TIT3`).
  - Notas: letra manuscrita.

## 7. Voces, música y efectos
- **Voces:** hay narrador en segunda persona y personajes con voces actuadas, con emoción y variación de tono. Los diálogos ocupan más de la mitad del video.
  - Nosotros: Marco de narrador y edge-tts para los personajes; no se usan sus voces ni su audio.
- **Música:** suave y constante, navideña o tierna según la escena, que sube en los momentos emotivos. Nunca tapa la voz.
- **Efectos:** constantes y bajos.
  - Golpe en cada zoom.
  - Zumbido o "whoosh" en los cortes de lugar.
  - Campanita en los corazones y burbujas.
  - Sello en las palabras estampadas, chapuzón, timbre y reloj.
- **Volumen:** −15,5 LUFS integrado (medido en los primeros 5 min), LRA 2,7 LU. La mezcla es pareja y comprimida. Nuestro v53 ya está en −15,5.

## 8. Qué copiamos y qué no
- **Se copia:** el estilo de dibujo, el movimiento, la cámara, el montaje, los gráficos en pantalla, la estructura y el ritmo.
- **No se copia:**
  - Sus personajes (caras, peinados, el loro ni nombres).
  - Sus historias, sus clips, su audio ni sus voces.
- **No se toma:** la ropa de baño ni las escenas de piscina con adolescentes. Nuestros lugares y situaciones siguen la regla de buen gusto.

## 9. Diferencias con nuestro v53 (comparado cuadro a cuadro en los primeros 5 s)
| Referencia | v53 | Arreglo |
| --- | --- | --- |
| Fundido desde negro de 0,2 s | Arranca directo | `fadeIn` en el primer plano |
| General con cuerpos al 40 % de la altura | Cuerpos al 70 % | Escala menor en `gp` |
| Líneas de movimiento en los sustos | No hay | `mov` |
| Sello rojo, píldora de frase, burbuja, Polaroid y cartel de regla | No hay | Piezas nuevas en el motor |
| Plano medio de 2,14 s | 2,45 s | Cortes más cortos en el timeline |
| Más de la mitad es diálogo de personajes | Sobre todo narrador | Guion con más diálogo |
| Planos de espaldas | No hay | Pendiente: vista de espaldas de los personajes |
