"""v46 · ¿Qué pasaría si pudieras ver cuánto te QUIEREN todos? — motor v42 (indexV46 = indexV45 con data46).
Inicio nuevo (CLAUDE.md): premisa + consecuencia en la frase 1, peligro antes del s15, sin tarjeta de título,
misterio abierto (¿por qué Mateo baja a 3 %?) que se resuelve al final. Viene del gancho de parte 2 de v45 (Mateo miraba a Valeria).
Miniatura del dueño: Sofía con TE QUIERE 100 % (kabedon), Xeno rojo contra los casilleros, Mateo 3 %. Romance con buen gusto.
Historia de ficción. Datos reales:
- Boothby, Cooney, Sandstrom y Clark, 2018 (Psychological Science, "liking gap"): después de conversar con un
  desconocido, la gente cree que le cayó peor al otro de lo que de verdad le cayó.
- Hall, 2019 (Journal of Social and Personal Relationships): unas 50 h juntos para pasar de conocido a amigo casual,
  unas 90 h para ser amigos y más de 200 h para un amigo cercano."""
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

# 0 INICIO NUEVO: premisa + consecuencia en la frase 1, peligro antes del segundo 15
esc('susp', [
  ('pasillo;S=sonrojado@0.5;pp;et:S=TE QUIERE 99%#m;kw:¿99%?;sh', 'Imagina que puedes ver cuánto te quiere cada persona… y la chica que te gusta está al noventa y nueve por ciento.'),
  ('pasillo;X=sorprendido@0.5;pp;th:debe ser un error', 'Y tú estás seguro de que es un error.'),
  ('pasillo;MT=enojado@0.5;pp;et:MT=TE QUIERE 3%#v;kw:3%', 'Porque tu mejor amigo, el que te conoce desde los seis años, está al tres por ciento. Y bajando.'),
  ('pasillo;X=asustado@0.5;pp;ui:¿Y SI LLEGA A 0?', 'Si llega a cero, lo pierdes. Y no tienes ni idea de qué hiciste.'),
], mus='epico', amb='colegio', gancho=True, seed=1)

# 1 LOS NÚMEROS APARECEN (salto de una frase)
esc('narr', [
  ('cocina;M=sonrisa@0.5;pp;et:M=TE QUIERE 100%#m', 'Todo empezó el lunes. Tu mamá: cien por ciento. Obvio.'),
  ('cocina;M=sorprendido@0.5;pp;et:M=TE QUIERE 94%#m;kw:-6', 'Hasta que le dijiste que se te olvidó sacar la basura. Noventa y cuatro.'),
  ('cocina;X=riendo@0.5;pp', 'Y lo entendiste: el número muestra cuánto te quiere cada persona. En tiempo real. Sube, baja, y no perdona nada.'),
  ('salon;T=normal@0.5;pp;et:T=TE QUIERE 0%#v;kw:0%', 'En el colegio, el profe de matemáticas: cero.'),
  ('salon;X=decidido@0.5;pp', 'Le entregaste la tarea. Completa. A tiempo. Con tu nombre escrito bien.'),
  ('salon;T=pensando@0.5;pp', '@T ¿La hiciste tú? ¿Solo? ¿Sin ayuda de tu mamá?'),
  ('salon;T=sorprendido@0.5;pp;et:T=TE QUIERE 1%#v;kw:+1', 'Uno por ciento. Fue el mejor día de tu vida académica.'),
], mus='comedia', amb='colegio', seed=2)

# 2 SOFÍA EN 99 % (gag: "el poder está roto")
esc('narr', [
  ('salon;S=sonrisa@0.5;pm;sh', 'Y entonces entró Sofía.'),
  ('salon;S=sonrojado@0.5;pp;et:S=TE QUIERE 99%#m', 'Noventa y nueve. Encima de su cabeza. Mirándote.'),
  ('salon;X=pensando@0.5;pp;th:está roto', '@X No. Imposible. El poder está roto.'),
  ('salon;S=sonrisa@0.5;pp', '@S Hola, Xeno. Te guardé un puesto.'),
  ('salon;X=sonrojado@0.5;pp;kw:ROTO', '@X Gracias. Digo… hola. Digo… ¿por qué?'),
  ('salon;S=riendo@0.5;pp;et:S=TE QUIERE 99%#m', '@S Porque eres el único que se ríe de los chistes del profe. Alguien tiene que hacerlo.'),
  ('salon;X=preocupado@0.5;pm', 'Te sentaste a su lado sin respirar. Y te repetiste mil veces que era un error. Porque si no era un error, era demasiado bueno para ser verdad.'),
], mus='comedia', amb='colegio', seed=3)

