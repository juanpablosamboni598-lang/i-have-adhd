"""v38 · ¿Qué pasaría si TODO lo que desearas en voz alta se hiciera REALIDAD por 24 horas? — motor index38 (= index37 + fx:deseo + obj:pastel).
Formato nuevo tras el diagnóstico del canal (vidIQ, 1 dic): la mitad se iba a los 19 s y se veía 14–26 % del video.
Reglas: premisa en la 1.ª frase, algo nuevo cada 3–5 s en los primeros 30 s, CERO contexto antes de 0:30, pregunta abierta desde el
segundo 1 (¿obligará a su crush a quererlo?) que se responde al final, 3 escaladas (fácil → dinero/poder → peligro), unos 10–11 min.
Historia de ficción. Dato real: efecto Pigmalión, Rosenthal y Jacobson, 1968 (alumnos elegidos al azar presentados como "prometedores"
mejoraron más en promedio, sobre todo los más pequeños). Se cuenta sin cifras inventadas."""
import json
E = []
def esc(voz, planos, chip=None, sfx=None, amb='cuarto', seed=0, **p):
    words = [len(f.split()) for _, f in planos]; tot = sum(words); acc = 0; fx = [] if sfx is None else sfx
    for (v, f), n in zip(planos, words):
        fr = acc / tot
        if 'fx:deseo' in v: fx.append([round(fr + 0.005, 3), 'brillo']); fx.append([round(fr + 0.02, 3), 'whoosh_largo'])
        elif 'kw:' in v or ';sh' in v: fx.append([round(fr + 0.01, 3), 'impacto'])
        elif 'fx:brillo' in v or 'fx:monedas' in v or 'fx:confeti' in v: fx.append([round(fr + 0.02, 3), 'brillo'])
        elif 'obj:' in v or 'info:' in v or 'nota:' in v or 'fx:examen' in v: fx.append([round(fr + 0.02, 3), 'pop'])
        elif ';ojos' in v or ';sil' in v: fx.append([round(fr, 3), 'whoosh_largo'])
        acc += n
    pp = {'esc': None, 'med': None, 'flash': False, 'chip': chip, 'seed': seed}; pp.update(p)
    E.append({'tipo': 'planos', 'titulo': '', 'voz': voz, 'texto': ' '.join(f for _, f in planos), 'amb': amb,
              'planos': [{'v': a, 'f': f} for a, f in planos], 'p': pp, 'sfx': fx})
Q = lambda n: ['QUEDAN', n, 'DE DESEOS']

# 0 GANCHO (premisa en la 1.ª frase + pregunta abierta)
esc('susp', [
  ('patio;X=sorprendido@0.5;gente;pm;sh;fx:monedas;kw:¡LLUEVE DINERO!', 'Dijiste en voz alta: ojalá lloviera dinero. Y empezó a llover dinero en el colegio.'),
  ('patio;X=decidido@0.5;pp;fx:deseo', 'Hoy, todo lo que desees en voz alta se vuelve realidad.'),
  ('fiesta;nite;X=preocupado@0.36;S=sonrisa@0.64;ojos', 'Y esta noche vas a estar a una sola frase de obligar a tu crush a enamorarse de ti.'),
], mus='epico', chip=Q('14 h'), sfx=[[0.0, 'impacto']], amb='colegio', gancho=True, seed=1)

# 1 INTRO: título + 3 adelantos
esc('narr', [
  ('tit', 'Esto es lo que pasaría si todo lo que desearas en voz alta se hiciera realidad durante veinticuatro horas.'),
  ('salon;X=riendo@0.5;pp;tr:flash', 'Un examen de una sola pregunta.'),
  ('pasillo;X=asustado@0.5;gente;sil;tr:flash', 'Un deseo que te dejó completamente solo.'),
  ('fiesta;nite;S=sorprendido@0.5;ojos;tr:flash', 'Y una frase que no te atreviste a terminar.'),
], mus='tension', amb='silencio', seed=2, titulo=['¿QUÉ PASARÍA SI', 'TUS DESEOS SE VOLVIERAN', 'REALIDAD?'], titLugar='patio', titChars=[['X', 'sorprendido', 0.14], ['S', 'sonrisa', 0.86]])

