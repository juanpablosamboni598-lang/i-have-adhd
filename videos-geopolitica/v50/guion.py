"""v50 · ¿Qué pasaría si tu CRUSH sintiera TODO lo que TÚ sientes? 😳 — motor v42 (indexV50 = indexV49 con data50).
Tema elegido el 15 dic 2026 con NexLev (youtube_search, último mes): "tu crush siente todo lo que tú sientes" es el formato
más visto del mes en español (1,1 M y 388 mil vistas en dos canales distintos). Se copia solo la mecánica; historia propia.
Reglas del 13 dic (CLAUDE.md):
- Frase 1 = escena en presente (te pegas el pie y grita ella). Pago de la miniatura a los ~5 s. Sin volver atrás.
- Regla + hoja de ruta con plazo antes de 0:40: el viernes ella canta sola en el festival; si tú te pones nervioso, se congela.
- Escala: ella → el salón → el chat de todo el colegio → el festival frente a todos.
- 15 decorados; 5 en el primer minuto; máx. 5 planos seguidos por decorado; un `gp` por escena; objetos y notas.
- Siembra y pago: las 37 baldosas (calma), La Diabla de Mateo (no sentir nada) y las 3 sensaciones sin causa
  (mariposas, frío, alegría) que en el clímax resultan ser de Sofía.
- Giro: desde el lunes ella también lo siente a él. Parte 2: el poder pasó a Mateo y Bruno.
Miniatura (si el dueño no manda una: render THUMB50): mismo dibujo del video. Xeno a la izquierda agarrándose el pie
con cara de dolor; Sofía a la derecha gritando con la mano en el mismo pie; etiqueta neón magenta "SIENTE 100%";
etiquetas "TÚ" y "TU CRUSH"; texto de 2 palabras "¡SU PIE!". Nada romántico de más: son adolescentes.
Historia de ficción. Datos (verificados):
- Hatfield, Cacioppo y Rapson (1993), "Emotional Contagion", Current Directions in Psychological Science 2(3):
  tendemos a imitar sin darnos cuenta las caras, la voz y la postura de otros, y a contagiarnos su ánimo.
- Singer et al. (2004), "Empathy for pain involves the affective but not sensory components of pain", Science 303:
  cuando una persona sabía que su pareja recibía un pequeño choque doloroso, se activaban en su cerebro zonas del dolor."""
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


# 0 GANCHO: escena en presente, pago a los ~5 s, regla y plazo antes de 0:40. Sin volver atrás.
esc('susp', [
  ('salon;X=asustado@0.5;gente;gp;kw:¡AY!;sh', 'Clase de historia. Te pegas el dedo chiquito del pie contra la mesa. Y no gritas tú.'),
  ('salon;S=sorprendido@0.5;pp;kw:¡MI PIE!', '@S ¡Ay! ¡Mi pie!'),
  ('salon;S=enojado@0.5;pm;et:S=SIENTE 100%#m', 'Sofía, la chica que te gusta, está a cinco mesas. Y se agarra el pie. El mismo pie.'),
  ('neutro;obj:reloj', 'Desde esta mañana, todo lo que tú sientes, ella lo siente. El dolor, el frío, los nervios. Todo.'),
  ('salon;T=sorprendido@0.5;pp', '@T Señorita, ¿está bien? Nadie la tocó.'),
  ('salon;X=preocupado@0.5;pp;th:¿todo… todo?', 'Todo. Incluso lo que sientes cuando la miras. Y ella todavía no sabe de dónde viene.'),
  ('pasillo;X=asustado@0.5;gente;gp;ui:FALTAN 4 DÍAS', 'Y lo peor: el viernes Sofía canta sola en el festival, frente a todo el colegio. Si tú te pones nervioso, ella se congela.'),
  ('pasillo;X=decidido@0.5;pp;kw:VIERNES', 'Tienes cuatro días para aprender a no sentir nada. O para que ella descubra que eres tú.'),
], mus='tension', amb='silencio', gancho=True, seed=1)

# 1 LUNES: La Diabla + las 37 baldosas + dato 1 + sensación 1 (mariposas)
esc('narr', [
  ('patio;MT=riendo@0.5;gente;gp;th:salsa', 'En el recreo, Mateo, tu mejor amigo, sacó su arma secreta: una salsa picante llamada La Diabla.'),
  ('patio;MT=picaro@0.5;pp', '@MT Una gota y no sientes la lengua en una semana. Ni los nervios.'),
  ('patio;X=pensando@0.5;pp;nota:Contar baldosas|37 en el techo', 'No le hiciste caso. Tú tenías otro truco: contar las baldosas del techo. Treinta y siete. Siempre te calma.'),
  ('comedor;S=sonrisa@0.5;gente;pm', 'Hasta que Sofía pasó junto a tu mesa del comedor y te dijo hola.'),
  ('comedor;X=sonrojado@0.5;pp;et:X=NERVIOS 90%#r;kw:¡ZAS!', 'Noventa por ciento de nervios. Y en la fila, a Sofía se le cayó la bandeja.'),
  ('comedor;S=sorprendido@0.5;pp', '@S ¿Por qué me tiemblan las manos? ¡Si solo es arroz!'),
  ('comedor;MT=riendo@0.5;pp;kw:LA DIABLA', '@MT Te dije. Una gota de La Diabla. Última oferta.'),
  ('pasillo;X=preocupado@0.5;gente;pm;nota:Contagio emocional|Hatfield, 1993', 'Y esto es real: en mil novecientos noventa y tres, la psicóloga Elaine Hatfield y su equipo describieron el contagio emocional: imitamos sin darnos cuenta la cara y el ánimo de quien tenemos cerca.'),
  ('biblio;X=sorprendido@0.5;gente;pm;th:¿y esto?', 'Esa tarde, en la biblioteca, sentiste de golpe mariposas en el estómago. Sin razón. No estabas mirando a nadie. Raro.'),
], mus='comedia', amb='colegio', seed=2)

