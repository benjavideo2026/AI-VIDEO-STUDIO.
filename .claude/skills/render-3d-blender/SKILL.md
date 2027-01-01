---
name: render-3d-blender
description: "Mejora el diseño 3D con Blender: imágenes de alta calidad, portadas, modelos y materiales. Usar cuando se pide mejor 3D, portadas 3D o rediseñar un personaje."
---

# Render 3D con Blender

**Entradas:** motor 3D del proyecto (`projects/<slug>/motor`), referencia visual del usuario
**Salida:** `projects/<slug>/renders/3d/` (no se sube al repositorio) y notas en `06-generacion.md`

## Instalación (una vez por contenedor)
`bash scripts/3d/instalar.sh`

## Procedimiento
1. Anotá qué se quiere mejorar (forma, material, luz, cara, pelo, fondo) y contra qué referencia.
2. Exportá la escena: `node scripts/3d/exportar.js projects/<slug>/motor salida.glb "env('aula');put(P.teo,0,7,0,'happy','hips');cam(0,4.6,19,0,3.6,7,38)"`. Deja también la cámara y una captura del motor actual.
3. Renderizá: `~/.cache/ai-video-3d/ve/bin/python scripts/3d/render.py salida.glb salida.png ancho=540 muestras=24 luz=calida|dia|noche foco=11`. `foco` es la distancia de la cámara al personaje.
4. Poné las dos imágenes lado a lado y mirá: cara sin sombras duras, pelo con volumen, nada cortado, colores fieles.
5. Cambiá una sola cosa por vuelta. Mostrá la comparación al usuario antes de tocar todo el video.
6. Final: `ancho=1080 muestras=96`.

## Qué conviene para cada cosa
- **Portadas, afiches y planos fijos:** Blender directo.
- **Video completo:** motor Three.js. Sin placa de video, Blender tarda unos 20 a 50 s por cuadro a 540 de ancho: un video de 2 minutos llevaría días.
- **Mejorar el video:** ajustar forma, materiales y luz en Blender y llevar esos valores a `kit.js`, `mundo.js` y `motor.js`.

## Reglas
- Personajes originales, sin logos ni modelos oficiales de Roblox.
- No afirmar que algo mejoró sin la comparación lado a lado.
- Modelos de terceros: registrar licencia con `asset-management`.

## Ejemplo
**Pedido:** Mejorar a Teo según la foto del aula
**Resultado esperado:** Imagen con antes y después, una lista corta de lo que cambió y el modelo actualizado en el motor.

## Criterios de calidad
- Cara iluminada, pelo con volumen, personaje completo dentro del cuadro.
- Colores iguales a la ficha del personaje.

## Errores a evitar
- Prometer el video entero en Blender sin placa de video.
- Dorados que se vuelven naranja: revisar metal y luz antes del final.
