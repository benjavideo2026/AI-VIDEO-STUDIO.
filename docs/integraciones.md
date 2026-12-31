# Herramientas opcionales

Consultado el 31/12/2026. **Ninguna está instalada por este proyecto.** Ejecutá `/herramientas` para detectar las presentes. Revisá cada instalador antes de correrlo y fijá versiones.

| Herramienta | Instalación | Funcionamiento | Compatibilidad | Límites y permisos |
|---|---|---|---|---|
| Caveman | `claude plugin marketplace add JuliusBrussee/caveman` y `claude plugin install caveman@caveman` | Respuestas concisas | Claude Code, Gemini CLI y otros | Instala hooks (Node 18+). No usarlo en guiones ni narraciones. El ahorro anunciado varía según la tarea |
| RTK | `brew install rtk` o `cargo install --git https://github.com/rtk-ai/rtk`; luego `rtk init -g` | Filtra salida de terminal | macOS, Linux, Windows | Solo afecta comandos Bash, no Read/Grep. Verificar con `rtk gain` (hay otro paquete llamado rtk). Modifica hooks globales |
| Headroom | `pip install "headroom-ai[all]"`; `headroom wrap claude`; deshacer: `headroom unwrap claude` | Proxy local que comprime contexto | Python 3.10+ | El tráfico pasa por el proxy; revisar privacidad |
| Gemini API | `pip install google-genai`; variable `GEMINI_API_KEY` | Modelo alternativo desde un script propio | Independiente de Claude Code | No incluye adaptador. Costos y modelos: ver documentación de Google. Nunca guardar la clave en el proyecto |
| GSAP | `npm install gsap` | Motion graphics en HTML/JS | Navegador | No renderiza video por sí solo; hace falta grabar o renderizar |
| Claude-Mem | `npx claude-mem install` y reiniciar | Memoria entre sesiones | Claude Code | Registra actividad de sesiones; no guardar secretos |
| Impeccable | `npx impeccable install`; luego `/impeccable init` | Revisión de diseño visual | Claude Code y otros | Orientado a interfaces web, no a video |
| Computer Use | `/mcp` → `computer-use` → Enable | Ve la pantalla, clic y teclado | CLI: macOS; en Windows usar Claude Desktop | Requiere plan compatible, sesión con claude.ai y permisos de Accesibilidad y Grabación de pantalla |
| FFmpeg | `brew install ffmpeg` / `winget install ffmpeg` / `apt install ffmpeg` | Usado por check_export.py | Multiplataforma | Sin él no se verifica el video |

## Generadores de imagen, video y voz
ElevenLabs u otros requieren cuenta propia, API o MCP y consumen créditos. Este proyecto no trae conectores: prepara textos y prompts.

## Fuentes
- https://code.claude.com/docs/en/computer-use
- https://github.com/JuliusBrussee/caveman
- https://github.com/rtk-ai/rtk
- https://pypi.org/project/headroom-ai/
- https://docs.claude-mem.ai/installation
- https://github.com/pbakaus/impeccable
