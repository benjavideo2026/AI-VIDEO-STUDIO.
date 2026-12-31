# Motor del capítulo 1
Animación 3D con tinta hecha con three.js y Chromium, sin servicios pagos ni imágenes ajenas.

1. `npm install`
2. Bajar el modelo de voz `es_AR-daniela-high` (.onnx y .onnx.json) de huggingface.co/rhasspy/piper-voices.
3. `pip install piper-tts praat-parselmouth soundfile scipy faster-whisper`
4. Voces: `python tomas.py <modelo.onnx> <dir whisper> <salida> 0 1`, juntar los .json en `voces.json` y correr `python boca.py <salida> voces.json`. Con más de 20 frases, repartir en partes (`0 4`, `1 4`...): cada parte corta a los 85 s.
5. Audio: `python audio.py <salida> mezcla.wav`
6. Cuadros: `node render.cjs <carpeta> 1080 todo 0/1` (se puede repartir: `0/4`, `1/4`...). Muestra rápida: `node render.cjs <carpeta> 540 muestra:.5`
7. Unir cuadros y audio con ffmpeg.

- `capitulo1.json`: tiempos de planos y voces. `cap1.js`: actuación y cámaras. `auto.js`, `lugares.js`, `lib.js`: auto, lugares y personajes, reutilizables en otros capítulos.
