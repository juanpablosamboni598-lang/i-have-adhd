#!/bin/bash
# Export final para YouTube Shorts / Instagram Reels / TikTok.
# Uso: render_shorts.sh ENTRADA SALIDA.mp4 [AUDIO_EXTERNO]
#   1080x1920, 60 fps, H.264 High 4.2, yuv420p BT.709, CRF 16 con tope 20 Mb/s,
#   GOP de 0,5 s, faststart, AAC 320k 48 kHz, loudness -14 LUFS / -1 dBTP.
# Variables: CRF (16), PRESET (slow), TUNE (animation | film | none), MAXRATE (20M)
set -euo pipefail
in="${1:?ENTRADA}"; out="${2:?SALIDA.mp4}"; ext_audio="${3:-}"
CRF="${CRF:-16}"; PRESET="${PRESET:-slow}"; TUNE="${TUNE:-animation}"; MAXRATE="${MAXRATE:-20M}"
tune=(); [ "$TUNE" != none ] && tune=(-tune "$TUNE")

vf="scale=1080:1920:force_original_aspect_ratio=decrease:flags=lanczos,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=black,fps=60,setsar=1,format=yuv420p"
inputs=(-i "$in"); amap=(-map 0:v:0)
if [ -n "$ext_audio" ]; then inputs+=(-i "$ext_audio"); amap+=(-map 1:a:0)
elif ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$in" | grep -q .; then amap+=(-map 0:a:0)
else inputs+=(-f lavfi -i anullsrc=r=48000:cl=stereo); amap+=(-map 1:a:0 -shortest); fi

ffmpeg -hide_banner -loglevel error -stats -y "${inputs[@]}" "${amap[@]}" \
  -vf "$vf" \
  -c:v libx264 -preset "$PRESET" "${tune[@]}" -crf "$CRF" -maxrate "$MAXRATE" -bufsize 40M \
  -profile:v high -level:v 4.2 -g 30 -keyint_min 30 -sc_threshold 0 -bf 2 \
  -x264-params "aq-mode=3" \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv \
  -af "loudnorm=I=-14:TP=-1:LRA=11,aresample=48000" \
  -c:a aac -b:a 320k -ar 48000 -ac 2 \
  -movflags +faststart "$out"
ffprobe -v error -show_entries stream=codec_name,profile,width,height,r_frame_rate,pix_fmt,bit_rate,sample_rate -of compact "$out"
