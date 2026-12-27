#!/usr/bin/env bash
# Rehace el video de principio a fin y lo deja en $PRUEBA_TMP/prueba_estilo_3.mp4 (los audios y el mp4 no van al repo).
#   PRUEBA_TMP=<carpeta> ./montar.sh provisional      sin narrador: tiempos estimados
#   PRUEBA_TMP=<carpeta> ./montar.sh final [voz.wav]  con la voz del dueño. Sin archivo usa $PRUEBA_TMP/voz/narrador.wav o, si falta, la genera (QWEN_PATH y MIVOZ)
# ARDEN=1 incluye "Y te arden los ojos" (por defecto 0: ese plano va mudo). ESCALA=0.5 hace un borrador.
set -euo pipefail
[ $# -lt 2 ] || VOZ=$(realpath "$2")
cd "$(dirname "$0")"; : "${PRUEBA_TMP:?falta PRUEBA_TMP}"; export PRUEBA_TMP HF_HUB_OFFLINE=1; V=${VENVS:-/home/user/tools}; T="$PRUEBA_TMP"; mkdir -p "$T/voz"
case "${1:-}" in
  provisional) modo=provisional ;;
  final) modo=tiempos
    [ -z "${VOZ:-}" ] || ffmpeg -y -v error -i "$VOZ" -ac 1 "$T/voz/narrador_nuevo.wav"
    [ ! -s "$T/voz/narrador_nuevo.wav" ] || mv "$T/voz/narrador_nuevo.wav" "$T/voz/narrador.wav"
    [ -s "$T/voz/narrador.wav" ] || "$V/qwen-venv/bin/python" voz.py narr ;;
  *) echo "Uso: PRUEBA_TMP=<carpeta> ./montar.sh provisional | final [voz.wav]"; exit 2 ;;
esac
[ -s "$T/voz/ramiro.mp3" ] || "$V/tts-venv/bin/python" voz.py ramiro
"$V/stt-venv/bin/python" audio.py "$modo"
"$V/stt-venv/bin/python" audio.py mezcla
node render.mjs 1 "${ESCALA:-1}"
ffmpeg -y -v error -framerate 30 -i "$T/cuadros/%04d.jpg" -i "$T/mezcla.wav" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset slow -crf 16 -c:a aac -b:a 256k -movflags +faststart "$T/prueba_estilo_3.mp4"
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,nb_frames:format=duration,size -of compact "$T/prueba_estilo_3.mp4"
