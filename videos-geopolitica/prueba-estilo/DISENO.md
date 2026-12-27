# Diseño de la prueba: "No parpadees" (1080×1920, 30 fps)

Versión 2: acabado pintado, con las filas 1–7 y 10–13 de la sección 12 de `analisis/guia_estilo.md`. Las filas 8 y 9 (movimiento y cámara) están en `src/montaje.jsx`.
**Pendiente:** la comparación lado a lado con los cuadros patrón; los videos de la referencia no estaban. No se ha simulado.

## Guion
Narrador (dueño), 140–165 palabras por minuto, con 0,3 s de pausa antes de "Parpadeaste", de "Está a uno" y del silencio:
> No parpadees. / Ese maniquí se mueve. / Estaba a diez metros. / Parpadeaste dos veces. / Está a uno. / Y te arden los ojos.

La última frase es opcional: con `ARDEN=0` (por defecto) ese plano va mudo y el total queda en 9,3–9,9 s; con `ARDEN=1` pasa de 10 s. Lo decide el dueño.

Silencio de 0,95–1,12 s. Don Ramiro (voz de stock): "¿Otra vez jugando con Manolo?"
Recortes frente al encargo: "cuando nadie lo mira" (lo cuenta la imagen) y "ya".

## Tabla por plano
Posición = centro de la cabeza. Escala 1 = 1010 px de alto. Zona útil: x 140–940, y 300–1450. Los tiempos salen de `src/tiempos.json`.

| Plano | Fondo y luz | Personajes | Texto | Sombra y borde |
|---|---|---|---|---|
| **P1** | `g1` noche, desenfoque 4. Lámpara a 3,7 m | Detrás y arriba, Manolo (540, 610) ×1,72, crece y se inclina al fallar la lámpara, garras en alto que bajan a la cabeza de Nico. Delante y abajo, Nico de espaldas (540, 1325) ×1,3 | — | Manolo `#8A80A8` a la derecha; Nico a contraluz `#A89EC4`; borde `#FFD596` |
| **P2** | `g1` noche, desenfoque 10, gris con `apagado` | Nico (540, 880) ×2,85 a todo color; manos de Manolo borrosas | — | `#9C92B8`; borde `#FFDFA6` arriba a la izquierda |
| **P3** | `g2`, nítido, gris 88 %. Foco a 10 m | Nico de espaldas en z 0; Manolo en z 10 m, gris | **10 m**, y 385 | Nico a contraluz `#B2A9CA`; sombra de Manolo hacia cámara |
| **P4** | `g3` luz 5 (o 10), gris | Manolo a 5 m, "acecha", gris. Párpados de Nico a color | **5 m**, y 385 (igual en P3, P4 y P5) | `#8A80A8`; sombra proyectada hacia cámara |
| **P5** | `g3` luz 5, desenfoque 10, gris | Manolo (540, 985) ×2,75, cabeza −8°, gris | **1 m**, tiza roja `#F0606A` | `#7D7399` en media cara |
| **P6** | Piel `#F7D6B6` / `#E8B48A` / `#C98D62` en manchas de borde duro + aguada | Ojo (540, 900); dos Nicos ×0,55 en x 312 y 768 | — | `#B0A7C8` |
| **P7** | `g3` luz 5, gris, vacío | Cinta suelta a color | — | — |
| **P8a** | `g1` día, nítido. Luz de los escaparates de la izquierda | Ramiro (650, 590) ×1,22 detrás; Nico (540, 1190) ×1,3 delante | — | `#B0A7C8` a la derecha; sin borde de luz; sombra larga en el suelo |
| **P8b** | Igual | Manolo sale de detrás de Ramiro hasta (355, 862) ×1,15, mano en el hombro de Nico | — | Igual |

