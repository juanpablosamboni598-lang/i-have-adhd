#!/bin/bash
# sr12 (Sin resolver): motor index54 (= index53 + fx:nieve y THUMBSR12). Narrador: voz del dueño. Render con render_limpio.sh (SOLOPREP=1 para solo voz, datos y bundle).
cd /home/user/i-have-adhd/videos-geopolitica
F=sr12; B=${SCRATCH:-/tmp}/bsr12; OUTF=biblioteca_sr12.mp4
[ -n "$NARRADOR_OK" ] || { echo "Falta confirmar el narrador de Sin resolver con el dueño (NARRADOR_OK=1). No se genera audio."; exit 1; }
log(){ echo "[$(date -u +%H:%M)] $*"; }
N=$(python3 -c "import json;print(len(json.load(open('$F/escenas.json'))))")
[ $(ls $F/audio2/a*.wav 2>/dev/null | wc -l) -ge $N ] || { VOZPRE=dueno THREADS=4 /home/user/tools/qwen-venv/bin/python tts/multivoz.py narr $F >> $F/tts.log 2>&1; /home/user/tools/tts-venv/bin/python tts/multivoz.py pers $F >> $F/tts.log 2>&1; /home/user/tools/stt-venv/bin/python tts/multivoz.py enfasis $F >> $F/tts.log 2>&1; python3 tts/multivoz.py unir $F >> $F/tts.log 2>&1; }
[ $(ls $F/audio2/a*.wav | wc -l) -ge $N ] || { log "voz incompleta"; exit 1; }
for f in $F/audio2/a*.wav; do [ -f "$f.trim" ] && continue
  ffmpeg -v error -y -i "$f" -af "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse" "${f%.wav}_t.wav" && mv "${f%.wav}_t.wav" "$f" && touch "$f.trim"; done
/home/user/tools/stt-venv/bin/python tts/palabras.py $F >> $F/tts.log 2>&1
TEMPO=$(python3 - <<PY
import json,subprocess,glob
e=json.load(open('$F/escenas.json')); w=sum(len(x['texto'].split()) for x in e)
d=sum(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f])) for f in sorted(glob.glob('$F/audio2/a*.wav')))
print(round(min(1.1,max(0.88,150/(w/d*60))),3))
PY
)
log "voz lista, tempo $TEMPO"
[ -f $F/timeline.json ] && [ -f remotion/src/datasr12.json ] && [ -n "$SKIPPREP" ] || {
TEMPO=$TEMPO LEAD=0.05 TAIL=0.25 python3 prep.py $F
(cd remotion && python3 mkdata_words.py sr12)
}
(cd remotion && timeout 900 npx remotion bundle src/index54.jsx --out-dir $B --log=error)
[ -n "$SOLOPREP" ] && { log "datos y bundle listos (SOLOPREP)"; exit 0; }
mkdir -p $F/render54
for pass in 1; do for i in ${ESCENAS:-$(seq -f %02g 0 $((N-1)))}; do [ -s $F/render54/e$i.mp4 ] && continue
  (cd remotion && timeout 6600 npx remotion render $B V54-$i ../$F/render54/e$i.mp4 --browser-executable=/opt/pw-browsers/chromium --concurrency=1 --crf=18 --timeout=300000 --log=error >/dev/null 2>../$F/render54/err$i.txt) || { rm -f $F/render54/e$i.mp4; log "escena $i falló"; }
done; done
[ $(ls $F/render54/e*.mp4 | wc -l) -ge $N ] || { log "render incompleto (por ahora)"; exit 0; }
log "render54 listo"
MUSVOL=0.4 SFXREL=1.3 RENDER=render54 VBITRATE=1400k SFXREAL=1 SFXDENS=1.1 AMB=1 SFXVOL=0.5 NOSUBS=1 ./ensamblar_cartoon.sh $F $OUTF 5
python3 qc_video.py $F/$OUTF $F/timeline.json > $F/qc.txt
python3 revisar42.py $F/$OUTF $F/revision.txt
log "listo: $(tr '\n' ' ' < $F/qc.txt) duración $(ffprobe -v error -show_entries format=duration -of csv=p=0 $F/$OUTF) tamaño $(stat -c %s $F/$OUTF)"
rm -rf $F/vonly; rm -f $F/crudo.mp4 $F/mudo.mp4 $F/sin_sting.mp4 $F/x264pass-0.log* $F/xs-0.log*
log FINSR05
