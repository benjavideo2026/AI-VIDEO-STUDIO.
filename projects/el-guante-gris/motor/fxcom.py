fin=lambda i:at(i)+d(i)
def sobre(t,D,a=.08,b=.15):return np.minimum(1,t/a)*np.minimum(1,(D-t)/b).clip(0)
# motor viejo: pulsos a las revoluciones pedidas. f0->f1 Hz
def motor(D,f0,f1,g=1,rev=0):
    t=tt(D);f=f0+(f1-f0)*(t/D)**.7+rev*np.sin(2*np.pi*3.1*t);p=np.cumsum(f)/sr;x=sum(np.sin(2*np.pi*p*k+k*.7)/k**.75 for k in(1,1.5,2,3,4,5.5))+rng.standard_normal(len(t))*.5*(.5+.5*np.sin(2*np.pi*p))
    return np.tanh(filt(x,1500)*.7)*sobre(t,D)*g*.5
# pasada con efecto Doppler
def pasa(D=1.1,f=190,g=1):
    t=tt(D);u=(t-D*.45)/.16;k=1-.17*np.tanh(u);p=np.cumsum(f*k)/sr;x=sum(np.sin(2*np.pi*p*n)/n**.7 for n in(1,1.5,2,3,4));x=filt(np.tanh(x)+rng.standard_normal(len(t))*.5,2200);return x*np.exp(-np.abs(u)*.75)*sobre(t,D)*g*.6
def lluv(D,g=1,a=.3):
    t=tt(D);n=rng.standard_normal(len(t));x=filt(n,[900,9000],'band')*.5+filt(n,500)*.5;o=x*np.minimum(1,t/a)*np.minimum(1,(D-t)/.05).clip(0)
    for k in range(int(D*26)):i=int(rng.random()*len(t));L=min(500,len(t)-i);q=np.arange(L)/sr;o[i:i+L]+=np.sin(2*np.pi*(1100+rng.random()*1900)*q)*np.exp(-q*170)*.3*rng.random()
    return o*g
def trueno():t=tt(2.4);n=rng.standard_normal(len(t));return np.tanh(filt(n,160)*6*np.exp(-t*1.5)*(1+.5*np.sin(2*np.pi*4.3*t))+filt(n,[300,3000],'band')*1.5*np.exp(-t*12))*np.minimum(1,t*70)
def chirrido(D,g=1):t=tt(D);f=900+160*np.sin(2*np.pi*1.4*t)+40*np.sin(2*np.pi*23*t);return (filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr)),[700,3200],'band')*.35+filt(rng.standard_normal(len(t)),[800,4000],'band')*.5)*sobre(t,D,.05,.3)*g
def ras():t=tt(.26);return filt(rng.standard_normal(len(t)),[1200,6500],'band')*np.sin(np.pi*t/.26)**.7*(1+.5*np.sign(np.sin(2*np.pi*95*t)))*1.3
def splash():t=tt(.9);return filt(rng.standard_normal(len(t)),[350,5200],'band')*np.exp(-t*4.5)*np.minimum(1,t*50)*1.4
def multitud(D):
    t=tt(D);n=rng.standard_normal(len(t));x=filt(n,[450,2600],'band')*(1+.25*np.sin(2*np.pi*5.3*t)+.2*np.sin(2*np.pi*8.1*t+1));o=x*.9
    for k in range(int(D*5)):
        f0=420+rng.random()*520;L=.35+rng.random()*.4;u=tt(L);s=np.sin(2*np.pi*(f0*u+f0*.25*u*u/L))*np.sin(np.pi*u/L)*.16;a=int(rng.random()*max(.01,D-L)*sr);o[a:a+len(s)]+=s[:len(o)-a]
    return o*np.minimum(1,t*5)*np.minimum(1,(D-t)*2.2)
