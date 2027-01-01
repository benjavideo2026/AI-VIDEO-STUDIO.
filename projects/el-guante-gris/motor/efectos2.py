def tac(g=1,f=1):
    t=tt(.5);return (sum(np.sin(2*np.pi*q*f*t)*np.exp(-t*k)*a for q,k,a in((1480,16,1),(2350,22,.7),(3720,30,.5),(620,26,.8)))*.6+filt(rng.standard_normal(len(t)),[900,6000],'band')*np.exp(-t*80)*1.2)*g
def eco(x,n=3,dl=.19,a=.38):
    o=np.zeros(len(x)+int(n*dl*sr));
    for i in range(n+1):k=int(i*dl*sr);o[k:k+len(x)]+=x*a**i
    return o
E=[(w(.5),at('b_gancho',None,.02),.5),(boom(.8),at('b_gancho',None,.28),.5),(metal(),at('b_gancho',None,.4),.5),(bip((84,88)),at('b_gancho','compran'),.4),(sad(),at('b_gancho','menos',.3),.22),
(ding(),at('b_partes','fragmentos',-.1),.45),(bip((91,91,96),.07),at('b_partes','fortuna',-.3),.5),(rise(.6),at('b_ramiro',None,.05),.3),(ding(),at('b_ramiro','mil',-.1),.6),(metal(),at('b_ramiro','mil'),.4),(laugh(),at('b_ramiro','papá',.2),.25),
(pop(),at('b_pico','pico',-.1),.6),(steps(.9),at('b_pico','mina',-.5),.6),(fantasma(1.4),at('b_pico','mina',-.3),.35),(ding(),at('b_uno','solo',-.1),.3),(sad(),at('b_uno','hormiga',.1),.25),(laugh(),at('b_una',None,d('b_una')-.55),.6),
(laugh(),at('b_fiesta',None,.1),.35),(agua(at('b_nevo','Nevó')-at('b_nevo')),at('b_nevo'),.5),(fantasma(1.2),at('b_nevo','Nevó'),.5),(ice(),at('b_nevo','congeló',-.15),.9),(chatter(),at('b_nevo','nariz'),.5),
(campana(),at('b_sofi','Coliseo',-.1),.4),(ding(),at('b_dias',None,.05),.35),(coro([57,60,64,69],2.2),at('b_dias',None,.3),.3),(rise(.5),at('b_fea',None,.1),.3),(metal(),at('b_fea','fea',-.1),.7),(pop(),at('b_fea','fea',.28),.5),(sad(),at('b_fea','fea',.3),.22),
(campana(),at('b_millon',None,.02),.5),(ding(),at('b_millon','millón',-.1),.6),(rise(.6),at('b_golpe',None,.05),.4),(w(.35),at('b_golpe','todo',-.25),.9),(boom(1.8),at('b_golpe','todo',-.05),1.2),(golpe(),at('b_golpe','todo',-.05),1.1),
(crack(),at('b_rota',None,.1),.5),(crack(),at('b_rota','fue'),.6),(boom(1.5),at('b_rota','suya',-.25),1.1),(crack(),at('b_rota','suya',-.25),1),(metal(),at('b_rota','suya',-.2),.9),(metal(),at('b_rota','suya',.3),.5),(metal(),at('b_rota','suya',.6),.3),(rugido(1.2,120),at('b_rota','suya'),.3),
(coro([62,65,69,74],2.4),at('b_suyo','Pero',-.1),.5),(ding(),at('b_suyo','ninguno'),.35),(fantasma(1.5),at('b_mina'),.4),(latido(),at('b_contesto',None,.3),.7),(latido(),at('b_contesto',None,1.1),.8),(latido(),at('b_contesto','alguien'),.9)]
E+=[(eco(tac()),t+.03,1.25) for i in('b_tac1','b_tac2','b_tac3','b_tac5') for t in veces(i)]+[(eco(tac()),at('b_mina','más',.05),1.2),(eco(tac(1,.8),2,.25,.3),at('b_tac4',None,.05),1.5)]
f=at('b_contesto')+O['b_contesto']['voice']+.12
E+=[(eco(filt(tac(1,.55),1500),4,.16,.5),f+.48*k,1.7+.5*k) for k in range(3)]+[(boom(1.1),f+.48*k,.35+.25*k) for k in range(3)]+[(boom(1.4),f+1.35,1)]
