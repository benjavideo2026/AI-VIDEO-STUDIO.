"""Inventario con hash y duplicados. No borra nada. Uso: python scripts/manifest.py <carpeta>"""
import csv, hashlib, sys
from pathlib import Path

def build(folder):
    folder = Path(folder)
    if not folder.is_dir():
        raise SystemExit(f"No existe la carpeta: {folder}")
    out = folder / "manifest.csv"; old = {}
    if out.exists():
        with out.open(encoding="utf-8", newline="") as f:
            old = {r["archivo"]: r for r in csv.DictReader(f)}
    seen, rows = {}, []
    for p in sorted(folder.rglob("*")):
        if not p.is_file() or p.name in ("manifest.csv", "README.md"):
            continue
        h = hashlib.sha256()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        h = h.hexdigest(); name = p.relative_to(folder).as_posix(); prev = old.get(name, {})
        rows.append({"archivo": name, "sha256": h, "duplicado_de": seen.get(h, ""),
                     "origen": prev.get("origen", ""), "licencia": prev.get("licencia", "")})
        seen.setdefault(h, name)
    with out.open("w", encoding="utf-8", newline="") as f:
        wr = csv.DictWriter(f, ["archivo", "sha256", "duplicado_de", "origen", "licencia"]); wr.writeheader(); wr.writerows(rows)
    return rows

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__.strip())
    r = build(sys.argv[1]); print(len(r), "archivos;", sum(bool(x["duplicado_de"]) for x in r), "duplicados")
