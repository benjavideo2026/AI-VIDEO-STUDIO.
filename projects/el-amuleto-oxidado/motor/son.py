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
E=[(rugido(1.9),at('gancho',None,.02),.55),(aletazo(),at('gancho',None,.35),.6),(aletazo(),at('gancho',None,.85),.5),(aletazo(),at('gancho',None,1.35),.4),(sad(),at('gancho','menos',.3),.2),
(ding(),at('diez','diez'),.35),(metal(),at('diez','amuleto',-.1),.45),(rise(1),at('sale',None,.2),.3),(boom(1),at('sale','dragón',-.45),.6),(rugido(1.2,90),at('sale','dragón',-.25),.35),
(pop(),at('nivel',None,.1),.6),(pop(),at('nivel','más'),.6),(boom(.9),at('nivel','fuerza',-.25),.5),(rugido(1.1,58),at('nivel','fuerza',-.2),.35),
(puff(),at('vela','velita',-.35),.5),(ding(),at('vela','velita',-.1),.35),(fire(1.3),at('auto','derrite',-.25),.8),(rugido(.9,80),at('auto','derrite',-.35),.3),(boom(1),at('auto','auto'),.4),
(whoosh(1.2),at('sol','tapa',-.6),.6),(boom(1.5),at('sol','tapa',.1),.6),(rugido(1.6,52),at('sol','tapa',.1),.5),(sad(),at('plata','plata'),.25),(cajon(),at('cajon',None,.4),.5),(metal(),at('cajon','suyo'),.45),
(metal(),at('oxido','viejo'),.35),(pop(),at('oxido','rayado'),.4),(pop(),at('oxido','oxidado'),.45),(ding(),at('cuidalo','elige'),.45),(metal(),at('cuidalo','elige'),.3),
(aletazo(),at('escuela',None,.3),.3),(aletazo(),at('escuela',None,.8),.3),(frotar(1.4),at('humo',None,.1),.3),(rise(1),at('humo','y',-.1),.4),(puff(),at('humo','nubecita',-.1),.8),(prrt(),at('humo','nubecita',-.05),.35),(sad(),at('cero','cero',.2),.4),
(boom(.6),at('basura','basura'),.35),(laugh(),at('risas',None,.05),.5),(laugh(),at('risas',None,.9),.25),(metal(),at('escrito','hay',-.1),.35),(rise(.6),at('escrito','dibujado',-.1),.2),
(frotar(d('limpie')),at('limpie'),.45),(crack(),at('corona','apareció',-.1),.5),(ding(),at('corona','apareció'),.5),(coro([69,72,76],1.8),at('corona','apareció'),.3)]
E+=[(latido(),at('late')+k/1.55,.95) for k in range(int(d('late')*1.55))]
E+=[(rise(1),at('gato'),.35),(boom(1.2),at('gato','dragón',-.5),.7),(puff(),at('gato','dragón',-.4),.6),(chirp(),at('gato','tamaño',.25),.55),(chirp(),at('gato','gato',.2),.5),(pop(),at('chispa','uno'),.5),(chirp(),at('chispa','Chispa',-.1),.55),(ding(),at('chispa','Chispa',.1),.3),
(chirp(),at('raro',None,.5),.3),(boom(.5),at('raro','bajaba'),.35),(boom(.5),at('raro','bajaba',.35),.3),(chirp(),at('sueno','sueño',.4),.4),
(rugido(1.6,56),at('desafio',None,.1),.45),(boom(1),at('desafio','desafió'),.5),(rugido(1.5,58),at('lagartija','lagartija',-.1),.45),
(rise(1.1),at('fuego',None,.3),.4),(fire(2.2),at('fuego','bola',-.3),1),(whoosh(1.2),at('fuego','bola',-.2),.7),(rugido(1.5,55),at('fuego','bola',-.4),.5),
(whoosh(.5),at('adelante',None,.1),.5),(chirp(),at('adelante',None,.55),.4),(fire(d('adelante')),at('adelante'),.6),(rumble(d('adelante')),at('adelante'),.5),
(fire(.9),at('apago'),.7),(puff(),at('apago','tocarlo',.1),1),(whoosh(.6)[::-1],at('apago','tocarlo',-.1),.5),(chirp(),at('apago','apagó',.35),.4),
(crack(),at('oro',None,.2),.5),(crack(),at('oro','pedazos',-.5),.9),(boom(1.4),at('oro','pedazos',-.4),.7),(coro([62,69,74,77],2.6),at('oro','pedazos',-.3),.45),(ding(),at('oro','oro'),.55),
(rise(1),at('crece','crecer',-.4),.45),(boom(1.5),at('crece','escuela',-.3),.7),(boom(2),at('crece','nubes',-.4),.9),(rumble(d('crece')),at('crece'),.5),(rugido(2,46),at('crece','nubes',-.3),.45),
(ding(),at('infinito'),.5),(ding(),at('infinito','mil'),.55),(boom(2),at('infinito','infinito',-.3),.9),(rugido(2.4,48),at('infinito','infinito',-.3),.6),(coro([62,65,69,74],2),at('infinito','infinito',-.3),.35)]
E+=[(boom(.9),at('arrodillan','arrodillaron',-.35+i*.12),.4) for i in range(5)]
E+=[(boom(2),at('rey','era',-.1),.8),(rugido(2.6,50),at('rey','era'),.5),(coro([62,69,74,78],3),at('rey','era'),.5),(ding(),at('rey','Rey'),.5),(chatter(),at('mudo','mudo',.3),.25),
(steps(1.6),at('casa',None,.1),.35),(rumble(2),at('casa','nadie',-.3),.5),(frotar(.4),at('carta',None,.3),.3),(latido(),at('otro',None,.5),.6),(latido(),at('otro',None,1.7),.7),(boom(1.8),at('otro','él'),.7),
(rumble(d('ojos')),at('ojos'),.7),(boom(2),at('ojos','abrieron'),1),(rugido(1.6,38),at('ojos','abrieron',.2),.45),(rugido(3,40),at('parte2',None,.35),.75),(boom(2),at('parte2'),.8),(fire(2),at('parte2',None,.7),.4)]
for x,t,g in E:add(F,x,t,g)
w=wave.open('a/voz.wav');v=np.frombuffer(w.readframes(10**9),np.int16)/32768;V=np.zeros(N);V[:min(N,len(v))]=v[:N]
env=filt(np.abs(V),6);duck=1-.5*np.clip(env/.08,0,1)
M/=np.sqrt((M[M!=0]**2).mean())
X=V*1.0+M*.045*duck*1.25+F*.33*(1-.3*np.clip(env/.08,0,1));X=np.tanh(X*1.1);X=X[:int(DUR*sr)]
with wave.open('a/mix.wav','wb') as o:o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((X/abs(X).max()*30000).astype(np.int16).tobytes())
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('voz',rms(V[V!=0]),'musica',rms(M*.045*duck*1.25),'fx pico',abs(F*.33).max())
