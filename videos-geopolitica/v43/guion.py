"""v43 · ¿Qué pasaría si pudieras ver cuántas mentiras dice cada persona? — motor v42 (indexV43 = index42 con data43).
Patrón viral: gancho en frío desde el clímax (el comedor), contador de neón sobre la cabeza (mentiras de hoy), rival con el número
opuesto (Bruno, 47 antes de las 9), gag que vuelve (Mateo: +1 en cada frase), giro (la primera mentira de Sofía es "estoy bien").
Historia de ficción. Datos reales:
- DePaulo y colegas, 1996 (Journal of Personality and Social Psychology): en un diario de una semana, estudiantes universitarios
  dijeron unas 2 mentiras al día y adultos de la comunidad, más o menos 1. Casi todas pequeñas: para quedar bien o no herir.
- Serota, Levine y Boster, 2010 (Human Communication Research): promedio de 1,65 mentiras al día, pero cerca de la mitad de todas
  las mentiras las dijo apenas un 5 % de las personas."""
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

# 0 GANCHO EN FRÍO: el comedor, Bruno en 47 y el 0 de Sofía que cambia
esc('susp', [
  ('comedor;K=picaro@0.5;gente;pm;et:K=47#r;sh', 'Martes, nueve de la mañana. Bruno ya va en cuarenta y siete mentiras. Y el día apenas empieza.'),
  ('comedor;S=triste@0.5;pp;et:S=0#v', 'Sofía, en cambio, lleva toda la semana en cero. Nunca miente. Ni una vez.'),
  ('comedor;S=triste@0.5;pp;et:S=1#r;kw:1', '@S Estoy bien.'),
  ('comedor;X=sorprendido@0.5;pp;fx:rebobinar', 'Y su contador acaba de cambiar a uno. Para entender por qué eso importa, hay que volver al lunes.'),
], mus='epico', amb='silencio', gancho=True, seed=1)

# 1 INTRO: título + 3 adelantos
esc('narr', [
  ('tit', 'Esto es lo que pasaría si pudieras ver cuántas mentiras dice cada persona.'),
  ('pasillo;K=riendo@0.5;gente;pp;tr:flash;et:K=47#r', 'Un chico que miente más de lo que respira.'),
  ('salon;S=pensando@0.5;pm;tr:flash;et:S=0#v', 'Una chica que nunca dice mentiras.'),
  ('patio;X=pensando@0.5;pp;tr:flash', 'Y una mentira que no se parece a ninguna otra.'),
], mus='tension', amb='silencio', seed=2, titulo=['¿QUÉ PASARÍA SI', 'PUDIERAS VER', 'CUÁNTAS MENTIRAS DICE CADA UNO?'], titLugar='comedor', titChars=[['X', 'sorprendido', 0.14], ['K', 'picaro', 0.86]])

# 2 LUNES: el primer número
esc('narr', [
  ('cuarto;X=normal@0.5;pm', 'El lunes te despertaste y encima de la cabeza de tu mamá había un número. Cero.'),
  ('cocina;M=sonrisa@0.5;pp;et:M=0#v', '@M Te hice un desayuno súper saludable.'),
  ('cocina;M=sonrisa@0.5;pp;et:M=1#d;kw:+1', 'Uno. El desayuno eran galletas con chocolate.'),
  ('cocina;X=riendo@0.5;pp', 'Y ahí entendiste: cada vez que alguien mentía, su número subía. Y solo tú lo podías ver.'),
  ('cocina;M=sorprendido@0.5;pp;et:M=1#d', '@M ¿Qué me miras? ¿Tengo algo en la cara?'),
  ('cocina;X=pensando@0.5;pp;th:¿y el mío?', '@X No, ma. Nada.'),
  ('cuarto;X=sorprendido@0.5;pm;et:X=0#v', 'Corriste al espejo. Encima de tu cabeza, un cero. Y acababas de decir nada, que técnicamente era verdad.'),
], mus='comedia', amb='cuarto', seed=3)

