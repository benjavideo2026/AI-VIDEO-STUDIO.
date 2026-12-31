"""Uso: python scripts/new_project.py "Nombre del video" """
import json, re, sys, shutil, unicodedata
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def slugify(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

def create(name, root=ROOT):
    slug = slugify(name)
    if not slug:
        raise SystemExit("Nombre inválido")
    p = root / "projects" / slug
    if p.exists():
        raise SystemExit(f"Ya existe: {p}")
    for d in ("assets/characters", "assets/environments", "renders"):
        (p / d).mkdir(parents=True)
    for t in sorted((ROOT / "references/plantillas").glob("*.md")):
        shutil.copy(t, p / t.name)
    (p / "estado.json").write_text(json.dumps({"nombre": name, "etapa": "00-brief", "completadas": []}, ensure_ascii=False, indent=2), encoding="utf-8")
    (p / "resumen.md").write_text(f"# {name}\n\nEtapa: 00-brief\n", encoding="utf-8")
    return p

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__.strip())
    print(create(" ".join(sys.argv[1:])))
