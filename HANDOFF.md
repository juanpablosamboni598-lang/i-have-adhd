# HANDOFF: rama `videos-niko-sinresolver` (28 dic 2026)

Sale de `produccion-videos`. Reglas y decisiones del dueño: `CLAUDE.md`.

## Dónde vamos
| Paso | Estado |
|---|---|
| Análisis de las 5 referencias | Hecho en otras ramas y traído aquí (`analisis/`). Solo dos videos medidos con archivo; el principal, `KucxF6NyP8k`, solo con Gemini: no está en la carpeta del dueño |
| Plantilla de narración | `analisis/plantilla_niko.md`: hecha para largos (L1–L8, medida en dos videos enteros) y para Shorts (S1–S3). Los ejemplos de Shorts aún nombran a los personajes de jxseng |
| Personajes | Rediseñados en `elenco/` (`ELENCO.md`, hojas y código) y enviados. **APROBADOS por el dueño el 28 dic 2026: el diseño no cambia.** Falta pose sentado; accesorios del guion: medio boleto en la gorra de Don Ramiro y «pañuelo» de Manolo |
| Guion | «El museo cuenta tres» (idea aprobada): `largos/museo_tres/GUION.md`, `guion.json` y `SHORTS.md`. Unos 13:00. **APROBADO por el dueño el 28 dic 2026** |
| Planos | `largos/museo_tres/PLANOS.md` y `planos.json`: 380, atados a cada frase; `validar_planos.py` los comprueba |
| Decorados y utilería | Hechos: `motor/fondos/FONDOS.md` (53 cámaras) y `motor/objetos/`. Enviados al dueño |
| Secundarios | Hechos: `elenco/hojas/secundarios.png`. **APROBADOS por el dueño el 31 dic 2026** |
| Voces | **Narrador D elegido por el dueño el 31 dic 2026.** Nico 1 y Don Ramiro 1 son la sugerencia de la sesión: el dueño no se ha pronunciado sobre ellos. Escenas 1–3 grabadas (38 líneas, 103,9 s; texto correcto, actuación sin oír). `voces/grabar.py` es reanudable; las 277 líneas tomarían unas 2 h más. Los audios y las referencias de timbre están fuera del repo |
| Motor de video | Funciona: `motor/video/MOTOR.md`. Escenas 1–3 animadas (**movimiento aprobado por el dueño el 31 dic 2026**). Unos 0,10 s por cuadro con 4 procesos. Flojo: se mueve menos que Niko (1,7 frente a 3,8), planos p032, p037 y p039 oscuros, gorra de p038. Escenas 4–25: solo base automática |
| Largo y Short de prueba | Faltan voces, animación de las escenas 4–25, sonido y control de calidad |

## Técnica
- **2D por código** (React/SVG con Remotion, un cuadro a la vez, 4 procesos). El video 2D de 41,6 s tardó 12 min: unos 0,6 s por cuadro; 12 min de video serían unas 3 h 30 min [E]. El 3D de `videos-niko` tarda 5–6 s por cuadro: no alcanza para 4 largos por semana.
- Motor 2D anterior, solo como punto de partida técnico: rama `estilo-referencia`, `videos-geopolitica/prueba-estilo/` y `videos-geopolitica/no-parpadees/`.
- Diseños viejos de los personajes: rama `verticales-sin-resolver`, `videos-geopolitica/sr01/`. Hay una sola versión.
- Punto débil que hay que superar: los personajes viejos eran piezas que giran, con manos ovaladas.
- **Gemini:** `herramientas/gemini.sh`; unas 20 consultas gratis al día por modelo.

## Agentes (`.claude/agents/`), en orden
trend-researcher → viral-analyzer → scriptwriter → storytelling-director → voice-producer → character-designer → visual-researcher → animator-programmer → sound-designer → video-editor → shorts-optimizer → quality-controller → publisher → results-analyst. Los coordina la sesión principal; no se lanzan dos que editen los mismos archivos. Los otros cinco (`analista-*`, `critico-viral`, `disenador`, `programador`) son de jxseng.

## En pausa
"No parpadees" (41,6 s, rama `estilo-referencia`): el dueño pidió cambios (estornudo y pizarra) y después cambió el encargo. Sin publicar. La idea sirve de base para el primer largo.
