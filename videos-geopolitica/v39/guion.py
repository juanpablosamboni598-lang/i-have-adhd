"""v39 · ¿Qué pasaría si CAMBIARAS DE CUERPO con tu crush por 24 horas? — motor index39 (= index38 + fx:cambio).
Basado en métricas (vidIQ 25 nov–2 dic): vista media ~60 s (15–25 %), 0 comentarios. Por eso:
- gancho sin contexto: premisa + conflicto + pregunta abierta en los primeros 15 s;
- VOCES DISTINTAS: el narrador (Marco) cuenta en segunda persona y cada personaje habla con su propia voz
  (voces sintéticas de stock de edge-tts, no son clones de nadie). Regla del cambio: la voz sale del CUERPO que habla;
- 3 escaladas (incómodo → la vida de ella → el secreto) y un final que usa el truco de las voces;
- pregunta abierta desde el segundo 10 (¿leerá ella el chat?) que se responde al final; CTA con pregunta fácil.
Historia de ficción. Dato real: efecto foco (spotlight effect), Gilovich, Medvec y Savitsky, 2000 (camiseta vergonzosa:
los que la llevaban creían que cerca de la mitad la notaría; la notó más o menos uno de cada cuatro).
Diálogo: '@K ' = lo dice el personaje K; '@K/M ' = voz del cuerpo K, pero habla la mente M (cuerpos cambiados) (X, S, MT, M, T, SM = mamá de Sofía, fuera de cuadro)."""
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
        elif 'fx:brillo' in v or 'fx:confeti' in v: fx.append([round(fr + 0.02, 3), 'brillo'])
        elif 'obj:' in v or 'nota:' in v or 'ui:' in v: fx.append([round(fr + 0.02, 3), 'pop'])
        elif ';ojos' in v or ';sil' in v: fx.append([round(fr, 3), 'whoosh_largo'])
        acc += n
    pp = {'esc': None, 'med': None, 'flash': False, 'chip': chip, 'seed': seed}; pp.update(p)
    E.append({'tipo': 'planos', 'titulo': '', 'voz': voz, 'texto': ' '.join(f for _, f, _ in pl), 'amb': amb,
              'planos': [dict({'v': a, 'f': f}, **({'dice': d.split('/')[0], 'mente': d.split('/')[-1]} if d else {})) for a, f, d in pl], 'p': pp, 'sfx': fx})
C = lambda n: ['VUELVES EN', n, 'A TU CUERPO']

# 0 GANCHO: premisa + conflicto + pregunta abierta, sin contexto
esc('susp', [
  ('cuarto;S=asustado@0.5;pm;sh;fx:cambio;kw:¡ERES ELLA!', 'Te despertaste, te miraste al espejo… y eras Sofía. Tu crush.'),
  ('cuarto;S=sorprendido@0.5;pp', '@S/X ¿Qué? ¿Esta es mi voz?'),
  ('calle;X=picaro@0.5;pm;th:tu celular…', 'Y al otro lado de la ciudad, Sofía se despertó en tu cuerpo. Con tu celular en la mano.'),
  ('neutro;obj:celu;kw:40 MENSAJES', 'Ese celular tiene un chat con cuarenta mensajes sobre ella.'),
  ('cuarto;S=preocupado@0.5;ojos', 'Tienes veinticuatro horas para volver a tu cuerpo. Antes de que ella lo lea.'),
], mus='epico', chip=C('24 h'), sfx=[[0.0, 'impacto']], amb='silencio', gancho=True, seed=1)

# 1 INTRO: título + 3 adelantos
esc('narr', [
  ('tit', 'Esto es lo que pasaría si cambiaras de cuerpo con tu crush durante veinticuatro horas.'),
  ('salon;S=asustado@0.5;gente;pp;tr:flash', 'Una exposición que no sabías hacer.'),
  ('pasillo;X=enojado@0.5;gente;pm;tr:flash', 'Un mejor amigo que habló de más.'),
  ('azotea;nite;S=sonrojado@0.5;ojos;tr:flash', 'Y una frase que solo podía decir con su propia voz.'),
], mus='tension', amb='silencio', seed=2, titulo=['¿QUÉ PASARÍA SI', 'CAMBIARAS DE CUERPO', 'CON TU CRUSH?'], titLugar='patio', titChars=[['X', 'sorprendido', 0.14], ['S', 'sorprendido', 0.86]])

