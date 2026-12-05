"""v41 · ¿Qué pasaría si pudieras ver el IQ de todos? — motor index41 (= index40 + et: etiqueta de neón sobre la cabeza).
Cambios por la investigación de canales nuevos virales (5 dic 2026): gancho EN FRÍO desde el clímax y retroceso ("hay que volver al lunes"),
rival con número enfrentado (142 vs 100), etiqueta de neón sobre la cabeza todo el video, gag que vuelve (Mateo "casi cien"),
contador fijo (FALTAN N DÍAS · FINAL), datos reales dentro de la historia y video más largo (~8 min).
Historia de ficción. Datos reales: el IQ promedio es 100 y ~2 de cada 3 personas están entre 85 y 115 (desviación estándar 15);
Mueller y Dweck, 1998 (elogiar la inteligencia vs el esfuerzo en niños de quinto); en Venus el día (243 días terrestres) dura más que el año (225)."""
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
C = lambda n: ['FALTAN', n, 'DÍAS · FINAL']

# 0 GANCHO EN FRÍO: arranca en el clímax (patrón viral) y retrocede
esc('susp', [
  ('gimnasio;K=picaro@0.3;X=asustado@0.7;gente;gp;et:K=142 IQ#r;et:X=100 IQ#d;sh', 'Final del concurso del colegio. Última pregunta. Bruno, el genio del salón, tiene ciento cuarenta y dos de IQ.'),
  ('gimnasio;X=asustado@0.5;pp;et:X=100 IQ#d', 'Tú tienes cien. Justo el promedio. Lo sabes porque puedes ver el número de todo el mundo.'),
  ('gimnasio;S=decidido@0.5;pp;et:S=151 IQ#v', 'Y tu compañera de equipo, Sofía, tu crush, tiene ciento cincuenta y uno.'),
  ('gimnasio;X=asustado@0.5;ojos;kw:¡BZZZ!', 'Y tú acabas de apretar el botón antes que nadie. Sin saber la respuesta.'),
  ('gimnasio;S=sorprendido@0.5;pp', '@S ¿Qué hiciste?'),
  ('gimnasio;X=asustado@0.5;sil;fx:rebobinar', 'Pero espera. Para entender esto, hay que volver al lunes.'),
], mus='epico', amb='silencio', gancho=True, seed=1)

# 1 INTRO: título corto + 3 adelantos
esc('narr', [
  ('tit', 'Esto es lo que pasaría si pudieras ver el IQ de todos.'),
  ('pasillo;K=picaro@0.5;gente;pp;tr:flash;et:K=142#r', 'Un genio que nunca ha perdido.'),
  ('biblio;S=pensando@0.5;pm;tr:flash;et:S=151#v', 'Una chica que sabe más de lo que dice.'),
  ('gimnasio;X=decidido@0.5;gente;ojos;tr:flash', 'Y un número que no dice lo que tú crees.'),
], mus='tension', amb='silencio', seed=2, titulo=['¿QUÉ PASARÍA SI', 'PUDIERAS VER', 'EL IQ DE TODOS?'], titLugar='pasillo', titChars=[['X', 'sorprendido', 0.14], ['S', 'pensando', 0.86]])

