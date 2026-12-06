"""v42 · ¿Qué pasaría si pudieras ver la batería social de todos? — motor index42 (transición borrosa, personajes que caminan y gesticulan,
fondos con más detalle, voz con énfasis). Patrón viral: gancho en frío desde el clímax (la fiesta), etiqueta de neón con pila sobre la cabeza
("45%" y "45%+" cuando carga), rival con el número opuesto (Bruno siempre al 100 %), gag que vuelve (Mateo al 200 %), contador fijo.
Historia de ficción. "Batería social" es una expresión popular, no un término médico. Datos reales:
- Leikas e Ilmarinen, 2017 (Universidad de Helsinki, Journal of Personality): actuar de forma extrovertida se asoció con mejor ánimo en el
  momento y con más cansancio unas tres horas después.
- Jeffrey Hall, 2018 (Universidad de Kansas, Journal of Social and Personal Relationships): unas 50 horas juntos para pasar de conocido a
  amigo casual, unas 90 para amigo y más de 200 para mejor amigo."""
import json
E = []
def esc(voz, planos, chip=None, sfx=None, amb='cuarto', seed=0, **p):
    pl = []
    for v, f in planos:
        dice = None
        if f.startswith('@'): dice, f = f[1:].split(' ', 1)
        pl.append((v, f, dice))
    words = [len(f.split()) for _, f, _ in pl]; tot = sum(words); acc = 0; fx = [] if sfx is None else sfx
    for (v, f, _), n in zip(pl, words):
        fr = acc / tot
        if 'fx:cambio' in v: fx.append([round(fr + 0.005, 3), 'whoosh_largo']); fx.append([round(fr + 0.02, 3), 'brillo'])
        elif 'kw:' in v or ';sh' in v: fx.append([round(fr + 0.01, 3), 'impacto'])
        elif 'fx:brillo' in v or 'fx:monedas' in v or 'fx:confeti' in v: fx.append([round(fr + 0.02, 3), 'brillo'])
        elif 'et:' in v: fx.append([round(fr + 0.02, 3), 'ding'])
        elif 'obj:' in v or 'nota:' in v or 'ui:' in v: fx.append([round(fr + 0.02, 3), 'pop'])
        elif ';ojos' in v or ';sil' in v: fx.append([round(fr, 3), 'whoosh_largo'])
        acc += n
    pp = {'esc': None, 'med': None, 'flash': False, 'chip': chip, 'seed': seed}; pp.update(p)
    E.append({'tipo': 'planos', 'titulo': '', 'voz': voz, 'texto': ' '.join(f for _, f, _ in pl), 'amb': amb,
              'planos': [dict({'v': a, 'f': f}, **({'dice': d.split('/')[0], 'mente': d.split('/')[-1]} if d else {})) for a, f, d in pl], 'p': pp, 'sfx': fx})
C = lambda n: ['FALTAN', n, 'DÍAS · FIESTA']

# 0 GANCHO EN FRÍO: la fiesta, todos al 100 % y tú al 3 %
esc('susp', [
  ('fiesta;K=riendo@0.5;gente;gp;et:K=100%#v;sh', 'Viernes por la noche. La fiesta de cumpleaños de Bruno. Todo el colegio está aquí, y encima de cada cabeza hay una pila al cien por ciento.'),
  ('fiesta;X=preocupado@0.5;pp;et:X=3%#r', 'Menos la tuya. Tú estás al tres por ciento. Y bajando.'),
  ('fiesta;S=triste@0.5;pp;et:S=4%#r', 'En la esquina, sola, está Sofía. La chica que te gusta desde séptimo. Cuatro por ciento.'),
  ('fiesta;MT=riendo@0.5;pm;et:MT=200%#m;fx:confeti', 'Mateo, tu mejor amigo, está bailando encima de una silla. Doscientos por ciento. Eso ni debería existir.'),
  ('fiesta;S=decidido@0.5;X=sorprendido@0.32;pm;kw:¡VEN!', 'Y de repente, Sofía cruza la sala, te agarra de la mano y te jala hacia la puerta.'),
  ('fiesta;X=asustado@0.5;sil;fx:rebobinar', 'Pero espera. Para entender esto, hay que volver al lunes.'),
], mus='epico', amb='silencio', gancho=True, seed=1)

