#!/bin/bash
# final.sh <historia> <salida.mp4> : imagen + audio → entrega (H.264 1080x1920 30 fps, AAC 256k)
ffmpeg -v error -y -i $1/mudo.mp4 -i $1/audio.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -maxrate 9M -bufsize 18M -profile:v high -pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$2" && echo "OK $2"
