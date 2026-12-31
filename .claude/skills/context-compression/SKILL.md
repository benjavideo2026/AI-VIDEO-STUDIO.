---
name: context-compression
description: "Guarda decisiones y resúmenes para retomar proyectos sin releer todo."
---

# 25. Compresión de contexto

**Entradas:** Sesión actual
**Salida:** `resumen.md y estado.json` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Tras cada etapa actualizá estado.json.
2. Escribí resumen.md de máximo 300 palabras: objetivo, decisiones, estado, pendientes.
3. Referenciá archivos por ruta en vez de copiarlos.
4. Guardá bloques canónicos en un solo lugar.
5. Al retomar leé estado.json, resumen.md y solo el archivo de la etapa.
6. Usá /compact cuando la sesión crezca.

## Reglas
- Las decisiones aprobadas no se borran.

## Ejemplo
**Pedido:** Retomar tras una semana
**Resultado esperado:** Etapa: prompts. Aprobado: guion v02. Pendiente: E03. Próximo: generar imagen E03-P01.

## Criterios de calidad
- [ ] Resumen suficiente para continuar

## Errores a evitar
- Resumir sin decisiones
- Duplicar instrucciones
