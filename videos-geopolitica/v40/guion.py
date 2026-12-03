"""v40 · ¿Qué pasaría si GANARAS LA LOTERÍA y tu crush no lo supiera? — motor index40 (= index39).
Lecciones v34–v39: gancho sin relleno (premisa + conflicto + pregunta abierta antes de 0:15), 3 escaladas, voces distintas
por personaje (multivoz: narrador Marco con permiso + voces de stock edge-tts NO clonadas), pregunta abierta que se responde al final.
Premisa crush + dinero (prioridad del diagnóstico del 1 dic). El billete lo compró la abuela (los menores no pueden comprar lotería) y
el premio lo cobra la mamá. Historia de ficción. Dato real: Brickman, Coates y Janoff-Bulman, 1978 (ganadores de lotería de Illinois:
no eran más felices que los demás un tiempo después y disfrutaban menos los placeres de cada día)."""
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
        elif 'obj:' in v or 'nota:' in v or 'ui:' in v: fx.append([round(fr + 0.02, 3), 'pop'])
        elif ';ojos' in v or ';sil' in v: fx.append([round(fr, 3), 'whoosh_largo'])
        acc += n
    pp = {'esc': None, 'med': None, 'flash': False, 'chip': chip, 'seed': seed}; pp.update(p)
    E.append({'tipo': 'planos', 'titulo': '', 'voz': voz, 'texto': ' '.join(f for _, f, _ in pl), 'amb': amb,
              'planos': [dict({'v': a, 'f': f}, **({'dice': d.split('/')[0], 'mente': d.split('/')[-1]} if d else {})) for a, f, d in pl], 'p': pp, 'sfx': fx})
C = lambda n: ['DÍA', n, 'DE MILLONARIO']

# 0 GANCHO: premisa + conflicto + pregunta abierta
esc('susp', [
  ('cuarto;X=sorprendido@0.5;pm;sh;fx:monedas;kw:¡2.000 MILLONES!', 'El billete de lotería que te regaló tu abuela acaba de ganar. Dos mil millones de pesos.'),
  ('cuarto;X=asustado@0.5;pp', '@X ¿Dos mil… millones? ¿Con eme?'),
  ('salon;S=sonrisa@0.5;pm;th:¿y si se entera?', 'Y esa misma mañana, Sofía, tu crush, dijo delante de todo el salón:'),
  ('salon;S=sonrisa@0.5;pp', '@S A mí no me importa la plata. Me gustan los que son sencillos.'),
  ('cuarto;X=decidido@0.5;ojos;kw:NADIE PUEDE SABERLO', 'Así que tomaste una decisión: nadie se iba a enterar. Ni siquiera ella. Por lo menos durante siete días.'),
], mus='epico', chip=C('1'), sfx=[[0.0, 'impacto']], amb='silencio', gancho=True, seed=1)

# 1 INTRO: título + 3 adelantos
esc('narr', [
  ('tit', 'Esto es lo que pasaría si ganaras la lotería y tu crush no lo supiera.'),
  ('comedor;MT=riendo@0.5;gente;pp;tr:flash', 'Un mejor amigo que no sabe guardar secretos.'),
  ('patio;X=preocupado@0.5;gente;pm;tr:flash', 'Cuarenta amigos nuevos que salieron de la nada.'),
  ('azotea;nite;S=sonrojado@0.5;ojos;tr:flash', 'Y una pregunta que ninguna plata podía contestar.'),
], mus='tension', amb='silencio', seed=2, titulo=['¿QUÉ PASARÍA SI', 'GANARAS LA LOTERÍA', 'Y TU CRUSH NO LO SUPIERA?'], titLugar='patio', titChars=[['X', 'sorprendido', 0.14], ['S', 'sonrisa', 0.86]])

# 2 DÍA 1: la mamá y Mateo
esc('narr', [
  ('cocina;M=sorprendido@0.62;X=sonrisa@0.32;gp', 'Tu mamá revisó el billete cinco veces. Después se sentó en el piso de la cocina.'),
  ('cocina;M=llorando@0.5;pp', '@M Mijo… vamos a cobrarlo yo. Y tú no le dices a nadie. A nadie.'),
  ('cocina;X=decidido@0.5;pp;ui:REGLAS', 'Hicieron tres reglas. Uno: nada de carros nuevos. Dos: nada de ropa cara en el colegio. Y tres: nadie se entera.'),
  ('pasillo;MT=picaro@0.66;X=normal@0.34;gp', 'Duraste exactamente un día. Mateo te vio sonriendo solo en el pasillo.'),
  ('pasillo;MT=sorprendido@0.5;pp', '@MT Hermano, esa sonrisa es de plata. ¿Qué pasó?'),
  ('pasillo;X=preocupado@0.5;pp', '@X Si te cuento, me juras que no le dices a nadie.'),
  ('pasillo;MT=sorprendido@0.5;ojos;sh;kw:¡¿QUÉ?!', 'Se lo dijiste al oído. Mateo se cayó sentado.'),
  ('pasillo;MT=riendo@0.5;pp', '@MT Tranquilo. Yo soy una tumba. Una tumba millonaria.'),
], mus='comedia', chip=C('2'), amb='colegio', seed=3)