# 2 LUNES: el número aparece
esc('narr', [
  ('cuarto;X=normal@0.5;pm', 'El lunes te despertaste y te miraste al espejo. Encima de tu cabeza flotaba un número.'),
  ('cuarto;X=sorprendido@0.5;pp;et:X=100 IQ#d;kw:100 IQ', 'Cien. Con dos letras al lado: IQ.'),
  ('cuarto;X=pensando@0.5;pp;et:X=100 IQ#d;th:¿y eso es bueno?', 'Te frotaste los ojos. Seguía ahí. Lo buscaste en el celular para saber si cien era bueno o malo.'),
  ('neutro;nota:IQ promedio = 100|2 de cada 3 personas|están entre 85 y 115|(así se diseñan las pruebas)', 'Y esto es real: las pruebas de IQ están hechas para que el promedio sea cien. Dos de cada tres personas quedan entre ochenta y cinco y ciento quince.'),
  ('cuarto;X=triste@0.5;pp;et:X=100 IQ#d', '@X O sea que soy… normal. Exactamente normal.'),
  ('cocina;M=sonrisa@0.6;X=normal@0.32;gp;et:M=118#a', 'En la cocina, tu mamá tenía ciento dieciocho. Estaba quemando las arepas.'),
  ('cocina;M=sorprendido@0.5;pp;et:M=118#a', '@M ¿Qué me miras tanto la cabeza? ¿Tengo piojos?'),
  ('cocina;X=riendo@0.5;pp', '@X No, ma. Tienes ciento dieciocho.'),
  ('cocina;M=pensando@0.5;pp;th:¿118 qué?', 'Ella no entendió. Pero se arregló el pelo por si acaso.'),
], mus='comedia', chip=C('5'), amb='cuarto', seed=3)

# 3 EL COLEGIO: Mateo (gag que vuelve) y Bruno, el rival
esc('narr', [
  ('pasillo;MT=riendo@0.5;gente;pm;et:MT=97#a', 'En el colegio, todos tenían número. Mateo, tu mejor amigo: noventa y siete.'),
  ('pasillo;MT=picaro@0.5;pp;et:MT=97#a', '@MT ¿Y el mío qué? Dime que es alto. Dime que es alto.'),
  ('pasillo;X=pensando@0.5;pp', '@X Es… casi cien.'),
  ('pasillo;MT=riendo@0.5;pp;fx:confeti;kw:¡CASI CIEN!', '@MT ¡Casi cien! ¡Eso es casi perfecto!'),
  ('pasillo;K=picaro@0.5;gente;low;et:K=142 IQ#r;sh', 'Y entonces pasó Bruno. Primero en todas las notas. Medalla de matemáticas. Y encima de la cabeza, ciento cuarenta y dos.'),
  ('pasillo;K=picaro@0.5;pp;et:K=142#r', '@K ¿Qué tanto me miras, Xeno? ¿Estás copiando cómo se ve un genio?'),
  ('pasillo;X=enojado@0.5;pp;th:142… claro', 'Todo el pasillo se rio. Y tú, por primera vez, no tenías cómo contestar. Él era más inteligente. Lo decía el número.'),
], mus='tension', chip=C('5'), amb='colegio', seed=4)

# 4 EL CONCURSO Y SOFÍA
esc('narr', [
  ('salon;T=normal@0.5;pm;ui:GRAN FINAL DE PREGUNTAS', 'En clase, el profesor anunció la Gran Final de Preguntas. Por parejas. El premio: un viaje al planetario.'),
  ('salon;K=picaro@0.3;S=normal@0.7;gp;et:K=142#r;et:S=151#v', 'Bruno se volteó de una hacia Sofía. Y ahí lo viste: encima de Sofía decía ciento cincuenta y uno.'),
  ('salon;X=sorprendido@0.5;ojos;kw:151', 'Ciento cincuenta y uno. La chica que te gustaba desde séptimo era más inteligente que el genio del salón.'),
  ('salon;K=picaro@0.5;pp', '@K Sofía, tú y yo. Equipo perfecto. Ganamos sin estudiar.'),
  ('salon;S=pensando@0.5;pp', '@S Gracias, Bruno. Pero ya tengo pareja.'),
  ('salon;S=sonrisa@0.64;X=sorprendido@0.32;gp;sh;kw:¿YO?', 'Y te señaló a ti.'),
  ('salon;X=asustado@0.5;pp;th:¿por qué yo?', 'Bruno te miró como si fueras un error de la naturaleza. Y tú pensaste lo mismo.'),
  ('salon;MT=riendo@0.5;pp;et:MT=97#a', '@MT Tranquilo, hermano. Si necesitan un tercero, yo tengo casi cien.'),
], mus='suave', chip=C('4'), amb='colegio', seed=2)

