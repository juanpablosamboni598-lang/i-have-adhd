cd /home/user/tiktok-marcas/videos/35-offwhite; Hh=/home/user/i-have-adhd/sistema/herramientas/hoja.py
python3 build.py && cp timeline.json tl_a.json && python3 /home/user/i-have-adhd/sistema/engine/motor/render.py tl_a.json -o previa.mp4 --preview ${1:-0.33} --partes 4
for a in "0 18 h1" "18 36 h2" "36 54 h3" "54 72.6 h4"; do set -- $a; python3 $Hh previa.mp4 $1 $2 0.3 15 128 $3.jpg & done; wait
