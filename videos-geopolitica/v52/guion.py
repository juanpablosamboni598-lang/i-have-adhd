"""v52 · ¿Qué pasaría si tu CRUSH te diera 12 REGALOS SECRETOS antes de Navidad? 🎁 — primer video largo con el estilo
nuevo (motor `remotion/src/nuevo/videoN4.jsx`, ficha `STYLE_GUIDE.md` + `estilo-nuevo/FICHA_ESTILO_REFERENCIA.md`).
Tema aprobado por el dueño el 19 dic 2026 ("Dale, hazlo con ese tema"). Mismo nicho que la referencia de Navidad.
Reglas del 13 dic (ANALISIS-VIRALES.md):
- Frase 1 = escena en presente con algo en juego: 11:58 p. m. del 24, regalo 12 en la mano, todo el pueblo mirando.
- Pago de la miniatura antes de 0:40 (regalo en el casillero + Sofía sonriendo de lado). El único salto atrás
  ("todo empezó con una caja roja") va antes del pago, pero es de 1 frase y el pago llega en los 20 s siguientes.
- Hoja de ruta con número y plazo antes de 1:20: 12 regalos, uno por día; el 12 se abre el 24 a medianoche en el árbol
  de la plaza, frente a todo el pueblo.
- Escala: casillero → todo el colegio (#ElDelCasillero7) → el pueblo entero en la plaza. Ridículo público: Bruno dice
  que los regalos son suyos, una broma para humillarte.
- 10 decorados (plaza, pasillo, patio y cafetería en el primer minuto); máx. 5 planos seguidos por decorado; un `gp` por escena; objetos y notas.
- Siembra y pago (3): la punta que le falta a la estrella del broche de Sofía (regalo 3 = una puntita dorada), las
  notas con un corazón en lugar del punto de la "i" (Bruno no lo puede copiar) y el globo de nieve que Xeno arma cada
  noche y siempre se le rompe (es su regalo para ella al final).
- Giro: el regalo 12 es una caja vacía con la nota "Ahora te toca a ti". Parte 2: aparece un regalo 1 de 12 para Mateo.
Con buen gusto: son adolescentes; nada sexual.
Datos (verificados):
- Gino y Flynn (2011), Journal of Experimental Social Psychology 47: quien recibe valora más el regalo que pidió de lo que
  cree quien regala.
- Dunn, Aknin y Norton (2008), Science 319: gastar en otros sube más la felicidad que gastar en uno mismo.

Formato de cada línea: (quién, texto, plano). Quién: N narrador (Marco), X Xeno, S Sofía, MT Mateo, K Bruno.
Plano: 'decorado tipo | personajes | extras'. Tipos: gp (general), pm (medio), pp (primer plano), dos (dos personajes),
obj (objeto en vacío). Personajes: 'X:exp@x!pose'. Extras separados por ';': rot=, kw=, etq=TEXTO>quien, num=N,
obj=, nota=, fx=, lista=N:texto, cartel=.
"""
import json, os

