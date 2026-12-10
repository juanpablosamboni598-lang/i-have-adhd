"""v45 · ¿Qué pasaría si pudieras ver los CELOS de todos? — motor v42 (indexV45 = index42 con data45 + VALERIA = personaje C).
PRIMER VIDEO CON EL INICIO NUEVO (CLAUDE.md, 10 dic 2026): premisa + consecuencia en la frase 1, problema antes del s15,
sin tarjeta de título ni adelantos, misterio abierto (¿por qué Bruno tiene 100 % de celos de ti?) y gancho de parte 2.
Pícaro con buen gusto, nunca sexual. Gag que vuelve: Sofía jura "no me importa" y su número sube.
Historia de ficción. Datos reales:
- Hart, Carrington y colegas (Infancy, 2002): bebés de 6 meses se alteraban más cuando su mamá le prestaba atención
  a un muñeco con forma de bebé que cuando leía un libro en voz alta.
- Harris y Prouvost, 2014 (PLOS ONE): perros empujaban y se metían en medio más cuando su dueño acariciaba
  un perro de peluche que se movía que cuando atendía otros objetos."""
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

# 0 INICIO NUEVO: premisa + consecuencia en la frase 1, problema antes del segundo 15
esc('susp', [
  ('pasillo;S=enojado@0.5;pp;et:S=CELOS 97%#r;kw:¿CELOSA?;sh', 'Imagina que puedes ver los celos de todos encima de su cabeza… y la chica que te gusta acaba de llegar al noventa y siete por ciento. Por tu culpa.'),
  ('pasillo;X=asustado@0.42;C=riendo@0.58;pm', 'Porque estás al lado de la alumna nueva. Y ella no para de reírse contigo.'),
  ('pasillo;S=enojado@0.5;pp;et:S=CELOS 97%#r', '@S No me importa. En serio. Para nada.'),
  ('pasillo;X=preocupado@0.5;pp;kw:¿100%?', 'Y hay algo peor: desde el lunes, Bruno tiene cien por ciento de celos de ti. Todo el tiempo. Y no tienes ni idea de por qué.'),
], mus='epico', amb='colegio', gancho=True, seed=1)

# 1 LOS NÚMEROS APARECEN (una frase de salto, sin "volver atrás")
esc('narr', [
  ('cocina;M=sonrisa@0.5;pp;et:M=CELOS 0%#v', 'Todo empezó el lunes en el desayuno. Tu mamá, cero por ciento.'),
  ('cocina;M=sorprendido@0.5;pp;et:M=CELOS 60%#d', 'Hasta que dijiste que la arepa de la abuela era la mejor del mundo. Sesenta.'),
  ('cocina;X=riendo@0.5;pp', 'Y lo entendiste: el número sube cuando alguien siente que le quitan algo que quiere.'),
  ('pasillo;MT=riendo@0.5;gente;pm;et:MT=CELOS 0%#v', 'En el colegio, Mateo estaba en cero. Mateo nunca tiene celos de nada.'),
  ('pasillo;MT=enojado@0.5;pp;et:MT=CELOS 100%#r;kw:+100', 'Hasta que alguien le pidió una papa de su paquete. Cien.'),
  ('pasillo;K=enojado@0.5;pp;et:K=CELOS 100%#r;sh', 'Y entonces pasó Bruno. Te miró. Cien por ciento. Directo a ti.'),
  ('pasillo;X=pensando@0.5;pp;th:¿yo qué hice?', '@X ¿Y yo qué le hice?'),
], mus='comedia', amb='colegio', seed=2)