# 1 INTRO: título corto + 3 adelantos
esc('narr', [
  ('tit', 'Esto es lo que pasaría si pudieras ver la batería social de todos.'),
  ('pasillo;K=riendo@0.5;gente;pp;tr:flash;et:K=100%#v', 'Un chico que nunca se cansa.'),
  ('salon;S=pensando@0.5;pm;tr:flash;et:S=9%#r', 'Una chica que todos creen creída.'),
  ('balcon;nite;X=sonrojado@0.5;ojos;tr:flash', 'Y una pila que solo se carga con la persona correcta.'),
], mus='tension', amb='silencio', seed=2, titulo=['¿QUÉ PASARÍA SI', 'PUDIERAS VER', 'LA BATERÍA SOCIAL DE TODOS?'], titLugar='fiesta', titChars=[['X', 'sorprendido', 0.14], ['S', 'pensando', 0.86]])

# 2 LUNES: la pila aparece
esc('narr', [
  ('cuarto;X=normal@0.5;pm', 'El lunes te despertaste, te miraste al espejo, y encima de tu cabeza flotaba una pila. Verde. Llena.'),
  ('cuarto;X=sorprendido@0.5;pp;et:X=100%#v;kw:100 %', 'Cien por ciento. Como un celular recién desconectado.'),
  ('cuarto;X=pensando@0.5;pp;et:X=100%#v;th:¿batería de qué?', 'Te frotaste los ojos. Seguía ahí. Y no sabías de qué era la batería, hasta que bajaste a la cocina.'),
  ('cocina;M=preocupado@0.6;X=normal@0.32;gp;et:M=12%#r', 'Tu mamá estaba al doce por ciento. Todavía no se había tomado el café.'),
  ('cocina;M=sonrisa@0.5;pp;et:M=60%+#d;fx:brillo', 'Le dio el primer sorbo y la pila subió. Treinta. Cuarenta y cinco. Sesenta.'),
  ('cocina;M=sorprendido@0.5;pp;et:M=60%#d', '@M ¿Por qué me miras la cabeza? ¿Tengo canas?'),
  ('cocina;X=riendo@0.5;pp', '@X No, ma. Solo te faltaba café.'),
], mus='comedia', chip=C('5'), amb='cuarto', seed=3)

# 3 EL COLEGIO: Mateo al 200 % (gag que vuelve) y Bruno, el rival al 100 %
esc('narr', [
  ('pasillo;MT=riendo@0.5;gente;pm;et:MT=200%#m', 'En el colegio, todo el mundo tenía pila. Y la de Mateo decía doscientos por ciento.'),
  ('pasillo;MT=picaro@0.5;pp;et:MT=200%#m', '@MT ¿Qué me miras? ¿Tengo algo? Dime que es algo bueno.'),
  ('pasillo;X=pensando@0.5;pp', '@X Estás… sobrecargado.'),
  ('pasillo;MT=riendo@0.5;pp;fx:confeti;kw:¡200 %!', '@MT ¡Sobrecargado! ¡Esa es la palabra! ¡Ponla en mi tumba!'),
  ('pasillo;K=riendo@0.5;gente;low;et:K=100%#v;sh', 'Y entonces pasó Bruno. El más popular del colegio. Saludaba a todos por su nombre. Cien por ciento, siempre.'),
  ('pasillo;K=picaro@0.5;pp;et:K=100%#v', '@K Xeno, el viernes es mi cumpleaños. Fiesta en mi casa. Va a ir todo el mundo.'),
  ('pasillo;X=preocupado@0.5;pp;et:X=81%#d', 'Y cada vez que alguien te hablaba, tu pila bajaba un poquito. Un saludo, menos tres. Una conversación, menos ocho.'),
  ('comedor;X=triste@0.5;pm;et:X=41%#d', 'A la hora del almuerzo ibas en cuarenta y uno. Y ni siquiera habías hecho nada.'),
], mus='tension', chip=C('5'), amb='colegio', seed=4)

# 4 SOFÍA: la que todos creen creída
esc('narr', [
  ('salon;S=normal@0.5;pm;et:S=9%#r', 'En clase, Sofía estaba sola en la última fila. Su pila decía nueve por ciento.'),
  ('salon;K=picaro@0.3;S=normal@0.7;gp;et:K=100%#v;et:S=9%#r', 'Todo el mundo decía que era creída, porque casi no hablaba. Bruno se acercó a invitarla a la fiesta.'),
  ('salon;K=riendo@0.5;pp', '@K Sofía, el viernes. Música, gente, karaoke. Va a estar increíble.'),
  ('salon;S=preocupado@0.5;pp;et:S=6%#r', 'Y mientras Bruno hablaba, la pila de Sofía bajó. Nueve. Siete. Seis.'),
  ('salon;X=sorprendido@0.5;ojos;kw:6 %', 'Ahí lo entendiste. No era creída. Estaba cansada. Hablar con tanta gente le gastaba la batería.'),
  ('salon;S=sonrisa@0.5;pp', '@S Gracias, Bruno. Lo voy a pensar.'),
  ('salon;MT=riendo@0.5;pp;et:MT=200%#m', '@MT Yo sí voy. Yo voy a todo. Me invitaron a un bautizo de unos desconocidos y fui.'),
], mus='suave', chip=C('4'), amb='colegio', seed=2)

