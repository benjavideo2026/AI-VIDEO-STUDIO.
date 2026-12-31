"""Voz argentina masculina para videos. Uso:
  python voz.py grabar  guion.json carpeta [--solo 5,8] [--toma 2]
  python voz.py revisar guion.json carpeta
  python voz.py montar  guion.json carpeta video.mp4 salida.mp4"""
import argparse, difflib, json, os, re, shutil, subprocess, sys, tarfile, tempfile, time, unicodedata, urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CACHE = Path(os.getenv("VOZ_CACHE", Path.home() / ".cache/voz-argentina"))
HF = "https://huggingface.co"
GH = "https://github.com/k2-fsa/sherpa-onnx/releases/download"
WHISPER = "sherpa-onnx-whisper-small"
ARCHIVOS = {
    "voz.gguf": f"{HF}/mradermacher/Llama-3.2-3B-Orpheus-Rioplatense-1795-GGUF/resolve/main/Llama-3.2-3B-Orpheus-Rioplatense-1795.Q4_K_M.gguf",
    "snac.onnx": f"{HF}/onnx-community/snac_24khz-ONNX/resolve/main/onnx/decoder_model.onnx",
    "locutor.onnx": f"{GH}/speaker-recongition-models/3dspeaker_speech_eres2net_base_sv_zh-cn_3dspeaker_16k.onnx",
}
TEXTO_REF = "¡Dos leyendas! ¿Cuál te llevás? Mirá, el dos jota zeta tiene dos turbos."
SR, SALIDA_SR = 24000, 44100


def archivo(nombre):
    p = CACHE / nombre
    if not p.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        print(f"Descargando {nombre}...", flush=True)
        t = p.with_name(f"{nombre}.{os.getpid()}")
        urllib.request.urlretrieve(ARCHIVOS[nombre], t); os.replace(t, p)
    return str(p)


def whisper():
    d = CACHE / WHISPER
    if not d.is_dir():
        CACHE.mkdir(parents=True, exist_ok=True)
        print("Descargando el transcriptor...", flush=True)
        with tempfile.TemporaryDirectory(dir=CACHE) as t:
            urllib.request.urlretrieve(f"{GH}/asr-models/{WHISPER}.tar.bz2", f"{t}/w")
            with tarfile.open(f"{t}/w") as a: a.extractall(t, filter="data")
            os.replace(f"{t}/{WHISPER}", d)
    return d


def leer_guion(ruta):
    g = json.loads(Path(ruta).read_text(encoding="utf-8")); ultimo = 0
    if not g.get("escenas"): raise ValueError("El guion no tiene escenas")
    for i, e in enumerate(g["escenas"]):
        if e["inicio"] < ultimo or e["fin"] <= e["inicio"]: raise ValueError(f"Tiempos inválidos en la escena {i}")
        if not e.get("texto", "").strip(): raise ValueError(f"Escena {i} sin texto")
        if "congelar" in e and not e["inicio"] < e["congelar"] <= e["fin"]: raise ValueError(f"'congelar' fuera de la escena {i}")
        ultimo = e["fin"]
    return g


