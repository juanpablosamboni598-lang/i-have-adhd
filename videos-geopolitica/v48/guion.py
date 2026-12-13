"""v48 · ¿Qué pasaría si pudieras RETROCEDER 10 SEGUNDOS? — motor v42 (indexV48 = indexV47 con data48).
Voz: la misma del v47 (Marco narr sola, sin prosodia ni énfasis, velocidad natural) -> pipeline48.sh.
Inicio nuevo: premisa + consecuencia en la frase 1, peligro antes del s15 (quedan 3 retrocesos),
misterio abierto (¿por qué Sofía dice "¿otra vez?"?) que se resuelve al final (ella también retrocede).
Miniatura del dueño: Sofía agarra a Xeno del buzo con chispas azules en los ojos, jugo congelado en el aire,
reloj con rebobinar, Mateo con pizza, "¿OTRA VEZ?".
Historia de ficción. Datos reales:
- Gilovich, Medvec y Savitsky, 2000 (Journal of Personality and Social Psychology, "efecto foco"): estudiantes
  con una camiseta vergonzosa creyeron que la notaría cerca de la mitad del salón; la notó cerca de una cuarta parte.
- Gilovich y Medvec, 1995 (Psychological Review, "la experiencia del arrepentimiento"): a corto plazo lamentamos más
  lo que hicimos; con los años, lamentamos más lo que no nos atrevimos a hacer."""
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
  ('comedor;S=sorprendido@0.5;pp;fx:jugo;kw:¡SPLASH!;sh', 'Imagina que puedes retroceder el tiempo diez segundos… y acabas de tirarle el jugo encima a la chica que te gusta.'),
  ('comedor;X=asustado@0.5;pp;fx:rebobinar', 'No pasa nada. Cierras los ojos, aprietas los puños y el jugo vuelve al vaso. Como si nunca hubiera pasado.'),
  ('comedor;X=preocupado@0.5;pp;ui:QUEDAN 3', 'Pero cada retroceso se gasta. Esta mañana tenías diez. Ahora te quedan tres. Y cuando se acaben, se acaban para siempre.'),
  ('comedor;S=sonrisa@0.5;pp;kw:¿OTRA VEZ?', 'Y lo peor no es eso. Lo peor es que Sofía te mira, levanta una ceja y te dice en voz bajita: ¿otra vez?'),
  ('comedor;MT=riendo@0.5;gente;pm;th:pizza', 'Para entender esto, hay que volver a esta mañana.'),
], mus='epico', amb='colegio', gancho=True, seed=1)

# 1 EL PODER APARECE
esc('narr', [
  ('cocina;X=sorprendido@0.5;pp;fx:tostada;kw:¡PLAF!', 'Esta mañana se te cayó la tostada al piso. Con la mermelada para abajo. Como siempre.'),
  ('cocina;X=pensando@0.5;pp;fx:rebobinar', 'Pensaste: ojalá pudiera devolver el tiempo. Y el tiempo se devolvió. La tostada volvió a tu mano, entera, brillante, con su mermelada intacta.'),
  ('cocina;M=sonrisa@0.5;pp', '@M ¿Por qué miras la tostada como si fuera un milagro?'),
  ('cocina;X=riendo@0.5;pp', '@X Porque es un milagro, ma.'),
  ('cocina;X=decidido@0.5;pm;ui:QUEDAN 9', 'Y en la esquina de tus ojos apareció un número azul: nueve. Lo entendiste al instante. Cada retroceso se gastaba.'),
  ('salon;T=enojado@0.5;pp;th:examen sorpresa;kw:¡EXAMEN!', 'En el colegio, el profe anunció un examen sorpresa. Retrocediste para estudiar diez segundos más. Diez segundos no sirven para nada. Ocho.'),
  ('salon;T=sorprendido@0.5;pp', '@T ¿Por qué tiene esa cara, joven? ¿Ya terminó?'),
  ('salon;X=asustado@0.5;pp;ui:QUEDAN 5', 'Retrocediste para cambiar una respuesta. Y otra. Y otra. A media mañana te quedaban cinco. Y ni siquiera sabías si las respuestas nuevas eran mejores.'),
], mus='comedia', amb='colegio', seed=2)

