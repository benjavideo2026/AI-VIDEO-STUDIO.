---
name: universo-milo
description: "Personajes fijos (Milo, Sofi y Ramiro; Teo, Luna y Bruno; Leo, para terror), con su vestuario y sus voces, e historias guardadas del canal. Usar al crear una historia nueva, una parte 2 o cualquier video, portada o imagen con ellos."
---

# Universo Milo

**Entradas:** tema nuevo o pedido de continuar una historia
**Salida:** `projects/<slug>/` con los mismos personajes de siempre

## Qué hay guardado
- `personajes.md`: los dos elencos y Leo, con cara, colores, carácter, textos canónicos y vestuario. Leer siempre.
- `laminas/`: cada personaje de frente, 3/4, perfil y espalda.
- `voces/`: muestra de voz de cada uno.
- `estructura.md`: el esquema de las historias. Leer para escribir una nueva.
- `historias/`: historia y guion completo de `la-mascara-en-blanco.md`, `el-amuleto-oxidado.md` y `el-ninja-sin-rango.md`. Leer solo la que haga falta.

## Procedimiento
1. Leé `personajes.md`. Para una parte 2, leé también su historia; para una nueva, `estructura.md`.
2. Creá el proyecto con `python3 scripts/new_project.py "<nombre>"` y escribí historia y guion.
3. Mostrá la historia al usuario y esperá su aprobación.
4. Prepará el motor en una carpeta temporal: `bash .claude/skills/universo-milo/preparar.sh <carpeta> voz`. Sin `voz` alcanza para imágenes. Para el vestuario ninja, Villa Farol o la selva, anteponé `HISTORIA=el-ninja-sin-rango`; esos personajes y armas están en `N` y `AR` (`web/ninja.js`).
5. Escribí `lines.py` y `web/escenas.js`. Los dos elencos ya están en el motor (`M2.milo`, `M2.sofi`, `M2.ramiro`; `P.teo`, `P.luna`, `P.bruno`): no los redibujes. Para cambiar la ropa, tocá solo los colores y la textura de la prenda.
6. Generá en orden: `tts.py 0 1` (con `cb/bin/python`), y con `ve/bin/python` `armar.py`, `asr.py` y `son.py`. Después, `node render.js 1000 k 3` con k = 0, 1 y 2 a la vez.
7. Uní los segmentos, revisá con `quality-assurance` y copiá el motor nuevo al proyecto.
8. Guardá la historia terminada en `historias/`, con lo que quedó abierto.

## Reglas
- Misma cara, pelo y voz en todas las historias. La ropa puede cambiar de una historia a otra, según "Vestuario" en `personajes.md`.
- Cada parte 2 sigue con el elenco de su parte 1. Para una historia nueva, usá Milo, Sofi y Ramiro si el usuario no dice otra cosa.
- El protagonista narra, la amiga ayuda y el rival provoca.
- Personajes originales, sin logos ni modelos oficiales de Roblox. No clonar voces de personas reales.
- Con generadores de imagen o video pagos: pegar el bloque canónico sin reformular, adjuntar la lámina y pedir aprobación del gasto.

## Ejemplo
**Pedido:** Hacé una historia de llaves mágicas
**Resultado esperado:** Milo con una llave gastada, Sofi con una violeta, Ramiro con una roja nivel 90, lámina con el vestuario propuesto, compañero y giros nuevos, y final abierto.

## Criterios de calidad
- [ ] Una imagen de cada personaje comparada con su lámina
- [ ] Cara y pelo iguales; ropa igual a la versión elegida
- [ ] Giros distintos de los ya usados
- [ ] Historia nueva guardada en `historias/`

## Errores a evitar
- Inventar otro elenco cuando el usuario no lo pidió
- Cambiar la ropa sin mostrarla antes, o en la mitad de un video
- Reemplazar a Teo, Luna y Bruno por el otro elenco
- Contradecir lo que ya pasó en una parte 1
