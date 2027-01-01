import wave,subprocess,json,numpy as np,os,re
from concurrent.futures import ThreadPoolExecutor
from piper_tts import PiperVoice,SynthesisConfig
from lines import LINES
os.makedirs('a',exist_ok=True)
v=PiperVoice.load('ald.onnx');r=v.config.sample_rate;sr=44100
# semitonos, velocidad final, fx extra
P={'teo':(3.2,1.16,''),'bruno':(0.3,1.05,''),'gigante':(-4,.9,',aecho=0.8:0.7:60|130:0.35|0.22,bass=g=5')}
def one(a):
    id,who,txt,gap,m=a;st,sp,fx=P[who];k=2**(st/12)
    f=f'a/{id}.raw.wav'
    subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-af',
     f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,asetrate={int(r*k)},aresample={sr},atempo={sp/k:.4f},highpass=f=90{fx},equalizer=f=3000:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-15:TP=-2:LRA=7,aresample={sr}',
     '-ac','1',f'a/{id}.wav'],check=True)
    with wave.open(f'a/{id}.wav') as w: return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
for id,who,txt,gap,m in LINES:
    with wave.open(f'a/{id}.raw.wav','wb') as w:
        v.synthesize_wav(txt.replace('*',''),w,syn_config=SynthesisConfig(length_scale=float(os.environ.get('LS','1')),noise_scale=.7,noise_w_scale=.6))
with ThreadPoolExecutor(4) as e: D=list(e.map(one,LINES))
t=0;out=[];x=np.zeros(0)
for (id,who,txt,gap,m),d in zip(LINES,D):
    L=len(d)/sr;n=round((L+gap)*30)/30   # corte en cuadro exacto
    out.append(dict(id=id,who=who,text=txt,t=round(t,4),voice=round(L,3),dur=round(n,4),mood=m))
    x=np.concatenate([x,d,np.zeros(max(0,int(round((t+n)*sr))-len(x)-len(d)))]);t+=n
with wave.open('a/voz.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32000).clip(-32768,32767).astype(np.int16).tobytes())
json.dump(out,open('timeline.json','w'),ensure_ascii=False,indent=0)
W=sum(len(l[2].split()) for l in LINES);print('total',t,'pal/s',W/t)
