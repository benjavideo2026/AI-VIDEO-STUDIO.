exec(open('fxcom.py').read())
def susurro(D,g=1):t=tt(D);n=rng.standard_normal(len(t));return (filt(n,[1500,5200],'band')*(.5+.5*np.sin(2*np.pi*5.1*t+2*np.sin(2*np.pi*1.3*t)))*.7+filt(n,[200,700],'band')*.5)*sobre(t,D,.3,.3)*g
b=veces('so_busco','busqué');q=at('so_gancho','menos',-.12);st=at('so_soltaron','todas',-.2);en=at('so_enorme','enorme',-.35);mi=at('so_mia','mía',-.25);lz=at('so_mano','luz',-.15);L=veces('so_ej','la')
E=[(pajaros(q-at('so_gancho')),at('so_gancho'),.35),(multitud(q-at('so_gancho')),at('so_gancho'),.15),(w(.6),q-.2,.6),(pop(),at('so_gancho','yo',-.1),.5),(susurro(.8),at('so_gancho','sombra',-.2),.4),
(susurro(d('so_dentro')),at('so_dentro'),.35),(boom(.7),at('so_dentro','dentro',-.1),.35),(w(.5),at('so_dentro'),.4),(fiesta(max(.4,L[1]-at('so_ej')),4000),at('so_ej'),.35),(boom(1.1),at('so_ej','gigante',-.1),.7),(pisada(),at('so_ej','ramiro',-.1),.8),
(multitud(d('so_ramiro')),at('so_ramiro'),.18),(pop(),at('so_ramiro','vos',-.1),.4),(pajaros(1),b[0],.3),(trueno(),b[1]-.35,.5),(lluv(max(.5,b[2]-b[1]),.5,.1),b[1]-.35,.9),(grillos(1.6),b[2]-.3,.4),(puff(),at('so_busco','vela',-.2),.4),
(toc(),at('so_cartel')+.1,1),(toc(),at('so_cartel')+.5,1),(toc(),at('so_cartel')+.9,1),(ding(),at('so_cartel','sombra',-.1),.3),
(grillos(st-at('so_soltaron')),at('so_soltaron'),.4),(crack(),st+.1,.5),(susurro(fin('so_soltaron')-st),st,1),(boom(1.3),st+.1,.7),(rumble(1.5),st,.5),(viento(d('so_quietos')),at('so_quietos'),.5),(apagon(1.2),at('so_quietos','apagada',-.2),.6),(latido(),at('so_solo'),.9),(latido(),at('so_solo')+.9,.9),(w(.4),at('so_solo','yo',-.15),.5),
(steps(d('so_sigo')),at('so_sigo'),.35),(susurro(d('so_sigo')),at('so_sigo'),.25),(campana(),at('so_sigo')+O['so_sigo']['voice']-.05,.4),(rumble(d('so_enorme')-.1),at('so_enorme'),.9),(boom(1.4),en,1),(fantasma(1.6),en,.6),(pisada(),en+.1,.8),
(rise(.6),mi-.6,.35),(boom(1),mi+.1,.5),(coro([57,60,64,69],1.5),mi,.4),(fantasma(1.4),at('so_perdon'),.35),(rumble(d('so_perdon')-.1),at('so_perdon'),.4),
(toc(),at('so_mano','mano',-.1),.7),(rise(.9),lz-.9,.45),(boom(1),lz,.5),(brillo(),lz,1),(coro([60,64,67,72],2),lz,.45),
(pajaros(d('so_vuelven')),at('so_vuelven'),.4),(multitud(1),at('so_vuelven')+O['so_vuelven']['voice']-.1,.45),(pajaros(1.5),at('so_ramiro2'),.3),(pop(),at('so_ramiro2','dónde',-.1),.5),
(w(1),at('so_final','abajo',.1),.9),(rumble(2),at('so_final','abajo',.1),.8),(susurro(2.2),at('so_final','abajo',.1),.6),(boom(1.4),at('so_final','abajo',1.5),.9),(coro([62,65,69,74],2.6),at('so_final','abajo',.9),.5)]
E+=[(aletazo(),L[1]-.1+i*.3,.6) for i in range(4)]
E+=[(pop(),at('so_vuelven')+1.05+i*.16,.25) for i in range(6)]+[(brillo(),at('so_vuelven')+1.05+i*.32,.15) for i in range(3)]
