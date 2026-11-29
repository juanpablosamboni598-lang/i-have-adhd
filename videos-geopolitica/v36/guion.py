"""v36 · ¿Qué pasaría si tu crush pudiera LEER TU MENTE por 24 horas? — motor index36 (cine: luz por lugar, planos gp/pm/pp/ojos/low/ots/sil).
Plan completo de escenas y planos en PLAN_V36.md. Historia de ficción. Dato real: experimento del "oso blanco" (Daniel Wegner, 1987):
intentar NO pensar en algo hace que vuelva más a la mente (se cuenta sin cifras inventadas).
Tokens nuevos: gp (general), pm (medio), pp (primer plano), ojos (detalle de ojos), low (contrapicado), ots0/ots1 (sobre el hombro),
sil (silueta a contraluz), tr:flash|negro|latigo|corte (transición), fx:mente (ondas de lectura de mente)."""
import json
E = []
def esc(voz, planos, chip=None, sfx=None, amb='cuarto', seed=0, **p):
    words = [len(f.split()) for _, f in planos]; tot = sum(words); acc = 0; fx = [] if sfx is None else sfx
    for (v, f), n in zip(planos, words):
        fr = acc / tot
        if 'kw:' in v or ';sh' in v: fx.append([round(fr + 0.01, 3), 'impacto'])
        elif 'fx:mente' in v: fx.append([round(fr + 0.02, 3), 'brillo'])
        elif 'obj:' in v or 'info:' in v or 'nota:' in v: fx.append([round(fr + 0.02, 3), 'pop'])
        elif ';ojos' in v or ';sil' in v: fx.append([round(fr, 3), 'whoosh_largo'])
        acc += n
    pp = {'esc': None, 'med': None, 'flash': False, 'chip': chip, 'seed': seed}; pp.update(p)
    E.append({'tipo': 'planos', 'titulo': '', 'voz': voz, 'texto': ' '.join(f for _, f in planos), 'amb': amb,
              'planos': [{'v': a, 'f': f} for a, f in planos], 'p': pp, 'sfx': fx})
HORA = lambda h, q: ['HORA', h, f'QUEDAN {q}']

# 0 GANCHO (0–15 s): el segundo exacto en que ella escucha tu pensamiento
esc('susp', [
  ('salon;X=asustado@0.5;ojos;tr:flash;kw:¡TE ESCUCHÓ!', 'Ella acaba de escuchar lo que pensaste.'),
  ('salon;S=picaro@0.5;pp;fx:mente', '¿Así que soy la más bonita del colegio?'),
  ('salon;X=asustado@0.32;S=picaro@0.7;ots0', 'Y tú no dijiste nada. Solo lo pensaste.'),
  ('salon;S=picaro@0.62;X=preocupado@0.3;gp;fx:mente', 'Desde esta mañana, Sofía puede leer mentes. Todas. Incluida la tuya. Y todavía le quedan dieciocho horas.'),
], chip=HORA('13:05', '18 h'), sfx=[[0.0, 'impacto']], amb='colegio', gancho=True, seed=1)

# 1 INTRO: título cinético + adelanto de lo que viene
esc('narr', [
  ('tit', 'Esto es lo que pasaría si tu crush pudiera leer tu mente durante veinticuatro horas.'),
  ('comedor;S=asustado@0.5;gente;fx:mente;pp;tr:flash', 'Un comedor lleno de pensamientos.'),
  ('biblio;nite;X=preocupado@0.35;S=pensando@0.68;ots1;tr:flash', 'Una pregunta que no puedes esquivar.'),
  ('azotea;X=sonrojado@0.36;S=sonrisa@0.64;sil;tr:flash', 'Y una confesión que nunca dijiste en voz alta.'),
], amb='silencio', seed=2, titulo=['¿QUÉ PASARÍA SI', 'TU CRUSH PUDIERA', 'LEER TU MENTE?'], titLugar='salon', titChars=[['X', 'asustado', 0.14], ['S', 'picaro', 0.86]])

# 2 CÓMO EMPEZÓ (noche anterior + 7:00)
esc('narr', [
  ('balcon;S=pensando@0.5;gp', 'Todo empezó la noche anterior. Había lluvia de estrellas, y Sofía, desde su balcón, pidió un deseo.'),
  ('balcon;S=sonrisa@0.5;pp;th:saber qué piensan de verdad', 'Quería saber qué piensa la gente de verdad. Sin filtros. Sin caras falsas.'),
  ('cuarto;S=sorprendido@0.5;low;sh', 'A las siete de la mañana se despertó. Y escuchó a su hermano pensar en el desayuno… desde el otro cuarto.'),
  ('cuarto;S=pensando@0.5;pp;th:¿estoy soñando?', 'Pensó que seguía soñando. Se pellizcó el brazo. Le dolió. No era un sueño.'),
  ('cocina;M=normal@0.66;S=asustado@0.32;fx:mente', 'Su mamá le sonrió y le dijo buenos días. Pero por dentro pensaba: ¿y esta por qué se levantó temprano?'),
  ('cocina;S=decidido@0.5;pp', 'Funcionaba. Y no se podía apagar.'),
], chip=HORA('07:00', '24 h'), amb='cuarto', seed=3)

