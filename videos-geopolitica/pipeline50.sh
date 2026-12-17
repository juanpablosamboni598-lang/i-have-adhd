#!/bin/bash
# v50 · ¿Qué pasaría si tu CRUSH sintiera TODO lo que TÚ sientes? — motor indexV50 (= indexV49 con data50), voz Marco narr sola
cd /home/user/i-have-adhd/videos-geopolitica
F=v50; B=${SCRATCH:-/tmp}/b50; OUTF=sentir_v50.mp4
log(){ echo "[$(date -u +%H:%M)] $*"; }
N=$(python3 -c "import json;print(len(json.load(open('$F/escenas.json'))))")
[ $(ls $F/audio2/a*.wav 2>/dev/null | wc -l) -ge $N ] || { VOZUNICA=1 TONOS=0 PROSODIA=0 THREADS=4 /home/user/tools/qwen-venv/bin/python tts/multivoz.py narr $F >> $F/tts.log 2>&1; /home/user/tools/tts-venv/bin/python tts/multivoz.py pers $F >> $F/tts.log 2>&1; python3 tts/multivoz.py unir $F >> $F/tts.log 2>&1; }
[ $(ls $F/audio2/a*.wav | wc -l) -ge $N ] || { log "voz incompleta"; exit 1; }
for f in $F/audio2/a*.wav; do [ -f "$f.trim" ] && continue
  ffmpeg -v error -y -i "$f" -af "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse" "${f%.wav}_t.wav" && mv "${f%.wav}_t.wav" "$f" && touch "$f.trim"; done
/home/user/tools/stt-venv/bin/python tts/palabras.py $F >> $F/tts.log 2>&1
TEMPO=1.0   # velocidad natural, como la prueba aprobada (11 dic)
log "voz lista, tempo $TEMPO"
[ -f $F/timeline.json ] && [ -f remotion/src/data50.json ] && [ -n "$SKIPPREP" ] || {
TEMPO=$TEMPO LEAD=0.05 TAIL=0.25 python3 prep.py $F
(cd remotion && python3 mkdata_words.py 50)
}
(cd remotion && timeout 900 npx remotion bundle src/indexV50.jsx --out-dir $B --log=error)
mkdir -p $F/render50
for pass in 1; do for i in ${ESCENAS:-$(seq -f %02g 0 $((N-1)))}; do [ -s $F/render50/e$i.mp4 ] && continue
  (cd remotion && timeout 6600 npx remotion render $B V50-$i ../$F/render50/e$i.mp4 --browser-executable=/opt/pw-browsers/chromium --concurrency=1 --crf=18 --timeout=300000 --log=error >/dev/null 2>../$F/render50/err$i.txt) || { rm -f $F/render50/e$i.mp4; log "escena $i falló"; }
done; done
[ $(ls $F/render50/e*.mp4 | wc -l) -ge $N ] || { log "render incompleto (por ahora)"; exit 0; }
log "render50 listo"
MUSVOL=0.4 SFXREL=1.3 RENDER=render50 VBITRATE=1400k SFXREAL=1 SFXDENS=1.1 AMB=1 SFXVOL=0.5 NOSUBS=1 ./ensamblar_cartoon.sh $F $OUTF 5
python3 qc_video.py $F/$OUTF $F/timeline.json > $F/qc.txt
python3 revisar42.py $F/$OUTF $F/revision.txt
log "listo: $(tr '\n' ' ' < $F/qc.txt) duración $(ffprobe -v error -show_entries format=duration -of csv=p=0 $F/$OUTF) tamaño $(stat -c %s $F/$OUTF)"
rm -rf $F/vonly; rm -f $F/crudo.mp4 $F/mudo.mp4 $F/sin_sting.mp4 $F/x264pass-0.log* $F/xs-0.log*
log FINV50