# 5 ESCALADA 1: hacerte el Bruno por un día (dato real: Leikas e Ilmarinen, 2017)
esc('narr', [
  ('pasillo;X=decidido@0.5;gente;gp;et:X=100%#v', 'El martes tuviste un plan: si Bruno era el más popular, tú ibas a ser Bruno por un día.'),
  ('pasillo;X=riendo@0.5;pp;et:X=74%#d', 'Saludaste a todo el mundo. Contaste chistes. Le preguntaste al conserje por su perro.'),
  ('pasillo;X=picaro@0.5;pp;et:X=52%#d', '@X ¿Y su perro, don Carlos? ¿Ya le salió el diente?'),
  ('neutro;nota:Actuar extrovertido|Leikas e Ilmarinen, 2017|mejor ánimo al momento|más cansancio 3 h después', 'Y esto es real: en dos mil diecisiete, unos psicólogos de la Universidad de Helsinki siguieron a estudiantes durante sus días normales.'),
  ('neutro;X=pensando@0.5;pp;th:¿3 horas?', 'Actuar de forma extrovertida los ponía de mejor ánimo en el momento. Pero unas tres horas después, estaban más cansados.'),
  ('salon;X=asustado@0.5;pp;et:X=2%#r', 'A las tres de la tarde, tu pila estaba al dos por ciento.'),
  ('salon;T=sorprendido@0.5;pm;kw:¡XENO!', 'Te quedaste dormido encima del examen de química. El profesor te despertó con el borrador.'),
], mus='comedia', chip=C('4'), amb='colegio', seed=3)

# 6 ESCALADA 2: con ella la pila carga (dato real: Jeffrey Hall, 2018)
esc('narr', [
  ('biblio;S=normal@0.62;X=triste@0.32;gp;et:X=2%#r;et:S=9%#r', 'Después de clase te escondiste en la biblioteca. Y Sofía ya estaba ahí, en tu mesa de siempre.'),
  ('biblio;S=pensando@0.5;pp', '@S Pareces un celular a punto de apagarse.'),
  ('biblio;X=riendo@0.5;pp', '@X Tú también.'),
  ('biblio;S=riendo@0.5;pp;fx:brillo', 'Ella se rio. Y se quedaron ahí, sin decir casi nada. Ella leyendo. Tú haciendo la tarea.'),
  ('biblio;X=sorprendido@0.5;ojos;et:X=35%+#d;kw:CARGANDO', 'Y entonces lo viste. Encima de tu cabeza apareció un rayito. Tu pila estaba cargando.'),
  ('biblio;S=sonrojado@0.5;pp;et:S=40%+#d', 'La de ella también. Nueve. Veinte. Cuarenta.'),
  ('neutro;nota:De conocido a amigo|Jeffrey Hall, 2018|~50 h: amigo casual|~90 h: amigo · +200 h: mejor amigo', 'Esto también es real: en dos mil dieciocho, el investigador Jeffrey Hall calculó que se necesitan unas cincuenta horas juntos para pasar de conocidos a amigos casuales. Unas noventa para ser amigos. Y más de doscientas para ser mejores amigos.'),
  ('biblio;S=sonrisa@0.5;pp;et:S=72%+#v', '@S Contigo no gasto batería. Es raro.'),
  ('biblio;X=sonrojado@0.5;ojos', 'Esa noche, por primera vez, empezaste a contar horas.'),
], mus='romance', chip=C('3'), amb='colegio', seed=1)

# 7 ESCALADA 3: el secreto de Bruno
esc('narr', [
  ('patio;K=riendo@0.5;gente;gp;et:K=100%#v', 'El jueves, en el recreo, Bruno estaba rodeado de gente, como siempre. Cien por ciento.'),
  ('patio;K=normal@0.5;pm;et:K=100%#v', 'Pero cuando sonó el timbre y todos se fueron, te quedaste mirándolo.'),
  ('patio;K=triste@0.5;pp;et:K=15%#r;kw:15 %', 'Y su pila cayó de golpe. Quince por ciento. El cien era de mentira. Lo sostenía a la fuerza.'),
  ('patio;X=sorprendido@0.5;K=triste@0.7;pm', '@X Bruno… ¿estás bien?'),
  ('patio;K=triste@0.5;pp', '@K Si dejo de ser divertido, nadie me va a invitar a nada. Así que no puedo parar.'),
  ('cuarto;nite;X=pensando@0.5;pm;et:X=58%#d', 'Esa noche no podías dormir. El chico más popular del colegio estaba más cansado que tú.'),
  ('cuarto;nite;X=normal@0.5;pp;obj:celu', 'Te llegó un mensaje de Sofía: ¿vas a ir a la fiesta?'),
  ('cuarto;nite;X=decidido@0.5;pp;et:X=58%#d', '@X Si tú vas, yo voy.'),
], mus='tension', chip=C('1'), amb='noche', seed=2)

