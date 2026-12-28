#!/bin/bash
# Voces de x01: narrador (muestra autorizada) y personajes inventados. Reanuda sola.
cd "$(dirname "$0")/.." || exit 1; PY=/home/user/tools/qwen-venv/bin/python
$PY herramientas/voz3.py x01 xv 2>&1 | grep " s "
python3 -c "import json;g=json.load(open('x01/guion.json'));g['lineas']=[l for l in g['lineas'] if l['q']!='n'];json.dump(g,open('x01/voz/pers.json','w'))"
$PY herramientas/voz_disenada.py x01/voces.json x01/voz/pers.json x01/voz/pers 2 2>&1 | grep -E "wav|Error"
$PY herramientas/voz3.py x01 icl 2>&1 | grep " s "