# 3 EL COLEGIO: Mateo (+1 en cada frase) y Bruno
esc('narr', [
  ('pasillo;MT=riendo@0.5;gente;pm;et:MT=12#m', 'En el colegio, Mateo ya iba en doce. Y apenas eran las siete.'),
  ('pasillo;MT=picaro@0.5;pp;et:MT=13#m', '@MT Estudié toda la noche.'),
  ('pasillo;MT=picaro@0.5;pp;et:MT=14#m', '@MT Bueno, toda no. Pero sí abrí el libro.'),
  ('pasillo;MT=riendo@0.5;pp;et:MT=15#m;kw:+1', '@MT Bueno, vi la portada.'),
  ('pasillo;K=riendo@0.5;gente;low;et:K=31#r;sh', 'Y entonces pasó Bruno. El más popular del colegio. Treinta y uno, y subiendo con cada saludo.'),
  ('pasillo;K=picaro@0.5;pp;et:K=32#r', '@K Xeno, hermano, siempre me caíste bien.'),
  ('pasillo;X=pensando@0.5;pp;th:treinta y dos', 'Treinta y dos.'),
  ('salon;T=sonrisa@0.5;pp;et:T=3#d', '@T Este examen va a estar facilito, muchachos. Se los prometo.'),
  ('salon;X=asustado@0.5;pp;kw:+1', 'Tres. Hasta el profesor. Ese examen iba a ser una masacre.'),
], mus='comedia', amb='colegio', seed=4)

# 4 SOFÍA EN CERO + dato 1 + tu primera mentira
esc('narr', [
  ('salon;S=normal@0.5;pm;et:S=0#v', 'En clase, Sofía estaba en cero. Toda la mañana. Todo el día. Toda la semana.'),
  ('salon;X=pensando@0.5;pp;th:¿cero?', 'Cero cuando la profe le preguntó si había hecho la tarea. Cero cuando le dijo a una amiga que el corte de pelo no le gustaba. Ni una mentira piadosa. Nada.'),
  ('salon;X=sorprendido@0.5;pp;kw:2 AL DÍA', 'Y esto es real: en mil novecientos noventa y seis, la psicóloga Bella DePaulo pidió a estudiantes que anotaran cada mentira durante una semana. Dijeron unas dos al día. Casi todas pequeñas, para quedar bien o para no herir a nadie.'),
  ('salon;S=sonrisa@0.5;pp;et:S=0#v', '@S ¿Te gusta esta banda? Es mi favorita.'),
  ('salon;X=sonrojado@0.5;pp;et:X=1#d', '@X Me encanta. La escucho todo el tiempo.'),
  ('salon;X=preocupado@0.5;pp;et:X=1#d;th:nunca la he oído', 'Uno. Tu primera mentira. Y nunca la habías oído.'),
  ('salon;S=picaro@0.5;pp;et:S=0#v', '@S ¿En serio? ¿Cuál es tu canción favorita?'),
  ('salon;X=asustado@0.5;pp;et:X=2#d;kw:+1', '@X Todas. Es que todas son buenísimas.'),
  ('salon;X=preocupado@0.5;pm;et:X=2#d', 'Dos. Y ella se quedó mirándote como si supiera algo.'),
], mus='romance', amb='colegio', seed=5)

# 5 EL RUMOR + dato 2
esc('tension', [
  ('patio;K=picaro@0.5;gente;pm;et:K=40#r', 'En el recreo, Bruno le contaba algo a un grupo. Cuarenta. Cuarenta y uno.'),
  ('patio;K=riendo@0.5;pp;et:K=42#r', '@K Dicen que Sofía no habla con nadie porque se cree mejor que todos.'),
  ('patio;K=picaro@0.5;gente;pm;et:K=43#r', '@K Y que en su otro colegio la echaron. Por creída. En serio, me lo contó un primo.'),
  ('patio;X=enojado@0.5;pp;et:X=2#d;kw:MENTIRA', 'Cuarenta y dos. Y nadie más podía ver que era mentira.'),
  ('patio;X=pensando@0.5;pm', 'Esto también es real: en dos mil diez, unos investigadores calcularon que la gente dice en promedio una o dos mentiras al día. Pero casi la mitad de todas las mentiras las dice apenas un cinco por ciento de las personas.'),
  ('patio;K=riendo@0.5;gente;pp;et:K=43#r', 'Bruno era ese cinco por ciento. Él solo.'),
  ('patio;X=enojado@0.5;pp;th:¿y qué hago?', 'Querías gritarle a todo el patio que era mentira. Pero ¿cómo lo ibas a probar? ¿Diciendo que veías números flotando?'),
], mus='tension', amb='colegio', seed=6)

