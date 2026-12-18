"""v51 · ¿Qué pasaría si tu CRUSH pudiera ESCUCHAR todo lo que PIENSAS? 😳 — motor v42 (indexV51 = indexV50 con data51).
Tema elegido el 18 dic 2026 con NexLev (2 youtube_search, último mes, MX): "Y si tu CRUSH pudiera escuchar todo lo que
piensas?" sacó 142 mil vistas en 5 días (Hipotex) y "el regalo de Navidad de tu crush" 431 mil en 2 días (MasterBlox).
Se copia solo la mecánica (el poder apunta a ti + plazo navideño); historia propia.
Reglas del 13 dic (CLAUDE.md):
- Frase 1 = escena en presente (examen, piensas "qué bonita" y ella voltea). Pago de la miniatura a los ~5 s. Sin volver atrás.
- Regla + hoja de ruta con plazo antes de 0:40: 10 metros; el viernes es el amigo secreto y te tocó ella.
- Escala: ella → el chat de todo el colegio (#LaVozDeSofía) → Bruno quiere desenmascararte frente a todos en la fiesta.
- 15 decorados; 4 en el primer minuto; máx. 5 planos seguidos por decorado; un `gp` por escena; objetos y notas.
- Siembra y pago: el villancico de Mateo que desafinas (Sofía te reconoce por eso), la bufanda roja de la abuela
  (el regalo) y la regla de los 10 metros (estás a salvo a 11 m y decides acercarte).
- Giro: Sofía sabía que eras tú desde el martes, miente por ti frente a todos y también le gustas.
- Parte 2: ahora Bruno oye los pensamientos de Mateo.
Miniatura (si el dueño no manda una: render THUMB51): mismo dibujo del video. Xeno a la izquierda tapándose la boca,
asustado, con burbuja de pensamiento "me gustas"; Sofía a la derecha sonrojada con la mano en la oreja; etiqueta neón
magenta "TE OYE 100%"; etiquetas "TÚ" y "TU CRUSH"; texto "¡TE OYE!". Con buen gusto: son adolescentes.
Historia de ficción. Datos (verificados):
- Tseng y Poppenk (2020), Nature Communications 11: con "gusanos de pensamiento" en resonancia, estimaron ~6.200
  pensamientos nuevos al día (Queen's University, Canadá). Es una estimación.
- Killingsworth y Gilbert (2010), "A wandering mind is an unhappy mind", Science 330: la mente divaga el 46,9 % del
  tiempo despierto."""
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


# 0 GANCHO: escena en presente, pago a los ~5 s, regla y plazo antes de 0:40. Sin volver atrás.
esc('susp', [
  ('salon;X=pensando@0.5;gente;gp;th:qué bonita es…', 'Examen de matemáticas. Silencio total. Y tú piensas, sin abrir la boca: qué bonita es Sofía.'),
  ('salon;S=sorprendido@0.5;pp;kw:¿QUIÉN DIJO ESO?', '@S ¿Quién dijo eso?'),
  ('salon;S=sonrojado@0.5;pm;et:S=TE OYE 100%#m', 'Nadie dijo nada. Pero Sofía, la chica que te gusta, lo oyó. Clarito. Dentro de su cabeza.'),
  ('neutro;nota:Regla|10 metros', 'Desde hoy, todo lo que piensas a menos de diez metros de ella, Sofía lo escucha. Como una voz. Y no sabe de quién es.'),
  ('salon;T=enojado@0.5;pp', '@T Señorita, en un examen no se habla.'),
  ('salon;X=asustado@0.5;pp;th:no pienses… no pienses…', 'Y tú solo pensabas: no pienses, no pienses, no pienses. Ella oyó eso también.'),
  ('pasillo;X=asustado@0.5;gente;gp;ui:FALTAN 5 DÍAS;obj:pastel', 'Y lo peor: el viernes es la fiesta de Navidad del colegio. El amigo secreto. Y a ti te tocó ella.'),
  ('pasillo;X=decidido@0.5;pp;kw:VIERNES', 'Si piensas en el regalo, arruinas la sorpresa. Si piensas que te gusta, frente a todo el colegio, ella sabrá que la voz eres tú.'),
], mus='tension', amb='silencio', gancho=True, seed=1)