# 3 MATEO BAJANDO + dato 1
esc('tension', [
  ('comedor;MT=enojado@0.5;gente;pm;et:MT=TE QUIERE 3%#v', 'En el almuerzo buscaste a Mateo. Se sentó en otra mesa.'),
  ('comedor;X=preocupado@0.5;pp', '@X ¿Estás bravo conmigo? Te guardé la mitad de mi sánduche.'),
  ('comedor;MT=enojado@0.5;pp', '@MT Quédatela. Ya no tengo hambre.'),
  ('comedor;X=sorprendido@0.5;pp;kw:¿SIN HAMBRE?', 'Mateo. Sin hambre. Eso no había pasado nunca. Ni cuando se cayó del columpio en tercero.'),
  ('comedor;MT=enojado@0.5;pp;et:MT=TE QUIERE 2%#v;kw:2%', '@MT No. Estoy perfecto. Perfectamente bien.'),
  ('comedor;X=asustado@0.5;pp;th:2 %', 'Dos. Mateo, el que compartía todo contigo menos sus papas, en dos.'),
  ('comedor;X=pensando@0.5;pm;kw:NOS CAEMOS MEJOR', 'Y esto es real: en dos mil dieciocho, unos psicólogos pusieron a desconocidos a conversar. Después, casi todos creyeron que le habían caído peor al otro de lo que de verdad le cayeron. Siempre nos queremos más de lo que creemos.'),
  ('comedor;X=sonrojado@0.5;pp;th:¿entonces el 99?', 'O sea… que el noventa y nueve de Sofía a lo mejor no era un error.'),
], mus='tension', amb='colegio', seed=4)

# 4 BRUNO EN 50 % Y VALERIA
esc('narr', [
  ('pasillo;K=picaro@0.5;pp;et:K=TE QUIERE 50%#d;kw:50%', 'En el pasillo, Bruno. El mismo Bruno que la semana pasada tenía cien por ciento de celos de ti. Ahora: cincuenta.'),
  ('pasillo;K=picaro@0.5;pp', '@K Te odio, nerd. Pero te respeto. Me ayudaste con Valeria.'),
  ('pasillo;X=riendo@0.5;pp', 'Cincuenta por ciento odio, cincuenta respeto. Es lo más bonito que Bruno le ha dicho a alguien.'),
  ('pasillo;C=sonrisa@0.5;pp;et:C=TE QUIERE 80%#m', '@C ¡Xeno! Gracias por lo de la semana pasada. Eres el mejor celestino del colegio.'),
  ('pasillo;X=sonrojado@0.5;pp;th:¿celestino?', '@X De nada. Creo. No sé qué es un celestino, pero de nada.'),
  ('pasillo;K=riendo@0.42;C=sonrisa@0.58;pm', 'Bruno y Valeria se fueron juntos. Y en la puerta del salón viste a Mateo mirándolos.'),
  ('pasillo;MT=triste@0.5;pp;et:MT=TE QUIERE 1%#v;kw:1%;sh', 'Uno por ciento.'),
], mus='comedia', amb='colegio', seed=5)

# 5 LAS PISTAS + dato 2
esc('tension', [
  ('biblio;X=pensando@0.5;pm;th:¿qué pasó el lunes?', 'Esa tarde, en la biblioteca, juntaste las pistas. Mateo estaba bien el viernes. El lunes, ya no.'),
  ('biblio;X=sorprendido@0.5;pp;kw:EL LUNES', 'Y el lunes fue el día en que Bruno empezó a molestar a Mateo con Valeria. Delante de todos.'),
  ('biblio;X=asustado@0.5;pp;th:cree que fui yo', 'Mateo solo le había contado a una persona que le gustaba Valeria. A ti. Por eso estaba en uno. Creía que lo habías traicionado.'),
  ('biblio;X=preocupado@0.5;pm;kw:200 HORAS', 'Y esto también es real: en dos mil diecinueve, un investigador calculó que se necesitan unas cincuenta horas juntos para ser amigos casuales, noventa para ser amigos y más de doscientas para un amigo cercano.'),
  ('biblio;X=triste@0.5;pp;th:+2000 horas', 'Tú y Mateo llevan más de dos mil. Y estaban a punto de perderlas por un secreto que tú nunca contaste.'),
], mus='tension', amb='cuarto', seed=6)