# 2 CÓMO EMPEZÓ
esc('narr', [
  ('noche;obj:pastel', 'Todo empezó a medianoche, el día de tu cumpleaños. Tu mamá te trajo un pastelito con una sola vela.'),
  ('noche;M=sonrisa@0.62;X=normal@0.32;gp', 'Pide un deseo, te dijo. Pero pídelo bien.'),
  ('noche;X=riendo@0.5;pp;th:¿pedirlo bien?', 'Tú te reíste y soplaste. Ojalá todo lo que diga se haga realidad, dijiste. Por molestar.'),
  ('noche;X=sorprendido@0.5;ojos;fx:brillo', 'La vela se apagó sola. Y por un segundo, el humo brilló dorado.'),
  ('cocina;X=pensando@0.5;pm', 'A la mañana siguiente, en el desayuno, solo había arepa. Medio dormido, murmuraste: ojalá hubiera pizza.'),
  ('cocina;X=sorprendido@0.5;low;fx:deseo;kw:¿PIZZA?', 'Y en tu plato apareció una pizza. Caliente. Con el queso todavía derritiéndose.'),
  ('cocina;M=sorprendido@0.5;pp', 'Tu mamá miró la pizza, te miró a ti, y dijo: yo no compré eso.'),
  ('cuarto;X=pensando@0.5;pp;th:¿todo lo que deseo?', 'Probaste otra vez frente al espejo. Ojalá mi pelo se viera bien. Y por primera vez en tu vida, el remolino se rindió.'),
  ('cuarto;X=decidido@0.5;low', 'La regla era sencilla: si empezaba con ojalá, se cumplía. Y el deseo duraba hasta la siguiente medianoche.'),
  ('cuarto;X=picaro@0.5;pp;th:hoy mando yo', 'Diecisiete horas por delante. Y una lista larguísima de deseos.'),
], mus='magia', chip=Q('17 h'), amb='cuarto', seed=3)

# 3 ESCALADA 1: deseos pequeños en el colegio
esc('narr', [
  ('calle;X=riendo@0.5;gp', 'Ojalá el bus llegara ya, dijiste en la esquina. Llegó. Vacío. Con el asiento de la ventana libre.'),
  ('salon;T=normal@0.68;X=preocupado@0.3;gente;gp', 'En el colegio había examen de química. Y tú no habías estudiado nada.'),
  ('salon;X=pensando@0.5;pp;th:ojalá fuera fácil…', 'Así que lo susurraste: ojalá el examen fuera fácil.'),
  ('salon;fx:examen', 'El profe repartió las hojas. Tenían una sola pregunta: ¿cómo te llamas?'),
  ('salon;T=sorprendido@0.5;pp;kw:¿QUÉ?', 'El profe juraba que él no había escrito eso.'),
  ('salon;MT=riendo@0.5;pp', 'Mateo, tu mejor amigo, se volteó con los ojos enormes. Tú solo le guiñaste un ojo.'),
  ('salon;S=pensando@0.5;pp', 'Pero en la fila de al lado, Sofía no se reía. Te estaba mirando. Como si supiera exactamente lo que acababas de hacer.'),
  ('salon;X=sonrojado@0.5;ojos', 'Sofía. La chica que te gusta desde séptimo. Con la que nunca habías hablado más de dos frases seguidas.'),
  ('salon;X=pensando@0.5;pp;th:¿y si deseo que…?', 'Y ahí se te ocurrió la idea más peligrosa del día. Pero primero querías algo más grande.'),
], mus='comedia', chip=Q('15 h'), amb='colegio', seed=4)

