import sys,os,torch,json,subprocess,torchaudio as ta,re
k,n=map(int,sys.argv[1:3]);torch.set_num_threads(2)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as M
from lines import LINES
m=M.from_pretrained(device='cpu');os.makedirs('t',exist_ok=True)
A=subprocess.Popen(['ve/bin/python','-W','ignore','asrd.py'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
CF={'papa':('a/p_gig.wav',.45,.45),'senora':('a/p_nona.wav',.4,.35),'relator':('a/p_teo.wav',.5,.35),'vecino':('a/p_abuelo2.wav',.45,.35),'vecino2':('a/p_abuelo2.wav',.3,.3),'teo':('a/p_teo.wav',.85,.35),'luna':('a/p_luna.wav',.7,.4),'bruno':('a/p_bruno2.wav',1.0,.3),'abuelo':('a/p_abuelo2.wav',.6,.4),'panadero':('a/p_abuelo2.wav',.6,.4),'teo':('a/p_teo.wav',.85,.35),'luna':('a/p_luna.wav',.7,.4),'bruno':('a/p_bruno2.wav',1.0,.3),'abuelo':('a/p_abuelo2.wav',.6,.4),'milo':('a/p_teo.wav',.85,.35),'ramiro':('a/p_bruno2.wav',1.0,.3),'nona':('a/p_nona.wav',.6,.4),'sofi':('a/p_luna.wav',.7,.4),'gigante':('a/p_gig.wav',.5,.4)}
for i,(id,who,tx,_,mood) in enumerate(LINES):
    if i%n!=k or os.path.exists(f't/{id}.json'):continue
    t=re.sub(r'\b([FDCBAS])(?=[.,])',lambda q:{'F':'efe','D':'de','C':'ce','B':'be','A':'a','S':'ese'}[q[1]],tx.replace('*','').replace('Ñoqui','Nióqui')).replace('La F no','La efe no');p,e,c=CF[who];e=e-.25 if mood in('triste','nada') and who=='milo' else e;best=None;L=len(t)
    for s in range(5):
        torch.manual_seed(100+s);f=f't/{id}_{s}.wav';ta.save(f,m.generate(t,language_id='es',audio_prompt_path=p,exaggeration=e,cfg_weight=c),m.sr)
        A.stdin.write(f+'\t'+t+'\n');A.stdin.flush();r=A.stdout.readline().rstrip('\n').split('\t');sim,a,b,d=map(float,r[:4]);sc=sim-max(0,(b-a)-L/11)*.1-max(0,d-b-1.5)*.03
        q=dict(f=f,sim=sim,a=a,b=b,d=d,h=r[4],sc=sc,cps=L/max(.1,b-a))
        if not best or sc>best['sc']:best=q
        if sc>.97:break
    json.dump(best,open(f't/{id}.json','w'),ensure_ascii=False);print(id,s+1,round(best['sim'],2),round(best['cps'],1),best['h'],flush=True)
print('fin',k)
