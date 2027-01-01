#!/usr/bin/env bash
# Arma una carpeta de trabajo con el motor, los personajes y sus voces. Gratis, todo local.
# bash preparar.sh <carpeta nueva> [voz]     "voz" instala también lo necesario para narrar (varios GB)
# HISTORIA=el-ninja-sin-rango usa el motor de esa historia (incluye todo lo anterior)
set -euo pipefail
K="$(cd "$(dirname "$0")" && pwd)"; M="$K/../../../projects/${HISTORIA:-la-mascara-en-blanco}/motor"; D="${1:?falta la carpeta}"
[ -e "$D" ] && { echo "Ya existe: $D"; exit 1; }
mkdir -p "$D/a"; cp -r "$M/." "$D/"; cp "$K/laminas.js" "$D/"; cd "$D"
# nombres de archivo que espera tts.py
for p in milo:teo sofi:luna ramiro:bruno2 nona:nona gigante:gig abuelo:abuelo2; do cp "$K/voces/${p%%:*}.wav" "a/p_${p##*:}.wav"; done
sed -i "s#\.\./v/ve/bin/python#ve/bin/python#" tts.py
# el elenco del amuleto usa las mismas muestras: Teo=Milo, Luna=Sofi, Bruno=Ramiro
sed -i "s#^CF={#CF={'teo':('a/p_teo.wav',.85,.35),'luna':('a/p_luna.wav',.7,.4),'bruno':('a/p_bruno2.wav',1.0,.3),'abuelo':('a/p_abuelo2.wav',.6,.4),#" tts.py
npm i --silent --no-audit --no-fund three@0.188.0 @fontsource/lilita-one@6.0.0 @fontsource/poppins@6.0.0
if [ "${2:-}" = voz ]; then
  python3 -m venv cb; cb/bin/pip -q install chatterbox-tts==0.1.7 setuptools==80.10.2 &
  (python3 -m venv ve; ve/bin/pip -q install faster-whisper==1.2.1 scipy) & wait
  cb/bin/python -c "import chatterbox.mtl_tts,perth;assert perth.PerthImplicitWatermarker"; ve/bin/python -c "import faster_whisper,scipy"
fi
echo "Listo. En $D: python3 -m http.server 8125"
