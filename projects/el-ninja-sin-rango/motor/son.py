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
def gongazo(D=4):t=tt(D);return np.tanh(sum(np.sin(2*np.pi*q*t*(1+.004*np.exp(-t*3)))*np.exp(-t*k)*g for q,k,g in((62,.7,1),(93,.9,.8),(147,1.1,.7),(208,1.5,.5),(311,2,.4),(467,2.8,.3),(733,4,.2)))*.8+filt(rng.standard_normal(len(t)),[1500,6000],'band')*np.exp(-t*3)*.25)
def golpe():t=tt(.22);return np.sin(2*np.pi*(170*t-260*t*t))*np.exp(-t*22)+filt(rng.standard_normal(len(t)),[700,3000],'band')*np.exp(-t*60)*.8
def fantasma(D=1.2):t=tt(D);f=180+90*np.sin(2*np.pi*.8*t)+12*np.sin(2*np.pi*5*t);return (np.sin(2*np.pi*np.cumsum(f)/sr)*.4+filt(rng.standard_normal(len(t)),[250,900],'band')*.9)*np.sin(np.pi*t/D)**1.5
def grillos(D):t=tt(D);return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*22*t)>0)*(np.sin(2*np.pi*1.7*t)>.2)*np.minimum(1,t*3)*np.minimum(1,(D-t)*3)*.12
def pajaros(D):
    o=np.zeros(int(D*sr)+sr//2)
    for k in range(int(D*1.6)):x=chirp()*(.2+.25*rng.random());a=int(rng.random()*D*sr);o[a:a+len(x)]+=x[:len(o)-a]
    return o*.5
w=whoosh
E=[(boom(1.2),at('gancho',None,.3),.7),(w(.6),at('gancho',None,.02),.5),(metal(),at('gancho','ninjas'),.3),(sad(),at('gancho','menos',.35),.22),
(w(1.6),at('farol',None,.1),.4),(ding(),at('farol','Villa'),.35),(prende(1),at('farol','noche',-.3),.35),(ding(),at('farol','bueno'),.25),
(pop(),at('rango','rango'),.45),(metal(),at('rango','arma',-.05),.55),(ding(),at('panadero','F'),.3),
(ding(),at('peluquera','D'),.3),(w(.3),at('peluquera','segundo',-.35),.7),(metal(),at('peluquera','segundo',-.25),.55),(crack(),at('peluquera','remera',-.15),.5),
(ding(),at('cartero','C'),.3),(w(.3),at('cartero','ventana',-.3),.5),(w(.3),at('cartero','ventana',-.02),.5),(crack(),at('cartero','cerrada',-.12),.9),(boom(.7),at('cartero','cerrada',-.12),.35),
(boom(.9),at('raras','tres',-.05),.4),(gongazo(2.5),at('gong','gong',-.1),.25),(pop(),at('gong','tocarlo'),.3),(apagon(.8),at('apaga','farol',-.05),.5),(puff(),at('apaga','farol',-.02),.35),(boom(.9),at('nunca','nunca',-.1),.4),
(campana(),at('diez','campana',-.1),.9),(rise(1),at('diez','desbloquea',-.2),.35),(pop(),at('diez','rango'),.45),(metal(),at('diez','arma'),.5),(ding(),at('diez','traje'),.45),
(ding(),at('sofi','B'),.35),(metal(),at('sofi','dos',-.1),.3),(w(1.1,1800),at('sofi','viento',-.5),.9),(ding(),at('ramiroa','A'),.3),(fire(1.4),at('ramiroa','Con',-.1),.9),(boom(1.2),at('ramiroa','Con',-.1),.5),
(rise(.9),at('palo',None,.05),.3),(w(.3),at('palo','palo',-.45),.4),(golpe(),at('palo','palo',-.1),.9),(sad(),at('palo','palo',.3),.25),(ding()[::-1],at('pregunta','pregunta',-.5),.2),
(laugh(),at('barrer','barrer',.1),.4),(laugh(),at('rieron',None,.05),.55),(laugh(),at('rieron',None,.7),.25),
(grillos(d('selva')),at('selva'),.5),(pajaros(d('arbol')+d('noqui')+d('troncos')),at('arbol'),.35),(pajaros(d('pan')+d('caia')),at('pan'),.35),
(golpe(),at('arbol','pegué',.15),1.1),(w(.3),at('arbol','pegué',-.05),.4),(golpe(),at('arbol','pegó',.37),1.2),(bip((88,84,88,84,88)),at('arbol','pegó',.5),.3),
(pop(),at('noqui','Ñoqui'),.45),(boom(.8),at('noqui','nada',-.25),.6),(cluck(),at('noqui','nada',.3),.2),
(agua(d('cascada')),at('cascada'),.55),(pop(),at('cascada','gota',-.5),.35),(pop(),at('cascada','gota',-.2),.3),(ding(),at('pan','pan',-.3),.35),(chirp(),at('caia','caía'),.3),
(boom(1.4),at('cien',None,.1),.6),(latido(),at('mira','Queda'),.7),(latido(),at('mira','prendido',-.3),.7),(boom(1),at('escobita',None,.33),.8),(fire(d('escobita')),at('escobita',None,.2),.5),
(fire(1.5),at('ultimo'),.5),(chatter(),at('ultimo','justo'),.2),(apagon(1.5),at('ultimo','último',-.05),1),(boom(1.6),at('ultimo','último',.05),.6),
(fantasma(1.8),at('sombras',None,.2),.8),(rugido(1.6,44),at('sombras','sombras',-.3),.4),(w(.35),at('largo','pegó',-.05),.6),(fire(.6),at('largo','pegó'),.5),(w(.4),at('largo','pasó',-.15),.7),(fantasma(.9),at('largo','pasó'),.6),
(fantasma(1.1),at('cerrados',None,.1),.4),(bip((96,),.2),at('cerrados','cerrados',-.2),.3),
(w(.9),at('freno','todas',-.5),.6),(boom(1.2),at('freno','todas',-.05),.8),(golpe(),at('salve',None,.5),1),(puff(),at('salve',None,.52),.6),(golpe(),at('salve','también',.15),1),(puff(),at('salve','también',.17),.6),
(fantasma(1.8),at('muchas',None,.05),.7),(rumble(d('muchas')),at('muchas'),.7),(rise(.5),at('mango','sacó',-.3),.3),(pop(),at('mango','sacó',.1),.8),(golpe(),at('mango','sacó',.12),.6),
(ding(),at('cuarenta','palo',-.2),.3),(rise(.8),at('justo','justo',-.95),.4),(golpe(),at('justo','justo',-.2),1.1),(ding(),at('justo','justo',-.15),.5),(coro([62,69,74,77],1.8),at('justo','justo',-.15),.45),(boom(1.5),at('justo','justo',-.2),.6),
(boom(1.2),at('fundador','Fundador',-.35),.6),(coro([62,65,69,74],2),at('fundador','Fundador',-.3),.4),
(steps(.7),at('corri',None,.02),.5),(w(.7),at('corri','Salté',-.1),.7),(rise(1.1),at('corri','todo',-1.2),.35),(gongazo(4.5),at('corri','todo',-.12),1.9),(boom(2),at('corri','todo',-.12),1),
(fantasma(1.2)[::-1],at('luces',None,.1),.6),(prende(1),at('luces','prendieron',-.3),.5),(ding(),at('luces','prendieron'),.45),(coro([65,69,72,77],2),at('luces','prendieron'),.4),
(rise(.8),at('traje',None,.1),.3),(boom(1.2),at('traje','cambió',-.15),.7),(ding(),at('traje','cambió',-.1),.5),(ding(),at('traje','F',-.1),.4),
(boom(1.2),at('alguien','alguien',-.1),.6),(w(1.4),at('alguien','ninja',-.3),.5),(boom(2),at('rangos','S',-.1),.9),(metal(),at('rangos','S'),.3),(w(.5),at('cara','máscara',-.3),.5),(latido(),at('cara','tenía'),.9),(latido(),at('cara','tenía',.6),.9),(boom(2.2),at('cara','misma',-.2),1),(coro([50,56,62],2),at('cara','misma'),.35),
(boom(1.6),at('parte2',None,.02),.7),(campana(),at('parte2','próximamente',.3),.5)]
q=at('panadero','mazo',-.3);E+=[(x,q+(k+.72)/1.55,g) for k in range(int((at('panadero')+d('panadero')-q)*1.55-.72)+1) for x,g in((golpe(),.9),(puff(),.45))]
E+=[(x,at('freno',k,o),g) for k,o in(('una',.05),('dos',.05),('todas',-.05)) for x,g in((golpe(),1),(puff(),.7),(w(.25),.5))]
E+=[(golpe(),at('troncos','caí',-.2+.42*k+.26),.9) for k in range(3)]+[(w(.3),at('troncos',None,.05+(at('troncos','caí',-.2)-at('troncos'))/3*k),.35) for k in range(3)]
E+=[(pop(),at('largo',None,.02),.0)]
for x,t,g in E:add(F,x,t,g)
w=wave.open('a/voz.wav');v=np.frombuffer(w.readframes(10**9),np.int16)/32768;V=np.zeros(N);V[:min(N,len(v))]=v[:N]
env=filt(np.abs(V),6);duck=1-.5*np.clip(env/.08,0,1)
M/=np.sqrt((M[M!=0]**2).mean())
X=V*1.0+M*.045*duck*1.25+F*.33*(1-.3*np.clip(env/.08,0,1));X=np.tanh(X*1.1);X=X[:int(DUR*sr)]
with wave.open('a/mix.wav','wb') as o:o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((X/abs(X).max()*30000).astype(np.int16).tobytes())
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('voz',rms(V[V!=0]),'musica',rms(M*.045*duck*1.25),'fx pico',abs(F*.33).max())