# 8 LA FIESTA (volvemos al gancho)
esc('narr', [
  ('fiesta;X=preocupado@0.32;S=normal@0.5;K=riendo@0.78;gente;gp;et:K=100%#v', 'El viernes, la casa de Bruno estaba llena. Música a todo volumen. Karaoke. Cien personas.'),
  ('fiesta;X=preocupado@0.5;pp;et:X=3%#r', 'En una hora ya estabas al tres por ciento.'),
  ('fiesta;MT=riendo@0.5;pm;et:MT=200%#m;fx:confeti', 'Mateo cantaba encima de una silla. Doscientos por ciento. Imparable.'),
  ('fiesta;S=decidido@0.5;pp;kw:¡VEN!', 'Y ahí fue cuando Sofía cruzó la sala, te agarró de la mano y te jaló hacia la puerta del balcón.'),
  ('balcon;nite;S=sonrisa@0.62;X=sorprendido@0.32;gp', 'Afuera no había nadie. Solo el ruido de la fiesta, lejos, y las luces de la ciudad.'),
  ('balcon;nite;S=sonrisa@0.5;pp;et:S=30%+#d', '@S Cinco minutos. Solo necesito cinco minutos de silencio.'),
  ('balcon;nite;X=sonrojado@0.5;pp;et:X=30%+#d;fx:brillo', 'Se sentaron en el suelo. Sin hablar. Y las dos pilas empezaron a subir al mismo tiempo.'),
  ('balcon;nite;K=triste@0.5;pm;et:K=10%#r;sh', 'Entonces se abrió la puerta. Era Bruno. Diez por ciento. Se había escapado de su propia fiesta.'),
  ('balcon;nite;X=normal@0.5;pp', '@X Siéntate. Aquí nadie tiene que ser divertido.'),
  ('balcon;nite;K=sonrisa@0.5;pp;et:K=40%+#d;fx:brillo', 'Bruno se sentó. No dijo nada. Y por primera vez en toda la semana, su pila subió de verdad.'),
], mus='epico', chip=C('0'), amb='noche', seed=4)

# 9 FINAL: lo que la pila no dice
esc('narr', [
  ('patio;S=sonrisa@0.64;X=sonrisa@0.32;gp;et:S=72%#v;et:X=80%#v', 'El lunes, las pilas seguían ahí. Pero ya las mirabas distinto.'),
  ('patio;X=pensando@0.5;pp', 'La batería no decía cuánto te gustaba la gente. Decía cuánto te costaba fingir que eras otra persona.'),
  ('patio;K=sonrisa@0.5;pm;et:K=64%#d', 'Bruno ya no estaba siempre al cien. Ahora estaba al sesenta y cuatro. Y se reía más que antes.'),
  ('comedor;S=sonrisa@0.6;X=riendo@0.32;pm;et:S=88%+#v', 'Y Sofía se sentaba contigo en el almuerzo. Con ella, tu pila no bajaba. Subía.'),
  ('comedor;S=sonrojado@0.5;pp', '@S Oye, ¿cuántas horas llevamos?'),
  ('comedor;X=sonrojado@0.5;ojos;fx:brillo', '@X Treinta y una. Pero quién está contando.'),
], mus='romance', amb='colegio', seed=3)

# 10 CIERRE + PREGUNTA (gag de Mateo)
esc('narr', [
  ('salon;MT=riendo@0.5;gp;et:MT=200%#m', 'Ah, y Mateo. Mateo siguió al doscientos por ciento toda la semana.'),
  ('salon;MT=normal@0.5;pp;et:MT=0%#r;kw:0 %', 'Hasta el lunes a las diez de la mañana, cuando su pila llegó a cero y se quedó dormido de pie en la fila de la cafetería.'),
  ('salon;X=riendo@0.5;pp', 'Lo tuvieron que despertar con un pan de bono.'),
  ('patio;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿Y LA TUYA?', 'Y tú: ¿tu batería social se parece más a la de Mateo o a la de Sofía? ¿Y con quién se te carga? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
