exec(open('fxcom.py').read())
q=at('or_gancho','menos',-.12);g0=at('or_gancho');T7=[(70-66+i*5.6)/7.5 for i in range(4)];og=veces('or_pan','oro');hm=at('or_hora')
E=[(brillo(),g0+t,.75) for t in T7 if g0+t<q]+[(pop(),g0+t,.4) for t in T7 if g0+t<q]+[(brillo(),g0+1.5,.5)]
E+=[(multitud(q-g0),g0,.25),(w(.6),q-.15,.6),(toc(),q+.3,1),(sad(),q+.7,.35),(puff(),q+.4,.4),
(brillo(),at('or_casa','casa',-.2),.9),(boom(.8),at('or_casa','casa',-.2),.35),(brillo(),at('or_casa','auto',-.2),.9),(bip(520,.3),at('or_casa','auto',.1),.4),(brillo(),at('or_casa','inodoro',-.15),.9),(agua(1.1),at('or_casa','inodoro',.2),.8),
(w(.5),at('or_casa','cartero',-.35),.5),(w(.5),at('or_casa','ramiro',-.35),.5),(toc(),at('or_piedra','piedra',-.05),.8),(toc(),at('or_piedra','siguió',-.1),.8),(multitud(d('or_ramiro')),at('or_ramiro'),.2),(brillo(),at('or_ramiro')+O['or_ramiro']['voice']-.1,.6),
(pop(),at('or_carro','puse',-.1),.8),(boom(.6),at('or_carro','puse',0),.4),(ding(),at('or_carro','sánguches',-.1),.5),(pajaros(1.4),at('or_carro'),.3),(trueno(),at('or_nadie')+.05,.6),(lluv(d('or_nadie')+.1,.5,.25),at('or_nadie'),.9),
(campana(),hm+.25,.6),(w(.6),at('or_hora','llegó',.1),.5),(ding(),at('or_hora','comer',-.1),.4),(brillo(),at('or_manzana')+.35,.6),(metal(),at('or_manzana','rompió',-.12),1),(crack(),at('or_manzana','rompió',-.1),.6),(pop(),at('or_manzana','diente',-.1),.5),
(metal(),og[0]+.25,.5),(metal(),og[1]+.25,.5),(brillo(),og[0]-.15,.8),(brillo(),og[1]-.15,.8),(w(.5),at('or_pan','sopa',-.6),.45),(viento(d('or_hambre')),at('or_hambre'),.4),(gruñe(),at('or_hambre','hambre',-.35),.9),(gruñe(),at('or_hambre','hambre',.15),.7),
(steps(1.6),at('or_cola'),.6),(multitud(d('or_cola')),at('or_cola'),.5),(w(.8),at('or_cola','acordaron',.1),.5),(multitud(.5),at('or_precio'),.15),(pop(),at('or_precio','milo',-.1),.4),
(ding(),at('or_lingote','lingote',-.15),.5),(metal(),at('or_lingote','lingote'),.4),(boom(.7),at('or_lingote','mordisco',-.1),.4),(coro([62,65,69,74],2.4),at('or_rico','todo',-.1),.4),(boom(1.1),at('or_rico')+.05,.5),
(frotar(1.5),at('or_compra')+.2,.35),(pajaros(1.5),at('or_compra'),.25),(ding(),at('or_compra','casa',-.1),.4),(w(.4),at('or_vende')+.02,.4),(boom(.9),at('or_vende','nada',-.1),.6),(pop(),at('or_vende','sánguche',-.1),.5),
(grillos(d('or_final')),at('or_final'),.4),(viento(d('or_final')),at('or_final'),.25),(mordida(),at('or_final')+.05,.3),(gruñe(),at('or_final')+O['or_final']['voice']+.5,1.2),(sad(),at('or_final')+O['or_final']['voice']+1.25,.45)]
L=d('or_boca')/3;E+=[(mordida(),at('or_boca')+L*(i+.58),.7) for i in range(3)]+[(pop(),at('or_boca')+L*i+.1,.35) for i in range(3)]
E+=[(metal(),at('or_rico')+.1+i*.17+rng.random()*.08,.16) for i in range(14)]
