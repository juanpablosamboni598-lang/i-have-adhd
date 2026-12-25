CUENTA=((52,.2,.75,.62),(52,.5,.75,.62),(52,.8,.75,.62))
s_=lambda t,i,tam=80,c=BL:(t,T(i),'S',tam,c)
b_=lambda t,i,tam=74,c=BL:(t,T(i),'P',tam,c)
def frase(a,b,bold=(),azul=(),tam=80,c=BL):
    """Palabras a..b de la voz en una línea: serif fina; «bold» en negrita; «azul» en negrita y color."""
    return [(W[i][0] if i!=96 else 'Reman días',T(i),'P' if i in bold or i in azul else 'S',tam*(.92 if i in bold or i in azul else 1.08),AZ if i in azul else c) for i in range(a,b+1)]
# 1 gancho
fo(0,T(4),[foto(110,.42,.5,1,z=(1.14,1.0),d=1.7,cy=.40)])
bloque([[('28',0,'P',330,AZ)],[('hombres',0,'S',120,BL)]],T(2),.62)
bloque([[s_('quedaron',2,92)],[b_('atrapados',3,130)]],T(4),.64)
toma(T(4),T(9),147533,4,.6,1,1.6,z=(1.0,1.12),fx=[FL],lum=-.06)
bloque([[s_('en el',4,92),s_('fin',6,150)],[s_('del',7,92),b_('mundo',8,150)]],T(9),.5,ali=[-40,10])
fo(T(9),T(14),[foto(27,.5,.5,1,oscura,z=(1.0,1.1),d=1.7)]); bloque([[s_('y nadie sabía',9,86)],[b_('dónde estaban.',12,86)]],T(14),.5)
# 2 1915
fo(T(14),T(16),[carta(39,.8,.5,.35,.8,.32,.35,.36,-7,.13),carta(41,1.25,.5,.5,1,.66,.31,.46,5,.42),carta(82,1.25,.5,.5,1,.37,.70,.48,4,.72),carta(55,1.25,.5,.5,1,.66,.72,.42,-6,1.0)],fondo=(255,255,255),fx=[FL])
bloque([[('1915',T(15),'P',250,NG)]],T(16),.515,sombra=None)
fo(T(16),T(18),[foto(107,.5,.5,1,z=(1.0,1.08),d=.8)],fx=[GO]); bloque([[s_('Su',16,86),b_('barco,',17)]],T(18),.70)
fo(T(18),T(20),[foto(97,.5,.4,.9,z=(1.18,1.0),d=.9)],fx=[FL]); bloque([[s_('el',18,90)],[b_('ENDURANCE',19,150,AZ)]],T(20),.5)
mapa(T(20),T(29),'mundo'); bloque([frase(20,22,(22,))],T(23),.21); bloque([frase(23,25)],T(26),.21); bloque([frase(26,28,(),(28,))],T(29),.21)
# 3 el hielo se cierra
toma(T(29),T(35),112643,9,.5,.8,1.4,z=(1.0,1.1),fx=[BA],lum=-.05); bloque([frase(29,32,(32,))],T(33),.5); bloque([frase(33,34,(34,))],T(35),.5)
def cierre(d): return [rect([[0,-.02,'hold'],[d,-.02,'in'],[d+.62,.232]],.5,.54,1.1,(236,242,247),rot=3),rect([[0,1.02,'hold'],[d,1.02,'in'],[d+.62,.768]],.5,.54,1.1,(236,242,247),rot=3)]
c0=T(39)-T(35); toma(T(35),T(41),150938,3,.5,.75,1,z=(1.0,1.35),fx=[NEG],lum=-.1,sat=.5,extra=cierre(c0))
bloque([frase(35,37,(37,))],T(38),.5); bloque([[s_('empieza a',38,92)],[('CERRARSE',T(40),'P',128,NG)]],T(41),.5,sombra=None)
# 4 cruje, se parte, se hunde
tr=lambda a,n=14:[[round(i*.045,3),a+(.006 if i%2 else -.006)*(1-i/n),'lin'] for i in range(n+1)]
fo(T(41),T(44),[{**foto(96,.5,.45,.9,z=(1.06,1.16),d=1.1),'x':tr(.5)}]); bloque([frase(41,43,(43,))],T(44),.70)
d=T(47)-T(44); 
Q=Image.open(foto(110,.42,.5,1,cy=.45,sub=0)['src']).resize((1080,1920),Image.LANCZOS)
for n_,bx in (('iz',(0,0,540,1920)),('de',(540,0,1080,1920))): Q.crop(bx).save(f'{TMP}/mitad_{n_}.png')
fo(T(44),T(48)+.55,[{'tipo':'imagen','src':f'{TMP}/mitad_iz.png','ancho':.5,'x':[[0,.25,'hold'],[d,.25,'out'],[d+.45,.17]],'y':[[0,.5,'hold'],[d,.5,'out'],[d+.45,.47]],'rot':[[0,0,'hold'],[d,0,'out'],[d+.45,-3]]},
  {'tipo':'imagen','src':f'{TMP}/mitad_de.png','ancho':.5,'x':[[0,.75,'hold'],[d,.75,'out'],[d+.45,.83]],'y':[[0,.5,'hold'],[d,.5,'out'],[d+.45,.53]],'rot':[[0,0,'hold'],[d,0,'out'],[d+.45,3]]}],fondo=(235,241,247),fx=[FL])
