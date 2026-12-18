# 31-burberry-motor — recreación completa con el motor de capas

- `build.py` escribe `timeline.json` (planos/capas) y `audio.json` (mezcla). 62 planos, cada uno con composición, cámara y entrada propias.
- Necesita `../29-burberry/words.json` y `voz_will.mp3` (voz Will), y los clips en `fuente/clips/` (Somme de archive.org e IDs de Pixabay en FUENTES.md; no se suben por peso).
- Flujo:
  1. `python3 build.py`
  2. `python3 ../../engine/motor/mezcla.py audio.json audio.wav`
  3. `python3 ../../engine/motor/render.py timeline.json --preview 0.5 -o preview_540x960.mp4`
  4. `python3 ../../engine/motor/render.py timeline.json -o final_raw.mp4`
- Video final: `tiktok/burberry-motor.mp4`.
