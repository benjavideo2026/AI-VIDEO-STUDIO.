"""Marca la etapa actual como completada. Uso: python scripts/advance.py <slug>"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
STAGES = sorted(p.stem for p in (ROOT / "references/plantillas").glob("*.md"))

def advance(project):
    f = Path(project) / "estado.json"
    if not f.exists():
        raise SystemExit(f"No existe el proyecto: {project}")
    s = json.loads(f.read_text(encoding="utf-8"))
    cur = s["etapa"]
    if cur == "terminado":
        return s
    out = Path(project) / f"{cur}.md"
    template = ROOT / "references/plantillas" / f"{cur}.md"
    if not out.exists() or out.read_text(encoding="utf-8") == template.read_text(encoding="utf-8"):
        raise SystemExit(f"La etapa {cur} está vacía; no se avanza.")
    s["completadas"].append(cur)
    i = STAGES.index(cur) + 1
    s["etapa"] = STAGES[i] if i < len(STAGES) else "terminado"
    f.write_text(json.dumps(s, ensure_ascii=False, indent=2), encoding="utf-8")
    return s

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__.strip())
    print(advance(ROOT / "projects" / sys.argv[1]))
