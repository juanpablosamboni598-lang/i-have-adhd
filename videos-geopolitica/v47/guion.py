"""v47 · ¿Qué pasaría si pudieras LEER LA MENTE de todos? — motor v42 (indexV47 = indexV46 con data47).
Voz: la prueba que aprobó el dueño el 11 dic (Marco narr sola, sin prosodia ni énfasis, velocidad natural) -> pipeline47.sh.
Inicio nuevo: premisa + consecuencia en la frase 1, peligro antes del s15 (el poder se apaga a medianoche),
misterio abierto (¿qué piensa Sofía después de "XENO…"?) que se resuelve al final.
Miniatura del dueño: Xeno con las manos en la cabeza, Sofía con libros, burbuja "XENO…" tapada, Mateo pensando en pizza.
Historia de ficción. Datos reales:
- Gilovich, Savitsky y Medvec, 1998 (Journal of Personality and Social Psychology, "ilusión de transparencia"):
  quienes mentían creyeron que casi la mitad de los observadores los descubriría; en realidad, alrededor de una cuarta parte.
- Stinson e Ickes, 1992 (Journal of Personality and Social Psychology, "precisión empática"): adivinando pensamientos
  ajenos, los desconocidos aciertan alrededor del 20 % y los amigos un poco más del 30 %."""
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
  ('pasillo;S=sonrisa@0.5;pp;th:XENO… ???;kw:¿ME PIENSA?;sh', 'Imagina que puedes leer la mente de todos… y la chica que te gusta está pensando en ti ahora mismo.'),
  ('pasillo;X=sorprendido@0.5;pp;th:¿¿yo??', 'Puedes ver tu nombre en su burbuja. Pero el resto está borroso. Como si alguien lo tapara a propósito.'),
  ('pasillo;X=asustado@0.5;pp;ui:SE APAGA A MEDIANOCHE', 'Y el poder se apaga a medianoche. Para siempre. Si no lo lees antes, nunca vas a saber qué pensaba de ti.'),
  ('pasillo;MT=riendo@0.5;pp;th:pizza', 'Mientras tanto, tu mejor amigo solo piensa en pizza. Como siempre.'),
], mus='epico', amb='colegio', gancho=True, seed=1)

# 1 EL PODER APARECE (salto de una frase)
esc('narr', [
  ('cocina;M=sonrisa@0.5;pp;th:¿se lavó los dientes?', 'Todo empezó esta mañana. Bajaste a desayunar y encima de tu mamá apareció una burbuja.'),
  ('cocina;X=sorprendido@0.5;pp;kw:¿QUÉ?', 'Decía: ¿se lavó los dientes? Y no, no te los habías lavado.'),
  ('cocina;M=pensando@0.5;pp;th:no, no se los lavó', '@M ¿Te lavaste los dientes, mi amor?'),
  ('cocina;X=riendo@0.5;pp', '@X Sí, ma. Dos veces.'),
  ('cocina;M=enojado@0.5;pp;th:mentiroso', 'Mentiroso, pensó ella. Y lo leíste clarito. Ahí entendiste que no estabas soñando. Podías leer mentes. Todas.'),
  ('salon;T=normal@0.5;pp;th:quiero dormir;kw:ZZZ', 'En el colegio, el profe de matemáticas explicaba ecuaciones con mucha energía. Y en su burbuja: quiero dormir. Quiero dormir. Quiero dormir.'),
  ('salon;X=riendo@0.5;pp', 'Fue la clase más honesta de toda tu vida.'),
  ('salon;T=sorprendido@0.5;pp;th:¿quién se rió?', '@T ¿De qué se ríe, joven? ¿Quiere pasar al tablero?'),
  ('salon;X=asustado@0.5;pp', 'Pasaste al tablero. Y mientras resolvías la ecuación, el profe pensaba: ojalá se equivoque rápido para irme a almorzar.'),
], mus='comedia', amb='colegio', seed=2)

