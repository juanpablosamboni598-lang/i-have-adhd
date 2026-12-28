#!/bin/bash
# entrega.sh <video_mudo.mp4> <mezcla.wav> <salida.mp4>: une, exporta para Shorts y mide.
ffmpeg -v error -y -i "$1" -i "$2" -map 0:v -map 1:a -c:v libx264 -crf 18 -preset fast -profile:v high -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest "$3"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 "$3"
ffmpeg -hide_banner -i "$3" -vf "freezedetect=n=0.001:d=1.0" -af ebur128=peak=true -f null - 2>&1 | grep -E "freeze_start|  I:|Peak:" | tail -4
