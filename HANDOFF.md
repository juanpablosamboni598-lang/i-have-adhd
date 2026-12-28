# HANDOFF: rama `videos-niko-sinresolver` (28 dic 2026)

Sale de `produccion-videos`. Reglas y decisiones del dueño: `CLAUDE.md`.

## Dónde vamos
| Paso | Estado |
|---|---|
| Análisis de las 5 referencias | Hecho en otras ramas y traído aquí (`analisis/`). Solo dos videos medidos con archivo; el principal, `KucxF6NyP8k`, solo con Gemini: no está en la carpeta del dueño |
| Plantilla de narración | `analisis/plantilla_niko.md`: hecha para largos (L1–L8, medida en dos videos enteros) y para Shorts (S1–S3). Los ejemplos de Shorts aún nombran a los personajes de jxseng |
| Personajes | En diseño: `elenco/`. Esperan la aprobación del dueño |
| Guion, largo y Short de prueba | Sin empezar |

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
