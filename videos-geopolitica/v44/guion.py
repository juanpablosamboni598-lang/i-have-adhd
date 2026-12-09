"""v44 · ¿Qué pasaría si quedaras encerrado 24 horas con tu crush? — motor v42 (indexV44 = index42 con data44).
Tema elegido por el dueño (8 dic 2026). Pícaro = nervios, sonrojos, malentendidos y vergüenza; nunca sexual (son adolescentes).
Lugar: la sala de música del colegio (set `musica`). Etiquetas: "NERVIOS N%" sobre Xeno (sube y baja), marcas "HORA N".
Gag que vuelve: Mateo aparece en la ventana cada pocas horas. Giro: Sofía pudo salir a la hora 3 y se quedó.
Historia de ficción. Datos reales:
- Aron y colegas, 1997 (Personality and Social Psychology Bulletin): parejas de desconocidos que se hicieron 36 preguntas cada
  vez más personales, durante unos 45 minutos, terminaron sintiéndose mucho más cercanas que las que solo charlaron de temas ligeros.
- Dutton y Aron, 1974 (Journal of Personality and Social Psychology): hombres que cruzaron un puente colgante que daba miedo
  llamaron más a la entrevistadora que los que cruzaron un puente firme: el corazón acelerado por el susto se confunde con atracción."""
import json
E = []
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

# 0 GANCHO EN FRÍO: hora 23, Sofía a punto de decir algo… y se abre la puerta
esc('susp', [
  ('musica;X=sonrojado@0.42;S=sonrojado@0.58;pm;et:X=NERVIOS 99%#m;kw:HORA 23;sh', 'Hora veintitrés. Llevas casi un día entero encerrado en la sala de música con Sofía. La chica que te gusta desde primero.'),
  ('musica;S=sonrojado@0.5;pp', '@S Xeno… hay algo que te tengo que decir.'),
  ('musica;X=asustado@0.5;pp;et:X=NERVIOS 99%#m', 'Tus nervios marcaban noventa y nueve. Ella respiró hondo. Abrió la boca…'),
  ('musica;X=sorprendido@0.5;ojos;fx:rebobinar', 'Y la puerta se abrió. Para entender cómo llegaste ahí, hay que volver veintitrés horas atrás.'),
], mus='epico', amb='silencio', gancho=True, seed=1)

# 1 INTRO: título + 3 adelantos
esc('narr', [
  ('tit', 'Esto es lo que pasaría si quedaras encerrado veinticuatro horas con tu crush.'),
  ('musica;X=asustado@0.5;pp;tr:flash;et:X=NERVIOS 80%#m', 'Un estómago que ruge en el peor momento.'),
  ('musica;MT=riendo@0.5;pp;tr:flash', 'Un amigo que no ayuda nada.'),
  ('musica;S=picaro@0.5;pp;tr:flash', 'Y un secreto que ella guardó hasta el final.'),
], mus='tension', amb='silencio', seed=2, titulo=['¿QUÉ PASARÍA SI', 'QUEDARAS ENCERRADO', '24 HORAS CON TU CRUSH?'], titLugar='musica', titChars=[['X', 'sonrojado', 0.3], ['S', 'sonrisa', 0.7]])

# 2 HORA 1: la puerta se traba
esc('narr', [
  ('pasillo;X=normal@0.5;gente;pm', 'Sábado. Excursión del colegio para preparar el concierto. El profe te mandó a guardar los atriles en la sala de música.'),
  ('musica;S=normal@0.5;pm', 'Y adentro estaba Sofía, afinando una guitarra.'),
  ('musica;X=sonrojado@0.5;pp;et:X=NERVIOS 40%#m', 'Nervios: cuarenta por ciento. Y solo por verla.'),
  ('musica;X=sorprendido@0.5;pp;obj:puerta;kw:CLIC', 'Entonces la puerta se cerró sola. Clic. La manija se quedó en tu mano.'),
  ('musica;S=sorprendido@0.5;pp', '@S ¿Eso… era la manija?'),
  ('musica;X=preocupado@0.5;pp;et:X=NERVIOS 60%#m', '@X No. Bueno, sí. Pero tranquila, seguro alguien viene ya.'),
  ('musica;X=preocupado@0.5;pm;kw:HORA 1', 'Hora uno. Nadie vino. Los celulares estaban en los bolsos. Y los bolsos, en el bus.'),
], mus='comedia', amb='colegio', seed=3)

