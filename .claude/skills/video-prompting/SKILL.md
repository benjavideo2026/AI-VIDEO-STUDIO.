---
name: video-prompting
description: "Escribe prompts de video con movimiento, cámara, duración y continuidad."
---

# 08. Prompts de video

**Entradas:** Storyboard, imágenes aprobadas
**Salida:** `05-prompts.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Partí de la imagen aprobada (image-to-video) cuando sea posible.
2. Describí estado inicial, movimiento y estado final.
3. Indicá un solo movimiento de cámara.
4. Fijá duración dentro del límite del modelo.
5. Declará qué no debe cambiar.
6. Revisá contradicciones (cámara fija y travelling a la vez).
7. Generá una prueba antes del resto.

## Reglas
- Verificar límites actuales de cada plataforma.
- No prometer sincronía labial sin soporte del modelo.

## Ejemplo
**Pedido:** E02-P02, 4 s
**Resultado esperado:** Desde la imagen: el crique sube 10 cm de forma continua; dolly in lento; la mecánica mantiene la mano en la manivela; ropa y luz sin cambios; el auto no se deforma.

## Criterios de calidad
- [ ] Acción posible en la duración
- [ ] Invariantes declaradas
- [ ] Un movimiento de cámara

## Errores a evitar
- Demasiada acción en pocos segundos
- Morfosis de manos o ruedas sin revisar
