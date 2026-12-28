#!/usr/bin/env bash
# Rehace el video y lo deja en $PRUEBA_TMP/no_parpadees_v1.mp4 (audios y mp4 no van al repo).
#   PRUEBA_TMP=<carpeta con voz/final/01…13.wav y voz/ramiro.mp3> ./montar.sh [audio|cuadros|video|todo]
# "cuadros" es reanudable: si se corta, se vuelve a lanzar. Si cambian los tiempos o el dibujo, usar LIMPIO=1.
set -euo pipefail
cd "$(dirname "$0")"; : "${PRUEBA_TMP:?falta PRUEBA_TMP}"; export PRUEBA_TMP HF_HUB_OFFLINE=1; T="$PRUEBA_TMP"; PY=${VENVS:-/home/user/tools}/stt-venv/bin/python; Q=${1:-todo}
if [[ $Q == audio || $Q == todo ]]; then "$PY" audio.py tiempos; "$PY" audio.py mezcla; fi
if [[ $Q == cuadros || $Q == todo ]]; then node render.mjs 1 1; fi
if [[ $Q == video || $Q == todo ]]; then
  ffmpeg -y -v error -framerate 30 -i "$T/cuadros_1/%04d.jpg" -i "$T/mezcla.wav" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset slow -crf 16 -c:a aac -b:a 256k -movflags +faststart "$T/no_parpadees_v1.mp4"
  ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,nb_frames:format=duration,size -of compact "$T/no_parpadees_v1.mp4"
fi