# 3 LA CALLE
esc('narr', [
  ('calle;X=normal@0.3;S=pensando@0.7;gp', 'Tú la viste en la parada del bus, como todos los días. Y como todos los días, no le dijiste nada.'),
  ('calle;S=asustado@0.5;gente;pp;fx:mente', 'Para ella, la parada era un concierto de voces. El señor del periódico pensando en su almuerzo. Una niña repasando las tablas. Un perro que, por suerte, no pensaba en nada.'),
  ('calle;X=sonrojado@0.5;pp;th:hoy se ve distinta…', 'Pero pensaste muchas cosas. Que hoy se veía distinta. Que tal vez hoy sí la saludabas.'),
  ('calle;S=sorprendido@0.5;ojos;fx:mente', 'Ella se dio la vuelta. Te miró directo. Como si te hubiera escuchado.'),
  ('calle;X=preocupado@0.34;S=sonrisa@0.66;ots1', 'Y por primera vez en tres años, te dijo: hola.'),
  ('calle;X=sorprendido@0.5;low;kw:¿HOLA?', 'Tú respondiste algo parecido a una palabra. Ella se rió todo el camino.'),
], chip=HORA('07:40', '23 h'), amb='ciudad', seed=4)

# 4 CLASE: EL EXAMEN Y LA PRUEBA
esc('narr', [
  ('salon;T=normal@0.68;X=preocupado@0.3;gente;gp', 'Primera hora: examen sorpresa de matemáticas. Silencio total en el salón.'),
  ('salon;T=preocupado@0.5;pp;th:¿cuál era la respuesta?', 'Bueno, silencio por fuera. El profe, por dentro, rezaba para que nadie le preguntara la respuesta de la pregunta cuatro. Tampoco se acordaba.'),
  ('salon;X=asustado@0.5;pp;th:♪ la la la… ♪', 'Tu cabeza, en cambio, no estaba en silencio. Tenías una canción pegada. La misma frase. Una y otra vez.'),
  ('salon;S=riendo@0.5;pp;fx:mente', 'Y Sofía, dos puestos adelante, empezó a tararearla.'),
  ('salon;X=pensando@0.5;pp;th:si me escuchas, tócate la oreja', 'Ahí sospechaste. Así que hiciste una prueba. Pensaste fuerte: si me escuchas, tócate la oreja.'),
  ('salon;S=picaro@0.5;pp;fx:mente', 'Ella se tocó la oreja. Despacio. Sin voltear.'),
  ('salon;X=asustado@0.5;ojos;sh;kw:¡ME ESCUCHA!', 'Te escuchaba. Todo. Desde la parada del bus.'),
], chip=HORA('08:15', '23 h'), amb='colegio', seed=0)

# 5 RECREO: EL OSO BLANCO (dato real)
esc('narr', [
  ('patio;X=decidido@0.5;low', 'Plan de emergencia: no pensar en ella. Fácil. Solo había que poner la mente en blanco.'),
  ('patio;X=asustado@0.5;pp;th:no pienses en Sofía', 'No pienses en Sofía. No pienses en Sofía. No pienses en su risa.'),
  ('patio;X=pensando@0.5;low;th:7 × 8 = … Sofía', 'Probaste con la tabla del siete. Siete por ocho… cincuenta y seis. Siete por nueve… Sofía.'),
  ('neutro;nota:Experimento del oso blanco|Daniel Wegner, 1987|Si intentas NO pensar en algo,|vuelve más a tu mente', 'Esto tiene nombre. En 1987, el psicólogo Daniel Wegner pidió a un grupo de personas no pensar en un oso blanco. Y el oso aparecía en su mente una y otra vez.'),
  ('patio;S=riendo@0.66;X=preocupado@0.32;fx:mente', 'Tú eras el oso blanco. Y Sofía escuchaba todo desde la banca, muerta de risa.'),
], chip=HORA('10:00', '21 h'), amb='viento', seed=1)

