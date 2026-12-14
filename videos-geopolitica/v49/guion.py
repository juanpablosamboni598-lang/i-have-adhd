"""v49 · ¿Qué pasaría si tu CRUSH pudiera escuchar tu CORAZÓN? 💓 — motor v42 (indexV49 = indexV48 con data49).
Escrito el 13 dic 2026 con el análisis de virales (`ANALISIS-VIRALES.md`). Voz: la misma del v48 (Marco narr sola) -> pipeline49.sh.
Lo que cambia contra v45–v48 (reglas del 13 dic en CLAUDE.md):
- Frase 1 = escena en presente que ya está pasando (examen en silencio + latido), sin "Imagina que…".
- Pago de la miniatura a los ~7 s ("¿Eso es tu corazón?"), regla + hoja de ruta con plazo antes de 0:40, y sin volver atrás:
  la historia va lineal de lunes a viernes con cuenta regresiva (FALTAN 4 DÍAS → HOY).
- Lo que está en juego crece a escala: ella → el salón → todo el colegio → la fiesta con micrófonos.
- Mundo: 11 decorados (salón, pasillo, patio, comedor, biblioteca, gimnasio, escalera, azotea, conserje, música, cuarto, fiesta),
  un plano general por escena, objetos y notas, gente de fondo en lugares públicos.
- Siembra y pago: los 4 ruidos de Sofía (cartuchera, estornudo, libros, reguetón) se explican en la fiesta.
- Gancho de parte 2 que vuelve al examen del inicio.
- Efecto `latido` (sfx.py) en cada subida del corazón.
Miniatura (la hace el dueño, con el MISMO dibujo del video): Xeno rojo con las dos manos en el pecho y etiqueta de neón roja
"LATIDOS 200"; Sofía al lado con la mano en la oreja y sonrisa de lado; salón en examen con alumnos volteando al fondo;
etiquetas "TÚ" (azul) y "TU CRUSH" (rosa) con flechas; texto de 2 palabras "¡LO ESCUCHA!". Nada romántico de más: son adolescentes.
Historia de ficción. Datos (verificar antes de publicar; si alguno no se confirma, quitarlo):
- Un corazón en reposo late unas 100.000 veces al día (cuenta: ~70 por minuto × 1.440 minutos = ~100.800).
- Respirar lento baja un poco el pulso (revisión de Russo, Santarelli y O'Rourke, 2017, revista Breathe)."""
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
L = lambda *fr: [[f, 'latido'] for f in fr]   # latidos en esas posiciones (0–1) de la escena

# 0 GANCHO: escena en presente, pago a los ~7 s, regla y plazo antes de 0:40. Sin volver atrás.
esc('susp', [
  ('salon;X=asustado@0.5;gente;gp;fx:examen;et:X=LATIDOS 150#r;kw:¡BUM!;sh', 'Examen de matemáticas. Silencio total. Y tu corazón suena como un tambor.'),
  ('salon;S=sorprendido@0.5;pp', 'Sofía, la chica que te gusta, se voltea.'),
  ('salon;S=sonrisa@0.5;pp;kw:¿TU CORAZÓN?', '@S ¿Eso es tu corazón?'),
  ('neutro;obj:reloj', 'Desde esta mañana, ella puede escucharlo. Cada latido. Y cada vez que la miras, se acelera.'),
  ('salon;T=enojado@0.5;pp;kw:¿UN TAMBOR?', '@T ¿Quién trajo un tambor a mi examen?'),
  ('salon;S=picaro@0.5;pm;kw:¡CRASH!', 'Y justo cuando el profe camina hacia tu puesto, a Sofía se le cae la cartuchera. Fuerte. Muy fuerte.'),
  ('pasillo;X=preocupado@0.5;gente;gp;ui:FALTAN 4 DÍAS', 'Y lo peor: cada día suena más fuerte. Hoy lo oye ella. Mañana, tu salón. El miércoles, todo el colegio. Y el viernes es la fiesta.'),
  ('pasillo;X=asustado@0.5;pp;et:X=LATIDOS 190#r;kw:VIERNES', 'Tienes hasta el viernes para decírselo. O tu corazón se lo va a decir a todo el colegio por ti.'),
], sfx=L(0.0, 0.33, 0.8), mus='tension', amb='silencio', gancho=True, seed=1)