# 1 LUNES: villancico de Mateo (siembra 1), bufanda de la abuela (siembra 2), dato 1
esc('narr', [
  ('patio;MT=riendo@0.5;gente;gp;th:pizza', 'En el recreo se lo contaste a Mateo, tu mejor amigo. Él tenía la solución para todo.'),
  ('patio;MT=picaro@0.5;pp;kw:EL TRUCO', '@MT Fácil. Cuando no quieras que te oigan, canta un villancico en tu cabeza. Los peces en el río. Tapa todo.'),
  ('patio;X=pensando@0.5;pp;th:los peces en el río…', 'Lo probaste. Los peces en el río. Tú cantas igual de desafinado en la cabeza que en la clase de música.'),
  ('comedor;S=preocupado@0.5;gente;pm', 'En el comedor, Sofía estaba triste. Había perdido la bufanda roja que le tejió su abuela.'),
  ('comedor;S=sorprendido@0.5;pp;kw:¿OTRA VEZ?', '@S ¿Otra vez la voz? Ahora dice que le gusta mi bufanda. ¡Si ya no la tengo!'),
  ('comedor;X=sonrojado@0.5;pp;et:X=NERVIOS 80%#r', 'Ochenta por ciento de nervios. Te alejaste diez metros. Contaste los pasos. Silencio.'),
  ('pasillo;X=pensando@0.5;gente;pm;nota:6.200 pensamientos|al día · Tseng, 2020', 'Y esto es real: en dos mil veinte, un estudio de la universidad de Queen\'s, en Canadá, estimó que tenemos unos seis mil doscientos pensamientos al día.'),
  ('biblio;X=preocupado@0.5;gente;pm;th:6.200…', 'Seis mil doscientos. Y Sofía iba a oír cada uno de los que tuvieras cerca de ella.'),
], mus='comedia', amb='colegio', seed=2)

# 2 MARTES: Bruno sospecha, el chat, la regla de los 10 metros en uso
esc('tension', [
  ('gimnasio;X=asustado@0.5;gente;gp;ui:FALTAN 4 DÍAS', 'Martes. Educación física. Bruno, el grandote que te esconde la mochila desde primero, se paró frente a Sofía.'),
  ('gimnasio;K=picaro@0.5;pp;kw:¿UNA VOZ?', '@K ¿Que oyes una voz? Seguro es un fantasma. O un perdedor.'),
  ('gimnasio;X=enojado@0.5;pp;th:Bruno huele a calcetín', 'Y tú pensaste, sin querer: Bruno huele a calcetín.'),
  ('gimnasio;S=riendo@0.5;pp;kw:¡JA!', 'Sofía se rió tanto que se cayó del banco.'),
  ('gimnasio;K=enojado@0.5;pp', '@K ¿De qué te ríes? ¿Qué te dijo la voz?'),
  ('salon;S=riendo@0.5;pp', '@S Que hueles a calcetín. Y tiene razón.'),
  ('salon;X=preocupado@0.5;gente;gp;fx:chat;chat:#LaVozDeSofía|¿quién es?|300 videos', 'Esa tarde ya era tendencia en el chat del colegio. La voz de Sofía. Trescientos videos. Todos buscaban al dueño.'),
  ('escalera;X=pensando@0.5;pm;obj:reloj;et:X=DISTANCIA 11 M#a', 'Así que hiciste un plan: siempre a once metros. En clase, en la fila, en la escalera. Once metros exactos.'),
  ('escalera;S=sonrisa@0.5;pp;th:¿volverá?', 'Y lo raro fue que Sofía, cuando no oía la voz, la buscaba.'),
], mus='tension', amb='colegio', seed=3)

# 3 MIÉRCOLES: el detector de Bruno, dato 2, el regalo y el villancico
esc('susp', [
  ('pasillo;K=decidido@0.5;gente;gp;ui:FALTAN 3 DÍAS;kw:¡TE VOY A ENCONTRAR!', 'Miércoles. Bruno anunció su plan frente a todos.'),
  ('pasillo;K=picaro@0.5;pp', '@K En la fiesta, cada uno se acerca a Sofía y piensa algo. Cuando ella oiga la voz, sabremos quién es. Y se lo diremos a todo el colegio.'),
  ('pasillo;MT=asustado@0.5;pp;th:pizza', '@MT Hermano, estás muerto. Muy muerto.'),
  ('patio;X=pensando@0.5;gente;gp;nota:Mente que divaga|47 % · Science, 2010', 'Y esto también es real: en dos mil diez, Matthew Killingsworth y Daniel Gilbert vieron que pasamos casi la mitad del día, un cuarenta y siete por ciento, pensando en otra cosa.'),
  ('musica;S=sonrisa@0.5;pp', 'Esa tarde, en el salón de música, Sofía practicaba un villancico para la fiesta.'),
  ('musica;X=sonrojado@0.5;pp;th:una bufanda roja…', 'Y tú, sin querer, pensaste en tu regalo: una bufanda roja. Nueva.'),
  ('musica;X=asustado@0.5;pp;th:los peces en el río…;kw:¡LOS PECES!', 'Los peces en el río. Los peces en el río. Los peces en el río. Durante una hora.'),
  ('musica;S=riendo@0.5;pp', '@S Ahora la voz canta. Y desafina horrible.'),
  ('azotea;S=pensando@0.5;gp', 'Pero esa noche, Sofía le contó a su diario que era la única voz de la semana que la hacía reír.'),
], mus='comedia', amb='colegio', seed=4)

