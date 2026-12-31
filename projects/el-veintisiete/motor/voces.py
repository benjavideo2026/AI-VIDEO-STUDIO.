"""Arma las voces del capitulo con las tomas de la skill voz-argentina y ajusta la duracion de los planos.
Uso: python voces.py <carpeta skill/scripts> <guion-voz.json> <carpeta tomas> <salida>"""
import sys,json,subprocess,numpy as np,soundfile as sf,parselmouth
from pathlib import Path
from parselmouth.praat import call
sys.path.insert(0,sys.argv[1]);import voz
G=json.load(open(sys.argv[2],encoding="utf-8"))["escenas"];TO,OUT=Path(sys.argv[3]),Path(sys.argv[4]);OUT.mkdir(parents=True,exist_ok=True)
R=json.loads((TO/"revision.json").read_text());J={}
for i,e in enumerate(G):
    p=max(TO.glob(f"{i:02}_*.wav"),key=lambda q:(min(R.get(q.name,{}).get("texto",0),.97),R.get(q.name,{}).get("voz",0)))
    x=voz.limpiar(sf.read(p,dtype="f4")[0]).astype(float);te=1.12
    if e["quien"]=="R":   # el padre: la misma voz, mas grave y mas pausada
        s=parselmouth.Sound(x,voz.SR);m=call(s.to_pitch(),"Get quantile",0,0,.5,"Hertz");x=call(s,"Change gender",70,320,.88,m*.80,.9,1.0).values[0];te=1.03
    sf.write(OUT/"t.wav",x,voz.SR);d=OUT/f"{e['id']}.wav";subprocess.run(["ffmpeg","-v","error","-y","-i",OUT/"t.wav","-af",f"atempo={te},aresample=44100",d],check=True)
    n=sf.info(d).duration;J[e["id"]]={"quien":e["quien"],"texto":e["texto"].replace("ve ocho","V8"),"dur":round(n,3)};print(e["id"],p.name,round(n,2),R.get(p.name))
(OUT/"t.wav").unlink();json.dump(J,open(OUT/"voces.json","w",encoding="utf-8"),ensure_ascii=False)
# cada plano dura al menos lo que duran sus frases; una frase puede seguir en el plano siguiente si este no habla
C=json.load(open("capitulo1.json"));P=C["planos"]
for i,(id,d,v) in enumerate(P):
    t=0
    for q in v:q[1]=round(max(q[1],t),2);t=q[1]+J[q[0]]["dur"]+.12
    libre=P[i+1][1]-.2 if i+1<len(P) and not P[i+1][2] and id in("E02-P01","E02-P04") else 0
    P[i][1]=round(max(d,np.ceil((t+.12-libre)*24)/24),4)
json.dump(C,open("capitulo1.json","w"));print("total",round(sum(p[1] for p in P),1))
