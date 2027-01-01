import numpy as np,json,wave
from scipy.signal import butter,lfilter
sr=44100;TL=json.load(open('timeline.json'));DUR=TL[-1]['t']+TL[-1]['dur'];N=int(DUR*sr)+sr
rng=np.random.default_rng(7);M=np.zeros(N);F=np.zeros(N)
tt=lambda d:np.arange(int(d*sr))/sr
def filt(x,f,k='low'):b,a=butter(2,np.array(f)/(sr/2),k);return lfilter(b,a,x)
def add(B,x,t,g=1):
    i=int(t*sr)
    if i<0 or i>=N:return
    x=x[:N-i];B[i:i+len(x)]+=x*g
hz=lambda n:440*2**((n-69)/12)
# --- instrumentos ---
def pluck(n,d=.35):t=tt(d);f=hz(n);return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)+.2*np.sin(6*np.pi*f*t))*np.exp(-t*9)*np.minimum(1,t*400)
def bass(n,d=.3):t=tt(d);f=hz(n);return np.tanh(2*np.sin(2*np.pi*f*t))*np.exp(-t*5)*np.minimum(1,t*200)
def pad(n,d):t=tt(d);f=hz(n);x=sum(np.sin(2*np.pi*f*k*t*(1+e)+k)/k for k in(1,2,3) for e in(-.003,.003));return x*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.25)*.3
def kick():t=tt(.25);return np.sin(2*np.pi*(50*t+22*(1-np.exp(-t*30))/3))*np.exp(-t*13)
def hat():t=tt(.05);return filt(rng.standard_normal(len(t)),7000,'high')*np.exp(-t*80)
def snare():t=tt(.16);return (filt(rng.standard_normal(len(t)),1500,'high')*.6+np.sin(2*np.pi*190*t)*.5)*np.exp(-t*24)
K,HA,SN=kick(),hat(),snare()
MOOD={ # bpm, acordes, estilo
'feliz':(126,[[60,64,67],[67,71,74],[69,72,76],[65,69,72]],'pop'),
'triste':(84,[[57,60,64],[53,57,60],[60,64,67],[55,59,62]],'suave'),
'misterio':(96,[[57,60,64],[56,59,64],[55,60,64],[54,57,62]],'suave'),
'heroe':(132,[[65,69,72],[67,71,74],[69,72,76],[60,64,67]],'pop'),
'pelea':(140,[[57,60,64],[57,60,64],[53,57,60],[55,59,62]],'rock'),
'miedo':(100,[[50,53,57],[50,53,56],[46,50,53],[49,52,56]],'terror')}
i=0
while i<len(TL):
    j=i
    while j<len(TL) and TL[j]['mood']==TL[i]['mood']:j+=1
    t0=TL[i]['t'];t1=TL[j-1]['t']+TL[j-1]['dur'];m=TL[i]['mood'];i=j
    if m=='nada':continue
    bpm,ch,st=MOOD[m];b=60/bpm;B=np.zeros(N);k=0;t=t0
    while t<t1-.05:
        c=ch[(k//8)%4]
        if st in('pop','rock'):
            add(B,pluck(c[[0,1,2,1,0,2,1,2][k%8]]+12),t,.16)
            if k%2==0:add(B,bass(c[0]-24),t,.2)
            if k%4==0:add(B,K,t,.5)
            if k%4==2:add(B,SN,t,.2)
            add(B,HA,t,.07)
            if st=='rock':add(B,bass(c[0]-12,.18),t,.12)
            if k%8 in(0,3,6) and st=='pop':
                for n in c:add(B,pluck(n,.25),t,.07)
        elif st=='suave':
            if k%2==0:add(B,pluck(c[(k//2)%3]+12,.9),t,.16)
            if k%8==0:
                for n in c:add(B,pad(n,b*4.2),t,.07)
        else:
            if k%8==0:
                for n in c:add(B,pad(n-12,b*4.2),t,.13)
            if k%4==0:add(B,K,t,.6);add(B,bass(c[0]-24,.5),t,.2)
            if k%2==1:add(B,pluck(c[(k//2)%3]+24,.2),t,.045)
        t+=b/2;k+=1
    e=np.zeros(N);a0,a1=int(t0*sr),int(t1*sr);e[a0:a1]=1;f=int(.06*sr);e=np.convolve(e,np.ones(f)/f,'same');M+=B*e
# --- efectos ---
def whoosh(d=.45,hi=3000):t=tt(d);x=rng.standard_normal(len(t));return filt(x,[300,hi],'band')*np.sin(np.pi*t/d)**2
def pop():t=tt(.12);return np.sin(2*np.pi*(420*t+2600*t*t))*np.exp(-t*26)
def ding():t=tt(.9);return sum(np.sin(2*np.pi*hz(n)*np.maximum(0,t-i*.07))*np.exp(-np.maximum(0,t-i*.07)*6)*(t>=i*.07) for i,n in enumerate((79,84,88,91)))*.3
def zap(d=.55):t=tt(d);x=np.sign(np.sin(2*np.pi*(900*np.exp(-t*4)+90)*t))*.3+rng.standard_normal(len(t))*.7;return filt(x*(rng.random(len(t)//400+1).repeat(400)[:len(t)]>.35),[500,7000],'band')*np.exp(-t*5)
def fire(d=.9):t=tt(d);return filt(rng.standard_normal(len(t)),900)*np.sin(np.pi*np.minimum(1,t/d))**.5*(1+.6*np.sin(2*np.pi*13*t))*1.2
def boom(d=1.3):t=tt(d);return np.tanh((np.sin(2*np.pi*(38*t+8*(1-np.exp(-t*12))))*1.6+filt(rng.standard_normal(len(t)),400)*3*np.exp(-t*4)))*np.exp(-t*3)
def rumble(d):t=tt(d);return filt(rng.standard_normal(len(t)),110)*4*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3)
def sad():
    o=np.zeros(int(1.1*sr))
    for i,n in enumerate((62,61,60)):
        t=tt(.3 if i<2 else .5);f=hz(n)*(1+.012*np.sin(2*np.pi*6*t));x=filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr)),1200)*np.minimum(1,(t[-1]-t)*12);a=int(i*.28*sr);o[a:a+len(x)]+=x[:len(o)-a]
    return o*.5
def prrt():t=tt(.5);f=95-45*t/.5+12*np.sin(2*np.pi*9*t);return filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr)),700)*np.minimum(1,(t[-1]-t)*9)
def cluck():
    o=np.zeros(int(.55*sr))
    for a,f0 in((0,520),(.13,560),(.27,880)):
        t=tt(.1 if a<.2 else .24);x=sum(np.sin(2*np.pi*k*(f0*t+f0*.9*np.sin(np.pi*t/t[-1])*.03))/k for k in(1,2,3,4))*np.sin(np.pi*t/t[-1]);i=int(a*sr);o[i:i+len(x)]+=x[:len(o)-i]
    return o*.45
def laugh():
    o=np.zeros(int(1.5*sr))
    for v in range(7):
        p=150+45*v+rng.random()*30;s=rng.random()*.15;r=.17+rng.random()*.03
        for k in range(7):
            t=tt(.11);f=p*(1.25-.04*k)*(1-.9*t);src=filt(np.sign(np.sin(2*np.pi*f*t))+rng.standard_normal(len(t))*.25,[650,1500],'band')*np.sin(np.pi*t/.11);i=int((s+k*r)*sr);
            if i+len(src)<len(o):o[i:i+len(src)]+=src*.35
    return o
def rise(d=.8):t=tt(d);return np.sin(2*np.pi*(300*t+500*t*t/d))*np.sin(np.pi*t/d)*.5
def roar(d=1.1):t=tt(d);f=70+25*np.sin(np.pi*t/d)+6*rng.standard_normal(len(t)).cumsum()/200;return np.tanh(filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))+rng.standard_normal(len(t))*.8,800)*2)*np.sin(np.pi*t/d)**.6
def steps(d):
    o=np.zeros(int(d*sr)+5000)
    for k in range(int(d/.11)):add_=filt(rng.standard_normal(1800),900)*np.exp(-np.arange(1800)/350);a=int((k*.11+rng.random()*.03)*sr);o[a:a+1800]+=add_
    return o*1.5
def chatter():
    o=np.zeros(int(.9*sr))
    for k in range(13):t=tt(.02);a=int(k*.065*sr);o[a:a+len(t)]+=np.sin(2*np.pi*1900*t)*np.exp(-t*250)
    return o*.5
def ice():t=tt(1);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(5+i*2)) for i,f in enumerate((2093,2637,3136,4186,5274)))*.22+filt(rng.standard_normal(len(t)),5000,'high')*np.exp(-t*14)*.5
Nz=lambda s:''.join(c for c in s if c not in'*.,:;!?¡¿').lower()
O={o['id']:o for o in TL}
def at(id,w=None,d=0):
    o=O[id]
    if w is None:return o['t']+d
    return next(k[1] for k in o['w'] if Nz(k[0])==Nz(w))+d
E=[(whoosh(.9),at('gancho'),.5),(fire(),at('gancho',None,.3),.25),(sad(),at('gancho','menos',.25),.22),
(pop(),at('nivel'),.5),(pop(),at('nivel',None,.17),.5),(pop(),at('nivel',None,.32),.5),
(whoosh(1),at('diez',None,.2),.5),(ding(),at('diez',None,.25),.3),(whoosh(1.6,5000),at('cien'),.7),(ding(),at('cien',None,.2),.3),
(boom(.6),at('fuerte','Bruno'),.45),(whoosh(.7),at('casa','Levanta'),.6),(boom(),at('casa','casa',.05),.6),(ding(),at('casa',None,.15),.25),
(rise(.9),at('piedra','tocás'),.35),(ding(),at('piedra','poder'),.45),(boom(),at('luna','rayo'),.6),(zap(.9),at('luna','rayo'),.6),
(prrt(),at('ami','ruidito',-.05),.5),(rise(.5)[::-1],at('ami','apagó'),.4),(sad(),at('cero','poder',-.3),.3),(laugh(),at('risas',None,.05),.5),(laugh(),at('risas',None,.9),.25),
(cluck(),at('gallina','gallinas',-.1),.55),(cluck(),at('gallina',None,1.9),.5),
(ding(),at('mano','mano'),.3),(pop(),at('mano','apareció'),.6),(ding(),at('copiado'),.45),(zap(.5),at('rayito','salió',.15),.6),
(ding(),at('secreto','copiar'),.5),(pop(),at('varios','más'),.6)]
E+=[(pop(),at('semanas',None,.2+.62*k),.6) for k in range(5) if .62*k<O['semanas']['dur']-.3]
E+=[(fire(1.2),at('fuego','fuego',-.1),.55),(ding(),at('fuego','fuego'),.3),(whoosh(1.4),at('volar'),.5),(ding(),at('volar','volar'),.3),(cluck(),at('huevo','huevos',-.25),.6),(pop(),at('huevo','huevos',.05),.8),(pop(),at('huevo','huevos',.45),.35),
(ding(),at('sube','cincuenta'),.4),(ding(),at('sube','cien'),.45),(boom(.8),at('sube','trescientos'),.45),(ding(),at('sube','trescientos'),.5),(sad(),at('lejos','lejísimos'),.2),
(whoosh(1.2),at('torneo'),.5),(laugh(),at('torneo',None,.3),.25),(boom(.5),at('aprieta',None,.5),.3),(boom(),at('error','error'),.6),(boom(),at('super'),.6),(ding(),at('super'),.4),(whoosh(.6),at('super','superfuerza'),.6),(whoosh(.4),at('boca'),.4),
(rumble(O['tiembla']['dur']),at('tiembla'),.5),(boom(1.6),at('negra','partió'),.9),(zap(.5),at('negra','partió'),.4),(boom(.8),at('vio','abrieron'),.55),(rumble(2),at('guardian'),.7),(boom(1.5),at('guardian',None,1),.8),(roar(),at('guardian',None,1.1),.35),
(steps(O['corren']['dur']-.1),at('corren'),.5),(roar(.9),at('corren',None,.1),.35),(rumble(2),at('mira'),.5),(chatter(),at('gelatina'),.35),(chatter(),at('gelatina',None,1),.35),(ice(),at('helado','congelado'),.6),(rumble(O['devolve']['dur']),at('devolve'),.45),(roar(),at('devolve','devolver',.45),.4),(boom(2),at('parte2'),.8),(fire(1.5),at('parte2',None,.7),.35),(zap(.8),at('parte2',None,.9),.25)]
for x,t,g in E:add(F,x,t,g)
w=wave.open('a/voz.wav');v=np.frombuffer(w.readframes(10**9),np.int16)/32768;V=np.zeros(N);V[:min(N,len(v))]=v[:N]
env=filt(np.abs(V),6);duck=1-.5*np.clip(env/.08,0,1)
M/=np.sqrt((M[M!=0]**2).mean())
X=V*1.0+M*.045*duck*1.25+F*.33*(1-.3*np.clip(env/.08,0,1));X=np.tanh(X*1.1);X=X[:int(DUR*sr)]
with wave.open('a/mix.wav','wb') as o:o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((X/abs(X).max()*30000).astype(np.int16).tobytes())
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('voz',rms(V[V!=0]),'musica',rms(M*.045*duck*1.25),'fx pico',abs(F*.33).max())
