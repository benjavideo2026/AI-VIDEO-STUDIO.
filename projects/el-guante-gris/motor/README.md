# Motor de Villa Coraza

Sirve para tres historias: 1 El guante gris, 2 Tac tac tac, 3 Yo barro. Se prepara con `HISTORIA=el-guante-gris bash .claude/skills/universo-milo/preparar.sh <carpeta> voz`. Con `N` = número de historia:

1. `cb/bin/python tts.py 0 1` graba las voces de `lines.py`, que junta las tres historias.
2. `ve/bin/python armar.py N`, `ve/bin/python asr.py N`, `ve/bin/python tacs.py N ids` (solo para sonidos repetidos) y `ve/bin/python son.py N`.
3. `H=N node still.js all 300 st` para revisar y `H=N node render.js 1000 0 1` para el video. Necesita `python3 -m http.server 8125`.
4. `bash unir.sh salida.mp4 N`, `bash audio.sh salida.mp4 N` y `bash qa.sh salida.mp4 N`.

Conviene no grabar voces y renderizar a la vez: se agota la máquina.
