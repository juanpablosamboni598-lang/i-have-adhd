#!/usr/bin/env bash
# Rehace prueba_estilo.mp4 de principio a fin. Uso: PRUEBA_TMP=<carpeta temporal> QWEN_PATH=<modelo> MIVOZ=<carpeta con sr_*.wav> ./montar.sh
# Las voces solo se generan si faltan en $PRUEBA_TMP/voz. Los audios y el mp4 no van al repo.
set -euo pipefail
cd "$(dirname "$0")"; : "${PRUEBA_TMP:?falta PRUEBA_TMP}"; export PRUEBA_TMP; V=${VENVS:-/home/user/tools}; mkdir -p "$PRUEBA_TMP/voz"
[ -s "$PRUEBA_TMP/voz/narrador.wav" ] || HF_HUB_OFFLINE=1 "$V/qwen-venv/bin/python" voz.py narr
[ -s "$PRUEBA_TMP/voz/ramiro.mp3" ] || "$V/tts-venv/bin/python" voz.py ramiro
"$V/stt-venv/bin/python" audio.py tiempos
"$V/stt-venv/bin/python" audio.py mezcla
node render.mjs
ffmpeg -y -v error -framerate 30 -i "$PRUEBA_TMP/cuadros/%04d.jpg" -i "$PRUEBA_TMP/mezcla.wav" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset slow -crf 16 -c:a aac -b:a 256k -shortest -movflags +faststart prueba_estilo.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,nb_frames:format=duration,size -of compact prueba_estilo.mp4
