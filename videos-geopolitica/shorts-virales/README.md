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
