exec(open('fxterror.py').read())
E=[(tubo(DUR-.2,.7),.05,.45),(zumb(DUR-.3),.1,.35)]
def corte(t,g=1):return [(estat(.16),t,.9*g),(clac(),t,.35*g)]
q=at('ca_abre','y');E+=corte(.1)+corte(.12+(q-.22)*.62,1.2)+[(boom(1.2),.14,.7),(cuerda(1.5),q-.1,.3)]+corte(at('ca_abre','ahí',-.15))+[(latido(),V_('ca_abre')+.05,1)]
E+=[(viento(1.9),at('ca_pagan'),.5),(bip((72,)),at('ca_pagan','nunca'),.2)]
for s in('ca_uno','ca_tres'):E+=corte(at(s))+corte(veces(s,'cámara')[1]-.08)
E+=[(susto(),at('ca_jefe')+.05,.45),(vibra(),at('ca_jefe','llamé',.1),.7),(notif(),at('ca_jefe','se',-.12),.8),(notif(),at('ca_jefe','se',.53),.6),(laugh(),at('ca_jefe','rió',.1),.1)]
q=at('ca_dos','estaba',-.22);v=at('ca_dos','dos',-.1);E+=corte(q,1.2)+corte(v+.35)+corte(v+.7,1.3)+[(boom(1.2),q,.9),(latido(),v+.5,1.2)]
c=at('ca_llave');E+=[(steps(1),c,.7),(agitado(1.5),c,.4),(puerta(),at('ca_llave','cerré',-.25),.55),(cerrojo(),V_('ca_llave')-.05,1.5)]
c=at('ca_puerta');q=at('ca_puerta','del',-.1);v=V_('ca_puerta');E+=corte(c)+corte(c+(q-c)*.55,1.2)+[(pasos(q-c+.3,.52,.9),c,.8),(cuerda(1.6),q,.4)]+[(nudillo(),v+k,1.5) for k in(.12,.42,.62)]+[(metal(),v+.1,.3)]
c=at('ca_ninguna');E+=corte(at('ca_ninguna','no',-.1))+[(latido(),c+1,1),(latido(),V_('ca_ninguna')+.15,1.1),(agitado(2),c+.5,.3)]
c=at('ca_falta');E+=[(estat(d('ca_falta')-(at('ca_falta','la')-c),.5),at('ca_falta','la',-.1),.45),(cuerda(1.7),V_('ca_falta')-.5,.65),(latido(),V_('ca_falta')+.2,1.2),(latido(),V_('ca_falta')+.8,1.3)]
q=at('ca_atras','atrás',-.3);E+=corte(at('ca_atras'))+corte(q,1.3)+[(susto(),q,1),(boom(1.4),q,.9),(latido(),q+1.2,1.2)]
E+=[(w(.5),at('ca_vuelta')+.1,1),(latido(),at('ca_vuelta','nadie'),1)]
E+=corte(at('ca_senas','seguía',-.1))+corte(at('ca_senas','y',-.1),.8)+[(susurro(1.2),at('ca_senas','y'),.5),(cuerda(1.4),at('ca_senas','seguía'),.3)]
E+=[(latido(),at('ca_aviso')+.8,.9),(boom(1.1),at('ca_aviso','me',-.1),.5)]+corte(at('ca_aviso','me',-.1),.8)
c=at('ca_fin');v=V_('ca_fin');e=c+d('ca_fin')-.55;E+=corte(c)+[(chirr(.9,210),v+.5,.7),(crujir(.9,.5),v+.7,.7),(bip((96,),.05),v+.95,.35),(bip((96,),.05),v+1.4,.35),(cuerda(1.1),v+1,.7),(susto(),v+2.3,1.1),(susurro(1.3),v+2.2,1),(rugido(1.2,48),v+2.5,.6),(apagon(.5),e,1),(boom(1.4),e+.1,1)]
