---
name: character-continuity
description: "Crea fichas y referencias para que rostro, ropa, proporciones y colores no cambien entre generaciones."
---

# 05. Continuidad de personajes

**Entradas:** Historia, imágenes de referencia
**Salida:** `assets/characters/<nombre>.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Creá la ficha: edad aparente, complexión, rostro, pelo, ropa, colores HEX, accesorios, rasgos fijos.
2. Escribí un bloque canónico de 40-60 palabras.
3. Generá hoja de referencia (frente, perfil, 3/4, cuerpo entero).
4. Copiá el bloque canónico sin reformular en cada prompt.
5. Usá imagen de referencia cuando el generador lo permita.
6. Compará cada resultado con la ficha y registrá desvíos.

## Reglas
- No usar rostros de personas reales sin permiso.
- Cambios de vestuario se versionan (v02).

## Ejemplo
**Pedido:** Mecánica protagonista
**Resultado esperado:** LUCÍA: mujer adulta, pelo negro rizado atado, overol azul #1F4E79, pañuelo rojo #B22222 en el cuello, reloj negro en la muñeca izquierda, mancha de grasa en la mejilla derecha.

## Criterios de calidad
- [ ] Bloque canónico idéntico en todos los prompts
- [ ] Accesorios en el lado correcto
- [ ] Referencia versionada

## Errores a evitar
- Sinónimos que cambian la apariencia
- Fichas contradictorias
- No revisar manos y accesorios
