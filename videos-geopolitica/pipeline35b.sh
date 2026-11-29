#!/bin/bash
# v35: ¿Qué pasaría si pudieras ver el encerrado 7 días en el colegio con tu crush? (index35 lugares+objetos, voz marco3, sting tras el gancho).
cd /home/user/i-have-adhd/videos-geopolitica
F=v35; B=/tmp/claude-0/-home-user-i-have-adhd/b44a631c-aa93-5a06-8553-5375e2a18dfb/scratchpad/b35; OUTF=encerrados_crush_v35.mp4
log(){ echo "[$(date -u +%H:%M)] $*"; }
N=$(python3 -c "import json;print(len(json.load(open('$F/escenas.json'))))")
mkdir -p $F/render35
for pass in 1 2; do for i in $(seq -f %02g 0 $((N-1))); do [ -s $F/render35/e$i.mp4 ] && continue
  (cd remotion && timeout 3600 npx remotion render $B V35-$i ../$F/render35/e$i.mp4 --browser-executable=/opt/pw-browsers/chromium --concurrency=3 --crf=18 --timeout=120000 --log=error >/dev/null 2>../$F/render35/err$i.txt) || { rm -f $F/render35/e$i.mp4; log "escena $i falló"; }
done; done
[ $(ls $F/render35/e*.mp4 | wc -l) -ge $N ] || { log "render incompleto"; exit 1; }
log "render35 listo"
MUSVOL=0.4 SFXREL=1.3 RENDER=render35 VBITRATE=1700k SFXREAL=1 SFXDENS=1.8 SFXVOL=0.85 NOSUBS=1 ./ensamblar_cartoon.sh $F sin_sting.mp4 5
./insertar_sting.sh $F/sin_sting.mp4 $F/timeline.json intro/sting_xseng.mp4 $F/$OUTF && python3 qc_video.py $F/$OUTF $F/timeline.json > $F/qc.txt
log "listo: $(tr '\n' ' ' < $F/qc.txt) duración $(ffprobe -v error -show_entries format=duration -of csv=p=0 $F/$OUTF) tamaño $(stat -c %s $F/$OUTF)"
rm -rf $F/vonly; rm -f $F/crudo.mp4 $F/mudo.mp4 $F/sin_sting.mp4 $F/x264pass-0.log* $F/xs-0.log*
log FINV35
