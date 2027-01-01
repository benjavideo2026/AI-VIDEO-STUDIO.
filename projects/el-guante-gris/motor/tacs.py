# corrige en timeline{h}.json el comienzo de cada palabra repetida mirando el volumen de la voz
import sys,json,wave,numpy as np
h=sys.argv[1];ids=sys.argv[2].split(',');T=json.load(open(f'timeline{h}.json'));w=wave.open(f'a/voz{h}.wav');x=np.frombuffer(w.readframes(10**9),np.int16)/32768;sr=44100
for o in T:
    if o['id'] not in ids:continue
    a=int(o['t']*sr);y=np.abs(x[a:a+int(o['voice']*sr)]);n=int(.02*sr);e=np.sqrt(np.convolve(y**2,np.ones(n)/n,'same'));m=e.max();k=len(o['w']);best=None
    for th in np.linspace(.08,.6,40):
        on=e>m*th;ed=np.where(on[1:]&~on[:-1])[0]/sr
        if on[0]:ed=np.r_[0,ed]
        z=[]
        for q in ed:
            if not z or q-z[-1]>.16:z.append(q)
        if len(z)==k:best=z;break
    print(o['id'],best)
    if best:
        for p,q in zip(o['w'],best):p[1]=round(o['t']+float(q),3)
json.dump(T,open(f'timeline{h}.json','w'),ensure_ascii=False,indent=0)