L = [
 # --- 0:00 gancho en presente (plaza, 24 dic) ---
 ('N', 'Son las once y cincuenta y ocho de la noche del veinticuatro. Tienes en las manos el regalo número doce.', 'plaza gp | X:nervioso@.5!celu | rot=PLAZA DEL PUEBLO · 24 DIC · 11:58 P. M.; num=12; fx=nieve'),
 ('N', 'Y todo el pueblo te está mirando.', 'plaza pm | X:sorprendido@.5 | fx=gente; kw=¡TODO EL PUEBLO!'),
 ('K', '¡Ábrelo! ¡Que lo abra!', 'plaza pm | K:picaro@.5!senala | etq=BRUNO>K'),
 ('N', 'Si dentro está lo que crees, mañana eres el chico más feliz del mundo. Si no, eres el chiste del colegio para siempre.', 'plaza dos | X:nervioso@.38 K:picaro@.66 | cartel=EL CHISTE DEL COLEGIO'),
 ('N', 'Y todo empezó con una caja roja en tu casillero.', 'pasillo obj | | obj=regalo; num=1'),
 # --- pago de la miniatura (~0:20) ---
 ('N', 'Lunes, siete de la mañana. Abres el casillero siete y ahí está: un regalo con tu nombre. Sin remitente.', 'pasillo gp | X:sorprendido@.45 | rot=PASILLO · 13 DIC · 7:02 A. M.; num=1'),
 ('N', 'Adentro, una galleta de jengibre y una nota.', 'pasillo obj | | nota=Regalo 1 de 12. Adivina quién soy ♥'),
 ('X', '¿Doce? ¿Doce regalos? ¿Para mí?', 'pasillo pp | X:sorprendido@.5 | kw=¿12?'),
 ('N', 'Al fondo del pasillo, Sofía cierra su casillero, te mira… y sonríe de lado.', 'pasillo pm | S:sonrisa@.5 | etq=TU CRUSH>S; fx=corazones'),
 ('N', 'Tu corazón hace algo que no debería hacer un corazón.', 'pasillo pp | X:enamorado@.5 | fx=corazones'),
 # --- regla y hoja de ruta (antes de 1:20) ---
 ('N', 'La regla está en la nota: un regalo por día, doce en total. El último se abre el veinticuatro a medianoche, en el árbol de la plaza.', 'pasillo obj | | lista=1:Un regalo por día; lista=2:El 12, el 24 a medianoche'),
 ('N', 'Frente a todo el pueblo. Once días. Once pistas. Y una sola pregunta: ¿es ella?', 'plaza gp | | fx=nieve; kw=¿ES ELLA?'),
 ('MT', 'Hermano, si es Sofía, yo me caso con la galleta de la emoción.', 'patio dos | MT:feliz@.4!arriba X:avergonzado@.64 | etq=MATEO>MT; rot=PATIO · 13 DIC · 7:10 A. M.; fx=nieve'),
 ('X', 'Mateo, baja la voz. Nadie puede saberlo.', 'patio pp | X:nervioso@.5!cara'),
 ('N', 'Spoiler: a la hora del almuerzo, lo sabía todo el colegio.', 'cafe gp | X:sorprendido@.35 MT:nervioso@.6 | rot=CAFETERÍA · 12:30 P. M.; fx=gente; cartel=#ElDelCasillero7'),
 # --- regalo 2: la cafetería ---
 ('N', 'Martes. Regalo dos: un gorro tejido, verde, del color exacto de tu buzo.', 'cafe obj | | num=2; obj=gorro'),
 ('N', 'Quien sea, se fijó en ti. Mucho.', 'cafe pp | X:enamorado@.5 | fx=corazones'),
 ('K', 'Qué tierno. El perdedor del casillero tiene admiradora secreta.', 'cafe pm | K:picaro@.5!cadera | etq=BRUNO>K'),
 ('N', 'Bruno. El que una vez te escondió la mochila en el techo del gimnasio. En la primera semana. Dos veces.', 'cafe dos | K:picaro@.62 X:enojado@.36'),
 ('S', 'A mí me parece bonito que alguien regale cosas así.', 'cafe pm | S:sonrisa@.5'),
 ('N', 'Lo dijo mirándote. ¿O mirando la ventana detrás de ti? Nunca lo sabrás.', 'cafe pp | X:nervioso@.5 | kw=¿A MÍ?'),
 # --- regalo 3: siembra 1 (la puntita de estrella) ---
 ('N', 'Miércoles. Regalo tres. Es raro: una puntita dorada, como de estrella, envuelta en papel de seda.', 'cuarto obj | | num=3; obj=puntita; rot=TU CUARTO · 15 DIC · 9:14 P. M.'),
 ('X', '¿Una punta de estrella? ¿Qué se supone que haga con esto?', 'cuarto pm | X:pensando@.5!celu'),
 ('N', 'Guárdala. Créeme, guárdala.', 'cuarto pp | X:pensando@.5 | etq=GUÁRDALA>X'),
 ('N', 'Esa noche, tú también estás haciendo un regalo: un globo de nieve con dos muñequitos y un árbol.', 'cuarto gp | X:decidido@.42!celu | obj=globo'),
 ('N', 'Es tu intento número cuatro. Los otros tres explotaron con pegamento.', 'cuarto obj | | obj=globoroto; kw=INTENTO 4'),
 ('X', 'Esta vez sí. Esta vez no se rompe.', 'cuarto pp | X:decidido@.5'),
 ('N', 'Se rompió.', 'cuarto pp | X:triste@.5 | fx=susto'),
 # --- regalo 4 y 5: el colegio entero ---
 ('N', 'Jueves. Ya no eres Xeno. Eres el del casillero siete. Hay gente esperando en el pasillo para verte abrirlo.', 'pasillo gp | X:nervioso@.5 | num=4; fx=gente; rot=PASILLO · 16 DIC · 7:00 A. M.'),
 ('N', 'Regalo cuatro: una lista de canciones. Todas tus favoritas. Incluida la vergonzosa de dibujos animados que solo cantas en la ducha.', 'pasillo obj | | obj=celu; nota=Para cuando estés nervioso ♥'),
 ('X', '¿Cómo sabe eso? ¡Nadie sabe eso!', 'pasillo pp | X:asustado@.5 | kw=¡NADIE!'),
 ('MT', 'Bueno… yo sí. Y tu mamá. Y medio barrio, porque cantas fuerte.', 'pasillo pm | MT:avergonzado@.5'),
 ('N', 'Mira las notas. En todas, la letra i no tiene punto. Tiene un corazón chiquito.', 'pasillo obj | | nota=Regalo 4 de 12 ♥; etq=¡UN CORAZÓN!>obj'),
 ('N', 'Anótalo. Eso también importa.', 'pasillo pp | X:pensando@.5'),
 ('N', 'Viernes, regalo cinco: chocolate caliente en un termo. Todavía caliente. A las siete de la mañana.', 'patio gp | X:feliz@.5 | num=5; rot=PATIO · 17 DIC · 7:05 A. M.; fx=nieve'),
 ('N', 'O sea, quien sea, llega al colegio antes que tú. Y tú llegas a las seis y media.', 'patio pm | X:pensando@.5 | kw=6:30 A. M.'),
 ('N', 'Hay una sola persona que llega antes: la que abre la biblioteca. Sofía.', 'patio pm | S:sonrisa@.5 | etq=¿SERÁ?>S'),
 # --- dato 1 ---
 ('N', 'Y aquí va algo real. En dos mil once, Gino y Flynn descubrieron que la gente valora más el regalo que pidió de lo que imagina quien lo da.', 'patio obj | | lista=1:Gino y Flynn, 2011; cartel=DATO REAL'),
 ('N', 'Y tú nunca pediste nada en voz alta. O eso crees.', 'patio pp | X:sorprendido@.5'),
 # --- giro de Bruno: ridículo público ---
 ('N', 'Lunes. Regalo seis. Y Bruno se sube a una mesa de la cafetería.', 'cafe gp | K:picaro@.5!arriba | num=6; fx=gente; rot=CAFETERÍA · 20 DIC · 12:31 P. M.'),
 ('K', '¡Atención! Los regalos del casillero siete… son míos. Todo es una broma. Y el veinticuatro, frente a todo el pueblo, el regalo doce va a decir: ¡caíste!', 'cafe pm | K:picaro@.5!senala | kw=¡CAÍSTE!'),
 ('N', 'Silencio. Ochenta personas te miran. Alguien se ríe. Luego otro. Luego todos.', 'cafe gp | X:triste@.5 | fx=gente; cartel=80 PERSONAS'),
 ('N', 'Y Sofía… no se ríe. Se levanta y se va.', 'cafe pm | S:enojado@.5'),
 ('X', 'Claro. Era obvio. ¿Quién me iba a regalar doce cosas a mí?', 'calle pm | X:triste@.5 | rot=CALLE DE TU CASA · 20 DIC · 5:40 P. M.; fx=nieve'),
 ('N', 'Caminas a casa con la nieve cayendo, como en las películas tristes. Solo falta la canción lenta.', 'calle gp | X:triste@.5 | fx=nieve'),
 ('MT', '¡Espera! Te traje la canción lenta.', 'calle pm | MT:feliz@.5!celu'),
 ('X', 'Mateo, no.', 'calle pp | X:enojado@.5'),
 ('MT', 'Escúchame: Bruno no sabe ni envolver un sándwich. ¿Tú lo has visto con un moño? Esto no lo hizo él.', 'calle dos | MT:decidido@.4!senala X:pensando@.64'),
 # --- investigación ---
 ('N', 'Tiene razón. Esa noche abres tu cuaderno. Tienes pistas.', 'cuarto gp | X:decidido@.45!celu | rot=TU CUARTO · 20 DIC · 10:02 P. M.'),
 ('N', 'Pista uno: una punta de estrella. Pista dos: llega antes de las seis y media. Pista tres: un corazón en lugar del punto de la i.', 'cuarto obj | | lista=1:Punta de estrella; lista=2:Antes de las 6:30; lista=3:Corazón en la i'),
 ('N', 'Y mañana vas a comprobar la pista tres.', 'cuarto pp | X:decidido@.5 | kw=PISTA 3'),
 ('N', 'Martes. En clase de inglés, le pides a Bruno su cuaderno. Mira esas íes. Puntos. Normales. Aburridos.', 'salon gp | X:picaro@.38 K:nervioso@.64 | rot=SALÓN 9B · 21 DIC · 8:10 A. M.'),
 ('X', 'Bruno, ¿me escribes la palabra regalito? Para un trabajo.', 'salon pm | X:picaro@.5'),
 ('K', 'Re… ga… li… to. ¿Contento?', 'salon pm | K:enojado@.5'),
 ('N', 'Ni un corazón. Bruno mintió. Los regalos no son suyos.', 'salon pp | X:feliz@.5 | kw=¡MINTIÓ!'),
 ('N', 'Regalo siete, esa misma tarde: un papel con un dibujo de dos muñequitos de nieve. Uno tiene gorro de Navidad. Como tú.', 'salon obj | | num=7; obj=dibujo'),
 # --- dato 2 y sentimiento ---
 ('N', 'Otro dato real. En dos mil ocho, Dunn, Aknin y Norton publicaron en Science que gastar en otros nos hace más felices que gastar en nosotros mismos.', 'patio obj | | lista=1:Dunn, Aknin y Norton, 2008; cartel=DATO REAL'),
 ('N', 'O sea: quien te manda esto lo está disfrutando tanto como tú.', 'patio pp | S:feliz@.5 | fx=corazones'),
 # --- la sala: Mateo ayuda con el globo (siembra 3) ---
 ('N', 'Esa noche, Mateo viene a tu casa a ayudarte con el globo de nieve. Intento número siete.', 'sala gp | X:decidido@.38 MT:feliz@.64 | rot=TU SALA · 21 DIC · 7:45 P. M.'),
 ('MT', 'Tranquilo. Yo he visto tutoriales. Tres. Bueno, uno. A la mitad.', 'sala pm | MT:decidido@.5!senala'),
 ('N', 'Mateo pone el agua. Mateo pone la brillantina. Mateo pone… demasiada brillantina.', 'sala obj | | obj=globo; kw=DEMASIADA'),
 ('N', 'Ahora tu sala parece una bola de disco. Y tu perro también.', 'sala gp | X:sorprendido@.36 MT:avergonzado@.64 | fx=brillo'),
 ('X', 'Mateo… mi mamá llega en diez minutos.', 'sala pp | X:asustado@.5 | kw=10 MINUTOS'),
 ('MT', 'Entonces tenemos nueve para inventar que fue el perro.', 'sala pm | MT:picaro@.5'),
 ('N', 'Barren, aspiran, esconden. Y mientras limpias, piensas en las notas. En el corazón de la i. En la punta de estrella.', 'sala pm | X:pensando@.5'),
 ('X', 'Mateo… ¿y si es ella? ¿Y si es Sofía de verdad? ¿Qué le digo?', 'sala dos | X:nervioso@.38 MT:sonrisa@.64'),
 ('MT', 'Fácil. Le dices la verdad. Y le das un globo que no explote. Eso es lo difícil.', 'sala pm | MT:sonrisa@.5'),
 ('N', 'El intento siete explotó a las once de la noche. Pero quedaba brillantina para tres intentos más.', 'sala obj | | obj=globoroto; kw=INTENTO 7'),
 # --- 8, 9, 10: acercamiento ---
 ('N', 'Miércoles, regalo ocho: un mapa del pueblo con una equis en la plaza. Jueves, regalo nueve: una linterna.', 'pasillo obj | | num=9; obj=mapa'),
 ('N', 'Viernes, regalo diez: una foto vieja. Tú y una niña con un broche de estrella, en el kínder, haciendo un muñeco de nieve.', 'pasillo obj | | num=10; obj=foto'),
 ('X', 'Ese broche… Ese broche es de Sofía. ¡Conozco a Sofía desde el kínder!', 'pasillo pp | X:sorprendido@.5 | kw=¡EL BROCHE!'),
 ('N', 'Y ahora te das cuenta de algo: a la estrella del broche de Sofía le falta una punta. Desde hace dos semanas.', 'biblio pm | S:normal@.5 | rot=BIBLIOTECA · 23 DIC · 6:40 A. M.; etq=LE FALTA UNA PUNTA>S'),
 ('N', 'La punta que tienes en tu bolsillo.', 'biblio pp | X:enamorado@.5 | fx=corazones'),
 ('S', 'Llegas temprano. Nunca llegas temprano.', 'biblio dos | S:sonrisa@.62 X:nervioso@.38'),
 ('X', 'Quería… ver la biblioteca. Por dentro. Los libros. Están muy… de libro.', 'biblio pp | X:nervioso@.5 | kw=…DE LIBRO'),
 ('N', 'Excelente. Muy suave. Ella se ríe. Y por primera vez en once días, no sabes si de ti o contigo.', 'biblio pm | S:feliz@.5 | fx=corazones'),
 # --- 11: Bruno sube la apuesta ---
 ('N', 'Regalo once: una invitación. Plaza, veinticuatro, medianoche. Ven solo.', 'entrada obj | | num=11; nota=Plaza. 24. Medianoche. Ven solo ♥'),
 ('N', 'Pero Bruno no se rinde. Imprime cien carteles con tu cara y la palabra caíste, y los pega por todo el pueblo.', 'calle gp | | fx=nieve; obj=cartel; rot=CENTRO DEL PUEBLO · 24 DIC · 8:00 P. M.'),
 ('K', 'A medianoche, el pueblo entero va a ver al del casillero siete llorando frente al árbol.', 'calle pm | K:picaro@.5!cadera'),
 ('N', 'Ahora no solo está en juego tu corazón. Está en juego que te miren raro en la panadería hasta que cumplas cuarenta.', 'calle pp | X:asustado@.5 | kw=HASTA LOS 40'),
 ('X', 'Si no voy, nunca sabré quién fue. Si voy y es Bruno, me muero.', 'entrada pm | X:nervioso@.5!cara | rot=TU CASA · 24 DIC · 11:30 P. M.'),
 ('N', 'Agarras el globo de nieve. El intento número nueve. El único que no se rompió.', 'entrada obj | | obj=globo; kw=INTENTO 9'),
 ('N', 'Y sales a la nieve.', 'calle gp | X:decidido@.5 | fx=nieve'),
 # --- clímax en la plaza ---
 ('N', 'Once y cincuenta y ocho. Volvemos a donde empezamos. Doscientas personas en la plaza. Bruno, con su celular grabando.', 'plaza gp | X:nervioso@.4 K:picaro@.7!celu | rot=PLAZA DEL PUEBLO · 24 DIC · 11:58 P. M.; fx=gente; num=12'),
 ('K', '¡Ábrelo! ¡Que lo vea todo el mundo!', 'plaza pm | K:feliz@.5!arriba'),
 ('N', 'Abres el regalo doce.', 'plaza obj | | obj=regaloabierto; fx=susto'),
 ('N', 'Está vacío.', 'plaza pp | X:sorprendido@.5 | kw=¿VACÍO?'),
 ('K', '¡Vacío! ¡Les dije! ¡Caíste!', 'plaza pm | K:feliz@.5!senala'),
 ('N', 'Pero en el fondo de la caja hay una nota. Con un corazón en lugar del punto de la i.', 'plaza obj | | nota=Ahora te toca a ti ♥'),
 ('N', 'Ahora te toca a ti.', 'plaza pp | X:pensando@.5 | kw=AHORA TE TOCA A TI'),
 ('N', 'Doce campanadas. Y entre la gente, alguien da un paso adelante. Con un broche de estrella al que le falta una punta.', 'plaza gp | S:sonrisa@.5 | fx=nieve'),
 ('S', 'Te tardaste once días. Yo tardé seis años.', 'plaza dos | S:sonrisa@.62 X:enamorado@.38 | fx=corazones'),
 # --- pagos de las siembras ---
 ('N', 'Sacas la puntita dorada. Se la pones al broche. Encaja perfecto.', 'plaza obj | | obj=broche; kw=¡ENCAJA!'),
 ('N', 'Y le das el globo de nieve. Dos muñequitos y un árbol. Como en la foto del kínder.', 'plaza pp | S:enamorado@.5 | obj=globo; fx=corazones'),
 ('S', '¿Lo hiciste tú? Tiene pegamento por todos lados.', 'plaza pm | S:feliz@.5'),
 ('X', 'Nueve intentos. No preguntes por los otros ocho.', 'plaza pp | X:avergonzado@.5'),
 ('N', 'Y Bruno sigue grabando. Pero ya no es un video de alguien llorando. Es el video más visto del pueblo. Con cuatro mil corazones.', 'plaza pm | K:triste@.5!celu | kw=4.000 ♥'),
 ('MT', '¡Lo sabía! ¡Me caso con la galleta!', 'plaza pm | MT:feliz@.5!arriba'),
 # --- giro final y parte 2 ---
 ('N', 'Y así termina la Navidad. O eso crees.', 'entrada gp | X:feliz@.5 | rot=TU CASA · 25 DIC · 9:00 A. M.; fx=nieve'),
 ('N', 'Porque a la mañana siguiente, en la puerta de Mateo, aparece una caja roja. Regalo uno de doce.', 'entrada obj | | obj=regalo; num=1'),
 ('N', 'Y la i… tiene una estrella.', 'entrada obj | | nota=Regalo 1 de 12 ★'),
 ('MT', '¿Para mí? ¿Quién…?', 'entrada pp | MT:sorprendido@.5 | kw=¿PARTE 2?'),
 ('N', '¿Tú qué regalo le harías a tu crush? ¿Y quién crees que le escribe a Mateo? Te leo en los comentarios.', 'plaza gp | X:feliz@.38 S:feliz@.62 | fx=corazones'),
]

