---
name: image-prompting
description: "Escribe prompts de imagen con composición, cámara, luz y materiales, adaptados al generador."
---

# 07. Prompts de imagen

**Entradas:** Storyboard, fichas
**Salida:** `05-prompts.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Orden: sujeto, acción, lugar, composición, lente, luz, materiales, estilo, formato.
2. Insertá bloques canónicos.
3. Describí en positivo lo que querés ver.
4. Usá prompt negativo solo si el modelo lo admite.
5. Adaptá idioma y sintaxis según la documentación del generador.
6. Probá 1 imagen antes de lotes.
7. Ajustá una variable por iteración.

## Reglas
- Texto dentro de la imagen: corto o agregado en edición.
- Registrar modelo, semilla y versión si existen.

## Ejemplo
**Pedido:** Plano E01-P01 del taller
**Resultado esperado:** Lucía [bloque canónico] revisa un motor, taller de barrio [bloque], plano medio, lente 35 mm, luz lateral cálida por el portón, metal cepillado y grasa, render 3D estilizado, vertical 9:16.

## Criterios de calidad
- [ ] Composición y luz especificadas
- [ ] Sin contradicciones
- [ ] Referencia citada

## Errores a evitar
- Listas de adjetivos vacíos
- Pedir muchos sujetos
- Cambiar todo a la vez
