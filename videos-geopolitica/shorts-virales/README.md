# Shorts virales (sesión 14 dic 2026)

Pedido del dueño: Shorts y Reels basados en los virales más recientes de cualquier nicho. Fórmula copiada, guion propio, estilo parecido pero distinto en cada video (excepción al estilo único, solo para estos Shorts).

## Referencias (Shorts de la semana, vistas / suscriptores)
- a01 ← Rayo Clips "El ladrón de pan que venció el juego mortal del rey" (369 mil / 1.000). Acertijo narrado, monigotes 2D en castillo.
- a02 ← Diário do Bento "La ciudad donde quien deja el portón abierto pierde su casa" (670 mil, 1 semana). Primera persona, mundo con una regla.
- pendiente ← USA Studios "She Fought for $30 an Hour…" (1,29 M / 2.550). Ironía en 31 s con diálogo; copiar la fórmula con temas no políticos.

Búsqueda: yt-dlp en los resultados de YouTube con filtro "esta semana" (sin bajar videos) + suscriptores del canal; análisis con `vk gemini URL` (sin descargar).

## Herramientas (shorts-virales/herramientas)
- `voz.py`: voz clonada con Qwen3-TTS 1.7B Base local. Muestra en /home/user/voz/ref_narr.wav (no va al repo).
- `datos.py`: une voces (TEMPO=1.06), Whisper por palabra, escribe remotion/src/data<ID>.json.
- `musica_fabula.py`: música propia.  `mezclar.py`: voz + música con ducking + SFX CC0 de sfx_lib (bajos).
- Render: `npx remotion render src/acertijoA01.jsx A01 salida.mp4 --concurrency=1`.

## v2 (estilo rechazado → rehecho)
El dueño rechazó el estilo de a01 v1 ("parece PowerPoint"). Nuevo proceso:
- Referencias: 13 Shorts virales de estilos distintos analizados con `vk gemini` (lista y notas fuera del repo). a01 copia el estilo
  "stickmen de neón en cuarto oscuro + HUD + franja de peligro" de un Short de acertijos (711 k vistas, canal de 5,5 k); a02 irá en cutout 2D con fondos detallados.
- Motor `remotion/src/neonA01.jsx` (60 fps): esqueleto articulado con poses fundidas por resorte y ciclo de paso/carrera ligado a la distancia,
  cámara con resorte (latigazos con desenfoque de movimiento, cortes a negro, sacudidas), parallax de 3 capas, conos de luz con polvo,
  esquirlas, calor, flashes, texto cinético por palabra y textos integrados (letreros de neón, globos, tableros). Fuentes Anton y Oswald (OFL) en `remotion/public/fonts`.
- Voz expresiva: `voz2.py` genera 2 tomas por línea (xvec neutra + ICL con una muestra de la misma emoción), `elegir_voz.py` filtra con Whisper y elige con Gemini;
  `datos.py` acepta `pausa` y `tempo` por línea y `FPS=60`.
- Música propia `musica_synth.py` (synthwave de suspenso 132 BPM, como la referencia). SFX en capas `sfx_neon.py` con los mismos anclajes que el motor.
- `mezclar.py`: normaliza la voz en un paso aparte (dentro del grafo, `loudnorm` cortaba los últimos segundos) y masteriza a −14 LUFS.

## a03 (estilo Zost copiado al 100 %, dibujado a mano)
- Motor `remotion/src/zostA03.jsx`, sin IA de imágenes por decisión del dueño. Ficha en `estilos/FICHA_ESTILO_CUTOUT_ZOST.md`.
- Música `musica_zost.py` (electrónica suave a 112 BPM) y SFX `sfx_zost.py`, con los mismos anclajes que el motor.
- **Render solo con `--concurrency=1`.**
  - Con 3 procesos, Chromium rompió ~1/3 de los cuadros (imagen repetida en mosaico) en los planos con desenfoques grandes. Las fotos sueltas salían bien.
  - Para revisar, pasar `detecta.py` y mirar los cuadros marcados antes de entregar.