# 4 ESCALADA 2: el dinero y la fama (paga el gancho)
esc('narr', [
  ('patio;X=decidido@0.5;low;gente', 'En el recreo, frente a todo el colegio, te subiste a una banca y levantaste las manos.'),
  ('patio;MT=preocupado@0.5;pp', 'Mateo te dijo: no te atrevas. Y tú dijiste: ojalá lloviera dinero.'),
  ('patio;X=sorprendido@0.4;MT=riendo@0.72;gente;gp;sh;fx:monedas;kw:¡LLUEVE DINERO!', 'Y llovió. Monedas por todas partes. Rebotando en el piso, en las canecas, en la cabeza del coordinador.'),
  ('patio;MT=riendo@0.5;gente;pm;fx:monedas', 'Todos gritaban con las manos llenas. Mateo se llenó la maleta hasta que ya no cerraba.'),
  ('pasillo;X=riendo@0.5;gente;gp', 'En una hora eras famoso. Todos tenían un deseo para ti.'),
  ('pasillo;MT=picaro@0.5;pp;th:soy tu mánager', 'Mateo se nombró tu mánager. Cobraba por pedirte deseos. En monedas. Las mismas que tú habías hecho llover.'),
  ('pasillo;X=riendo@0.36;S=pensando@0.64;ots1', 'Pero cuando pasaste al lado de Sofía, ella no te pidió nada. Solo te preguntó: ¿y tú qué quieres de verdad?'),
  ('pasillo;X=pensando@0.5;pp;th:¿qué quiero de verdad?', 'Te quedaste callado. Tenías todo el poder del mundo. Y no supiste qué contestar.'),
  ('pasillo;T=enojado@0.5;pp;kw:¡A RECTORÍA!', 'Entonces apareció el rector. Alguien le había contado lo de las monedas. Y te mandó a su oficina.'),
], mus='fiesta', chip=Q('14 h'), amb='colegio', seed=0)

# 4b LOS DESEOS DE LOS DEMÁS (el poder se sale de control)
esc('narr', [
  ('gimnasio;MT=picaro@0.5;gente;pm', 'Camino a rectoría, Mateo ya tenía una fila de clientes. Y tú, emocionado, cumplías deseos.'),
  ('gimnasio;X=riendo@0.5;pp;fx:deseo', 'Ojalá el equipo ganara el partido de hoy, pidió el capitán. Concedido.'),
  ('gimnasio;gente;X=sorprendido@0.5;gp;sh;kw:¡40 A 0!', 'Ganaron cuarenta a cero. El otro equipo pidió revisar el balón. Dos veces.'),
  ('comedor;X=riendo@0.5;gente;pm;fx:deseo', 'Ojalá el comedor sirviera postre todos los días, pidió una niña de sexto. Concedido.'),
  ('comedor;X=pensando@0.5;pp;th:esto se está saliendo…', 'Y entonces alguien pidió que su gato pudiera hablar. Concedido también.'),
  ('comedor;X=asustado@0.5;pp;sh;kw:¡MIAU… QUÉ ABURRIDOS!', 'Media hora después, el gato estaba en la ventana del salón de profesores, diciéndoles a todos exactamente lo que pensaba de ellos.'),
  ('comedor;X=preocupado@0.5;ojos', 'Ahí entendiste algo: cada deseo traía cosas que nadie había pedido. Y ya no había forma de borrarlas.'),
], mus='comedia', chip=Q('14 h'), amb='colegio', seed=3)

# 5 DATO REAL: efecto Pigmalión
esc('narr', [
  ('pasillo;X=pensando@0.5;pm', 'Afuera de rectoría pensaste algo raro: las palabras cambian las cosas, incluso sin magia.'),
  ('neutro;nota:Efecto Pigmalión|Rosenthal y Jacobson, 1968|Si alguien espera más de ti,|tiendes a rendir más', 'Y hay un experimento real sobre eso. En 1968, los psicólogos Robert Rosenthal y Lenore Jacobson le dijeron a unos profesores que ciertos alumnos iban a mejorar muchísimo. Pero esos alumnos habían sido elegidos al azar.'),
  ('neutro;X=sorprendido@0.5;pp', 'Aun así, al final del año, esos niños mejoraron más que sus compañeros, sobre todo los más pequeños. Lo que los profes esperaban de ellos se volvió, en parte, realidad.'),
  ('pasillo;X=pensando@0.5;pp;th:las palabras pesan', 'Tus palabras, ese día, tenían magia de verdad. Y eso, de repente, te dio un poquito de miedo.'),
], mus='suave', chip=Q('13 h'), amb='viento', seed=1)

