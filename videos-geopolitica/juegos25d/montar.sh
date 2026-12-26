#!/bin/bash
# montar.sh <m03> <carpeta voces limpias> <carpeta temporal> <salida.mp4>  → 4 procesos a la vez, 1080x1920 a 60 fps, -14 LUFS. Necesita NODE_PATH con @napi-rs/canvas
set -eo pipefail; cd "$(dirname "$0")"; V=$1; VO=$2; X=$3; O=$4; H=../shorts-virales; mkdir -p "$X/mezcla"
export V VO X   # 16 tramos cortos, 4 a la vez: el canvas no devuelve la memoria hasta que el proceso termina
seq 0 15 | xargs -P "${P:-4}" -I{} bash -c 'set -eo pipefail; node --expose-gc "$V.cjs" "$VO" crudo {} 16 | ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s 1080x1920 -r 60 -i - -c:v libx264 -threads 1 -preset veryfast -crf 16 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 "$X/p{}.mp4"'
python3 - "$V" "$X" "$H" <<'P'
import json,sys
V,X,H=sys.argv[1:]; T=json.load(open(f'{V}_tiempos.json')); i,t={},0
for n,d in T['planos']: i[n]=round(t,4); t+=round(d*60)/60
json.dump(dict(planos=i,dur=round(t,4)),open(f'{X}/tiempos.json','w')); S=json.load(open(f'{H}/{V}/sonidos.json')); S['voces']=[[p,s,k,g] for p,s,k,g in T['voces']]; json.dump(S,open(f'{X}/mezcla/sonidos.json','w'))
open(f'{X}/lista.txt','w').write(''.join(f"file 'p{k}.mp4'\n" for k in range(16)))
P
python3 $H/herramientas/audio_juegos.py "$X/mezcla" "$X/tiempos.json" "$VO" "$X/mezcla.wav"
ffmpeg -v error -y -f concat -i "$X/lista.txt" -i "$X/mezcla.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$O"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$O"
