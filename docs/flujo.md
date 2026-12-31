# Flujo de producción

IDEA → BRIEF → INVESTIGACIÓN → GUION → STORYBOARD → PROMPTS → GENERACIÓN → VOZ → SONIDO → EDICIÓN → QA → EXPORTACIÓN

| Archivo | Agente | Skill principal | Compuerta |
|---|---|---|---|
| 00-brief.md | coordinator | creative-brief | Aprobación del usuario |
| 01-investigacion.md | researcher | factual-research | Autocontrol |
| 02-historia.md | scriptwriter | story-development | Autocontrol |
| 03-guion.md | scriptwriter | scriptwriting | Aprobación del usuario |
| 04-storyboard.md | storyboard-artist | storyboard-shotlist | Autocontrol |
| 05-prompts.md | prompt-engineer | image-prompting / video-prompting | Autocontrol |
| 06-generacion.md | prompt-engineer | token-credit-optimization | Aprobación del usuario |
| 07-voz.md | editor | voiceover-narration | Autocontrol |
| 08-sonido.md | editor | sound-design / music-direction | Autocontrol |
| 09-edicion.md | editor | editing-timeline | Autocontrol |
| 10-qa.md | qa-reviewer | quality-assurance | Autocontrol |
| 11-entrega.md | editor | platform-delivery | Aprobación del usuario |

Cada etapa usa como entrada los archivos anteriores. La etapa 02 (historia) se puede marcar NO APLICA en videos no narrativos, dejando una nota en el archivo.

La compuerta de 06 se aprueba ANTES de gastar créditos. La generación real requiere una herramienta externa (ver integraciones.md); sin ella se entregan prompts y el usuario genera y copia los archivos a `projects/<slug>/assets/`.