# 2 LA BURBUJA DE SOFÍA
esc('narr', [
  ('salon;S=sonrisa@0.5;pm;sh', 'Y entonces entró Sofía.'),
  ('salon;S=sonrojado@0.5;pp;th:XENO… ???', 'Su burbuja decía tu nombre. Con tres puntos suspensivos. Y después, nada. Una mancha borrosa.'),
  ('salon;X=pensando@0.5;pp;th:¿xeno qué?', '@X Xeno qué. ¿Xeno qué? ¿Xeno es lindo? ¿Xeno huele raro?'),
  ('salon;S=sonrisa@0.5;pp', '@S Hola, Xeno. ¿Hiciste la tarea?'),
  ('salon;X=sonrojado@0.5;pp;kw:¿TAREA?', '@X Sí. No. Digo… ¿cuál tarea?'),
  ('salon;S=riendo@0.5;pp;th:XENO… ???', 'Ella se rió. Y la mancha se puso más borrosa todavía. Como si el poder supiera que eso era lo único que de verdad te importaba.'),
  ('salon;X=preocupado@0.5;pm;ui:12 HORAS', 'Quedaban doce horas. Y la única mente que no podías leer era la que más querías leer.'),
], mus='comedia', amb='colegio', seed=3)

# 3 MATEO, LA PIZZA + dato 1
esc('narr', [
  ('comedor;MT=riendo@0.5;gente;pm;th:pizza', 'En el almuerzo le contaste todo a Mateo. Tu secreto más grande. Tu superpoder.'),
  ('comedor;MT=pensando@0.5;pp;th:pizza', '@MT Ajá. Increíble. Oye, ¿te vas a comer eso?'),
  ('comedor;X=enojado@0.5;pp;kw:PIZZA', 'Su burbuja: pizza. Siempre pizza. Le acababas de decir que lees mentes y él pensaba en pizza con piña.'),
  ('comedor;MT=sorprendido@0.5;pp;th:¿sabe lo de la piña?', '@MT Espera. ¿Cómo sabías lo de la piña?'),
  ('comedor;X=riendo@0.5;pp', '@X Te lo dije. Leo mentes. Y tú tienes muy poca.'),
  ('comedor;X=pensando@0.5;pm;kw:NADIE TE LEE', 'Y esto es real: en mil novecientos noventa y ocho, unos psicólogos pidieron a varias personas que mintieran delante de otras. Los mentirosos creyeron que casi la mitad los iba a descubrir. En realidad, los descubrió más o menos uno de cada cuatro.'),
  ('comedor;X=sorprendido@0.5;pp;th:¿y Sofía?', 'O sea, todos creemos que se nos nota lo que pensamos. Y casi nunca se nota. A lo mejor Sofía tampoco sabía lo que tú pensabas de ella.'),
], mus='comedia', amb='colegio', seed=4)

# 4 BRUNO: "QUE NO ME VEA"
esc('tension', [
  ('pasillo;K=enojado@0.5;pp;th:que no me vea', 'En el pasillo apareció Bruno. El grandote. El que te esconde la mochila desde primero.'),
  ('pasillo;K=enojado@0.5;pp', '@K ¿Qué me miras, nerd?'),
  ('pasillo;X=sorprendido@0.5;pp;th:que no me vea;kw:¿MIEDO?', 'Pero su burbuja decía otra cosa: que no me vea, que no me vea. Bruno no te miraba a ti. Se escondía de alguien.'),
  ('pasillo;C=sonrisa@0.5;pp;th:¿dónde está Bruno?', 'De Valeria. Que venía por el pasillo pensando: ¿dónde está Bruno? Le traje galletas.'),
  ('pasillo;X=riendo@0.5;pp', '@X Bruno. Está detrás de ti. Le traen galletas.'),
  ('pasillo;K=sonrojado@0.5;pp;kw:ROJO', 'Bruno se puso rojo como un semáforo. Y por primera vez en la historia, no te escondió la mochila. Te debía una.'),
  ('pasillo;X=pensando@0.5;pm;ui:6 HORAS', 'Seis horas para medianoche. Y Sofía seguía siendo una mancha. Una mancha muy bonita, pero una mancha.'),
], mus='tension', amb='colegio', seed=5)

# 5 LA BIBLIOTECA + dato 2
esc('tension', [
  ('biblio;X=pensando@0.5;pm;th:¿cómo la leo?', 'Esa tarde, en la biblioteca, intentaste todo. Mirarla fijo. Mirarla de reojo. Mirarla con los ojos entrecerrados, como un pirata.'),
  ('biblio;S=sonrisa@0.5;pp;th:XENO… ???', 'Nada. La mancha no se movía. Era la única mente del colegio con contraseña.'),
  ('biblio;X=preocupado@0.5;pm;kw:20 %', 'Y esto también es real: en mil novecientos noventa y dos, unos investigadores midieron cuánto aciertan las personas cuando adivinan lo que piensa el otro. Entre desconocidos, alrededor de veinte por ciento. Entre amigos, un poco más de treinta.'),
  ('biblio;X=triste@0.5;pp;th:sin poder: 30 %', 'Sin superpoderes, casi nunca sabemos lo que piensa alguien. Ni siquiera la gente que queremos.'),
  ('biblio;X=asustado@0.5;pp;ui:2 HORAS', 'Dos horas. Y te diste cuenta de algo terrible: el poder no te iba a decir lo que Sofía pensaba. Ibas a tener que preguntarle.'),
], mus='tension', amb='cuarto', seed=6)

