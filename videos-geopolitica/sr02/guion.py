"""sr02 · ¿Qué pasaría si quedaras atrapado 30 días en un aeropuerto? — motor index44 (= index43 + set `aero`).
Fórmula: supervivencia larga en segunda persona en un lugar cerrado (la de sr01, que es la más viral en canales pequeños de
animación). Historia y personajes propios; no se copia guion, personajes ni miniaturas de nadie.
Elenco aprobado: Nico (N, eres tú), Don Ramiro (G, guardia de seguridad del aeropuerto, etiqueta SOSPECHA) y un maniquí de
la tienda libre de impuestos idéntico a Manolo (MQ) — gag que vuelve y guiño a sr01.
Etiqueta de neón: tu ENERGÍA como pila (100 % → 8 %). Contador fijo: DÍA N DE 30.
Datos reales:
- Mehran Karimi Nasseri vivió en la Terminal 1 del aeropuerto Charles de Gaulle (París) de 1988 a 2006, unos 18 años; su
  historia inspiró la película "La terminal" (2004).
- Hartsfield-Jackson, en Atlanta, es el aeropuerto con más pasajeros del mundo: más de 100 millones al año (ACI, 2023: ~104,7 M).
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
C = lambda n: ['DÍA', n, 'DE 30']

# 0 GANCHO EN FRÍO: día 30, vives en la puerta 12 como un rey
esc('susp', [
  ('aero;nite;N=decidido@0.5;MQ=normal@0.78;gp;et:N=8%#r;sh', 'Día treinta. Llevas un mes entero viviendo dentro de un aeropuerto. Tienes una cama hecha con cojines de cuello, una cuenta abierta en la cafetería y un mejor amigo que es un maniquí.'),
  ('aero;nite;N=asustado@0.5;pp;et:N=8%#r', 'Tu energía está al ocho por ciento. Y bajando.'),
  ('aero;nite;G=enojado@0.5;low;et:G=SOSPECHA 100%#r;kw:¡TE TENGO!', 'Y entonces, una linterna te apunta a la cara. Es Don Ramiro, el guardia de seguridad. El hombre que lleva un mes buscándote.'),
  ('aero;nite;G=sorprendido@0.5;pp', '@G ¿Tú… vives en la puerta doce? ¿Y ese maniquí tiene pasaporte?'),
  ('aero;nite;N=picaro@0.5;pp', '@N Se llama Manolo. Y no tiene, por eso no nos dejan salir.'),
  ('aero;nite;N=asustado@0.5;sil;fx:rebobinar', 'Pero espera. Para entender cómo llegaste aquí, hay que volver al día uno.'),
], mus='epico', amb='silencio', gancho=True, seed=1)

# 1 DÍA 1: el vuelo cancelado y el pasaporte perdido
esc('narr', [
  ('aero;N=sonrisa@0.5;gente;gp;et:N=100%#v', 'Todo empezó un viernes. Ibas a tu primer viaje solo. Maleta lista, audífonos puestos, ganas de comerte el mundo.'),
  ('aero;N=sorprendido@0.5;pm;kw:CANCELADO', 'Pero en la pantalla de salidas apareció una palabra roja al lado de tu vuelo: cancelado.'),
  ('aero;N=preocupado@0.5;pp;et:N=90%#v', 'Fuiste al mostrador. Te dijeron que el próximo vuelo con asientos libres salía en treinta días.'),
  ('aero;N=asustado@0.5;pp;obj:celu', 'Y cuando buscaste tu pasaporte para pedir un hotel… no estaba. Ni en la maleta, ni en la chaqueta, ni en ninguna parte.'),
  ('aero;nite;N=pensando@0.5;pp;th:¿y si me quedo?', 'Sin pasaporte no podías salir del área de embarque. Sin vuelo, no podías irte. Estabas atrapado entre dos puertas.'),
  ('aero;nite;N=picaro@0.5;pp', '@N Bueno… al menos aquí hay wifi gratis.'),
], mus='tension', chip=C('1'), amb='colegio', seed=3)

# 2 LA PRIMERA NOCHE: el aeropuerto vacío (y Manolo)
esc('narr', [
  ('aero;nite;N=riendo@0.5;gp;fx:confeti', 'A las dos de la mañana, el aeropuerto se quedó casi vacío. Y descubriste algo increíble: las bandas que caminan solas.'),
  ('aero;nite;N=sonrisa@0.5;pm;et:N=95%#v', 'Las recorriste de ida y vuelta catorce veces. Corriendo. Para atrás. Acostado.'),
  ('mall;nite;N=sorprendido@0.4;MQ=normal@0.7;pm', 'En la tienda libre de impuestos te topaste con un maniquí. Beige, elegante y con una peluca plateada horrible.'),
  ('mall;nite;N=riendo@0.5;pp', '@N Tienes cara de Manolo. Desde hoy te llamas Manolo.'),
  ('mall;nite;MQ=normal@0.5;pp;th:…', 'Manolo no dijo nada. Pero tú sentiste que ya se conocían de antes.'),
  ('aero;nite;N=decidido@0.5;pm;nota:Mehran Karimi Nasseri · París · 1988–2006', 'Y esto es real: un hombre llamado Mehran Karimi Nasseri vivió en un aeropuerto de París desde mil novecientos ochenta y ocho hasta dos mil seis.'),
  ('aero;nite;N=sorprendido@0.5;ojos;kw:18 AÑOS', 'Unos dieciocho años durmiendo en una banca de la Terminal uno. Su historia inspiró la película La terminal.'),
], mus='comedia', chip=C('1'), amb='noche', seed=4)

# 3 DÍA 4: la rutina y el guardia (rival)
esc('narr', [
  ('comedor;N=decidido@0.5;gente;pm;et:N=88%#v', 'Para el día cuatro ya tenías una rutina. Te bañabas en el lavamanos, desayunabas las muestras gratis de la cafetería y cargabas el celular en la puerta doce.'),
  ('aero;G=enojado@0.5;low;et:G=SOSPECHA 10%#r;sh', 'Pero había un problema. Don Ramiro, el guardia de seguridad. Treinta años de servicio. Nunca, jamás, se le había escapado nadie.'),
  ('aero;G=pensando@0.5;pp;et:G=SOSPECHA 10%#r', '@G Qué raro. Ese muchacho de chaqueta amarilla lleva cuatro días esperando el mismo vuelo.'),
  ('aero;N=asustado@0.5;pp;et:N=84%#v', 'Y encima de su cabeza viste un número que subía. Su sospecha. Diez por ciento.'),
  ('aero;N=pensando@0.5;pm;th:disfraz', 'Así que empezaste a cambiar de disfraz: gorra de turista, gafas de sol, un sombrero mexicano de la tienda de recuerdos.'),
  ('conserje;nite;N=preocupado@0.5;pm', 'Esa noche dormiste en el cuarto de limpieza, abrazado a un carrito de maletas.'),
  ('conserje;nite;N=triste@0.5;pp', '@N Manolo, si me atrapan, diles que nunca robé nada. Bueno, casi nada.'),
], mus='tension', chip=C('4'), amb='colegio', seed=5)

# 4 DÍA 10: el trabajo en la cafetería y el dato de Atlanta
esc('narr', [
  ('comedor;N=sonrisa@0.5;gente;gp;fx:monedas;et:N=70%#d', 'El día diez se te acabó el dinero. Así que hiciste lo único posible: le pediste trabajo a la señora de la cafetería.'),
  ('comedor;N=riendo@0.5;pp', '@N Yo lavo las tazas, usted me regala los cruasanes que sobran. ¿Trato?'),
  ('comedor;N=pensando@0.5;pm;kw:+100 MILLONES', 'Y no te faltaba gente para atender. Esto también es real: el aeropuerto de Atlanta recibe más de cien millones de pasajeros al año.'),
  ('aero;N=sorprendido@0.5;gente;pm', 'Es el aeropuerto con más pasajeros del mundo. Aquí no eran tantos, pero tú sentías que te miraban todos.'),
  ('aero;N=preocupado@0.5;pp;th:¿qué día es?', 'Con las luces prendidas día y noche, empezaste a perder la cuenta de los días.'),
  ('aero;N=decidido@0.5;pp;obj:reloj', 'Así que empezaste a marcarlos con un plumón en la caja de tu maleta.'),
], mus='magia', chip=C('10'), amb='colegio', seed=6)

# 5 DÍA 15: primera escalada (la tormenta y Manolo "contesta")
esc('narr', [
  ('aero;nite;N=asustado@0.5;gp;fx:rayo;sh', 'El día quince, una tormenta cerró el aeropuerto entero. Ningún avión salía. Ninguno llegaba.'),
  ('aero;nite;N=sorprendido@0.5;gente;pm', 'De repente, cientos de personas estaban durmiendo en el piso. Igual que tú.'),
  ('aero;nite;N=riendo@0.5;pp;et:N=75%#d', 'Por una noche no fuiste el raro. Fuiste el experto. Le enseñaste a todo el mundo dónde estaban los enchufes buenos.'),
  ('aero;nite;N=sonrisa@0.4;MQ=normal@0.7;pm;et:N=52%#d', 'Pero cuando la tormenta pasó, todos se fueron. Y tú te quedaste hablando con Manolo hasta las cuatro de la mañana.'),
  ('aero;nite;MQ=normal@0.5;ojos;th:busca bien', 'Y esa noche, juras que Manolo te dijo algo: busca bien.'),
  ('aero;nite;N=enojado@0.5;pp', '@N ¡Ya busqué, Manolo! ¡Busqué en todas partes! ¡Tú ni siquiera tienes bolsillos!'),
], mus='triste', chip=C('15'), amb='tormenta', seed=7)

# 6 DÍA 22: segunda escalada (la persecución)
esc('narr', [
  ('aero;G=decidido@0.5;low;et:G=SOSPECHA 85%#r', 'Para el día veintidós, la sospecha de Don Ramiro iba en ochenta y cinco por ciento. Tenía tu foto pegada en la oficina.'),
  ('aero;nite;N=riendo@0.5;pm;et:N=38%#d', 'Y tú, aburrido, estabas haciendo carreras en los carritos de maletas por el pasillo de las puertas.'),
  ('aero;nite;G=enojado@0.5;N=asustado@0.3;gp;kw:¡ALTO!;sh', 'Una luz te iluminó de golpe.'),
  ('aero;nite;G=enojado@0.5;pp', '@G ¡Alto ahí, muchacho del sombrero mexicano!'),
  ('escalera;nite;N=asustado@0.5;gp;tr:latigo', 'Corriste. Escaleras eléctricas, la banda de equipaje, el baño de mujeres. Perdón.'),
  ('azotea;nite;N=preocupado@0.5;sil', 'Terminaste en la terraza de observación, mirando despegar los aviones. Cada luz que subía era alguien que sí podía volver a casa.'),
  ('azotea;nite;N=triste@0.5;pp;et:N=20%#r', 'Y ahí, solo, con frío, te diste cuenta de que extrañabas a tu familia.'),
], mus='tension', chip=C('22'), amb='viento', seed=8)

# 7 DÍA 28: tercera escalada (las llegadas internacionales)
esc('narr', [
  ('entrada;N=triste@0.5;gente;gp;fx:brillo', 'El día veintiocho te sentaste frente a la puerta de llegadas internacionales. Familias, globos, abrazos.'),
  ('entrada;N=llorando@0.5;pp;et:N=12%#r', 'Y tú, del otro lado del vidrio, con la misma chaqueta de hace un mes.'),
  ('entrada;N=pensando@0.5;pp;th:¿y mi mamá?', 'Viste a una señora abrazando a su hijo y pensaste en tu mamá. Se te apretó el pecho.'),
  ('aero;nite;N=decidido@0.4;MQ=normal@0.72;pm;et:N=8%#r', 'Esa noche le dijiste a Manolo que ya era hora. Que el día treinta te ibas a entregar.'),
  ('aero;nite;N=riendo@0.5;pp', '@N Pero antes, Manolo, una última carrera en la banda que camina sola.'),
], mus='triste', chip=C('28'), amb='colegio', seed=9)

# 8 DÍA 30: vuelve el gancho y el giro
esc('narr', [
  ('aero;nite;N=decidido@0.5;MQ=normal@0.78;gp;et:N=8%#r', 'Y así llegamos al principio. La cama de cojines. La cuenta en la cafetería. Y la linterna de Don Ramiro en tu cara.'),
  ('aero;nite;G=sonrisa@0.5;pp;et:G=SOSPECHA 100%#v', '@G Muchacho, ya sé que no tienes pasaporte. Llevo un mes viéndote.'),
  ('aero;nite;N=sorprendido@0.5;ojos;kw:¿UN MES?', 'Te quedaste helado. ¿Lo sabía? ¿Desde el principio?'),
  ('aero;nite;G=triste@0.5;pp', '@G Los cruasanes de la cafetería… yo le pedía a la señora que te guardara. Y te tramité un permiso de viaje.'),
  ('aero;nite;N=sorprendido@0.5;pp;obj:plano', 'Y entonces, al agacharte a darle las gracias, sentiste algo duro en tu chaqueta. Detrás del botón con el signo de pregunta.'),
  ('aero;nite;N=riendo@0.5;pp;kw:¡EL PASAPORTE!', 'Un bolsillo secreto. Y adentro, tu pasaporte. Llevaba treinta días ahí.'),
  ('aero;N=sonrisa@0.4;G=sonrisa@0.62;gente;gp;fx:brillo;et:N=60%+#d', 'Esa mañana subiste a tu avión, con Don Ramiro despidiéndote desde la puerta doce. Y tu energía empezó a cargar.'),
], mus='romance', chip=C('30'), amb='ciudad', seed=10)

# 9 FINAL: remate del gag + pregunta doble
esc('narr', [
  ('calle;N=riendo@0.5;MQ=normal@0.72;pm;et:N=100%#v', 'Ah, y Manolo viajó contigo. En la bodega de equipaje. Dicen que todavía se queja de las turbulencias.'),
  ('calle;N=pensando@0.5;pp;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿dónde dormirías primero en un aeropuerto? ¿Y cuántos días aguantarías sin que te descubran?'),
  ('calle;N=picaro@0.5;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos.'),
], mus='comedia', amb='ciudad', seed=11)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
