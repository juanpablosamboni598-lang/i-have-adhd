# Diseño de "No parpadees" (1080×1920, 30 fps)
Mismo estilo que `../prueba-estilo/DISENO.md` (color, línea, sombra, marco, tiza). Aquí solo está lo nuevo. Muestras: `cuadros/hoja.jpg`.

- `src/base.jsx`: registra fondos y letras de tiza, caras de Nico (`CARAS`) y objetos (`Panuelo`, `ManoNico`, `Soplo`, `Mota`, `Rayitas`). **Impórtalo (o `planos.jsx`) antes de usar P1–P8**: sin él, `luz={9}` y `luz={8}` no existen.
- `src/planos.jsx`: los planos. `MUESTRAS` = los 26 cuadros. `src/index.jsx`: composición `Muestras`.
- `node cuadros.mjs [13a …]` rehace muestras y hoja. `/home/user/tools/vk-venv/bin/python pintar.py [g1 g3 g5 g6 g7 g9]` repinta fondos (40 s).

## Planos
Todos aceptan `zoom` (1–1,3), `dx`, `dy` (px), menos `N10`. Lo demás va de 0 a 1 salvo que se diga. Izquierdo y derecho = como se ven en pantalla. (x, y) = centro de la cabeza.

| # | Componente | Fondo y luz | Personajes | Props |
|---|---|---|---|---|
| 1 | `P1` prueba | `g1` noche | — | los de la prueba |
| 2a | `P2` prueba | `g1` | — | los de la prueba |
| 2b | `N2b` | `g6`: sastrería hacia el escaparate, noche; lámpara a la izquierda | Nico (395, 965) ×1,9, tres cuartos; Manolo al fondo (800 → 775) | `pose` 0 o 1 (corte seco), `apagado`, `vuelta` −1…1, `mirada`, `parpadeo` |
| 3 | `N3` | `g5`: entrada; reloj a las 3:00, pizarra "ABRIMOS 9:00", galería detrás | Nico de espaldas (345) a la reja; Manolo (775) | `reja` 0 arriba…1 abajo, `candado`, `asoma` (entra Manolo), `manos` (Nico agarra la reja), `giroManolo`, `giroNico` en grados |
| 4 | `P3` prueba | `g2` | — | los de la prueba |
| 5a | `P4` prueba | `g3` | Manolo a 10, 9 y 8 m | `distancia`, `metros` y **`luz`** con el mismo valor (10, 9 u 8), `cierre` |
| 5b | `N5b` | `g7` desenfoque 6 | Nico (540, 1135) ×1,75 | `escrito` (dos líneas), `subraya`, `traga` (máximo en 0,5), `parpadeo`, `apagado` |
| 6a | `N6a` | `g7` desenfoque 8 | Nico (550, 880) ×2,75 | `idea` (la cara cambia en 0,5; mano y giro son continuos), `parpadeo` |
| 6b, 6c | `N6n` | `g7` desenfoque 6 | Nico (540, 900) ×2,15 | `izq`, `der` (cierre de cada ojo), `orgullo` (> 0,5 sonríe) |
| 6b, 6c contraplano | `N6m` | `g3` luz 8, ×1,75 | Manolo centrado, pie en el aire | `ojo` −1 (cerrado el izquierdo), 1 (el derecho) o 0; `tapa` 0…1 cierra ese lado: media vista queda tras su párpado, en sombra; `cierre` del ojo que mira, `paso`, `distancia` 8 o 9 |
| 7 | `N7` | Arriba `g3` luz 8, con el "8 m" por debajo de la lámpara; abajo viñeta con `g7` | Manolo a 8 m; Nico (540, 1327) ×1,72 | `izq`, `der`, `abre` (entra la viñeta), `metros` (fijo en 8), `rebote` 1–1,12, `paso` |
| 8 | `N8` | `g7` desenfoque 9 | Nico (540, 535) ×6,2; la nariz queda en y 895 | `mota` (cae y se posa), `pica` (rubor y rayitas), `tiembla` −3…3, `bizco`, `aguanta` (> 0,02 abre la boca y baja los párpados) |
| 9 | `P6` prueba | — | — | los de la prueba |
| 10 | `N10` | Párpado `#4A3440` | — | `aire` |
| 11 | `N11` | `g7` desenfoque 3 | Nico (520, 810) ×1,72 | `golpe` (la cara cambia en 0,3), `soplo`, `anillo`, `destello` 0,6→0, `aguanta` |
| 12 | `P5` prueba | `g3` | — | los de la prueba |
| 13a | `N13a` | `g7`: galería de lado, escaparate y farol | Nico (352) y Manolo (756), a 1,78 m de cámara | `mano` (sube), `encoge`, luego `ofrece` (baja con el pañuelo), `calma`, `coge`, `ladea`, `ondea` −1…1 |
| 13b | `N13b` | `g7` desenfoque 5 | Manolo (620, 620) ×1,62; Nico de espaldas (225, 1375); pañuelo en (560, 1030) ×2,35 | `ofrece`, `coge`, `ladea`, `ondea` −1…1 |
| 14 | `N14` (es `P8`) | `g4` día | Manolo quieto, Nico con el pañuelo | los de `P8` y `ondea`; `brazoNico2` mueve la mano del pañuelo |
| 15 | `N15` | `g9`: la cámara de `g6`, de día | Manolo (385, 790) ×1,4; Ramiro (770, 830) ×1,32 | `golpe` 0 separado…1 toca, `toc` (rayitas), `sacude` −4…4 grados, `boca`, `parpadeoRamiro` |
| 16 | `N16` | `g9` desenfoque 6 | Nico (402, 880) ×1,72 | `mira` 0 pañuelo…1 cámara, `escrito` ("?"), `apagado`, `ondea`, `parpadeo` |
| 17 | `N17` | `g1` de día y de noche | Ramiro (530, 1120) ×1,42; Manolo (545, 590) ×1,36 | `cierre` (parpadeo), `aparece`, `noche` sí o no, `foco` (1 → 0,1 se va la luz), `boca` |

