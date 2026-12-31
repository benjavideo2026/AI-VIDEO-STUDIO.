# Motor del capítulo 1
Animación 3D con tinta hecha con three.js y Chromium, sin servicios pagos.

1. `npm install`
2. Voces: grabar `guion-voz.json` con la skill `voz-argentina` (`voz.py grabar` y `voz.py revisar`), luego `python voces.py <skill/scripts> guion-voz.json <tomas> <salida>` y `python boca.py <salida> voces.json`. `voces.py` alarga los planos si una frase no entra. Requiere praat-parselmouth y soundfile.
3. Audio: `python audio.py <salida> mezcla.wav`
4. Foto de la guantera (ya está en `foto.jpg`): `node render.cjs <carpeta> 1080 foto` y `python foto.py <carpeta>/00000.jpg .785 .295`
5. Cuadros: `node render.cjs <carpeta> 1080 todo 0/1` (se reparte: `0/3`, `1/3`...). Muestra: `node render.cjs <carpeta> 540 E07-P02@.5`
6. Unir cuadros y audio con ffmpeg.

`cap1.js`: actuación y cámaras. `ciudad.js`: barrio. `auto.js` y `v8.js`: auto y motor. `lugares.js`, `lib.js`: galpón y personajes.