# 2 LA LLAMADA: reglas
esc('narr', [
  ('cuarto;S=pensando@0.5;pp;th:¿me estoy llamando?', 'El celular de Sofía sonó. En la pantalla decía: Xeno. Te estabas llamando a ti mismo.'),
  ('cuarto;X=enojado@0.5;pp', '@X/S ¡Xeno! Soy yo, Sofía. Estoy en tu cuerpo. Y tu cuarto huele a medias.'),
  ('cuarto;S=sonrojado@0.5;pp', '@S/X Perdón, perdón. Yo tampoco sé qué pasó.'),
  ('cuarto;X=decidido@0.5;pm;ui:REGLAS', '@X/S Regla uno: nadie se puede enterar. Regla dos: no toques mi celular. Y regla tres: tú tampoco abres el mío.'),
  ('cuarto;S=preocupado@0.5;ojos;th:el chat…', 'Le dijiste que sí. Pero no le dijiste que en tu celular había un chat con Mateo… lleno de mensajes sobre ella.'),
  ('cocina;S=sorprendido@0.5;pm', '@SM ¡Sofi, el desayuno! ¡Se te hace tarde!'),
  ('cocina;S=riendo@0.5;pp;kw:¡SOFI!', 'Era la mamá de Sofía. Bajaste las escaleras, te sentaste y respondiste con la voz de ella. Nadie notó nada.'),
  ('cocina;M=sorprendido@0.62;X=sonrisa@0.32;gp', 'Mientras tanto, en tu casa, Sofía tendió tu cama y lavó su plato.'),
  ('cocina;M=sorprendido@0.5;pp', '@M Mijo… ¿te sientes bien? ¿Desde cuándo tiendes la cama?'),
], mus='comedia', chip=C('22 h'), amb='cuarto', seed=3)

# 3 ESCALADA 1: el colegio y la exposición
esc('narr', [
  ('entrada;S=asustado@0.5;gente;pm', 'En el colegio, todo el mundo saludaba a Sofía. Y tú no te sabías ni la mitad de los nombres.'),
  ('pasillo;MT=riendo@0.66;X=sonrisa@0.34;gp', 'Y en tu cuerpo, Sofía era amable con todos. Hasta le dio las gracias al conserje.'),
  ('pasillo;MT=sorprendido@0.5;pp', '@MT Hermano, ¿por qué hablas tan bonito hoy? Me estás asustando.'),
  ('salon;T=normal@0.66;S=asustado@0.34;gente;gp', '@T Señorita Sofía. Su exposición sobre los volcanes. Adelante.'),
  ('salon;S=asustado@0.5;ojos;kw:¿VOLCANES?', 'No tenías ni idea de volcanes. Toda la clase te miraba.'),
  ('salon;X=decidido@0.5;pp;th:yo te digo', 'Desde la última fila, Sofía, en tu cuerpo, te soplaba cada palabra.'),
  ('salon;X=sorprendido@0.5;pp', '@X/S Magma… presión… erupción…'),
  ('salon;S=decidido@0.5;pp', 'Y tú repetías todo con su voz. Te salió perfecto.'),
  ('salon;T=sonrisa@0.5;pm;ui:5.0', '@T Excelente, Sofía. Como siempre.'),
  ('salon;S=pensando@0.5;pp;th:¿como siempre?', 'Como siempre. Ella hacía eso todos los días. Y nunca te habías dado cuenta.'),
], mus='comedia', chip=C('19 h'), amb='colegio', seed=4)

