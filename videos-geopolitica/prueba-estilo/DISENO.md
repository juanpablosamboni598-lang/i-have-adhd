# Diseño de la prueba: "No parpadees" (1080×1920, 30 fps)

Versión 3 (27 dic 2026): corregida lado a lado con los cuadros patrón reales de Niko (n02 y n03). La comparación no va al repo.
Cambios frente a la 2: fondos limpios y en tres cuartos, luz separada de la sombra, sombra lisa en los personajes, poses con gesto, y congelado en color con marco crema y tiza.

## Guion
Narrador (dueño), 140–165 palabras por minuto, con 0,3 s de pausa antes de "Parpadeaste", de "Está a uno" y del silencio:
> No parpadees. / Ese maniquí se mueve. / Estaba a diez metros. / Parpadeaste dos veces. / Está a uno. / Y te arden los ojos.

La última frase es opcional: con `ARDEN=0` (por defecto) ese plano va mudo y el total queda en 9,3–9,9 s; con `ARDEN=1` pasa de 10 s. Lo decide el dueño.

Silencio de 0,95–1,12 s. Don Ramiro (voz de stock): "¿Otra vez jugando con Manolo?"
Recortes frente al encargo: "cuando nadie lo mira" (lo cuenta la imagen) y "ya".

## Tabla por plano
Posición = centro de la cabeza. Escala 1 = 1010 px de alto. Zona útil: x 140–940, y 300–1450. Los tiempos salen de `src/tiempos.json`.

| Plano | Fondo y luz | Personajes y pose | Texto | Sombra y borde de luz |
|---|---|---|---|---|
| **P1** | `g1`: sastrería de noche, cámara girada 25° a la derecha, desenfoque 2. Lámpara de mesa cálida a la derecha | Manolo (535, 650) ×1,52, inclinado 7°, una mano en la coronilla de Nico y la otra rodeándole la cabeza. Nico de espaldas (505, 1230) ×1,02, inclinado −4°, codo izquierdo abierto | — | `#857AA6` a la izquierda; borde crema `#FFE3B0` a la derecha |
| **P2** | `g1`, desenfoque 7. Al final, congelado | Nico (530, 905) ×2,45, cuerpo 4°, cabeza −9°, puño agarrado a la correa. Manos de Manolo borrosas a los lados | — | Igual que P1 |
| **P3** | `g2`: galería de noche, cámara girada −9°, fuga descentrada; escaparate encendido a la izquierda y su reflejo en el suelo. Congelado | Nico de espaldas (428, ~1060) ×0,80, mano en la cadera, cabeza ladeada. Manolo a 10 m (645, ~790), mano en la cadera y otra saludando | **10 m**, y 385 | `#857AA6` a la derecha; borde a la izquierda |
| **P4** | `g3`: galería, cámara girada 10°, foco a 5 (o 10) m. Congelado | Manolo a 5 m (540), inclinado 5°, un brazo abajo y el otro en alto. Párpados de Nico en sombra | **5 m**, y 385 | Igual que P3 |
| **P5** | `g3` luz 5, desenfoque 8. Congelado | Manolo (545, 965) ×2,6, cuerpo −7°, cabeza −10° | **1 m**, tiza roja `#F0606A` | Media cara `#7D7399`, corte limpio por la nariz |
| **P6** | Piel `#F7D6B6` / `#E8B48A` / `#C98D62` en manchas lisas, sin poros ni pelos sueltos | Ojo (540, 900); dos Nicos ×0,55 en x 312 y 768 | — | `#A296C0` |
| **P7** | `g3` luz 5, vacío. Congelado | Cinta suelta | — | — |
| **P8a** | `g4`: la sastrería de día, cámara girada −19°. Sol por el escaparate de la izquierda: haz diagonal en la pared y ventana proyectada en el suelo. Mesa de costura en primer término | Nico (330, ~860) ×0,90, echado atrás, una mano junto a la cara. Ramiro (768, ~760) ×0,86, linterna apuntando a Nico, otra mano en la cadera | — | `#A296C0` a la derecha; sin borde; sombra larga hacia la derecha |
| **P8b** | Igual | Manolo sale de detrás de Ramiro hasta x 558, mano en el hombro de Nico y otra en la cadera; Nico, mano en la cadera, lo mira de reojo | — | Igual |

## Fondo pintado (`pintar.py`)
Dos lugares propios en metros, con semilla fija: una **sastrería** y una **galería comercial antigua**. Hornea 19 PNG (2,7 MB) en unos 30 s.
- **Capas:** `gN_fondo`, `gN_medio` (mesa con lámpara, perchero), `g4_cerca` (mesa de costura). Aparte, `luz` se multiplica (guardada entre 0 y 1,15) y `haz` se suma. La cámara está en `CAM`, igual en `pintar.py` y en `src/Fondo.jsx`: si se cambia una, se cambia la otra.
- **Color:** piedra `#CDBCA8` y cornisa `#D9CBB8`, suelo `#C6B29A` / `#BBA994`, techo `#D3C6B5`, madera `#B87C4C` y `#9A653D`, contraste teal `#5F8A8C` y `#4B7175`, crema `#F1E6CF`, escaparate encendido `#F3C878`.
- **Pieza:** relleno casi liso (±2 %), una sola aguada grande compartida (±5 %) que cruza de una pieza a otra. Sin fibra, tramado ni suciedad. Uno de cada tres sillares cambia un poco de tono y faltan juntas a propósito: son las zonas de descanso.
- **Línea:** relleno × 0,58 en objetos y × 0,78 en juntas; de 1,7 px (lejos) a 4,2 px (cerca).
- **Luz:** día, sombra `(0,87 0,83 0,82)` y sol `(1,08 1,01 0,91)`. Noche, `(0,26 0,30 0,47)` en la sastrería y `(0,23 0,30 0,54)` en la galería, con una sola fuente cálida `(1,12 0,90 0,60)`.