# 6 ESCALADA 3: el peligro (un deseo mal dicho)
esc('narr', [
  ('salon;T=enojado@0.66;X=preocupado@0.32;gp', 'El rector te regañó diez minutos seguidos. Que iba a llamar a tus papás.'),
  ('pasillo;X=enojado@0.5;pp;sh', 'Y tú saliste de ahí rojo de rabia, diciendo lo peor que podías decir ese día.'),
  ('pasillo;X=enojado@0.5;ojos;fx:deseo;kw:¡DÉJENME EN PAZ!', 'Ojalá todos me dejaran en paz.'),
  ('pasillo;X=preocupado@0.5;gente;gp', 'Y el pasillo se quedó en silencio. La gente seguía ahí… pero nadie te miraba. Nadie te escuchaba.'),
  ('pasillo;MT=normal@0.5;pp', 'Mateo pasó a tu lado como si no existieras. Le gritaste su nombre. Ni siquiera parpadeó.'),
  ('comedor;X=triste@0.5;gente;pm', 'En el comedor te sentaste solo. Nadie te pidió nada. Era justo lo que habías pedido.'),
  ('comedor;X=triste@0.5;ojos', 'Y era horrible.'),
  ('biblio;S=pensando@0.5;gp', 'Fuiste a buscar a Sofía a la biblioteca. Le hablaste. Le moviste la mano frente a la cara. Nada.'),
  ('biblio;X=llorando@0.5;pp;th:¿y si es para siempre?', 'Entonces viste el reloj de la pared: las cinco de la tarde. ¿Y si a medianoche el deseo se quedaba así para siempre?'),
  ('biblio;X=decidido@0.5;low', 'Tenías que arreglarlo. Primero lo intentaste rápido: ojalá Mateo me viera.'),
  ('patio;MT=asustado@0.5;pp;sh;kw:¡UN FANTASMA!', 'Y Mateo te vio. Solo a ti: ahora no veía a nadie más. Salió corriendo y gritando que había un fantasma.'),
  ('patio;X=preocupado@0.5;pp;fx:deseo', 'Ojalá Mateo volviera a ver a todo el mundo, dijiste rápido. Y Mateo se calmó… pero a ti tampoco te veía.'),
  ('biblio;X=pensando@0.5;pp;th:piensa cada palabra', 'Esta vez no podías equivocarte. Una palabra mal dicha y podías empeorarlo todo.'),
  ('biblio;X=decidido@0.5;pp;fx:deseo', 'Respiraste y lo dijiste despacio: ojalá todos volvieran a verme. Como me veían esta mañana. Sin monedas, sin deseos. Solo yo.'),
  ('biblio;S=sorprendido@0.5;pp;kw:¿DE DÓNDE SALISTE?', 'Sofía dio un brinco. ¿De dónde saliste?, te preguntó. Y nunca te había alegrado tanto que alguien te viera.'),
], mus='triste', chip=Q('7 h'), amb='colegio', seed=2)

# 7 LA BIBLIOTECA y la tentación
esc('narr', [
  ('biblio;X=sonrojado@0.36;S=sonrisa@0.64;ots0', 'Se quedaron hablando hasta que cerraron la biblioteca. Hablando de verdad. Sin un solo deseo.'),
  ('biblio;S=picaro@0.5;pp', 'Hoy hiciste llover dinero, te dijo. Y aun así te veías más triste que nunca.'),
  ('biblio;X=pensando@0.5;pp;th:ella sí lo notó', 'Nadie más lo había notado. Solo ella.'),
  ('biblio;S=sonrisa@0.5;pp', 'Esta noche es la fiesta de fin de año, te dijo. Vas a ir, ¿no?'),
  ('biblio;X=sonrojado@0.5;ojos', 'Dijiste que sí antes de pensarlo. Sin ojalá. Sin magia.'),
  ('entrada;MT=picaro@0.5;pp;th:solo dilo', 'A la salida, Mateo te agarró del brazo. Te quedan seis horas, dijo. Solo di: ojalá Sofía estuviera enamorada de mí. Y listo.'),
  ('entrada;X=preocupado@0.5;pp;th:¿y si lo digo?', 'Sonaba tan fácil. Una frase. Tres años de nervios resueltos en tres segundos.'),
], mus='romance', chip=Q('6 h'), amb='cuarto', seed=3)