# 1 LUNES: el plan de Mateo + dato 1 + ruido 2 (estornudo)
esc('narr', [
  ('patio;MT=riendo@0.5;gente;gp;th:pizza', 'En el recreo, Mateo, tu mejor amigo, tenía un plan.'),
  ('patio;MT=decidido@0.5;pp', '@MT Fácil. Cuando la veas, piensa en algo aburrido. Yo pienso en pizza fría. Me calma.'),
  ('patio;X=pensando@0.5;pp;th:pizza fría;et:X=LATIDOS 72#v', 'Pizza fría. Pizza fría. Funcionó. Setenta y dos latidos. Normalito.'),
  ('comedor;S=sonrisa@0.5;gente;pm', 'Hasta que Sofía se sentó en tu mesa del comedor.'),
  ('comedor;X=sonrojado@0.5;pp;et:X=LATIDOS 160#r;kw:¡BUM!;sh', 'Ciento sesenta. La pizza fría no sirvió de nada.'),
  ('comedor;S=picaro@0.5;pp', '@S Te late como reguetón.'),
  ('comedor;X=asustado@0.5;pp', '@X Es que corrí. Mucho. Desde mi casa.'),
  ('comedor;S=riendo@0.5;pp', '@S Vives a una cuadra.'),
  ('pasillo;X=preocupado@0.5;pm;nota:100.000 latidos al día|un corazón en reposo', 'Y esto sí es real: un corazón en reposo late unas cien mil veces al día. El tuyo, ese lunes, iba por el doble.'),
  ('comedor;S=sorprendido@0.5;gente;pm;kw:¡ACHÚ!', 'Cuando la señora de la cafetería volteó a ver de dónde salía el ruido, Sofía estornudó. Un estornudo enorme. Rarísimo.'),
], sfx=L(0.36), mus='comedia', amb='colegio', seed=2)

# 2 MARTES: lo oye el salón, Bruno caza al culpable, ruido 3 (los libros)
esc('narr', [
  ('salon;X=preocupado@0.5;gente;gp;ui:FALTAN 3 DÍAS;et:X=LATIDOS 140#d', 'Martes. Ya no lo oía solo ella. Lo oía todo el salón.'),
  ('salon;K=enojado@0.5;pp;kw:¿QUIÉN ES?', '@K ¿Quién tiene un parlante escondido? El que sea, lo voy a encontrar.'),
  ('salon;K=picaro@0.5;pm;ui:SOSPECHOSO 1: XENO', 'Bruno, el grandote que te esconde la mochila desde primero, sacó una libreta e hizo una lista de sospechosos. Tu nombre iba primero.'),
  ('salon;T=normal@0.5;pp;kw:¿PRESENTE?', 'Y cuando el profe llamó a lista, cada vez que decía un nombre cerca del de Sofía, tu corazón contestaba antes que tú.'),
  ('biblio;X=asustado@0.5;gente;gp', 'Te escondiste en la biblioteca. Ahí nadie hace ruido. Error: ahí se oye todo.'),
  ('biblio;X=asustado@0.5;pp;et:X=LATIDOS 150#r;kw:¡BUM!;sh', 'Bum, bum, bum. La bibliotecaria levantó la cabeza. Y Bruno entró por la puerta.'),
  ('biblio;S=decidido@0.5;pp;kw:¡PLAF!', 'Y en ese momento, a Sofía se le cayó una torre de diez libros. Al piso. Todos a la vez.'),
  ('biblio;K=sorprendido@0.5;pp', '@K Ah. Era el ruido de los libros. Qué desperdicio de lista.'),
  ('escalera;X=pensando@0.5;pm;th:¿otra vez ella?', 'La cartuchera. El estornudo. Los libros. Siempre justo a tiempo. Raro, ¿no?'),
], sfx=L(0.42), mus='tension', amb='colegio', seed=3)

