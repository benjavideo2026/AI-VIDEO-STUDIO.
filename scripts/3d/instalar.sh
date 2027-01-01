#!/usr/bin/env bash
# Instala Blender (modulo bpy) y Three.js fuera del repositorio. Gratis, unos 2 GB como maximo.
set -euo pipefail
D="${ESTUDIO_3D:-$HOME/.cache/ai-video-3d}"; mkdir -p "$D"; cd "$D"
[ -x ve/bin/python ] || uv venv -q -p 3.13 ve
uv pip install -q -p ve/bin/python bpy==5.2.6
[ -d node_modules/three ] || npm i --silent --no-audit --no-fund three@0.188.0 @fontsource/lilita-one @fontsource/poppins
ve/bin/python -c "import bpy;print('Blender',bpy.app.version_string)"; echo "Listo en $D"