bloque([frase(44,45)],T(46),.5); bloque([[s_('se',46,92)],[b_('PARTE',47,190)]],T(48)+.55,.5)
fo(T(48)+.55,T(51),[{**foto(37,.5,.5,1,oscura,z=(1.0,1.1),d=.8),'y':[[0,.5,'in'],[.75,.62]],'opacidad':[[0,1,'in'],[.72,.12]]}]); bloque([[('Y se',T(48)+.55,'S',92,BL),b_('hunde.',50,104)]],T(51),.5)
# 5 sin
for a,b_ix,k in ((51,53,74),(53,56,38),(56,61,72)): fo(T(a),T(b_ix),[foto(k,.5,.5,1,oscura,z=(1.0,1.07),d=1.4)],fx=[GO] if a==51 else [BA])
b1=lambda t,i,c=BL,tam=60:(t,T(i),'P',tam,c)
Y0=.40
bloque([[b1('Sin',51,RO,84),s_('barco.',52,96)],[b1('Sin',53,RO,84),s_('comida suficiente.',54,96)],[b1('Sin',56,RO,84),s_('forma de pedir ayuda.',57,96)]],T(61),.46,inter=1.35)
# 6 Shackleton
SH=silueta(limpia(2),'sh2'); 
def recorte():
    """Recorte con borde firme: sin huecos, sin el resto de fondo junto a la oreja y cortado por la cintura."""
    from scipy import ndimage as nd
    m=Image.open(SH);a=np.asarray(m.getchannel('A'));b=nd.binary_fill_holes(nd.binary_closing(a>110,iterations=6));q=1180/626
    g=Image.fromarray((b*255).astype(np.uint8));ImageDraw.Draw(g).polygon([(int(x*q),int(y*q)) for x,y in ((150,60),(212,60),(209,96),(196,100),(189,112),(188,150),(194,170),(205,182),(170,200),(150,180))],fill=0)
    g=g.filter(ImageFilter.GaussianBlur(2.6));c=np.asarray(frio(m.convert('RGB')));h=950
    Image.fromarray(np.dstack([c,np.asarray(g)])[:h]).save(f'{TMP}/sh2f.png')
recorte()
cuerpo=lambda z0,z1,d,y=.705,a=1.34:{'tipo':'imagen','src':f'{TMP}/sh2f.png','ancho':a,'x':.5,'y':y,'escala':[[0,z0,'out'],[d,z1]]}
def letras(d,i):
    from PIL import ImageFont
    f=ImageFont.truetype(E.FU['P'],100);f=ImageFont.truetype(E.FU['P'],int(100*1640/f.getlength('SHACKLETON')));d.text((1080,1920),'SHACKLETON',font=f,fill=AZ+(255,),anchor='mm')