# 3 MIÉRCOLES: lo oye todo el colegio (escala masiva) + ruido 4 (reguetón) + re-gancho
esc('susp', [
  ('gimnasio;X=asustado@0.5;gente;gp;ui:FALTAN 2 DÍAS;et:X=LATIDOS 180#r', 'Miércoles. Clase de educación física. Sofía entró al gimnasio con el pelo amarrado. Y tu corazón retumbó en las paredes.'),
  ('gimnasio;T=sorprendido@0.5;pp;kw:¿Y ESA CANCIÓN?', '@T ¿Quién puso esa canción? Tiene buen ritmo.'),
  ('gimnasio;MT=riendo@0.42;K=riendo@0.58;gente;pm;fx:confeti', 'Y pasó lo peor: el colegio entero se puso a bailar al ritmo de tu corazón.'),
  ('escalera;X=preocupado@0.5;pp;fx:chat;chat:#ElCorazónMisterioso|¿quién es?|300 videos', 'En una hora, el chat del colegio ya tenía un nombre para ti: el corazón misterioso. Trescientos videos. Cero pistas. Por ahora.'),
  ('gimnasio;S=picaro@0.5;pp;kw:¡REGUETÓN!', 'Sofía sacó su celular y puso reguetón a todo volumen. Tu corazón quedó tapado. Otra vez justo a tiempo.'),
  ('pasillo;K=enojado@0.5;gente;gp;kw:¡MANO AL PECHO!', '@K ¡Todos, la mano en el pecho! ¡El que tenga el corazón loco es el culpable!'),
  ('pasillo;K=decidido@0.5;pp;ui:SOSPECHOSOS: XENO · MATEO', 'Revisó a medio colegio. Tachó a casi todos. Quedaban dos nombres: tú… y Mateo.'),
  ('pasillo;MT=asustado@0.5;pp;th:pizza', '@MT ¡Yo solo pienso en pizza! ¡Revisa mi corazón! ¡Late lentísimo!'),
  ('pasillo;K=picaro@0.5;pp;ui:SOSPECHOSO: XENO', '@K Es verdad. Late como un caracol. Tú no eres.'),
  ('escalera;X=asustado@0.5;pm;et:X=LATIDOS 185#r', 'Quedaba un solo nombre en la lista de Bruno. El tuyo. Y faltaban dos días.'),
], sfx=L(0.02, 0.5), mus='epico', amb='colegio', seed=4)

# 4 JUEVES: el plan, el peligro de mañana (micrófonos) + dato 2
esc('tension', [
  ('azotea;X=pensando@0.5;gp;ui:FALTA 1 DÍA;et:X=LATIDOS 120#d', 'Jueves. Subiste a la azotea a pensar. Mañana era la fiesta. Y si seguía subiendo, tu corazón se iba a oír hasta en la calle.'),
  ('azotea;X=decidido@0.5;pp;nota:Respirar lento|baja el pulso', 'Probaste algo que sí funciona: respirar lento. Cuatro segundos adentro, cuatro afuera. El pulso baja. Un poquito.'),
  ('conserje;X=asustado@0.42;MT=sorprendido@0.58;pm;kw:MICRÓFONOS', 'Pero en el cuarto del conserje viste algo peor: los parlantes de la fiesta. Y diez micrófonos nuevos. Muy sensibles.'),
  ('conserje;MT=pensando@0.5;pp', '@MT Hermano. Si te acercas a un micrófono, te va a escuchar hasta tu abuela.'),
  ('musica;X=decidido@0.5;pp;kw:PLAN', '@X Entonces mañana me quedo lejos de los micrófonos. Y lejos de Sofía. Lejos de todo.'),
  ('musica;MT=enojado@0.5;pp', '@MT O se lo dices antes. Y ya. Como un valiente.'),
  ('escalera;S=sonrojado@0.5;pp;kw:¿MAÑANA?', 'A la salida, Sofía te alcanzó en la escalera. Te miró. Miró tu pecho. Y dijo bajito:'),
  ('escalera;S=sonrisa@0.5;pp', '@S Xeno… mañana en la fiesta te quiero decir algo.'),
  ('escalera;X=asustado@0.5;pp;et:X=LATIDOS 175#r', 'Y se fue antes de que pudieras contestar. Tu corazón contestó por ti. Fuerte.'),
  ('cuarto;nite;X=preocupado@0.5;pm;th:hola Sofía… no;ui:INTENTO 40;et:X=LATIDOS 95#d', 'Esa noche no dormiste. Ensayaste la frase cuarenta veces frente al espejo. Las cuarenta te salieron peor.'),
], mus='tension', amb='noche', seed=5)

