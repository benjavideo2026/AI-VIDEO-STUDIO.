---
name: smart-model-routing
description: "Asigna el modelo y agente según dificultad sin duplicar trabajo."
---

# 24. Elección de modelo

**Entradas:** Lista de tareas
**Salida:** `decisiones.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Clasificá: mecánica (renombrar, formatear), media (guion, prompts), compleja (arquitectura narrativa, conflictos).
2. Mecánica: haiku o script; media: sonnet; compleja: opus.
3. Usá scripts para lo determinista.
4. Paralelizá solo tareas independientes.
5. Escalá de modelo tras un fallo de calidad, no antes.
6. Un solo responsable por entregable.

## Reglas
- Verificar qué modelos permite el plan del usuario.

## Ejemplo
**Pedido:** Investigar specs y escribir guion
**Resultado esperado:** researcher (haiku) entrega tabla; scriptwriter (sonnet) la usa. En ese orden porque hay dependencia.

## Criterios de calidad
- [ ] Un dueño por archivo
- [ ] Justificación breve

## Errores a evitar
- Dos agentes escribiendo lo mismo
- Paralelizar con dependencias
