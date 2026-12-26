# Diseño de la prueba: "No parpadees" (1080×1920, 30 fps, 300 cuadros = 10 s)

Colores y medidas del estilo: **estimados** desde `analisis/guia_estilo.md` (lo que vio Gemini, sin fotogramas propios).
**Pendiente:** la comparación lado a lado, hasta que el dueño mande capturas. No se ha simulado.

## Guion
Narrador (dueño), 21 palabras en 7 s = 180 por minuto:
> No parpadees. / Ese maniquí se mueve. / Estaba a diez metros. / Parpadeaste dos veces. / Está a uno. / Y te arden los ojos.

Silencio de 0,9 s. Don Ramiro (voz de stock): "¿Otra vez jugando con Manolo?"
Recortes frente al encargo: "cuando nadie lo mira" (lo cuenta la imagen) y "ya".

## Tabla por plano
Posición = centro de la cabeza. Escala 1 = 1010 px de alto. Zona útil: x 140–940, y 300–1450.

| Plano | Tiempo (cuadros) | Voz | Capas, de atrás hacia delante | Luz | Personajes | Texto | Movimiento previsto |
|---|---|---|---|---|---|---|---|
| **P1** | 0,00–0,90 (0–27) | "No parpadees" | Pasillo de noche a color, desenfoque 5: techo `#313452`, alfombra `#2C1934`, baldosa `#3F3F4E` · Manolo · Nico · manos | Lámpara cálida `#FFC65A` arriba; borde de luz igual; sombra dura `#1B2050` al 42 % | Manolo (540, 690) ×1,95, cabeza −7°, brazos rodeando. Nico de espaldas (540, 1330) ×1,78 | — | Empuje 1→1,06; Manolo `avance` 0→1; la lámpara (`foco`) falla 2 veces |
| **P2** | 0,90–2,00 (27–60) | "Ese maniquí se mueve" | Pasillo desenfoque 9 · motas · Nico · manos de Manolo desenfoque 14 · viñeta | Frontal cálida `#FFD98A` | Nico (540, 880) ×2,85, "asustado", mirada (0, −3) | — | Solo ojos. Al decir "mueve" (cuadro 43) `apagado` 0→1 en 4 cuadros y motas quietas |
| **P3** | 2,00–3,37 (60–101) | "Estaba a diez metros" | Pasillo congelado: techo `#222C4B`, suelo `#343E5B`, alfombra `#1D2645` · cinta `#FFD23F` en el suelo · Manolo · Nico | Un foco a 10 m; `#FFE0A0` de borde | Nico de espaldas en z 0; Manolo en z 10 m (tamaño real por perspectiva), pose normal | **10 m** | Cinta del suelo `cinta` 0→1 en 12 cuadros; número 0→10 en 14–18, parado en "diez", rebote 1→1,12→1; empuje 1→1,04 |
| **P4** | 3,37–4,40 (101–132) | "Parpadeaste dos veces" | Pasillo desde los ojos de Nico: alfombra `#373B5C`, baldosa `#D0D6E6` · Manolo · párpados `#A5765A` / `#785951` | Foco sobre Manolo | Manolo a 5 m, "acecha", cabeza 9° | **5 m** | Abre con 10 m. Parpadeo 1 (`cierre` →1→0,3 en 7 cuadros): `distancia` y `metros` 10→5 estando cerrado. Parpadeo 2 en "veces": acaba cerrado y corta |
| **P5** | 4,40–5,40 (132–162) | "Está a uno" | Pasillo desenfoque 8 · Manolo · viñeta | Sombra dura en media cara, 40 % | Manolo (540, 985) ×2,75, cabeza −8° | **1 m**, rojo | Abre desde negro en 3 cuadros. Manolo no mueve nada: solo empuje 1→1,06. Número con rebote |
| **P6** | 5,40–7,07 (162–212) | "Y te arden los ojos" | Piel `#F7D6B6`→`#C98D62` · rizos · ceja · ojo · 2 Nicos diminutos · lágrima `#8FD8FF` | Plana y cálida, a todo color | Ojo centro (540, 900), 686×842. Minis en x 312 y 768, ×0,55, brazos arriba | — | `rojez` 0→1; `tiembla` ±5 px cada 2 cuadros; lágrima cae; al final `caida` 0,07→1 en 6 cuadros y aplasta a los minis |
| **P7** | 7,07–7,97 (212–239) | **silencio** | El pasillo de P4, vacío: fondo `#495674`, alfombra `#525876` · cinta suelta · párpados | Foco sin nadie debajo | Nadie | — | `cierre` 1→0,2 en 5 cuadros y **quietud total** 22 cuadros. Música cortada |
| **P8a** | 7,97–9,40 (239–282) | "¿Otra vez jugando con Manolo?" | Pasillo encendido: techo `#A09AAF`, baldosa `#CDB697`, alfombra `#A6324A`, letrero `#224B61`, cortina `#8A99AF` · Ramiro · Nico · haz | Todas las lámparas; linterna `#FFF3B0` | Ramiro (655, 640) ×1,28 "decidido", linterna en mano. Nico (450, 1130) ×1,36 "sorprendido" | — | **Golpe en el cuadro 239**: color en 1 cuadro, `golpe` 1→0 en 6, `temblor` ±8 px en 6. Boca de Ramiro `abierta`/`normal` |
| **P8b** | 9,40–10,00 (282–300) | (cola) | Igual; entra Manolo | Igual | Manolo (300, 800) ×1,22, mano en el hombro. Nico "asustado", mirada (−12, 0). Ramiro "sorprendido" | — | `asoma` 0→1 en 5 cuadros; Nico mira **medio segundo tarde**. Corte a P1: el bucle empalma con "No parpadees" |