# 5 VIERNES: la fiesta, el micrófono, la confesión y el pago de los 4 ruidos
esc('susp', [
  ('fiesta;X=preocupado@0.5;gente;gp;fx:reflectores;ui:HOY', 'Viernes. La fiesta. Luces, música y tú en la esquina más lejana de todos los parlantes.'),
  ('fiesta;S=sonrisa@0.5;gente;pm', 'Y entonces Sofía cruzó la pista. Directo hacia ti.'),
  ('fiesta;X=asustado@0.5;pp;et:X=LATIDOS 200#r;kw:¡BUM!;sh', 'Doscientos. Y justo en ese segundo, el DJ apagó la música para anunciar a la reina de la fiesta. Silencio total.'),
  ('calle;gente;gp;kw:BUM BUM BUM', 'Los micrófonos lo agarraron. Bum, bum, bum, por todos los parlantes. Se oyó hasta en la calle.'),
  ('fiesta;K=sorprendido@0.5;pp;kw:¡ES XENO!', '@K ¡Es él! ¡El corazón misterioso es Xeno!'),
  ('fiesta;X=decidido@0.5;low;kw:SÍ, SOY YO', 'Todo el colegio te miró. Podías correr. Pero agarraste el micrófono.'),
  ('cocina;M=sorprendido@0.5;pp;obj:celu', 'En tu casa, tu mamá veía la transmisión del colegio. Con palomitas.'),
  ('fiesta;X=sonrojado@0.5;pp', '@X Sí. Soy yo. Late así desde el lunes. Y late así por Sofía.'),
  ('fiesta;S=sonrojado@0.5;pp;kw:¿SABES POR QUÉ?', '@S ¿Sabes por qué se me cayó la cartuchera? ¿Y el estornudo? ¿Y los diez libros? ¿Y el reguetón?'),
  ('fiesta;S=sonrisa@0.5;pp', '@S Te escucho desde el lunes. Y cada vez que alguien iba a descubrirte, hacía ruido para taparte.'),
  ('fiesta;X=sorprendido@0.36;S=sonrojado@0.64;pm;fx:confeti', '@S Yo también, Xeno. Desde primero.'),
], sfx=L(0.3), mus='epico', amb='silencio', seed=6)

# 6 CIERRE + gancho de parte 2 (vuelve al examen del inicio) + pregunta doble
esc('narr', [
  ('calle;MT=riendo@0.5;gente;pp;th:pizza', '@MT ¿Ya puedo dejar de pensar en pizza fría?'),
  ('patio;X=riendo@0.42;S=sonrisa@0.58;gente;gp;et:X=LATIDOS 80#v', 'Esa noche tu corazón por fin bajó. Ochenta. Tranquilo. Y Bruno, para que sepas, rompió su lista de sospechosos y la tiró a la basura.'),
  ('salon;X=sorprendido@0.5;gente;gp;fx:examen;kw:¡BUM!', 'El lunes siguiente: examen de matemáticas. Silencio total. Y otra vez: bum, bum, bum.'),
  ('salon;S=sonrojado@0.5;pp;et:S=LATIDOS 160#r;kw:¿PARTE 2?', 'Pero esta vez no era tu corazón. Era el de ella. Y el único que podía escucharlo eras tú.'),
  ('patio;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿Y TÚ?', 'Y tú: si tu crush pudiera escuchar tu corazón, ¿qué le dirías hoy? ¿Y te gustaría escuchar el suyo? Te leo en los comentarios.'),
], sfx=L(0.4), mus='suave', amb='colegio', seed=7)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