# 3 ESCALADA 1: gastar en secreto
esc('narr', [
  ('comedor;X=picaro@0.5;gente;pm', 'El problema es que tener plata y no usarla es muy difícil.'),
  ('comedor;X=picaro@0.5;gente;pp;fx:confeti;kw:PIZZA GRATIS', 'El miércoles, todo el colegio almorzó pizza gratis. Una donación anónima, dijo el rector.'),
  ('comedor;MT=riendo@0.5;pp', '@MT ¡Una donación anónima! ¡Qué misterio tan grande!'),
  ('comedor;X=enojado@0.5;pp', 'Mateo lo dijo mirándote a ti. Guiñando el ojo. Tres veces.'),
  ('salon;S=pensando@0.5;pm;th:¿anónima?', 'Y Sofía lo notó. Sofía lo notaba todo.'),
  ('salon;S=pensando@0.5;pp', '@S Qué raro. Mateo nunca ha guardado un secreto en su vida.'),
  ('salon;X=sonrojado@0.5;ojos', 'Te dio un ataque de tos que duró toda la clase.'),
], mus='comedia', chip=C('3'), amb='colegio', seed=4)

# 3b LA PRUEBA DE SOFÍA
esc('narr', [
  ('salon;S=picaro@0.64;X=sorprendido@0.32;gp', 'Al final de la clase, Sofía se sentó a tu lado. Por primera vez en todo el año.'),
  ('salon;S=picaro@0.5;pp', '@S Oye, ¿me prestas para el bus? Se me quedó la billetera.'),
  ('salon;X=preocupado@0.5;pp;th:¿es una prueba?', 'Tenías dos mil millones de pesos en el banco. Y en el bolsillo, tres mil pesos en monedas.'),
  ('salon;X=decidido@0.5;pp;obj:celu', 'Le diste las monedas. Exactas. Ni un peso más.'),
  ('salon;S=sonrisa@0.5;ojos', '@S Gracias. Mañana te las devuelvo.'),
  ('pasillo;X=pensando@0.5;pm', 'Y al otro día te las devolvió. En una bolsita. Con un dulce de café adentro, el que tú siempre compras.'),
  ('pasillo;X=sonrojado@0.5;pp;kw:¿CÓMO SABE?', 'Nunca le habías dicho cuál era tu dulce favorito.'),
], mus='suave', chip=C('3'), amb='colegio', seed=2)

# 4 ESCALADA 2: los amigos nuevos (y el dato real)
esc('narr', [
  ('patio;X=sorprendido@0.5;gente;pm;kw:+40 AMIGOS', 'El jueves, el rumor ya estaba en todo el colegio. Y pasó algo rarísimo: tenías cuarenta amigos nuevos.'),
  ('patio;X=preocupado@0.5;gente;pp', 'Gente que nunca te había saludado te invitaba a fiestas. Te pedían prestado. Se reían de todos tus chistes. Hasta de los malos.'),
  ('patio;X=triste@0.5;pp;th:¿me quieren a mí?', 'Y por primera vez te preguntaste: ¿esto es por mí… o por la plata?'),
  ('neutro;nota:Ganadores de lotería|Brickman y otros, 1978|No eran más felices|que los demás.', 'Hay un estudio famoso sobre eso. En mil novecientos setenta y ocho, unos psicólogos entrevistaron a ganadores de la lotería en Illinois.'),
  ('neutro;X=sorprendido@0.5;pp', 'Un tiempo después del premio, no eran más felices que la gente que no había ganado nada.'),
  ('neutro;X=pensando@0.5;pp;th:hmm', 'Y algo más: disfrutaban menos las cosas pequeñas. Un chiste, un desayuno, una conversación.'),
  ('patio;X=triste@0.5;pm', 'Y tú lo sentiste. Todo el mundo te hablaba. Y nunca te habías sentido tan solo.'),
  ('patio;S=normal@0.5;pp', 'La única que no se te acercó en toda la semana fue Sofía.'),
], mus='triste', chip=C('4'), amb='colegio', seed=1)

