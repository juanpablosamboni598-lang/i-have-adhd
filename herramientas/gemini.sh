#!/bin/bash
# Pregunta a Gemini sobre un video de YouTube (sin descargarlo) o un archivo. Prueba modelos hasta que uno responda.
# Uso: herramientas/gemini.sh SALIDA.txt URL_o_ARCHIVO "PREGUNTA" [--baja]      Variables: MODELOS, T (segundos por intento)
# La clave NO se escribe: el proxy del entorno la pone. "puesta-por-el-proxy" es un valor de relleno.
# Cupo gratis: unas 20 consultas al dia por modelo; se renueva hacia las 3:00 am de Colombia. 429 = cupo, 502/503 = saturado.
o=$1; s=$2; q=$3; shift 3
for m in ${MODELOS:-gemini-3.8-flash gemini-3.7-flash gemini-3.6-flash gemini-3.5-flash gemini-3-flash-preview gemini-3.5-flash-lite}; do
 GEMINI_API_KEY=puesta-por-el-proxy KIT_GEMINI_MODEL=$m timeout ${T:-560} vk gemini "$s" "$q" "$@" > "$o.tmp" 2> "$o.err" && [ -s "$o.tmp" ] && { echo "[modelo $m]" >> "$o.tmp"; mv "$o.tmp" "$o"; rm -f "$o.err"; echo "ok $m"; exit 0; }
 echo "$m: $(grep -oE '[0-9]{3} [A-Z_]+|quotaId[^,]*' "$o.err" | sort -u | head -3 | tr '\n' ' ')"
done; exit 1
