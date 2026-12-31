---
description: "Ejecuta la siguiente etapa del flujo"
argument-hint: "[proyecto]"
---

Leé `projects/$ARGUMENTS/estado.json`. Ejecutá solo la etapa actual según docs/flujo.md, delegando en su agente. Verificá la salida, pedí aprobación si hay compuerta y avanzá con `python scripts/advance.py $ARGUMENTS`.
