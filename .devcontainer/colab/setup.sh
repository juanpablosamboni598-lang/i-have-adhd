#!/usr/bin/env bash
# Se ejecuta una vez al crear el Codespace: instala gcloud, el CLI oficial de Colab y Claude Code.
set -euo pipefail
AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Google Cloud CLI desde el repositorio oficial de Google
if ! command -v gcloud >/dev/null 2>&1; then
  sudo apt-get update -y
  sudo apt-get install -y apt-transport-https ca-certificates gnupg curl
  curl -fsSL https://packages.cloud.google.com/apt/doc/apt-key.gpg | sudo gpg --dearmor -o /usr/share/keyrings/cloud.google.gpg
  echo "deb [signed-by=/usr/share/keyrings/cloud.google.gpg] https://packages.cloud.google.com/apt cloud-sdk main" \
    | sudo tee /etc/apt/sources.list.d/google-cloud-sdk.list >/dev/null
  sudo apt-get update -y
  sudo apt-get install -y google-cloud-cli
fi

# uv y el CLI oficial de Colab (github.com/googlecolab/google-colab-cli)
command -v uv >/dev/null 2>&1 || curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv tool install --upgrade google-colab-cli

# Claude Code
command -v claude >/dev/null 2>&1 || npm install -g @anthropic-ai/claude-code

# Cargar las credenciales (desde el secreto cifrado) en cada terminal
LINEA=". \"$AQUI/cargar-credenciales.sh\""
grep -qF "$LINEA" "$HOME/.bashrc" || echo "$LINEA" >> "$HOME/.bashrc"

echo "Listo. Siguiente paso: bash .devcontainer/colab/colab-login.sh"