# 3b VOLEIBOL: el cuerpo de ella sabe cosas que tú no
esc('narr', [
  ('gimnasio;S=asustado@0.5;gente;pm;kw:¡CAPITANA!', 'Después vino educación física. Y resulta que Sofía era la capitana del equipo de voleibol.'),
  ('gimnasio;S=asustado@0.5;pp;th:¿cómo se saca?', 'Te pasaron el balón para sacar. Tú nunca habías jugado voleibol en tu vida.'),
  ('gimnasio;X=decidido@0.5;pm', '@X/S ¡Con la muñeca! ¡Mira el balón, no a la gente!'),
  ('gimnasio;MT=sorprendido@0.5;pp', '@MT ¿Desde cuándo tú sabes de voleibol, hermano?'),
  ('gimnasio;S=decidido@0.5;ojos;sh', 'Cerraste los ojos y golpeaste. Y el cuerpo de Sofía hizo el resto, como si se acordara solo.'),
  ('gimnasio;S=riendo@0.5;gente;pp;fx:confeti;kw:¡PUNTO!', '¡Punto directo! Todo el equipo te abrazó. Y desde la banca, tu propio cuerpo te aplaudía como loco.'),
  ('gimnasio;X=riendo@0.5;pp', 'Por un segundo se te olvidó que estaban en el cuerpo equivocado. Solo eran dos personas ganando juntas.'),
], mus='fiesta', chip=C('18 h'), amb='colegio', seed=3)

# 4 ESCALADA 2: la vida de ella (y el dato real)
esc('narr', [
  ('comedor;S=preocupado@0.5;gente;pm;obj:celu', 'En el recreo, el celular de Sofía vibró sin parar. Mensajes, tareas, favores. Todo el mundo le pedía algo.'),
  ('comedor;S=pensando@0.5;pp;th:¿y si se burlan?', 'Y en su cabeza había una vocecita que ahora también era tuya: ¿y si dije algo raro? ¿Y si todos lo notaron?'),
  ('comedor;S=triste@0.5;pp', 'Esa vocecita no se callaba nunca. Ser popular, desde adentro, era agotador.'),
  ('neutro;nota:Efecto foco|Gilovich, Medvec y Savitsky, 2000|Creemos que todos nos miran.|Casi nadie lo nota.', 'Y eso tiene nombre. En el año dos mil, unos psicólogos pusieron a estudiantes a entrar a un salón con una camiseta vergonzosa.'),
  ('neutro;S=sorprendido@0.5;pp', 'Ellos creían que cerca de la mitad del salón la iba a notar. En realidad, la notó más o menos uno de cada cuatro.'),
  ('comedor;S=sonrisa@0.5;pp;th:nadie lo notó', 'Se llama efecto foco. Creemos que todos nos miran. Casi nadie lo nota.'),
  ('comedor;S=decidido@0.5;pm', 'Así que hiciste algo que Sofía nunca hacía: dijiste que no. A todos los favores.'),
  ('comedor;S=riendo@0.5;pp;fx:brillo', 'Y no pasó nada. Nadie se enojó. Por primera vez en todo el día, el cuerpo de Sofía se sintió ligero.'),
], mus='suave', chip=C('17 h'), amb='colegio', seed=1)

# 5 ESCALADA 3: Mateo habla de más
esc('narr', [
  ('pasillo;MT=picaro@0.66;X=normal@0.34;gp', 'Pero en el otro pasillo, Mateo acorraló a tu cuerpo. Con Sofía adentro.'),
  ('pasillo;MT=picaro@0.5;pp', '@MT Bueno, ¿y qué? ¿Hoy sí le vas a decir a Sofía lo que me escribiste anoche?'),
  ('pasillo;X=sorprendido@0.5;pp', '@X/S ¿Qué te escribí anoche?'),
  ('pasillo;MT=riendo@0.5;pp;obj:celu', '@MT Mira, aquí está. Cuarenta mensajes, hermano. Cuarenta.'),
  ('pasillo;X=sonrojado@0.5;ojos;kw:LO LEYÓ', 'Y Sofía lo leyó todo. Con tus ojos.'),
  ('pasillo;S=asustado@0.5;sil;sh', 'Desde ese momento, ella dejó de hablarte.'),
  ('patio;S=triste@0.5;pm;th:no contesta', 'Le escribiste diez veces. No contestó ninguna.'),
  ('patio;S=triste@0.5;pp', 'Toda la tarde, tu propio cuerpo te evitó por el colegio.'),
  ('biblio;S=pensando@0.5;pp;obj:celu', 'Y en la mano tenías su celular. Desbloqueado. Con todos sus chats.'),
  ('biblio;S=decidido@0.5;ojos;kw:NO LO ABRISTE', 'Podías leer lo que ella pensaba de ti. Bastaba con un toque. Y no lo hiciste.'),
], mus='triste', chip=C('9 h'), amb='colegio', seed=2)