# 6 CLÍMAX: el comedor, "estoy bien"
esc('susp', [
  ('comedor;S=triste@0.5;gente;pm;et:S=0#v', 'El martes, el rumor ya había dado la vuelta al colegio. Sofía comía sola.'),
  ('comedor;X=preocupado@0.42;S=triste@0.58;pm;et:S=0#v', '@X Oye, ¿estás bien?'),
  ('comedor;S=triste@0.5;pp;et:S=1#r;kw:1', '@S Estoy bien.'),
  ('comedor;X=sorprendido@0.5;ojos', 'Uno. La primera mentira de Sofía en toda la semana. Y no era para quedar bien. Era para que nadie viera que le dolía.'),
  ('comedor;X=pensando@0.5;pp;th:no todas son iguales', 'Toda la semana habías contado mentiras como si fueran puntos. Bruno, cincuenta. Mateo, cien. Pero esa era distinta. Esa no buscaba engañar a nadie. Buscaba esconderse.'),
], mus='triste', amb='silencio', seed=7)

# 7 LA VERDAD
esc('narr', [
  ('patio;X=decidido@0.42;S=triste@0.58;pm', 'Te sentaste a su lado.'),
  ('patio;X=decidido@0.5;pp', '@X No estás bien. Y está bien no estarlo. Lo que dice Bruno es mentira. Lo sé mejor que nadie.'),
  ('patio;S=sorprendido@0.5;pp;et:S=1#d', '@S ¿Cómo sabes?'),
  ('patio;X=sonrojado@0.5;pp;et:X=2#d', '@X Digamos que tengo un don.'),
  ('patio;X=sonrojado@0.5;pp;et:X=1#d;fx:brillo', 'Y entonces hiciste algo raro: tu número bajó. Le confesaste que nunca habías oído su banda.'),
  ('patio;S=riendo@0.5;pp;et:S=0#v', '@S Lo sabía. Pusiste cara de examen.'),
  ('patio;X=riendo@0.42;S=sonrisa@0.58;pm;fx:brillo', 'Y por primera vez en toda la semana, los dos números se quedaron quietos. Ella en uno. Tú en uno. Y a ninguno de los dos le importó.'),
], mus='suave', amb='colegio', seed=8)

# 7b BRUNO, DE VERDAD
esc('narr', [
  ('pasillo;K=normal@0.5;pm;et:K=58#r', 'Esa tarde encontraste a Bruno solo, en el pasillo, mirando el celular. Cincuenta y ocho.'),
  ('pasillo;X=decidido@0.42;K=sorprendido@0.58;pm', '@X Lo de Sofía es mentira. Y tú lo sabes.'),
  ('pasillo;K=enojado@0.5;pp;et:K=59#r', '@K Yo no inventé nada. Solo repetí lo que dicen.'),
  ('pasillo;X=pensando@0.5;pp;kw:59', 'Cincuenta y nueve.'),
  ('pasillo;K=triste@0.5;pp;et:K=59#r', '@K Si no digo cosas interesantes, nadie me habla. ¿Contento?'),
  ('pasillo;X=sorprendido@0.5;pp;th:esa fue verdad', 'Y su número no subió. Era lo primero cierto que le oías decir en toda la semana.'),
  ('comedor;K=preocupado@0.5;gente;pm;et:K=59#d', 'Al otro día, Bruno se paró en el comedor y dijo que lo de Sofía se lo había inventado. Nadie aplaudió. Pero esa semana, su número casi no se movió.'),
], mus='suave', amb='colegio', seed=9)

# 8 REMATE: Mateo + pregunta doble
esc('narr', [
  ('pasillo;MT=decidido@0.5;pp;et:MT=998#m', 'Ah, y Mateo. El viernes llegó en novecientos noventa y ocho.'),
  ('pasillo;MT=picaro@0.5;pp;et:MT=998#m', '@MT Ya sé lo que estás pensando. Pero hoy empiezo de cero. Palabra.'),
  ('pasillo;MT=decidido@0.5;pp;et:MT=999#m;kw:999', '@MT Desde hoy, nunca más vuelvo a decir una mentira.'),
  ('pasillo;X=riendo@0.42;MT=sorprendido@0.58;pm;fx:confeti', 'Novecientos noventa y nueve.'),
  ('patio;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿Y LA TUYA?', 'Y tú: ¿cuál fue la última mentira que dijiste? ¿Fue para protegerte a ti, o a alguien más? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