**Bucle:** en `N17`, Manolo tiene el sitio, tamaño y brazos de `P1` con `avance={0} manos={0}`. Cambiar a `noche` con `foco` bajo y cortar a `P1`.

## Texto a tiza (`#F3EADF`)
5b: "10 m ÷ 15" y 318, alto 158; "parpadeos" y 512, alto 130; raya `#F0606A`, y 716. 7: "8 m" entre y 350 y 480. 16: "?" y 302, alto 236. Sin contorno, con sombra suave.

## Pañuelo
Tela `#FFFBF0`, borde `#1A1424` de 6, dobladillo `#CDBFA6` a puntadas, sombra violeta. Cuelga del pellizco (0,0) y mide unas 190×210 unidades. En el 16 va fuera del congelado: es lo único que no se oscurece.

## Cambios en `../prueba-estilo/src` (solo añadidos)
- `export` en piezas de `planos.jsx`, `Cinta.jsx` y `Fondo.jsx`; props `luz` en `P4` y `enManoNico` en `P8`.
- `personajes.jsx`: `parpadeo` y `mirada` por ojo, `cejas` por lado, `boca` con SVG propio, `nariz`, `vuelta` (desplaza los rasgos para sugerir tres cuartos) y `piernas` de Manolo. Sin esas props el dibujo es el mismo: 57 piezas idénticas.

## Dibujos añadidos que el dueño debería mirar
Cabeza girada (`vuelta`), pierna de Manolo en el aire, boca abierta de Nico ampliada (8 y 11) y el pañuelo.

## Animación y montaje (`src/montaje.jsx`, composición `Video`)
Los cortes y las palabras salen de `src/tiempos.json`, que escribe `audio.py tiempos` midiendo la voz. Cada plano es una función `(f, n, k)`: cuadro, duración y `k('palabra')`.
- **Total 41,6 s**, 28 planos y la cola de 7 cuadros; mediana 1,37 s; el más largo, 2,8 s.
- **Aire añadido** solo dentro de silencios que ya existían: 0,32 s antes de "y después el otro" y 0,60 s antes de "y te da un pañuelo".
- **2b** es el primer congelado (el 2a no se congela). **3b**: latigazo del reloj a la pizarra, con la cámara de `N3` a ×2.
- **10 → 10b → 11:** párpado cerrado 8 cuadros; Nico coge aire en 11 cuadros y se queda quieto 28 (0,93 s sin imagen ni sonido que se mueva, a propósito), con el color apagado. El estornudo devuelve color, luz y sonido en el mismo cuadro.
- **13c** (nuevo, 0,77 s): los dos se miran con el pañuelo y Nico parpadea dos veces. Usa `N13a`.
- **Cambios de cara** tapados: 6a, 13a y 16 con los ojos cerrados; 11 con el corte.
- **15:** nudillos y sonido en los cuadros `toc1` y `toc2`. **17b:** Manolo aparece con los ojos de Ramiro cerrados del todo.
- **Bucle:** los últimos 7 cuadros son P1 con `f` negativo.

## Sonido (`audio.py mezcla`)
Música propia en re menor a 116: misterio, "el plan" (6–7), corte, trémolo en 12–13a, tres notas tras el pañuelo, paso cómico de día y vuelta del misterio en 17. 24 efectos, grupo ×0,425. El "¡achís!" es ruido filtrado, un golpe grave y `short-video-impact-01`, sin voz.

## Rehacer
`PRUEBA_TMP=<carpeta> ./montar.sh [audio|cuadros|video|todo]`. Los cuadros son reanudables; con cambios de dibujo, `LIMPIO=1`. Borrador: `node render.mjs 3 0.5 [desde] [hasta]`.
