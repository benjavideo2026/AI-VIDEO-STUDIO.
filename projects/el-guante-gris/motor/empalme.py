import wave,subprocess,json,numpy as np
sr=44100;w=wave.open('a/voz5_orig.wav');V=np.frombuffer(w.readframes(10**9),np.int16).astype(float)/32768;TL={o['id']:o for o in json.load(open('timeline5.json'))}
FX={'milo':'highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=2.5','ramiro':'highpass=f=90,equalizer=f=2500:t=q:w=1:g=2'}
def rms(x):return np.sqrt((x[np.abs(x)>.01]**2).mean())
def pon(id,f,a,b,L,who):
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',f'atrim={a}:{b},asetpts=PTS-STARTPTS,rubberband=tempo={max(1,(b-a)/L):.3f}:pitchq=quality:formant=preserved,{FX[who]},acompressor=threshold=-20dB:ratio=3:attack=6:release=120','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float).copy()
    i=int(TL[id]['t']*sr);n=int(L*sr);o=V[i:i+n].copy();y=y[:n]*rms(o)/rms(y)*1.08;k=int(.012*sr);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);V[i:i+n]=0;V[i:i+len(y)]=y;print(id,len(y)/sr,abs(y).max())
pon('e_larga','t/r_sem_22_0.wav',.10,1.42,1.42,'milo');pon('e_chau','t/r_chau_17_1.wav',0,1.3,1.3,'ramiro')
V=np.clip(V,-.99,.99);o=wave.open('a/voz5.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((V*32767).astype(np.int16).tobytes());o.close()