# 6 EL MISTERIO SE RESUELVE: Mateo a 100 %
esc('narr', [
  ('patio;X=decidido@0.42;MT=enojado@0.58;pm;et:MT=TE QUIERE 1%#v', 'Lo encontraste en las gradas.'),
  ('patio;MT=enojado@0.5;pp', '@MT Eras el único que sabía. Y al día siguiente, Bruno lo sabía.'),
  ('patio;X=decidido@0.5;pp', '@X Yo no le dije nada. Te lo juro por mi gorra. Bruno leyó tu cuaderno. Escribiste su nombre con corazones en la última página. Mateo, en la última página.'),
  ('patio;MT=sorprendido@0.5;pp;th:¡el cuaderno!', 'Silencio. Mateo abrió el cuaderno. Ahí estaba. Valeria, con tres corazones y una flecha.'),
  ('patio;MT=riendo@0.5;pp;et:MT=TE QUIERE 100%#m;fx:brillo;kw:100%', 'Cien por ciento. De golpe.'),
  ('patio;MT=riendo@0.42;X=riendo@0.58;pm', '@MT Perdón. Te debo una papa. Una sola.'),
], mus='suave', amb='colegio', seed=7)

# 7 CLÍMAX: Sofía al 100 % (casilleros, con buen gusto)
esc('susp', [
  ('pasillo;X=sonrisa@0.5;pm', 'Al salir, ibas tan feliz que no la viste venir. Ibas tarareando. Mal. Muy mal.'),
  ('pasillo;X=sonrojado@0.42;S=picaro@0.56!senala;pm;sh', 'Sofía puso la mano en el casillero, justo al lado de tu cabeza.'),
  ('pasillo;S=picaro@0.5;pp', '@S Llevas toda la semana mirándome la cabeza. ¿Qué tengo? ¿Un piojo?'),
  ('pasillo;X=sonrojado@0.5;pp;th:¡dile algo!', '@X Es que… el poder… digo… tienes un número. Y creo que está roto.'),
  ('pasillo;S=sonrisa@0.5;pp', '@S ¿Qué número?'),
  ('pasillo;X=sonrojado@0.5;pp', '@X Noventa y nueve.'),
  ('pasillo;S=sonrojado@0.5;pp;et:S=TE QUIERE 100%#m;fx:brillo;kw:¿100%?!', '@S No está roto. Está desactualizado.'),
  ('pasillo;X=asustado@0.5;ojos', 'Cien. El número parpadeó, se llenó de chispas y se rompió como un vidrio.'),
], mus='triste', amb='silencio', seed=8)

# 8 CIERRE + pregunta doble + parte 2
esc('narr', [
  ('pasillo;S=riendo@0.42;X=sonrojado@0.58;pm', 'Ella se fue riéndose. Tú te quedaste pegado al casillero un buen rato, con la cara del color de un tomate.'),
  ('pasillo;X=pensando@0.5;pp;th:desactualizado', 'Desactualizado. O sea que el noventa y nueve era de antes. De antes de que se lo dijeras.'),
  ('pasillo;X=sorprendido@0.5;pp;fx:espejo;et:X=TE QUIERE 100%#m', 'Y en el vidrio de la puerta, encima de tu propia cabeza, apareciste tú. Cien. Por ella.'),
  ('pasillo;MT=picaro@0.5;pp;et:MT=TE QUIERE 100%#m', '@MT Hermano. Tu número se ve desde la cancha.'),
  ('pasillo;K=enojado@0.5;pp;et:K=TE QUIERE 0%#v;kw:¿PARTE 2?', 'Al día siguiente, alguien te miraba desde el fondo del salón con cero por ciento. Cero exacto. Y no era Bruno. Pero eso es otra historia.'),
  ('patio;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿Y TÚ?', 'Y tú: ¿qué número crees que tienes con tu crush? ¿Y con tu mejor amigo? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
