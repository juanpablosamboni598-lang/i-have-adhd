"""sr04 · ¿Qué pasaría si quedaras ATRAPADO 30 días en un museo? — motor index46 (= index45 con datos de sr04).
Fórmula: supervivencia en segunda persona en un lugar cerrado (lo más viral en canales pequeños: "Trapped In Walmart After
Closing 1 Year", 5,2 M; "1 Year Trapped in a Billionaire's Underwater Bunker", 410 mil). Historia y personajes propios.
Elenco aprobado: Nico (N, eres tú), Don Ramiro (G, vigilante nocturno del museo, etiqueta SOSPECHA) y un maniquí vestido de
caballero en la sala de historia, idéntico a Manolo (MQ) — gag que vuelve.
Etiqueta de neón: tu ENERGÍA como pila. Contador fijo: DÍA N DE 30.
Datos reales:
- En 1911 robaron la Mona Lisa del Louvre; estuvo desaparecida unos dos años y apareció en Florencia en 1913.
- El Louvre es el museo más visitado del mundo: cerca de 9 millones de visitantes al año (8,9 M en 2023; estimado).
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
C = lambda n: ['DÍA', n, 'DE 30']

# 0 GANCHO EN FRÍO: día 30, ladrones en el museo y Don Ramiro te apunta a ti
esc('susp', [
  ('museo2;nite;N=decidido@0.5;MQ=normal@0.78;gp;et:N=9%#r;sh', 'Día treinta. Llevas un mes entero viviendo dentro de un museo. Duermes detrás de un dinosaurio, comes en la cafetería y tu mejor amigo es un maniquí vestido de caballero.'),
  ('museo2;nite;N=asustado@0.5;pp;et:N=9%#r', 'Tu energía está al nueve por ciento. Y bajando.'),
  ('museo2;nite;G=enojado@0.5;low;et:G=SOSPECHA 100%#r;kw:¡TE TENGO!', 'Y entonces, una linterna te apunta a la cara. Es Don Ramiro, el vigilante nocturno. El hombre que lleva un mes buscándote.'),
  ('museo2;nite;G=sorprendido@0.5;pp', '@G ¿Tú vives aquí? ¿Y por qué la armadura tiene puesta una gorra?'),
  ('museo2;nite;N=picaro@0.5;pp', '@N Se llama Manolo. Y escúcheme bien, que no tenemos tiempo: esta noche vienen a robar el museo.'),
  ('museo2;nite;N=asustado@0.5;sil;fx:rebobinar', 'Pero espera. Para entender cómo llegaste aquí, hay que volver al día uno.'),
], mus='epico', amb='silencio', gancho=True, seed=1)

# 1 DÍA 1: la excursión y el escondite
esc('narr', [
  ('entrada;N=sonrisa@0.5;gente;gp;et:N=100%#v', 'Todo empezó en una excursión. Tu curso fue al museo de historia y tú te separaste del grupo para ver los dinosaurios.'),
  ('museo2;N=sorprendido@0.5;pm', 'Te metiste debajo de la cola de un tiranosaurio para tomarte una foto. Y ahí, en la sombra, te quedaste dormido.'),
  ('museo2;nite;N=sorprendido@0.5;pp;kw:¿Y EL BUS?', 'Cuando abriste los ojos, el museo estaba oscuro. Solo se oía el zumbido de las alarmas.'),
  ('entrada;nite;N=preocupado@0.5;gp;obj:puerta', 'Corriste a la entrada. Puertas de vidrio con candado. Tu celular, muerto. Y tu curso, de vuelta en el colegio.'),
  ('entrada;nite;N=pensando@0.5;pp;th:¿y si me quedo?', 'Podías golpear el vidrio y pedir ayuda. Pero entonces se te ocurrió una idea terrible.'),
  ('entrada;nite;N=picaro@0.5;pp', '@N Un museo entero… y nadie que me diga no toques.'),
], mus='tension', chip=C('1'), amb='noche', seed=3)

# 2 LA PRIMERA NOCHE: el museo vacío (y Manolo)
esc('narr', [
  ('museo2;nite;N=riendo@0.5;gp;fx:confeti', 'La primera noche fue la mejor de tu vida. Le diste la mano a un astronauta de cera. Te sentaste en un trono de verdad.'),
  ('museo2;nite;N=sonrisa@0.5;pm;et:N=96%#v', 'Hasta te pusiste una corona del siglo quince. Te quedaba grande, pero nadie estaba mirando.'),
  ('museo2;nite;N=sorprendido@0.4;MQ=normal@0.7;pm', 'En la sala de historia te topaste con un maniquí vestido de caballero. Beige, elegante y con una peluca plateada horrible.'),
  ('museo2;nite;N=riendo@0.5;pp', '@N Tienes cara de Manolo. Desde hoy te llamas Manolo.'),
  ('museo2;nite;MQ=normal@0.5;pp;th:…', 'Manolo no dijo nada. Pero tú sentiste que ya se conocían de antes.'),
  ('comedor;nite;N=decidido@0.5;pm;obj:maquina', 'Para comer tenías la cafetería del museo: sándwiches, jugos y una máquina de dulces que, con un buen golpe, soltaba premios.'),
], mus='comedia', chip=C('1'), amb='noche', seed=4)

# 3 DÍA 3: el vigilante (rival)
esc('narr', [
  ('museo2;nite;G=enojado@0.5;low;et:G=SOSPECHA 10%#r;sh', 'Pero había un problema. Don Ramiro, el vigilante nocturno. Treinta años de servicio. Nunca, jamás, se le había perdido ni una moneda antigua.'),
  ('museo2;nite;G=pensando@0.5;pp;et:G=SOSPECHA 10%#r', '@G Qué raro. Ayer el caballero estaba mirando a la izquierda. Hoy mira a la derecha.'),
  ('museo2;nite;N=asustado@0.5;pp;et:N=90%#v', 'Y encima de su cabeza viste un número que subía. Su sospecha. Diez por ciento.'),
  ('museo2;N=pensando@0.5;gente;pm;th:quieto…', 'Así que aprendiste el truco más difícil de todos: de día, entre los turistas, te quedabas quieto como una estatua.'),
  ('conserje;nite;N=preocupado@0.5;pm', 'Esa noche dormiste en el cuarto de limpieza, abrazado a una brocha de quitar el polvo.'),
  ('conserje;nite;N=triste@0.5;pp', '@N Manolo, si me atrapan, diles que no rompí nada. Bueno, solo el florero falso.'),
], mus='tension', chip=C('3'), amb='noche', seed=5)

# 4 DÍA 8: la Mona Lisa y la rutina
esc('narr', [
  ('biblio;N=pensando@0.5;pm;nota:Mona Lisa · 1911', 'De noche leías los libros del archivo. Y ahí encontraste algo real: en mil novecientos once, robaron la Mona Lisa del museo del Louvre.'),
  ('biblio;N=sorprendido@0.5;ojos;kw:2 AÑOS', 'Estuvo desaparecida unos dos años. Apareció en Florencia, en Italia, en mil novecientos trece.'),
  ('museo2;N=sorprendido@0.5;gente;pm;kw:9 MILLONES', 'Hoy el Louvre es el museo más visitado del mundo: cerca de nueve millones de personas al año.'),
  ('museo2;N=decidido@0.5;gente;pm;et:N=80%#v', 'Aquí no eran tantos. Pero tú ya te sabías cada sala de memoria. Cada cámara. Cada puerta.'),
  ('museo2;N=riendo@0.5;pp', '@N Manolo, creo que ya me sé este museo mejor que el guía.'),
  ('museo2;N=sonrisa@0.5;pm;fx:brillo', 'Hasta empezaste a corregirlo en voz baja cuando se equivocaba de fecha.'),
], mus='magia', chip=C('8'), amb='colegio', seed=6)

# 5 DÍA 15: primera escalada (el apagón y Manolo "contesta")
esc('narr', [
  ('museo2;nite;N=asustado@0.5;gp;fx:rayo;sh', 'El día quince, una tormenta cortó la luz de todo el museo. Las momias, los dinosaurios y las armaduras quedaron en la oscuridad total.'),
  ('comedor;nite;N=llorando@0.5;pp;et:N=50%#d', 'La nevera de la cafetería se apagó. Los yogures se dañaron. Todos. Lloraste como si se hubiera muerto alguien.'),
  ('museo2;nite;N=sonrisa@0.4;MQ=normal@0.7;pm;et:N=44%#d', 'Esa noche te quedaste hablando con Manolo hasta las cuatro de la mañana. Le contaste de tu familia, de tus amigos, de tu perro.'),
  ('museo2;nite;MQ=normal@0.5;ojos;th:mira la puerta 3', 'Y juras que Manolo te dijo algo raro: mira la puerta tres.'),
  ('museo2;nite;N=enojado@0.5;pp', '@N ¡Qué puerta tres, Manolo! ¡Tú ni siquiera tienes ojos de verdad!'),
], mus='triste', chip=C('15'), amb='tormenta', seed=7)

# 6 DÍA 22: segunda escalada (la persecución y la pista)
esc('narr', [
  ('museo2;nite;G=decidido@0.5;low;et:G=SOSPECHA 85%#r', 'Para el día veintidós, la sospecha de Don Ramiro iba en ochenta y cinco por ciento. Había puesto cámaras nuevas en cada sala.'),
  ('museo2;nite;N=pensando@0.5;pm;et:N=33%#d;obj:plano', 'Pero tú viste otra cosa. Alguien había dejado abierta la puerta de servicio número tres. Y un plano del museo, con la sala de joyas marcada en rojo.'),
  ('museo2;nite;G=enojado@0.5;N=asustado@0.3;gp;kw:¡ALTO!;sh', 'Y justo ahí, una luz te iluminó de golpe.'),
  ('museo2;nite;G=enojado@0.5;pp', '@G ¡Alto ahí, ladrón de sándwiches!'),
  ('escalera;nite;N=asustado@0.5;gp;tr:latigo', 'Corriste. La sala egipcia, la de los volcanes, las escaleras de mármol. Casi tumbas a un mamut.'),
  ('azotea;nite;N=preocupado@0.5;sil', 'Terminaste en la azotea, mirando las luces de la ciudad. Tenías una pista que nadie te iba a creer.'),
  ('azotea;nite;N=triste@0.5;pp;et:N=20%#r', 'Y ahí, solo, con frío, te diste cuenta de cuánto extrañabas a tu familia.'),
], mus='tension', chip=C('22'), amb='viento', seed=8)

# 7 DÍA 28: tercera escalada (las familias y la decisión)
esc('narr', [
  ('entrada;N=triste@0.5;gente;gp;fx:brillo', 'El día veintiocho era domingo. El museo se llenó de familias: niños con globos, abuelos con cámaras, papás cargando hijos dormidos.'),
  ('museo2;N=llorando@0.5;pp;et:N=12%#r', 'Y tú, quieto como una estatua, con la misma ropa de hace un mes.'),
  ('museo2;N=pensando@0.5;pp;th:¿y mi mamá?', 'Una señora le tomó una foto a su hijo justo a tu lado. Pensaste en tu mamá. Se te apretó el pecho.'),
  ('museo2;nite;N=decidido@0.4;MQ=normal@0.72;pm;et:N=9%#r', 'Esa noche le dijiste a Manolo que ya era hora de entregarte. Pero antes, ibas a vigilar la puerta tres.'),
  ('museo2;nite;N=riendo@0.5;pp', '@N Manolo, prepárate. Esta noche somos los guardias.'),
], mus='triste', chip=C('28'), amb='colegio', seed=9)

# 8 DÍA 30: vuelve el gancho y el giro
esc('narr', [
  ('museo2;nite;N=decidido@0.5;MQ=normal@0.78;gp;et:N=9%#r', 'Y así llegamos al principio. El dinosaurio. La armadura con gorra. Y la linterna de Don Ramiro en tu cara.'),
  ('museo2;nite;G=pensando@0.5;pp;et:G=SOSPECHA 50%#d', '@G ¿Ladrones? ¿Esta noche? Muchacho, si esto es una broma…'),
  ('museo2;nite;N=sorprendido@0.5;ojos;kw:¡LA PUERTA 3!', 'En ese momento, la puerta de servicio número tres se abrió. Y entraron dos sombras con bolsas vacías.'),
  ('museo2;nite;N=decidido@0.5;pp;fx:rayo', 'Tú te sabías cada interruptor de memoria. Prendiste todas las luces de golpe. Y Manolo, con su armadura, les bloqueó el pasillo.'),
  ('museo2;nite;G=sorprendido@0.5;pp;et:G=SOSPECHA 0%#v', '@G Treinta años de servicio… y me salvó un muchacho que vive detrás de un dinosaurio.'),
  ('entrada;N=sonrisa@0.4;G=sonrisa@0.62;gente;gp;fx:brillo;et:N=60%+#d', 'Esa mañana saliste por la puerta principal, con Don Ramiro a tu lado y la policía aplaudiendo. Y tu energía empezó a cargar.'),
], mus='romance', chip=C('30'), amb='ciudad', seed=10)

# 9 FINAL: remate del gag + pregunta doble
esc('narr', [
  ('calle;N=riendo@0.5;MQ=normal@0.72;pm;et:N=100%#v', 'Ah, y ahora hay una placa en la sala de historia: caballero Manolo, héroe del museo. Todavía lleva la gorra.'),
  ('calle;N=pensando@0.5;pp;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿en qué sala del museo dormirías primero? ¿Y cuántos días aguantarías sin que te descubran?'),
  ('calle;N=picaro@0.5;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos.'),
], mus='comedia', amb='ciudad', seed=11)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
