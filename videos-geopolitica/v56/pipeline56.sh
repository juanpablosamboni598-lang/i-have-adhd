#!/bin/bash
# v56 · todo después del guion: espera la voz → línea de tiempo → mezcla → render por partes → unir → codificar → QC.
# Uso: nohup ./pipeline56.sh > pipeline.log 2>&1 &   (reanuda: cada paso salta lo que ya está hecho)
set -u; cd "$(dirname "$0")"
PY=${PY:-python3}   # necesita numpy
# Voces de los amigos (25 dic): AMIGOS=carpeta con los 5 audios. Sin esa carpeta no sigue, para no caer en las voces automáticas.
[ -n "${AMIGOS:-}" ] && { $PY -I recorta_amigos.py "$AMIGOS" || exit 1; }
[ -s audio/l002.wav ] || { echo "faltan las voces de los amigos: AMIGOS=carpeta ./pipeline56.sh"; exit 1; }
# (todas las voces, narrador incluido, son grabaciones reales: voces56.py ya no se usa)
python3 -I timeline56.py
$PY -I mezcla56.py | tail -1
until ./render56.sh 4 300 | tail -1 | grep -q "todas las partes listas"; do sleep 5; done
./render56.sh unir
ffmpeg -v error -y -i mudo.mp4 -i mezcla.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 1180k -maxrate 1600k -bufsize 3000k -pix_fmt yuv420p -af alimiter=limit=0.84:level=false:attack=2:release=50,aresample=48000 -c:a aac -b:a 160k -shortest -movflags +faststart borras_v56.mp4
python3 -I -c "import json;tl=json.load(open('../remotion/src/nuevo/v56tl.json'));json.dump({'scenes':[{'start':p['a']} for p in tl['planos']]},open('qc_tl.json','w'))"
python3 -I ../qc_video.py borras_v56.mp4 qc_tl.json | tail -2
ffprobe -v error -show_entries format=duration,size -of csv=p=0 borras_v56.mp4
ffmpeg -hide_banner -nostats -i borras_v56.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "^\s+(I|Peak):"
echo PIPELINE56 LISTO
