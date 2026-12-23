"""sr10 · Ola de calor: 30 días ATRAPADO en el metro 🔥 — motor index52 (= index51 + decorado `metro` (andén con azulejos,
vías y túnel), efecto `fx:calor` y miniatura THUMBSR10).
Escrito el 23 dic 2026 por la tarea diaria (no había guion listo). Tema sin gastar NexLev: viral "Boiling Point: 5 Days
Survival" (1 M) de la búsqueda del 17 dic + el metro de `referencias/sin-resolver.md`. Solo la mecánica; historia propia.
Lugar: una estación de metro sin luz. Nico (N, eres tú), Don Ramiro (G, el guardia de la estación) y Manolo (MQ, el maniquí
de la tienda de la estación, con gafas de sol).
Reglas del 13 dic: frase 1 = la amenaza en presente; lineal con el chip DÍA N DE 30; "Día uno" hacia el 0:45; 4+ decorados en
el primer minuto; máx. 5 planos seguidos por decorado; un gp por escena; final en suspenso (luces de un tren en el túnel
cuando no hay luz). Números: AGUA en litros, COMIDA en días, grados, CONFIANZA de Don Ramiro.
Siembra → paga: el aire frío del túnel (día 1 → agua del día 4), el mapa de 1970 (día 1 → estación fantasma del día 14),
la radio rota (día 1 → día 18 → día 30), Manolo (camilla el día 9).
`fx:calor`: tinte naranja y ondas de calor. Nada de heridos ni cuerpos.
Miniatura THUMBSR10: andén del metro con el sol rojo en la boca de la escalera, Nico sudando con "50 °C", píldora roja
"OLA DE CALOR" y "30 DÍAS".
Datos (verificados; lo incierto va como "estimado"):
- Golpe de calor: temperatura del cuerpo de 40 °C o más; es una emergencia médica (CDC, Heat Stroke / Mayo Clinic).
- Ola de calor de Europa, verano de 2003: unas 70.000 muertes (Robine et al. 2008, Comptes Rendus Biologies), estimado.
- Apoyo: hervir el agua 1 minuto la hace segura (CDC); unos 3 litros al día con calor extremo (estimado).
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

# 0 GANCHO: la amenaza en presente, el plazo, la regla y el peligro inmediato
esc('susp', [
  ('calle;N=asustado@0.5;gp;fx:calor;kw:¡50 GRADOS!', 'El termómetro de la calle marca cincuenta grados. El asfalto se derrite bajo tus tenis. Y la ciudad entera se queda sin luz.'),
  ('escalera;N=asustado@0.5;pm;gente', 'Todos corren a la única sombra que queda: la estación del metro. Bajo tierra, el calor no llega igual.'),
  ('metro;G=enojado@0.5;low;et:G=CONFIANZA 0%#r', 'Don Ramiro, el guardia de la estación que te regaña por saltarte el torniquete, baja la reja de la entrada.'),
  ('metro;G=enojado@0.5;pp;kw:¡NADIE SUBE!', '@G ¡Nadie sube, muchacho! Allá afuera te cocinas en una hora.'),
  ('cajas;N=preocupado@0.5;pp;obj:celu', 'Tu celular vibra una sola vez: ola de calor extrema. Treinta días. Quédese bajo techo. Después, sin señal.'),
  ('metro;N=preocupado@0.5;MQ=normal@0.72;pm;et:N=100%#v', 'Treinta días. Tú, un guardia gruñón y Manolo, el maniquí de la tienda de la estación, con sus gafas de sol.'),
  ('metro;G=enojado@0.5;pp', '@G Y una regla: nadie sube a la calle de día y nadie toma el agua del túnel sin hervir.'),
  ('pasillo;nite;N=asustado@0.5;gp;kw:¿QUÉ FUE ESO?;sh', 'Y desde el túnel oscuro, algo acaba de soplar aire frío.'),
], chip=C('1'), mus='epico', amb='silencio', gancho=True, seed=1)

# 1 DÍA 1: inventario con números
esc('narr', [
  ('super;N=pensando@0.5;gp;ui:AGUA 20 L', 'Día uno. En el kiosco de la estación: cuarenta botellas de medio litro. Veinte litros de agua.'),
  ('super;N=preocupado@0.5;pp;nota:Con calor extremo|3 litros al día', 'Con este calor, una persona necesita unos tres litros al día, estimado. Ustedes son dos. Tres días de agua. Y faltan treinta.'),
  ('super;G=sorprendido@0.5;pp;ui:COMIDA: 8 DÍAS', '@G Papas fritas, galletas, maní y cuarenta chocolates derretidos. Ocho días, si comemos poquito.'),
  ('conserje;N=decidido@0.5;pm;obj:linterna', 'En el cuarto del guardia: una linterna, una radio rota, cinta y un mapa viejo de los túneles.'),
  ('conserje;G=pensando@0.5;pp;et:G=CONFIANZA 10%#r', '@G Ese mapa es de mil novecientos setenta. Hay túneles que ya ni existen.'),
  ('conserje;N=picaro@0.5;MQ=normal@0.72;pp', '@N ¿Y Manolo? Porque él ya se puso cómodo.'),
  ('metro;N=preocupado@0.5;gp;fx:calor;ui:ANDÉN: 38 °C', 'Tres días de agua. Ocho de comida. Y en el andén ya hace treinta y ocho grados. Y sube.'),
], chip=C('1'), mus='tension', amb='silencio', seed=2)

# 2 DÍA 4: el agua se acaba → el aire frío del túnel (paga) y el truco de la tela mojada
esc('narr', [
  ('metro;N=asustado@0.5;gp;fx:calor;ui:AGUA 4 L', 'Día cuatro. Quedan cuatro litros. El sudor te pega la camiseta a la espalda. Y Don Ramiro ya no regaña: jadea.'),
  ('metro;N=pensando@0.5;pp;kw:EL AIRE FRÍO', 'Pero cada noche, desde el túnel, vuelve ese soplo de aire frío. Y el aire frío viene de algún lado.'),
  ('pasillo;nite;N=decidido@0.5;pm;obj:linterna', 'Bajas a las vías con la linterna. Cien metros adentro, el suelo está mojado. Y hay un goteo.'),
  ('pasillo;nite;N=sorprendido@0.5;pp;kw:¡AGUA!', 'Un tubo viejo que gotea. Agua de la tierra, fresca. Un balde cada hora.'),
  ('cocina;G=pensando@0.5;pp;nota:Hervir el agua|1 minuto', '@G Esa agua no se toma así. Se hierve un minuto en la estufa de la cafetería.'),
  ('cocina;N=sonrisa@0.42;G=sonrisa@0.58;pm;ui:AGUA 40 L', 'Cuarenta litros. Y con una tela mojada en el cuello, el calor se aguanta. El agua, resuelta. Por ahora.'),
  ('cocina;G=sorprendido@0.5;pp;et:G=CONFIANZA 35%#d', '@G Muchacho, eres más útil que el aire acondicionado de esta estación.'),
  ('cocina;N=picaro@0.5;pp', '@N Ese aire nunca sirvió, Don Ramiro.'),
], chip=C('4'), mus='tension', amb='noche', seed=3)

# 3 DÍA 9: Don Ramiro se desmaya (dato 1: golpe de calor) → Manolo de camilla (gag que vuelve)
esc('susp', [
  ('metro;N=asustado@0.5;gp;fx:calor;kw:¡52 GRADOS!', 'Día nueve. La calle llega a cincuenta y dos grados. Y el calor baja por las escaleras hasta el andén.'),
  ('metro;G=asustado@0.5;low;kw:¡DON RAMIRO!', 'Don Ramiro se queda callado a mitad de una frase. Se pone rojo. Ya no suda. Y se cae sentado.'),
  ('enfermeria;gp;nota:Golpe de calor|40 °C o más', 'Eso es un golpe de calor: el cuerpo llega a cuarenta grados o más y deja de enfriarse solo. Es una emergencia.'),
  ('enfermeria;N=decidido@0.5;MQ=normal@0.72;pp;kw:PLAN MANOLO', '@N Manolo es duro y plano. Manolo es camilla.'),
  ('enfermeria;MQ=normal@0.5;pm;kw:¡AGUANTA, MANOLO!', 'Lo acuestan sobre Manolo y lo arrastran a la sombra más fresca, junto al túnel. Toallas mojadas en el cuello, en las axilas, en la frente.'),
  ('enfermeria;G=triste@0.5;pp', 'Una hora después, Don Ramiro abre los ojos. Lo primero que ve son las gafas de sol de Manolo.'),
  ('enfermeria;G=sonrisa@0.5;pp;et:G=CONFIANZA 60%#d', '@G Ese maniquí me salvó la vida. Y tú también, muchacho.'),
  ('super;N=preocupado@0.5;pm;ui:COMIDA: 2 DÍAS', 'Pero el kiosco se quedó vacío. Quedan dos días de comida. Y faltan veintiuno.'),
], chip=C('9'), mus='epico', amb='noche', seed=4)

# 4 DÍA 14: el mapa viejo → la estación fantasma (comida) + Don Ramiro se abre
esc('narr', [
  ('conserje;nite;N=pensando@0.5;gp;obj:plano', 'Día catorce. En el mapa de mil novecientos setenta hay una estación que ya no sale en ningún letrero. La estación fantasma. A ochocientos metros.'),
  ('pasillo;nite;N=decidido@0.5;gp;kw:800 METROS', 'Ochocientos metros de túnel a oscuras. Linterna, dos botellas y una cuerda a la cintura.'),
  ('pasillo;nite;G=asustado@0.5;pp;kw:¡TRES TIRONES!', '@G Si tiras tres veces, te jalo. Y si ves luces, te devuelves.'),
  ('pasillo;nite;N=asustado@0.5;pp', 'Solo se oye el goteo. Tus pasos. Y la cuerda que se estira. Seiscientos, setecientos, ochocientos.'),
  ('cajas;nite;N=sonrisa@0.5;pm;ui:COMIDA: 15 DÍAS', 'La estación fantasma. Una máquina de dulces cerrada hace años, llena. Latas de atún, galletas y avena. Quince días de comida.'),
  ('enfermeria;G=preocupado@0.5;pp;et:G=CONFIANZA 90%#v', 'Cuando vuelves, Don Ramiro te espera en la entrada del túnel. Te abraza sin decir nada.'),
  ('enfermeria;G=triste@0.5;pp', '@G Yo tenía un hijo de tu edad. Hace mucho que no hablamos. Si salimos de esta, lo llamo.'),
  ('enfermeria;N=sonrojado@0.5;pp;et:N=80%#v', 'Y el guardia que te regañaba por saltarte el torniquete ahora te guarda el último chocolate.'),
], chip=C('14'), mus='suave', amb='colegio', seed=5)

# 5 DÍA 18: la radio (meta para el día 30) + dato 2 (Europa, 2003)
esc('narr', [
  ('musica;nite;N=pensando@0.5;gp;et:N=50%#d', 'Día dieciocho. En la sala de descanso de los conductores, Don Ramiro arregla la radio con la cinta y una pila del kiosco.'),
  ('musica;nite;G=decidido@0.5;pp;kw:¡SEÑAL!', 'Una hora después: crrr… y una voz entre el ruido.'),
  ('musica;nite;N=sorprendido@0.5;pp;nota:Rescate: día 30|Viene una tormenta', 'Atención, sobrevivientes. Viene una tormenta que va a bajar el calor. Los rescates empiezan el día treinta. No salgan antes.'),
  ('calle;gp;nota:Europa, 2003|unas 70.000 víctimas', 'Y el calor no es un juego: en el verano de dos mil tres, una ola de calor en Europa causó unas setenta mil muertes, estimado. Muchas, de personas solas en casa.'),
  ('musica;nite;G=sonrisa@0.42;N=riendo@0.58;pm;et:G=CONFIANZA 95%#v', 'Don Ramiro baila con la radio en la mano. Manolo, con sus gafas de sol, parece que también.'),
  ('metro;N=decidido@0.5;gp;ui:FALTAN 12 DÍAS', 'Doce días. Solo hay que aguantar doce días más.'),
], chip=C('18'), mus='suave', amb='colegio', seed=6)

# 6 DÍA 24: la peor noche (incendio en la calle, humo por las escaleras)
esc('susp', [
  ('calle;nite;N=asustado@0.5;gp;fx:calor;kw:¡FUEGO!', 'Día veinticuatro. Arriba, en la calle, un carro se incendia con el calor. Y el humo empieza a bajar por las escaleras.'),
  ('escalera;nite;N=decidido@0.42;G=decidido@0.58;pm;obj:linterna', 'Tapan la reja con lonas mojadas. Don Ramiro con la linterna. Tú con el balde.'),
  ('escalera;nite;G=enojado@0.5;low', '@G Si el humo pasa, te vas al túnel y no miras atrás. ¿Entendido?'),
  ('escalera;nite;N=preocupado@0.5;pp;et:N=30%#r', '@N Solo si usted viene conmigo.'),
  ('pasillo;nite;N=asustado@0.5;pm;kw:¡AL TÚNEL!', 'El humo pasa. Corren al túnel con Manolo a cuestas. Toda la noche junto al goteo, respirando por una tela mojada.'),
  ('metro;N=sonrisa@0.5;G=sonrisa@0.62;pm;fx:brillo', 'Hasta que amanece. El humo se va. Y por primera vez en tres semanas, se oye un trueno. Aguantaron la peor noche.'),
], chip=C('24'), mus='epico', amb='noche', seed=7)

# 7 DÍA 30: la lluvia y el rescate (paga la radio) y el suspenso de serie
esc('susp', [
  ('calle;N=sorprendido@0.5;gp;fx:lluvia;kw:¡LLUVIA!', 'Día treinta. Llueve. El asfalto echa vapor. Y arriba se oye una sirena de rescate. Justo como dijo la radio.'),
  ('escalera;N=decidido@0.5;MQ=normal@0.72;pm;kw:¡AQUÍ ABAJO!', 'Subes la reja y gritas. Manolo levanta sus gafas de sol, como saludando.'),
  ('escalera;G=sonrisa@0.5;pp;et:G=CONFIANZA 100%#v', '@G Lo logramos, muchacho. Treinta días.'),
  ('pasillo;nite;N=asustado@0.5;gp;fx:reflectores;kw:¿UN TREN?', 'Pero mientras suben, ves algo en el túnel: dos luces. Se acercan. Se oye un motor.'),
  ('metro;N=pensando@0.5;pp;kw:¿PARTE 2?', 'Y Don Ramiro dice muy bajito: no hay luz desde hace treinta días. Ningún tren se puede mover.'),
], chip=C('30'), mus='epico', amb='ciudad', seed=8)

# 8 PREGUNTA
esc('narr', [
  ('escalera;N=pensando@0.36;G=sonrisa@0.64;gp;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿subes con el rescate o te quedas a ver qué viene por el túnel? ¿Y cuántos días habrías aguantado tú?'),
  ('escalera;N=picaro@0.5;MQ=normal@0.72;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos. Y la parte dos depende de lo que respondan.'),
], chip=C('30'), mus='comedia', amb='ciudad', seed=9)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
