"""sr01 · Sin resolver · ¿Qué pasaría si quedaras encerrado 1 año en un centro comercial? — motor index43 (= index42).
Fórmula: historia larga de supervivencia en segunda persona (lo más viral desde el 1 nov 2026 en canales pequeños con
animación: "Trapped In Walmart After Closing 1 Year", One Year Inside, 4,9 M). Historia y personajes propios; no se copia
guion, personajes ni miniaturas de nadie.
Personaje representativo del canal: Nico (N), sudadera mostaza con un "?" en el pecho (eres tú).
Rival: Don Ramiro (G, guardia: pelo canoso, uniforme azul, placa), el guardia de seguridad, con su etiqueta de SOSPECHA. Gag que vuelve: Manolo (MQ), un maniquí beige con peluca plateada.
Etiqueta de neón: tu CORDURA como pila (100 % → 9 %). Contador fijo: DÍA N DE 365.
Datos reales:
- Michel Siffre (1962): vivió unos dos meses bajo tierra en una cueva de los Alpes sin reloj; al salir, el 14 de septiembre,
  creía que era el 20 de agosto (perdió la cuenta de casi 25 días).
- "Regla de los tres" (aproximada, de supervivencia): unas 3 semanas sin comida, unos 3 días sin agua. Se marca como aproximada.
Historia de ficción."""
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
C = lambda n: ['DÍA', n, 'DE 365']

# 0 GANCHO EN FRÍO: día 365, el guardia te encuentra viviendo como rey
esc('susp', [
  ('cuarto;nite;N=decidido@0.5;MQ=normal@0.78;gp;et:N=9%#r;sh', 'Día trescientos sesenta y cinco. Llevas un año entero viviendo dentro de un centro comercial. Tienes una corona de cartón, un trono de almohadas y un mejor amigo que es un maniquí.'),
  ('cuarto;nite;N=asustado@0.5;pp;et:N=9%#r', 'Tu cordura está al nueve por ciento. Y bajando.'),
  ('cuarto;nite;G=enojado@0.5;low;et:G=100%#r;kw:¡TE TENGO!', 'Y entonces, una linterna te apunta a la cara. Es Don Ramiro, el guardia. El hombre que lleva un año buscándote.'),
  ('cuarto;nite;G=sorprendido@0.5;pp', '@G ¿Tú… vives aquí? ¿Y ese maniquí tiene nombre?'),
  ('cuarto;nite;N=picaro@0.5;pp', '@N Se llama Manolo. Y no le hable así, que es sensible.'),
  ('cuarto;nite;N=asustado@0.5;sil;fx:rebobinar', 'Pero espera. Para entender cómo llegaste aquí, hay que volver al día uno.'),
], mus='epico', amb='silencio', gancho=True, seed=1)

# 1 INTRO: título + 3 adelantos
esc('narr', [
  ('tit', 'Esto es lo que pasaría si quedaras encerrado un año en un centro comercial.'),
  ('comedor;nite;N=riendo@0.5;pp;tr:flash;fx:monedas', 'Comida gratis para siempre.'),
  ('mall;nite;G=enojado@0.5;low;tr:flash;et:G=60%#r', 'Un guardia que no descansa.'),
  ('cuarto;nite;MQ=normal@0.5;ojos;tr:flash', 'Y un amigo que nunca te contesta.'),
], mus='tension', amb='silencio', seed=2, titulo=['¿QUÉ PASARÍA SI', 'QUEDARAS ENCERRADO', '1 AÑO EN UN CENTRO COMERCIAL?'], titLugar='mall', titChars=[['N', 'sorprendido', 0.16], ['G', 'enojado', 0.84]])

# 2 DÍA 1: te quedas dormido en la tienda de muebles
esc('narr', [
  ('mall;N=normal@0.5;gente;gp', 'Todo empezó un sábado normal. Fuiste al centro comercial a comprar unos audífonos.'),
  ('cuarto;N=sonrisa@0.5;pm;et:N=100%#v', 'Pero pasaste por la tienda de muebles, viste una cama gigante y pensaste: solo cinco minutos.'),
  ('cuarto;nite;N=sorprendido@0.5;pp;et:N=100%#v;kw:¿QUÉ HORA ES?', 'Cuando abriste los ojos, todo estaba oscuro. Las luces, apagadas. Ni una sola persona.'),
  ('entrada;nite;N=preocupado@0.5;gp;obj:puerta', 'Corriste a la entrada. Las rejas estaban cerradas con candado. Tu celular, sin batería.'),
  ('entrada;nite;N=pensando@0.5;pp;th:¿y si me quedo?', 'Podías golpear el vidrio y pedir ayuda. Pero entonces se te ocurrió una idea terrible.'),
  ('entrada;nite;N=picaro@0.5;pp', '@N Un centro comercial entero… para mí solo.'),
], mus='tension', chip=C('1'), amb='noche', seed=3)

