#!/bin/bash
# Kit audiovisual para Claude Code. Idempotente: se puede correr muchas veces.
#   bash kit-video/instalar.sh          instala todo (≈3-5 min la primera vez)
#   bash kit-video/instalar.sh --check  si falta algo, instala en segundo plano (log: /tmp/kit-video.log)
set -u
KIT="$(cd "$(dirname "$0")" && pwd)"
MARCA=/opt/kit-video/.instalado-v1
log(){ echo "[kit-video] $*"; }

if [ "${1:-}" = "--check" ]; then
  if [ -f "$MARCA" ] && command -v ffmpeg >/dev/null && command -v yt-dlp >/dev/null; then log "listo (vk doctor para detalles)"; exit 0; fi
  log "faltan herramientas: instalando en segundo plano (tail -f /tmp/kit-video.log)"
  nohup bash "$KIT/instalar.sh" >/tmp/kit-video.log 2>&1 &
  exit 0
fi

SUDO=""; [ "$(id -u)" != 0 ] && command -v sudo >/dev/null && SUDO="sudo"
export DEBIAN_FRONTEND=noninteractive

# 1) Sistema: FFmpeg (con libass), OCR en español, fuentes — en paralelo con Python
( $SUDO apt-get update -qq && $SUDO apt-get install -y -qq --no-install-recommends \
    ffmpeg tesseract-ocr tesseract-ocr-spa fonts-inter fonts-dejavu-core fonts-noto-color-emoji >/dev/null \
  && log "apt OK" ) || log "AVISO: apt falló" &
APT=$!

# 2) Python: descargar, transcribir, analizar, Gemini, recortes (rembg)
PIP="python3 -m pip install -q --break-system-packages"
command -v uv >/dev/null && PIP="uv pip install -q --system --break-system-packages"
$PIP "yt-dlp[default,curl-cffi]" yt-dlp-ejs faster-whisper "scenedetect[opencv-headless]" librosa soundfile \
     google-genai requests pytesseract pillow numpy scipy rembg onnxruntime \
  && log "pip OK" || log "AVISO: pip falló en parte"

# 3) yt-dlp: usar Node 22 (ya viene en Claude Code) para los retos JavaScript de YouTube
mkdir -p /etc && printf -- "--js-runtimes node\n--no-mtime\n" | $SUDO tee /etc/yt-dlp.conf >/dev/null

# 4) Modelo Whisper precargado (queda en la copia del entorno)
MODEL="${KIT_WHISPER_MODEL:-large-v3-turbo}"
python3 -c "from faster_whisper import WhisperModel; WhisperModel('$MODEL', device='cpu', compute_type='int8')" \
  >/dev/null 2>&1 && log "whisper $MODEL OK" || log "AVISO: no se pudo bajar whisper $MODEL (red?)"

wait $APT

# 5) Skill + comando vk a nivel de usuario (sirve en CUALQUIER rama del repo)
mkdir -p ~/.claude/skills/video /opt/kit-video
cp -f "$KIT"/skill/video/* ~/.claude/skills/video/
chmod +x ~/.claude/skills/video/vk.py
$SUDO ln -sf ~/.claude/skills/video/vk.py /usr/local/bin/vk
touch ~/.claude/CLAUDE.md
if ! grep -q "KIT-VIDEO" ~/.claude/CLAUDE.md; then cat >> ~/.claude/CLAUDE.md <<'EOF'

<!-- KIT-VIDEO -->
## Kit audiovisual (instalado por el entorno)
- Para cualquier tarea con video/audio usa la Skill `video` y el comando `vk` (`vk --help`). Empieza con `vk doctor` si algo falla.
- Ver = `vk hoja` y mirar los PNG con Read. Oír = `vk transcribir` / `vk audio`. Movimiento+sonido o links de YouTube = `vk gemini`.
- Videos verticales: nada pegado a los bordes, todo lo importante centrado. SFX bajitos (15% menos que el mix anterior).
- NexLev y vidIQ cuestan créditos: solo de respaldo y avisando antes.
EOF
fi

command -v ffmpeg >/dev/null && command -v yt-dlp >/dev/null && $SUDO touch "$MARCA"
python3 ~/.claude/skills/video/vk.py doctor 2>/dev/null | head -30 || true
exit 0