# 2 LLEGA VALERIA
esc('narr', [
  ('salon;C=sonrisa@0.5;pm;sh', 'Esa mañana llegó una alumna nueva. Valeria. Y se sentó justo a tu lado.'),
  ('salon;C=sonrisa@0.5;pp', '@C Hola. ¿Me ayudas con matemáticas? No entiendo nada de lo que dice el profe.'),
  ('salon;X=sonrojado@0.5;pp', '@X Claro. Bueno, yo tampoco entiendo mucho. Pero claro.'),
  ('salon;C=riendo@0.5;pp', 'Valeria se rio. Fuerte.'),
  ('salon;S=normal@0.5;pp;et:S=CELOS 12%#v', 'Y al otro lado del salón, encima de Sofía, apareció un número. Doce.'),
  ('salon;S=enojado@0.5;pp;et:S=CELOS 25%#d', '@S No me importa. Que se siente donde quiera.'),
  ('salon;X=sorprendido@0.5;pp;kw:25%', 'Veinticinco.'),
  ('salon;T=normal@0.5;pp', '@T Xeno, ¿algo que quieras compartir con la clase?'),
  ('salon;X=asustado@0.5;pp', '@X Que los celos son una ecuación, profe. Mientras más se ríe una, más sube la otra.'),
  ('salon;S=enojado@0.5;pp;et:S=CELOS 40%#d;kw:40%', 'Todo el salón se rio. Menos Sofía. Cuarenta.'),
], mus='comedia', amb='colegio', seed=3)

# 3 EL MISTERIO DE BRUNO + dato 1
esc('narr', [
  ('patio;K=enojado@0.5;gente;pm;et:K=CELOS 100%#r', 'En el recreo, Bruno seguía en cien. Cada vez que te veía.'),
  ('patio;K=picaro@0.5;pp;et:K=CELOS 100%#r', '@K Oye, nerd. Te crees mucho, ¿no?'),
  ('patio;X=pensando@0.5;pp;th:¿celos de MÍ?', 'Bruno tenía todo. Era el más popular. Y tenía celos de ti. No tenía sentido.'),
  ('patio;X=sorprendido@0.5;pm;kw:6 MESES', 'Y esto es real: en dos mil dos, unas investigadoras vieron que bebés de seis meses se alteraban más cuando su mamá le prestaba atención a un muñeco con forma de bebé que cuando leía un libro. Los celos aparecen antes que las palabras.'),
  ('patio;MT=riendo@0.5;pp;et:MT=CELOS 0%#v', '@MT Eso explica por qué mi hermanito llora cuando abrazo al perro.'),
], mus='tension', amb='colegio', seed=4)

# 4 LA BIBLIOTECA
esc('narr', [
  ('biblio;C=riendo@0.42;X=sonrojado@0.58;pm', 'El martes, estudiaste con Valeria en la biblioteca. Ella se reía de todo. Hasta de los chistes malos.'),
  ('biblio;S=enojado@0.5;pp;et:S=CELOS 70%#r;kw:70%', 'Sofía entró a devolver un libro. Setenta.'),
  ('biblio;S=enojado@0.5;pp;et:S=CELOS 75%#r', '@S No me importa. Solo vine por un libro. Este libro. Que es muy interesante.'),
  ('biblio;X=preocupado@0.5;pp;th:lo tiene al revés', 'Tenía el libro al revés.'),
  ('biblio;MT=picaro@0.5;pp;et:MT=CELOS 100%#r', 'Y Mateo, en la mesa de al lado, también en cien. Porque Valeria le estaba comiendo sus galletas.'),
  ('biblio;MT=enojado@0.5;pp', '@MT Esas galletas tenían nombre. Se llamaban Mateo.'),
  ('biblio;X=pensando@0.5;pm;th:tengo que hablar con ella', 'Querías explicarle a Sofía que solo era una tarea. Pero ¿cómo le dices a alguien que viste su número sin sonar loco?'),
], mus='comedia', amb='cuarto', seed=5)

