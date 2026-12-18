# Fichas de referencia de edición

Fuente: 4 clips que el usuario pasó como ejemplo (18/12/2026).
Método: cortes detectados con ffmpeg (scene > 0.3), tiras de fotogramas cada 0.2 s en cortes y transiciones, y medición de audio (EBU R128, energía de graves y agudos, silencios).
Los clips son de otros creadores: **solo se copia la forma de editar**. Nunca se reutilizan sus imágenes ni su audio.

Motor: `engine/editor.py`. Cada técnica tiene su clave en el EDL (ver al final).

---

## R1 · Talking head + tipografía cinética
| | |
|---|---|
| Formato | 576x1024, 25 fps, 32 s |
| Planos | 1 toma fija de plano medio (sujeto centrado, fondo gris liso). Solo 2 cortes. A los 9.4 s el video se encoge a una tarjeta que se va a la izquierda y el texto se arma a la derecha. |
| Ritmo | El "corte" lo hace el texto: cambia cada 0.4-0.8 s. |
| Color | Cálido y suave, piel natural, sombras grises. Contraste bajo. |
| Subtítulos | Centrados al 55-60 % de la altura. Se arman palabra a palabra. Mezcla de fuentes en la misma frase: **serif itálica** para las palabras de unión ("La mayoría", "por un") y **sans negrita grande** para la palabra clave ("de editores", "sus videos"). La clave lleva un brillo de color (morado). Números enormes ("3", "1") y un círculo rojo dibujado a mano en una palabra. |
| Cámara | Fija. El movimiento lo dan el texto y la tarjeta que se encoge. |
| Música | Cama continua sin silencios, baja bajo la voz. -11.7 LUFS, LRA 2.4 (muy comprimido). |
| SFX | Pops y whooshes suaves en cada bloque de texto. |
| Copiar | Mezcla serif itálica + negrita con brillo de color en la clave, armado palabra a palabra, números gigantes. |

## R2 · Documental rápido (noticias)
| | |
|---|---|
| Formato | 576x1024, 30 fps, 76 s |
| Planos | 79 cortes. Mediana 0.77 s, p90 1.5 s. Mezcla de clips de noticias, stock, fotos que saltan sobre fondo y una infografía oscura (globo y cuadrícula con puntos azules). Corchetes de enfoque en las esquinas del sujeto. |
| Ritmo | Un corte por idea (por cada 2-4 palabras). Nunca se queda quieto más de 1.5 s. |
| Color | Natural y contrastado. La infografía es casi negra con azul (#3b8bff). |
| Subtítulos | Pequeños (~4 % de la altura), **serif itálica blanca**, centrados un poco abajo del centro, palabra a palabra. Clave en azul. |
| Cámara | Zooms lentos (Ken Burns) en fotos, el globo gira, la cuadrícula se arma celda a celda. |
| Música | Cama continua, voz adelante. -16.4 LUFS, LRA 1.5. |
| SFX | Whoosh en cada foto que entra y clics en la infografía. |
| Copiar | Cortes de 0.6-1.2 s, subtítulo pequeño en serif itálica con clave azul, corchetes de enfoque, gráfico oscuro con azul. |

## R3 · Editorial (collage sobre blanco)
| | |
|---|---|
| Formato | 1024x576 (horizontal), 30 fps, 64 s |
| Planos | 29 cortes. Mediana 1.03 s, p90 5.6 s. Fondo blanco con frases cortas centradas y fotos que saltan y se apilan en collage (3-6 fotos con escala de rebote). Logos que aparecen uno a uno. Clips a pantalla completa solo para remates. |
| Ritmo | Las fotos entran cada 0.2-0.4 s mientras la voz cuenta. Pausas largas (5 s) en las frases de texto. |
| Color | Blanco y negro editorial. Fotos con su color natural. |
| Subtítulos | Frase completa en serif negra. Palabra clave en **negrita** o con **resaltador amarillo** que se pinta de izquierda a derecha. |
| Cámara | Fija. El movimiento lo dan los rebotes del collage. |
| Música | Cama con pegada de bajo (graves altos, -22.5 dB). -15.2 LUFS, LRA 13.4 (mucha dinámica: silencios y golpes). |
| SFX | Pop en cada foto, golpe grave en los remates. |
| Copiar | Collage de fotos que saltan y se apilan, resaltador que se pinta, golpe grave en el remate. |

## R4 · Vlog cinematográfico
| | |
|---|---|
| Formato | 1024x576 (horizontal), 29.97 fps, 213 s |
| Planos | 109 cortes. Mediana 0.25 s (ráfagas) y p90 4 s (planos largos): alterna ráfagas muy rápidas con planos que respiran. Primerísimos primeros planos (ojo), objeto que levita, figura de juguete, pasillo oscuro con silueta, pizarra de papel con flechas dibujadas. |
| Ritmo | Narrativo lento, con ráfagas de 4-8 cortes de 0.1-0.3 s en los momentos de tensión. |
| Color | Tungsteno cálido contra teal, cuarto oscuro, gran angular, viñeta fuerte. |
| Subtítulos | Pocos. Título grande "3:" en rojo sobre negro con un esqueleto recortado. Palabras sueltas sobre la imagen ("metacognición") en sans blanca, centradas. La palabra clave cambia de color (rojo) y de tamaño. |
| Cámara | Movimientos lentos de mano, rack focus, objetos en primer plano. |
| Música | Ambiente con graves fuertes (picos de -1.6 dB). -18.9 LUFS, LRA 7.5. |
| SFX | Golpes graves, risers antes de las ráfagas, sonido diegético. |
| Copiar | Ráfagas de cortes muy cortos, pantalla negra con recorte del sujeto y número gigante de color, palabra sola sobre la imagen. |

---

## Reglas comunes (lo que se repite en los 4)
1. **El texto se arma palabra a palabra al centro**, nunca un bloque fijo abajo.
2. **Dos fuentes**: serif itálica para las palabras de unión y sans negrita para la clave. La clave cambia de color (en nuestro estilo frío, **azul**).
3. **Nunca más de 1.5 s sin que algo cambie**: corte, foto nueva, palabra nueva o zoom.
4. **Cama musical continua**, sin silencios totales salvo la pausa dramática.
5. **Golpe grave** en cada remate. Pop o whoosh en cada elemento que entra.
6. Gráficos propios (collage, corchetes, resaltador, número gigante) para variar entre clip y clip.

## Cómo se usa en el motor (claves del EDL)
| Técnica | Clave |
|---|---|
| Subtítulo mixto serif + negrita con brillo | `sub_style: "ref"`, `sub_y`. En `words`, `1` = clave (negrita azul con brillo) y `"h"` = resaltador |
| Clave en línea aparte, debajo | `"stack": true` en el sub |
| Collage de fotos que saltan | `pops: [{img, t, t1, x, y, w, rot}]` (img = PNG o JPG, con alfa si es recorte) |
| Corchetes de enfoque | `brackets: [[t0, t1, cx, cy, w, h]]` (fracciones de la pantalla) |
| Ráfaga de cortes | Planos de 0.15-0.3 s seguidos en `shots` |
| Número gigante | `big` con `size` 300-420 |