# 5b LA CENA: la mamá de Sofía
esc('narr', [
  ('cocina;nite;S=pensando@0.5;pm', 'Esa noche cenaste en la casa de Sofía. Su mamá te miraba raro.'),
  ('cocina;nite;S=sorprendido@0.5;pp', '@SM Sofi, hoy te noto distinta. Más tranquila. Ni siquiera has mirado el celular.'),
  ('cocina;nite;S=sonrisa@0.5;pp', '@S/X Es que hoy aprendí a decir que no.'),
  ('cocina;nite;S=sorprendido@0.5;ojos', '@SM ¿Y ya hablaste con el niño de la gorra? Ese que te hace reír tanto.'),
  ('cocina;nite;S=sonrojado@0.5;ojos;kw:¿LA GORRA?', 'El niño de la gorra. Tú eras el único del salón que usaba gorra.'),
  ('calle;nite;S=decidido@0.5;pm;th:¡faltan 20 min!', 'Faltaban veinte minutos para la medianoche. Saliste corriendo.'),
], mus='tension', chip=C('20 min'), amb='noche', seed=2)

# 6 FINAL: medianoche en la azotea
esc('narr', [
  ('azotea;nite;X=triste@0.66;S=preocupado@0.34;gp', 'A las once y cincuenta de la noche, la encontraste en la azotea del colegio. Tu cuerpo, sentado, mirando la ciudad.'),
  ('azotea;nite;X=triste@0.5;pp', '@X/S Leí el chat. Mateo me lo mostró.'),
  ('azotea;nite;S=sonrojado@0.5;pp', '@S/X Ya sé. Perdón. No era así como quería que lo supieras.'),
  ('azotea;nite;X=pensando@0.5;pp', '@X/S ¿Y tú abriste el mío?'),
  ('azotea;nite;S=decidido@0.5;pp', '@S/X No. Eran tus cosas.'),
  ('azotea;nite;X=sonrisa@0.5;pp;th:lo sabía', 'Sofía sonrió. Con tu cara. Fue rarísimo.'),
  ('azotea;nite;X=sonrojado@0.5;ojos', '@X/S Pues si lo hubieras abierto, habrías visto un chat con mi mejor amiga. Lleva cuarenta y tres mensajes. Sobre ti.'),
  ('azotea;nite;S=sorprendido@0.5;ojos;kw:43', 'Cuarenta y tres. Tres más que tú.'),
  ('azotea;nite;X=sonrisa@0.36;S=sonrisa@0.64;sil;fx:cambio', 'Y en ese momento sonaron las doce. Un mareo. Un destello. Y volviste a tu cuerpo.'),
  ('azotea;nite;S=sonrojado@0.5;pp', 'Ella se tocó la cara, la suya, y respiró hondo.'),
  ('azotea;nite;S=sonrisa@0.5;ojos', '@S Quería decírtelo con mi voz. Tú también me gustas.'),
  ('azotea;nite;X=riendo@0.36;S=riendo@0.64;ots0;fx:confeti', 'Y esta vez, la voz que te contestó era la tuya.'),
  ('azotea;nite;X=sonrojado@0.5;pp', '@X Desde séptimo.'),
], mus='romance', chip=C('0 min'), amb='noche', seed=4)

# 7 CIERRE + PREGUNTA
esc('narr', [
  ('pasillo;MT=sorprendido@0.6;X=sonrisa@0.32;gp', 'Al día siguiente, Mateo los vio llegar juntos. Y por primera vez en su vida, se quedó sin palabras.'),
  ('cocina;M=sonrisa@0.6;X=sonrisa@0.32;gp', '@M Mijo, ya no tendiste la cama.'),
  ('cocina;X=riendo@0.5;pp', 'Todo había vuelto a la normalidad. Bueno, casi todo.'),
  ('patio;X=pensando@0.36;S=sonrisa@0.64;pm;ui:¿CON QUIÉN?', 'Y tú: si cambiaras de cuerpo con alguien por un día, ¿con quién sería? ¿Y qué es lo primero que harías? Te leo en los comentarios.'),
], mus='suave', amb='colegio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
