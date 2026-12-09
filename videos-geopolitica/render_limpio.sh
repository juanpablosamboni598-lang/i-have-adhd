#!/bin/bash
# Render sin cuadros rotos: con --concurrency>1 Chrome mezcla cuadros (mosaicos). Aquí cada parte es un proceso aparte
# con --concurrency=1, hasta J partes a la vez. Reanuda sola; corta de lanzar tandas al pasar MAX s. Revisa cada parte.
# Uso: F=sr02 V=V44 R=render44 B=<bundle> ./render_limpio.sh ESCENA [J] [MAX]
set -u
I=$1; J=${2:-4}; MAX=${3:-330}; PASO=${PASO:-120}
P=$F/partsC; mkdir -p "$P" "$F/$R"
N=$(cd remotion && timeout 300 npx remotion compositions "$B" --browser-executable=/opt/pw-browsers/chromium 2>/dev/null | awk -v c="$V-$I" '$1==c{print $4}')
[ -n "$N" ] || { echo "sin duración para $V-$I"; exit 1; }
roto(){ python3 - "$1" <<'PY'
import subprocess,sys,numpy as np
out=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','fps=30,scale=192:108,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(out,np.uint8).reshape(-1,108,192).astype(float)
print(int((np.abs(a[:,:72]-a[:,36:]).mean(axis=(1,2))<8).sum()) if len(a) else 999)
PY
}
t0=$(date +%s)
while :; do
  pend=(); for ((a=0; a<N; a+=PASO)); do o=$P/e${I}_$(printf %05d $a).mp4; [ -s "$o" ] || pend+=($a); done
  [ ${#pend[@]} -eq 0 ] && break
  [ $(( $(date +%s)-t0 )) -ge $MAX ] && { echo "pausa: faltan ${#pend[@]} partes de escena $I"; exit 0; }
  for a in "${pend[@]:0:$J}"; do b=$((a+PASO-1)); [ $b -ge $N ] && b=$((N-1)); o=$P/e${I}_$(printf %05d $a).mp4
    ( cd remotion && timeout 900 npx remotion render "$B" $V-$I "../$o.tmp.mp4" --frames=$a-$b --browser-executable=/opt/pw-browsers/chromium --concurrency=1 --crf=18 --timeout=300000 --log=error >/dev/null 2>&1
      cd .. && n=$(roto "$o.tmp.mp4") && if [ "$n" = 0 ]; then mv "$o.tmp.mp4" "$o"; else echo "parte $a con $n cuadros rotos, se repite"; rm -f "$o.tmp.mp4"; fi ) &
  done; wait; echo "tanda lista ($(( $(date +%s)-t0 )) s)"
done
ls "$P"/e${I}_*.mp4 | grep -v tmp | sed 's|^|file ../../|' > "$P/lista$I.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$P/lista$I.txt" -an -c copy "$P/cat$I.mp4" && ffmpeg -v error -y -i "$P/cat$I.mp4" -vf "setpts=N/60/TB" -r 60 -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p "$F/$R/e$I.mp4" && echo "escena $I lista: $(ffprobe -v error -show_entries format=duration -of csv=p=0 $F/$R/e$I.mp4) s, rotos: $(roto $F/$R/e$I.mp4)"
