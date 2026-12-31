---
name: animation-motion
description: "Diseña movimientos, gestos, tiempos y transiciones naturales."
---

# 11. Animación y movimiento

**Entradas:** Storyboard, personajes
**Salida:** `04-storyboard.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Definí pose inicial, anticipación, acción y reposo.
2. Asigná tiempos en segundos.
3. Describí expresión y mirada.
4. Usá aceleración y desaceleración (ease).
5. Dividí acciones complejas en planos.
6. Para motion graphics definí entrada, permanencia y salida (GSAP si hay entorno web).

## Reglas
- Movimientos físicamente posibles.
- Respetar preferencia de movimiento reducido en web.

## Ejemplo
**Pedido:** Sorpresa al oír el motor
**Resultado esperado:** 0,0-0,5 s quieta; 0,5-0,8 s levanta cejas; 0,8-1,8 s gira la cabeza suave y sonríe.

## Criterios de calidad
- [ ] Tiempos definidos
- [ ] Sin saltos bruscos

## Errores a evitar
- Todo se mueve a la vez
- Manos en acciones finas sin corte