# 2 MATEO Y EL CHISTE MALO + dato 1
esc('narr', [
  ('patio;MT=riendo@0.5;pp;th:chiste buenísimo', '@MT ¿Qué le dice una pizza a otra pizza? ¡Qué buena masa tienes!'),
  ('patio;X=enojado@0.5;pp;fx:rebobinar', 'Retrocediste sin querer. Y Mateo, como no sabía nada, lo volvió a contar.'),
  ('patio;MT=riendo@0.5;pp;th:chiste buenísimo;kw:¿OTRA VEZ?', '@MT ¿Qué le dice una pizza a otra pizza? ¡Qué buena masa tienes!'),
  ('patio;X=pensando@0.5;pm;ui:QUEDAN 4', 'El mismo chiste. La misma risa. Y otro retroceso perdido. Te quedaban cuatro, y ninguno lo habías usado para algo importante.'),
  ('patio;X=preocupado@0.5;pm;kw:TODOS TE MIRAN', 'Y esto es real: en el año dos mil, unos psicólogos le pusieron a unos estudiantes una camiseta muy vergonzosa y los mandaron a un salón lleno de gente.'),
  ('patio;X=sorprendido@0.5;pp;kw:¼', 'Ellos creyeron que casi la mitad del salón la iba a notar. En realidad, la notó más o menos uno de cada cuatro. Le llamaron el efecto foco: creemos que todos nos están mirando. Y casi nadie nos está mirando.'),
], mus='comedia', amb='colegio', seed=3)

# 3 EL JUGO: el retroceso del gancho
esc('tension', [
  ('comedor;X=sonrojado@0.5;pm;gente', 'Y entonces llegó el almuerzo. Y Sofía se sentó en tu mesa. Sola. Contigo.'),
  ('comedor;S=sonrisa@0.5;pp', '@S Hola, Xeno. ¿Me pasas el jugo?'),
  ('comedor;S=sorprendido@0.5;pp;fx:jugo;sh', 'Le pasaste el jugo. Directo a su chaqueta morada.'),
  ('comedor;X=asustado@0.5;pp;fx:rebobinar;ui:QUEDAN 3', 'Retroceso. El jugo volvió al vaso. Esta vez se lo pasaste con las dos manos, despacito, como si fuera una bomba.'),
  ('comedor;S=sonrisa@0.5;pp;kw:¿OTRA VEZ?', '@S ¿Otra vez?'),
  ('comedor;X=sorprendido@0.5;pp;th:¿¿se acuerda??', '@X ¿Otra vez qué?'),
  ('comedor;S=riendo@0.5;pp', '@S Nada. Gracias por el jugo.'),
  ('comedor;X=preocupado@0.5;pm;ui:QUEDAN 3', 'Nadie se acordaba nunca de los retrocesos. Ni tu mamá, ni el profe, ni Mateo con su chiste. Nadie. Entonces, ¿por qué ella sí?'),
], mus='tension', amb='colegio', seed=4)

# 4 BRUNO Y EL CHARCO
esc('narr', [
  ('pasillo;K=enojado@0.5;pp;kw:¡CHARCO!', 'En el pasillo había un charco enorme. Y Bruno, el grandote que te esconde la mochila desde primero, venía corriendo directo hacia él.'),
  ('pasillo;K=sorprendido@0.5;pp;kw:¡PLAF!', 'Se resbaló. Cayó sentado. Todo el colegio se rió.'),
  ('pasillo;X=pensando@0.5;pp;fx:rebobinar;ui:QUEDAN 2', 'Y tú, sin saber muy bien por qué, gastaste un retroceso en él.'),
  ('pasillo;X=decidido@0.5;pp', '@X ¡Bruno! Cuidado con el charco.'),
  ('pasillo;K=sorprendido@0.5;pp', '@K ¿Qué charco? Ah. Ese charco.'),
  ('pasillo;K=sonrojado@0.5;pp;kw:TE DEBO UNA', 'Bruno lo esquivó. Te miró raro. Y por primera vez en la historia, no te escondió la mochila. Te debía una.'),
  ('pasillo;X=preocupado@0.5;pm;ui:QUEDAN 2', 'Dos retrocesos. Habías gastado ocho en tostadas, exámenes, chistes de pizza y charcos. Y la única cosa que de verdad querías arreglar todavía no había pasado.'),
], mus='comedia', amb='colegio', seed=5)

# 5 BIBLIOTECA + dato 2
esc('tension', [
  ('biblio;X=pensando@0.5;pm;ui:QUEDAN 2', 'Esa tarde, en la biblioteca, hiciste cuentas. Dos retrocesos. Dos oportunidades de decirle a Sofía lo que sentías, y arreglarlo si salía mal.'),
  ('biblio;X=preocupado@0.5;pm;kw:ARREPENTIDO', 'Y esto también es real: en mil novecientos noventa y cinco, dos psicólogos estudiaron de qué se arrepiente la gente.'),
  ('biblio;X=triste@0.5;pp', 'A corto plazo, nos arrepentimos más de lo que hicimos. Pero con los años, nos arrepentimos mucho más de lo que no nos atrevimos a hacer.'),
  ('biblio;S=sonrisa@0.5;pp;kw:¿OTRA VEZ?', 'Sofía estaba dos mesas más allá. Te miró. Y otra vez, sin que hicieras nada, movió los labios: ¿otra vez?'),
  ('biblio;X=asustado@0.5;pp;th:¿qué sabe?', 'Esta vez no habías retrocedido. Ni una sola vez. Te dio un escalofrío.'),
], mus='tension', amb='cuarto', seed=6)

