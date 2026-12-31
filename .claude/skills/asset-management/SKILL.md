---
name: asset-management
description: "Organiza imágenes, video y audio con nombres, versiones y licencias."
---

# 21. Gestión de archivos

**Entradas:** Carpetas de assets y renders
**Salida:** `assets/manifest.csv` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Nombrá: proyecto_E01-P01_tipo_v01.ext.
2. Nunca sobrescribas: subí versión.
3. Ejecutá python scripts/manifest.py <carpeta>.
4. Completá origen y licencia en el CSV.
5. Revisá duplicados por hash y preguntá antes de borrar.
6. Marcá el aprobado.

## Reglas
- No borrar sin confirmación.

## Ejemplo
**Pedido:** Segundo intento de un clip
**Resultado esperado:** taller_E02-P01_video_v02.mp4

## Criterios de calidad
- [ ] Sin duplicados
- [ ] Licencias completas

## Errores a evitar
- final_final2.mp4
- Referencias sin origen
