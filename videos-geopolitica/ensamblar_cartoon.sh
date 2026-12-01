#!/bin/bash
# Uso: ensamblar_cartoon.sh <carpeta> <salida.mp4> <transposicion_musica>
set -e
cd "$1"
python3 ../subtitulos_ass.py .
N=$(python3 -c "import json;print(len(json.load(open('escenas.json'))))")
TOTAL=$(python3 -c "import json;print(json.load(open('timeline.json'))['total'])")
mkdir -p vonly
for i in $(seq 0 $((N-1))); do f=$(printf "%s/e%02d.mp4" ${RENDER:-render} $i); ffmpeg -y -loglevel error -i $f -an -c copy $(printf "vonly/e%02d.mp4" $i); printf "file 'vonly/e%02d.mp4'\n" $i; done > vlist.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i vlist.txt -c copy crudo.mp4
VF="ass=subs.ass:fontsdir=/usr/share/fonts/opentype/inter"
[ -n "$NOSUBS" ] && VF="null"
if [ -n "$VBITRATE" ]; then
  ffmpeg -y -loglevel error -i crudo.mp4 -vf "$VF" -c:v libx264 -preset slow -b:v $VBITRATE -pass 1 -passlogfile x264pass -pix_fmt yuv420p -an -f mp4 /dev/null
  ffmpeg -y -loglevel error -i crudo.mp4 -vf "$VF" -c:v libx264 -preset slow -b:v $VBITRATE -pass 2 -passlogfile x264pass -pix_fmt yuv420p -an mudo.mp4
else
  ffmpeg -y -loglevel error -i crudo.mp4 -vf "$VF" -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -an mudo.mp4
fi
if python3 -c "import json,sys;sys.exit(0 if any((e.get('p') or {}).get('mus') for e in json.load(open('escenas.json'))) else 1)"; then
  python3 ../musica_escenas.py . musica.wav $3   # música distinta por escena (p.mus)
else
  python3 ../musica.py $TOTAL musica.wav $3
fi
python3 ../sfx.py .
SFXG=1
if [ -n "$SFXREAL" ]; then  # efectos REALES (sfx_lib CC0): misma sonoridad que los sintéticos x SFXREL (0.85 = 15 % más bajos)
  mv sfx.wav sfx_viejo.wav
  CUTWHOOSH=1 python3 ../sfx_real.py . ${SFXDENS:-2.0}
  SFXG=$(python3 -c "
import subprocess,re
l=lambda f: float(re.findall(r'I:\s+(-?[0-9.]+) LUFS',subprocess.run(['ffmpeg','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
print(round(10**((l('sfx_viejo.wav')-l('sfx.wav'))/20)*${SFXREL:-0.85},4))")
  WVOL=0; echo "efectos reales: ganancia $SFXG"
fi
python3 - <<'PY'
import json,subprocess
tl=json.load(open('timeline.json'))
starts=[s['start'] for s in tl['scenes'][1:]]
filt=[f"[0:a]atrim=0:0.5,asetpts=PTS-STARTPTS,highpass=f=800,lowpass=f=4000,afade=t=in:d=0.15,afade=t=out:st=0.2:d=0.3,volume=0.5,adelay={int(st*1000)}|{int(st*1000)}[w{i}]" for i,st in enumerate(starts)]
fc=';'.join(filt)+';'+''.join(f'[w{i}]' for i in range(len(starts)))+f"amix=inputs={len(starts)}:normalize=0[out]"
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','anoisesrc=d=1:c=pink:a=0.6','-filter_complex',fc,'-map','[out]','-ac','2','-ar','44100','whoosh.wav'],check=True)
PY
if [ -n "$AMB" ]; then python3 ../ambiente36.py .; else ffmpeg -y -loglevel error -f lavfi -i anullsrc=r=44100:cl=stereo -t $TOTAL amb.wav; fi
NARR=narracion.wav
if [ "${MEZCLA:-2}" = "2" ]; then  # mezcla v38: voz tratada + música MUSDB dB por debajo de la voz (antes quedaba ~3 dB por debajo)
  ffmpeg -y -loglevel error -i narracion.wav -af "highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,acompressor=threshold=0.08:ratio=3:attack=5:release=90:makeup=2,alimiter=limit=0.95" voz_tratada.wav
  NARR=voz_tratada.wav
  MUSVOL=$(python3 -c "
import subprocess,re
l=lambda f: float(re.findall(r'I:\s+(-?[0-9.]+) LUFS',subprocess.run(['ffmpeg','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
v,m=l('voz_tratada.wav'),l('musica.wav'); print(round(10**(((v-${MUSDB:-11})-m)/20),4))")
  SFXG=$(python3 -c "print(round($SFXG*0.85,4))")
  echo "mezcla 2: música x$MUSVOL (${MUSDB:-11} dB bajo la voz)"
fi
ffmpeg -y -loglevel error -i mudo.mp4 -i $NARR -i musica.wav -i whoosh.wav -i sfx.wav -i amb.wav -filter_complex "[1:a]asplit=3[v][sc][sc2];[5:a]volume=${AMBVOL:-1.0}[amb];[2:a]volume=${MUSVOL:-0.45}[m];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=450[md];[3:a]volume=${WVOL:-0.7}[w];[4:a]volume=$(python3 -c "print(${SFXVOL:-0.9}*$SFXG)")[fx];[fx][sc2]sidechaincompress=threshold=0.05:ratio=3:attack=10:release=300[fxd];[v][md][w][fxd][amb]amix=inputs=5:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$2"
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$2"
