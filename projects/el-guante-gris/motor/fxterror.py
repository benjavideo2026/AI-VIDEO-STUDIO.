exec(open('fxcom.py').read())
def susurro(D,g=1):t=tt(D);n=rng.standard_normal(len(t));return (filt(n,[1500,5200],'band')*(.5+.5*np.sin(2*np.pi*5.1*t+2*np.sin(2*np.pi*1.3*t)))*.7+filt(n,[200,700],'band')*.5)*sobre(t,D,.3,.3)*g
def sirena(D,f=1,g=1):
    t=tt(D);q=(950+330*np.sin(2*np.pi*1.9*t))*f;x=np.sin(2*np.pi*np.cumsum(q)/sr);return filt(np.tanh(x*1.6),3200)*sobre(t,D,.15,.35)*g*.5
def auto(D=1.1):return pasa(D,120,1)+.0
def zumb(D,g=1):t=tt(D);return (np.sin(2*np.pi*46*t)*.8+np.sin(2*np.pi*69.5*t)*.4+filt(rng.standard_normal(len(t)),180)*1.4)*(1+.3*np.sin(2*np.pi*.6*t))*sobre(t,D,.3,.3)*g*.5
def vibra(D=.42):t=tt(D);return filt(np.sign(np.sin(2*np.pi*158*t)),900)*sobre(t,D,.02,.04)*.6
def notif():t=tt(.5);return (np.sin(2*np.pi*1318*t)*np.exp(-t*11)+np.sin(2*np.pi*1760*np.maximum(0,t-.09))*(t>.09)*np.exp(-np.maximum(0,t-.09)*9))*.4
def puerta():t=tt(.55);return np.tanh((np.sin(2*np.pi*(64*t))*1.6+filt(rng.standard_normal(len(t)),1100)*2.6)*np.exp(-t*13))
def nudillo(g=1):t=tt(.24);return (np.sin(2*np.pi*(128-60*t)*t)*1.5+filt(rng.standard_normal(len(t)),[240,1500],'band')*1.8)*np.exp(-t*25)*g
def cerrojo():t=tt(.2);return filt(rng.standard_normal(len(t)),[900,5200],'band')*(np.exp(-t*60)+.8*np.exp(-np.abs(t-.11)*90))*1.5
def tela():t=tt(.5);return filt(rng.standard_normal(len(t)),[700,4200],'band')*np.sin(np.pi*t/.5)**.8*.8
def cuerda(D=1.5,g=1):
    t=tt(D);o=0
    for n in(71,72,77,78):f=hz(n)*(1+.004*np.sin(2*np.pi*6.3*t+n));o=o+np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))
    return filt(o,[600,4200],'band')*(t/D)**.6*np.minimum(1,(D-t)/.18)*.16*g
def susto():t=tt(1.6);o=sum(filt(np.sign(np.sin(2*np.pi*hz(n)*t*(1+.002*n%3))),2600) for n in(38,44,62,68,69,75));return np.tanh(o*.5)*np.exp(-t*2.6)*np.minimum(1,t*200)*.8+np.r_[boom(1.3),np.zeros(len(t))][:len(t)]*.8
def bengala(D=2.2):t=tt(D);n=rng.standard_normal(len(t));return filt(n,[1400,8000],'band')*(np.exp(-t*2.2)+.22)*sobre(t,D,.01,.4)*1.1
def tiro():t=tt(.7);return np.tanh((filt(rng.standard_normal(len(t)),1800)*5*np.exp(-t*16)+np.sin(2*np.pi*(70*t+6*(1-np.exp(-t*25))))*1.6*np.exp(-t*9)))
def crepita(D):
    o=np.zeros(int(D*sr)+900)
    for k in range(int(D*34)):i=int(rng.random()*D*sr);q=np.arange(500)/sr;o[i:i+500]+=rng.standard_normal(500)*np.exp(-q*600)*rng.random()
    return filt(o,1500,'high')*.6
def agitado(D):t=tt(D);return filt(rng.standard_normal(len(t)),[500,2400],'band')*np.maximum(0,np.sin(2*np.pi*1.55*t))**1.5*sobre(t,D,.1,.15)*.55
V_=lambda i:at(i)+O[i]['voice']

def chirr(D=1.1,f=640):
    t=tt(D);q=f*(1+.5*np.sin(np.pi*t/D)+.05*np.sin(2*np.pi*7*t));return filt(np.sign(np.sin(2*np.pi*np.cumsum(q)/sr))*(rng.random(len(t))>.3),[500,3800],'band')*np.sin(np.pi*t/D)**.7*.28
def estat(D,g=1):t=tt(D);return filt(rng.standard_normal(len(t)),[700,6500],'band')*sobre(t,D,.01,.05)*.55*g
def tubo(D,g=1):t=tt(D);return (np.sin(2*np.pi*100*t)*.4+np.sin(2*np.pi*200*t)*.3+np.sin(2*np.pi*400*t)*.12)*sobre(t,D,.15,.15)*.28*g
def clac():t=tt(.25);return np.tanh((filt(rng.standard_normal(len(t)),[300,4000],'band')*3+np.sin(2*np.pi*95*t)*1.5)*np.exp(-t*34))
def pito():t=tt(.35);return np.sin(2*np.pi*1046*t)*np.minimum(1,t*90)*np.exp(-t*5)*.45
def ding2():t=tt(1.2);return sum(np.sin(2*np.pi*q*t)*np.exp(-t*k)*g for q,k,g in((880,4,.5),(1760,6,.25),(2217,8,.15)))
def vivo(D,g=1):t=tt(D);return np.tanh(filt(rng.standard_normal(len(t)),90)*7+np.sin(2*np.pi*(31*t+1.5*np.sin(2*np.pi*.4*t)))*1.1)*sobre(t,D,.35,.4)*.8*g
def frena(D=1.1):t=tt(D);q=1500-500*t/D;return (np.sin(2*np.pi*np.cumsum(q)/sr)*.3+filt(rng.standard_normal(len(t)),[1000,3800],'band')*.6)*sobre(t,D,.05,.3)
def aire():t=tt(.8);return filt(rng.standard_normal(len(t)),[900,6000],'band')*np.exp(-t*5)*np.minimum(1,t*60)
def pasos(D,c=.5,g=1):
    o=np.zeros(int(D*sr)+sr//2)
    for k in range(int(D/c)):x=(nudillo(.5)*.7);a=int(k*c*sr);o[a:a+len(x)]+=x
    return o*g
def pisoton(g=1):
    a=np.r_[boom(2.2)];t=np.arange(len(a))/sr;return np.tanh((a*1.6+np.sin(2*np.pi*(27*t+5*(1-np.exp(-t*9))))*1.5*np.exp(-t*2.2)+filt(rng.standard_normal(len(t)),700)*2*np.exp(-t*6)))*g
def crujir(D,g=1):
    o=np.zeros(int(D*sr)+sr)
    for k in range(int(D*5)):x=crack();a=int(rng.random()*D*sr);o[a:a+len(x)]+=x[:len(o)-a]*rng.random()
    return filt(o,1800)*.9*g
I=lambda i,w=None,k=0:at(i,w,k)

def bip(ns=(84,),L=.09):
    o=np.zeros(int((len(ns)*L+.1)*sr))
    for i,n in enumerate(ns):t=tt(L);x=np.sin(2*np.pi*hz(n)*t)*np.sin(np.pi*t/L)**.5;k=int(i*L*sr);o[k:k+len(x)]+=x
    return o*.5
