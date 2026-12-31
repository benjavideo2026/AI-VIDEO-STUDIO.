---
name: storyboard-shotlist
description: "Divide escenas en planos con cámara, acción y duración para generadores de video."
---

# 04. Storyboard y Shotlist

**Entradas:** 03-guion.md, fichas de personajes
**Salida:** `04-storyboard.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Por escena definí qué debe entender el espectador.
2. Dividí en planos (E01-P01) de 2 a 8 s según el generador.
3. Por plano: encuadre, ángulo, movimiento, acción, luz, audio, duración.
4. Marcá fotograma inicial y final cuando haya continuidad.
5. Indicá referencias de personaje y lugar por nombre de archivo.
6. Verificá eje de 180° y variedad de tamaños.

## Reglas
- Una acción principal y un movimiento de cámara por plano.
- Las duraciones suman las de la escena.

## Ejemplo
**Pedido:** E02 del cambio de rueda (7 s)
**Resultado esperado:** E02-P01 (3 s) detalle: mano tira el freno de mano, cámara fija. E02-P02 (4 s) plano medio bajo: crique sube, dolly in lento. Ref: ref_mecanica_v01.png

## Criterios de calidad
- [ ] Cada plano es generable de forma independiente
- [ ] IDs únicos
- [ ] Tabla completa

## Errores a evitar
- Varias acciones en un plano
- Saltos de eje
- Planos más largos que el límite del modelo
