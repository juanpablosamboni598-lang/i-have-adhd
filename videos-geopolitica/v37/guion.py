"""v37 · ¿Qué pasaría si pudieras REBOBINAR 10 segundos cada vez que la riegas con tu crush? — motor index37 (= index36 + fx:rebobinar + obj:relojx).
Cambios por la retención del v34 (se iba el 60 % antes de 0:30): gancho de menos de 10 s que plantea la premisa, SIN sting en la intro,
un misterio abierto al cerrar cada escena, unos 5 min. Historia de ficción. Dato real: "efecto del error" (pratfall effect), Elliot Aronson, 1966:
una persona competente que comete un pequeño error (derramar café) resulta más simpática. Se cuenta sin cifras inventadas."""
import json
E = []
def esc(voz, planos, chip=None, sfx=None, amb='cuarto', seed=0, **p):
    words = [len(f.split()) for _, f in planos]; tot = sum(words); acc = 0; fx = [] if sfx is None else sfx
    for (v, f), n in zip(planos, words):
        fr = acc / tot
        if 'fx:rebobinar' in v: fx.append([round(fr + 0.005, 3), 'fallo']); fx.append([round(fr + 0.02, 3), 'whoosh_largo'])
        elif 'kw:' in v or ';sh' in v: fx.append([round(fr + 0.01, 3), 'impacto'])
        elif 'fx:mente' in v or 'fx:brillo' in v: fx.append([round(fr + 0.02, 3), 'brillo'])
        elif 'obj:' in v or 'info:' in v or 'nota:' in v: fx.append([round(fr + 0.02, 3), 'pop'])
        elif ';ojos' in v or ';sil' in v: fx.append([round(fr, 3), 'whoosh_largo'])
        acc += n
    pp = {'esc': None, 'med': None, 'flash': False, 'chip': chip, 'seed': seed}; pp.update(p)
    E.append({'tipo': 'planos', 'titulo': '', 'voz': voz, 'texto': ' '.join(f for _, f in planos), 'amb': amb,
              'planos': [{'v': a, 'f': f} for a, f in planos], 'p': pp, 'sfx': fx})
Q = lambda n: ['QUEDAN', str(n), 'REBOBINADOS']

# 0 GANCHO (< 10 s): el jugo encima de ella, rebobinar, y la amenaza
esc('susp', [
  ('comedor;X=asustado@0.34;S=sorprendido@0.66;gente;pm;sh;fx:jugo;kw:¡SPLASH!', 'Acabas de tirarle el jugo encima a tu crush.'),
  ('comedor;X=decidido@0.5;pp;fx:rebobinar', 'Tranquilo. Puedes rebobinar diez segundos.'),
  ('comedor;X=preocupado@0.5;ojos', 'El problema: solo te queda uno. Y lo peor del día todavía no ha pasado.'),
], chip=Q(1), sfx=[[0.0, 'impacto']], amb='colegio', gancho=True, seed=1)

# 1 INTRO: título + 3 adelantos
esc('narr', [
  ('tit', 'Esto es lo que pasaría si pudieras rebobinar diez segundos cada vez que la riegas con tu crush.'),
  ('calle;X=sonrojado@0.5;pp;tr:flash', 'Un hola que salió mal tres veces.'),
  ('salon;S=picaro@0.5;ojos;tr:flash', 'Una chica que empieza a sospechar.'),
  ('azotea;X=preocupado@0.36;S=sonrisa@0.64;sil;tr:flash', 'Y un secreto que no esperabas.'),
], amb='silencio', seed=2, titulo=['¿QUÉ PASARÍA SI', 'PUDIERAS REBOBINAR', '10 SEGUNDOS?'], titLugar='comedor', titChars=[['X', 'asustado', 0.14], ['S', 'sorprendido', 0.86]])

# 2 CÓMO EMPEZÓ
esc('narr', [
  ('cuarto;X=normal@0.5;gp', 'Todo empezó con un reloj viejo. Era de tu abuelo, y tenía un botón raro que nunca habías tocado. Tu mamá decía que estaba dañado desde siempre.'),
  ('cuarto;X=pensando@0.5;pp;th:¿qué hace esto?', 'Lo giraste, lo sacudiste, le soplaste el polvo. Nada. Parecía un reloj normal, de esos que ya nadie usa.'),
  ('cuarto;obj:reloj10', 'Encima decía: diez. Y una flechita hacia atrás.'),
  ('cocina;X=asustado@0.5;pp;sh;kw:¡CRASH!', 'Esa mañana tumbaste la taza del desayuno. Por reflejo, apretaste el botón.'),
  ('cocina;X=sorprendido@0.5;low;fx:rebobinar', 'Y la taza volvió a la mesa. Entera. Diez segundos antes.'),
  ('cocina;X=pensando@0.5;pp;th:¿diez… rebobinadas?', 'El número del reloj ahora decía nueve. Diez oportunidades por día. Y tú sabías perfectamente en quién las ibas a gastar.'),
], chip=Q(10), amb='cuarto', seed=3)

