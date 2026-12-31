"""Mezcla del capitulo 1: voces + musica y efectos sintetizados (originales). Uso: python audio.py <carpeta voces> <salida.wav>"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
FS=44100;rng=np.random.default_rng(27);D,OUT=sys.argv[1:3]
C=json.load(open("capitulo1.json"));A={};t=0;L=[]
for id,d,vo in C["planos"]:
    A[id]=t;L+=[(k,t+o) for k,o in vo];t+=d
DUR=t;N=int(DUR*FS)
bus={k:np.zeros((N+FS*4,2)) for k in("voz","mus","fx","amb")}
def pon(b,x,t,g=1,pan=0):
    i=int(t*FS);x=np.asarray(x)
    if i<0:x=x[-i:];i=0
    e=min(len(x),len(bus[b])-i)
    if e>0:bus[b][i:i+e]+=x[:e,None]*g*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.414
T=lambda d:np.arange(int(d*FS))/FS
filt=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=FS,output="sos"),x)
ru=lambda d:rng.standard_normal(int(d*FS))
env=lambda d,a,c:np.minimum(1,T(d)/a)*np.exp(-T(d)/c)
# ---- efectos ----
def metal(f=310,d=1.4,b=1):
    x=sum(np.sin(2*np.pi*f*r*T(d)+rng.random()*6)*np.exp(-T(d)*(3+2.2*i))/(1+.5*i) for i,r in enumerate([1,1.51,2.33,2.97,4.11,5.43]))
    return x*.35*b+filt(ru(d)*env(d,.001,.02),900,"high")*.5+np.sin(2*np.pi*70*T(d))*env(d,.002,.09)*.9
def golpe(f=62,d=.7):return np.sin(2*np.pi*(f*T(d)+22*(1-np.exp(-T(d)*22))/22))*env(d,.002,.16)+filt(ru(d)*env(d,.001,.012),2500,"low")*.4
def soplo(d,a,b,p=.5):
    n=ru(d);o=np.zeros_like(n);k=12;e=np.sin(np.pi*np.clip(T(d)/d,0,1)**p)**2
    for i in range(k):
        w=np.maximum(0,1-abs(T(d)/d*(k-1)-i));o+=filt(n,[a*(b/a)**(i/(k-1)),a*(b/a)**(i/(k-1))*2.2],"band")*w
    return o*e
def tela(d):return soplo(d,350,1100)*(.6+.4*np.abs(filt(ru(d),14,"low"))*25)
def llaves(d=.5,n=7):
    x=np.zeros(int(d*FS))
    for i in range(n):
        j=int(rng.random()*d*.5*FS);l=len(x)-j;f=rng.uniform(3800,7600);x[j:]+=np.sin(2*np.pi*f*np.arange(l)/FS)*np.exp(-np.arange(l)/FS*rng.uniform(22,45))*rng.uniform(.3,1)
    return x*.35
def crujido(d=1.0):
    f=np.cumsum(180+90*np.sin(T(d)*5)+40*filt(ru(d),6,"low")*30)/FS;x=np.sign(np.sin(2*np.pi*f))*(.5+.5*np.sin(2*np.pi*31*T(d)));return filt(x,[400,2200],"band")*np.sin(np.pi*T(d)/d)**2
def paso():return filt(ru(.16)*env(.16,.002,.03),[120,900],"band")*1.4+golpe(85,.16)*.35
# ---- ambiente ----
amb=filt(ru(DUR+1),220,"low")*.5;pon("amb",amb,0,.10)
dc=A["E03-P01"]-A["E02-P01"];calle=filt(ru(dc),[200,1400],"band")*np.clip(np.minimum(T(dc)*4,(dc-T(dc))*4),0,1);pon("amb",calle,A["E02-P01"],.16)
for tt in np.arange(A["E02-P01"]+.4,A["E03-P01"]-.4,.83):
    f0=rng.uniform(3000,4200);pi=np.sin(2*np.pi*np.cumsum(f0+700*np.sin(T(.12)*90))/FS)*np.sin(np.pi*T(.12)/.12);pon("amb",pi,tt+rng.random()*.3,.035,rng.uniform(-.8,.8))
nb=A["E12-P01"];gr=np.sin(2*np.pi*4350*T(4.4))*(np.sin(2*np.pi*31*T(4.4))>0)*(np.sin(2*np.pi*1.7*T(4.4))>-.1);pon("amb",gr,nb,.014,.5)
# ---- efectos en su lugar ----
P=lambda s,k,o,g=1,pan=0:pon("fx",k,A[s]+o,g,pan)
P("E01-P01",crujido(1.3),.1,.10,-.3);P("E01-P01",golpe(48,1.2),.0,.55);P("E01-P02",tela(1.8),.4,.22)
m=T(4.6);mt=sum(np.sin(2*np.pi*np.cumsum(38*h*(1+.7*np.minimum(1,m/3.2)))/FS+h)/h**.8 for h in range(1,9))*(1+.3*np.sin(2*np.pi*19*m));mt=(filt(mt,900,"low")*.30+filt(ru(4.6),[300,1500],"band")*.35)*np.exp(-((m-.5)/1.9)**2);P("E02-P01",mt,.8,.60,.35);P("E02-P01",soplo(.7,2500,6000),0,.25,-.3)
for i in range(24):
    if i*.273<6.4:P("E02-P01",paso(),.12+i*.273,.30,-.1)
for i in range(6):P("E02-P04",paso(),.15+i*.58,.34)
def ladrido(f=420):
    d=.17;x=np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.5*np.exp(-T(d)*30)-1.3*T(d)))/FS))*.6+ru(d)*.35;return filt(x,[350,2300],"band")*np.sin(np.pi*T(d)/d)**.7
def bocina(d=.28):return filt(sum(np.sign(np.sin(2*np.pi*f*T(d))) for f in(415,523)),[300,2500],"band")*env(d,.01,9)*np.minimum(1,(d-T(d))/.03)*.25
P("E02-P05",ladrido(),1.25,.8,.1);P("E02-P05",ladrido(395),1.55,.9,.1)
P("E02-P02",bocina(),1.7,.35,-.6);P("E02-P02",bocina(.16),2.1,.3,-.6);P("E02-P04",filt(ru(.9)*(.5+.5*np.sign(np.sin(2*np.pi*13*T(.9)))),[600,3000],"band")*env(.9,.05,.4),.5,.30,.3)
def v8(d,rpm=820,g=1.0):
    # cigueñal cruzado: golpes parejos en total, desparejos por banco
    rp=np.broadcast_to(np.asarray(rpm,float),(int(d*FS),));fase=np.cumsum(rp/60/FS*4);am=np.array([1,.55,.9,.35,.75,1,.45,.7]);k=np.floor(fase).astype(int);u=fase-k
    x=am[k%8]*np.exp(-u*5.5)*np.sin(2*np.pi*u*1.0)+.5*am[(k+3)%8]*np.exp(-u*9)*np.sin(2*np.pi*u*2.0)+ru(d)[:len(u)]*np.exp(-u*8)*.10*am[k%8]
    return np.tanh((filt(x,[38,900],"band")*1.6+filt(x,120,"low")*1.2)*1.5)*g
for i in range(6):P("E03-P01",filt(ru(.2)*env(.2,.003,.04),[250,2200],"band"),.25+i*.52+rng.random()*.15,.42,.3)
P("E03-P02",soplo(1.1,250,700),.25,.35);P("E03-P02",crujido(.5),1.0,.10);P("E03-P03",golpe(80,.4),.12,.5);P("E03-P03",tela(1.6),.1,1.0)
P("E04-P01",golpe(42,2.2),.05,1.0);P("E04-P01",metal(98,2.6,.5),.05,.28)
P("E05-P01",metal(330),0,.42,-.2);P("E05-P02",metal(262,.8),0,.26,.4);P("E05-P02",metal(392,.6),1.05,.12,.5);P("E05-P03",crujido(.7),.0,.10)
mi=np.sin(2*np.pi*np.cumsum(520+330*np.sin(np.pi*T(.55)/.55))/FS)+.5*np.sin(4*np.pi*np.cumsum(520+330*np.sin(np.pi*T(.55)/.55))/FS);P("E05-P03",filt(mi,[500,3500],"band")*np.sin(np.pi*T(.55)/.55)**.8,1.75,.30,-.4)
P("E06-P01",golpe(55,.8),.0,.55);P("E06-P01",filt(ru(.5)*np.sin(np.pi*T(.5)/.5)*(np.sin(2*np.pi*27*T(.5))>0),[700,2600],"band"),.1,.14)
P("E07-P01",crujido(.8),.1,.12);P("E07-P01",golpe(90,.3),.75,.4);P("E07-P01",tela(1.4),1.5,1.0)
P("E07-P02",golpe(40,2.4),.0,1.1);P("E07-P02",metal(82,2.8,.6),.0,.35)
fa=v8(3.4,820+500*np.exp(-((T(3.4)-1.2)/.5)**2))*np.sin(np.pi*T(3.4)/3.4)**1.2;P("E07-P03",filt(fa,500,"low"),.6,.55)   # recuerdo del motor, lejano
P("E07-P05",golpe(55,.8),1.4,.5);P("E10-P01",filt(ru(.25)*env(.25,.01,.06),[1200,6000],"band"),.2,.30);P("E10-P02",golpe(44,1.8),2.6,.7)
for i in range(3):P("E08-P01",soplo(.72,900,2600),.35+i*.78,.40,(-1)**i*.35)
P("E08-P01",golpe(46,1.4),2.0,.55);P("E08-P03",golpe(70,.5),.40,1.0);P("E08-P03",filt(ru(.12)*env(.12,.001,.02),[500,3500],"band"),.40,.8)
for i in range(4):P("E09-P01",paso(),.2+i*.60,.42)
P("E09-P01",llaves(.4,4),.5,.18);P("E09-P01",soplo(.7,600,2600),2.6,.45,.2);P("E09-P01",llaves(.7,8),2.68,.4,.2)
P("E09-P02",llaves(.6,10),.44,.7);P("E09-P02",golpe(95,.3),.46,.7)
P("E11-P02",metal(440,.8),.50,.25,-.4);P("E11-P02",golpe(90,.4),.50,.7);P("E11-P02",metal(554,.8),1.75,.25,.4);P("E11-P02",golpe(90,.4),1.75,.7)
P("E12-P01",filt(ru(.25)*env(.25,.01,.05),[90,700],"band"),1.05,.8);P("E12-P01",crujido(.6),1.2,.05)
fi=v8(3.4,np.interp(T(3.4),[0,1.2,2.2,3.4],[780,860,1900,4200]))*np.linspace(0,1,int(3.4*FS))**1.6;P("E12-P01",filt(fi,1400,"low"),1.04,1.05)   # sube y lo corta el interruptor
sw=filt(ru(.05)*env(.05,.0005,.006),1500,"high");P("E12-P02",sw,1.41,1.3);P("E12-P02",sw,1.45,1.6);P("E12-P02",golpe(40,1.8),1.95,.8);P("E12-P02",metal(98,2.2,.5),1.95,.22)
# ---- musica: guitarra criolla sintetizada, 3-3-2, La menor ----
nota=lambda n:440*2**((n-69)/12)
def cuerda(n,d=2.0,br=.5):
    f=nota(n);p=int(FS/f);b=filt(rng.uniform(-1,1,p*3),min(9000,f*14*br+900),"low")[-p:];y=np.zeros(int(d*FS));y[:p]=b
    a=.9965 if n>52 else .9978;o=p
    while o<len(y):
        e=min(p,len(y)-o);s=y[o-p:o-p+e];q=np.concatenate(([y[o-p-1] if o>p else y[p-1]],s[:-1]));y[o:o+e]=a*(.5*s+.5*q);o+=e
    y=y/max(abs(y).max(),1e-6);return y*np.minimum(1,(len(y)-np.arange(len(y)))/2000)
ACO={"Am":[45,52,57,60,64],"F":[41,53,57,60,65],"Dm":[50,57,62,65,69],"E":[40,52,56,59,64],"G":[43,50,55,59,67],"C":[48,55,60,64,67]}
def mus(t0,t1,ac,paso=.205,g=.3,bajo=1,rasg=0):
    t=t0;i=0;pat=[0,2,3,1,2,4,1,3]
    while t<t1-.05:
        a=ACO[ac[(i//8)%len(ac)]];k=i%8;v=1.0 if k in(0,3,6) else .62
        pon("mus",cuerda(a[pat[k]] if k in(0,) else a[max(1,pat[k])],min(2.2,t1-t+.7)),t+rng.normal(0,.004),g*v,[-.25,.3][i%2])
        if bajo and k in(0,3,6):pon("mus",filt(cuerda(a[0]-(12 if a[0]>47 else 0),1.0,.2),500,"low"),t,g*1.1)
        if rasg and k in(0,3,6):
            for j,n in enumerate(a[1:]):pon("mus",cuerda(n+(12 if j==0 else 0),.7),t+.008*j,g*.35,.1)
        if rasg:pon("mus",filt(ru(.05)*env(.05,.001,.012),[2500,7500],"band"),t,g*(.55 if k in(0,3,6) else .22),-.3)
        if rasg and k in(0,3,6):pon("mus",golpe(75,.25),t,g*.9)
        t+=paso;i+=1
def pad(t0,t1,ns,g):
    d=t1-t0;e=np.clip(np.minimum(T(d)/1.0,(d-T(d))/.6),0,1)
    for n in ns:pon("mus",filt(sum(np.sin(2*np.pi*nota(n)*(1+x)*T(d))+.4*np.sin(4*np.pi*nota(n)*(1+x)*T(d)) for x in(-.002,.0023)),1200,"low")*e,t0,g*.026)
pad(0,A["E02-P01"]+.2,[33,45,52,60],1.0)
for i,(n,o) in enumerate([(57,.3),(60,1.5),(64,2.7),(63,4.2),(59,5.2)]):pon("mus",cuerda(n,2.6),o,.26,.2*(-1)**i)
mus(A["E02-P01"],A["E03-P02"]+.2,["Am","G","F","E","Am","C","G","E"],.186,.20,1,1)          # humor
pad(A["E03-P02"],A["E03-P03"]+1.4,[40,52,53],1.1)
mus(A["E04-P01"]+1.45,A["E06-P01"]-.1,["Am","F","Dm","E"],.215,.24,1,0)       # revelacion
pad(A["E04-P01"]+1.2,A["E06-P01"],[45,52,57],.8)
pad(A["E06-P01"],A["E07-P01"]+1.6,[38,45,53],1.0)
mus(A["E07-P02"]+.25,A["E07-P04"]+.3,["Am","Am","F","G"],.17,.27,1,1)          # el V8
pad(A["E07-P04"],A["E08-P01"]+.3,[38,45,53],1.0)
for n,o in[(62,.2),(57,1.6),(56,3.2)]:pon("mus",cuerda(n,3.0),A["E07-P05"]+o,.24,.2)
for n,o in[(62,.1),(65,2.4),(57,4.0)]:pon("mus",cuerda(n,3.0),A["E06-P01"]+o,.24,.2)
pad(A["E08-P01"],A["E08-P03"]+.38,[40,47,52,56],1.1)                          # corta en seco con la mano
for n,o in[(57,.3),(60,3.0),(45,4.6)]:pon("mus",cuerda(n,3.2),A["E09-P01"]+o,.2,-.2)
mus(A["E09-P03"]+.2,A["E10-P01"]-.1,["C","G"],.186,.21,1,1)
pad(A["E10-P01"],A["E11-P01"]+.2,[45,52,57,59],1.1)
for n,o in[(69,.2),(68,1.4),(64,2.7),(65,3.9),(63,5.4)]:pon("mus",cuerda(n,3.2),A["E10-P01"]+o,.22,.2*(-1)**n)
mus(A["E11-P01"]+.1,A["E11-P02"]+6.5,["Am","F","C","G"],.186,.21,1,1)         # vuelve la energia
for n,o in[(57,.2),(60,1.2),(64,2.2),(68,3.2)]:pon("mus",cuerda(n,3.4),A["E12-P01"]+o,.26,.15*(-1)**n)
for n in(33,45,52,57,60):pon("mus",cuerda(n,2.2),A["E12-P02"]+1.95+.012*(n-33)/5,.24)
# ---- voces ----
quien={}
for k,t0 in L:
    x,fs=sf.read(f"{D}/{k}.wav");x=resample_poly(x,FS//300,fs//300) if fs!=FS else x
    x=filt(x,80,"high");x=x+.35*filt(x,[2200,5200],"band");x=x/np.sqrt((x**2)[abs(x)>.02].mean())*.17
    r=ru(.22)*np.exp(-T(.22)*26)*.035;r[0]=0
    if not k.startswith("e02"):x=np.concatenate([x,np.zeros(len(r))])+np.concatenate([fftconvolve(x,filt(r,3500,"low")),[0]])[:len(x)+len(r)]*.6
    pon("voz",np.tanh(x*1.3)/1.3,t0,1)
# ---- mezcla ----
v=np.abs(bus["voz"]).max(1);w=int(.18*FS);e=np.sqrt(np.convolve(v**2,np.ones(w)/w,"same"));duck=1-.55*np.clip(e/.09,0,1)
ir=rng.standard_normal((int(1.1*FS),2))*np.exp(-np.arange(int(1.1*FS))/FS*5.5)[:,None];ir=np.stack([filt(ir[:,c],3000,"low") for c in(0,1)],1)/38
rev=np.stack([fftconvolve(bus["mus"][:,c]*.5+bus["fx"][:,c]*.35,ir[:,c])[:len(v)] for c in(0,1)],1)
sil=np.ones(len(v));a,b=int((A["E03-P03"]+1.62)*FS),int((A["E04-P01"]+.03)*FS);sil[a:b]=np.linspace(1,0,b-a)
M=(bus["voz"]*1.0+(bus["mus"]*1.05+rev*.55)*duck[:,None]*.64+bus["fx"]*.30*(1-.35*(1-duck))[:,None]+bus["amb"]*.6)*sil[:,None]
M=M[:N];M[-int(.5*FS):]*=np.linspace(1,0,int(.5*FS))[:,None]
sf.write(OUT,np.tanh(M*1.25)/1.25,FS);print("duracion",round(DUR,2),"pico",round(float(abs(M).max()),2),{k:round(float(np.sqrt((b**2).mean())),4) for k,b in bus.items()})
