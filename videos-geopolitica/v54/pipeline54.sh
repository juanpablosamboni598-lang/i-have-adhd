#!/bin/bash
# v54 · todo después del guion: espera la voz → línea de tiempo → mezcla → render por partes → unir → codificar → QC.
# Uso: nohup ./pipeline54.sh > pipeline.log 2>&1 &   (reanuda: cada paso salta lo que ya está hecho)
set -u; cd "$(dirname "$0")"
PY=/home/user/tools/qwen-venv/bin/python
while pgrep -f "voces54.py" >/dev/null; do sleep 60; done
$PY -I voces54.py | tail -1                       # rellena lo que falte y escribe duraciones.json
python3 -I timeline54.py
$PY -I mezcla54.py | tail -1
until ./render54.sh 4 300 | tail -1 | grep -q "todas las partes listas"; do sleep 5; done
./render54.sh unir
ffmpeg -v error -y -i mudo.mp4 -i mezcla.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 1180k -maxrate 1600k -bufsize 3000k -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart anonuevo_v54.mp4
python3 -I -c "import json;tl=json.load(open('../remotion/src/nuevo/v54tl.json'));json.dump({'scenes':[{'start':p['a']} for p in tl['planos']]},open('qc_tl.json','w'))"
python3 -I ../qc_video.py anonuevo_v54.mp4 qc_tl.json | tail -2
ffprobe -v error -show_entries format=duration,size -of csv=p=0 anonuevo_v54.mp4
ffmpeg -hide_banner -nostats -i anonuevo_v54.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "^\s+(I|Peak):"
echo PIPELINE54 LISTO
