---
name: quality-assurance
description: "Revisa guion, imagen, continuidad, audio, subtítulos y exportación."
---

# 22. Control de calidad

**Entradas:** Entregables de cada etapa
**Salida:** `10-qa.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Elegí el checklist de la etapa.
2. Revisá contra brief y fichas.
3. Para video ejecutá python scripts/check_export.py.
4. Mirá fotogramas clave: manos, ruedas, texto, rostros.
5. Clasificá hallazgos: BLOQUEANTE, MAYOR, MENOR.
6. Proponé corrección concreta y skill responsable.
7. Volvé a revisar lo corregido.

## Reglas
- QA no reescribe: informa.
- No aprobar lo que no se pudo ver u oír: marcar SIN REVISAR.

## Ejemplo
**Pedido:** Pañuelo cambia de color en E03
**Resultado esperado:** MAYOR: E03-P01 pañuelo verde; ficha indica #B22222. Regenerar con referencia v01.

## Criterios de calidad
- [ ] Hallazgos ubicados por ID
- [ ] Veredicto claro

## Errores a evitar
- "Se ve bien" sin evidencia
- Aprobar audio sin escucharlo
