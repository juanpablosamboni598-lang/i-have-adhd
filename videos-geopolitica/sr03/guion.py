"""sr03 · ¿Qué pasaría si quedaras ATRAPADO 7 días en tu colegio? — motor index44 (sets de colegio ya existentes).
Fórmula: supervivencia en segunda persona en un lugar cerrado (lo más viral en canales pequeños: "Trapped In Walmart After
Closing 1 Year", 5,2 M; "1 Year Trapped in a Billionaire's Underwater Bunker", 410 mil). Historia y personajes propios.
Elenco aprobado: Nico (N, eres tú), Don Ramiro (G, celador nocturno del colegio, etiqueta SOSPECHA → MIEDO) y el maniquí
del salón de arte, idéntico a Manolo (MQ) — gag que vuelve.
Etiqueta de neón: tu ENERGÍA como pila. Contador fijo: DÍA N DE 7.
Datos reales:
- En enero de 2014, una tormenta de nieve paralizó Atlanta (EE. UU.) y miles de estudiantes tuvieron que pasar la noche en sus colegios.
- En Japón, los estudiantes limpian su propio salón cada día (o-soji); en la mayoría de colegios no hay personal de aseo para las aulas.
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
C = lambda n: ['DÍA', n, 'DE 7']

# 0 GANCHO EN FRÍO: día 7, el celador te encuentra viviendo en la biblioteca
esc('susp', [
  ('biblio;nite;N=decidido@0.5;MQ=normal@0.78;gp;et:N=11%#r;sh', 'Día siete. Llevas una semana entera viviendo dentro de tu colegio. Duermes en una carpa hecha con mapas de geografía, comes galletas de la cafetería y tu mejor amigo es el maniquí del salón de arte.'),
  ('biblio;nite;N=asustado@0.5;pp;et:N=11%#r', 'Tu energía está al once por ciento. Y bajando.'),
  ('biblio;nite;G=enojado@0.5;low;et:G=SOSPECHA 100%#r;kw:¡TE TENGO!', 'Y entonces, una linterna te apunta a la cara. Es Don Ramiro, el celador nocturno. El hombre que lleva siete días buscando al fantasma del colegio.'),
  ('biblio;nite;G=sorprendido@0.5;pp', '@G ¿Tú eres el fantasma? ¿Y por qué el maniquí tiene puesto mi gorro?'),
  ('biblio;nite;N=picaro@0.5;pp', '@N Se llama Manolo. Y tenía frío.'),
  ('biblio;nite;N=asustado@0.5;sil;fx:rebobinar', 'Pero espera. Para entender cómo llegaste aquí, hay que volver al día uno.'),
], mus='epico', amb='silencio', gancho=True, seed=1)

# 1 DÍA 1: castigado en la biblioteca y la tormenta
esc('narr', [
  ('pasillo;N=normal@0.5;gente;gp;et:N=100%#v', 'Todo empezó un viernes. Te dejaron castigado en la biblioteca por dormirte en clase de matemáticas.'),
  ('biblio;N=sonrisa@0.5;pm', 'Y como castigo, era perfecto: silencio, sillones blandos y nadie vigilando. Así que hiciste lo obvio. Te volviste a dormir.'),
  ('biblio;nite;N=sorprendido@0.5;pp;kw:¿Y TODOS?', 'Cuando abriste los ojos, era de noche. Afuera caía la tormenta más fuerte que habías visto en tu vida.'),
  ('entrada;nite;N=preocupado@0.5;gp;obj:puerta;fx:rayo', 'Corriste a la entrada. Rejas cerradas con candado. Calles inundadas. Y tu celular, sin señal.'),
  ('entrada;nite;N=pensando@0.5;pp;th:¿y si me quedo?', 'En la radio del portero dijeron que el colegio cerraba una semana por la emergencia. Una semana entera.'),
  ('entrada;nite;N=picaro@0.5;pp', '@N Bueno… por fin no tengo examen el lunes.'),
], mus='tension', chip=C('1'), amb='tormenta', seed=3)

# 2 LA PRIMERA NOCHE: el colegio vacío (y Manolo)
esc('narr', [
  ('pasillo;nite;N=riendo@0.5;gp;fx:confeti', 'La primera noche fue la mejor de tu vida. Corriste por los pasillos en medias. Gritaste en el gimnasio solo para oír el eco.'),
  ('gimnasio;nite;N=sonrisa@0.5;pm;et:N=97%#v', 'Encestaste cuarenta veces seguidas. Bueno, cuatro. Pero nadie estaba mirando, así que fueron cuarenta.'),
  ('salon;nite;N=sorprendido@0.4;MQ=normal@0.7;pm', 'En el salón de arte te topaste con el maniquí que usan para dibujar. Beige, elegante y con una peluca plateada horrible.'),
  ('salon;nite;N=riendo@0.5;pp', '@N Tienes cara de Manolo. Desde hoy te llamas Manolo.'),
  ('salon;nite;MQ=normal@0.5;pp;th:…', 'Manolo no dijo nada. Pero tú sentiste que ya se conocían de antes.'),
  ('comedor;nite;N=decidido@0.5;pm;obj:maquina', 'Para comer tenías la cafetería: galletas, jugos de caja y una máquina de dulces que, con un buen golpe, soltaba premios.'),
], mus='comedia', chip=C('1'), amb='noche', seed=4)

# 3 DÍA 2: el celador y los ruidos (rival)
esc('narr', [
  ('pasillo;nite;G=enojado@0.5;low;et:G=SOSPECHA 10%#r;sh', 'Pero había un problema. Don Ramiro, el celador nocturno. Treinta años cuidando el colegio. Y la tormenta también lo dejó encerrado.'),
  ('pasillo;nite;G=pensando@0.5;pp;et:G=SOSPECHA 10%#r', '@G Qué raro. Alguien se está comiendo las galletas de la cafetería.'),
  ('pasillo;nite;N=asustado@0.5;pp;et:N=90%#v', 'Y encima de su cabeza viste un número. Su sospecha. Diez por ciento.'),
  ('conserje;nite;N=preocupado@0.5;pm', 'Esa noche dormiste en el cuarto de limpieza, entre trapeadores y cubetas, escuchando sus pasos ir y venir.'),
  ('conserje;nite;N=triste@0.5;pp', '@N Manolo, si me encuentra, dile que yo no me comí las galletas. Bueno, solo las de chocolate.'),
], mus='tension', chip=C('2'), amb='tormenta', seed=5)

# 4 DÍA 3: el dato de Atlanta y la rutina
esc('narr', [
  ('biblio;N=pensando@0.5;pm;nota:Atlanta · enero de 2014 · tormenta de nieve', 'Y esto es real: en enero de dos mil catorce, una tormenta de nieve paralizó la ciudad de Atlanta, en Estados Unidos.'),
  ('biblio;N=sorprendido@0.5;ojos;kw:MILES DE ALUMNOS', 'Las calles quedaron bloqueadas y miles de estudiantes tuvieron que pasar la noche dentro de sus colegios.'),
  ('salon;N=decidido@0.5;pm;et:N=78%#v', 'Así que te organizaste como un profesional. De día leías en la biblioteca. De noche hacías tareas que nadie te había pedido.'),
  ('salon;N=riendo@0.5;pp', '@N Manolo, ¿sabías que el que limpia su propio salón nunca se aburre?'),
  ('salon;N=pensando@0.5;pm;kw:O-SOJI', 'Y no lo decías por decir: en Japón, los estudiantes limpian su propio salón todos los días. Allá se llama o-soji.'),
  ('salon;N=sonrisa@0.5;pp;fx:brillo', 'Así que dejaste el salón de arte brillante. Manolo nunca había estado tan limpio.'),
], mus='magia', chip=C('3'), amb='colegio', seed=6)

# 5 DÍA 4: primera escalada (el apagón y Manolo "contesta")
esc('narr', [
  ('pasillo;nite;N=asustado@0.5;gp;fx:rayo;sh', 'El día cuatro, un rayo cortó la luz de todo el colegio. Los pasillos quedaron completamente negros.'),
  ('comedor;nite;N=llorando@0.5;pp;et:N=50%#d', 'La nevera de la cafetería se apagó. Los yogures se dañaron. Todos. Lloraste como si se hubiera muerto alguien.'),
  ('salon;nite;N=sonrisa@0.4;MQ=normal@0.7;pm;et:N=44%#d', 'Esa noche te quedaste hablando con Manolo hasta las cuatro de la mañana. Le contaste de tu familia, de tus amigos, de tu perro.'),
  ('salon;nite;MQ=normal@0.5;ojos;th:no estás solo', 'Y juras que Manolo te contestó algo: no estás solo.'),
  ('salon;nite;N=enojado@0.5;pp', '@N ¡Claro que estoy solo, Manolo! ¡Tú no cuentas! ¡Ni siquiera tienes orejas de verdad!'),
], mus='triste', chip=C('4'), amb='tormenta', seed=7)

# 6 DÍA 5: segunda escalada (la persecución)
esc('narr', [
  ('pasillo;nite;G=decidido@0.5;low;et:G=SOSPECHA 85%#r', 'Para el día cinco, la sospecha de Don Ramiro iba en ochenta y cinco por ciento. Había puesto trampas de harina en los pasillos.'),
  ('gimnasio;nite;N=riendo@0.5;pm;et:N=35%#d', 'Y tú, aburrido, estabas haciendo carreras en las sillas con ruedas de la sala de profesores.'),
  ('gimnasio;nite;G=enojado@0.5;N=asustado@0.3;gp;kw:¡ALTO!;sh', 'Una luz te iluminó de golpe.'),
  ('gimnasio;nite;G=asustado@0.5;pp', '@G ¡Fuera de aquí, fantasma! ¡Yo no te tengo miedo! ¡Bueno, un poquito!'),
  ('escalera;nite;N=asustado@0.5;gp;tr:latigo', 'Corriste. Tres pisos, el laboratorio de química, la sala de música. Dejaste huellas de harina por todas partes.'),
  ('azotea;nite;N=preocupado@0.5;sil', 'Terminaste en la azotea, mojado, mirando las luces de la ciudad. En algún lugar de ahí estaba tu casa.'),
  ('azotea;nite;N=triste@0.5;pp;et:N=20%#r', 'Y ahí, solo, con frío, te diste cuenta de cuánto extrañabas a tu familia.'),
], mus='tension', chip=C('5'), amb='viento', seed=8)

# 7 DÍA 6: tercera escalada (la ventana)
esc('narr', [
  ('entrada;N=triste@0.5;gp;fx:brillo', 'El día seis paró de llover. Por la reja viste pasar familias con botas de lluvia, ayudándose a limpiar las calles.'),
  ('entrada;N=llorando@0.5;pp;et:N=12%#r', 'Y tú, del otro lado de la reja, con el mismo uniforme de hace una semana.'),
  ('entrada;N=pensando@0.5;pp;th:¿y mi mamá?', 'Viste a una señora con un paraguas amarillo y pensaste en tu mamá. Se te apretó el pecho.'),
  ('biblio;nite;N=decidido@0.4;MQ=normal@0.72;pm;et:N=11%#r', 'Esa noche le dijiste a Manolo que ya era hora. Que al día siguiente te ibas a entregar.'),
  ('biblio;nite;N=riendo@0.5;pp', '@N Pero antes, Manolo, una última noche de campamento en la biblioteca.'),
], mus='triste', chip=C('6'), amb='colegio', seed=9)

# 8 DÍA 7: vuelve el gancho y el giro
esc('narr', [
  ('biblio;nite;N=decidido@0.5;MQ=normal@0.78;gp;et:N=11%#r', 'Y así llegamos al principio. La carpa de mapas. Las galletas. Y la linterna de Don Ramiro en tu cara.'),
  ('biblio;nite;G=asustado@0.5;pp;et:G=MIEDO 100%#d', '@G ¿Entonces no eres un fantasma? Muchacho, llevo una semana sin dormir por tu culpa.'),
  ('biblio;nite;N=sorprendido@0.5;ojos;kw:¿MIEDO?', 'Te quedaste helado. Don Ramiro no te estaba cazando. Te tenía miedo.'),
  ('biblio;nite;G=triste@0.5;pp', '@G Cada noche escuchaba risas en el salón de arte. Pensé que era el maniquí. Por eso le dejaba galletas en la puerta.'),
  ('biblio;nite;N=riendo@0.5;pp;kw:¡LAS GALLETAS!', 'Las galletas que encontrabas cada mañana. No eran de la cafetería. Eran ofrendas para Manolo.'),
  ('entrada;N=sonrisa@0.4;G=sonrisa@0.62;gente;gp;fx:brillo;et:N=60%+#d', 'Esa mañana, cuando abrieron el colegio, saliste por la puerta principal con Don Ramiro a tu lado. Y tu energía empezó a cargar.'),
], mus='romance', chip=C('7'), amb='ciudad', seed=10)

# 9 FINAL: remate del gag + pregunta doble
esc('narr', [
  ('calle;N=riendo@0.5;MQ=normal@0.72;pm;et:N=100%#v', 'Ah, y Don Ramiro todavía le deja galletas a Manolo cada viernes. Por si acaso.'),
  ('calle;N=pensando@0.5;pp;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿dónde dormirías primero en tu colegio? ¿Y cuántos días aguantarías sin que te descubran?'),
  ('calle;N=picaro@0.5;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos.'),
], mus='comedia', amb='ciudad', seed=11)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
