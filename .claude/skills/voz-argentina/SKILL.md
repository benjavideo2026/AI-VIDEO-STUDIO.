---
name: voz-argentina
description: "Locutor argentino masculino, gratis y local, para ponerle voz a un video según sus subtítulos. Usar cuando pidan agregar voz, narrar o locutar un video, o usar la voz de siempre."
---

# 29. Voz argentina para video

**Entradas:** Video, subtítulos o guion con tiempos
**Salida:** `renders/<nombre>_voz.mp4` y `guion-voz.json` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

La voz es siempre la misma: `assets/muestra.wav`, una voz sintética elegida por el usuario. Cada frase se genera con esa referencia.

## Procedimiento
1. Instalá una vez, en un entorno virtual: `pip install -r .claude/skills/voz-argentina/scripts/requirements.txt`. Requiere FFmpeg, cmake y un compilador de C++. Los modelos (unos 3 GB) se bajan solos de huggingface.co y github.com a `~/.cache/voz-argentina`.
2. Mirá un fotograma por segundo del video y anotá cada subtítulo. Sacá los cortes exactos con el filtro `select='gt(scene,0.02)'` de FFmpeg sobre la franja del subtítulo.
3. Escribí `guion-voz.json` (ver Ejemplo).
4. Grabá en segundo plano: `python .claude/skills/voz-argentina/scripts/voz.py grabar guion-voz.json tomas`. ESTIMACIÓN: con 4 núcleos, unos 40 segundos por frase. Si se interrumpe, repetí el comando y sigue donde quedó.
5. Controlá: `python .claude/skills/voz-argentina/scripts/voz.py revisar guion-voz.json tomas`. Regrabá solo lo marcado, con `--solo 5,8 --toma 2`, y volvé a revisar. Montar elige la mejor toma.
6. Montá: `python .claude/skills/voz-argentina/scripts/voz.py montar guion-voz.json tomas video.mp4 salida.mp4`.
7. Revisá fotogramas y volumen, y pedí al usuario que la escuche.

Campos del guion:
- `tempo`: velocidad de la voz (1.15 por defecto). `cortar_en`: segundo final, para sacar un logo de cierre.
- `interpolacion`: `mci` si hay objetos que giran; `blend` si hay partículas, humo o video 1080p (mucho más rápido).
- `escenas[]`: `inicio`, `fin`, `texto`. Opcionales: `congelar` (segundo con la imagen quieta; sin él, la escena se ralentiza), `extender: false` (no alargarla), `volumen`, `toma`, `esperado` (cómo lo escribe el transcriptor, por ejemplo "LS3").

## Reglas
- Escribí siglas y números como se pronuncian: "ele ese tres", "dos jota zeta".
- Palabras difíciles: escribí "sigüeñal" por "cigüeñal" y poné el original en `esperado`. El transcriptor tampoco la reconoce bien: una marca REGRABAR por esa palabra puede ser falsa.
- En frases cortas el puntaje de voz puede bajar a 0.45 siendo la misma voz: compará también los Hz (entre 100 y 150).
- Mantené la sesión activa al grabar: si el entorno se reinicia, repetí el comando y continúa.
- La emoción sale de la puntuación: ¡remate!, ¿pregunta?, puntos suspensivos para el suspenso.
- Usar siempre la referencia: sin ella el modelo cambia de locutor entre frases.
- No reemplazar la referencia por la voz de una persona real sin su consentimiento.
- El modelo tiene licencia Llama 3.2: avisá que se revise para uso comercial.
- Todo es local y sin créditos.

## Ejemplo
**Pedido:** Voz para un subtítulo de 0 a 2,5 s
**Resultado esperado:** {"tempo": 1.15, "escenas": [{"inicio": 0, "fin": 2.5, "texto": "¡Dos leyendas! ¿Cuál te llevás?"}]}

## Criterios de calidad
- [ ] Revisión con texto 0.90 o más y voz 0.55 o más en cada frase
- [ ] Cada frase suena mientras su subtítulo está en pantalla
- [ ] Audio e imagen duran lo mismo
- [ ] El usuario la escuchó

## Errores a evitar
- Acelerar por encima de 1.2 para que entre
- Mezclar tomas de locutores distintos
- Afirmar que suena bien sin que nadie la haya escuchado