# 2 MARTES: el pelotazo de Bruno + sensación 2 (frío)
esc('tension', [
  ('gimnasio;X=asustado@0.5;gente;gp;ui:FALTAN 3 DÍAS', 'Martes. Educación física. Quemados. Y Bruno, el grandote que te esconde la mochila desde primero, tenía la pelota.'),
  ('gimnasio;K=picaro@0.5;pp;kw:¡TE TOCA!', '@K Xeno. Te toca.'),
  ('gimnasio;X=asustado@0.5;pp;sh;kw:¡PUM!', 'Pum. En la cara.'),
  ('musica;S=enojado@0.5;pm;kw:¡AU!', 'Al otro lado del colegio, en el ensayo del festival, Sofía soltó el micrófono y se agarró la nariz.'),
  ('musica;T=sorprendido@0.5;pp', '@T ¿Otra vez el pie, señorita?'),
  ('musica;S=pensando@0.5;pp;th:¿un pelotazo?', '@S No, profe. Ahora la nariz. Como si me hubieran pegado un pelotazo.'),
  ('escalera;X=pensando@0.5;pm;obj:puerta;et:X=NERVIOS 60%#d', 'Entendiste algo: si te cuidabas tú, la cuidabas a ella. Así que esquivaste cada pelota. Cada puerta. Cada escalón.'),
  ('escalera;X=sorprendido@0.5;pp;th:¿frío?', 'Y esa tarde, en la escalera, sentiste un frío enorme por dentro. Como tristeza. Pero tú estabas bien. Raro otra vez.'),
], mus='tension', amb='colegio', seed=3)

# 3 MIÉRCOLES: lo sabe todo el colegio, Bruno sospecha, dato 2, ensayo + sensación 3 (alegría)
esc('susp', [
  ('salon;X=preocupado@0.5;gente;gp;ui:FALTAN 2 DÍAS;fx:chat;chat:#SofíaEmbrujada|¿qué le pasa?|200 videos', 'Miércoles. En el chat del colegio ya decían que Sofía estaba embrujada. Doscientos videos de ella gritando sin razón.'),
  ('salon;K=decidido@0.5;pp;kw:¡LO DESCUBRÍ!', '@K Ya entendí. Cada vez que a Xeno le pasa algo, ella grita. Lo voy a probar.'),
  ('comedor;K=picaro@0.5;gente;pm;obj:pastel', 'Y en pleno almuerzo, Bruno te metió un helado por la espalda.'),
  ('comedor;X=asustado@0.5;pp;sh;kw:¡FRÍO!', 'Frío, frío, frío. Y tuviste que aguantarlo sin moverte. Con cara de nada.'),
  ('comedor;S=sorprendido@0.5;pp;th:¿helado?', 'Sofía tembló un segundo. Solo uno. Bruno no vio nada.'),
  ('comedor;MT=riendo@0.5;pp;th:salsa', '@MT Hermano, eso fue heroico. Asqueroso, pero heroico.'),
  ('comedor;K=enojado@0.5;pp', '@K Qué raro. Juraría que ibas a gritar. Mañana pruebo con algo peor.'),
  ('patio;X=pensando@0.5;gente;gp;nota:Empatía y dolor|Singer, 2004 · Science', 'Y esto también es real: en dos mil cuatro, la neurocientífica Tania Singer vio que, cuando una persona sabía que su pareja recibía un pequeño choque doloroso, en su cerebro se encendían zonas ligadas al dolor.'),
  ('biblio;X=sonrojado@0.5;pp;et:X=NERVIOS 20%#v', 'Esa tarde ayudaste a Sofía con su ensayo. Contaste baldosas. Treinta y siete. Nervios al veinte. Ella cantó perfecto.'),
  ('biblio;S=sonrisa@0.5;pp', '@S Qué raro. Contigo cerca me siento tranquila.'),
  ('biblio;X=sorprendido@0.5;pp;th:¿alegría?', 'Y en ese momento sentiste una alegría enorme que no era tuya. Raro. Muy raro.'),
], mus='epico', amb='colegio', seed=4)