# 3 HORA 4: el silencio, el estómago y Mateo en la ventana
esc('narr', [
  ('musica;X=sonrojado@0.42;S=normal@0.58;pm;kw:HORA 4', 'Hora cuatro. Un silencio tan grande que se oía el reloj.'),
  ('musica;X=asustado@0.5;pp;et:X=NERVIOS 85%#m;kw:GRRR', 'Y entonces tu estómago rugió. Fuerte. Como un perro bravo.'),
  ('musica;S=riendo@0.5;pp', '@S ¿Eso fuiste tú?'),
  ('musica;X=sonrojado@0.5;pp;et:X=NERVIOS 90%#m', '@X Fue… la tuba. Las tubas hacen eso.'),
  ('musica;S=picaro@0.5;pp', '@S Las tubas no tienen estómago, Xeno.'),
  ('musica;MT=riendo@0.5;pp;sh', 'Y en ese momento apareció una cara en la ventanita de la puerta. Mateo.'),
  ('musica;MT=picaro@0.5;pp', '@MT ¿Qué hacen ahí los dos solitos? Uy, uy, uy.'),
  ('musica;X=enojado@0.5;pp', '@X ¡Mateo, ve por el profe! ¡Estamos encerrados!'),
  ('musica;MT=riendo@0.5;pp', '@MT ¡Ya vuelvo! No se muevan.'),
  ('musica;X=pensando@0.5;pm;th:no va a volver', 'Mateo no volvió.'),
], mus='comedia', amb='colegio', seed=4)

# 4 HORA 7: la última barra de chocolate + dato 1 (36 preguntas)
esc('narr', [
  ('musica;S=sonrisa@0.5;pp;kw:HORA 7', 'Hora siete. Sofía sacó del bolsillo una barra de chocolate. La única comida en toda la sala.'),
  ('musica;S=sonrisa@0.42;X=sonrojado@0.58;pm', '@S Mitad y mitad. Pero me debes una.'),
  ('musica;X=sonrojado@0.5;pp;et:X=NERVIOS 70%#m', 'Sus dedos rozaron los tuyos. Setenta por ciento. Y bajando, porque por fin estabas comiendo.'),
  ('musica;S=pensando@0.5;pp', '@S Juguemos a algo. Preguntas. Pero de verdad, nada de mentir.'),
  ('musica;X=pensando@0.5;pp;kw:36 PREGUNTAS', 'Y esto es real: en mil novecientos noventa y siete, el psicólogo Arthur Aron juntó a desconocidos para que se hicieran treinta y seis preguntas, cada vez más personales. En unos cuarenta y cinco minutos, terminaron sintiéndose mucho más cercanos que los que solo hablaron del clima.'),
  ('musica;S=picaro@0.5;pp', '@S ¿Qué es lo más vergonzoso que te ha pasado?'),
  ('musica;X=sonrojado@0.5;pp;et:X=NERVIOS 95%#m', '@X Esto. Esto, ahora mismo. Lo de la tuba.'),
  ('musica;S=riendo@0.42;X=riendo@0.58;pm;fx:brillo', 'Y se rio. Una risa de verdad. Y por un rato se te olvidó que estabas encerrado.'),
], mus='romance', amb='cuarto', seed=5)

# 5 HORA 12: Mateo otra vez + el apagón + dato 2 (puente colgante)
esc('tension', [
  ('musica;MT=picaro@0.5;pp;kw:HORA 12', 'Hora doce. Otra vez la cara de Mateo en la ventana.'),
  ('musica;MT=riendo@0.5;pp', '@MT El profe dice que la llave la tiene el conserje. Y el conserje está en su casa. Viendo fútbol.'),
  ('musica;X=enojado@0.5;pp', '@X ¿Y tú qué haces aquí todavía?'),
  ('musica;MT=picaro@0.5;pp', '@MT Les traje esto.'),
  ('musica;X=sorprendido@0.5;pp;kw:¿UNA FLAUTA?', 'Una flauta. Les pasó una flauta por debajo de la puerta. Y se fue.'),
  ('musica;X=asustado@0.42;S=asustado@0.58;pm;sil;kw:APAGÓN', 'Y entonces se fue la luz. Oscuridad total. Un trueno afuera.'),
  ('musica;S=asustado@0.5;pp', '@S Xeno… ¿sigues ahí?'),
  ('musica;X=asustado@0.5;pp;et:X=NERVIOS 99%#m', '@X Aquí estoy. No me voy a ningún lado. Literal, no puedo.'),
  ('musica;X=pensando@0.5;pm;kw:EL PUENTE', 'Esto también es real: en mil novecientos setenta y cuatro, unos psicólogos pusieron a hombres a cruzar un puente colgante que daba miedo. Los que cruzaron ese puente se sintieron más atraídos por la chica que los esperaba al otro lado que los que cruzaron uno firme. El cerebro confundía el susto con algo más.'),
  ('musica;X=sonrojado@0.5;pp;th:¿es el susto o es ella?', 'Y tú, en la oscuridad, ya no sabías si el corazón te latía por el trueno… o por ella.'),
], mus='tension', amb='silencio', seed=6)