# 5 ESCALADA 1: hacerse el inteligente
esc('narr', [
  ('biblio;S=normal@0.62;X=decidido@0.32;gp', 'El martes empezaron a practicar en la biblioteca. Y tú decidiste parecer inteligente.'),
  ('biblio;X=picaro@0.5;pp', '@X Este problema es, eh, fenomenológicamente, bastante… cuántico.'),
  ('biblio;S=sorprendido@0.5;pp', '@S ¿Qué?'),
  ('biblio;X=preocupado@0.5;pp;th:ni yo sé', 'No sabías qué significaba. Ella tampoco, porque no significaba nada.'),
  ('biblio;S=riendo@0.5;pp;fx:brillo', 'Y Sofía se rio. No de ti. Contigo. Una risa de verdad, de esas que hacen ruido.'),
  ('biblio;S=sonrisa@0.5;pp;et:S=151#v', '@S Xeno, no tienes que hablar raro. Solo dime lo que ves.'),
  ('biblio;X=pensando@0.5;pm', 'Y resultó que veías cosas. Lento, pero las veías. Cuando ella se trababa en un problema, tú encontrabas el detalle que faltaba.'),
], mus='comedia', chip=C('4'), amb='colegio', seed=3)

# 6 ESCALADA 2: el dato real sobre los genios
esc('narr', [
  ('pasillo;K=picaro@0.5;gente;pm;et:K=142#r', 'Mientras tanto, Bruno no practicaba. Para qué. Todo el mundo le decía genio desde los cinco años.'),
  ('biblio;S=pensando@0.5;pp;et:S=151#v', '@S ¿Sabes qué es lo más raro de Bruno? Nunca intenta nada difícil. Nunca.'),
  ('neutro;nota:Elogiar la inteligencia|Mueller y Dweck, 1998|Los niños eligieron|tareas más fáciles', 'Hay un estudio real sobre eso. En mil novecientos noventa y ocho, dos psicólogas felicitaron a niños de quinto de primaria por un examen.'),
  ('neutro;X=sorprendido@0.5;pp', 'A unos les dijeron: qué inteligente eres. A otros: qué bien te esforzaste.'),
  ('neutro;X=pensando@0.5;pp;th:hmm', 'Los que oyeron qué inteligente eres escogieron después tareas más fáciles. Y cuando fallaron, les fue peor que a los otros. Les daba miedo perder la etiqueta.'),
  ('biblio;S=triste@0.5;pp', '@S A mí me pasaba igual. Por eso ahora estudio todos los días. Hasta tarde.'),
  ('biblio;X=sorprendido@0.5;ojos;kw:¿ELLA ESTUDIA?', 'Ciento cincuenta y uno. Y estudiaba hasta tarde. El número no decía eso.'),
], mus='tension', chip=C('3'), amb='colegio', seed=1)

# 7 ESCALADA 3: Bruno ataca y la duda
esc('narr', [
  ('patio;K=picaro@0.5;X=normal@0.3;gente;gp;et:K=142#r;et:X=100#d', 'El jueves, Bruno te encontró solo en el patio.'),
  ('patio;K=picaro@0.5;pp', '@K Ella te escogió por lástima, ¿sabías? Con un cien vas a hacer que pierda.'),
  ('patio;X=triste@0.5;pp;et:X=100#d', 'Y lo peor es que tenía sentido. Los números no mentían. Cien contra ciento cuarenta y dos.'),
  ('cuarto;nite;X=triste@0.5;pm;et:X=100#d', 'Esa noche casi le escribes a Sofía para salirte del equipo.'),
  ('cuarto;nite;X=pensando@0.5;pp;obj:celu', 'Pero ella te escribió primero. Un dato raro de planetas, como todas las noches esa semana.'),
  ('cuarto;nite;X=riendo@0.5;pp;nota:Venus|su día dura más|que su año', 'En Venus, un día dura más que un año. Venus gira tan lento sobre sí mismo que le da la vuelta al Sol antes de completar un día. Eso también es real.'),
  ('cuarto;nite;X=sonrojado@0.5;ojos', 'Te dormiste con el celular en la mano. Y con la respuesta que ibas a necesitar.'),
], mus='suave', chip=C('1'), amb='noche', seed=2)

