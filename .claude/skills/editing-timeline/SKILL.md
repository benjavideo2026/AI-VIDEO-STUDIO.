---
name: editing-timeline
description: "Cronograma de clips, transiciones y audio para CapCut u otros editores."
---

# 16. Línea de tiempo de edición

**Entradas:** Clips, voz, sonido, storyboard
**Salida:** `09-edicion.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Listá clips aprobados con nombre y duración real.
2. Construí tabla: entrada, salida, video, voz, SFX, música, texto, transición.
3. Cortá siguiendo la voz.
4. Usá corte directo por defecto.
5. Exportá SRT con scripts/make_srt.py.
6. Indicá pasos para CapCut: importar, ordenar, audio, subtítulos, exportar.

## Reglas
- Sin huecos ni solapes no intencionales.
- El total coincide con el brief.

## Ejemplo
**Pedido:** Dos primeros clips
**Resultado esperado:** 00:00.0-00:03.0 E01-P01 + voz L1 | corte. 00:03.0-00:07.0 E01-P02 + SFX crique | corte.

## Criterios de calidad
- [ ] Tiempos consecutivos
- [ ] Archivos existentes

## Errores a evitar
- Transiciones decorativas en exceso
- Usar duraciones teóricas en vez de reales
