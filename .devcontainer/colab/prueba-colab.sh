#!/usr/bin/env bash
# Prueba real: crea una sesión de Colab, ejecuta Python, trae el resultado y prueba la GPU.
set -uo pipefail
export PATH="$HOME/.local/bin:$PATH"
C="colab --auth=adc"
[ -n "${GOOGLE_APPLICATION_CREDENTIALS:-}" ] || { echo "Falta iniciar sesión: bash .devcontainer/colab/colab-login.sh"; exit 1; }

echo "== 1. Sesión CPU y Python =="
$C new -s prueba || { echo "FALLO: no se pudo crear la sesión"; exit 1; }
echo 'import sys, platform; print("Python", sys.version.split()[0], "en", platform.node()); print("suma =", sum(range(10**6)))' \
  | $C exec -s prueba
$C stop -s prueba

echo "== 2. GPU (T4) =="
if $C new -s gpu --gpu T4; then
  echo '!nvidia-smi --query-gpu=name,memory.total --format=csv' | $C exec -s gpu
  $C stop -s gpu
else
  echo "Tu cuenta no tiene GPU T4 disponible ahora (cuota de Colab o plan)."
fi

echo "== 3. Saldo de Colab =="
$C usage || true
