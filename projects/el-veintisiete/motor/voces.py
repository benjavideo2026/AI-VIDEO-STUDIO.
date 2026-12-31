"""Genera las voces del capítulo 1. Uso: python voces.py <modelo.onnx> <salida>"""
import sys, json, wave, subprocess
from pathlib import Path
import numpy as np, parselmouth, soundfile as sf
from parselmouth.praat import call
from piper_tts import PiperVoice, SynthesisConfig
MODELO, OUT = sys.argv[1], Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
# personaje: (formantes, tono medio Hz, rango, velocidad piper)
P = {"N": (0.86, 128, 1.2, 1.1), "R": (0.78, 92, 0.8, 1.22)}
L = [
 ("e01a","N","Este auto chocó el año que nací yo."),("e01b","N","Y nadie me quiere decir por qué."),
 ("e02a","N","Soy Nico. Diecinueve años, registro nuevo, cero pesos."),("e02b","N","Y el bondi no me para."),
 ("e03a","N","Ayer mi viejo me mandó al galpón a buscar una llave inglesa."),("e03b","N","Encontré otra cosa."),
 ("e04","N","Un Fiat ciento cuarenta y siete."),
 ("e05a","N","Le falta un faro."),("e05b","N","El radiador. La batería."),("e05c","N","Y media trompa."),
 ("e06a","R","Y el motor está fundido."),("e06b","N","¿Qué le pasó?"),("e06c","R","Choqué. El año que naciste vos."),
 ("e07a","N","¿Y este veintisiete?"),("e07b","R","Eso dejalo como está."),
 ("e08a","R","Si lo hacés andar, es tuyo."),("e08b","N","No sé nada de motores. Obvio que dije que sí."),
 ("e09a","N","¿Por dónde arranco?"),("e09b","N","¿Abro el motor o salgo a buscar los repuestos?"),("e09c","N","Votá en los comentarios."),
]
v = PiperVoice.load(MODELO); R = {}
for id, p, t in L:
    f, tono, rng, vel = P[p]
    tmp = OUT / f"_{id}.wav"
    with wave.open(str(tmp), "wb") as w:
        v.synthesize_wav(t, w, syn_config=SynthesisConfig(length_scale=vel, noise_scale=0.6, noise_w_scale=0.7))
    s = parselmouth.Sound(str(tmp))
    s = call(s, "Change gender", 100, 500, f, tono, rng, 1.0)
    x = s.values[0]; fs = int(s.sampling_frequency)
    e = np.abs(x) > 0.012 * np.abs(x).max() + 0.002
    i = np.where(e)[0]; x = x[max(i[0]-int(.02*fs),0): i[-1]+int(.06*fs)]
    x = x / np.sqrt((x**2).mean()) * 0.11
    x = np.tanh(x*1.2)/1.2
    sf.write(OUT / f"{id}.wav", x, fs); tmp.unlink()
    R[id] = {"quien": p, "texto": t, "dur": round(len(x)/fs, 3)}
(OUT / "voces.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
for k, r in R.items(): print(k, r["quien"], r["dur"], r["texto"])
