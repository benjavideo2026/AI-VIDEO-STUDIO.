"""CSV (inicio,fin,texto; segundos) -> SRT. Uso: python scripts/make_srt.py in.csv out.srt"""
import csv, sys

def ts(sec):
    ms = round(float(sec) * 1000)
    h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def convert(rows):
    out, last = [], 0.0
    for i, r in enumerate(rows, 1):
        a, b = float(r["inicio"]), float(r["fin"])
        if a < last or b <= a:
            raise ValueError(f"Tiempos inválidos en fila {i}")
        last = b
        out.append(f"{i}\n{ts(a)} --> {ts(b)}\n{r['texto']}\n")
    return "\n".join(out)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__.strip())
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
        data = convert(csv.DictReader(f))
    open(sys.argv[2], "w", encoding="utf-8").write(data)