def parse(p):
    head, pjs, ex = (p.split('|') + ['', ''])[:3]
    sset, tipo = head.split()
    pj = []
    for tok in pjs.split():
        who, rest = tok.split(':')
        pose = 'abajo'
        if '!' in rest: rest, pose = rest.split('!')
        exp, x = rest.split('@')
        pj.append({'who': who, 'exp': exp, 'x': float(x), 'pose': pose})
    extras = {}
    for e in [e.strip() for e in ex.split(';') if e.strip()]:
        k, v = e.split('=', 1)
        if k == 'lista': extras.setdefault('lista', []).append(v.split(':', 1))
        elif k == 'etq': extras['etq'] = v.split('>')
        elif k == 'num': extras['num'] = int(v)
        else: extras[k] = v
    return {'set': sset, 'tipo': tipo, 'pj': pj, **extras}

if __name__ == '__main__':
    out = [{'who': w, 'txt': t, **parse(p)} for w, t, p in L]
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(out, open(os.path.join(here, 'lineas.json'), 'w'), ensure_ascii=False, indent=0)
    pal = sum(len(t.split()) for _, t, _ in L)
    sets = [o['set'] for o in out]
    print(len(out), 'líneas,', pal, 'palabras,', len(set(sets)), 'decorados:', sorted(set(sets)))
