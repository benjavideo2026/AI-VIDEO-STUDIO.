---
name: token-credit-optimization
description: "Reduce consumo de tokens, llamadas y créditos de generación."
---

# 23. Ahorro de tokens y créditos

**Entradas:** Plan de producción
**Salida:** `consumo.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Planificá antes de generar.
2. Estimá cantidad de imágenes y segundos y pedí aprobación.
3. Orden barato a caro: texto, imagen, video.
4. Reutilizá assets por hash y nombre.
5. Leé solo los archivos necesarios.
6. Registrá intentos, aprobados y costo si la herramienta lo informa.
7. Cortá tras 3 intentos fallidos y rediseñá el plano.

## Reglas
- No inventar cifras de costo.
- Calidad mínima no se sacrifica.

## Ejemplo
**Pedido:** 10 planos a generar
**Resultado esperado:** Primero 10 imágenes fijas; animar solo las aprobadas; 1 clip de prueba antes del lote.

## Criterios de calidad
- [ ] Estimación previa
- [ ] Registro actualizado

## Errores a evitar
- Generar variantes por las dudas
- Releer todo el proyecto en cada paso
