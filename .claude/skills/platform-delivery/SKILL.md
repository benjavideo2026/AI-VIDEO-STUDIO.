---
name: platform-delivery
description: "Configura resolución, aspecto y formato y verifica requisitos vigentes."
---

# 27. Entrega por plataforma

**Entradas:** Master aprobado, plataformas
**Salida:** `11-entrega.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Consultá la ayuda oficial de la plataforma (cambian).
2. Punto de partida: 1080x1920 (9:16) o 1920x1080 (16:9), H.264, AAC 48 kHz, 30 fps.
3. Preparar versión por plataforma.
4. Ejecutá scripts/check_export.py.
5. Revisá zonas seguras y portada.
6. Entregá archivo, SRT, título y descripción.

## Reglas
- Publicar requiere confirmación del usuario.

## Ejemplo
**Pedido:** Reel y video de YouTube
**Resultado esperado:** Dos exportaciones: 9:16 y 16:9 recompuesta, no estirada.

## Criterios de calidad
- [ ] Verificación ejecutada
- [ ] Fecha de consulta de requisitos

## Errores a evitar
- Estirar en vez de reencuadrar
- Asumir límites de duración