# 8 LA FINAL (volvemos al gancho)
esc('narr', [
  ('gimnasio;X=preocupado@0.32;S=decidido@0.5;K=picaro@0.78;gente;gp', 'El viernes, el gimnasio estaba lleno. La final era Bruno contra ustedes dos.'),
  ('gimnasio;K=riendo@0.5;gente;pm;et:K=142#r', 'Bruno contestó rápido las primeras cinco. Sin mirar. Como siempre.'),
  ('gimnasio;S=decidido@0.5;pp;et:S=151#v', 'Sofía contestó las de química. Tú, la del mapa, porque viste el detalle que nadie vio.'),
  ('gimnasio;T=normal@0.5;pm;ui:EMPATE', '@T Empate. Última pregunta. ¿Qué planeta tiene un día más largo que su año?'),
  ('gimnasio;K=asustado@0.5;pp;et:K=142#r;th:¿y si fallo?', 'Y Bruno se congeló. Por primera vez no sabía. Y no se atrevía a adivinar.'),
  ('gimnasio;X=asustado@0.5;ojos;sh;kw:¡BZZZ!', 'Ahí fue cuando apretaste el botón. Al principio no te acordabas de nada.'),
  ('gimnasio;X=pensando@0.5;pp;th:el mensaje…', 'Y entonces te acordaste del mensaje de la noche anterior.'),
  ('gimnasio;X=decidido@0.5;pp', '@X Venus.'),
  ('gimnasio;X=riendo@0.36;S=riendo@0.64;gente;pm;fx:confeti;kw:¡CORRECTO!', 'Correcto. El gimnasio explotó. Mateo gritó tan duro que el profesor le quitó el silbato.'),
], mus='epico', chip=C('0'), amb='colegio', seed=4)

# 9 FINAL: lo que el número no dice
esc('narr', [
  ('patio;K=triste@0.5;pm;et:K=142#r', 'Después, viste a Bruno solo en las escaleras. Con su ciento cuarenta y dos. Y con cara de que el mundo se había acabado.'),
  ('patio;X=normal@0.5;pp', '@X Oye. Si quieres, el lunes practicas con nosotros.'),
  ('patio;K=sorprendido@0.5;pp', '@K ¿Con un cien?'),
  ('patio;X=sonrisa@0.5;pp;kw:CON UN CIEN', '@X Con un cien que te acaba de ganar.'),
  ('azotea;nite;S=sonrisa@0.64;X=sonrojado@0.32;gp', 'Esa tarde, en la azotea, por fin le preguntaste a Sofía por qué te había escogido.'),
  ('azotea;nite;S=sonrojado@0.5;pp', '@S Porque todo el mundo me pregunta qué saqué en el examen. Tú eres el único que me pregunta cómo estoy.'),
  ('azotea;nite;X=sorprendido@0.5;ojos', 'Y te diste cuenta de algo: llevabas un rato sin mirar el número de nadie.'),
  ('azotea;nite;X=riendo@0.36;S=riendo@0.64;ots0;fx:brillo', 'Seguían ahí, flotando. Pero ya no te importaban tanto.'),
], mus='romance', amb='noche', seed=3)

# 10 CIERRE + PREGUNTA (gag de Mateo)
esc('narr', [
  ('comedor;MT=sorprendido@0.6;X=sonrisa@0.32;gp;et:MT=97#a', 'El lunes, Mateo llegó corriendo con una noticia.'),
  ('comedor;MT=riendo@0.5;pp;et:MT=97#a', '@MT ¡Hermano! ¡Hice un test de IQ en internet y me salió doscientos!'),
  ('comedor;X=riendo@0.5;pp;et:MT=97#a', 'Encima de su cabeza seguía diciendo noventa y siete. No le dijiste nada.'),
  ('patio;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿QUERRÍAS SABERLO?', 'Y tú: si pudieras ver el IQ de tu crush antes de la primera cita, ¿lo mirarías? ¿O preferirías no saberlo? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
