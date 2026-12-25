#!/bin/bash
# lanza.sh <m02|r02> <carpeta cuadros> <carpeta voces> <python con bpy> [spp] [esc%]   → 3 procesos, cada uno con 1 de cada 3 cuadros; se puede relanzar y sigue donde iba
cd "$(dirname "$0")" || exit 1
for y in 0 1 2; do HILOS=2 DE=3 YO=$y VOCES=$3 "$4" "$1.py" "$2" - "${5:-4}" "${6:-62}" 2>&1 | grep -E "PLANO|Error|line " & done; wait