# 5 ESCALADA 3: la panadería de Sofía
esc('narr', [
  ('calle;S=triste@0.5;pm', 'El viernes, Sofía no fue al colegio. Mateo, por una vez, trajo una noticia que no era tuya.'),
  ('pasillo;MT=preocupado@0.5;pp', '@MT La panadería de la mamá de Sofía va a cerrar. Deben tres meses de arriendo.'),
  ('calle;X=pensando@0.5;pp;kw:12 MILLONES', 'Doce millones de pesos. Para ti era menos del uno por ciento del premio.'),
  ('calle;X=preocupado@0.5;ojos;th:si pago, se entera', 'Pero si pagabas, ella iba a saber que era verdad. Que eras el millonario del rumor. Y nunca ibas a saber si le gustabas tú.'),
  ('calle;X=decidido@0.5;sil;sh', 'Lo pensaste toda la noche.'),
  ('cocina;M=sonrisa@0.6;X=decidido@0.32;gp', '@M ¿Estás seguro, mijo? Puede que nunca sepa que fuiste tú.'),
  ('cocina;X=decidido@0.5;pp', '@X Mejor. Así no le debe nada a nadie.'),
  ('calle;S=sorprendido@0.5;pm;fx:brillo;kw:PAGADO', 'El lunes, la panadería amaneció abierta. Con un sobre debajo de la puerta que decía: pagado.'),
], mus='tension', chip=C('6'), amb='calle', seed=2)

# 5b LA ABUELA
esc('narr', [
  ('cocina;nite;X=triste@0.5;pm', 'Esa noche llamaste a tu abuela. La del billete.'),
  ('cocina;nite;X=triste@0.5;pp', '@X Abuela, todo el mundo me quiere por la plata. Ya no sé quién es de verdad.'),
  ('cocina;nite;M=sonrisa@0.5;pp', 'Tu abuela se rio. Tu mamá tenía el altavoz puesto y también se rio.'),
  ('cocina;nite;X=pensando@0.5;pp;th:¿fácil?', 'Ella te dijo: es fácil, mijo. Los de verdad son los que estaban antes del billete.'),
  ('cocina;nite;X=decidido@0.5;ojos;kw:ANTES DEL BILLETE', 'Antes del billete. Mateo estaba. Tu mamá estaba. Y Sofía… Sofía no estaba. ¿O sí?'),
], mus='suave', chip=C('7'), amb='noche', seed=3)

# 6 FINAL: la azotea
esc('narr', [
  ('azotea;nite;S=sonrisa@0.64;X=preocupado@0.32;gp', 'El último día, Sofía te pidió que subieras a la azotea del colegio. Tenía una bolsa de papel en la mano.'),
  ('azotea;nite;S=sonrisa@0.5;pp', '@S Pan de la panadería. Recién hecho. Mi mamá dice que es para el del sobre.'),
  ('azotea;nite;X=sonrojado@0.5;pp', '@X ¿Y por qué me lo das a mí?'),
  ('azotea;nite;S=picaro@0.5;pp', '@S Porque el sobre tenía tu letra. Esa ge rara que haces. La conozco desde séptimo.'),
  ('azotea;nite;X=sorprendido@0.5;ojos;kw:¡LO SABÍA!', 'Lo sabía. Lo supo todo el tiempo.'),
  ('azotea;nite;X=triste@0.5;pp', '@X Entonces ya nunca voy a saber si te gusto yo… o la plata.'),
  ('azotea;nite;S=sonrisa@0.5;pp;obj:celu', 'Sofía sacó su celular. Te mostró una foto. Era de hace un año: tú, en la cafetería, compartiendo tu almuerzo con ella. Cuando no tenías ni para el bus.'),
  ('azotea;nite;S=sonrojado@0.5;ojos', '@S Esa foto la tengo guardada desde antes de tu lotería. Ahí ya me gustabas.'),
  ('azotea;nite;X=riendo@0.36;S=riendo@0.64;ots0;fx:confeti', 'Y por primera vez en toda la semana, te sentiste rico de verdad.'),
], mus='romance', chip=C('7'), amb='noche', seed=4)

# 7 CIERRE + PREGUNTA
esc('narr', [
  ('comedor;MT=sorprendido@0.6;X=sonrisa@0.32;gp', 'Al otro día, Mateo los vio compartiendo el mismo pan en el recreo.'),
  ('comedor;MT=riendo@0.5;pp', '@MT ¿Dos mil millones y comparten un pan? Ustedes están locos.'),
  ('comedor;X=riendo@0.5;pp', 'Puede ser. Pero era el mejor pan del mundo.'),
  ('patio;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿LE CONTARÍAS?', 'Y tú: si ganaras la lotería mañana, ¿se lo contarías a tu crush? ¿O lo esconderías como Xeno? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