# 8 LA FIESTA: el clímax
esc('narr', [
  ('fiesta;nite;gente;X=normal@0.5;gp;fx:confeti', 'La fiesta estaba llena. Luces, música, confeti. Y Sofía, al fondo, riéndose con sus amigas.'),
  ('fiesta;nite;MT=picaro@0.5;pp;th:¡dilo ya!', 'Mateo, desde la pista, te hacía señas como loco. Con los labios te decía: dilo, dilo, dilo.'),
  ('fiesta;nite;S=riendo@0.5;pp', 'Sofía bailaba fatal. Se reía de sí misma, se tropezaba, y no le importaba nada. A ti te pareció lo más bonito del mundo.'),
  ('fiesta;nite;X=pensando@0.5;pp;th:las 11:58…', 'Faltaban dos minutos para la medianoche. Dos minutos de poder.'),
  ('fiesta;nite;X=preocupado@0.36;S=sonrisa@0.64;ots1', 'Caminaste hacia ella. Ella te sonrió. Y abriste la boca.'),
  ('fiesta;nite;X=decidido@0.5;ojos;kw:OJALÁ SOFÍA…', 'Ojalá Sofía…'),
  ('fiesta;nite;X=pensando@0.5;pp;th:sería de mentira', 'Y te detuviste. Porque si lo decías, nunca ibas a saber si lo que ella sintiera era de verdad. Como las monedas. Algo que no te ganaste.'),
  ('fiesta;nite;S=sorprendido@0.5;pp', '¿Ojalá Sofía qué?, te preguntó.'),
  ('fiesta;nite;X=sonrojado@0.5;ojos', 'Entonces el reloj dio las doce. Y lo dijiste igual. Pero sin ojalá: me gustas. Desde séptimo.'),
  ('fiesta;nite;X=asustado@0.5;pp', 'El poder ya se había acabado. Lo que pasara ahora era completamente real.'),
  ('fiesta;nite;S=sonrojado@0.5;pp', 'Sofía se quedó callada un segundo eterno. Y luego sonrió.'),
  ('fiesta;nite;S=picaro@0.5;pp;kw:¿POR QUÉ PARASTE?', 'Te vi empezar esa frase, te dijo. ¿Por qué paraste?'),
  ('fiesta;nite;X=sonrisa@0.36;S=sonrisa@0.64;ots0', 'Porque si pasa, quiero que sea de verdad, le dijiste.'),
  ('fiesta;nite;X=riendo@0.36;S=riendo@0.64;sil;fx:brillo', 'Pues sí pasa, te dijo ella. Desde hace rato.'),
], mus='romance', chip=Q('2 min'), amb='fiesta', seed=4)

# 9 CIERRE + PREGUNTA
esc('narr', [
  ('entrada;X=riendo@0.32;S=riendo@0.68;gente;gp', 'Al día siguiente, Mateo intentó pagar en la tienda con sus monedas mágicas. Nadie se las recibió.'),
  ('cocina;M=sonrisa@0.6;X=sonrisa@0.32;gp', 'Y en tu casa, tu mamá te preguntó: ¿pediste bien tu deseo?'),
  ('cocina;X=sonrisa@0.5;pp', 'Le dijiste que sí. Que el mejor deseo del día fue el que no pediste.'),
  ('azotea;nite;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿CUÁL PEDIRÍAS?', 'Y tú: si tuvieras veinticuatro horas de deseos, ¿cuál sería el primero? ¿Y cuál nunca dirías en voz alta? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras')
