# Motor de Villa Coraza

Sirve para quince historias: 1 El guante gris, 2 Tac tac tac, 3 Yo barro, 4 El día de la fama, 5 Ruedas lisas, 6 El pozo, 7 Todo se vuelve oro, 8 El día que se repite, 9 Sombras, 10 No le abras a nadie, 11 El ascensor, 12 El último colectivo, 13 Cámara 4, 14 Uno de más, 15 El edificio trece. Se prepara con `HISTORIA=el-guante-gris bash .claude/skills/universo-milo/preparar.sh <carpeta> voz`. Con `N` = número de historia:

1. `cb/bin/python tts.py 0 1` graba las voces de `lines.py`, que ahora tiene las líneas de las historias 11 a 15; para otra, copiar su `linesN.py` encima.
2. `ve/bin/python armar.py N`, `ve/bin/python asr.py N`, `ve/bin/python tacs.py N ids` (solo para sonidos repetidos) y `ve/bin/python son.py N`.
3. `H=N node still.js all 300 st` para revisar y `H=N node render.js 1000 0 1` para el video. Necesita `python3 -m http.server 8125`.
4. `bash unir.sh salida.mp4 N`, `bash audio.sh salida.mp4 N` y `bash qa.sh salida.mp4 N`.

Conviene no grabar voces y renderizar a la vez: se agota la máquina.

## Pueblo Fama (historia 4)

`web/ciudad.js` es un pueblo grande para mirar desde cualquier lado: entornos `cdia`, `cmanana`, `ctarde` y `cnoche`. En `web/escenas4.js` están las cámaras en movimiento: `via` (recorrido por puntos), `orb` (giro alrededor) y `ladeo` (inclinación). `node cuadros.js` rehace los cuadros de la pantalla gigante y `H=4 node tira.js carpeta 190 .5 0 1` saca una tira de todo el video para ver si algo tapa la cámara.

## Carrera (historia 5)

- `web/pista.js`: autos, pista sobre el pueblo, arco de largada, taller, rosquillas, lluvia, arcoíris y la rueda vista desde abajo.
- `web/pv.js`: asfalto mojado con reflejos y desenfoque de velocidad. Se prende desde la historia 5 (`motor.js`).
- Clima que se mezcla: `clima('sol','lluvia',.4)` y `piso(mojado,gotas)`. Hay noche, sol, nubes, lluvia, arco, tarde y tormenta.
- Render usado: `CRF=16 H=5 node render.js 1080 k 3`, con k=0, 1 y 2 a la vez. Tardó unos 35 minutos. `L=7,8` rehace solo esos tramos (borrar antes sus archivos).
- No grabar voces con varios navegadores abiertos: falta memoria.

## Cuatro historias de pueblo (6 a 9)

- `web/comun.js`: lo compartido (gente, carteles, lluvia, nieve, contador de días, objetos en la mano, baño de oro con `dorar`). `fxcom.py`: sonidos compartidos.
- Utilería: `web/pozo.js` (pozo, túnel, cueva con fiesta, topo), `web/oro.js` (carrito, comida, montañas de oro), `web/piano.js` (piano que se rompe, heladera, casco, gallo) y `web/sombras.js` (sombras con forma propia, siluetas con ojos, gente en gris y la sombra gigante).
- Climas nuevos: `manana`, `nieve`, `largo` (sombras estiradas) y `luna`.
- Revisar con tiempos reales: `H=9 node seq.js tira.jpg 200 $(python3 tiraid.py 9 .25,.8)`.
- Varios renders seguidos: `bash cola.sh 7 8 9`. Voces y tres renders a la vez entran justo en 16 GB; con dos procesos de voz, no.

## Ciudad oscura (10)
- `web/urbe.js` reemplaza al pueblo cuando se carga `escenas10.js` (marca `window.URBE`). Trae ciudad, interiores, patrulleros, celular, bengala y vecinos quietos.
- Climas nuevos: `urbe`, `urbell` (lluvia), `beng` (luz de bengala), `hogar` y `garaje`.
- Carteles nuevos en pantalla: `mirilla` y `noti` (aviso del celular).
- Si cambia el filtro de una voz con el video ya renderizado, `armar.py 10 <timeline anterior>` conserva los tiempos; después hay que volver a poner ese timeline.

## Cinco historias de terror con Leo (11 a 15)
- `web/leo.js`: Leo y su doble (`LEO`, `LEO2`), con capucha que se mueve (`a.cap`). `web/terror.js`: lo compartido (interiores lejos de la ciudad con `lugar` y `entrar`, primera persona con `fpv` y `fono`, pasillos, titileo, golpes, temblores).
- Escenarios: `escenas11.js` edificio y ascensor con espejo, `escenas12.js` colectivo por dentro y por fuera, `escenas13.js` sala de cámaras y cuatro vistas, `escenas14.js` shopping con maniquíes, `escenas15.js` habitación en altura y edificios que caminan (`vivo` arma uno de cualquier medida).
- Climas nuevos: `cabina`, `tienda` y `oscuro`. Carteles nuevos: `cctv` (cámara de seguridad) y `visor` (foto).
- `web/cam/` son capturas de las cámaras de la 13. Si cambia una vista: `H=13 node foto2.js web/cam/ 540 c1,c2,c3,c4,c1h,c2h,c3h,c4h`.
- Guiones juntos en `lineas_t.py`; sonidos compartidos en `fxterror.py`.
- Revisar una historia entera en una sola hoja: `H=12 node hoja.js hoja.jpg 150 .9`. Confirmar que se entienden las palabras con la música puesta: `ve/bin/python oirs.py parte1.wav parte2.wav` (partes de 25 s o menos, a 16 kHz).