def bip(f=620,D=.22):t=tt(D);return np.sin(2*np.pi*f*t)*sobre(t,D,.01,.03)*.5
def toc():t=tt(.14);return (np.sin(2*np.pi*150*t)*1.2+filt(rng.standard_normal(len(t)),900)*1.4)*np.exp(-t*34)
def porton(D):t=tt(D);return filt(rng.standard_normal(len(t)),[250,2600],'band')*(.5+.5*np.sign(np.sin(2*np.pi*17*t)))*sobre(t,D)*.8
def plin(g=1):t=tt(.9);return (sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((1870,9),(2960,12),(4410,17)))*.4+filt(rng.standard_normal(len(t)),[900,4000],'band')*np.exp(-t*55)*.9)*g
def tierra():t=tt(.35);return filt(rng.standard_normal(len(t)),[200,2400],'band')*np.exp(-t*12)*1.6
def brillo():
    o=np.zeros(int(1.1*sr))
    for k,n in enumerate((84,88,91,96,100,103)):t=tt(.6);a=int(k*.045*sr);x=np.sin(2*np.pi*hz(n)*t)*np.exp(-t*8)*.3;o[a:a+len(x)]+=x
    return o
def fiesta(D,lp=6000,g=1):
    o=np.zeros(int(D*sr)+sr);b=60/126
    for k in range(int(D/b*2)):
        a=int(k*b/2*sr);xs=[]
        if k%2==0:xs.append(K*.9)
        else:xs.append(HA*.5)
        if k%4==2:xs.append(SN*.4)
        xs.append(bass([45,45,48,43][(k//8)%4],.2)*.3);xs.append(pluck([69,72,76,72,79,76,72,76][k%8],.2)*.18)
        for x in xs:o[a:a+len(x)]+=x[:max(0,len(o)-a)]
    o=o[:int(D*sr)];t=tt(D)[:len(o)];return filt(o,lp)*np.minimum(1,t*6)*np.minimum(1,(D-t)*6).clip(0)*g
def piano():
    o=np.zeros(int(2.6*sr));t=tt(2.6)
    for n in(33,34,40,45,46,52,57,58,61,64,65,70,76,77):
        x=sum(np.sin(2*np.pi*hz(n)*k*t*(1+.0006*k*k))/k for k in(1,2,3,4))*np.exp(-t*(1.3+n/50));a=int(rng.random()*.09*sr);o[a:]+=x[:len(o)-a]*.16
    c=crack();o[:len(c)]+=c*1.1;b=boom(1);o[:len(b)]+=b*.7;return o
def silbido(D=.55):t=tt(D);f=1700-1150*(t/D)**1.4;return np.sin(2*np.pi*np.cumsum(f)/sr)*sobre(t,D,.05,.03)*.5
def gallo():
    L=[(.16,520,640),(.14,640,600),(.2,660,820),(.75,900,560)];o=[]
    for D,a,b in L:t=tt(D);f=a+(b-a)*(t/D)+14*np.sin(2*np.pi*26*t);p=np.cumsum(f)/sr;o.append(filt(sum(np.sin(2*np.pi*p*k)/k**.6 for k in(1,2,3,4,5)),[500,4200],'band')*sobre(t,D,.02,.05)*.5);o.append(np.zeros(int(.03*sr)))
    return np.concatenate(o)
def tictac(D):
    o=np.zeros(int(D*sr)+2000)
    for k in range(int(D/.25)):t=tt(.03);x=np.sin(2*np.pi*(2300 if k%2 else 1700)*t)*np.exp(-t*170);a=int(k*.25*sr);o[a:a+len(x)]+=x
    return o*.6
def gruñe():t=tt(.8);f=62+22*np.sin(2*np.pi*2.2*t);return filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))+rng.standard_normal(len(t))*.5,420)*sobre(t,.8)*(1+.7*np.sin(2*np.pi*17*t))*.9
def mordida():
    o=np.zeros(int(.5*sr))
    for a in(0,.16,.31):c=filt(rng.standard_normal(int(.09*sr)),[700,5200],'band')*np.exp(-np.arange(int(.09*sr))/900);i=int(a*sr);o[i:i+len(c)]+=c
    return o*1.3
def viento(D):t=tt(D);return filt(rng.standard_normal(len(t)),[250,900],'band')*(1+.5*np.sin(2*np.pi*.7*t))*sobre(t,D,.3,.3)*1.2
def vidrio():return ice()