# 3 LA PRIMERA NOCHE: el sueño de cualquiera (y Manolo)
esc('narr', [
  ('comedor;nite;N=riendo@0.5;gp;fx:confeti', 'La primera noche fue la mejor de tu vida. La plaza de comidas era tuya. Pizza, helado, papas fritas.'),
  ('comedor;nite;N=sonrisa@0.5;pp;et:N=100%#v;fx:monedas', 'Y nadie te cobraba nada. Bueno, sí. Dejaste una nota que decía: les pago después.'),
  ('comedor;nite;N=pensando@0.5;pm;info:Regla de los tres (aproximada): 3 semanas sin comida · 3 días sin agua', 'Y esto es real: en supervivencia se dice que una persona aguanta unas tres semanas sin comida, pero solo unos tres días sin agua.'),
  ('comedor;nite;N=decidido@0.5;pp', 'Así que lo primero que hiciste fue contar los bebederos. Había doce. Estabas salvado.'),
  ('mall;nite;N=sorprendido@0.4;MQ=normal@0.7;pm', 'De vuelta en la tienda de ropa, te topaste con un maniquí. Elegante, de color beige y con una peluca plateada horrible.'),
  ('mall;nite;N=riendo@0.5;pp', '@N Mucho gusto. Te voy a llamar Manolo.'),
  ('mall;nite;MQ=normal@0.5;pp;th:…', 'Manolo no dijo nada. Pero tú sentiste que le caíste bien.'),
], mus='comedia', chip=C('1'), amb='noche', seed=4)

# 4 DÍA 7: la rutina y el guardia (rival)
esc('narr', [
  ('mall;N=decidido@0.5;gente;pm;et:N=92%#v', 'Para el día siete ya tenías una rutina. De día te escondías detrás de los probadores. De noche, el centro comercial era tuyo.'),
  ('mall;nite;G=enojado@0.5;low;et:G=10%#r;sh', 'Pero había un problema. Don Ramiro, el guardia nocturno. Treinta años de servicio. Nunca, jamás, se le había escapado nadie.'),
  ('mall;nite;G=pensando@0.5;pp;et:G=10%#r', '@G Qué raro. Ayer había veinte pizzas en el congelador. Hoy hay diecinueve.'),
  ('mall;nite;N=asustado@0.5;pp;et:N=88%#v', 'Y encima de su cabeza viste un número que subía. Su sospecha. Diez por ciento.'),
  ('conserje;nite;N=preocupado@0.5;pm', 'Esa noche dormiste en el cuarto del conserje, abrazado a un trapeador.'),
  ('conserje;nite;N=triste@0.5;pp', '@N Manolo, si me atrapan, diles que fui valiente.'),
], mus='tension', chip=C('7'), amb='noche', seed=5)

# 5 DÍA 30: pierdes la noción del tiempo (dato real)
esc('narr', [
  ('cuarto;nite;N=pensando@0.5;pm;et:N=71%#d', 'Para el día treinta pasó algo raro. Ya no sabías qué día era.'),
  ('cuarto;nite;N=preocupado@0.5;pp;th:¿martes? ¿jueves?', 'Sin ventanas y con las mismas luces siempre, tu cerebro empezó a perder la cuenta.'),
  ('biblio;N=sorprendido@0.5;pm;nota:Michel Siffre · 1962 · 2 meses en una cueva', 'Y esto también es real: en mil novecientos sesenta y dos, el francés Michel Siffre vivió unos dos meses en una cueva sin reloj.'),
  ('biblio;N=sorprendido@0.5;ojos;kw:25 DÍAS', 'Cuando salió, creía que era el veinte de agosto. Era catorce de septiembre. Se le perdieron casi veinticinco días.'),
  ('cuarto;nite;N=decidido@0.5;pp;obj:reloj', 'Así que robaste un reloj de pared y empezaste a marcar los días en una caja de zapatos.'),
  ('cuarto;nite;MQ=normal@0.5;pp;th:yo llevo la cuenta', 'Manolo te miraba como diciendo: tranquilo, yo también llevo la cuenta.'),
], mus='magia', chip=C('30'), amb='noche', seed=6)

# 6 DÍA 90: primera escalada (la luz se va, Manolo "contesta")
esc('narr', [
  ('mall;nite;N=asustado@0.5;gp;fx:rayo;sh', 'El día noventa, una tormenta cortó la luz de todo el centro comercial. Los congeladores se apagaron.'),
  ('comedor;nite;N=llorando@0.5;pp;et:N=48%#d', 'Tus helados se derritieron. Todos. Lloraste como si se hubiera muerto alguien.'),
  ('comedor;nite;N=pensando@0.5;pm', 'Aprendiste a comer galletas, atún y cereal seco. Mucho cereal seco.'),
  ('cuarto;nite;N=sonrisa@0.4;MQ=normal@0.7;pm;et:N=40%#d', 'Y empezaste a hablar con Manolo todas las noches. Le contabas tu día. Le preguntabas su opinión.'),
  ('cuarto;nite;MQ=normal@0.5;ojos;th:deberías salir', 'Y una noche, juras que Manolo te contestó: deberías salir de aquí.'),
  ('cuarto;nite;N=enojado@0.5;pp', '@N ¡Tú no me dices qué hacer, Manolo! ¡Ni siquiera tienes piernas de verdad!'),
], mus='triste', chip=C('90'), amb='tormenta', seed=7)

