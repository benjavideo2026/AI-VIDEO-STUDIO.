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
g0=at('na_gancho');ps=at('na_gancho','persecución',-.45);po=at('na_policia');W=veces('na_policia','se');P2=(W[1] if len(W)>1 else po+2)-.1
E=[(viento(ps-g0+.3),g0,.35),(pisada(),g0+.3,.25),(pisada(),g0+.7,.25),(sirena(ps-g0+.4,1,.35),g0,.5),(sirena(po-ps+.3),ps-.1,.5),(auto(),ps+.42,.9),(auto(),ps+.85,.7),(chirrido(.5),ps+.3,.25),
(sirena(P2-po,1.02),po,.34),(motor(P2-po,58,92),po,.55),(sirena(1,.86,.4),P2,.3),(zumb(d('na_policia')-(P2-po)),P2,1)]
E+=[(apagon(.5),P2+.1+i*.25,.4) for i in range(5)]+[(susto(),P2+.95,.55)]
m=at('na_mensaje');E+=[(vibra(),m+.05,.7),(vibra(),m+.6,.5),(notif(),at('na_mensaje','andá',-.1),.8),(notif(),at('na_mensaje','y',-.1),.8),(latido(),at('na_mensaje')+O['na_mensaje']['voice'],.9),(viento(d('na_mensaje')),m,.25),(trueno(),at('na_mensaje')+O['na_mensaje']['voice']+.1,.5)]
c=at('na_corro');E+=[(lluv(d('na_corro')+.5,.5,.15),c,.5),(steps(d('na_corro')),c,.4),(agitado(d('na_corro')),c,.25),(apagon(.5),c+1.2,.35),(apagon(.5),c+2.4,.35),(apagon(.5),c+3.4,.35)]
c=at('na_cierro');q=at('na_cierro','cerré',.15);E+=[(lluv(q-c,.45,.05),c,.5),(lluv(at('na_toc')+d('na_toc')-q,.14,.05),q,.8),(puerta(),q,1.3),(tela(),at('na_cierro','las',0),.9),(tela(),at('na_cierro','las',.35),.7),(cerrojo(),at('na_cierro','todo',-.15),1),(cerrojo(),at('na_cierro','todo',.08),1),(agitado(1.5),c+.6,.25)]
v=V_('na_toc');E+=[(zumb(d('na_toc')),at('na_toc'),.6),(latido(),at('na_toc')+.3,.8)]+[(nudillo(),v+k,1.25) for k in(.2,.5,.8)]+[(cuerda(1),v+.9,.5)]
c=at('na_vecino');D=at('na_silencio')-c;E+=[(lluv(at('na_julio')-c,.16,.05),c,.8),(zumb(d('na_vecino')),c,.8),(latido(),c+.9,.6),(latido(),c+2.6,.7),(cuerda(1.1),at('na_vecino','me',-.15),.4),(trueno(),at('na_vecino','agua',-.1),.35)]
c=at('na_julio');E+=[(lluv(at('na_papa')-c,.3,.05),c,.6),(w(.3),c,.4),(pop(),at('na_julio','vida',-.25),.15)]
q=at('na_seco','y',-.15);E+=[(trueno(),at('na_seco','muchísimo',.45),.45),(boom(1.2),q,.7),(cuerda(2.2),q+.1,.6),(latido(),at('na_seco','seco'),.9)]
q=at('na_abrime','sed',-.15);E+=[(zumb(d('na_abrime')),at('na_abrime'),1),(cuerda(q-at('na_abrime')),at('na_abrime'),.22),(susto(),at('na_abrime')+O['na_abrime']['voice'],.75),(susurro(.9),q+.3,.4)]
c=at('na_papa');E+=[(vibra(),c+.05,.7),(vibra(),c+.55,.5),(notif(),at('na_papa','andá',-.1),.8),(notif(),at('na_papa','y',-.1),.8),(lluv(at('na_techo')-c,.13,.1),c,.8)]+[(nudillo(.6),c+k,.9) for k in(1.1,1.4,1.7)]
c=at('na_cajon');E+=[(steps(1),c,.5),(zumb(d('na_cajon')),c,.6),(cajon(),at('na_cajon','había',-.3),1.4),(metal(),at('na_cajon','pistola',-.1),.35),(boom(1),at('na_cajon','pistola',-.1),.5)]+[(nudillo(.6),c+k,.8) for k in(.5,.75,1.0)]
c=at('na_bengala');E+=[(ras(),c+.1,.4),(w(.35),at('na_bengala','tenía',0),.5),(pop(),at('na_bengala','bengala',-.05),.35)]+[(nudillo(.6),c+k,.45) for k in(.3,.5,.7,.9,1.1)]
v=V_('na_silencio');E+=[(latido(),at('na_silencio')+.5,1),(latido(),v-.1,1.1),(tela(),v+.15,1),(trueno(),v+.6,1),(susto(),v+.58,.85),(susurro(1),v+.55,.6)]
c=at('na_techo');E+=[(puerta(),c-.12,.45),(steps(1.3),c+.5,.45),(agitado(1.2),c+.8,.3),(viento(at('na_disparo')+V_('na_disparo')-at('na_disparo')-c),c,.7)]
q=V_('na_disparo')+.12;E+=[(rise(.5),q-.5,.3),(tiro(),q,1.1),(bengala(2.4),q+.03,.9),(silbido(1.2)[::-1],q+.05,.35),(boom(1.4),q+.3,.6),(crepita(at('na_final')-q),q+.5,.35)]
c=at('na_todos');q=at('na_todos','mirándome',-.1);E+=[(zumb(at('na_final')-c),c,.9),(susurro(d('na_todos')),c,.5),(susto(),q,.9),(cuerda(1.3),q,.5)]
c=at('na_mama');E+=[(vibra(),c+.05,.8),(notif(),at('na_mama','ya',-.1),.9),(notif(),at('na_mama','abrime',-.1),.9),(latido(),at('na_mama','abrime',.1),1)]
v=V_('na_abajo');E+=[(cuerda(2.4),at('na_abajo'),.5),(boom(1),at('na_abajo','abajo',-.3),.6),(susto(),v+.45,.95),(susurro(1),v+.4,.7)]
c=at('na_final','disparó',-.05);n=V_('na_final')+.55;E+=[(tiro(),c,.2),(bengala(1.6),c,.1),(coro([57,60,64,69],2.2),n-.45,.45),(vibra(),n-.05,.9),(notif(),n,1),(viento(d('na_final')),at('na_final'),.2)]+[(nudillo(),n+1.2+.15+k,1.4) for k in(0,.25,.5)]+[(susto(),n+1.85,.7)]