## Reglas
- **Congelado** (`Congelado` en `efectos.jsx`): la imagen conserva el color, baja un 26 % de brillo y aparece un marco crema irregular `#F4EADB` de 24 px, a 52 px de los lados y 96 px de arriba y abajo. Tiza y cinta van fuera y no se oscurecen. Los párpados van dentro del marco.
- **Número:** a tiza, trazo continuo de 11 px (`Tiza` en `Cinta.jsx`), `#F3EADF`, sin contorno.
- **Personajes:** el dibujo no se toca. `sombras.jsx` pone encima UNA forma lisa por volumen (media luna en la cabeza, franja en el torso, media manga, media pierna). El borde de luz va por fuera del contorno y solo del lado de la lámpara.
- **Párpados:** `#4A3440` liso, sombra `#34232F`, línea `#1A1424`, siete pestañas arriba y tres abajo. Esquinas fuera de cuadro: en almendra y color piel parecían una boca.
- **Golpe:** blanco 60/40/20/0 % solo en el fondo y un anillo fino de 5 cuadros. Sin temblor.

## Props para animar
| Prop | Dónde | Qué hace |
|---|---|---|
| `zoom`, `dx`, `dy` | todos | Cámara con paralaje: fondo ×1, medio ×1,15, personaje ×1,3, cerca ×1,5 solo en P8 (`PROF` en `Fondo.jsx`). En P3 Manolo va con el fondo |
| `foco` 0…1 | P1 | La lámpara falla |
| `avance`, `manos` 0…1 | P1 | Manolo se viene encima; las manos bajan (al cuadrado: con 0,5 siguen casi arriba) |
| `apagado` 0…1 | P2, P3 | Entra el congelado: marco crema y −26 % de brillo |
| `escrito` 0…1 | P3 | El número se escribe a tiza |
| `cinta`, `metros`, `rebote` | P3–P5 | Cinta y contador |
| `cierre` | P4, P5, P7 | Párpados: 0 abierto, 1 cerrado, < 0 fuera de cuadro |
| `distancia` | P4 | Más de 7 m usa la luz de 10; si no, la de 5 |
| `caida`, `rojez`, `tiembla`, `lagrima` | P6 | Igual que antes |
| `destello` 0,6→0, `anillo` 0→1 | P8 | Golpe |
| `asoma`, `tocar`, `brazo`, `ramiroTarde`, `nicoTarde`, `ang` | P8 | Manolo sale de detrás de Ramiro; −36° apunta la linterna a Nico (por dentro se le suman 100°, porque Nico ahora está a la izquierda). `brazo` baja también las manos de Nico |

## Comandos
- `PRUEBA_TMP=<carpeta> ./montar.sh provisional`: sin narrador, con tiempos estimados. `PRUEBA_TMP=<carpeta> ./montar.sh final voz.wav`: con la voz del dueño; recalcula todos los cortes. `ARDEN=1` y `ESCALA=0.5` (borrador) son opcionales.
- **Bucle:** los últimos 7 cuadros son P1 antes del cuadro 0; se va la luz y vuelve la primera escena.
- `/home/user/tools/vk-venv/bin/python pintar.py [g1 g4 g2 g3 agua]` repinta el fondo.
- `node cuadros.mjs [P1 …]` rehace muestras y hoja. `node comprobar_personajes.mjs`: 57 piezas idénticas.
- `python medir.py cuadros/P3.png` mide las zonas lisas (umbral ajustado a los tres valores de la guía).

## Pendiente para el programador
- P2 y P3: el marco puede entrar con un pequeño rebote; hoy solo aparece por opacidad. En P3 el número ya se puede escribir con `escrito`.
- P2: con el zoom del final (1,4) el pelo toca el marco; probar 1,25.
- P8: `yNico` y `yRamiro` están pensados para figuras más grandes; bajarlos a unas dos terceras partes. `miradaNico` se usa en valor absoluto en x (mira a la derecha).
- Archivos de `src/pintura/` que ya nadie usa: `g1_luz_dia`, `g1_haz_dia`, `g2_medio`, `g2_cerca`, `g3_fondo`, `g3_medio` y `tiza`.

## Dibujos añadidos que el dueño debería mirar
Los `.py` no los traen: **Nico de espaldas**, poses `empuja`/`susto` de Nico, `acecha`/`garra` de Manolo, manos de Manolo en primer término y el ojo ampliado.
