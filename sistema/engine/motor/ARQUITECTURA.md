# Motor de edición — diagnóstico y plan

## 1. Diagnóstico de editor.py (538 líneas, un solo archivo)

Flujo actual: lee un EDL JSON → por cada cuadro elige UN plano activo → lo decodifica con un ffmpeg por plano (ShotReader) → aplica efectos fijos en orden fijo → escribe rgb24 a ffmpeg → mezcla audio con numpy → loudnorm.

| Área | Estado | Detalle |
|---|---|---|
| Lectura de clips | Funciona | Un proceso ffmpeg por plano, escala+crop, rampas de velocidad (`local_to_src`). |
| Cámara | Limitado | Solo zoom lineal `push [z0,z1]`, `frame`, `ox/oy` fijos, punch, temblor senoidal. Sin trayectorias ni curvas. |
| Layouts | Limitado | `split`, `band`, `card` son casos especiales dentro del bucle. Cada layout nuevo = otro `elif`. |
| Capas | Falta | Un plano a la vez. `pops` = imágenes encima con animación fija. Sin pila de capas ni orden z. |
| Keyframes | Falta | Ninguna propiedad se anima por keyframes; las animaciones están codificadas (ease de 0.18 s, 0.28 s…). |
| Máscaras / recortes | Falta | rembg instalado pero no usado por el editor. Sin máscaras ni texto detrás del sujeto. |
| Transiciones | Limitado | Corte, whip, flash, glitch, invert por rangos globales. Sin transición con dos planos visibles a la vez. |
| Texto | Funciona / rígido | 3 estilos de subtítulo + `big`. Posición fija, sin keyframes. |
| Color | Funciona | Exposición normalizada por clip, grade frío/natural, viñeta, grano. |
| Audio | Funciona | Voz, música con ducking, SFX, ambientes, loudnorm −14. |
| Planificación | Falta | El EDL se escribe a mano en un script por video. |
| Validación | Mínima | Solo assert de huecos; check_safe.js aparte; comparación visual manual. |
| Rendimiento | Sin medir | ~8 min / 60 s (~0.26 s por cuadro), 1 de 4 núcleos, PIL + numpy float32 a 1080×1920. |

Problema de fondo: **el EDL describe efectos, no una composición.** Cada efecto nuevo exige tocar el bucle central.

## 2. Arquitectura propuesta (incremental, sin romper editor.py)

```
engine/
  editor.py            ← se conserva; los EDL viejos siguen funcionando
  motor/
    analizar.py        ← M1 analizador de referencias (métricas + hoja visual)
    capas.py           ← M2 tipos de capa: video, imagen, color, texto, grupo
    compositor.py      ← M2 render de una pila de capas en un instante t
    kf.py              ← M3 keyframes y curvas para cualquier propiedad numérica
    mascaras.py        ← M4 máscaras (rect, elipse, alfa, rembg) y modos de mezcla
    transiciones.py    ← M4 transiciones entre dos capas o escenas
    planificador.py    ← M5 escenas JSON → timeline de capas (plantillas)
    validar.py         ← M6 preview + reglas automáticas (usa analizar.py)
    render.py          ← CLI timeline → mp4 (reusa el audio de editor.py)
    tests/             ← pruebas reales por módulo (unittest)
```

Modelo nuevo: `escenas → capas`. Cada capa: `t0,t1`, fuente, `z`, transform (`x,y,escala,rot,opacidad,anclaje`), máscara, mezcla, efectos. **Todo valor numérico puede ser un número o keyframes** `[[t, valor, curva], …]`. Un cuadro = recorrer la pila por z y componer. `split`, `card`, `band`, `pops` pasan a ser plantillas del planificador, no código en el bucle.

Compatibilidad: un adaptador convierte un EDL viejo a timeline para comparar ambos motores cuadro a cuadro antes de retirar nada.

## 3. Orden y pruebas

| # | Módulo | Prueba automática | Prueba visual |
|---|---|---|---|
| M1 | Analizador | Video sintético con cortes conocidos, plano quieto, paneo y flash: cortes ±1 cuadro, quieto marcado, paneo medido, flash no cuenta como corte. | Hoja por referencia (miniatura por plano + duración + movimiento) y tabla R2/R3/R5 vs nuestros videos. |
| M2 | Capas + compositor | Pila de 3 capas de color con opacidad y z: píxeles exactos. | Escena con 5 capas moviéndose a la vez. |
| M3 | Keyframes | Interpolación lineal/ease/bezier en puntos conocidos. | Tarjeta con trayectoria, rotación y escala + hoja de cuadros. |
| M4 | Máscaras y transiciones | Alfa aplicado en píxeles exactos; transición a la mitad = mezcla 50 %. | Sujeto recortado con texto detrás; tira de 4 transiciones. |
| M5 | Planificador | JSON de escenas → timeline sin huecos y en zona segura. | Escena "titular + collage + recorte" hecha solo con JSON. |
| M6 | Validación + preview | Detecta a propósito: quieto > 1.5 s, texto fuera de zona, ritmo lento. | Preview baja resolución en segundos + reporte con cuadros que fallan. |
| M7 | Rendimiento | Benchmark cuadros/s antes y después; diferencia de píxel ≤ 2. | Tabla de tiempos. |

Herramientas: Python (numpy, PIL, scipy, onnxruntime/rembg), ffmpeg y Playwright, ya instalados. No hay OpenCV ni torch: el analizador usa numpy + ffmpeg. Si un módulo necesitara algo más, se mide la ventaja antes de proponerlo.

## 4. Estado

| Módulo | Estado | Evidencia |
|---|---|---|
| M1 Analizador | Hecho | 6 pruebas (`tests/test_analizar.py`), hojas en `analisis/` |
| M2 Capas + compositor | Hecho | 18 pruebas de píxel (`tests/test_capas.py`), escena `demos/m2_capas.*` (8 capas, video real, cámara en grupo) |
| M3 Keyframes | Base hecha (lin, ease, in, out, hold, back, vectores) | Falta: bezier, rutas, bucles, desenfoque de movimiento |

Rendimiento M2 (escena de 8 capas, 1080×1920, `bench.py`): v1 numpy 1.56 cuadros/s → PIL `alpha_composite` + `ImageChops` 3.41 cuadros/s, diferencia máx. 2/255.

### Formato de capa (timeline)
`{"tipo": "color|imagen|video|texto|grupo", "t0", "t1", "z", "x", "y", "escala", "rot", "opacidad", "ancla", "mezcla", "sombra": {"blur","opacidad","dx","dy"}}`
- imagen/video: `src`, `ajuste` (ancho|cubrir|contener), `ancho`, `alto`, `radio`, `borde`; video: `desde`, `velocidad`.
- texto: `texto`, `fuente` (black|bold|medium|serif|ruta), `tam` (px a 1080 de ancho), `rgb`, `contorno`.
- grupo: `capas` (hijas con x,y relativos al grupo), `w`, `h`, `fondo`. Mover/escalar el grupo = cámara.
- Keyframes: `[[t_local, valor, curva], ...]` en x, y, escala, rot, opacidad, ancla.
