"""sr06 · Brote zombi: 30 días ATRAPADO en tu colegio 🧟 — motor index48 (= index47 + capa `zombi` + miniatura THUMBSR06).
Escrito el 13 dic 2026 con el análisis de virales (`ANALISIS-VIRALES-SIN-RESOLVER.md`). Narrador: voz del dueño (VOZPRE=dueno).
Fórmula viral del formato "X días atrapado": amenaza que mata + matemática de supervivencia + problema → solución cada día
("Zombie Outbreak: 30 Days Trapped inside the Crane Cabin", 680 mil vistas en un canal de 2,1 mil; "How I'd Survive All Of
Us Are Dead", 587 mil). Historia y personajes propios: Nico (N, eres tú), Don Ramiro (G, el celador, ahora aliado) y Manolo
(MQ, el maniquí del grupo de teatro).
Lo que cambia contra sr01–sr05:
- Sin "Día treinta…" ni "hay que volver al día uno": empieza en presente con la amenaza y va lineal del día 1 al 30.
- Números en pantalla: AGUA en litros, COMIDA en días, contador DÍA N DE 30 (chip) y la CONFIANZA de Don Ramiro (sube).
- 11 decorados del colegio, un plano general por escena, objetos (celu, linterna, plano) y notas.
- Final con suspenso de serie (la niña del DÍA 31) en vez de cierre redondo.
TOKEN NUEVO `zombi` (lo implementa la sesión de Sin resolver en index48 antes de renderizar): la capa de público (`gente`) se
dibuja como zombis de caricatura: piel verde grisácea, ropa rota, brazos al frente, caminar lento y balanceado, ojos blancos.
Nada de sangre ni mordidas (estilo apto para todo público). En `entrada`, del otro lado de la reja; en `pasillo` y `gimnasio`, al fondo.
Miniatura THUMBSR06: Nico en el borde de la azotea, asustado, con la etiqueta ENERGÍA 9 %; Don Ramiro con la linterna; Manolo
detrás; abajo, el patio lleno de zombis empujando la reja; cielo de atardecer naranja con contraluz fuerte; texto "30 DÍAS" grande
y una píldora roja "BROTE ZOMBI".
Datos (verificar antes de publicar; lo incierto va como "estimado"):
- Para tomar, una persona necesita unos 2 litros de agua al día (estimado; con calor o ejercicio, más).
- Hervir el agua 1 minuto la hace segura para tomar (CDC; a más de 2.000 m, 3 minutos).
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

# 0 GANCHO: la amenaza en presente, el plazo de 30 días y el peligro inmediato. Sin resumen ni salto atrás.
esc('susp', [
  ('entrada;N=asustado@0.5;gente;zombi;gp;fx:alarma;kw:¡NO SON PAPÁS!;sh', 'Suena el timbre de salida. Pero nadie sale. Afuera, cientos de personas golpean la reja del colegio. Y no son los papás.'),
  ('entrada;G=enojado@0.5;low;et:G=CONFIANZA 0%#r', 'Don Ramiro, el celador que te persigue desde primero, cierra el candado de la reja con las dos manos.'),
  ('entrada;G=asustado@0.5;pp;kw:¡ADENTRO!', '@G ¡Adentro, muchacho! ¡Ya!'),
  ('pasillo;N=asustado@0.5;pp;obj:celu', 'Tu celular vibra una sola vez: alerta de brote. Nadie entra ni sale de la ciudad en treinta días. Después, sin señal.'),
  ('pasillo;N=decidido@0.5;MQ=normal@0.72;pm;et:N=100%#v', 'Treinta días. Tú, un celador gruñón y Manolo, el maniquí del grupo de teatro. Contra un colegio lleno de puertas.'),
  ('pasillo;G=enojado@0.5;pp', '@G Y una regla, muchacho: aquí adentro mando yo. Nada de ruido, nada de luces y nada de abrir puertas.'),
  ('gimnasio;N=asustado@0.5;gente;zombi;gp;kw:¡CRAC!;sh', 'Y la puerta del gimnasio acaba de crujir.'),
], chip=C('1'), mus='epico', amb='silencio', gancho=True, seed=1)

# 1 DÍA 1: inventario con números (agua y comida) y la primera barricada
esc('narr', [
  ('comedor;N=pensando@0.5;gp;ui:AGUA 20 L', 'Día uno. Primero, el agua. En el comedor encuentras cuarenta botellas de medio litro. Veinte litros.'),
  ('comedor;N=preocupado@0.5;pp;nota:2 litros al día|por persona', 'Para tomar, una persona necesita unos dos litros al día. Ustedes son dos. Diez días de agua. Y faltan treinta.'),
  ('comedor;G=sorprendido@0.5;pp;ui:COMIDA: 9 DÍAS', '@G Y de comida: sesenta paquetes de galletas y una olla de arroz. Si comemos poquito, nos alcanza para nueve días.'),
  ('conserje;N=decidido@0.5;pm;obj:linterna', 'En el cuarto del conserje: una linterna, cinta, cadenas y un candado gordo. Con eso trancas la puerta del gimnasio.'),
  ('conserje;G=pensando@0.5;pp;et:G=CONFIANZA 10%#r', '@G No toques nada sin preguntar. Y menos mi linterna.'),
  ('conserje;N=picaro@0.5;MQ=normal@0.72;pp', '@N ¿Y a Manolo sí lo puedo tocar? Porque ya le puse su gorra.'),
  ('pasillo;N=preocupado@0.5;gp;ui:FALTAN 29 DÍAS', 'Diez días de agua. Nueve de comida. Y veintinueve por delante. El resto hay que conseguirlo allá afuera.'),
], chip=C('1'), mus='tension', amb='silencio', seed=2)

# 2 DÍA 4: problema el agua → solución la lluvia y el mechero (dato 2)
esc('narr', [
  ('azotea;nite;N=preocupado@0.5;gp;fx:lluvia;ui:AGUA 8 L', 'Día cuatro. El agua baja más rápido de lo que calculaste. Ocho litros. Y esa noche empieza a llover.'),
  ('azotea;nite;N=decidido@0.5;pp;kw:¡BALDES!', 'Subes a la azotea con todos los baldes del conserje y bolsas de basura abiertas como embudos.'),
  ('lab;N=pensando@0.5;pp;nota:Hervir el agua|1 minuto', 'Pero el agua del techo puede estar sucia. En el laboratorio de química la hierves un minuto en el mechero. Así se puede tomar.'),
  ('lab;G=sorprendido@0.5;pp;et:G=CONFIANZA 40%#d', '@G ¿Y eso dónde lo aprendiste?'),
  ('lab;N=picaro@0.5;pp', '@N En química. La clase que usted vigilaba dormido.'),
  ('lab;N=sonrisa@0.5;MQ=normal@0.72;pm;ui:AGUA 30 L', 'Treinta litros nuevos. El agua, resuelta. Por ahora.'),
], chip=C('4'), mus='tension', amb='noche', seed=3)

# 3 DÍA 9: entran → Manolo de señuelo (gag que vuelve) → la comida se acaba
esc('susp', [
  ('pasillo;nite;N=asustado@0.5;gente;zombi;gp;kw:¡ENTRARON!', 'Día nueve. En la noche, la cadena del gimnasio cede. Tres de ellos caminan por el pasillo de primaria.'),
  ('biblio;nite;N=asustado@0.42;G=asustado@0.58;pm', 'Se esconden en la biblioteca, sin hacer ruido, casi sin respirar. Detrás de la puerta se oyen pasos lentos. Arrastrando los pies.'),
  ('biblio;nite;N=decidido@0.5;MQ=normal@0.72;pp;kw:PLAN MANOLO', '@N Ya sé. Van detrás de lo que se mueve y hace ruido.'),
  ('pasillo;nite;MQ=normal@0.5;gente;zombi;gp;kw:¡VAMOS, MANOLO!', 'Le amarras a Manolo la radio del conserje a todo volumen y lo empujas en una silla con rueditas por el pasillo.'),
  ('musica;nite;N=riendo@0.5;pp', 'Los tres lo siguen hasta el salón de música. Don Ramiro cierra con llave. Atrapados. Ellos, no ustedes.'),
  ('musica;nite;G=sonrisa@0.5;pp;et:G=CONFIANZA 70%#d', '@G Ese maniquí se merece una medalla.'),
  ('comedor;N=preocupado@0.5;pm;ui:COMIDA: 0 DÍAS', 'Pero la despensa está vacía. Cero galletas. Y faltan veintiún días.'),
], chip=C('9'), mus='epico', amb='noche', seed=4)

# 4 DÍA 15: problema la comida → la huerta (plano del colegio) + Don Ramiro se abre
esc('narr', [
  ('patio;N=pensando@0.5;gente;zombi;gp', 'Día quince. Desde la ventana ves la huerta del colegio: tomates, papas, cilantro. Y diez metros de patio lleno de ellos.'),
  ('patio;N=decidido@0.5;pp;obj:plano', 'Con el plano del colegio encuentras un camino: por el techo de los baños, bajando por el árbol, directo a la huerta.'),
  ('patio;G=asustado@0.5;pp;kw:¡CUIDADO!', 'Bajas con una mochila vacía. Don Ramiro te cubre desde arriba con la linterna y un silbato.'),
  ('patio;N=sonrisa@0.5;pm;ui:COMIDA: 12 DÍAS', 'Vuelves con la mochila llena y el corazón a mil. Doce días de comida. Y un raspón en la rodilla que arde como fuego.'),
  ('enfermeria;G=preocupado@0.5;pp;et:G=CONFIANZA 90%#v', 'En la enfermería, Don Ramiro te pone una curita. Despacio. Como un abuelo.'),
  ('enfermeria;G=triste@0.5;pp', '@G Te perseguía todos los días porque me recordabas a mi nieto. Se escapaba igualito.'),
  ('enfermeria;N=sonrojado@0.5;pp;et:N=80%#v', 'Y el hombre que te perseguía ahora era el que te cuidaba la espalda.'),
], chip=C('15'), mus='suave', amb='colegio', seed=5)

# 5 DÍA 18: la radio (meta para el día 30, se paga en el final)
esc('narr', [
  ('musica;N=pensando@0.5;gp;et:N=50%#d', 'Día dieciocho. En el salón de música, Don Ramiro desarma una radio vieja con un destornillador y mucha paciencia.'),
  ('musica;G=decidido@0.5;pp;kw:¡SEÑAL!', 'Una hora después, la radio hace crrr… y una voz entra entre el ruido.'),
  ('musica;N=sorprendido@0.5;pp;nota:Rescate: día 30|azoteas con S.O.S.', 'Aviso para sobrevivientes. El rescate empieza el día treinta. Marquen S O S en las azoteas. Repetimos: día treinta.'),
  ('musica;G=sonrisa@0.42;N=riendo@0.58;pm;et:G=CONFIANZA 95%#v', 'Don Ramiro te abraza tan fuerte que se le cae la gorra. Manolo, desde la esquina, parece que aplaude.'),
  ('pasillo;N=decidido@0.5;gp;ui:FALTAN 12 DÍAS', 'Doce días. Solo hay que aguantar doce días más.'),
], chip=C('18'), mus='suave', amb='colegio', seed=6)

# 6 DÍA 22: la tormenta, sin luz, la barricada (la peor noche)
esc('susp', [
  ('gimnasio;nite;N=asustado@0.5;gente;zombi;gp;fx:rayo;kw:¡SIN LUZ!', 'Día veintidós. Una tormenta tumba la luz. Y sin las lámparas del patio, ellos se acercan más. Cada noche, más.'),
  ('escalera;nite;N=decidido@0.42;G=decidido@0.58;pm;obj:linterna', 'Arman una barricada con las gradas del gimnasio. Don Ramiro con la linterna. Tú con la tapa de una caneca como escudo.'),
  ('escalera;nite;G=enojado@0.5;low', '@G Si pasan la escalera, subes a la azotea y no miras atrás. ¿Entendido?'),
  ('escalera;nite;N=preocupado@0.5;pp;et:N=30%#r', '@N Solo si usted sube conmigo.'),
  ('gimnasio;nite;N=asustado@0.5;gente;zombi;pm;kw:¡LA PUERTA!', 'A las tres de la mañana, la puerta del gimnasio se dobla. Empujan. Y empujan. Y tú empujas del otro lado con todo lo que tienes.'),
  ('escalera;N=sonrisa@0.5;G=sonrisa@0.62;pm;fx:brillo', 'Hasta que sale el sol. La tormenta se va. Y ellos se alejan del ruido de los truenos. Aguantaron la peor noche.'),
], chip=C('22'), mus='epico', amb='noche', seed=7)

# 7 DÍA 30: el rescate (paga la radio del día 18) y el suspenso de serie
esc('susp', [
  ('azotea;N=sorprendido@0.5;gp;fx:reflectores;kw:¡AQUÍ!', 'Día treinta. Al amanecer se oye un motor. Un helicóptero de rescate da vueltas sobre el colegio. Justo como dijo la radio.'),
  ('azotea;N=decidido@0.5;MQ=normal@0.72;pm;kw:S.O.S.', 'Escribes S O S con las sillas del salón en el piso de la azotea. Manolo agita la bandera del colegio.'),
  ('azotea;G=sonrisa@0.5;pp;et:G=CONFIANZA 100%#v', '@G Lo logramos, muchacho. Treinta días.'),
  ('calle;N=asustado@0.5;gente;zombi;gp;kw:¿DÍA 31?', 'Pero cuando el helicóptero baja la escalera, ves algo en el edificio de enfrente: una niña en la ventana, con un cartel que dice: día treinta y uno.'),
  ('azotea;N=pensando@0.5;pp;kw:¿PARTE 2?', 'Y en el helicóptero queda un solo puesto.'),
], chip=C('30'), mus='epico', amb='ciudad', seed=8)

# 8 PREGUNTA
esc('narr', [
  ('azotea;N=pensando@0.36;G=sonrisa@0.64;pm;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿te subes al helicóptero o vas por la niña del edificio de enfrente? ¿Y cuántos días habrías aguantado tú?'),
  ('azotea;N=picaro@0.5;MQ=normal@0.72;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos. Y la parte dos depende de lo que respondan.'),
], chip=C('30'), mus='comedia', amb='ciudad', seed=9)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