# 3 LA PARADA DEL BUS
esc('narr', [
  ('calle;X=normal@0.3;S=pensando@0.7;gp', 'Sofía estaba en la parada del bus, como todos los días. Tres años viéndola. Cero palabras.'),
  ('calle;X=sonrojado@0.36;S=sorprendido@0.64;ots1;kw:¿BUENAS NOCHES?', 'Respiraste y le dijiste: hola, buenas… noches. A las siete de la mañana.'),
  ('calle;X=asustado@0.5;pp;fx:rebobinar', 'Rebobinar.'),
  ('calle;X=decidido@0.5;low;sh', 'Segundo intento. Caminaste seguro hacia ella… y te tropezaste con la banca.'),
  ('calle;X=preocupado@0.5;ojos;fx:rebobinar', 'Rebobinar.'),
  ('calle;X=sonrisa@0.36;S=sonrisa@0.64;ots0', 'Tercer intento. Hola, Sofía. Normal. Perfecto. Ella sonrió y te dijo hola.'),
  ('calle;X=riendo@0.36;S=riendo@0.64;gp', 'Hablaron todo el camino. Del profe de matemáticas, de una serie que los dos veían, de un perro que les ladró desde una ventana. Por primera vez en tres años, el bus llegó demasiado rápido.'),
  ('calle;X=pensando@0.5;pp;th:quedan siete…', 'Siete rebobinadas. Y apenas iban a dar las siete y media.'),
], chip=Q(9), amb='ciudad', seed=4)

# 4 LA CLASE
esc('narr', [
  ('salon;T=normal@0.68;X=preocupado@0.3;gente;gp', 'En clase, el profe te pidió leer tu respuesta en voz alta. La tenías escrita… más o menos.'),
  ('salon;X=asustado@0.5;pp;kw:¿CUATRO?', 'Dijiste cuatro. Era cuarenta. Todo el salón se rió.'),
  ('salon;X=decidido@0.5;low;fx:rebobinar', 'Rebobinar. Cuarenta. El profe asintió.'),
  ('salon;X=sonrojado@0.5;pp;th:¿me prestas un lápiz?', 'Luego Sofía te pidió un lápiz y le diste… tu cepillo de dientes. No preguntes por qué lo tenías.'),
  ('salon;X=preocupado@0.5;ojos;fx:rebobinar', 'Rebobinar.'),
  ('salon;S=picaro@0.5;pp', 'Esta vez le diste el lápiz. Pero ella te miró raro. Como si algo no cuadrara.'),
  ('salon;S=pensando@0.5;ojos', 'Dos veces la pillaste mirándote de reojo. Como cuando ves una película por segunda vez y notas que una escena cambió.'),
  ('salon;X=pensando@0.5;pp;th:quedan cinco', 'Cinco rebobinadas. Y ella había empezado a notar algo.'),
], chip=Q(7), amb='colegio', seed=0)

# 5 DATO REAL: el efecto del error
esc('narr', [
  ('patio;X=decidido@0.5;low', 'En el recreo te sentías invencible. Ningún error. Ninguna vergüenza.'),
  ('neutro;nota:Efecto del error|Elliot Aronson, 1966|Alguien que lo hace bien y comete|un pequeño error cae MÁS simpático', 'Pero esto tiene nombre. En 1966, el psicólogo Elliot Aronson hizo un experimento: una persona muy capaz que, al final, derramaba su café, caía más simpática que la misma persona sin el error.'),
  ('patio;X=pensando@0.5;pp;th:¿estoy borrando lo bueno?', 'Y tú estabas borrando justamente eso. Cada error. Cada momento humano.'),
  ('patio;S=riendo@0.66;X=preocupado@0.32;gp', 'Piénsalo: alguien que nunca se equivoca parece de mentira. Y nadie se enamora de alguien de mentira.'),
], chip=Q(5), amb='viento', seed=1)

