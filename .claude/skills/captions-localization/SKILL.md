---
name: captions-localization
description: "Crea, corrige y traduce subtítulos legibles para redes."
---

# 17. Subtítulos y localización

**Entradas:** Audio o guion final
**Salida:** `subtitulos.srt` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Partí de la voz final, no del borrador.
2. Máximo 2 líneas de unos 32-42 caracteres.
3. Duración por bloque 1-6 s y menos de 17 caracteres por segundo.
4. Cortá por unidades de sentido.
5. Traducí adaptando, no palabra por palabra.
6. Revisá términos técnicos contra glosario.
7. Respetá zonas seguras de la plataforma.

## Reglas
- Las marcas y modelos no se traducen.

## Ejemplo
**Pedido:** Frase larga de narración
**Resultado esperado:** 1) Si la correa hace ruido,  2) revisala antes de viajar.

## Criterios de calidad
- [ ] Sin errores
- [ ] Sincronía
- [ ] Lectura cómoda

## Errores a evitar
- Transcripción automática sin revisar
- Texto tapado por la interfaz
