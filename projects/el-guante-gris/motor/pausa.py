import json,numpy as np,soundfile as sf
q=json.load(open('t/d_ahora.json'));x,sr=sf.read(q['f']);h=int(.02*sr);e=np.sqrt(np.convolve(x**2,np.ones(h)/h,'same'));a,b=int(q['a']*sr),int(q['b']*sr);on=e>e.max()*.05
g=[];i=a
while i<b:
    if not on[i]:
        j=i
        while j<b and not on[j]:j+=1
        g.append((j-i,i,j));i=j
    i+=1
g=[k for k in g if k[1]>a+.1*sr];g=sorted(sorted(g)[-3:],key=lambda k:k[1]);f=int(g[-1][2]+.22*sr);k=f+int(np.argmin(e[f:b-int(.16*sr)]));print('corte',k/sr,'fin',b/sr,[round(float(v),3) for v in e[g[-1][2]:b:int(.03*sr)]]);g.append((0,k,k));print([(round(l/sr,2),round(i/sr,2)) for l,i,j in g]);o=[];p=0
for (l,i,j),s in zip(g,(.42,.5,.42)):m=(i+j)//2;o+=[x[p:m]*np.r_[np.ones(m-p-240),np.linspace(1,0,240)],np.zeros(int(s*sr))];p=m
o.append(x[p:]);y=np.concatenate(o);sf.write('t/d_ahora_p.wav',y,sr);q.update(f='t/d_ahora_p.wav',b=q['b']+1.34,d=q['d']+1.34,k=1.0);json.dump(q,open('t/d_ahora.json','w'),ensure_ascii=False)
