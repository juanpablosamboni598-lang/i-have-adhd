"""sr13 · Terremoto: 30 días ATRAPADO en un polideportivo 🏚️ — motor index55 (= index54 + miniatura THUMBSR13; polvo con fx:ceniza).
Escrito el 26 dic 2026 por la tarea diaria. Nico (N), Don Ramiro (G, conserje), Manolo (MQ, muñeco de boxeo).
Siembra → paga: el marcador sin cables que cuenta hacia atrás (día 1 → 0:00 el día 30), la regla de las ventanas, Manolo vigía.
Datos: agacharse, cubrirse y sujetarse (USGS/FEMA); Valdivia 1960, magnitud 9,5 (USGS); réplicas por semanas o meses (USGS).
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

# 0 GANCHO
esc('susp', [
  ('calle;N=asustado@0.5;gp;fx:ceniza;gente;kw:¡TERREMOTO!', 'El piso se mueve como una ola. Los edificios crujen, las alarmas gritan y la calle se abre en dos delante de ti.'),
  ('entrada;N=asustado@0.5;pm;fx:ceniza', 'Corres al único lugar que sigue en pie: el polideportivo del barrio. Un techo enorme de acero que no se cayó.'),
  ('entrada;G=enojado@0.5;low;et:G=CONFIANZA 0%#r', 'Don Ramiro, el conserje, bloquea la puerta con una banca.'),
  ('entrada;G=enojado@0.5;pp;kw:¡NADIE SALE!', '@G ¡Nadie sale, muchacho! Afuera se siguen cayendo las paredes.'),
  ('cajas;N=preocupado@0.5;pp;ui:RESCATE: 30 DÍAS', 'En la radio de la portería: la ciudad está incomunicada. El rescate llegará en treinta días.'),
  ('gimnasio;N=preocupado@0.5;MQ=normal@0.72;gp;et:N=100%#v', 'Treinta días. Tú, un conserje gruñón y Manolo, el muñeco de entrenamiento del ring de boxeo.'),
  ('gimnasio;G=enojado@0.5;pp', '@G Y una regla: nadie toca el marcador. Está roto.'),
  ('gimnasio;N=asustado@0.5;pm;kw:¿QUIÉN LO PRENDIÓ?;sh', 'Pero a medianoche, el marcador gigante se prende solo. Y empieza a contar hacia atrás: treinta, cero, cero.'),
], chip=C('1'), mus='epico', amb='silencio', gancho=True, seed=1)

# 1 DÍA 1: inventario
esc('narr', [
  ('comedor;N=pensando@0.5;gp;ui:AGUA 50 L', 'Día uno. En la cafetería: cincuenta litros en botellones. Unos tres litros al día por persona, estimado. Ocho días para los dos.'),
  ('cocina;G=sorprendido@0.5;pp;ui:COMIDA: 9 DÍAS', '@G Barras de cereal, bebidas de deporte, arroz y cien paquetes de maní del kiosco. Nueve días, si no te los comes todos.'),
  ('conserje;N=decidido@0.5;pm;obj:linterna', 'En el cuarto del conserje: linternas, cinta, un botiquín y el plano del edificio.'),
  ('conserje;G=pensando@0.5;pp;et:G=CONFIANZA 10%#r', '@G Y nada de dormir cerca de las ventanas. Si viene otro temblor, el vidrio vuela.'),
  ('gimnasio;N=picaro@0.5;MQ=normal@0.72;pp', '@N ¿Y Manolo? Porque ya se quedó con el colchón de salto alto.'),
  ('patio;N=preocupado@0.5;gp;fx:ceniza;ui:RÉPLICAS: 12', 'Ocho días de agua. Nueve de comida. Y en una sola noche, doce réplicas.'),
], chip=C('1'), mus='tension', amb='silencio', seed=2)

# 2 DÍA 3: réplica fuerte → agacharse, cubrirse, sujetarse
esc('narr', [
  ('gimnasio;N=asustado@0.5;gp;kw:¡OTRA RÉPLICA!', 'Día tres. A las cuatro de la mañana, una réplica fuerte. Las luces del techo se balancean como columpios.'),
  ('gimnasio;G=asustado@0.5;pp;kw:¡AL SUELO!', '@G ¡Agáchate, cúbrete y agárrate!'),
  ('comedor;N=decidido@0.5;pm', 'Te metes debajo de una mesa de la cafetería y te agarras de la pata con las dos manos.'),
  ('cajas;gp;nota:Agacharse, cubrirse|y sujetarse', 'No es un invento de Don Ramiro. Agacharse, cubrirse y sujetarse es lo que recomiendan los expertos en sismos. Correr durante el temblor es lo que más lastima.'),
  ('comedor;N=sonrisa@0.42;G=sonrisa@0.58;pm', 'Cuarenta segundos después, todo para. Una lámpara cayó justo donde estaba tu colchón.'),
  ('comedor;G=sorprendido@0.5;pp;et:G=CONFIANZA 30%#d', '@G Muchacho, por eso te dije lo de las ventanas.'),
  ('comedor;N=picaro@0.5;pp', '@N Usted dijo ventanas, no lámparas.'),
], chip=C('3'), mus='tension', amb='noche', seed=3)

# 3 DÍA 8: el agua se acaba → la piscina
esc('narr', [
  ('cocina;N=asustado@0.5;gp;ui:AGUA 4 L', 'Día ocho. Quedan cuatro litros de agua. Y los grifos solo escupen aire.'),
  ('cocina;G=preocupado@0.5;pp', '@G Sin agua, una persona aguanta unos tres días. Y nosotros ya vamos tarde.'),
  ('conserje;N=pensando@0.5;pp;obj:plano', 'Revisas el plano del edificio. En el sótano, detrás de los vestuarios, están los calentadores de las duchas.'),
  ('escalera;N=decidido@0.5;pm;kw:LOS CALENTADORES', 'Bajan con linternas. Dos tanques enormes, cerrados y llenos. Agua limpia, guardada desde antes del terremoto.'),
  ('cocina;N=sorprendido@0.5;pp;ui:AGUA +200 L', 'La sacan por la llave de abajo, la hierven un minuto en la cocina de gas y la guardan tapada. Doscientos litros. El agua, resuelta.'),
  ('gimnasio;N=asustado@0.5;pm;kw:22:00', 'Y esa noche, otra vez: el marcador se prende solo. Veintidós, cero, cero.'),
  ('gimnasio;G=enojado@0.5;pp;et:G=CONFIANZA 20%#r', '@G Te dije que no lo toques. Es un cable suelto.'),
  ('gimnasio;N=pensando@0.5;pp', 'Pero el marcador no está conectado a nada. Don Ramiro lo desconectó hace un año.'),
], chip=C('8'), mus='suave', amb='noche', seed=4)

# 4 DÍA 12: comida + dato 1 (Chile 1960)
esc('narr', [
  ('comedor;N=preocupado@0.5;gp;ui:COMIDA: 3 DÍAS', 'Día doce. El maní se acaba. Quedan tres días de comida.'),
  ('cajas;N=pensando@0.5;pp;obj:plano', 'Pero en la bodega hay cajas de la carrera solidaria del mes pasado: atún, lentejas y avena. Catorce días más.'),
  ('cajas;N=sorprendido@0.5;pp;ui:COMIDA: 14 DÍAS', 'La comida, resuelta.'),
  ('patio;gp;nota:Chile 1960:|magnitud 9,5', 'Y mientras comen, Don Ramiro cuenta algo real. El terremoto más fuerte jamás medido fue en Chile, en mil novecientos sesenta: magnitud nueve coma cinco.'),
  ('cajas;G=triste@0.5;pp;et:G=CONFIANZA 50%#d', '@G Mi papá estuvo ahí. Decía que después del grande, la tierra no se calmó en semanas.'),
  ('cajas;N=triste@0.5;pp', 'Y por primera vez, Don Ramiro se sienta a hablar. Con la linterna apagada.'),
], chip=C('12'), mus='suave', amb='noche', seed=5)

# 5 DÍA 18: grieta en el muro → mudarse + dato 2 (réplicas)
esc('narr', [
  ('gimnasio;N=asustado@0.5;gp;kw:¡UNA GRIETA!', 'Día dieciocho. Una grieta sube por el muro norte de la cancha. Cada réplica la hace más larga.'),
  ('gimnasio;G=asustado@0.5;pp', '@G Si ese muro cae, cae medio techo.'),
  ('pasillo;N=decidido@0.5;pm;ui:RÉPLICAS: 140', 'Se mudan al pasillo de los vestuarios: muros cortos, techo bajo, columnas cerca. El lugar más fuerte del edificio.'),
  ('cajas;gp;nota:Réplicas: semanas|o meses', 'Y es normal que la tierra siga temblando. Después de un terremoto grande, las réplicas pueden seguir durante semanas, meses o incluso años.'),
  ('pasillo;N=pensando@0.5;pp', 'Ciento cuarenta réplicas en dieciocho días. Ya las cuentas como ovejas.'),
  ('pasillo;G=sonrisa@0.5;pp;et:G=CONFIANZA 70%#d', '@G Doce días más, muchacho. Los aguantamos.'),
  ('gimnasio;N=preocupado@0.5;pm;kw:12:00', 'Pero esa noche, el marcador marca doce, cero, cero. Y por primera vez, suena la chicharra del partido.'),
], chip=C('18'), mus='suave', amb='noche', seed=6)

# 6 DÍA 23: saqueadores → Manolo boxeador
esc('susp', [
  ('calle;nite;N=asustado@0.5;gp;fx:ceniza;gente;kw:¡LINTERNAS AFUERA!', 'Día veintitrés. Linternas en la calle. Un grupo busca agua y comida entre los escombros.'),
  ('entrada;nite;G=asustado@0.5;pp;kw:¡VIENEN!', '@G Si ven que somos dos, entran. Y se llevan el agua en baldes.'),
  ('entrada;nite;N=decidido@0.5;MQ=normal@0.72;pp;kw:PLAN MANOLO', '@N Entonces que vean que somos tres.'),
  ('gimnasio;nite;MQ=normal@0.5;pm;obj:linterna', 'Le ponen a Manolo los guantes de boxeo y una capucha, y lo paran en la ventana con una linterna detrás.'),
  ('pasillo;nite;N=asustado@0.42;G=asustado@0.58;pm', 'Las linternas de afuera se quedan quietas. Miran la sombra gigante. Y se van.'),
  ('pasillo;nite;G=sonrisa@0.5;pp;et:G=CONFIANZA 85%#d', '@G Ese muñeco da más miedo que yo.'),
  ('cocina;nite;N=preocupado@0.5;pm;ui:GAS: 4 DÍAS', 'Pero el gas de la cocina se acaba. Quedan cuatro días para hervir agua. Y faltan siete.'),
], chip=C('23'), mus='epico', amb='noche', seed=7)

# 7 DÍA 30: rescate y suspenso
esc('susp', [
  ('pasillo;N=sonrisa@0.42;G=sonrisa@0.58;gp', 'Día veintiocho. Sin gas, toman el agua que hirvieron antes, a sorbos. Dos días más.'),
  ('entrada;N=sonrisa@0.42;G=sonrisa@0.58;gp;gente;kw:DÍA 30', 'Y el día treinta, al amanecer, se oyen máquinas. Los rescatistas abren la puerta. Justo como dijo la radio.'),
  ('entrada;G=sonrisa@0.5;pp;et:G=CONFIANZA 100%#v', '@G Lo logramos, muchacho. Treinta días.'),
  ('gimnasio;N=pensando@0.5;pm;kw:00:00', 'Pero al salir, miras el marcador una última vez. Marca cero, cero, cero.'),
  ('gimnasio;G=asustado@0.5;pp', '@G Ese marcador… no tiene cables desde hace un año.'),
  ('calle;N=asustado@0.5;gp;fx:ceniza;kw:¡OTRA VEZ!;sh', 'Y justo cuando suena la chicharra, el piso vuelve a moverse. Más fuerte que el primer día.'),
], chip=C('30'), mus='epico', amb='ciudad', seed=8)

# 8 PREGUNTA
esc('narr', [
  ('azotea;N=pensando@0.36;G=sonrisa@0.64;gp;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿sales corriendo con los rescatistas o vuelves por Manolo? ¿Y cuántos días habrías aguantado tú?'),
  ('azotea;N=picaro@0.5;MQ=normal@0.72;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos. Y la parte dos depende de lo que respondan.'),
], chip=C('30'), mus='comedia', amb='ciudad', seed=9)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
