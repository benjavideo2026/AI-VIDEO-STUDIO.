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
'epico':(112,[[57,60,64],[53,57,60],[60,64,67],[55,59,62]],'epico'),
'rey':(124,[[62,65,69],[58,62,65],[65,69,72],[60,64,67]],'epico'),
'miedo':(92,[[50,53,57],[50,53,56],[46,50,53],[49,52,56]],'terror')}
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
        elif st=='epico':
            if k%8==0:
                for n in c+[c[0]+12]:add(B,pad(n,b*4.1),t,.1)
                add(B,bass(c[0]-24,b*3),t,.26)
            if k%2==0:add(B,bass(c[0]-12,.2),t,.1)
            add(B,pluck(c[[0,2,1,2,0,2,1,2][k%8]]+(12 if k%16<8 else 24),.3),t,.1)
            if k%8 in(0,3,4):add(B,K,t,.75)
            if k%8==4:add(B,SN,t,.35)
            if k%8 in(6,7):add(B,K,t,.3)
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

def fl(x):return x/np.abs(x).max()
def puff():t=tt(.5);return filt(rng.standard_normal(len(t)),1400)*np.exp(-t*8)*1.6
def latido():
    o=np.zeros(int(.5*sr));
    for a,g in((0,1),(.24,.75)):t=tt(.22);x=np.sin(2*np.pi*(48*t+6*(1-np.exp(-t*40))))*np.exp(-t*16)*g;i=int(a*sr);o[i:i+len(x)]+=x
    return o*1.6
def rugido(d=1.8,f0=62):
    t=tt(d);e=np.minimum(1,t/.12)*np.exp(-np.maximum(0,t-d*.55)*3.2);f=f0*(1+.55*np.exp(-((t-d*.3)/.3)**2))*(1+.05*filt(rng.standard_normal(len(t)),30)*6);ph=2*np.pi*np.cumsum(f)/sr
    x=np.sign(np.sin(ph))*.6+np.sin(ph*.5)*.8+filt(rng.standard_normal(len(t)),[200,2400],'band')*1.4*(1+.7*np.sin(ph*.5));return fl(np.tanh(1.8*filt(x,1700)))*e
def chirp():t=tt(.32);f=900+700*np.sin(np.pi*t/.32)+60*np.sin(2*np.pi*34*t);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*t/.32)**1.2*.6
def aletazo():t=tt(.38);return filt(rng.standard_normal(len(t)),520)*np.sin(np.pi*t/.38)**3*2.4
def metal():t=tt(1.1);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((1210,5),(1873,7),(2744,9),(3391,12)))*.28
def crack():
    o=np.zeros(int(.7*sr))
    for k in range(9):t=tt(.05);i=int((k*.05+rng.random()*.03)*sr);o[i:i+len(t)]+=filt(rng.standard_normal(len(t)),[900,6000],'band')*np.exp(-t*90)*(.5+rng.random())
    return o
def coro(ns,d):t=tt(d);return sum(filt(np.sign(np.sin(2*np.pi*hz(n)*t*(1+e)+5*n)),1500)*.12 for n in ns for e in(-.004,.003,.0))*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.5)
def frotar(d):t=tt(d);return filt(rng.standard_normal(len(t)),[2200,6000],'band')*(np.sin(2*np.pi*2.6*t)**2)*.5
def cajon():t=tt(.55);return filt(rng.standard_normal(len(t)),700)*np.sin(np.pi*t/.55)*1.5
d=lambda i:O[i]['dur']
def servo(D=.45,a=180,b=420):
    t=tt(D);f=a+(b-a)*np.sin(np.pi*t/D*.5);ph=2*np.pi*np.cumsum(f)/sr;return filt(np.sign(np.sin(ph))*.5+np.sin(ph*2.01)*.3,[150,2600],'band')*np.sin(np.pi*t/D)**.5*.6
def pisada():
    t=tt(.9);return np.tanh(np.sin(2*np.pi*(44*t+5*(1-np.exp(-t*20))))*np.exp(-t*7)*2+sum(np.sin(2*np.pi*q*t)*np.exp(-t*k) for q,k in((312,16),(497,20),(823,26)))*.35+filt(rng.standard_normal(len(t)),1800)*np.exp(-t*30)*1.5)
def apagon(D=1.3):
    t=tt(D);f=520*np.exp(-t*2.6)+28;ph=2*np.pi*np.cumsum(f)/sr;return filt(np.sign(np.sin(ph))*.5+np.sin(ph*.5)*.7,1500)*np.minimum(1,(D-t)*3)*(1-.3*t/D)
def prende(D=.9):
    t=tt(D);f=60+560*(t/D)**2;ph=2*np.pi*np.cumsum(f)/sr;return filt(np.sign(np.sin(ph))*.4+np.sin(ph*1.5)*.4,2200)*np.minimum(1,t*8)*np.minimum(1,(D-t)*8)
