---
name: sound-design
description: "Ambientes, efectos, motores y capas sincronizadas."
---

# 13. Diseño de sonido

**Entradas:** Storyboard, guion
**Salida:** `08-sonido.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Armá capas: ambiente, efectos, foley, motor, voz, música.
2. Hacé una hoja de eventos con código de tiempo.
3. Elegí o generá sonidos con licencia registrada.
4. Para motores distinguí ralentí, aceleración y paso.
5. Dejá la voz por encima (bajar música al hablar).
6. Escuchá en parlante de teléfono.

## Reglas
- Un sonido de motor real debe corresponder al tipo de motor o rotularse como genérico.

## Ejemplo
**Pedido:** Arranque en cochera
**Resultado esperado:** 00:01.2 click de llave; 00:01.5 arranque; 00:02.4 ralentí grave; ambiente: grillos lejanos todo el plano.

## Criterios de calidad
- [ ] Eventos con tiempo
- [ ] Licencias anotadas
- [ ] Sin saturación

## Errores a evitar
- Capas tapando la voz
- Sonido antes de la acción
