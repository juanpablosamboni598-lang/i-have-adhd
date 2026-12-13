"""sr05 · ¿Qué pasaría si quedaras ATRAPADO 30 días en el búnker submarino de un millonario? — motor index47 (= index46 + set `bunker`).
Fórmula: supervivencia en segunda persona en un lugar cerrado ("1 Year Trapped in a Billionaire's Underwater Bunker", 410 mil
vistas en un canal de 4 mil; "Trapped In Walmart After Closing 1 Year", 5,2 M). Historia y personajes propios.
Elenco aprobado: Nico (N, eres tú), Don Ramiro (G, guardia del búnker, etiqueta SOSPECHA) y un maniquí del vestidor del
millonario, idéntico a Manolo (MQ) — gag que vuelve.
Etiqueta de neón: tu ENERGÍA como pila. Contador fijo: DÍA N DE 30.
Datos reales:
- Aquarius, frente a los Cayos de Florida, es un laboratorio submarino a unos 19 m de profundidad donde viven científicos por semanas.
- En 2014, Fabien Cousteau (nieto de Jacques Cousteau) vivió 31 días seguidos en Aquarius (Misión 31).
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

# 0 GANCHO EN FRÍO
esc('susp', [
  ('bunker;nite;N=decidido@0.5;MQ=normal@0.78;gp;et:N=7%#r;sh', 'Día treinta. Llevas un mes entero viviendo en el búnker secreto de un millonario, a veinte metros bajo el mar. Duermes en una cama de agua, comes caviar en lata y tu mejor amigo es un maniquí con bata de seda.'),
  ('bunker;nite;N=asustado@0.5;pp;et:N=7%#r', 'Tu energía está al siete por ciento. Y bajando.'),
  ('bunker;nite;G=enojado@0.5;low;et:G=SOSPECHA 100%#r;kw:¡TE TENGO!', 'Y entonces, una linterna te apunta a la cara. Es Don Ramiro, el guardia del búnker. El hombre que lleva un mes contando las latas que faltan.'),
  ('bunker;nite;G=sorprendido@0.5;pp', '@G ¿Tú vives aquí abajo? ¿Y por qué el maniquí tiene puesta la bata del jefe?'),
  ('bunker;nite;N=picaro@0.5;pp', '@N Se llama Manolo. Y la bata le queda mejor a él.'),
  ('bunker;nite;N=asustado@0.5;sil;fx:rebobinar', 'Pero espera. Para entender cómo llegaste aquí, hay que volver al día uno.'),
], mus='epico', amb='silencio', gancho=True, seed=1)

# 1 DÍA 1: la visita y el cierre
esc('narr', [
  ('calle;N=sonrisa@0.5;gente;gp;et:N=100%#v', 'Todo empezó con un concurso de la radio. El premio: un recorrido por la mansión del millonario más misterioso del país.'),
  ('entrada;N=sorprendido@0.5;pm', 'Mientras el grupo miraba los cuadros, tú viste un ascensor de vidrio que bajaba directo al mar. Y nadie lo estaba vigilando.'),
  ('bunker;N=sorprendido@0.5;pp;kw:¡BAJO EL MAR!', 'Bajaste. Y cuando se abrieron las puertas, viste peces nadando al otro lado de las ventanas redondas.'),
  ('bunker;nite;N=asustado@0.5;gp;obj:puerta;fx:rayo', 'Entonces sonó una alarma. Tormenta en la superficie. Las compuertas se sellaron solas. Protocolo de seguridad: treinta días.'),
  ('bunker;nite;N=pensando@0.5;pp;th:¿y si me quedo?', 'Tu celular no tenía señal. Pero la nevera estaba llena. Y la cama era de agua.'),
  ('bunker;nite;N=picaro@0.5;pp', '@N Bueno… peores lugares para quedarse encerrado.'),
], mus='tension', chip=C('1'), amb='noche', seed=3)

# 2 LA PRIMERA NOCHE (y Manolo)
esc('narr', [
  ('bunker;nite;N=riendo@0.5;gp;fx:confeti', 'La primera noche fue la mejor de tu vida. Viste una película en una pantalla del tamaño de una pared. Comiste helado de una máquina dorada.'),
  ('bunker;nite;N=sonrisa@0.5;pm;et:N=97%#v', 'Y te quedaste horas mirando por la ventana redonda: un pulpo, una tortuga y un pez que parecía tu profesor de matemáticas.'),
  ('bunker;nite;N=sorprendido@0.4;MQ=normal@0.7;pm', 'En el vestidor del millonario te topaste con un maniquí. Beige, elegante y con una peluca plateada horrible.'),
  ('bunker;nite;N=riendo@0.5;pp', '@N Tienes cara de Manolo. Desde hoy te llamas Manolo.'),
  ('bunker;nite;MQ=normal@0.5;pp;th:…', 'Manolo no dijo nada. Pero tú sentiste que ya se conocían de antes.'),
  ('comedor;nite;N=decidido@0.5;pm;obj:maquina', 'La despensa tenía comida para un año: latas, galletas, agua y una máquina de dulces que, con un buen golpe, soltaba premios.'),
], mus='comedia', chip=C('1'), amb='noche', seed=4)

# 3 DÍA 3: el guardia (rival)
esc('narr', [
  ('bunker;nite;G=enojado@0.5;low;et:G=SOSPECHA 10%#r;sh', 'Pero había un problema. Don Ramiro, el guardia del búnker. Treinta años de servicio. Él también quedó encerrado por la tormenta.'),
  ('bunker;nite;G=pensando@0.5;pp;et:G=SOSPECHA 10%#r', '@G Qué raro. Ayer había cuarenta latas de duraznos. Hoy hay treinta y nueve.'),
  ('bunker;nite;N=asustado@0.5;pp;et:N=90%#v', 'Y encima de su cabeza viste un número que subía. Su sospecha. Diez por ciento.'),
  ('conserje;nite;N=preocupado@0.5;pm', 'Esa noche dormiste en el cuarto de máquinas, entre tubos que hacían ruido de ballena.'),
  ('conserje;nite;N=triste@0.5;pp', '@N Manolo, si me encuentra, dile que yo no me comí los duraznos. Bueno, solo uno.'),
], mus='tension', chip=C('3'), amb='noche', seed=5)

# 4 DÍA 9: el dato real y la rutina
esc('narr', [
  ('biblio;N=pensando@0.5;pm;nota:Aquarius · 19 m', 'En la biblioteca del millonario encontraste algo real: frente a Florida existe Aquarius, un laboratorio bajo el mar, a unos diecinueve metros de profundidad.'),
  ('biblio;N=sorprendido@0.5;ojos;kw:31 DÍAS', 'Y en dos mil catorce, el explorador Fabien Cousteau vivió ahí treinta y un días seguidos. Un día más que tú.'),
  ('bunker;N=decidido@0.5;pm;et:N=80%#v', 'Así que te organizaste como un científico. Anotabas cada pez que pasaba. Les ponías nombre.'),
  ('bunker;N=riendo@0.5;pp', '@N Manolo, ese pez globo se llama Don Ramiro. Mira cómo se infla cuando está bravo.'),
  ('bunker;N=sonrisa@0.5;pm;fx:brillo', 'Para el día nueve ya tenías un cuaderno con ciento doce peces. Y cero amigos humanos.'),
], mus='magia', chip=C('9'), amb='colegio', seed=6)

# 5 DÍA 15: primera escalada
esc('narr', [
  ('bunker;nite;N=asustado@0.5;gp;fx:rayo;sh', 'El día quince, la tormenta de arriba cortó la luz principal. El búnker quedó en rojo, con las luces de emergencia.'),
  ('comedor;nite;N=llorando@0.5;pp;et:N=50%#d', 'La máquina de helado se apagó. Todo el helado se derritió. Lloraste como si se hubiera muerto alguien.'),
  ('bunker;nite;N=sonrisa@0.4;MQ=normal@0.7;pm;et:N=44%#d', 'Esa noche te quedaste hablando con Manolo hasta las cuatro de la mañana. Le contaste de tu familia, de tus amigos, de tu perro.'),
  ('bunker;nite;MQ=normal@0.5;ojos;th:mira la placa', 'Y juras que Manolo te dijo algo raro: mira la placa de la entrada.'),
  ('bunker;nite;N=enojado@0.5;pp', '@N ¡Qué placa, Manolo! ¡Tú ni siquiera sabes leer!'),
], mus='triste', chip=C('15'), amb='tormenta', seed=7)

# 6 DÍA 22: segunda escalada (persecución)
esc('narr', [
  ('bunker;nite;G=decidido@0.5;low;et:G=SOSPECHA 85%#r', 'Para el día veintidós, la sospecha de Don Ramiro iba en ochenta y cinco por ciento. Había contado cada lata dos veces.'),
  ('bunker;nite;N=riendo@0.5;pm;et:N=33%#d', 'Y tú, aburrido, estabas jugando a los bolos en el pasillo con latas de caviar.'),
  ('bunker;nite;G=enojado@0.5;N=asustado@0.3;gp;kw:¡ALTO!;sh', 'Una luz te iluminó de golpe.'),
  ('bunker;nite;G=enojado@0.5;pp', '@G ¡Alto ahí, ladrón de duraznos!'),
  ('escalera;nite;N=asustado@0.5;gp;tr:latigo', 'Corriste. El cuarto de máquinas, el gimnasio, la piscina interior. Te resbalaste dos veces.'),
  ('bunker;nite;N=preocupado@0.5;sil', 'Terminaste escondido en el observatorio, mirando la luz de la superficie, allá arriba, muy lejos.'),
  ('bunker;nite;N=triste@0.5;pp;et:N=20%#r', 'Y ahí, solo, con frío, te diste cuenta de cuánto extrañabas a tu familia.'),
], mus='tension', chip=C('22'), amb='viento', seed=8)

# 7 DÍA 28: tercera escalada
esc('narr', [
  ('bunker;N=triste@0.5;gp;fx:brillo', 'El día veintiocho viste pasar una ballena con su cría. Iban juntas, despacio, sin soltarse.'),
  ('bunker;N=llorando@0.5;pp;et:N=12%#r', 'Y tú, del otro lado del vidrio, con la misma ropa de hace un mes.'),
  ('bunker;N=pensando@0.5;pp;th:¿y mi mamá?', 'Pensaste en tu mamá. En que ni siquiera sabía dónde estabas. Se te apretó el pecho.'),
  ('bunker;nite;N=decidido@0.4;MQ=normal@0.72;pm;et:N=7%#r', 'Esa noche le dijiste a Manolo que ya era hora. Que el día treinta te ibas a entregar.'),
  ('bunker;nite;N=riendo@0.5;pp', '@N Pero antes, Manolo, una última película en la pantalla gigante.'),
], mus='triste', chip=C('28'), amb='colegio', seed=9)

# 8 DÍA 30: vuelve el gancho y el giro
esc('narr', [
  ('bunker;nite;N=decidido@0.5;MQ=normal@0.78;gp;et:N=7%#r', 'Y así llegamos al principio. La cama de agua. Las latas de caviar. Y la linterna de Don Ramiro en tu cara.'),
  ('bunker;nite;G=sonrisa@0.5;pp;et:G=SOSPECHA 100%#v', '@G Muchacho, ya sabía que estabas aquí. Desde el día uno.'),
  ('bunker;nite;N=sorprendido@0.5;ojos;kw:¿DESDE EL DÍA UNO?', 'Te quedaste helado. Y entonces recordaste lo que dijo Manolo: la placa de la entrada.'),
  ('entrada;nite;N=sorprendido@0.5;pp;obj:plano', 'La miraste por fin. Decía: búnker construido por Ramiro Fuentes. Treinta años de trabajo.'),
  ('bunker;nite;G=picaro@0.5;pp', '@G El millonario soy yo, muchacho. Pero me aburre ser rico. Prefiero ser el guardia.'),
  ('calle;N=sonrisa@0.4;G=sonrisa@0.62;gente;gp;fx:brillo;et:N=60%+#d', 'Esa mañana subiste en el ascensor de vidrio, con Don Ramiro a tu lado. Y tu energía empezó a cargar.'),
], mus='romance', chip=C('30'), amb='ciudad', seed=10)

# 9 FINAL
esc('narr', [
  ('calle;N=riendo@0.5;MQ=normal@0.72;pm;et:N=100%#v', 'Ah, y Don Ramiro te dio una llave del búnker. Puedes volver cuando quieras. Manolo todavía usa la bata.'),
  ('calle;N=pensando@0.5;pp;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿qué harías primero en un búnker bajo el mar? ¿Y cuántos días aguantarías sin que te descubran?'),
  ('calle;N=picaro@0.5;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos.'),
], mus='comedia', amb='ciudad', seed=11)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
