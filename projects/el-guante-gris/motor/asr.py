import sys;H=sys.argv[1] if len(sys.argv)>1 else ''
import wave,json,re,numpy as np,difflib,unicodedata
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
TL=json.load(open(f'timeline{H}.json'));w=wave.open(f'a/voz{H}.wav');x=np.frombuffer(w.readframes(10**9),np.int16).astype(np.float32)/32768
# a 16k (interpolacion simple alcanza para reconocimiento)
n=int(len(x)*16000/44100);x=np.interp(np.arange(n)*44100/16000,np.arange(len(x)),x).astype(np.float32)
s,_=m.transcribe(x,language='es',word_timestamps=True,beam_size=1)
A=[(q.word,q.start,q.end) for g in s for q in g.words]
N=lambda z:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',z.lower()).encode('ascii','ignore').decode())
for o in TL:
    toks=o['text'].split();a=[q for q in A if o['t']-.15<=(q[1]+q[2])/2<o['t']+o['dur']]
    print(f"{o['id']:9}{o['t']:7.2f} {o['dur']:.2f} |",''.join(q[0] for q in a))
    # base: proporcional a letras; anclas: palabras reconocidas
    L=np.cumsum([0]+[len(N(k))+2 for k in toks]);st=o['t']+L[:-1]/L[-1]*o['voice'];kn=[0];vt=[o['t']]
    for b in difflib.SequenceMatcher(None,[N(k) for k in toks],[N(q[0]) for q in a]).get_matching_blocks():
        for i in range(b.size):
            tt=max(a[b.b+i][1],o['t'])
            if b.a+i>0 and tt>vt[-1]: kn.append(b.a+i);vt.append(tt)
    kn.append(len(toks));vt.append(max(o['t']+o['voice'],vt[-1]+.05))
    pos=np.interp(np.arange(len(toks)+1),kn,vt)
    o['w']=[[k,round(float(pos[i]),3)] for i,k in enumerate(toks)]
json.dump(TL,open(f'timeline{H}.json','w'),ensure_ascii=False,indent=0)
