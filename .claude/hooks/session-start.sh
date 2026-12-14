#!/bin/bash
# Reinstala las herramientas de ahorro de tokens y de video en cada sesión.
# Idempotente: si ya está instalado, lo salta.
set -euo pipefail
cd "${CLAUDE_PROJECT_DIR:-$(dirname "$0")/../..}"

BIN="$HOME/.local/bin"; mkdir -p "$BIN"
MODELS="$HOME/.cache/av-models"; mkdir -p "$MODELS"
RTK_VERSION="1.3.0"

# 1) rtk: comprime la salida de comandos (git, ls, grep, tests...) antes de que llegue al contexto
if ! "$BIN/rtk" --version 2>/dev/null | grep -q "$RTK_VERSION"; then
  tmp="$(mktemp -d)"
  curl -fsSL -o "$tmp/rtk.tgz" "https://github.com/rtk-ai/rtk/releases/download/v${RTK_VERSION}/rtk-x86_64-unknown-linux-musl.tar.gz"
  tar xzf "$tmp/rtk.tgz" -C "$tmp" && install -m 755 "$tmp/rtk" "$BIN/rtk" && rm -rf "$tmp"
fi

# 2) ccusage: mide tokens y costo por sesión
command -v ccusage >/dev/null 2>&1 || npm install -g --silent ccusage >/dev/null 2>&1 || true

# 3) Escalado de ilustraciones: torch (CPU) + spandrel (carga Real-ESRGAN y otros modelos)
if ! python3 -c "import torch, spandrel" 2>/dev/null; then
  python3 -m pip install -q --index-url https://download.pytorch.org/whl/cpu torch torchvision
  python3 -m pip install -q spandrel
fi
for m in v0.2.2.4/RealESRGAN_x4plus_anime_6B v0.1.0/RealESRGAN_x4plus; do
  [ -s "$MODELS/${m#*/}.pth" ] || curl -fsSL -o "$MODELS/${m#*/}.pth" \
    "https://github.com/xinntao/Real-ESRGAN/releases/download/$m.pth"
done

# 4) Herramientas de video del sistema
command -v ffmpeg >/dev/null 2>&1 || { apt-get update -qq && apt-get install -y -qq ffmpeg; }

# 5) Remotion del canal (rama videos-geopolitica): npm install solo si cambió package.json o package-lock.json
R=videos-geopolitica/remotion
if [ -f "$R/package.json" ]; then
  h="$R/node_modules/.session-start.sha256"
  if ! sha256sum --check --status "$h" 2>/dev/null; then
    rm -f "$h"
    (cd "$R" && npm install --no-audit --no-fund --silent)
    sha256sum "$R/package.json" "$R/package-lock.json" > "$h" 2>/dev/null || rm -f "$h"
  fi
fi

if [ -n "${CLAUDE_ENV_FILE:-}" ]; then
  echo "export RTK_SUPPRESS_HOOK_WARNING=1 RTK_TELEMETRY_DISABLED=1" >> "$CLAUDE_ENV_FILE"
  echo "export PATH=\"$BIN:\$PATH\"" >> "$CLAUDE_ENV_FILE"
  echo "export AV_MODELS=\"$MODELS\"" >> "$CLAUDE_ENV_FILE"
fi
"$BIN/rtk" --version >/dev/null && echo "session-start: rtk, ccusage, upscaler y ffmpeg listos" >&2