# 6 COMEDOR: EL RUIDO
esc('narr', [
  ('comedor;S=normal@0.6;MT=normal@0.3;gente;gp', 'Pero al mediodía, el poder se volvió un problema.'),
  ('comedor;MT=picaro@0.5;pp;th:me como sus papas', 'Trescientas personas en el comedor. Trescientas mentes. Mateo planeando robarse sus papas.'),
  ('comedor;S=asustado@0.5;gente;pp;fx:mente;sh', 'Alguien preocupado por un examen. Alguien triste por un perro. Todo al mismo tiempo. Sin volumen.'),
  ('comedor;S=llorando@0.5;ojos', 'Sofía se tapó los oídos. No servía de nada. El ruido estaba adentro.'),
  ('comedor;X=decidido@0.36;S=preocupado@0.66;ots0', 'Entonces hiciste lo único que se te ocurrió. Te sentaste a su lado y empezaste a contar. Despacio. Uno. Dos. Tres.'),
  ('comedor;S=sonrisa@0.5;pp;fx:mente', 'Ella cerró los ojos y se concentró en tu voz por dentro. La única mente tranquila del lugar.'),
  ('comedor;MT=sorprendido@0.5;pp;kw:¡MIS PAPAS!', 'Ah, y Mateo nunca se robó las papas. Sofía se las comió antes, mirándolo fijo a los ojos.'),
], chip=HORA('12:30', '18 h'), amb='colegio', seed=2)

# 7 BIBLIOTECA: LA PREGUNTA
esc('narr', [
  ('biblio;X=normal@0.35;S=pensando@0.66;gp', 'En la tarde fueron a la biblioteca. El único lugar con poca gente.'),
  ('biblio;S=pensando@0.5;pp', 'Ella te miró un rato largo y preguntó: ¿por qué contigo es tan tranquilo?'),
  ('biblio;S=sonrojado@0.5;pp', 'Todos piensan en mil cosas a la vez, dijo. Tú piensas en una sola. Y siempre es la misma.'),
  ('biblio;X=asustado@0.5;pp;th:porque me gustas', 'Y antes de que pudieras pensar en otra cosa, tu cabeza respondió sola.'),
  ('biblio;S=sorprendido@0.5;ojos;fx:mente', 'Ella lo escuchó. Clarito.'),
  ('biblio;X=triste@0.32;S=sonrojado@0.68;ots0', 'Se puso roja, agarró su mochila y salió casi corriendo. Sin decir nada.'),
  ('pasillo;X=triste@0.5;low', 'Tú te quedaste ahí, con la mente más ruidosa del mundo.'),
  ('pasillo;X=preocupado@0.5;pp;th:lo escuchó todo…', 'Repasaste el día entero. El hola. La canción. El oso blanco. La tabla del siete. Ella lo había escuchado todo. Y aun así, se había quedado contigo todo el día.'),
], chip=HORA('16:20', '15 h'), amb='cuarto', seed=3)

# 8 AZOTEA: EL GIRO
esc('narr', [
  ('azotea;X=decidido@0.5;low', 'A las seis la encontraste en la azotea, viendo el atardecer.'),
  ('azotea;S=triste@0.5;pp', 'Perdón por salir corriendo, dijo. Tengo que contarte algo.'),
  ('azotea;S=sonrojado@0.5;pp;kw:SE ACABÓ', 'Se suponía que eran veinticuatro horas. Pero el poder se acabó a las cinco. Hace una hora que no escucho nada.'),
  ('azotea;X=sorprendido@0.5;ojos', 'Una hora. Y tú seguías pensando con cuidado, como si ella te oyera.'),
  ('azotea;X=preocupado@0.36;S=sonrojado@0.64;ots1', '¿Y por qué saliste corriendo?, le preguntaste. Porque me asusté, dijo. Escuché que te gusto… y no sabía si te ibas a atrever a decirlo sin que yo lo leyera.'),
  ('azotea;X=sonrojado@0.36;S=sonrojado@0.64;sil', 'Así que lo dijiste. En voz alta, por primera vez. Me gustas. Desde primero.'),
  ('azotea;S=sonrisa@0.5;pp;fx:brillo', 'Ella sonrió. Ya lo sabía, dijo. Pero quería escucharlo de tu boca.'),
  ('azotea;X=riendo@0.36;S=riendo@0.64;gp;fx:brillo', 'Y ahí, sin poderes, se entendieron mejor que en todo el día.'),
], chip=HORA('18:00', '13 h'), amb='viento', seed=4)

# 9 CIERRE + PREGUNTA
esc('narr', [
  ('entrada;X=riendo@0.32;S=riendo@0.68;gente;gp', 'Al día siguiente llegaron juntos al colegio. Mateo casi se atraganta con el jugo.'),
  ('pasillo;MT=sorprendido@0.5;pp;gente', '¿Desde cuándo ustedes dos se hablan?'),
  ('pasillo;S=picaro@0.5;pp', 'Desde que él dejó de pensar tanto, dijo Sofía. Y empezó a hablar.'),
  ('pasillo;X=picaro@0.36;S=picaro@0.64;ots1', 'Ella te miró. Tú la miraste. Y sin decir nada, los dos supieron exactamente lo que pensaba el otro.'),
  ('azotea;nite;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿QUÉ ESCUCHARÍA?', 'Y tú: si tu crush pudiera leer tu mente durante veinticuatro horas, ¿qué sería lo primero que escucharía? Te leo en los comentarios.'),
], amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras')