fo(T(61),T(65),[cuerpo(1.0,1.03,.8)],fondo=(226,231,236),fx=[FL]); bloque([[('Su jefe',T(61),'S',84,NG),('se llama',T(63),'S',84,NG)]],T(65),.30,sombra=None)
fo(T(65),T(67),[{**capa('letras2',letras),'x':.5,'y':[[0,.43,'out'],[.35,.375]],'d0':T(66)-T(65),'opacidad':[[0,0],[.1,1]]},cuerpo(1.0,1.05,1.4)],fondo=(226,231,236)); bloque([[('Ernest',T(65),'S',110,NG)]],T(67),.30,sombra=None)
fo(T(67),T(75),[foto(3,.5,.27,.52,z=(1.0,1.12),d=1.9,cy=.42),{**capa('esq',esquinas(330,420,750,1080)),'x':.5,'y':.5,'escala':[[0,1.25,'out'],[.25,1]],'opacidad':[[0,0],[.12,.9]]}],fx=[BA])
bloque([frase(67,70)],T(71),.655); bloque([frase(71,74,(),(73,74))],T(75),.655)
fo(T(75),T(78),[],fondo=(255,255,255),fx=[FL]); bloque([[('volver con',T(75),'S',120,NG)],[('TODOS.',T(77),'P',210,NG)]],T(78),.5,sombra=None)
# 7 el hielo
fo(T(78),T(81),[foto(29,.4,.6,1,z=(1.0,1.08),d=.8,a=1.15)]); bloque([[s_('Viven',78,80)],[('5 meses',T(79),'P',150,AZ)]],T(81),.70)
fo(T(81),T(84),[foto(19,.5,.5,1,z=(1.1,1.0),d=1.0)],fx=[GO]); bloque([frase(81,83,(83,))],T(84),.70)
toma(T(84),T(87),147533,14,.4,.9,1.6,lum=-.08); bloque([[s_('hasta que',84,86)]],T(86),.5)
fo(T(87),T(91),[foto(24,.5,.5,1,z=(1.25,1.05),d=1.2)],fx=[NEG,GO]); bloque([[s_('se',86,84),b_('ROMPE',87,150)]],T(88),.5); bloque([frase(88,90,(90,))],T(91),.5)
fo(T(91),T(96),[foto(77,.5,.5,1,oscura,z=(1,1.05),d=1.3),carta(60,1.35,.5,.5,1,.36,.27,.50,-6,.10),carta(93,1.45,.5,.5,1,.63,.44,.52,5,.35),carta(19,1.45,.5,.5,1,.40,.63,.52,-4,T(94)-T(91))],fx=[FL])
bloque([[s_('Se suben a',91,84),('3',T(94),'P',110,AZ),b_('botes.',95,80)]],T(96),.755)
toma(T(96),T(98),71122,3,.5,.8,1.3,fx=[BA],lum=-.02); bloque([frase(96,97,(97,))],T(98),.5)
toma(T(98),T(100),200244,2,.5,.85,1.5,lum=-.04); bloque([frase(98,99,(99,))],T(100),.5)
fo(T(100),T(105),[foto(76,.75,.6,1,z=(1.0,1.1),d=1.1,a=1.2)],fx=[FL]); bloque([frase(100,102)],T(103),.70); bloque([frase(103,104,(),(104,))],T(105),.70)
fo(T(105),T(110),[foto(64,.5,.5,1,z=(1.12,1.0),d=1.3)]); bloque([frase(105,107)],T(108),.70); bloque([frase(108,109,(109,))],T(110),.70)
toma(T(110),T(115),222008,8,.6,1,2.2,lum=-.12); bloque([frase(110,112)],T(113),.5); bloque([frase(113,114,(114,))],T(115),.5)
# 8 nadie va a venir
fo(T(115),T(119)+.72,[foto(3,.5,.25,.42,oscura,z=(1.0,1.16),d=1.8)]); bloque([frase(115,116)],T(117),.66); bloque([frase(117,118)],T(119),.66); bloque([[s_('lo',118,86),b_('entiende:',119,86)]],T(119)+.72,.66)
fo(T(119)+.72,T(120),[]) 
fo(T(120),T(124),[],fx=[GO]); bloque([[b_('NADIE',120,230)],[s_('va a',121,130),s_('venir.',123,130)]],T(124),.48)
# 9 el bote
fo(T(124),T(130),[foto(102,.45,.5,1,z=(1.0,1.1),d=1.5,cy=.42)],fx=[BA])
bloque([frase(124,127)],T(128),.72); bloque([[('5',T(128),'P',120,AZ),b_('hombres,',129,84)]],T(130),.72)
def medida(d,i): d.line([(420,2160),(1740,2160)],fill=AZ+(255,),width=14);[d.line([(x,2110),(x,2210)],fill=AZ+(255,),width=14) for x in (420,1740)]
fo(T(130),T(135),[foto(60,.55,.5,1,z=(1.0,1.1),d=1.4,a=1.35),{**capa('medida',medida),'x':.5,'y':.5,'d0':T(133)-T(130),'ex':[[0,.05,'out'],[.35,1]]}],fx=[GO])
bloque([frase(130,131,(131,))],T(132),.70); bloque([[s_('de',132,90),('7',T(133),'P',170,AZ),b_('metros',134,100)]],T(135),.70)
mapa(T(135),T(141),'ruta'); bloque([[s_('y el peor',135,86),b_('mar',138,86)]],T(139),.22); bloque([[s_('del',139,86),b_('planeta.',140,86)]],T(141),.22)
toma(T(141),T(144),200244,8,.5,.8,1.7,z=(1.0,1.15),fx=[NEG],lum=-.02); bloque([[('16',T(141),'P',330,AZ)],[s_('días',142,120),s_('de',143,120)]],T(144),.47)
fo(T(144),T(146),[{**foto(56,.45,.5,1,z=(1.1,1.2),d=1.0),'rot':[[0,-3,'ease'],[.5,3,'ease'],[1.1,-2]]}],fx=[FL]); bloque([[s_('olas',144,120)],[b_('GIGANTES.',145,120)]],T(146),.70)
toma(T(146),T(149),53906,8,.7,.9,1.3,fx=[FL],lum=-.02); bloque([[s_('Y lo',146,90),b_('logran.',148,90)]],T(149),.5)
fo(T(149),T(151),[foto(26,.5,.5,1,z=(1.0,1.1),d=.8)]); bloque([[s_('Ven',149,90),b_('tierra.',150,90,AZ)]],T(151),.70)
# 10 lado equivocado
mapa(T(151),T(162),'isla',fx=[NEG]); bloque([[s_('Pero están en el',151,86)]],T(155),.24); bloque([[b_('lado equivocado.',155,70,RO)]],T(157),.24); bloque([[s_('La ayuda está',157,86),b_('detrás',160,80)]],T(161)+.08,.24)
toma(T(161)+.08,T(164),220944,6,.5,1,1.5,z=(1.0,1.1),fx=[BA],lum=-.1); bloque([[('de unas',T(161)+.09,'S',84,BL)],[b_('montañas',163,110)]],T(164),.5)
fo(T(164),T(169),[foto(90,.5,.5,1,z=(1.0,1.12),d=1.7)]); bloque([[s_('que nadie había cruzado',164,86)]],T(168),.70); bloque([[b_('JAMÁS.',168,150)]],T(169),.70)
toma(T(169),T(172),234081,4,.5,1,2.4,z=(1.0,1.12),fx=[BA],lum=-.12); bloque([frase(169,171)],T(172),.5)
toma(T(172),T(174),173689,8,.35,.8,2.0,z=(1.15,1.0),fx=[GO],lum=-.12); bloque([[('36',T(172),'P',330,AZ)],[s_('horas.',173,130)]],T(174),.47)
fo(T(174),T(179),[foto(69,.5,.5,1,z=(1.1,1.0),d=1.4)]); bloque([[s_('Con',174,86),b_('tornillos',175,86)]],T(176),.70); bloque([[s_('en las',176,86),b_('botas.',178,86)]],T(179),.70)
# 11 a salvo
fo(T(179),T(184),[cuerpo(1.0,1.05,1.5)],fondo=(255,255,255),fx=[FL]); bloque([[('Shackleton',T(179),'S',84,NG),('ya está',T(180),'S',84,NG)],[('a salvo.',T(182),'P',100,NG)]],T(184),.30,sombra=None)
fo(T(184),T(187),[],fondo=(255,255,255)); bloque([[('Podía parar ahí.',T(184),'S',96,NG)]],T(187),.5,sombra=None)
fo(T(187),T(191),[foto(103,.5,.5,1,z=(1.0,1.08),d=.6)],fx=[NEG]); bloque([[s_('Pero en la',187,86),b_('isla',190,86)]],T(191),.70)
fo(T(191),T(195),[foto(62,.5,.5,1,z=(1.1,1.0),d=2.0,a=1.25,cy=.38)]); bloque([[s_('quedan',191,90)],[('22',T(192),'P',300,AZ)],[b_('hombres',193,90)]],T(194),.64); bloque([[b_('esperándolo.',194,96)]],T(195),.64)
toma(T(195),T(198),260435,4,.5,.9,1.5,fx=[FL],lum=-.14); bloque([[s_('Sale a',195,90)],[b_('buscarlos.',197,100)]],T(198),.5)
# 12 intentos
def intento(n,t0,t1,x):                                        # contador: 4 casillas, tachadas en rojo
    for j in range(4):
        X=.5+(j-1.5)*.13
        D.linea([(str(j+1),'P',BL if j<=n else (120,130,140))],62,t0,t1,X,.70,tr=0,sombra=.7,entra=0)
        if j<n or (j==n and x): D.linea([('×','p',RO)],150,t0 if j<n else x,t1,X,.697,tr=0,entra=.05 if j==n else 0,z=520)