def bip(ns=(84,88,91),L=.09):
    o=np.zeros(int((len(ns)*L+.1)*sr))
    for i,n in enumerate(ns):t=tt(L);x=(np.sin(2*np.pi*hz(n)*t)+.3*np.sign(np.sin(2*np.pi*hz(n)*t)))*np.sin(np.pi*t/L)**.5;k=int(i*L*sr);o[k:k+len(x)]+=x
    return o*.4
def campana():t=tt(2.6);return sum(np.sin(2*np.pi*q*t)*np.exp(-t*k)*g for q,k,g in((220,1.2,1),(262,1.6,.5),(440,2,.6),(554,2.6,.4),(880,4,.25)))*.5
def agua(D):t=tt(D);return filt(rng.standard_normal(len(t)),[900,5000],'band')*(1+.3*np.sin(2*np.pi*7*t))*np.minimum(1,t*6)*np.minimum(1,(D-t)*6)*.7
def paf():t=tt(.16);return np.sin(2*np.pi*(220*t+900*t*t))*np.exp(-t*20)
E=[(pisada(),at('gancho',None,.02),.9),(rugido(1.5,58),at('gancho',None,.05),.35),(servo(.6),at('gancho',None,.3),.3),(sad(),at('gancho','menos',.3),.22),
(coro([60,64,67,72],2),at('tuerca',None,.1),.2),(ding(),at('tuerca','Villa'),.35),(whoosh(1.3),at('tuerca',None,.6),.4),
(ding(),at('panadero','pan',-.35),.35),(servo(),at('panadero',None,.1),.25),(prende(.7),at('farolero',None,.3),.2),
(agua(d('jardinero')-.3),at('jardinero',None,.1),.4),(servo(.4),at('jardinero','también',-.1),.35),(boom(.9),at('raras','tres',-.05),.4),
(campana(),at('nueve','nueve',-.1),.5),(rumble(d('nueve')-(at('nueve','tiembla')-at('nueve'))),at('nueve','tiembla'),.8),(steps(1.1),at('puerta',None,.2),.25),(boom(.9),at('puerta','puerta'),.4),(servo(.8,70,110),at('quien',None,.2),.3),(boom(1.4),at('quien','construyó',-.1),.5),
(ding(),at('mascara','diez'),.35),(rise(1),at('mascara','te',-.2),.3),(ding(),at('mascara','máscara'),.35),(whoosh(.35),at('despierta',None,.3),.4),(prende(1),at('despierta','se',-.5),.4),(boom(1.3),at('despierta','despierta',-.2),.7),(crack(),at('despierta','despierta',-.2),.5),(servo(.7),at('despierta','despierta',.2),.35),
(whoosh(.8),at('sofi','despertó',-.3),.6),(pisada(),at('sofi','despertó',.4),.8),(pop(),at('sofi','veinte'),.5),
(whoosh(.6),at('titan','Titán',-.5),.6),(pisada(),at('titan','Titán',-.05),1.1),(boom(1.8),at('titan','Titán',-.05),.9),(rugido(1.7,50),at('titan','Titán',.25),.45),(boom(1),at('titan','noventa'),.5),
(ding()[::-1],at('blanco',None,.2),.15),(sad(),at('blanco','blanco',.1),.25),(pop(),at('abuela','Vieja'),.4),(crack(),at('abuela','rajada'),.35),(pop(),at('abuela','dibujo'),.4),(ding(),at('esperando','esperando'),.4),(latido(),at('esperando','esperando',.3),.5),
(servo(.5),at('pongo',None,.2),.25),(whoosh(.5),at('pongo',None,.5),.35),(rise(1.2),at('pongo','todo',-.5),.3),(cluck(),at('nada','nada',.35),.22),
(metal(),at('plato','plato',-.1),.5),(ding(),at('plato','plato'),.3),(laugh(),at('rieron',None,.05),.5),(laugh(),at('rieron',None,.8),.3),(servo(.3,200,500),at('rieron','panadero'),.3),(servo(.3,200,500),at('rieron','panadero',.3),.3),
(steps(.5),at('basural',None,.2),.25),(metal(),at('basural','basural'),.25),(metal(),at('ojos',None,.5),.3),(crack(),at('ojos','algo'),.25),(bip((72,79,84,91)),at('ojos','ojos',-.1),.55),
(servo(.3,250,500),at('tornillo',None,.3),.25),(metal(),at('tornillo','tornillo',.2),.45),(pop(),at('tornillo','tornillo',-.1),.4),(pop(),at('pulga','uno'),.45),(bip((84,88,91,96)),at('pulga','Pulga',.15),.6),(ding(),at('pulga','Pulga',.1),.3),
(apagon(.7),at('miran','frenaban',-.15),.4),(servo(.8,90,160),at('miran','miraban',-.35),.45),(boom(.8),at('miran','miraban'),.35),(apagon(.8),at('pilas','pilas',-.1),.3),(sad(),at('pilas','pilas',.15),.15),
(campana(),at('tiembla','nueve'),.4),(rumble(2),at('tiembla','tiembla'),.7),(bip((60,61,60,61,60,61)),at('tiembla','Pulga'),.4),
(rugido(1.6,46),at('ramiro','Ramiro'),.45),(servo(1.1,70,260),at('aplasta',None,.1),.5),(rugido(1.2,55),at('aplasta','aplastá'),.3),(servo(d('puno'),60,200),at('puno'),.45),(rise(1.5),at('puno','grande',-.3),.35),
(rise(1.2),at('basta','grité',-.6),.35),(boom(2),at('basta','basta',-.1),1),(whoosh(1.2),at('basta','basta',-.1),.8),(coro([62,69,74,77],1.6),at('basta','basta'),.35),(apagon(1.5),at('apago','apagó',-.35),.9),(pisada(),at('apago','apagó',.35),.6),
(apagon(.8),at('todos','panadero'),.6),(apagon(.8),at('todos','farolero'),.6),(apagon(1.6),at('todos','Todos'),.8),(boom(1.5),at('todos','pueblo'),.5),
(rise(1),at('poder','Era',-.9),.35),(boom(1.8),at('poder','Era',-.2),.8),(coro([62,65,69,74],3),at('poder','Era',-.1),.5),(prende(1),at('poder','poder',-.5),.45),(prende(1),at('poder','todas'),.45),(ding(),at('poder','demás'),.5),
(chatter(),at('reloj',None,.3),.35),(campana(),at('reloj','nueve',-.05),.9),(campana(),at('corre',None,.6),.5),(steps(1.5),at('corre',None,.1),.4),(bip((84,91)),at('corre',None,.5),.4),(metal(),at('corre','tamaño',-.1),.6),(prende(1.1),at('corre','tamaño',-.1),.6),(boom(1.6),at('corre','tamaño'),.7),
(rumble(d('temblo')),at('temblo'),1),(crack(),at('temblo','tembló'),.6),(boom(1.6),at('temblo','paró'),.8),(rumble(d('sube')),at('sube'),1),(boom(1.2),at('sube','subieron'),.6),(boom(1.2),at('sube','subió'),.6),(boom(2.4),at('sube','Todo',-.1),1),(servo(1.9,45,120),at('sube','Todo'),.6),(rugido(2.2,40),at('sube','Todo',.1),.4),
(bip((91,91,91),.16),at('antena','antena'),.45),(bip((91,91,91),.16),at('antena','antena',.5),.3),(boom(1),at('antena','antena',-.2),.6),(boom(2),at('gigante','gigante',-.2),.9),(rugido(2.4,38),at('gigante','gigante',-.1),.5),(coro([62,69,74,78],3),at('gigante','gigante'),.5),(bip((84,88,91,96)),at('gigante','corazón',.3),.5),
(servo(1.8,40,90),at('mano',None,.1),.6),(whoosh(1.5),at('mano','nubes',-.6),.5),(boom(1.6),at('otro','otro',-.1),.7),(rumble(d('montana')),at('montana'),.7),(boom(2.4),at('montana','ojos',-.45),1),(rugido(2,36),at('montana','ojos',-.2),.55),(pisada(),at('parte2',None,.02),1),(boom(2),at('parte2'),.8),(rugido(3,40),at('parte2',None,.4),.75),(servo(1.5,50,120),at('parte2',None,1.4),.4)]
E+=[(paf(),at('panadero','pan',-.3+i*.42),.55) for i in range(4)]+[(bip((76+i*2,)),at('farolero','luces',-.4+i*.13),.45) for i in range(8)]
E+=[(pisada(),at('miran')+k,.45) for k in np.arange(.2,at('miran','frenaban')-at('miran')-.2,.75)]+[(pisada(),at('ramiro','apareció')+.45*k,.9) for k in range(4)]+[(latido(),at('gigante','Pulga')+.55*k,.9) for k in range(5)]
for x,t,g in E:add(F,x,t,g)
w=wave.open('a/voz.wav');v=np.frombuffer(w.readframes(10**9),np.int16)/32768;V=np.zeros(N);V[:min(N,len(v))]=v[:N]
env=filt(np.abs(V),6);duck=1-.5*np.clip(env/.08,0,1)
M/=np.sqrt((M[M!=0]**2).mean())
X=V*1.0+M*.045*duck*1.25+F*.33*(1-.3*np.clip(env/.08,0,1));X=np.tanh(X*1.1);X=X[:int(DUR*sr)]
with wave.open('a/mix.wav','wb') as o:o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((X/abs(X).max()*30000).astype(np.int16).tobytes())
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('voz',rms(V[V!=0]),'musica',rms(M*.045*duck*1.25),'fx pico',abs(F*.33).max())
