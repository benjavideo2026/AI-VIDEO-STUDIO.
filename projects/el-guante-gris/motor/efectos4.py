fin=lambda i:at(i)+d(i)
def multitud(D):
    t=tt(D);n=rng.standard_normal(len(t));x=filt(n,[450,2600],'band')*(1+.25*np.sin(2*np.pi*5.3*t)+.2*np.sin(2*np.pi*8.1*t+1));o=x*.9
    for k in range(int(D*5)):
        f0=420+rng.random()*520;L=.35+rng.random()*.4;u=tt(L);s=np.sin(2*np.pi*(f0*u+f0*.25*u*u/L))*np.sin(np.pi*u/L)*.16;a=int(rng.random()*max(.01,D-L)*sr);o[a:a+len(s)]+=s[:len(o)-a]
    return o*np.minimum(1,t*5)*np.minimum(1,(D-t)*2.2)
def foto():
    o=np.zeros(int(.35*sr))
    for a,g in((0,1),(.07,.8)):t=tt(.045);x=filt(rng.standard_normal(len(t)),[1800,9000],'band')*np.exp(-t*110)*g;i=int(a*sr);o[i:i+len(x)]+=x
    return o*1.5
def chapuzon():t=tt(1.2);return filt(rng.standard_normal(len(t)),[350,5200],'band')*np.exp(-t*4)*np.minimum(1,t*60)*1.5+np.sin(2*np.pi*(70*t+30*(1-np.exp(-t*14))))*np.exp(-t*9)
def sollozo():
    o=np.zeros(int(1.3*sr))
    for a,f0 in((0,620),(.32,590),(.62,660)):t=tt(.24);f=f0*(1+.16*np.sin(np.pi*t/.24)+.03*np.sin(2*np.pi*13*t));x=filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr)),[500,1900],'band')*np.sin(np.pi*t/.24);i=int(a*sr);o[i:i+len(x)]+=x*.5
    return o
def tic():t=tt(.05);return np.sin(2*np.pi*2100*t)*np.exp(-t*130)
def brisa(D):t=tt(D);return filt(rng.standard_normal(len(t)),420)*(1+.5*np.sin(2*np.pi*.5*t))*np.minimum(1,t*3)*np.minimum(1,(D-t)*3)*.9
def trote(a,b,g=.9):return [(golpe(),a+k*.224,g*(.8+.2*(k%2))) for k in range(int((b-a)/.224))]
E=[(w(1.6,1800),at('d_gancho'),.8),(pajaros(3.2),at('d_gancho'),.3),(rise(.5),at('d_gancho','hoy',-.5),.35),(ding(),at('d_gancho','hoy',-.12),.7),(boom(.9),at('d_gancho','hoy',-.12),.5),
(ding(),at('d_fecha','muñeca',-.2),.45),(chirp(),at('d_fecha','nacés',.1),.3),(w(1.4),at('d_pan',None,.1),.6),(ding(),at('d_pan','Famoso',-.1),.45),(multitud(1.5),at('d_pan','Famoso',-.05),.45),(foto(),at('d_pan','Famoso',.2),.6),(foto(),at('d_pan','Famoso',.5),.5),
(rise(.8)[::-1],at('d_torta','cayó',-.25),.35),(boom(.7),at('d_torta','adentro',-.35),.9),(puff(),at('d_torta','adentro',-.33),1),(cluck(),at('d_torta','torta',.1),.2),(multitud(1.3),at('d_torta','Famosa',0),.4),(foto(),at('d_torta','Famosa',.3),.6),(foto(),at('d_torta','igual',.1),.5),
(w(.9),at('d_ramiro','Tengo',-.3),.7),(coro([60,64,67,72],1.7),at('d_ramiro','Tengo',-.1),.45),(ding(),at('d_ramiro','estatua',-.1),.4),
(agua(at('d_listo','peiné')-at('d_listo')-.2),at('d_listo'),.35),(frotar(1),at('d_listo',None,.2),.4),(ding(),at('d_listo','peiné',.2),.4),(steps(1.6),at('d_listo','fui'),.5),
(pop(),veces('d_ahora','Ahora')[0]-.1,.5),(sad(),veces('d_ahora','No')[0]-.05,.16),(pop(),veces('d_ahora','Ahora')[1]-.1,.5),(w(.9),veces('d_ahora','No')[1]-.1,.6),
(w(.5),at('d_hago','Me',-.1),.6),(w(.5),at('d_hago','tiré',-.3),.8),(chapuzon(),at('d_hago','tiré',.27),1.3),(agua(d('d_nada')),at('d_nada'),.18),(cluck(),at('d_nada','paloma',-.1),.3),
(w(1.2,1500),at('d_noche',None,.1),.6),(grillos(1.4),at('d_noche',None,d('d_noche')-1.4),.5),(grillos(d('d_sofi')),at('d_sofi'),.5),(campana()*.5,at('d_sofi','minuto',-.25),.35),(grillos(d('d_llora')),at('d_llora'),.4),(sollozo(),at('d_llora','llorando',-.45),.55),(w(.9),at('d_llora','escuché'),.5),(sollozo(),at('d_nene',None,.1),.35),(grillos(d('d_nene')),at('d_nene'),.35),
(w(.9),at('d_elige','o',-.25),.6),(multitud(1.4),fin('d_mama')-1.6,.0),
(w(1.2,2200),at('d_corro'),.7),(w(.8,2200),at('d_corro','crucé',-.3),.7),(w(1.6,2000),at('d_corro','todo',-.2),.9),(campana(),at('d_doce',None,0),.8),(campana(),at('d_doce',None,1),.6),(ding()[::-1],at('d_doce','borró',-.5),.35),(brisa(d('d_doce')),at('d_doce'),.3),
(steps(.7),at('d_mama','encontró',-.6),.8),(ding(),at('d_mama','mamá',-.1),.35),(coro([60,64,67],1.9),at('d_mama','encontró'),.3),
(pajaros(1.8),at('d_puerta'),.35),(servo(.5,120,90),at('d_puerta','todo',-.95),.4),(multitud(2.9),at('d_puerta','todo',-.75),1.1),(boom(1),at('d_puerta','todo',-.6),.5),(multitud(d('d_filmo')+.3),at('d_filmo'),.5),(w(.9),at('d_filmo','filmó',-.5),.7),(ding(),at('d_filmo','filmó',.1),.45),
(multitud(d('d_foto')),at('d_foto'),.28),(foto(),at('d_foto')+O['d_foto']['voice']+.1,1.1),(grillos(d('d_final')),at('d_final'),.45),(agua(d('d_final')),at('d_final'),.12),(fantasma(1.3),at('d_final','apareció',-.3),.6),(rise(.7),at('d_final','otra',-.6),.35),(boom(1.5),at('d_final','otra',-.1),.9),(ding(),at('d_final','otra',-.1),.45),(w(1.1),at('d_final')+O['d_final']['voice'],.7)]
E+=trote(at('d_corro'),fin('d_corro'))+trote(at('d_mama','encontró',-.6),at('d_mama','encontró',.35),.5)
for k in range(6):E.append((golpe(),at('d_hago')+k*.18,.35))
k=0
while at('d_elige')+k*.5<fin('d_elige')-.2:E+=[(tic(),at('d_elige')+k*.5,.8)]+([(latido(),at('d_elige')+k*.5+.1,.8)] if k%2==0 else []);k+=1
for i in range(5):E.append((foto(),at('d_puerta','todo',-.1+i*.33),.45))
