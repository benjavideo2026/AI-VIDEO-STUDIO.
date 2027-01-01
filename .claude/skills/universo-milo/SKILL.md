---
name: universo-milo
description: "Personajes fijos (Milo, Sofi y Ramiro, con su ropa y sus voces) e historias guardadas del canal. Usar al crear una historia nueva, una parte 2 o cualquier video, portada o imagen con ellos."
---

# Universo Milo

**Entradas:** tema nuevo o pedido de continuar una historia
**Salida:** `projects/<slug>/` con los mismos personajes de siempre

## Qué hay guardado
- `personajes.md`: cara, ropa, colores, carácter y textos canónicos. Leer siempre.
- `laminas/`: cada personaje de frente, 3/4, perfil y espalda.
- `voces/`: muestra de voz de cada uno.
- `estructura.md`: el esquema de las historias. Leer para escribir una nueva.
- `historias/`: historia y guion completo de `la-mascara-en-blanco.md` y `el-amuleto-oxidado.md`. Leer solo la que haga falta.

## Procedimiento
1. Leé `personajes.md`. Para una parte 2, leé también su historia; para una nueva, `estructura.md`.
2. Creá el proyecto con `python3 scripts/new_project.py "<nombre>"` y escribí historia y guion.
3. Mostrá la historia al usuario y esperá su aprobación.
4. Prepará el motor en una carpeta temporal: `bash .claude/skills/universo-milo/preparar.sh <carpeta> voz`. Sin `voz` alcanza para imágenes.
5. Escribí `lines.py` y `web/escenas.js`. Los personajes ya están en `web/robots.js` (`M2.milo`, `M2.sofi`, `M2.ramiro`): no los redibujes.
6. Generá en orden: `tts.py 0 1` (con `cb/bin/python`), y con `ve/bin/python` `armar.py`, `asr.py` y `son.py`. Después, `node render.js 1000 k 3` con k = 0, 1 y 2 a la vez.
7. Uní los segmentos, revisá con `quality-assurance` y copiá el motor nuevo al proyecto.
8. Guardá la historia terminada en `historias/`, con lo que quedó abierto.

## Reglas
- Misma cara, misma ropa y mismas voces en todas las historias, salvo pedido del usuario.
- Milo cuenta la historia, Sofi ayuda y Ramiro es el rival.
- Personajes originales, sin logos ni modelos oficiales de Roblox. No clonar voces de personas reales.
- Con generadores de imagen o video pagos: pegar el bloque canónico sin reformular, adjuntar la lámina y pedir aprobación del gasto.

## Ejemplo
**Pedido:** Hacé una historia de llaves mágicas
**Resultado esperado:** Milo con su campera amarilla y una llave gastada, Sofi con una violeta, Ramiro con una roja nivel 90, compañero y giros nuevos, y final abierto.

## Criterios de calidad
- [ ] Una imagen de cada personaje comparada con su lámina
- [ ] Ropa, pelo y accesorios iguales
- [ ] Giros distintos de los ya usados
- [ ] Historia nueva guardada en `historias/`

## Errores a evitar
- Inventar otro elenco cuando el usuario no lo pidió
- Cambiar la ropa porque cambió el tema
- Contradecir lo que ya pasó en una parte 1