# 6 LA FERIA: Mateo empuja
esc('narr', [
  ('patio;X=preocupado@0.42;MT=riendo@0.58;pm;th:pizza', 'En la feria del colegio, Mateo te encontró temblando al lado del puesto de algodón de azúcar.'),
  ('patio;MT=picaro@0.5;pp;th:pizza… y ve a hablarle', '@MT Hermano. Hasta yo puedo leer tu mente. Y yo solo pienso en pizza.'),
  ('patio;X=asustado@0.5;pp', '@X ¿Y si su burbuja dice: Xeno, qué raro es?'),
  ('patio;MT=riendo@0.5;pp;th:pizza', '@MT Hermano, eres raro. Eso ya lo sabe todo el colegio. Y aun así se sienta contigo en clase.'),
  ('patio;MT=decidido@0.5;pp;th:ve ya', '@MT ¿Y si dice otra cosa? Nunca lo vas a saber si no le hablas. Ve. Yo me como tu algodón.'),
  ('patio;X=decidido@0.5;pp;kw:30 MINUTOS;ui:30 MIN', 'Treinta minutos para medianoche. Caminaste hacia ella. Las piernas te temblaban como gelatina.'),
], mus='suave', amb='colegio', seed=7)

# 7 CLÍMAX: se lee la burbuja (casilleros, con buen gusto)
esc('susp', [
  ('pasillo;S=sonrisa@0.5;pm', 'La encontraste en el pasillo de los casilleros, guardando sus libros morados.'),
  ('pasillo;X=sonrojado@0.36;S=sonrisa@0.64;pm;th:XENO… ???;sh', 'Su burbuja seguía igual. Tu nombre y una mancha.'),
  ('pasillo;X=sonrojado@0.5;pp;th:¡dile algo!', '@X Sofía. Te tengo que decir algo. Llevo todo el día queriendo saber qué piensas de mí.'),
  ('pasillo;S=sorprendido@0.5;pp', '@S ¿Y por qué no me preguntaste?'),
  ('pasillo;X=sonrojado@0.5;pp', '@X Porque me daba miedo la respuesta. Me gustas. Desde hace mucho.'),
  ('pasillo;S=sonrojado@0.5;pp;th:XENO… ¡POR FIN ME HABLÓ!;fx:brillo;kw:¿ME PIENSA?', 'Y la mancha desapareció. Su burbuja decía: Xeno… ojalá me hable primero. Siempre había dicho eso. Todo el día.'),
  ('pasillo;S=riendo@0.5;pp', '@S Yo también te quería decir algo. Pero pensé que se me notaba.'),
  ('pasillo;X=asustado@0.5;ojos;ui:00:00', 'Y justo a medianoche, todas las burbujas se apagaron como velas.'),
], mus='triste', amb='silencio', seed=8)

# 8 CIERRE + pregunta doble + parte 2
esc('narr', [
  ('pasillo;S=riendo@0.42;X=sonrojado@0.58;pm', 'No necesitaste el poder. Solo necesitabas decirlo en voz alta. Ella sonrió, te dio un empujoncito en el hombro y se fue a la feria.'),
  ('pasillo;X=pensando@0.5;pp;th:sin poder', 'Ya no podías leer ninguna mente. Y por primera vez, no te importó.'),
  ('pasillo;MT=riendo@0.5;pp;th:pizza', '@MT ¿Y? ¿Qué pensaba? Cuéntame. Te guardé la mitad del algodón.'),
  ('pasillo;X=riendo@0.5;pp', 'Mateo no te guardó nada. Pero por su cara, seguía pensando en pizza.'),
  ('pasillo;K=picaro@0.5;pp;kw:¿PARTE 2?', 'Al día siguiente, alguien te miró desde el fondo del salón y te sonrió raro. Como si supiera exactamente lo que estabas pensando. Pero eso es otra historia.'),
  ('patio;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿Y TÚ?', 'Y tú: ¿qué mente querrías leer primero? ¿Y qué pensamiento tuyo no querrías que nadie leyera nunca? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
