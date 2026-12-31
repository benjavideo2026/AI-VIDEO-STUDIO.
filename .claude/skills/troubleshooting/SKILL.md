---
name: troubleshooting
description: "Diagnostica errores de herramientas, scripts y generaciones."
---

# 28. Solución de problemas

**Entradas:** Mensaje de error exacto, contexto
**Salida:** `errores.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Copiá el mensaje exacto.
2. Reproducí con el caso mínimo.
3. Listá hipótesis por probabilidad.
4. Probá una a la vez.
5. Aplicá el arreglo y comprobá.
6. Registrá síntoma, causa, solución y prevención.

## Reglas
- No desactivar protecciones como arreglo.

## Ejemplo
**Pedido:** ffprobe: command not found
**Resultado esperado:** Causa: FFmpeg no instalado o fuera del PATH. Instalar, abrir terminal nueva, correr ffprobe -version.

## Criterios de calidad
- [ ] Causa identificada
- [ ] Corrección comprobada

## Errores a evitar
- Cambiar varias cosas a la vez
- Repetir el mismo intento