# 7 DÍA 180: segunda escalada (la persecución)
esc('narr', [
  ('mall;nite;G=decidido@0.5;low;et:G=85%#r', 'Para el día ciento ochenta, la sospecha de Don Ramiro iba en ochenta y cinco por ciento. Había puesto cámaras nuevas.'),
  ('gimnasio;nite;N=riendo@0.5;pm;et:N=33%#d', 'Y tú, aburrido, estabas haciendo carreras de carritos en la tienda de deportes.'),
  ('gimnasio;nite;G=enojado@0.5;N=asustado@0.3;gp;kw:¡ALTO!;sh', 'Una luz te iluminó de golpe.'),
  ('gimnasio;nite;G=enojado@0.5;pp', '@G ¡Alto ahí! ¡Sé que estás ahí, comedor de pizza!'),
  ('escalera;nite;N=asustado@0.5;gp;tr:latigo', 'Corriste. Escaleras eléctricas apagadas, dos pisos, el pasillo de los perfumes.'),
  ('azotea;nite;N=preocupado@0.5;sil', 'Terminaste escondido en el techo, mirando las luces de la ciudad. Por primera vez en meses, viste el cielo.'),
  ('azotea;nite;N=triste@0.5;pp;et:N=21%#r', 'Y ahí, solo, con frío, te diste cuenta de que extrañabas a tu familia.'),
], mus='tension', chip=C('180'), amb='viento', seed=8)

# 8 DÍA 300: tercera escalada (Navidad desde el otro lado del vidrio)
esc('narr', [
  ('mall;N=triste@0.5;gente;gp;fx:brillo', 'El día trescientos era Navidad. El centro comercial estaba lleno de luces, de música y de familias.'),
  ('mall;N=llorando@0.5;pp;et:N=12%#r', 'Y tú las mirabas desde detrás de un probador. Con la misma ropa. Con un año de pelo.'),
  ('mall;N=pensando@0.5;pp;th:¿y mi mamá?', 'Viste a una señora que se parecía a tu mamá, comprando un regalo. Se te apretó el pecho.'),
  ('cuarto;nite;N=decidido@0.4;MQ=normal@0.72;pm;et:N=9%#r', 'Esa noche le dijiste a Manolo que ya era hora. Que el día trescientos sesenta y cinco ibas a salir.'),
  ('cuarto;nite;N=riendo@0.5;pp', '@N Pero antes, Manolo, nos vamos a despedir como reyes.'),
], mus='triste', chip=C('300'), amb='colegio', seed=9)

# 9 DÍA 365: vuelve el gancho y el giro
esc('narr', [
  ('cuarto;nite;N=decidido@0.5;MQ=normal@0.78;gp;et:N=9%#r', 'Y así llegamos al principio. La corona de cartón. El trono de almohadas. Y la linterna de Don Ramiro en tu cara.'),
  ('cuarto;nite;G=sonrisa@0.5;pp;et:G=100%#v', '@G Muchacho, yo sé que estás aquí desde marzo.'),
  ('cuarto;nite;N=sorprendido@0.5;ojos;kw:¿DESDE MARZO?', 'Te quedaste helado. ¿Lo sabía? ¿Desde cuándo?'),
  ('cuarto;nite;G=triste@0.5;pp', '@G Las pizzas que aparecían en el congelador… esas las dejaba yo. No tenía el corazón para echarte.'),
  ('cuarto;nite;N=llorando@0.5;pp', 'Después de un año escondiéndote, la persona que creías tu enemigo era la única que te estaba cuidando.'),
  ('entrada;N=sonrisa@0.4;G=sonrisa@0.62;gente;gp;fx:brillo;et:N=60%+#d', 'Esa mañana saliste por la puerta principal, con Don Ramiro a tu lado. Y tu cordura empezó a cargar.'),
], mus='romance', chip=C('365'), amb='ciudad', seed=10)

# 10 FINAL: remate del gag + pregunta doble
esc('narr', [
  ('calle;N=riendo@0.5;MQ=normal@0.72;pm;et:N=100%#v', 'Ah, y Manolo se vino contigo. Ahora vive en tu cuarto y sigue sin contestar. Pero tú sabes que te escucha.'),
  ('calle;N=pensando@0.5;pp;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿en qué tienda te esconderías primero? ¿Y cuántos días aguantarías antes de rendirte?'),
  ('calle;N=picaro@0.5;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos.'),
], mus='comedia', amb='ciudad', seed=11)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