toma(T(198),T(202),213351,1,.4,.9,1.2,fx=[GO],lum=-.08); bloque([[s_('El hielo',198,90)],[b_('lo detiene.',200,100)]],T(202),.5); intento(0,T(198),T(202),T(201)+.15)
toma(T(202),T(206),213424,3,.35,.9,1,fx=[BA],lum=-.12); bloque([[s_('Lo intenta',202,90)],[b_('otra vez.',204,100)]],T(206),.5); intento(1,T(202),T(206),0)
fo(T(206),T(207),[]); bloque([[b_('Nada.',206,150)]],T(207),.5); intento(1,T(206),T(207),T(206)+.05)
toma(T(207),T(209),201766,3,.3,.9,1.6,fx=[BA],lum=-.16); bloque([[b_('Otra vez.',207,110)]],T(209),.5); intento(2,T(207),T(209),0)
fo(T(209),T(210),[]); bloque([[b_('Nada.',209,190)]],T(210),.5); intento(2,T(209),T(210),T(209)+.05)
fo(T(210),T(213),[foto(101,.5,.5,1,z=(1.0,1.1),d=1.1)],fx=[FL]); bloque([[s_('Al',210,90),b_('cuarto',211,90,AZ),s_('intento,',212,90)]],T(213),.60); intento(3,T(210),T(213),0)
def niebla(t): return {'opacidad':[[0,1,'hold'],[t,1,'ease'],[t+.75,0]]}
toma(T(213),T(217),34608,5,.45,1,2.0,lum=.04,sat=.05,extra=[]); bloque([[('la niebla',T(213),'S',100,BL)],[('se abre',T(215),'P',110,BL)]],T(217),.5)
fo(T(217),T(221),[foto(18,.5,.5,1,z=(1.0,1.12),d=1.0)],fx=[FL]); bloque([[s_('y ve la',217,90),b_('isla.',220,96,AZ)]],T(221),.70)
# 13 contar
bino={**capa('bino',binocular),'x':.5,'y':[[0,.5,'ease'],[.8,.508,'ease'],[1.6,.5]],'ancho':1.06}
fo(T(221),T(228),[foto(104,.45,.6,1,z=(1.0,1.12),d=1.7,cy=.45),dict(bino)]); bloque([[s_('Empieza a',221,86),b_('contar',223,86)]],T(224),.715); bloque([[s_('hombres en la orilla.',224,86)]],T(228),.715)
for (i,j,n_),(k_,x_,y_,h_) in zip(((228,229,'20'),(229,230,'21'),(230,231,'22')),CUENTA):
    t1=T(j) if j<231 else T(231)-.5
    fo(T(i),t1,[foto(k_,x_,y_,h_,z=(1.0,1.1),d=1.0),dict(bino)],fx=[GO]); bloque([[(n_,T(i),'P',300,AZ if n_=='22' else BL)]],t1,.68)
