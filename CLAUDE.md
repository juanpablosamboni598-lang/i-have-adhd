# Kit audiovisual (rama kit-video)

Herramientas para que Claude Code vea, escuche, analice, baje y edite videos. Todo gratis salvo lo marcado.
Código en `kit-video/`. Comando: `vk` (Skill `video`).

## Qué incluye
- **FFmpeg** (con libass): cortar, unir, subtitular, mezclar, medir. Probado: 15/15 pruebas OK.
- **Ver**: hojas de fotogramas con tiempo (`vk hoja`) que Claude mira con Read; OCR Tesseract en español (`vk ocr`).
- **Oír**: `vk transcribir` (faster-whisper local; Groq opcional, gratis 8 h/día), `vk silencios`, `vk audio` (beats, golpes, volumen, espectrograma).
- **Comprender**: `vk gemini` — Gemini 3.8 Flash ve el video con su audio y analiza links públicos de YouTube sin descargarlos. Gratis con límites (hasta 8 h/día de YouTube); de pago ≈ $0,75 → $1,50 por millón de tokens desde ene-2027 (< 3 ¢/min).
- **Bajar**: `vk bajar` (yt-dlp + Node 22 + suplantación de navegador para TikTok/IG).
- **Análisis completo**: `vk analizar VIDEO|URL` → `analisis_<nombre>/reporte.md`.

## Instalación permanente (una vez)
1. claude.ai/code → tu entorno → **Network access: Full**
   (o Limited + estos dominios: `*.youtube.com youtube.com youtu.be *.googlevideo.com *.ytimg.com tiktok.com *.tiktok.com *.tiktokcdn.com *.tiktokcdn-us.com *.tiktokv.com instagram.com *.instagram.com *.cdninstagram.com *.fbcdn.net generativelanguage.googleapis.com api.groq.com huggingface.co *.huggingface.co *.hf.co`).
2. Mismo entorno → **Environment variables**: `GEMINI_API_KEY=...` (gratis en aistudio.google.com), opcional `GROQ_API_KEY=...`,
   `BASH_DEFAULT_TIMEOUT_MS=600000`, `BASH_MAX_TIMEOUT_MS=1800000`. **Nunca** poner claves ni cookies en este repo: es público.
3. Mismo entorno → **Setup script**: pegar el contenido de `kit-video/setup-entorno.sh`.
   Instala todo, deja la Skill y `vk` en `~/.claude` (sirven en cualquier rama) y Anthropic guarda la copia ~2 días.
4. Nueva sesión → pedir: `corre vk doctor --completo y la autoprueba`.

Respaldo: en esta rama, `.claude/settings.json` corre `kit-video/instalar.sh --check` al iniciar cada sesión en la nube.

## Límites
Claude no ve ni oye video nativamente (fotogramas + transcripción + Gemini). YouTube puede bloquear descargas desde la nube
(plan B: `vk gemini URL`). Instagram pide cookies. No identifica personas por su cara ni la canción exacta.
NexLev y vidIQ: solo respaldo, avisando antes por créditos.
