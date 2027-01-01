#!/bin/bash
# Prepara un contenedor nuevo. Uso: bash instalar.sh [todo|animacion|voces|medir]     No instala nada en el sistema: todo va a $ENT
set -e; ENT=${ENT:-$HOME/entornos}; Q=${1:-todo}; mkdir -p "$ENT"; command -v uv >/dev/null || pip install -q uv
if [[ $Q == todo || $Q == animacion ]]; then            # Blender como modulo de Python (bpy 5.3 pide Python 3.13)
  [ -d "$ENT/blender" ] || uv venv -q -p 3.13 "$ENT/blender"; uv pip install -q -p "$ENT/blender/bin/python" bpy==5.3.1 numpy scipy pillow; "$ENT/blender/bin/python" -c "import bpy; print('bpy', bpy.app.version_string)"; fi
if [[ $Q == todo || $Q == voces ]]; then                # Qwen3-TTS (el modelo, ~4,5 GB, se baja solo en el primer uso)
  [ -d "$ENT/voces" ] || uv venv -q -p 3.12 "$ENT/voces"; uv pip install -q -p "$ENT/voces/bin/python" torch torchaudio --index-url https://download.pytorch.org/whl/cpu; uv pip install -q -p "$ENT/voces/bin/python" qwen-tts==0.1.1 soundfile; "$ENT/voces/bin/python" -c "import qwen_tts; print('qwen-tts ok')" | tail -1; fi
if [[ $Q == todo || $Q == medir ]]; then
  [ -d "$ENT/medir" ] || uv venv -q -p 3.12 "$ENT/medir"; uv pip install -q -p "$ENT/medir/bin/python" opencv-python-headless numpy scipy soundfile librosa 'numba>=0.60' 'av<16' pillow faster-whisper; "$ENT/medir/bin/python" -c "import cv2, librosa, faster_whisper; print('medir ok')"; fi
command -v ffmpeg >/dev/null || echo 'FALTA ffmpeg: lo instala el setup del entorno (rama kit-video) o: apt-get install -y ffmpeg'
command -v vk >/dev/null || echo 'FALTA vk (ver y oir videos): rama kit-video, kit-video/instalar.sh'
