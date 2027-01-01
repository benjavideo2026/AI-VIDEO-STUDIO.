# Motor de Villa Coraza

Sirve para cinco historias: 1 El guante gris, 2 Tac tac tac, 3 Yo barro, 4 El día de la fama, 5 Ruedas lisas. Se prepara con `HISTORIA=el-guante-gris bash .claude/skills/universo-milo/preparar.sh <carpeta> voz`. Con `N` = número de historia:

1. `cb/bin/python tts.py 0 1` graba las voces de `lines.py`, que ahora tiene las líneas de la historia 5; para otra, copiar su `linesN.py` encima.
2. `ve/bin/python armar.py N`, `ve/bin/python asr.py N`, `ve/bin/python tacs.py N ids` (solo para sonidos repetidos) y `ve/bin/python son.py N`.
3. `H=N node still.js all 300 st` para revisar y `H=N node render.js 1000 0 1` para el video. Necesita `python3 -m http.server 8125`.
4. `bash unir.sh salida.mp4 N`, `bash audio.sh salida.mp4 N` y `bash qa.sh salida.mp4 N`.

Conviene no grabar voces y renderizar a la vez: se agota la máquina.

## Pueblo Fama (historia 4)

`web/ciudad.js` es un pueblo grande para mirar desde cualquier lado: entornos `cdia`, `cmanana`, `ctarde` y `cnoche`. En `web/escenas4.js` están las cámaras en movimiento: `via` (recorrido por puntos), `orb` (giro alrededor) y `ladeo` (inclinación). `node cuadros.js` rehace los cuadros de la pantalla gigante y `H=4 node tira.js carpeta 190 .5 0 1` saca una tira de todo el video para ver si algo tapa la cámara.

## Carrera (historia 5)

- `web/pista.js`: autos, pista sobre el pueblo, arco de largada, taller, rosquillas, lluvia, arcoíris y la rueda vista desde abajo.
- `web/pv.js`: asfalto mojado con reflejos y desenfoque de velocidad. Hoy solo se prende con la historia 5 (`motor.js`).
- Clima que se mezcla: `clima('sol','lluvia',.4)` y `piso(mojado,gotas)`. Hay noche, sol, nubes, lluvia, arco, tarde y tormenta.
- Render usado: `CRF=16 H=5 node render.js 1080 k 3`, con k=0, 1 y 2 a la vez. Tardó unos 35 minutos. `L=7,8` rehace solo esos tramos (borrar antes sus archivos).
- No grabar voces con varios navegadores abiertos: falta memoria.