## Fondo pintado (`pintar.py`)
Pasillo de centro comercial propio, en metros, con semilla fija. Hornea 19 PNG en `src/pintura/` (unos 11 MB) y tarda cerca de un minuto. Nada tiembla entre cuadros.
- **Capas:** `gN_fondo` (techo, suelo, paredes), `gN_medio` (pilares, toldos, percheros, plantas), `g2_cerca` (primer término borroso). Aparte, `luz` se multiplica y `haz` se suma, así que el mismo pasillo sirve de noche, congelado y encendido.
- **Albedo:** techo `#C8BAAE`, vigas `#9A7D66`, muro `#D9C2A6`, baldosa `#E3C8A4`/`#CFB18E`, alfombra `#94605A`, ribete `#C9A067`, madera `#A77B5C`, azulejo `#9DAA98`. El acento es el cortavientos de Nico.
- **Pieza:** tono ±5 %, aguada de 4 escalones, fibra en la dirección de la pieza y pigmento en el borde. **Línea:** relleno × 0,6, de 1,8 px (lejos) a 5,6 px (cerca), con desvío, huecos y puntas afinadas.
- **Luz de día:** sombra `(0,70 0,66 0,69)` en el suelo y mancha `(1 0,95 0,87)`. **Noche:** ambiente `(0,27 0,28 0,39)` y tres tonos de borde irregular hasta `(1 0,87 0,66)`.

## Reglas
- **Número:** a tiza, trazo propio de 15 px (`Tiza` en `Cinta.jsx`), blanco cálido `#F3EADF`, sin borde; solo un polvo oscuro difuso detrás.
- **Congelado:** `grayscale(0,88)` en fondo y Manolo. Nico, la cinta y el ojo conservan su color. Sin tinte.
- **Personajes:** el dibujo no se toca. `sombras.jsx` pone encima la sombra violeta en multiply, recortada a la silueta, del lado contrario a la luz.
- **Golpe:** blanco 60/40/20/0 % solo en el fondo y un anillo fino de 5 cuadros. Sin temblor.

## Props para animar
| Prop | Dónde | Qué hace |
|---|---|---|
| `zoom`, `dx`, `dy` | todos | Cámara con paralaje: fondo ×1, medio ×1,15, personaje ×1,3, cerca ×1,5 (`PROF` en `Fondo.jsx`). En P3 Manolo va con el fondo |
| `foco` 0…1 | P1 | La lámpara falla |
| `avance`, `manos` 0…1 | P1 | Manolo se viene encima; las manos bajan |
| `apagado` 0…1 | P2 | Entra el gris |
| `escrito` 0…1 | P3 | El número se escribe a tiza |
| `cinta`, `metros`, `rebote` | P3–P5 | Cinta y contador |
| `cierre` | P4, P5, P7 | Párpados: 0 abierto en almendra, 1 cerrado, < 0 fuera de cuadro |
| `distancia` | P4 | Más de 7 m usa la luz de 10; si no, la de 5 |
| `caida`, `rojez`, `tiembla`, `lagrima` | P6 | Igual que antes |
| `destello` 0,6→0, `anillo` 0→1 | P8 | Golpe |
| `asoma`, `tocar`, `brazo`, `ramiroTarde`, `nicoTarde`, `ang` | P8 | Manolo sale de detrás de Ramiro; −36° apunta la linterna a Nico |

## Comandos
- `PRUEBA_TMP=<carpeta> ./montar.sh provisional`: sin narrador, con tiempos estimados. `PRUEBA_TMP=<carpeta> ./montar.sh final voz.wav`: con la voz del dueño; recalcula todos los cortes. `ARDEN=1` y `ESCALA=0.5` (borrador) son opcionales.
- **Bucle:** los últimos 7 cuadros son P1 antes del cuadro 0; se va la luz y vuelve la primera escena.
- `/home/user/tools/vk-venv/bin/python pintar.py [g1 g2 g3 agua]` repinta el fondo.
- `node cuadros.mjs [P1 …]` rehace muestras y hoja. `node comprobar_personajes.mjs`: 57 piezas idénticas.
- `python medir.py cuadros/P3.png` mide las zonas lisas (umbral ajustado a los tres valores de la guía).

## Dibujos añadidos que el dueño debería mirar
Los `.py` no los traen: **Nico de espaldas**, poses `empuja`/`susto` de Nico, `acecha`/`garra` de Manolo, manos de Manolo en primer término y el ojo ampliado.