fo(T(231)-.5,T(231),[])
fo(T(231),T(233),[foto(52,.45,.62,1,z=(1.3,1.0),d=1.1,a=1.0,cy=.40)],fx=[FL,GO]); bloque([[s_('Están',231,130)],[b_('TODOS.',232,200,AZ)]],T(233),.66)
# 14 cierre
fo(T(233),T(238),[foto(0 if 0 else 43,.5,.5,1,z=(1.0,1.08),d=1.6)] if 0 else [foto(1000,.5,.5,1,z=(1.0,1.06),d=1.6,a=1.3,cy=.40)]); bloque([[('28',T(233),'P',300,BL)],[s_('salieron en ese barco.',234,84)]],T(238),.70)
fo(T(238),T(240),[foto(84,.6,.5,1,z=(1.0,1.1),d=1.4,cy=.40)],fx=[FL]); bloque([[('28',T(238),'P',300,AZ)],[b_('volvieron.',239,100)]],T(240),.64)
fo(T(240),T(244),[]); bloque([[s_('Nadie vino',240,100)],[s_('a salvarlos.',242,100)]],T(244),.5)
fo(T(244),T(248),[cuerpo(1.0,1.05,.9)],fondo=(226,231,236),fx=[FL]); bloque([[('Tuvo que ir',T(244),'S',100,NG),('él.',T(247),'P',110,NG)]],T(248),.31,sombra=None)
toma(T(248),82.6,335053,3,.5,1,1,z=(1.0,1.06),lum=-.3,sat=0.); bloque([[s_('¿Qué',248,96),b_('historia',249,90)],[s_('te cuento después?',250,84)]],82.6,.42)
# marca y sonido
CL=[(T(14),T(16)),(T(61),T(67)),(T(75),T(78)),(T(179),T(187)),(T(244),T(248))]; p=0
for a,b in CL+[(82.6,82.6)]:
    if a>p: marca(p,a)
    if b>a: marca(a,b,True)
    p=b
X=D.sfx
for t,g in ((0,.7),(T(48)+.55,.9),(T(66),.5),(T(77),.4),(T(120),1.0),(T(141),.6),(T(172),.5),(T(206),.7),(T(209),.8),(T(231),.95),(T(238),.4)): X.append(('golpe',t,g))
for t in (T(4),T(16),T(29),T(67),T(91),T(96),T(110),T(124),T(146),T(161),T(169),T(195),T(202),T(207),T(217)): X.append(('aire',t-.08,.28))
for t in (T(14)+.13,T(14)+.42,T(14)+.72,T(14)+1.0,T(91)+.1,T(91)+.35,T(94)): X.append(('papel',t,.35))
for t in (T(198)+.4,T(228),T(229),T(230)): X.append(('tecla',t,.4))
MUS={'file':f'{AQ}/musica.wav','vol':1.0,'duck':.42,'fade':.05,'segs':[[0,82.6,0]],'sube':[[T(231),T(233),1.35],[81.0,82.6,1.6]]}
X+= [('viento',0,.16),('crujido',T(41)-.05,.55),('crujido',T(44),.70),('crujido',T(47),.6),('crujido',T(87),.5)]
