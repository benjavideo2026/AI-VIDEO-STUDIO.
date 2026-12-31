"""Elige la toma mas clara de cada frase. Uso: python tomas.py <modelo.onnx> <dir whisper> <salida> <parte> <total>"""
import sys,io,re,wave,json,time,unicodedata,difflib,numpy as np,soundfile as sf,parselmouth
from pathlib import Path
from parselmouth.praat import call
from scipy.signal import resample_poly
from piper_tts import PiperVoice,SynthesisConfig
from faster_whisper import WhisperModel
M,WD,OUT,PA,TO=sys.argv[1],sys.argv[2],Path(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);OUT.mkdir(exist_ok=True,parents=True)
P={"N":(.87,130,1.2),"R":(.79,94,.85)}
src=Path(__file__).with_name("voces.py").read_text(encoding="utf-8");L=eval(re.search(r"\nL = (\[.*?\n\])",src,re.S)[1])
v=PiperVoice.load(M);w=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=1,download_root=WD);T0=time.time()
nm=lambda s:"".join(re.findall("[a-z0-9]",unicodedata.normalize("NFKD",re.sub("ciento cuarenta y siete","147",s.lower()).replace("diecinueve","19").replace("veintisiete","27").replace("cero","0")).encode("ascii","ignore").decode()))
CFG=[(1.12,.35,.4),(1.2,.45,.5),(1.12,.6,.6),(1.25,.3,.3),(1.18,.55,.7),(1.05,.4,.5),(1.22,.6,.5)]
for n,(id,p,t) in enumerate(L):
    if n%TO!=PA:continue
    best=(-1,)
    for c in CFG:
        if best[0]>=.985 or time.time()-T0>85:break
        b=io.BytesIO();q=wave.open(b,"wb");v.synthesize_wav(t,q,syn_config=SynthesisConfig(length_scale=c[0]*(1.08 if p=="R" else 1),noise_scale=c[1],noise_w_scale=c[2]));q.close();b.seek(0)
        x=np.frombuffer(wave.open(b).readframes(-1),np.int16)/32768.;f,to,r=P[p]
        x=call(parselmouth.Sound(x,22050),"Change gender",120,420,f,to,r,1.0).values[0]
        i=np.where(abs(x)>.012*abs(x).max()+.002)[0];x=x[max(i[0]-441,0):i[-1]+1300];x=np.tanh(x/np.sqrt((x**2).mean())*.11*1.2)/1.2
        h=" ".join(s.text for s in w.transcribe(np.pad(resample_poly(x,320,441),8000).astype("float32"),language="es",beam_size=2)[0])
        s=difflib.SequenceMatcher(None,nm(t),nm(h)).ratio()
        if s>best[0]:best=(s,x,h,c)
    s,x,h,c=best;sf.write(OUT/f"{id}.wav",x,22050);(OUT/f"{id}.json").write_text(json.dumps({"quien":p,"texto":t,"dur":round(len(x)/22050,3)},ensure_ascii=False),encoding="utf-8");print(f"{s:.2f} {id} {len(x)/22050:.2f}s {h.strip()}",flush=True)
