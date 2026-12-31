"""Uso: python scripts/check_export.py video.mp4 [ancho alto]"""
import json, shutil, subprocess, sys

def check(path, width=1080, height=1920):
    if not shutil.which("ffprobe"):
        raise SystemExit("ffprobe no está instalado: no se puede verificar.")
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", path], capture_output=True, text=True)
    if r.returncode:
        return [f"No se pudo leer: {r.stderr.strip()}"]
    st = json.loads(r.stdout)["streams"]
    v = next((s for s in st if s["codec_type"] == "video"), None)
    a = next((s for s in st if s["codec_type"] == "audio"), None)
    errs = []
    if not v: return ["Sin pista de video"]
    if (v["width"], v["height"]) != (width, height): errs.append(f"Resolución {v['width']}x{v['height']}, esperada {width}x{height}")
    if v["codec_name"] != "h264": errs.append(f"Video {v['codec_name']}, esperado h264")
    if not a: errs.append("Sin audio")
    elif a["codec_name"] != "aac": errs.append(f"Audio {a['codec_name']}, esperado aac")
    return errs

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__.strip())
    size = map(int, sys.argv[2:4]) if len(sys.argv) > 3 else (1080, 1920)
    e = check(sys.argv[1], *size)
    print("OK" if not e else "\n".join(e)); sys.exit(bool(e))