# 4 JUEVES: el plan, el peligro (primera fila) y la salsa al bolsillo
esc('tension', [
  ('azotea;X=pensando@0.5;gp;ui:FALTA 1 DÍA', 'Jueves. Subiste a la azotea a pensar. Mañana cantaba ella. Y tú te ibas a morir de nervios.'),
  ('azotea;MT=decidido@0.5;pp', '@MT Plan A: no vas. Te quedas en tu casa. Lejos.'),
  ('azotea;X=decidido@0.5;pp;kw:NO', '@X No. Quiero verla. Pero no voy a sentir nada. Nada.'),
  ('conserje;X=sorprendido@0.42;MT=asustado@0.58;pm;kw:¡PRIMERA FILA!', 'Y en el cuarto del conserje viste la lista de asientos del festival. Tu nombre, en primera fila. Justo frente a ella.'),
  ('conserje;MT=picaro@0.5;pp;th:salsa', '@MT Plan B: La Diabla. Una gota y te quedas sin sentir nada por una hora.'),
  ('cuarto;nite;X=preocupado@0.5;pm;et:X=NERVIOS 95%#r', 'Esa noche no dormiste. Ensayaste la cara de no sentir nada. Te salió cara de susto.'),
  ('cuarto;nite;M=sorprendido@0.5;pp', '@M Mijo, ¿por qué haces muecas a las tres de la mañana?'),
  ('cocina;X=decidido@0.5;pp;obj:reloj', 'A las siete, en la cocina, guardaste la salsa de Mateo en el bolsillo. Por si acaso.'),
], mus='tension', amb='noche', seed=5)

# 5 VIERNES: el festival, la congelada, las 37 baldosas y el giro
esc('susp', [
  ('fiesta;X=preocupado@0.5;gente;gp;fx:reflectores;ui:HOY', 'Viernes. El festival. Luces, todo el colegio y tú en primera fila.'),
  ('fiesta;S=sonrisa@0.5;gente;pm', 'Sofía subió al escenario. Te miró. Y te sonrió.'),
  ('fiesta;X=asustado@0.5;pp;et:X=NERVIOS 100%#r;kw:¡BUM!;sh', 'Cien por ciento. Y arriba, Sofía se quedó congelada. Muda. Con el micrófono en la mano.'),
  ('fiesta;K=riendo@0.5;pp;kw:¡SE CONGELÓ!', '@K ¡Se congeló! ¡Graben, graben!'),
  ('fiesta;MT=asustado@0.5;pp', '@MT ¡Hermano, respira! ¡Se está poniendo morada!'),
  ('cocina;M=preocupado@0.5;pp;obj:celu', 'En tu casa, tu mamá veía la transmisión del colegio. Con palomitas. Y gritó: respira, mijo.'),
  ('fiesta;X=decidido@0.5;low;th:La Diabla', 'Sacaste La Diabla. Una gota y dejabas de sentir. Pero también dejarías de sentirla a ella.'),
  ('fiesta;X=decidido@0.5;pp;kw:37', 'Así que guardaste la salsa, miraste al techo y contaste. Una. Dos. Diez. Treinta y siete baldosas.'),
  ('fiesta;X=sonrisa@0.5;pp;et:X=NERVIOS 10%#v', 'Diez por ciento. Respiraste. Y la miraste sin miedo.'),
  ('fiesta;S=decidido@0.5;pm;fx:brillo', 'Y Sofía cantó. Todo el colegio se quedó callado.'),
  ('calle;gente;gp', 'Se oyó hasta en la calle. La gente se paró a escuchar.'),
  ('fiesta;S=sonrojado@0.5;pp;kw:¿SABES QUÉ?', '@S Xeno… las mariposas de la biblioteca. El frío de la escalera. La alegría del miércoles. ¿Sabes de quién eran?'),
  ('fiesta;S=sonrisa@0.5;pp', '@S Eran mías. Desde el lunes yo también te siento. Y eso que sentiste… es lo que siento cuando te veo.'),
  ('fiesta;X=sorprendido@0.36;S=sonrojado@0.64;pm;fx:confeti', 'Nervios: cero. Por primera vez en toda la semana, los dos sintieron exactamente lo mismo.'),
], mus='epico', amb='silencio', seed=6)

# 6 CIERRE + gancho de parte 2 + pregunta doble
esc('narr', [
  ('patio;MT=riendo@0.5;gente;pp;th:salsa', '@MT ¿Entonces me devuelves La Diabla? Hay que celebrar.'),
  ('patio;MT=llorando@0.5;pp;kw:¡AAAH!', 'Se echó una gota entera. Lloró media hora.'),
  ('pasillo;X=riendo@0.42;S=sonrisa@0.58;gente;gp', 'El lunes siguiente llegaste al colegio con Sofía. Tranquilo. Normal. Feliz. Sin gritos, sin pelotazos, sin helados.'),
  ('pasillo;MT=sorprendido@0.5;pp;kw:¡AY!', 'Hasta que Mateo se pegó el pie contra un casillero.'),
  ('pasillo;K=sorprendido@0.5;pp;kw:¿PARTE 2?', '@K ¡Ay! ¡Mi pie! ¿Por qué me duele a mí?'),
  ('patio;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿Y TÚ?', 'Y tú: si tu crush pudiera sentir todo lo que sientes, ¿qué sentirías a propósito? ¿Y qué esconderías? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=7)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
