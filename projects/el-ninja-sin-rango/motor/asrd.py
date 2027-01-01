# verifica candidatos: entra 'wav<TAB>texto' sale similitud y duracion util
import sys,re,subprocess,difflib,unicodedata,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
NU={'0':'cero','1':'uno','2':'dos','5':'cinco','10':'diez','50':'cincuenta','20':'veinte','90':'noventa','9':'nueve','3':'tres','100':'cien','1000':'mil','40':'cuarenta','3':'tres','2':'dos'}
N=lambda z:re.sub(r'[^a-z ]','',' '.join(NU.get(re.sub(r'\D','',w),w) if re.search(r'\d',w) else w for w in unicodedata.normalize('NFKD',z.lower()).encode('ascii','ignore').decode().split()))
for l in sys.stdin:
    f,t=l.rstrip('\n').split('\t')
    LT={'f':'efe','d':'de','c':'ce','b':'be','s':'ese'};x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    s,_=m.transcribe(x,language='es',beam_size=1,word_timestamps=True);s=list(s);h=' '.join(g.text for g in s);h=re.sub(r'\b([FDCBSfdcbs])\b',lambda q:LT[q[1].lower()],h);W=[w for g in s for w in g.words]
    print(round(difflib.SequenceMatcher(None,N(t),N(h)).ratio(),3),round(W[0].start,2) if W else 0,round(W[-1].end,2) if W else 0,round(len(x)/16000,2),h.strip(),sep='\t',flush=True)
