# Tres historias (Petrov, Alvarenga, Lustig)

Verticales 1080×1920 a 30 cps, hechas con el motor web propio (`sistema/motorweb`).

## Guion · El hombre que evitó una guerra nuclear (`petrov`)

Una noche, un hombre vio el fin del mundo en una pantalla y decidió no creerlo. 1983. un búnker secreto cerca de Moscú. De guardia está Stanislav Petrov. De pronto, suena la alarma. La pantalla se pone roja. Estados Unidos acaba de lanzar un misil nuclear. Luego otro. y otro. y otro. Cinco. Su trabajo es avisar. Y si avisa, su país puede responder con todo. Y después de eso, no queda nada. Pero algo no encaja. ¿Quién empieza una guerra nuclear... con solo cinco misiles? La computadora insiste. El radar no ve nada. Y él tiene minutos. Toma el teléfono y dice: es una falsa alarma. No estaba seguro. Si se equivocaba, los misiles ya venían en camino. Cuelga y espera. Un minuto. Otro. Silencio. No cayó nada. ¿Sabes qué había visto el satélite? El sol. reflejado en las nubes. Lo guardaron en secreto durante años. Nadie lo premió. Esa noche el mundo siguió durmiendo... porque un hombre dudó de una pantalla. ¿Qué historia te cuento después?

## Guion · 438 días perdido en el mar (`alvarenga`)

Salió a pescar por dos días. Volvió a pisar tierra. Cuatrocientos treinta y ocho días después. Noviembre de 2012. Costa de México. Salvador Alvarenga sube a su lancha con un compañero, Ezequiel Córdoba. Pero en mar abierto los alcanza una tormenta. Y cuando por fin se calma... ya no se ve la costa. Solo queda el océano más grande del planeta. Se esconden del sol dentro de una nevera para pescado. Comen aves y tortugas crudas. Pasan los meses. Ezequiel se enferma. Pierde la esperanza. Y muere. Ahora está solo. Y entonces, en el horizonte, aparece un barco. Está salvado. Pero el barco sigue de largo. Y el siguiente también. Para no perder el tiempo, cuenta las lunas. 1 5 10 15 Hasta que una mañana ve algo que no se mueve. Tierra. Se tira el agua, y nada. Había cruzado casi todo el Pacífico. Unos diez mil kilómetros. Muchos dijeron que mentía. Pero a él le faltaba algo por hacer. Buscó a la madre de Ezequiel y le entregó el último mensaje de su hijo. Salió por dos días. Y volvió para cumplir una promesa. ¿Qué historia te cuento después?

## Guion · El hombre que vendió la Torre Eiffel (`lustig`)

Este hombre vendió la Torre Eiffel y le salió tan bien que volvió para venderla otra vez. París, 1925. Victor Lustig lee en el periódico que la torre se está oxidando y que arreglarla cuesta una fortuna. Cualquiera pasa la página. Él ve un negocio. Se inventa un cargo en el gobierno y cita los chatarreros más grandes de la ciudad. Les dice, señores, vamos a desarmar la torre. 7000 toneladas de hierro. Pero es un secreto. Todos quieren comprarla. Y él no elige al más rico. Elige al recién llegado. André Poisson. Pero Poisson empieza a dudar. Entonces Lustig hace algo brillante. Le pide un soborno. Y Poisson se relaja. Porque  un funcionario corrupto tiene que ser real. Paga. Y Lustig desaparece. Pasan los días y no sale ni una noticia. Nada. A Poisson le dio tanta vergüenza que nunca lo denunció. ¿Y qué hace Lustig? Vuelve a París y pone la torre en venta otra vez. Ahora sí llaman a la policía. Pero cuando lo buscan ya no está. No les vendió una torre. Les vendió un secreto. ¿Qué historia te cuento después?

## Cómo se rehace

1. `npm i` en `sistema/motorweb`. Bajar los clips de `CREDITOS.md` con `baja.py` y `bajaf.py` (usan `$PIXABAY_KEY`) y cortarlos con `clips.py <historia>`.
2. Voz: ElevenLabs, voz Will, `eleven_v3`. Pausas y tempo con `voz.py <historia>`; envolvente con `env.py`.
3. Imagen: `node render.mjs <historia> hoja out.jpg 1 2 3` para revisar y `node render.mjs <historia> video mudo.mp4` para generar.
4. Sonido: `musica_<historia>.py` (música propia), `sfx_<historia>.py` (lista de efectos) y `mezcla.py <historia>` (−14 LUFS).
5. `final.sh <historia> salida.mp4`; `oye.py` comprueba que la voz se entiende.

## Aprendido

- Textos centrados en x 540 con ancho máximo de 734 px: así caben en la zona segura (x 86–907, y 230–1459).
- Rango sonoro (LRA) cerca de 7: curvas `DIN` que bajan en lo íntimo y suben en la tensión.
- Cada historia tiene su mundo: televisor y sintetizador (Petrov), mar y chelo (Alvarenga), collage de papel y caper de los años 20 (Lustig).
- Lustig aparece como sombrero, bigote y moño: no se usa ninguna foto de un desconocido como si fuera él.