Son 8 planos (P8 tiene dos estados): media de 1,25 s.

## Reglas
- **Texto:** solo la cinta. Montserrat 900 a 148 px, blanco `#FFFFFF`, borde 12 px `#1A1424`, centro x 540, y 316–512. A 1 m pasa a `#E8344A` con filete blanco. Sin subtítulos: la guía no los confirma.
- **Gráfico propio:** cinta métrica de sastre, 72 px por metro, que se recoge hacia el centro.
- **Congelado:** `Capa apagado` (saturación 1→0,2) y `Tinte` `#46609C` al 50 %, solo en el fondo. Nico, la cinta y el ojo conservan el color; Manolo pierde un 30 %.
- **Noche:** cada color de `PALETA` se mezcla hacia `#141A3C`, menos cerca de un foco.
- **Contorno:** fondo 1–5 px `#12132B`; personajes, el suyo (`#1A1424`).
- **Dibujo de personajes** cada 2–3 cuadros; cámara y fondo a 30 fps.

## Código (`src/`)
| Archivo | Qué hay |
|---|---|
| `personajes.jsx` | `Nico`, `DonRamiro`, `Manolo`. Props: `x y escala giro giroCabeza pose exp mirada parpadeo boca luz`. Nico: `deEspaldas`. Ramiro: `linterna={{ang}}`. `pose` acepta nombre o brazos a medida. Cada `id` debe ser único en el cuadro |
| `mundo.js` | `camara` en metros y `enSuelo(cam, quien, X, Z)` |
| `Pasillo.jsx` | `Pasillo` (`luz` 0–1, `focos`), `Foco`, `PALETA` |
| `Cinta.jsx` | `Cinta` (`metros`, `rebote`), `CintaSuelo` |
| `efectos.jsx` | `Capa`, `Tinte`, `LuzPersonaje`, `Parpados`, `OjoGigante`, `HazLinterna`, `Golpe`, `Motas`, `Vineta` |
| `planos.jsx` | `P1`–`P8` y `PLANOS`; los valores por defecto son los del cuadro de muestra |

- `node cuadros.mjs [P1 P4 …]` rehace los PNG y la hoja, y borra su bundle.
- `node comprobar_personajes.mjs` compara 57 caras y poses con los `.py` de `sr01/`: deben salir idénticas.
- `node_modules` es un enlace a `../remotion/node_modules`, ignorado por git.

## Dibujos añadidos que el dueño debería mirar
Los `.py` no los traen: **Nico de espaldas** (rizos, capucha, bolso en espejo), poses `empuja`/`susto` de Nico y `acecha`/`garra` de Manolo, manos de Manolo en primer término y ojo ampliado con trazo más fino.
