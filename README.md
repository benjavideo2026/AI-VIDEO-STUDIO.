# AI-VIDEO-STUDIO.
AI Video Studio - Claude Code toolkit.

28 skills, 6 agentes especializados + coordinador, 6 comandos, plantillas y scripts.

## Requisitos
- Claude Code (con tu cuenta)
- Python 3.9+
- Opcional: FFmpeg y lo listado en docs/integraciones.md

## Uso
1. Cloná el repositorio y entrá a su carpeta raíz (el kit ya está descomprimido ahí)
2. Abrí `claude` (o `claude --agent coordinator`)
3. `/nuevo-proyecto Mi primer video`
4. `/producir mi-primer-video` por cada etapa
5. `/qa mi-primer-video` y `/entregar mi-primer-video`

En Windows usá `py` o `python`; en macOS/Linux, si `python` no existe, `python3`.

**Importante:** cloná en una carpeta cuyo nombre no termine en punto. Con `AI-VIDEO-STUDIO.` Claude Code
pide aprobación manual en cada lectura y los agentes pueden quedar bloqueados:
`git clone https://github.com/benjavideo2026/AI-VIDEO-STUDIO. ai-video-studio`

## Estructura
Claude Code lee skills, agentes y comandos desde la carpeta **oculta** `.claude/`
(en macOS: Cmd+Shift+. en Finder).

- `.claude/skills/`, `.claude/agents/`, `.claude/commands/`
- `docs/`, `references/`, `scripts/`, `tests/`
- `assets/` (material compartido), `renders/` (exportaciones compartidas)
- `projects/<slug>/` se crea por proyecto, con sus propios assets y renders

## Verificación
`python scripts/validate.py` y `python -m unittest discover tests`

## Qué NO hace solo
No genera imágenes, video ni voz sin un servicio externo. No publica. Computer Use debe habilitarse aparte.

## Ejemplo
Ver `references/ejemplo-completo.md`.
