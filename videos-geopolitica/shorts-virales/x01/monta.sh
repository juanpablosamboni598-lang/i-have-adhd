#!/bin/bash
# Voz -> tiempos -> planos -> mezcla. Después: node ../xeno3d/dibuja.cjs x01 video <salida.mp4> 4
cd "$(dirname "$0")/.." || exit 1; export NODE_PATH=$(npm root -g); PY=/home/user/tools/stt-venv/bin/python; X=../xeno3d
WPM=${WPM:-263} $PY herramientas/monta_voz.py x01 t012564=2 t0844fc=2 t144a3e=2 t447430=0 t9a6b5a=1 tbef0e2=0 t95d023=xv tf52c0a=emo15 || exit 1
python3 $X/tiempos.py x01/guion.json $X/x01_tiempos.json x01/voz/palabras.json && node $X/dibuja.cjs x01 planos $X/x01_planos.json
SONIDO_PISTAS=x01/voz/pistas $PY $X/sonido_x01.py $X/x01_tiempos.json $X/x01_planos.json x01/voz/voz.wav x01/voz/mezcla.wav
