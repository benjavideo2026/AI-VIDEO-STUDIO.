exec(open('fxcom.py').read())
R='re_';pn=at('re_rutina','piano',-.05);ig=at('re_grito','igual',-.15);cs=at('re_casco')+O['re_casco']['voice']+.02;hl=at('re_soga','cayó',.15);em=at('re_cien','empujé',-.12);oc=at('re_reloj','ocho',-.2);pr=at('re_cienveces','propósito',-.4);ar=at('re_arriba');e=ar+O['re_arriba']['voice']+.35
E=[(pajaros(d('re_gancho')),at('re_gancho'),.35),(campana(),at('re_gancho','repite',-.1),.45),(w(.7),at('re_gancho','repite',-.3),.6),(w(.5),at('re_gancho','único',-.4),.6),(boom(.7),at('re_gancho','yo',-.1),.4),
(tictac(1),at('re_rutina'),.6),(ding(),at('re_rutina','media',-.1),.35),(gallo(),at('re_rutina','gallo',-.45),.75),(steps(.9),at('re_rutina','cartero',-.3),.7),(frotar(.6),at('re_rutina','cartero',-.2),.3),(silbido(),pn-.55,.7),(piano(),pn,1.5),
(tictac(1),at('re_otra')+.3,.6),(w(.8),at('re_otra'),.7),(gallo(),at('re_otra','media',.1),.3),(silbido(),ig-.55,.7),(piano(),ig,1.4),(w(.4),at('re_grito','grité',-.15),.4),
(pop(),at('re_casco','puse',.1),.5),(ding(),at('re_casco','casco',-.1),.35),(silbido(),cs-.55,.6),(piano(),cs,1.5),(metal(),cs+.25,.5),(metal(),cs+.55,.3),
(frotar(1),at('re_soga','até'),.4),(silbido(),hl-.5,.7),(boom(1.1),hl,1.1),(metal(),hl,.9),(vidrio(),hl+.05,.8),(crack(),hl+.05,.6),
(pajaros(d('re_loco')),at('re_loco'),.25),(pop(),at('re_loco','estás',-.1),.4),(viento(d('re_nadie')),at('re_nadie'),.35),(pajaros(d('re_sofi')+d('re_manana')),at('re_sofi'),.25),(ding(),at('re_manana','mañana',-.15),.35),
(latido(),at('re_cien')+.05,1),(latido(),at('re_cien')+.55,1),(steps(1),at('re_cien','corrí',-.1),.9),(w(.5),at('re_cien','salté',-.15),.8),(boom(.6),em,.7),(w(.7),em,.8),(silbido(.5),fin('re_cien')-.38,.6),
(piano(),at('re_lado')+.12,1.7),(boom(1.2),at('re_lado')+.12,.6),(tictac(oc-at('re_reloj')),at('re_reloj'),.8),(campana(),oc,1),(campana(),oc+.9,.6),(pajaros(1.3),oc+.3,.6),(coro([60,64,67,72],2),oc,.35),
(viento(d('re_acuerdo')),at('re_acuerdo'),.25),(boom(1),at('re_acuerdo','también',-.2),.45),(latido(),at('re_acuerdo')+O['re_acuerdo']['voice']+.1,.9),(boom(1),pr,.5),(rise(.7),pr-.7,.3),
(coro([57,60,64],2.2),at('re_querer','volver',-.3),.25),(toc(),at('re_querer')+O['re_querer']['voice']+.25,.6),(multitud(at('re_arriba','hasta')-ar),ar,.4),(ding(),ar+.05,.4),(viento(2.4),at('re_arriba','miré',-.2),.4),(rumble(e-at('re_arriba','miré')+.4),at('re_arriba','miré'),.6),(silbido(.72),e-.02,.9),(piano(),e+.7,2),(tictac(1),e+1.3,.7)]
E+=[(w(.35),at('re_cienveces')+i*(pr-at('re_cienveces'))/4-.05,.5) for i in range(4)]