# ---------- grabar ----------
def grabar(guion, carpeta, solo, toma, parte=None):
    g = leer_guion(guion); Path(carpeta).mkdir(parents=True, exist_ok=True)
    pend = [i for i in (solo if solo is not None else range(len(g["escenas"]))) if not Path(carpeta, f"{i:02}_{toma}.wav").exists()]
    nucleos = os.cpu_count() or 2
    if parte is None:
        archivo("voz.gguf"); archivo("snac.onnx")
        n = 2 if nucleos >= 4 and len(pend) > 1 else 1
        ps = [subprocess.Popen([sys.executable, "-W", "ignore", __file__, "grabar", str(guion), str(carpeta), "--toma", str(toma),
                                "--solo", ",".join(map(str, pend[k::n])), "--hilos", str(max(1, nucleos // n))]) for k in range(n)] if pend else []
        if any([p.wait() for p in ps]): raise RuntimeError("Falló la grabación")
        return
    import numpy as np, onnxruntime as ort, parselmouth as pm, soundfile as sf
    from llama_cpp import Llama
    L = Llama(archivo("voz.gguf"), n_ctx=2048, n_threads=parte, n_threads_batch=nucleos, verbose=False)
    o = ort.SessionOptions(); o.intra_op_num_threads = parte
    S = ort.InferenceSession(archivo("snac.onnx"), o); ent = [x.name for x in S.get_inputs()]
    ref = json.loads((AQUI.parent / "assets/referencia.json").read_text())
    tk = lambda t: [128259] + L.tokenize(f"sergio: {t}".encode(), add_bos=True, special=False) + [128009, 128260, 128261, 128257]
    for i in pend:
        texto = g["escenas"][i]["texto"]
        for intento in range(3):
            t0 = time.time(); L.set_seed(toma * 100 + i + intento * 1000); c = []; tope = 770
            for k in L.generate(tk(TEXTO_REF) + ref + [128258, 128262] + tk(texto), temp=.75, top_p=.9, top_k=0, min_p=0, repeat_penalty=1.1):
                if k == 128258 or len(c) >= tope: break
                if k >= 128266: c.append(k - 128266 - (len(c) % 7) * 4096)
            F = [c[j:j + 7] for j in range(0, len(c) // 7 * 7, 7)]; F = [f for f in F if all(0 <= x < 4096 for x in f)]
            if not F: continue
            capas = ([f[0] for f in F], sum(([f[1], f[4]] for f in F), []), sum(([f[2], f[3], f[5], f[6]] for f in F), []))
            w = S.run(None, {n: np.array([x], dtype=np.int64) for n, x in zip(ent, capas)})[0].reshape(-1).astype("f4")
            f0 = pm.Sound(w.astype("f8"), SR).to_pitch(pitch_floor=65, pitch_ceiling=380).selected_array["frequency"]
            f0 = float(np.median(f0[f0 > 0])) if (f0 > 0).any() else 0
            sf.write(Path(carpeta, f"{i:02}_{toma}.wav"), w, SR)
            print(f"escena {i} toma {toma}: {len(w) / SR:.1f} s, {f0:.0f} Hz ({time.time() - t0:.0f} s)", flush=True)
            if len(c) < tope and 88 < f0 < 155: break


# ---------- revisar ----------
UNI = "cero uno dos tres cuatro cinco seis siete ocho nueve diez".split()

def normal(t):
    t = unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()
    t = re.sub(r"\b(" + "|".join(UNI) + r")\b", lambda m: str(UNI.index(m[1])), t)
    return re.sub(r"[^a-z0-9]", "", t)


def revisar(guion, carpeta):
    import numpy as np, sherpa_onnx as s, soundfile as sf
    g = leer_guion(guion); d = whisper(); n = os.cpu_count() or 2
    asr = s.OfflineRecognizer.from_whisper(encoder=str(d / "small-encoder.int8.onnx"), decoder=str(d / "small-decoder.int8.onnx"),
                                           tokens=str(d / "small-tokens.txt"), language="es", num_threads=n)
    ex = s.SpeakerEmbeddingExtractor(s.SpeakerEmbeddingExtractorConfig(model=archivo("locutor.onnx"), num_threads=n))

    def huella(w):
        t = ex.create_stream(); t.accept_waveform(SR, w); t.input_finished(); v = np.array(ex.compute(t)); return v / np.linalg.norm(v)
    ref = huella(sf.read(AQUI.parent / "assets/muestra.wav", dtype="f4")[0]); res = {}
    for p in sorted(Path(carpeta).glob("[0-9][0-9]_*.wav")):
        i = int(p.stem.split("_")[0])
        if i >= len(g["escenas"]): continue
        w = limpiar(sf.read(p, dtype="f4")[0]); t = asr.create_stream(); t.accept_waveform(SR, np.concatenate([w, np.zeros(SR // 2, "f4")])); asr.decode_stream(t)
        ac = difflib.SequenceMatcher(None, normal(t.result.text), normal(g["escenas"][i].get("esperado", g["escenas"][i]["texto"]))).ratio()
        voz = float(ref @ huella(w)); res[p.name] = {"texto": round(ac, 2), "voz": round(voz, 2)}
        print(f"{p.name} {len(w) / SR:.2f}s texto {ac:.2f} voz {voz:.2f}{'  << REGRABAR' if ac < .9 or voz < .55 else ''} | {t.result.text.strip()}", flush=True)
    Path(carpeta, "revision.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


# ---------- montar ----------
def limpiar(w):
    """Saca silencios de los bordes y acorta las pausas internas largas."""
    import numpy as np
    n = SR // 100; e = np.array([np.sqrt((w[i:i + n] ** 2).mean()) for i in range(0, len(w) - n, n)]); on = e > .018 * e.max()
    i = np.where(on)[0]; k, b = max(0, i[0] - 3), min(len(e), i[-1] + 9); out = []
    while k < b:
        j = k
        while j < b and on[j] == on[k]: j += 1
        s = w[k * n:j * n]
        if not on[k] and j - k > 18 and j < b: h = int(.085 * SR); s = np.concatenate([s[:h] * np.linspace(1, .6, h), s[-h:]])
        out.append(s); k = j
    w = np.concatenate(out).astype("f4"); f = SR // 160
    w[:f] *= np.linspace(0, 1, f); w[-4 * f:] *= np.linspace(1, 0, 4 * f)
    return w


def ffmpeg(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)


def montar(guion, carpeta, video, salida):
    import numpy as np, soundfile as sf
    g = leer_guion(guion); tempo = g.get("tempo", 1.15)
    info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,r_frame_rate:format=duration", "-of", "json", video],
                                     capture_output=True, text=True, check=True).stdout)
    a_, b_ = next(s for s in info["streams"] if s["codec_type"] == "video")["r_frame_rate"].split("/"); fps = float(a_) / float(b_)
    fin = int(min(float(info["format"]["duration"]), g.get("cortar_en") or 1e9) * fps + 1e-6) / fps
    rev = Path(carpeta, "revision.json"); rev = json.loads(rev.read_text(encoding="utf-8")) if rev.exists() else {}
    inter = {"blend": "blend", "mci": "mci:mc_mode=aobmc:vsbmc=1"}[g.get("interpolacion", "mci")]
    with tempfile.TemporaryDirectory() as t:
        def estirar(w, factor, sr_in, filtro=""):
            sf.write(f"{t}/a.wav", w, sr_in); ffmpeg("-i", f"{t}/a.wav", "-af", f"atempo={factor:.5f},aresample={SALIDA_SR}{filtro}", f"{t}/b.wav")
            return sf.read(f"{t}/b.wav", dtype="f4")[0]
        if any(s["codec_type"] == "audio" for s in info["streams"]):
            ffmpeg("-i", video, "-vn", "-ac", 2, "-ar", SALIDA_SR, f"{t}/o.wav"); orig = sf.read(f"{t}/o.wav", dtype="f4")[0]
        else: orig = np.zeros((int(fin * SALIDA_SR), 2), "f4")
        filtros, audio, pistas, corrido, previo, previo_a, libre = [], [], [], 0.0, 0.0, 0.0, 0.0

        def imagen(a, b, extra=0, lento=False):
            n = len(filtros); v = f"[e{n}]trim=start_frame={round(a * fps)}:end_frame={round(b * fps)},setpts=PTS-STARTPTS"
            if lento: v += f",setpts=PTS*{1 + extra / (b - a):.5f},minterpolate=fps={fps}:mi_mode={inter}"
            elif extra: v += f",tpad=stop_mode=clone:stop_duration={extra:.4f}"
            filtros.append(f"{v},fps={fps},setsar=1[v{n}]")

        def sonido(a, b, extra=0):
            o = orig[round(a * SALIDA_SR):round(b * SALIDA_SR)]; n = round((b - a + extra) * SALIDA_SR)
            if extra and len(o) and abs(o).max() > .003: o = estirar(o, (b - a) / (b - a + extra), SALIDA_SR)
            x = np.zeros((n, 2), "f4"); x[:min(n, len(o))] = o[:n]; audio.append(x)

        for i, e in enumerate(g["escenas"]):
            a, b = e["inicio"], min(e["fin"], fin)
            tomas = sorted(Path(carpeta).glob(f"{i:02}_*.wav"))
            if not tomas: raise ValueError(f"Falta grabar la escena {i}")
            if "toma" in e: p = Path(carpeta, f"{i:02}_{e['toma']}.wav")
            else: p = max(tomas, key=lambda q: (min(rev.get(q.name, {}).get("texto", 0), .97), rev.get(q.name, {}).get("voz", 0)))
            w = estirar(limpiar(sf.read(p, dtype="f4")[0]), tempo, SR)
            fuerte = np.sqrt((orig[round(a * SALIDA_SR):round(b * SALIDA_SR)] ** 2).mean()) > .03
            w = np.clip(w / np.sqrt((w[abs(w) > .02] ** 2).mean()) * .13 * e.get("volumen", 1.35 if fuerte else 1), -.97, .97)
            ini = max(a + corrido + .05, libre); falta = ini + len(w) / SALIDA_SR + .05 - (b + corrido)
            extra = float(np.ceil(falta * fps) / fps) if falta > .04 and e.get("extender", True) else 0.0
            pistas.append((ini, w)); libre = ini + len(w) / SALIDA_SR + .04
            print(f"{i:2} {p.name} {ini:6.2f}-{ini + len(w) / SALIDA_SR:6.2f} extra {extra:.2f} {'(sobre sonido) ' if fuerte else ''}{e['texto'][:40]}", flush=True)
            if a > previo_a: sonido(previo_a, a)
            sonido(a, b, extra); previo_a = b
            if extra:
                if "congelar" in e: imagen(previo, e["congelar"], extra); previo = e["congelar"]
                else:
                    if a > previo: imagen(previo, a)
                    imagen(a, b, extra, True); previo = b
                corrido += extra
        if fin - previo_a > .5 / fps: sonido(previo_a, fin)
        if fin - previo > .5 / fps: imagen(previo, fin)
        base = np.concatenate(audio); capa = np.zeros(len(base) + SALIDA_SR * 30, "f4")
        if libre - .04 > len(base) / SALIDA_SR: print("AVISO: la última frase se corta con el final del video")
        for ini, w in pistas: k = int(ini * SALIDA_SR); capa[k:k + len(w)] += w
        sf.write(f"{t}/voz.wav", capa[:len(base)], SALIDA_SR); sf.write(f"{t}/base.wav", base, SALIDA_SR); n = len(filtros)
        todo = [f"[0:v]split={n}" + "".join(f"[e{i}]" for i in range(n)), *filtros, "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]",
                "[1:a]highpass=f=65,equalizer=f=3500:t=q:w=1:g=2,acompressor=threshold=-14dB:ratio=2:attack=8:release=100:makeup=1.3,pan=stereo|c0=c0|c1=c0,asplit[vz][sc]",
                "[2:a][sc]sidechaincompress=threshold=0.008:ratio=20:attack=8:release=350[m]",
                "[m][vz]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89:level=false[a]"]
        ffmpeg("-i", video, "-i", f"{t}/voz.wav", "-i", f"{t}/base.wav", "-filter_complex", ";".join(todo), "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
               "-crf", 18, "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", salida)
    print(f"Listo: {salida} ({len(base) / SALIDA_SR:.2f} s)")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("accion", choices=["grabar", "revisar", "montar"]); p.add_argument("guion"); p.add_argument("carpeta")
    p.add_argument("video", nargs="?"); p.add_argument("salida", nargs="?")
    p.add_argument("--solo", type=lambda s: [int(x) for x in s.split(",") if x]); p.add_argument("--toma", type=int, default=1)
    p.add_argument("--hilos", type=int, help=argparse.SUPPRESS)
    a = p.parse_args()
    try:
        if a.accion == "grabar": grabar(a.guion, a.carpeta, a.solo, a.toma, a.hilos)
        elif a.accion == "revisar": revisar(a.guion, a.carpeta)
        else:
            if not (a.video and a.salida): p.error("montar necesita video y salida")
            if Path(a.video).resolve() == Path(a.salida).resolve(): p.error("la salida no puede ser el video original")
            if not (shutil.which("ffmpeg") and shutil.which("ffprobe")): raise RuntimeError("Falta FFmpeg")
            montar(a.guion, a.carpeta, a.video, a.salida)
    except (ValueError, RuntimeError, ImportError, FileNotFoundError) as e:
        raise SystemExit(f"Error: {e}")
