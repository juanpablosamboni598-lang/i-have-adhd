#!/bin/bash
# v54 · render por partes de V54 (videoN4.jsx): cada parte es un proceso aparte con --concurrency=1 (con más, Chrome mezcla
# cuadros), J partes a la vez. Reanuda sola (salta las partes hechas) y repite una parte si sale con mosaicos.
# Uso: ./render52.sh [J] [PASO]   ·   luego: ./render52.sh unir
set -u
cd "$(dirname "$0")"
P=partes; mkdir -p "$P"
B=bundle54
if [ "${1:-}" = "unir" ]; then
  ls "$P"/p_*.mp4 | sort | sed "s/^/file '/;s/$/'/" > partes.txt
  ffmpeg -v error -y -f concat -safe 0 -i partes.txt -c copy mudo.mp4 && echo "mudo.mp4 listo"; exit 0
fi
J=${1:-4}; PASO=${2:-300}
[ -d "$B" ] || (cd ../remotion && npx remotion bundle src/nuevo/videoN4.jsx --out-dir ../v54/$B --log=error) || exit 1
N=$(cd ../remotion && npx remotion compositions ../v54/$B 2>/dev/null | awk '$1=="V54"{print $4}')
[ -n "$N" ] || { echo "sin duración"; exit 1; }
roto(){ python3 - "$1" <<'PY'
import subprocess,sys,numpy as np
out=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','fps=30,scale=192:108,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(out,np.uint8).reshape(-1,108,192).astype(float)
print(int((np.abs(a[:,:72]-a[:,36:]).mean(axis=(1,2))<8).sum()) if len(a) else 999)
PY
}
echo "V54: $N cuadros, partes de $PASO, $J a la vez"
while :; do
  pend=(); for ((a=0; a<N; a+=PASO)); do o=$P/p_$(printf %05d $a).mp4; [ -s "$o" ] || pend+=($a); done
  [ ${#pend[@]} -eq 0 ] && { echo "todas las partes listas"; break; }
  for a in "${pend[@]:0:$J}"; do b=$((a+PASO-1)); [ $b -ge $N ] && b=$((N-1)); o=$P/p_$(printf %05d $a).mp4
    ( cd ../remotion && timeout 1500 npx remotion render ../v54/$B V54 "../v54/$o.tmp.mp4" --frames=$a-$b --concurrency=1 --crf=18 --timeout=300000 --log=error >/dev/null 2>&1
      cd ../v54 && n=$(roto "$o.tmp.mp4") && if [ "$n" -le 15 ]; then mv "$o.tmp.mp4" "$o"; else echo "parte $a: $n cuadros rotos, se repite"; rm -f "$o.tmp.mp4"; fi ) &
  done; wait; echo "tanda lista: $(ls $P/p_*.mp4 2>/dev/null | wc -l) partes"
done