# 6 EL COMEDOR (llega el gancho)
esc('narr', [
  ('comedor;X=sonrojado@0.3;S=sonrisa@0.6;MT=sorprendido@0.85;gente;gp', 'Al mediodía, Sofía te invitó a sentarte con ella. Con ella. En el comedor. Mateo casi se atraganta con el sándwich.'),
  ('comedor;X=asustado@0.34;S=sorprendido@0.66;pm;sh;fx:jugo;kw:¡SPLASH!', 'Y ahí pasó. El jugo. Encima de ella.'),
  ('comedor;X=preocupado@0.5;ojos;fx:rebobinar', 'Rebobinar. Volviste a intentarlo. Más despacio.'),
  ('comedor;MT=picaro@0.32;S=sorprendido@0.68;pm;sh;fx:jugo;kw:¡OTRA VEZ!', 'Pero Mateo pasó corriendo, te empujó… y el jugo terminó otra vez encima de ella.'),
  ('comedor;X=asustado@0.5;pp;fx:rebobinar', 'Rebobinar. Y otra. Y otra.'),
  ('comedor;S=sonrisa@0.5;pp', 'Ella se rió y te dijo: qué cuidadoso estás hoy. Tú sonreíste, como si no le hubieras tirado el jugo encima cuatro veces seguidas.'),
  ('comedor;X=preocupado@0.5;pp;th:queda una…', 'Cuando por fin salió bien, el reloj decía uno. Una sola rebobinada. Y quedaba toda la tarde.'),
], chip=Q(5), amb='colegio', seed=2)

# 7 LA SOSPECHA
esc('narr', [
  ('biblio;X=normal@0.35;S=pensando@0.66;gp', 'En la biblioteca, Sofía cerró su libro y te miró fijo.'),
  ('biblio;S=picaro@0.5;pp', 'Hoy estás raro, dijo. Todo te sale perfecto. Demasiado perfecto.'),
  ('biblio;S=sonrisa@0.5;pp', 'Como si ensayaras todo antes de hacerlo.'),
  ('biblio;S=sonrojado@0.5;pp', 'Antes eras más gracioso, dijo. Me gustaba cuando te ponías nervioso y decías cosas sin sentido.'),
  ('biblio;X=pensando@0.5;pp;th:¿le gustaba eso?', '¿Le gustaba eso? ¿Justo lo que llevabas todo el día borrando?'),
  ('biblio;X=asustado@0.5;ojos', 'Tragaste saliva. Ella no podía saberlo. ¿O sí?'),
  ('biblio;X=preocupado@0.32;S=sonrisa@0.68;ots0', 'Te dijo: nos vemos en la azotea a las seis. Tengo que contarte algo. Y se fue sin explicar nada.'),
], chip=Q(1), amb='cuarto', seed=3)

# 8 LA AZOTEA: el giro
esc('narr', [
  ('azotea;X=decidido@0.5;low', 'A las seis, el cielo estaba naranja. Era ahora o nunca.'),
  ('azotea;X=preocupado@0.36;S=pensando@0.64;gp', 'Ella se quedó callada. Tú también. El viento le movía el pelo, y el reloj pesaba en tu muñeca como una piedra.'),
  ('azotea;X=sonrojado@0.36;S=sonrisa@0.64;ots1;kw:¿EL ATARDECER?', 'Sofía, me gus… me gusta… el atardecer.'),
  ('azotea;X=asustado@0.5;pp;obj:reloj1', 'El dedo ya estaba en el botón. La última rebobinada.'),
  ('azotea;X=decidido@0.5;ojos', 'Pero esta vez no lo apretaste. Respiraste y lo dijiste mal, rojo y temblando: me gustas. Desde hace tres años.'),
  ('azotea;S=riendo@0.5;pp', 'Ella se rió. No de ti. Contigo. Me encanta cuando te pones así, dijo. Así eres tú.'),
  ('azotea;S=picaro@0.5;pp;obj:reloj0;kw:¿OTRO RELOJ?', 'Y te mostró su muñeca. Un reloj igualito al tuyo. En cero.'),
  ('azotea;S=sonrojado@0.5;pp', 'Yo también tengo uno, dijo. Gasté las diez rebobinadas hoy. Todas para volver a escucharte decir hola.'),
  ('azotea;X=riendo@0.36;S=riendo@0.64;sil;fx:brillo', 'Ninguno de los dos había sido perfecto. Y por eso funcionó.'),
], chip=Q(1), amb='viento', seed=4)

# 9 CIERRE + PREGUNTA
esc('narr', [
  ('entrada;X=riendo@0.32;S=riendo@0.68;gente;gp', 'Al día siguiente, los dos relojes se quedaron en el cajón.'),
  ('pasillo;MT=sorprendido@0.5;pp;gente', 'Mateo les preguntó qué les pasaba. Nada, dijo Sofía. Solo dejamos de ensayar.'),
  ('pasillo;X=sonrojado@0.36;S=riendo@0.64;ots1', 'Y cuando volviste a regarte el jugo encima, ella solo se rió y te pasó una servilleta.'),
  ('azotea;nite;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿LO BORRARÍAS?', 'Y tú: si pudieras rebobinar diez segundos con tu crush, ¿qué momento borrarías? ¿O lo dejarías igual? Te leo en los comentarios.'),
], amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras')
