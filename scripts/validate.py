"""Valida estructura, frontmatter, secciones y referencias."""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def validate():
    e = []
    skills = sorted((ROOT / ".claude/skills").glob("*/SKILL.md"))
    agents = sorted((ROOT / ".claude/agents").glob("*.md"))
    names = {p.parent.name for p in skills}
    if len(skills) != 29: e.append(f"{len(skills)} skills (se esperaban 29)")
    if len(agents) != 7: e.append(f"{len(agents)} agentes (se esperaban 7)")
    for p in skills:
        t = p.read_text(encoding="utf-8")
        if not t.startswith(f"---\nname: {p.parent.name}\ndescription:"): e.append(f"Frontmatter: {p}")
        for s in ("## Procedimiento", "## Reglas", "## Ejemplo", "## Criterios de calidad", "## Errores a evitar"):
            if s not in t: e.append(f"Falta {s} en {p.parent.name}")
    for p in agents:
        t = p.read_text(encoding="utf-8")
        if f"name: {p.stem}\n" not in t: e.append(f"Nombre de agente: {p.name}")
        block = re.search(r"\nskills:\n((?:  - .+\n)+)", t)
        for s in re.findall(r"  - (.+)", block.group(1)) if block else []:
            if s not in names: e.append(f"{p.name}: skill inexistente {s}")
    for p in ROOT.rglob("*.md"):
        if "projects" in p.parts: continue
        t = p.read_text(encoding="utf-8")
        if not t.strip(): e.append(f"Vacío: {p}")
        if re.search(r"\b(TODO|TBD|FIXME|Lorem ipsum)\b", t): e.append(f"Incompleto: {p}")
        for ref in re.findall(r"(?:docs|scripts|references)/[\w\-/]+\.(?:md|py)", t):
            if not (ROOT / ref).exists() and not (p.parent / ref).exists(): e.append(f"Referencia rota en {p.name}: {ref}")
    return e

if __name__ == "__main__":
    e = validate()
    print("\n".join(e) if e else "OK: 29 skills, 7 agentes, referencias válidas")
    sys.exit(bool(e))
