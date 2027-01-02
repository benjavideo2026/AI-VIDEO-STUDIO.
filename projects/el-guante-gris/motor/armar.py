import json,subprocess,wave,numpy as np
import sys,importlib;H=sys.argv[1] if len(sys.argv)>1 else '';LINES=importlib.import_module('lines'+(H or '1')).LINES
sr=44100;t=.12;T=[];V=[]
G=dict(papa=1.1,milo=1,ramiro=1,nona=1.05,sofi=1,relator=1,senora=1.05,vecino=1,vecino2=1.1,gigante=1.15,panadero=1.05)
FX={'papa':'highpass=f=60,equalizer=f=150:t=q:w=1:g=3,aecho=.9:.6:45|90:.16|.08','panadero':'highpass=f=60,equalizer=f=180:t=q:w=1:g=2,aecho=.9:.5:28:.07','gigante':'asubboost=dry=.9:wet=.5,highpass=f=40,equalizer=f=110:t=q:w=1:g=4,aecho=.85:.7:60|130:.28|.16','nona':'highpass=f=60,equalizer=f=180:t=q:w=1:g=2,aecho=.9:.5:28:.08','senora':'highpass=f=80,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1:g=3,aecho=.9:.5:40:.08','relator':'highpass=f=65,equalizer=f=170:t=q:w=1:g=2.5,equalizer=f=3000:t=q:w=1.2:g=2,aecho=.9:.5:40:.05','vecino':'highpass=f=60,equalizer=f=160:t=q:w=1:g=2,lowpass=f=7500,aecho=.9:.6:50:.1','vecino2':'highpass=f=50,asubboost=dry=.9:wet=.4,equalizer=f=130:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1:g=4,lowpass=f=8000,aecho=.9:.6:60:.1','milo':'highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=2.5','ramiro':'highpass=f=90,equalizer=f=2500:t=q:w=1:g=2','sofi':'highpass=f=130,equalizer=f=3500:t=q:w=1:g=1.5'}
for id,w,x,p,m in LINES:
    q=json.load(open(f't/{id}.json'));L=len(x.replace('*',''))
    def dec(fx):
        return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',q['f'],'-af',fx,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    a=dec('anull');h=441;e=np.sqrt(np.convolve(a**2,np.ones(h)/h,'same'));th=e.max()*.03
    i0=max(0,np.argmax(e>th)/sr-.03);fin=min(len(a)/sr,q['b']+.45);on=np.where(e[:int(fin*sr)]>th)[0];i1=on[-1]/sr+.08
    meta=15.6 if m in('triste','misterio','miedo','nada') else 16.6
    if w in('senora','vecino','vecino2','papa','nona','gigante','panadero'):meta=13.5
    k=min(1.08,max(.84,meta/(L/(i1-i0))));k=min(k,1.0) if L/(i1-i0)>12 else k
    k=q.get('k',k)
    y=dec(f'atrim={i0:.5f}:{i1:.5f},asetpts=PTS-STARTPTS,rubberband=tempo={k}:pitchq=quality:formant=preserved,{FX[w]},acompressor=threshold=-20dB:ratio=3:attack=6:release=120').copy()
    r=np.sqrt((y[np.abs(y)>.01]**2).mean());y*=.12*G[w]/r;f=int(.012*sr);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
    v=len(y)/sr;d=round((v+p)*30)/30;T.append(dict(id=id,who=w,text=x,t=round(t,4),voice=round(v,3),dur=round(d,4),mood=m));V.append((t,y));print(f'{id:10}{v:5.2f}s {L/v:5.1f} c/s  tempo {k:.2f} sim {q["sim"]}');t+=d
T[0]['dur']+=.0;N=np.zeros(int((t+1)*sr))
for a,y in V:i=int(a*sr);N[i:i+len(y)]+=y
N=np.tanh(N*1.0/.9)*.9
if len(sys.argv)>2:
    # conserva los tiempos ya renderizados
    B={q['id']:q['t'] for q in json.load(open(sys.argv[2]))};N=np.zeros(int((t+1)*sr))
    for o,(a,y) in zip(T,V):i=int(B[o['id']]*sr);N[i:i+len(y)]+=y
    N=np.tanh(N*1.0/.9)*.9
o=wave.open(f'a/voz{H}.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((N/max(1,abs(N).max())*32000).astype(np.int16).tobytes());o.close()
json.dump(T,open(f'timeline{H}.json','w'),ensure_ascii=False,indent=0);print('total',round(t,1),'s', round(sum(len(x[2].split()) for x in LINES)/t,2),'palabras/s')
