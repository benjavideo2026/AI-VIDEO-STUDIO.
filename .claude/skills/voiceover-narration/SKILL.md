---
name: voiceover-narration
description: "Prepara narración en español argentino para ElevenLabs u otro TTS, con pausas y pronunciación."
---

# 14. Voz y narración

**Entradas:** 03-guion.md
**Salida:** `07-voz.md` (dentro de `projects/<slug>/` salvo que la ruta indique otra cosa)

## Procedimiento
1. Elegí voz autorizada, tono, velocidad y emoción.
2. Adaptá a voseo (mirá, fijate, arrancá).
3. Escribí números y siglas como se pronuncian.
4. Marcá pausas con puntuación; etiquetas según el modelo (verificar documentación vigente).
5. Creá glosario de pronunciación.
6. Generá una frase de prueba.
7. Registrá voz, modelo y ajustes para reutilizarlos.

## Reglas
- No clonar voces sin consentimiento.
- No cambiar de voz dentro de una serie.

## Ejemplo
**Pedido:** "Este motor 1.6 tiene 110 CV" (cifra de ejemplo)
**Resultado esperado:** "Mirá... este motor uno punto seis tiene ciento diez caballos." Tono cercano, velocidad media.

## Criterios de calidad
- [ ] Suena natural en voz alta
- [ ] Ajustes registrados
- [ ] Duración medida

## Errores a evitar
- Modismos exagerados
- Siglas sin deletrear
- Generar todo sin prueba