# 4 JUEVES: la bufanda con mamá, el miedo, el pacto
esc('tension', [
  ('calle;X=preocupado@0.5;gente;gp;ui:FALTA 1 DÍA', 'Jueves. Recorriste la calle de las tiendas. No había ninguna bufanda roja como la de la abuela.'),
  ('cocina;M=sonrisa@0.5;pp;obj:reloj', '@M Mijo, yo sé tejer. Si me ayudas, a medianoche está lista.'),
  ('cocina;X=sonrisa@0.42;M=sonrisa@0.58;pm', 'Y tejieron. Tú enredabas la lana. Tu mamá la desenredaba. Cuatro horas.'),
  ('cuarto;nite;X=preocupado@0.5;pm;et:X=NERVIOS 95%#r', 'A medianoche la bufanda estaba lista. Y tú, muerto de miedo.'),
  ('cuarto;nite;X=pensando@0.5;pp;th:diez metros…', 'Podías dejar el regalo en la mesa y quedarte a diez metros. Nadie se enteraría.'),
  ('conserje;MT=decidido@0.5;pm', '@MT O se la das en la mano. Y cantas los peces en el río más fuerte que nunca.'),
], mus='tension', amb='noche', seed=5)

# 5 VIERNES: la fiesta, el detector, los 10 metros, el regalo y el giro
esc('susp', [
  ('fiesta;X=preocupado@0.5;gente;gp;fx:reflectores;ui:HOY', 'Viernes. La fiesta de Navidad. Todo el colegio. Y Bruno, con un micrófono.'),
  ('fiesta;K=picaro@0.5;pp;kw:¡EN FILA!', '@K Uno por uno. Se acercan a Sofía y piensan algo. A ver quién es la voz.'),
  ('fiesta;S=preocupado@0.5;pm', 'Treinta compañeros pasaron frente a ella. Sofía negaba con la cabeza. Nada. Nada. Nada.'),
  ('escalera;X=asustado@0.5;gente;pm;et:X=DISTANCIA 11 M#a', 'Tú estabas al fondo, junto a la escalera. A once metros. A salvo.'),
  ('escalera;MT=decidido@0.5;pp;th:pizza', '@MT Hermano, la bufanda no se va a entregar sola. Ahora o nunca.'),
  ('fiesta;K=enojado@0.5;pp;kw:¡AMIGO SECRETO!', '@K Bueno, ahora el amigo secreto. ¿Quién tiene a Sofía?'),
  ('fiesta;X=decidido@0.5;low;th:los peces en el río…', 'Era el momento. Diez metros. Nueve. Cinco. Uno. Cantando por dentro: los peces en el río.'),
  ('fiesta;S=sorprendido@0.5;pp;kw:¡MI BUFANDA!', '@S Es… roja. Como la de mi abuela.'),
  ('fiesta;X=sonrojado@0.5;pp;et:X=NERVIOS 100%#r;kw:¡NO!;sh', 'Y ahí se te olvidó el villancico. Y pensaste lo que llevabas toda la semana sin pensar: me gustas.'),
  ('cocina;M=sorprendido@0.5;pp;obj:celu', 'En tu casa, tu mamá veía la transmisión del colegio por el celular. Y le gritó a la pantalla: ¡esa bufanda la tejí yo!'),
  ('fiesta;K=riendo@0.5;pp;kw:¿ES ÉL?', '@K ¡Lo oyó! ¡Mírenle la cara! ¡Es él!'),
  ('fiesta;S=sonrisa@0.5;pp;kw:¡NO!', '@S No. No oí nada.'),
  ('fiesta;S=sonrojado@0.5;pp', 'Sofía mintió. Frente a todo el colegio. Por ti.'),
  ('calle;gente;gp;fx:confeti', 'Afuera empezaron los fuegos artificiales. Todos salieron corriendo a verlos.'),
  ('azotea;nite;S=sonrisa@0.5;pp;kw:¿SABES QUÉ?', 'En la azotea, solos, Sofía se puso la bufanda.'),
  ('azotea;nite;S=sonrisa@0.5;pp', '@S Xeno, sé que eres tú desde el martes. Nadie desafina los peces en el río como tú.'),
  ('azotea;nite;S=sonrojado@0.5;pp', '@S Y también me gustas. Ahora sí puedes pensarlo todo lo que quieras.'),
  ('azotea;nite;X=sorprendido@0.36;S=sonrojado@0.64;pm;fx:brillo', 'Y por primera vez en la semana, no cantaste nada.'),
], mus='epico', amb='silencio', seed=6)

# 6 CIERRE + gancho de parte 2 + pregunta doble
esc('narr', [
  ('patio;X=riendo@0.42;S=sonrisa@0.58;gente;gp', 'El lunes, Sofía llegó al colegio con la bufanda roja. Y tú, pensando lo que querías.'),
  ('patio;MT=picaro@0.5;pp;th:pizza', 'Hasta que Mateo pensó: tengo hambre de pizza.'),
  ('patio;K=sorprendido@0.5;pp;kw:¿PARTE 2?', '@K ¿Quién dijo pizza? ¿Por qué oigo pizza en mi cabeza?'),
  ('patio;MT=asustado@0.42;K=asustado@0.58;pm;kw:¡AAAH!', 'Bruno miró a Mateo. Mateo miró a Bruno. Y los dos gritaron al mismo tiempo.'),
  ('patio;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿Y TÚ?', 'Y tú: si tu crush oyera todo lo que piensas, ¿qué pensarías a propósito? ¿Y qué esconderías? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=7)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
