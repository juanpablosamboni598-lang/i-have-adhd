#!/bin/bash
# PEGAR ESTO en Claude Code → tu entorno → "Setup script".
# Anthropic guarda una copia del disco (~2 días) si termina en < 5 min, así cada sesión arranca con todo listo.
B=https://raw.githubusercontent.com/juanpablosamboni598-lang/i-have-adhd/kit-video/kit-video
D=/opt/kit-video-src
mkdir -p $D/skill/video
for f in instalar.sh skill/video/SKILL.md skill/video/vk.py skill/video/autoprueba.py; do
  curl -fsSL "$B/$f" -o "$D/$f" || echo "no se pudo bajar $f"
done
bash $D/instalar.sh || true
exit 0
