"""sr12 · Ventisca: 30 días ATRAPADO en una biblioteca ❄️ — motor index54 (= index53 + efecto `fx:nieve` (ventisca:
copos blancos en diagonal y neblina azul) y miniatura THUMBSR12).
Escrito el 25 dic 2026 por la tarea diaria (no había guion listo). Tema sin gastar NexLev: frío extremo por una ventisca,
amenaza que mata con cuentas de supervivencia (sección 5 del análisis). Historia propia.
Lugar: la biblioteca de la ciudad, cerrada por la tormenta. Nico (N, eres tú), Don Ramiro (G, el vigilante nocturno) y
Manolo (MQ, el maniquí de la exposición de trajes antiguos). Decorados que ya existen: calle, entrada, biblio, salón
(portería), pasillo, conserje (sótano con la caldera), cocina (cafetería), comedor, cajas (bodega/despensa), escalera, azotea.
Reglas del 13 dic: frase 1 = la amenaza en presente; lineal con el chip DÍA N DE 30; "Día uno" hacia el 0:45; 4+ decorados en
el primer minuto; máx. 5 planos seguidos por decorado; un gp por escena; final en suspenso. Números: CALDERA en días,
AGUA en litros, COMIDA en días, NIEVE en metros, TEMPERATURA y CONFIANZA de Don Ramiro.
Siembra → paga: el toc toc del archivo (día 1 → día 30, cerrojos abiertos desde adentro), la llave de Don Ramiro
(día 1 → día 30), Manolo con el abrigo (vigía falso el día 23), la radio ("30 días" → la quitanieves llega el día 30).
Nada de heridos graves, sangre ni cuerpos.
Miniatura THUMBSR12: fachada de la biblioteca enterrada en nieve en plena ventisca, Nico y Don Ramiro temblando, etiqueta
"-40 °C", píldora roja "VENTISCA" y "30 DÍAS".
Datos (verificados; lo incierto va como "estimado"):
- Hipotermia: empieza cuando la temperatura del cuerpo baja de 35 °C (CDC).
- Gran Ventisca de 1888 (noreste de EE. UU., marzo): montones de nieve de hasta ~15 m (50 pies) y más de 400 muertos
  (NWS / NOAA, estimado).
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

# 0 GANCHO: la amenaza en presente, el plazo, la regla y el misterio
esc('susp', [
  ('calle;nite;N=asustado@0.5;gp;fx:nieve;gente;kw:¡MENOS 40 GRADOS!', 'La nieve cae tan fuerte que ya no ves la calle. El termómetro de la farmacia marca menos cuarenta grados. Y sigue bajando.'),
  ('entrada;nite;N=asustado@0.5;pm;fx:nieve', 'La gente corre a sus casas. Los carros se quedan enterrados. Y tú te metes en el único lugar abierto: la biblioteca de la ciudad.'),
  ('entrada;nite;G=enojado@0.5;low;et:G=CONFIANZA 0%#r', 'Don Ramiro, el vigilante nocturno, cierra la puerta de madera con tres cerrojos.'),
  ('entrada;nite;G=enojado@0.5;pp;kw:¡NADIE SALE!', '@G ¡Nadie sale, muchacho! Allá afuera te congelas en diez minutos.'),
  ('cajas;nite;N=preocupado@0.5;pp;ui:VENTISCA: 30 DÍAS', 'En la radio de la portería, una sola frase: ventisca histórica. Carreteras cerradas. Treinta días hasta que lleguen las máquinas.'),
  ('biblio;nite;N=preocupado@0.5;MQ=normal@0.72;pm;et:N=100%#v', 'Treinta días. Tú, un vigilante gruñón y Manolo, el maniquí de la exposición de trajes antiguos. Nadie más.'),
  ('pasillo;nite;G=enojado@0.5;pp', '@G Y una regla: nadie abre la sala del archivo. Nunca.'),
  ('pasillo;nite;N=asustado@0.5;gp;kw:¿QUIÉN TOCA?;sh', 'Pero desde adentro de la sala del archivo, alguien toca la puerta. Toc. Toc. Toc.'),
], chip=C('1'), mus='epico', amb='silencio', gancho=True, seed=1)

# 1 DÍA 1: inventario con números
esc('narr', [
  ('conserje;nite;N=pensando@0.5;gp;ui:CALDERA: 4 DÍAS', 'Día uno. En el sótano, la caldera vieja todavía calienta. Tiene combustible para cuatro días. Cuatro.'),
  ('cocina;nite;N=pensando@0.5;pp;ui:AGUA 40 L', 'En la cafetería: cuarenta litros de agua en botellones. Unos tres litros al día por persona, estimado. Menos de siete días para los dos.'),
  ('cocina;nite;G=sorprendido@0.5;pp;ui:COMIDA: 10 DÍAS', '@G Galletas, café, sopas de sobre y cien chocolatinas de la máquina. Diez días, si no te las comes todas.'),
  ('salon;nite;N=decidido@0.5;pm;obj:linterna', 'En la portería: linternas, cinta, mantas de la caja de objetos perdidos y un mapa del edificio.'),
  ('salon;nite;G=pensando@0.5;pp;et:G=CONFIANZA 10%#r', '@G Y la llave del archivo la tengo yo. Así que ni lo pienses.'),
  ('biblio;nite;N=picaro@0.5;MQ=normal@0.72;pp', '@N ¿Y Manolo? Porque ya tiene puesto el único abrigo bueno.'),
  ('calle;nite;N=preocupado@0.5;gp;fx:nieve;ui:NIEVE: 1 METRO', 'Cuatro días de calor. Siete de agua. Diez de comida. Y afuera ya hay un metro de nieve.'),
], chip=C('1'), mus='tension', amb='silencio', seed=2)

# 2 DÍA 4: la caldera se apaga → un solo cuarto pequeño, forrado
esc('narr', [
  ('conserje;nite;N=asustado@0.5;gp;ui:CALDERA: APAGADA', 'Día cuatro. La caldera tose, hace clic… y se apaga. En una hora, el edificio baja a cinco grados.'),
  ('conserje;nite;G=asustado@0.5;pp;kw:¡NOS CONGELAMOS!', '@G Esta biblioteca es enorme. No hay forma de calentarla toda.'),
  ('pasillo;nite;N=pensando@0.5;pp;kw:EL CUARTO MÁS PEQUEÑO', 'Entonces piensas: no hay que calentar la biblioteca. Hay que calentar el cuarto más pequeño.'),
  ('salon;nite;N=decidido@0.5;pm;ui:TEMPERATURA: 12 °C', 'Se encierran en la portería. Tapan la ventana con mantas y forran las paredes con cajas y libros viejos. El calor de los dos se queda adentro.'),
  ('salon;nite;N=sonrisa@0.42;G=sonrisa@0.58;pm', 'Doce grados. No es una playa, pero nadie se congela. Por ahora.'),
  ('salon;nite;G=sorprendido@0.5;pp;et:G=CONFIANZA 30%#d', '@G Muchacho, en treinta años nadie había usado estos libros para algo útil.'),
  ('salon;nite;N=picaro@0.5;pp', '@N Eso es lo más triste que he oído en una biblioteca.'),
], chip=C('4'), mus='tension', amb='noche', seed=3)

# 3 DÍA 8: el agua se congela → derretir nieve + dato 1 (hipotermia)
esc('narr', [
  ('cocina;nite;N=asustado@0.5;gp;ui:AGUA: HIELO', 'Día ocho. Los botellones de la cafetería amanecen convertidos en bloques de hielo. El agua está ahí, pero no se puede tomar.'),
  ('cocina;nite;G=preocupado@0.5;pp', '@G Y comer nieve es peor. Te enfría por dentro.'),
  ('biblio;gp;nota:Cuerpo bajo 35 °C:|hipotermia', 'Y tiene razón. Cuando la temperatura del cuerpo baja de treinta y cinco grados, empieza la hipotermia. Primero tiemblas, después te confundes, y después ya no tiemblas.'),
  ('azotea;nite;N=decidido@0.5;pm;fx:nieve', 'Así que subes a la azotea, llenas ollas con nieve y las bajas a la portería.'),
  ('salon;nite;N=sorprendido@0.5;pp;ui:AGUA +3 L', 'Las pones pegadas a la lámpara de aceite de la exposición, entre los dos. Gota a gota, se vuelven agua. Tres litros al día.'),
  ('escalera;nite;N=asustado@0.5;pm;kw:TOC. TOC. TOC.', 'Al bajar por la escalera, otra vez: toc, toc, toc. Desde el archivo. Más fuerte.'),
  ('escalera;nite;G=enojado@0.5;pp;et:G=CONFIANZA 20%#r', '@G Te dije que ese cuarto no es asunto tuyo. Son las tuberías.'),
  ('escalera;nite;N=pensando@0.5;pp', 'Pero Don Ramiro aprieta la llave en el bolsillo. Y no te mira a los ojos.'),
], chip=C('8'), mus='suave', amb='noche', seed=4)

# 4 DÍA 13: la comida se acaba → la despensa del club de lectura
esc('narr', [
  ('comedor;nite;N=preocupado@0.5;gp;ui:COMIDA: 3 DÍAS', 'Día trece. Las galletas se acaban. Las chocolatinas también. Quedan tres días de comida.'),
  ('comedor;nite;G=triste@0.5;pp', '@G Y con este frío, el cuerpo quema todo el doble de rápido.'),
  ('biblio;nite;N=pensando@0.5;pp;obj:plano', 'Revisas el mapa del edificio. Segundo piso: sala del club de lectura. Y al lado, una despensa.'),
  ('cajas;nite;N=sorprendido@0.5;gp;ui:COMIDA: 14 DÍAS', 'Adentro hay cajas de la colecta de Navidad: arroz, lentejas, atún, leche en polvo. Catorce días más.'),
  ('cajas;nite;G=sonrisa@0.5;pp;et:G=CONFIANZA 50%#d', '@G Mi esposa organizaba esa colecta. Cada diciembre. Hasta hace tres años.'),
  ('cajas;nite;N=triste@0.5;pp', 'Y por primera vez, Don Ramiro se sienta a hablar. Con la linterna apagada.'),
], chip=C('13'), mus='suave', amb='noche', seed=5)

# 5 DÍA 18: el techo cruje → palear la nieve + dato 2 (ventisca de 1888)
esc('narr', [
  ('biblio;nite;N=asustado@0.5;gp;kw:¡EL TECHO CRUJE!', 'Día dieciocho. A medianoche, el techo de la sala de lectura cruje como un barco viejo. Hay dos metros de nieve encima.'),
  ('biblio;nite;G=asustado@0.5;pp', '@G Si eso se cae, se cae la biblioteca entera.'),
  ('azotea;nite;N=decidido@0.5;pm;fx:nieve;ui:NIEVE: 2 METROS', 'Suben los dos a la azotea con palas de la bodega, amarrados con una cuerda. Y palean durante cuatro horas.'),
  ('cajas;gp;nota:1888: nieve de|hasta 15 metros', 'Ya pasó antes. En mil ochocientos ochenta y ocho, una ventisca enterró el noreste de Estados Unidos. Hubo montones de nieve de hasta quince metros, y más de cuatrocientos muertos, estimado.'),
  ('azotea;nite;N=pensando@0.5;pp;fx:nieve', 'Quince metros. Tú solo tienes dos, y ya no sientes las manos.'),
  ('salon;nite;G=sonrisa@0.5;pp;et:G=CONFIANZA 70%#d', '@G Doce días más, muchacho. La radio dijo treinta. Los aguantamos.'),
  ('salon;nite;N=preocupado@0.5;pm', 'Pero esa noche, el toc toc toc del archivo ya no suena como tuberías. Suena como alguien que se está cansando de esperar.'),
], chip=C('18'), mus='suave', amb='noche', seed=6)

# 6 DÍA 23: alguien quiere entrar → Manolo de vigilante falso (paga el gag)
esc('susp', [
  ('calle;nite;N=asustado@0.5;gp;fx:nieve;gente;kw:¡LINTERNAS AFUERA!', 'Día veintitrés. Linternas en la nieve. Un grupo rompe los carros enterrados, buscando gasolina y comida.'),
  ('entrada;nite;G=asustado@0.5;pp;kw:¡VIENEN!', '@G Si ven que somos dos, tumban la puerta. Y se llevan todo.'),
  ('entrada;nite;N=decidido@0.5;MQ=normal@0.72;pp;kw:PLAN MANOLO', '@N Entonces que vean que somos tres.'),
  ('pasillo;nite;MQ=normal@0.5;pm;obj:linterna', 'Le ponen a Manolo la gorra y la chaqueta de vigilante, y lo paran en la ventana con una linterna prendida.'),
  ('pasillo;nite;N=asustado@0.42;G=asustado@0.58;pm', 'Las linternas de afuera se quedan quietas. Miran. Miran. Y se van.'),
  ('pasillo;nite;G=sonrisa@0.5;pp;et:G=CONFIANZA 85%#d', '@G Ese maniquí es mejor vigilante que yo.'),
  ('cocina;nite;N=preocupado@0.5;pm;ui:LÁMPARA: 5 DÍAS', 'Pero el aceite de la lámpara se acaba. Quedan cinco días de llama. Y faltan siete.'),
], chip=C('23'), mus='epico', amb='noche', seed=7)

# 7 DÍA 30: las máquinas llegan, y el suspenso de serie
esc('susp', [
  ('salon;nite;N=sonrisa@0.42;G=sonrisa@0.58;gp', 'Día veintiocho. La lámpara se apaga. Duermen pegados, con las mantas, los libros y Manolo encima. Dos noches más.'),
  ('entrada;N=sonrisa@0.42;G=sonrisa@0.58;gp;gente;kw:DÍA 30', 'Y el día treinta, al amanecer, se oye un motor. Una máquina quitanieves abre la calle. Justo como dijo la radio.'),
  ('entrada;G=sonrisa@0.5;pp;et:G=CONFIANZA 100%#v', '@G Lo logramos, muchacho. Treinta días.'),
  ('pasillo;N=pensando@0.5;pm;kw:LA PUERTA DEL ARCHIVO', 'Pero al pasar por el pasillo, la puerta del archivo está abierta. Los tres cerrojos, abiertos desde adentro.'),
  ('pasillo;G=asustado@0.5;pp', '@G La llave… la llave sigue en mi bolsillo.'),
  ('calle;N=asustado@0.5;gp;fx:nieve;kw:¡HUELLAS!;sh', 'Y afuera, en la nieve nueva, hay huellas de pies descalzos. Salen del archivo. Y se meten en la tormenta, que vuelve a empezar.'),
], chip=C('30'), mus='epico', amb='ciudad', seed=8)

# 8 PREGUNTA
esc('narr', [
  ('azotea;N=pensando@0.36;G=sonrisa@0.64;gp;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿sigues las huellas o te subes a la quitanieves y no miras atrás? ¿Y cuántos días habrías aguantado tú?'),
  ('azotea;N=picaro@0.5;MQ=normal@0.72;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos. Y la parte dos depende de lo que respondan.'),
], chip=C('30'), mus='comedia', amb='ciudad', seed=9)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
