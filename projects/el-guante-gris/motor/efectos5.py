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
W=[k[1] for k in O['e_lija']['w'] if 'Ras' in k[0]];vd=at('e_larga','verde',-.15);ll0=at('e_larga','llover',-.3);rr=at('e_final','llover',-.1);gq=at('e_gancho','menos',-.12);tq=at('e_noche','golpearon',-.15);pg=at('e_noche','puerta',.15)
E=[(pasa(1.5,170),at('e_gancho')-.1,.9),(pasa(1.2,205),at('e_gancho')+.75,.6),(motor(max(.5,gq-at('e_gancho')),150,210),at('e_gancho'),.4),(w(.5),gq-.15,.6),(motor(1.6,48,44,1,3),gq,.35),(pop(),at('e_gancho','yo',-.1),.5),
(grillos(d('e_lija')),at('e_lija'),.3),(ras(),at('e_lija',None,.35),.35),(ras(),at('e_lija',None,.8),.35),(ras(),at('e_lija',None,1.25),.35),
(grillos(d('e_taller')),at('e_taller'),.35),(w(.8),at('e_taller','taller',-.4),.45),(grillos(d('e_sofi')),at('e_sofi'),.3),(w(.6),at('e_sofi','pronóstico',-.4),.35),(ding(),at('e_sofi')+O['e_sofi']['voice'],.35),
(multitud(d('e_ramiro')),at('e_ramiro'),.22),(motor(d('e_ramiro'),46,46,1,4),at('e_ramiro'),.22),(pop(),at('e_ramiro','Es',-.2),.5),(multitud(d('e_rien')),at('e_rien'),.4),(w(.7),at('e_rien','tiró',-.2),.7),(puff(),at('e_rien','tiró',1.2),.9),(ding(),at('e_rien','tiró',1.2),.3),
(motor(vd-at('e_larga'),55,120,1,9),at('e_larga'),.25),(bip(),at('e_larga')+.05,.3),(bip(),at('e_larga')+(vd-at('e_larga'))*.33,.35),(bip(),at('e_larga')+(vd-at('e_larga'))*.66,.35),(bip(1240,.5),vd,.7),(motor(at('e_larga','empezó')-vd+.5,80,230),vd,.85),(chirrido(.7),vd,.4),(multitud(1.6),vd,.35),(trueno(),ll0,.9),
(chirrido(at('e_trompo','mirando')-at('e_trompo')+.2),at('e_trompo'),.55),(motor(1.6,210,80),at('e_trompo'),.4),(splash(),at('e_trompo',None,.2),.8),(splash(),at('e_trompo','otra',-.1),.8),(w(.8),at('e_trompo','vuelta',-.2),.6),(w(.8),at('e_trompo','otra',-.2),.6),(sad(),at('e_trompo','atrás',.15),.2),
(pasa(1.2,165,1),at('e_chau')+.35,.7),(splash(),at('e_chau')+1.02,1),(motor(d('e_box'),60,52,1,4),at('e_box'),.25),(motor(d('e_no'),58,64,1,3),at('e_no'),.2),(coro([60,64,67],1.5),at('e_no','cielo',-.1),.28),
(motor(d('e_sol'),120,175),at('e_sol'),.35),(rise(.8),at('e_sol','salió',-.5),.35),(coro([60,64,67,72],2),at('e_sol','salió',-.05),.45),(ding(),at('e_sol','sol',-.05),.45),(pajaros(1.4),at('e_sol','sol'),.35),
(motor(d('e_pasa'),175,255),at('e_pasa'),.45),(pasa(1,160),at('e_pasa','uno',-.55),.8),(pasa(1,180),at('e_pasa','otro',-.55),.8),(multitud(1.4),fin('e_pasa')-1.4,.4),
(w(.6),at('e_surco'),.6),(agua(d('e_surco')),at('e_surco'),.55),(splash(),at('e_surco','agua',-.15),.6),(zap(.3),at('e_seco','no',-.15),.3),(pop(),at('e_seco','no',-.15),.5),(w(.7),at('e_lisa'),.6),(boom(.8),at('e_lisa','entera',-.2),.6),(ding(),at('e_lisa','más',-.1),.4),
(motor(d('e_curva'),190,265),at('e_curva'),.5),(chirrido(1.3),at('e_curva','abrió',-.35),.65),(pasa(1.1,210),at('e_curva','metí',-.3),.8),(multitud(d('e_curva')),at('e_curva'),.3),(latido(),at('e_curva'),.8),(latido(),at('e_curva')+.55,.8),
(motor(1,270,150),at('e_gana'),.5),(pasa(.9,230),at('e_gana')+.05,.7),(multitud(d('e_gana')+.2),at('e_gana')+.1,1),(boom(1.1),at('e_gana')+.43,.5),(coro([62,65,69,74],2),at('e_gana','Con',-.2),.4),
(grillos(d('e_noche')),at('e_noche'),.4),(porton(.75),pg,.6),(grillos(d('e_rami')),at('e_rami'),.35),(pop(),at('e_rami','también',-.2),.5),(ding(),at('e_rami','mías',-.1),.35),
(trueno(),rr-.05,1.1),(lluv(TL[-1]['t']+TL[-1]['dur']-rr+.3,.5,.4),rr-.3,.8),(w(.6),at('e_final')+O['e_final']['voice']+.1,.6),(ding(),at('e_final')+O['e_final']['voice']+.6,.3),(sad(),at('e_final','llover',.55),.22)]
E+=[(ras(),x-.08,1) for x in W]+[(toc(),tq+k*.28,1.3) for k in range(3) if tq+k*.28<pg]
E+=[(pasa(1.1,150+i*13),at('e_ultimo')+i*.19-.45,.7) for i in range(7)]+[(splash(),at('e_ultimo')+i*.38,.35) for i in range(4)]
E+=[(pasa(.8,160+i*14),at('e_pasa','cinco',-.5+i*.18),.5) for i in range(5)]
E+=[(lluv(at('e_sol','salió',.4)-ll0,.5,.5),ll0,.8)]
