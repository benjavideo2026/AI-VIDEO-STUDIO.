exec(open('fxcom.py').read())
P=veces('po_pala','plin');q=at('po_gancho','menos',-.12);lz=at('po_corte','luz',-.2);gp=at('po_golpe','plin',-.03);ps=at('po_golpe','piso',-.2);nm=at('po_nombre','mi',-.15);fv=fin('po_final')-2.9+.1
E=[(fiesta(q-at('po_gancho')),at('po_gancho'),.45),(multitud(q-at('po_gancho')),at('po_gancho'),.35),(w(.6),q-.2,.6),(viento(1.4),q,.3),(pop(),at('po_gancho','yo',-.1),.5),
(fiesta(d('po_fiestas')),at('po_fiestas'),.3),(multitud(d('po_fiestas')),at('po_fiestas'),.3),(puff(),at('po_fiestas','lunes',-.1),.5),(cluck(),at('po_fiestas','perro',-.1),.35),(w(.5),at('po_fiestas','terminó',-.3),.5),(puff(),at('po_fiestas')+O['po_fiestas']['voice']-.3,.5),
(fiesta(d('po_ramiro'),1400),at('po_ramiro'),.3),(pop(),at('po_ramiro','topo',-.1),.4),(plin(.8),at('po_algo')+.05,.4),(latido(),at('po_algo','abajo',-.1),1),(latido(),at('po_algo','abajo',.55),1),(rumble(1),at('po_algo','abajo',0),.35),
(w(.5),at('po_dias')-.1,.6),(w(.5),at('po_dias','día',0)+.5,.4),(w(.5),at('po_dias','cien',-.4),.6),(w(.5),at('po_dias','trescientos',-.4),.7),(boom(.9),at('po_dias','trescientos',-.1),.55),
(multitud(d('po_burla')),at('po_burla'),.35),(puff(),at('po_burla','papel',-.1),.9),(toc(),at('po_burla','cartel',-.15),1.1),(grillos(d('po_sofi')),at('po_sofi'),.35),
(fiesta(1.3,300),at('po_oreja')+O['po_oreja']['voice']-.25,1.1),(latido(),at('po_oreja','oreja',-.1),.8),(fiesta(max(.3,lz-at('po_corte')),3000),at('po_corte'),.3),(apagon(),lz,.9),(multitud(1),lz+.5,.3),(grillos(1.5),lz+1.1,.4),
(coro([60,64,67],1.8),at('po_luz','única',-.1),.25),(rise(.9),at('po_luz','mi',-.6),.3),(plin(),gp,.8),(crack(),ps-.15,.9),(boom(1.3),ps,.9),(tierra(),ps+.1,1),
(viento(d('po_cae')),at('po_cae'),.9),(silbido(d('po_cae')-.2),at('po_cae')+.1,.3),(boom(.8),fin('po_cae')-.1,.7),(fiesta(d('po_abajo'),5000),at('po_abajo'),.6),(multitud(d('po_abajo')),at('po_abajo'),.35),(w(.7),at('po_abajo','otra',-.3),.5),
(fiesta(d('po_nombre')),at('po_nombre'),.45),(boom(.9),nm,.6),(multitud(1.6),nm,.55),(brillo(),nm+.05,.6),(rise(.7),nm-.7,.3),(pisada(),at('po_topo')+.05,.6),(fiesta(d('po_topo'),700),at('po_topo'),.3),(boom(1.1),at('po_topo','año',-.1),.45),
(fiesta(.9,900),at('po_final'),.35),(w(.6),at('po_final','alguien',-.3),.5),(sad(),fv+1.5,.25)]
E+=[(plin(),x-.03,.75) for x in P]+[(tierra(),x+.18,.5) for x in P]
E+=[(plin(.8),x-.02,.5) for x in veces('po_cae')[1:1]]
E+=[(plin(),at('po_final','cavar',-.1)+k*.62,.55) for k in range(5)]+[(tierra(),at('po_final','cavar',.15)+k*.62,.45) for k in range(5)]