# 6 LA FERIA: Mateo empuja
esc('narr', [
  ('patio;X=preocupado@0.42;MT=riendo@0.58;pm;th:pizza', 'En la feria del colegio, Mateo te encontró escondido detrás del puesto de algodón de azúcar.'),
  ('patio;MT=picaro@0.5;pp', '@MT Hermano. Llevas todo el día raro. ¿Qué te pasa?'),
  ('patio;X=asustado@0.5;pp', '@X ¿Y si le digo que me gusta y sale mal?'),
  ('patio;MT=riendo@0.5;pp;th:pizza', '@MT Si sale mal, por lo menos te va a salir mal una sola vez. No como mi chiste de la pizza.'),
  ('patio;MT=decidido@0.5;pp', '@MT Ve. Y no lo arregles. Las cosas bonitas no se ensayan.'),
  ('patio;X=decidido@0.5;pp;kw:ÚLTIMOS 2;ui:QUEDAN 2', 'Dos retrocesos. Caminaste hacia ella. Las piernas te temblaban como gelatina.'),
], mus='suave', amb='colegio', seed=7)

# 7 CLÍMAX: el comedor, como la miniatura (con buen gusto)
esc('susp', [
  ('comedor;S=sonrisa@0.5;pm', 'La encontraste en el comedor vacío, con un vaso de jugo en la mano. El mismo jugo.'),
  ('comedor;X=sonrojado@0.36;S=sonrisa@0.64;pm;sh', '@X Sofía. Te tengo que decir algo. Me gustas. Desde hace mucho. Y hoy me tiré… digo, te tiré… el jugo… bueno, casi.'),
  ('comedor;X=asustado@0.5;pp;ui:QUEDAN 2', 'Te salió fatal. Cerraste los ojos para retroceder. Ibas a gastar el penúltimo.'),
  ('comedor;S=decidido@0.5;pp;kw:¡NO!', '@S ¡No! No lo retrocedas. Ya me lo dijiste siete veces hoy. Y esta es la mejor.'),
  ('comedor;X=sorprendido@0.5;pp;kw:¿SIETE?', '@X ¿Siete veces? ¿Cómo que siete?'),
  ('comedor;S=sonrojado@0.5;pp;fx:brillo;kw:¿OTRA VEZ?', 'Y en sus ojos brillaron unas chispitas azules. Las mismas que tú veías en el espejo. Sofía también podía retroceder el tiempo.'),
  ('comedor;S=riendo@0.5;pp', '@S Cada vez que te ponías nervioso y te ibas, yo lo devolvía. Para ver si esta vez te quedabas.'),
  ('comedor;X=sonrojado@0.5;pp;ui:QUEDAN 0', 'Ella había gastado todos los suyos. Por ti.'),
], mus='triste', amb='silencio', seed=8)

# 8 CIERRE + pregunta doble + parte 2
esc('narr', [
  ('comedor;S=riendo@0.42;X=sonrojado@0.58;pm', 'Esta vez no retrocediste. Te quedaste. Ella te dio un empujoncito en el hombro y te robó un sorbo de jugo.'),
  ('comedor;X=pensando@0.5;pp;ui:QUEDAN 2', 'Te sobraron dos retrocesos. Y por primera vez en el día, no quisiste usar ninguno.'),
  ('patio;MT=riendo@0.5;pp;th:pizza', '@MT ¿Y? ¿Qué te dijo? ¿Qué le dice una pizza a otra pizza?'),
  ('patio;X=riendo@0.5;pp', 'Ese chiste, Mateo te lo contó tres veces más. Y no había forma de retrocederlo.'),
  ('pasillo;K=picaro@0.5;pp;kw:¿PARTE 2?', 'Al día siguiente, Bruno te esperó en el pasillo y te dijo: gracias por lo del charco. Él no tenía por qué acordarse. Pero eso es otra historia.'),
  ('patio;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿Y TÚ?', 'Y tú: ¿qué momento de tu vida retrocederías? ¿Y cuál no cambiarías nunca? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
