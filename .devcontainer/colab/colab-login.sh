#!/usr/bin/env bash
# Inicio de sesión oficial de Google para el CLI de Colab (ADC).
# El código de Google lo pegas TÚ en esta terminal; nunca en el chat.
set -euo pipefail
export PATH="$HOME/.local/bin:$PATH"
REPO="juanpablosamboni598-lang/i-have-adhd"
F="/dev/shm/colab-adc-$(id -u).json"
# gcloud y gh trabajan en carpetas temporales EN MEMORIA: nada toca el disco y se borran al salir.
TMPG="$(mktemp -d /dev/shm/gcloud-XXXXXX)"; TMPH="$(mktemp -d /dev/shm/gh-XXXXXX)"
trap 'rm -rf "${TMPG:?}" "${TMPH:?}"' EXIT
export CLOUDSDK_CONFIG="$TMPG"
ADC="$TMPG/application_default_credentials.json"

echo "1) Toca el enlace que sale abajo (se abre en Safari) y entra con TU cuenta de Google."
echo "2) Acepta los permisos. Google te muestra un código."
echo "3) Cópialo y pégalo aquí, en esta terminal, y pulsa Enter."
echo
gcloud auth application-default login --no-launch-browser \
  --scopes=openid,https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/userinfo.email,https://www.googleapis.com/auth/colaboratory

# Copiar las credenciales a su archivo en memoria (solo tu usuario); la carpeta temporal se borra al salir
(umask 077; cp "$ADC" "$F")
export GOOGLE_APPLICATION_CREDENTIALS="$F"
echo "Credenciales en memoria (solo tu usuario puede leerlas)."

echo
read -r -p "¿Guardarlas cifradas en tus secretos de Codespaces para no repetir esto? (s/n) " R
if [ "$R" = "s" ]; then
  echo "GitHub te mostrará un código de 8 letras: ábrelo en Safari (github.com/login/device) y escríbelo allí."
  # El token de GitHub vive solo en la carpeta temporal en memoria y se borra al salir.
  env -u GITHUB_TOKEN GH_CONFIG_DIR="$TMPH" gh auth login -h github.com --web -s codespace:secrets
  env -u GITHUB_TOKEN GH_CONFIG_DIR="$TMPH" gh secret set COLAB_ADC_JSON --user --app codespaces --repos "$REPO" < "$F"
  echo "Guardado como secreto cifrado COLAB_ADC_JSON (solo para este repo). El token de GitHub ya se borró."
fi

echo
echo "Ahora prueba: bash .devcontainer/colab/prueba-colab.sh"