# 6 HORA 18: la conversación de verdad
esc('susp', [
  ('musica;S=triste@0.5;pp;kw:HORA 18', 'Hora dieciocho. Volvió la luz. Y Sofía estaba callada, abrazando la guitarra.'),
  ('musica;S=triste@0.5;pp', '@S ¿Sabes por qué estaba aquí sola un sábado? Porque en mi casa nadie se da cuenta si no estoy.'),
  ('musica;X=preocupado@0.5;pp;et:X=NERVIOS 30%#m', 'Treinta por ciento. Por primera vez en todo el día, los nervios bajaron. Porque ya no se trataba de ti.'),
  ('musica;X=decidido@0.42;S=triste@0.58;pm', '@X Yo sí me daría cuenta. Me doy cuenta siempre. Desde primero.'),
  ('musica;S=sorprendido@0.5;pp', '@S ¿Desde primero?'),
  ('musica;X=asustado@0.5;pp;et:X=NERVIOS 100%#m;kw:¡100%!', 'Cien por ciento. Lo habías dicho en voz alta.'),
], mus='triste', amb='silencio', seed=7)

# 7 HORA 23: el regreso al gancho + Bruno abre la puerta
esc('narr', [
  ('musica;X=sonrojado@0.42;S=sonrojado@0.58;pm;kw:HORA 23', 'Y así llegaste a la hora veintitrés. Ella a punto de decir algo.'),
  ('musica;K=picaro@0.5;pp;sh', 'Y la puerta se abrió. Era Bruno, con la llave del conserje y el celular grabando.'),
  ('musica;K=riendo@0.5;pp', '@K ¡Miren nada más! ¡Los tortolitos de la sala de música! Esto va directo al grupo del salón.'),
  ('musica;S=enojado@0.5;pp', '@S Sube eso, Bruno, y le cuento a todos quién lloró en la excursión del año pasado.'),
  ('musica;K=asustado@0.5;pp;kw:BORRADO', 'Bruno borró el video en tres segundos.'),
], mus='comedia', amb='colegio', seed=8)

# 8 EL GIRO: pudo salir a la hora 3
esc('narr', [
  ('pasillo;X=pensando@0.42;S=sonrisa@0.58;pm', 'Afuera, mientras caminaban al bus, Sofía se detuvo.'),
  ('pasillo;S=picaro@0.5;pp', '@S Lo que te iba a decir… La ventana de atrás no tenía seguro. Me di cuenta en la hora tres.'),
  ('pasillo;X=sorprendido@0.5;pp;kw:¿HORA 3?', '@X ¿Pudiste salir hace veinte horas? ¿Y por qué no saliste?'),
  ('pasillo;S=sonrojado@0.5;pp', '@S Porque me estaba divirtiendo. Y porque tú también eres el que yo veo desde primero.'),
  ('pasillo;X=sonrojado@0.5;pp;et:X=NERVIOS 999%#m;fx:confeti', 'Nervios: novecientos noventa y nueve por ciento. El contador explotó.'),
], mus='suave', amb='colegio', seed=9)

# 9 REMATE: Mateo + pregunta doble
esc('narr', [
  ('pasillo;MT=riendo@0.5;pp', 'Ah, y Mateo. Mateo seguía en la ventana de la sala de música.'),
  ('pasillo;MT=picaro@0.5;pp', '@MT ¡Ya volví! ¿Chicos? ¿Hola?'),
  ('musica;X=riendo@0.36;S=sonrisa@0.64;pm;ui:¿Y TÚ?', 'Y tú: ¿aguantarías veinticuatro horas encerrado con tu crush? ¿Y qué es lo primero que le preguntarías? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
