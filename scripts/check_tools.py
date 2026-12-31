import importlib.util, os, shutil
for c in ("claude", "python", "python3", "node", "npx", "ffmpeg", "ffprobe", "rtk", "headroom", "gemini"):
    print(f"{c:10} {'detectado' if shutil.which(c) else 'no detectado'}")
try:
    g = importlib.util.find_spec("google.genai") is not None
except ModuleNotFoundError:
    g = False
print("google-genai", "detectado" if g else "no detectado")
print("GEMINI_API_KEY", "definida" if os.getenv("GEMINI_API_KEY") else "no definida")
print("Plugins, GSAP y Computer Use: revisar con /plugin, package.json y /mcp.")