# 5 EL GIRO: tu propio número + dato 2
esc('tension', [
  ('patio;S=riendo@0.42;K=sonrisa@0.58;pm', 'El miércoles, viste a Sofía riéndose. Con Bruno.'),
  ('patio;X=enojado@0.5;pp;fx:espejo;et:X=CELOS 85%#r;kw:¡85%!', 'Y en el vidrio de la ventana, encima de tu propia cabeza, viste un número. Ochenta y cinco.'),
  ('patio;X=enojado@0.5;pp', '@X No me importa.'),
  ('patio;X=sorprendido@0.5;pp;et:X=CELOS 90%#r', 'Noventa. Ahora entendías a Sofía. Los celos no se sienten como enojo. Se sienten como si te quitaran el aire, y encima tienes que fingir que todo está bien.'),
  ('patio;X=pensando@0.5;pm;kw:PERROS', 'Esto también es real: en dos mil catorce, unas psicólogas pusieron a perros a mirar mientras su dueño acariciaba un perro de peluche que se movía. Los perros empujaban y se metían en el medio. Mucho más que con cualquier otro objeto.'),
  ('patio;MT=riendo@0.5;pp', '@MT O sea que tú y el perro de mi abuela son iguales.'),
], mus='tension', amb='colegio', seed=6)

# 6 CLÍMAX: el 97 % (vuelve al inicio)
esc('susp', [
  ('pasillo;X=asustado@0.42;C=riendo@0.58;pm', 'Y así llegó el jueves. Valeria se rio en el pasillo y te abrazó para darte las gracias por la tarea.'),
  ('pasillo;S=triste@0.5;pp;et:S=CELOS 97%#r;kw:97%', 'Noventa y siete.'),
  ('pasillo;S=triste@0.5;pp', '@S No me importa. Ya no me importa nada.'),
  ('pasillo;X=asustado@0.5;ojos', 'Pero esta vez no sonó enojada. Sonó triste. Y se fue sin mirarte.'),
  ('pasillo;X=preocupado@0.5;pp;th:la estoy perdiendo', 'Y en ese momento entendiste que podías perderla. No por algo que hiciste. Por algo que nunca le dijiste.'),
], mus='triste', amb='silencio', seed=7)

# 7 EL MISTERIO SE RESUELVE
esc('narr', [
  ('pasillo;C=preocupado@0.5;pp', '@C ¿Hice algo malo? Te quería pedir un favor. Es sobre Bruno.'),
  ('pasillo;C=sonrojado@0.5;pp', '@C Me gusta. Y como tú eres amigo de todos, pensé que me podías ayudar a hablar con él.'),
  ('pasillo;X=sorprendido@0.5;pp;kw:¡BRUNO!', 'Bruno. Por eso Bruno estaba en cien. No tenía celos de ti por Sofía. Tenía celos de ti por Valeria. Pensaba que ella te gustaba a ti.'),
  ('patio;K=sonrojado@0.42;C=sonrisa@0.58;pm;et:K=CELOS 0%#v;fx:brillo', 'Esa tarde los presentaste. El número de Bruno bajó a cero. Por primera vez en la semana.'),
], mus='suave', amb='colegio', seed=8)

# 8 LA VERDAD CON SOFÍA + pregunta doble + parte 2
esc('narr', [
  ('patio;X=decidido@0.42;S=triste@0.58;pm', 'La encontraste en las gradas.'),
  ('patio;X=sonrojado@0.5;pp;et:X=CELOS 90%#r', '@X Valeria me pidió ayuda para hablar con Bruno. No es nada. Y yo también vi tu número cuando hablabas con él. Noventa.'),
  ('patio;S=sorprendido@0.5;pp;et:S=CELOS 97%#r', '@S ¿Noventa? ¿Por mí?'),
  ('patio;S=riendo@0.42;X=riendo@0.58;pm;et:S=CELOS 0%#v;fx:brillo', 'Y su número cayó a cero. Los dos se rieron. Ninguno dijo "no me importa".'),
  ('pasillo;MT=enojado@0.5;pp;et:MT=CELOS 100%#r;kw:¿PARTE 2?', 'Al día siguiente, Mateo llegó con su número en cien. Y esta vez no era por una papa. Miraba a alguien. Pero eso es otra historia.'),
  ('patio;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿Y TÚ?', 'Y tú: ¿qué número tendrías encima ahora mismo? ¿Y de quién te daría más celos? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
