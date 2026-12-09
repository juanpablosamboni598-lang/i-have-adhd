#!/bin/bash
# OBSOLETO: con --concurrency>1 salen cuadros rotos (mosaicos). Usar render_limpio.sh.
# Renderiza una escena en partes cortas (cada llamada < 10 min) para que no muera si el contenedor se pausa.
# Uso: ./render_partes.sh ESCENA [CONC] [MAXSEG]   -> sigue desde la última parte hecha; corta al pasar MAXSEG segundos.
set -u
F=sr01; I=$1; CONC=${2:-3}; MAX=${3:-480}; PASO=${PASO:-300}
B=${SCRATCH:-/tmp}/bsr01d; P=$F/parts43; mkdir -p "$P"
N=$(cd remotion && timeout 300 npx remotion compositions "$B" --browser-executable=/opt/pw-browsers/chromium 2>/dev/null | awk -v c="V43-$I" '$1==c{print $4}')
[ -n "$N" ] || { echo "sin duración para V43-$I"; exit 1; }
t0=$(date +%s)
for ((a=0; a<N; a+=PASO)); do b=$((a+PASO-1)); [ $b -ge $N ] && b=$((N-1))
  o=$P/e${I}_$(printf %05d $a).mp4; [ -s "$o" ] && continue
  [ $(( $(date +%s)-t0 )) -ge $MAX ] && { echo "pausa en frame $a de $N"; exit 0; }
  (cd remotion && timeout 900 npx remotion render "$B" V43-$I "../$o.tmp.mp4" --frames=$a-$b --browser-executable=/opt/pw-browsers/chromium --concurrency=$CONC --crf=18 --timeout=300000 --log=error >/dev/null) && mv "$o.tmp.mp4" "$o" || { echo "falló parte $a"; exit 1; }
  echo "parte $a-$b lista ($(( $(date +%s)-t0 )) s)"
done
ls "$P"/e${I}_*.mp4 | sed 's/^/file /; s|file |file ../../|' > "$P/lista$I.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$P/lista$I.txt" -an -c copy "$P/cat$I.mp4" && ffmpeg -v error -y -i "$P/cat$I.mp4" -vf "setpts=N/60/TB" -r 60 -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p "$F/render43/e$I.mp4" && echo "escena $I lista: $(ffprobe -v error -show_entries format=duration -of csv=p=0 $F/render43/e$I.mp4) s"
