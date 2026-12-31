"""Agrega a voces.json la apertura de boca (24 por segundo). Uso: python boca.py <carpeta voces> <salida json>"""
import sys,json,numpy as np,soundfile as sf
D=sys.argv[1];J=json.load(open(D+"/voces.json",encoding="utf-8"))
for k,r in J.items():
    x,fs=sf.read(f"{D}/{k}.wav");n=int(np.ceil(len(x)/fs*24))+1
    e=np.array([np.sqrt((x[max(0,int((i-.6)/24*fs)):int((i+.6)/24*fs)+1]**2).mean()) if int((i-.6)/24*fs)<len(x) else 0 for i in range(n)])
    r["env"]=[round(float(v),2) for v in np.clip((e/np.percentile(e,92)-.12)*1.0,0,1)]
json.dump(J,open(sys.argv[2],"w",encoding="utf-8"),ensure_ascii=False)
