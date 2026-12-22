#!/bin/bash
# v53 · todo después del guion: espera la voz → línea de tiempo → mezcla → render por partes → unir → codificar → QC.
# Uso: nohup ./pipeline53.sh > pipeline.log 2>&1 &   (reanuda: cada paso salta lo que ya está hecho)
set -u; cd "$(dirname "$0")"
PY=/home/user/tools/qwen-venv/bin/python
while pgrep -f "voces53.py" >/dev/null; do sleep 60; done
$PY -I voces53.py | tail -1                       # rellena lo que falte y escribe duraciones.json
python3 -I timeline53.py
$PY -I mezcla53.py | tail -1
until ./render53.sh 4 300 | tail -1 | grep -q "todas las partes listas"; do sleep 5; done
./render53.sh unir
ffmpeg -v error -y -i mudo.mp4 -i mezcla.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 1180k -maxrate 1600k -bufsize 3000k -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart nochebuena_v53.mp4
python3 -I -c "import json;tl=json.load(open('../remotion/src/nuevo/v53tl.json'));json.dump({'scenes':[{'start':p['a']} for p in tl['planos']]},open('qc_tl.json','w'))"
python3 -I ../qc_video.py nochebuena_v53.mp4 qc_tl.json | tail -2
ffprobe -v error -show_entries format=duration,size -of csv=p=0 nochebuena_v53.mp4
ffmpeg -hide_banner -nostats -i nochebuena_v53.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "^\s+(I|Peak):"
echo PIPELINE53 LISTO
