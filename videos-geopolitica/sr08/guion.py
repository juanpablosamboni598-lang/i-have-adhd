"""sr08 · Diluvio: 30 días ATRAPADO en tu edificio 🌧️ — motor index50 (= index49 + efecto `fx:inunda` y miniatura THUMBSR08).
Escrito el 18 dic 2026 por la tarea diaria (no había guion listo). Tema sin gastar NexLev: los virales de la búsqueda del 17 dic
("How to Survive When It Rains for 1 Year", 770 mil vistas, canal de 4 mil subs; "Fog Apocalypse" 264–359 mil) y la lista de
`referencias/sin-resolver.md` (lugar concreto + duración + diario por días). Solo la mecánica; historia y personajes propios:
Nico (N, eres tú, vives en el tercer piso), Don Ramiro (G, el portero del edificio) y Manolo (MQ, el maniquí de la sastrería del 1.er piso).
Reglas del 13 dic: frase 1 = la amenaza en presente; lineal con el chip DÍA N DE 30; "Día uno" hacia el 0:45; 4+ decorados en el
primer minuto; máx. 5 planos seguidos por decorado; un gp por escena; final en suspenso (el del bote es el hermano gemelo de Don Ramiro).
Números en pantalla: AGUA POTABLE en litros, COMIDA en días, AGUA: PISO N (el nivel) y la CONFIANZA de Don Ramiro.
Siembra → paga: la soga (día 4 → día 14), Manolo que flota (día 1 salvavidas → balsa el día 9), la radio (día 18 → día 30).
`fx:inunda`: agua café que cubre la parte baja del cuadro con oleaje y cosas flotando. Nada de ahogados ni cuerpos.
Miniatura THUMBSR08: el edificio medio hundido bajo la lluvia, un carro flotando, Nico grande asustado con AGUA: PISO 3;
"30 DÍAS" grande y píldora roja "DILUVIO".
Datos (verificados; lo incierto va como "estimado"):
- 15 cm de agua en movimiento pueden tumbar a una persona y 30 cm pueden arrastrar un carro (Servicio Meteorológico Nacional
  de EE. UU., campaña "Turn Around Don't Drown").
- Mawsynram (India), el lugar más lluvioso registrado: unos 11.870 mm de lluvia al año en promedio (Guinness; estimado).
- Apoyo: unos 2 litros de agua al día para tomar (estimado); hervir el agua 1 minuto la hace segura (CDC).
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
  ('calle;N=asustado@0.5;gp;fx:lluvia;kw:¡EL RÍO!;sh', 'Llueve tan fuerte que no ves la esquina. Y el río del barrio acaba de salirse. El agua café ya tapa las llantas de los carros.'),
  ('conserje;G=asustado@0.5;low;et:G=CONFIANZA 0%#r', 'Don Ramiro, el portero que te regaña por cada portazo, cierra la reja del edificio y te jala del brazo.'),
  ('conserje;G=enojado@0.5;pp;kw:¡ARRIBA, YA!', '@G ¡Arriba, muchacho! ¡Con esa corriente no se juega!'),
  ('escalera;N=asustado@0.5;pp;obj:celu', 'Tu celular vibra una sola vez: alerta de inundación. No salgan. Los rescates pueden tardar treinta días. Después, sin señal.'),
  ('escalera;N=preocupado@0.5;MQ=normal@0.72;pm;et:N=100%#v', 'Treinta días. Tú, un portero gruñón y Manolo, el maniquí de la sastrería del primer piso, que Don Ramiro subió por si acaso.'),
  ('cuarto;G=enojado@0.5;pp', '@G Y una regla: nadie toca el agua de la calle. Ni para lavarse.'),
  ('escalera;N=asustado@0.5;pp;fx:inunda;kw:¡YA SUBE!;sh', 'Y en la escalera, el agua ya cubre el primer escalón.'),
], chip=C('1'), mus='epico', amb='silencio', gancho=True, seed=1)

# 1 DÍA 1: inventario con números
esc('narr', [
  ('cocina;N=pensando@0.5;gp;ui:AGUA POTABLE 12 L', 'Día uno. Agua por todas partes. Y ni una gota para tomar. En tu cocina: doce litros en botellas.'),
  ('cocina;N=preocupado@0.5;pp;nota:2 litros al día|por persona', 'Una persona necesita unos dos litros al día para tomar. Ustedes son dos. Seis días de agua. Y faltan treinta.'),
  ('cocina;G=sorprendido@0.5;pp;ui:COMIDA: 7 DÍAS', '@G Arroz, lentejas, atún y un paquete de arepas. Si comemos poquito, siete días.'),
  ('conserje;N=decidido@0.5;pm;obj:linterna', 'En la portería: una linterna, un radio de pilas, una soga y el bote inflable de la piscina del edificio.'),
  ('conserje;G=pensando@0.5;pp;et:G=CONFIANZA 10%#r', '@G El bote es del edificio. O sea, mío.'),
  ('conserje;N=picaro@0.5;MQ=normal@0.72;pp', '@N ¿Y Manolo? Porque ya le puse salvavidas.'),
  ('calle;N=preocupado@0.5;gp;fx:lluvia;ui:AGUA: PISO 1', 'Seis días de agua. Siete de comida. Y la calle ya es un río que llega al primer piso.'),
], chip=C('1'), mus='tension', amb='silencio', seed=2)

# 2 DÍA 4: la corriente (dato 1) → la soga; el agua potable → la lluvia de la azotea
esc('narr', [
  ('calle;N=asustado@0.5;gp;nota:15 cm de corriente|te tumban', 'Día cuatro. Un vecino intenta cruzar la calle a pie. Quince centímetros de agua en movimiento bastan para tumbar a una persona. Treinta, para arrastrar un carro.'),
  ('calle;G=decidido@0.5;pp;kw:¡LA SOGA!', 'Don Ramiro le lanza la soga desde la ventana del segundo piso y lo jala hasta la reja. Por poco.'),
  ('azotea;nite;N=decidido@0.5;gp;fx:lluvia;ui:AGUA POTABLE 3 L', 'Esa noche quedan tres litros. Pero arriba sigue cayendo agua limpia. Subes a la azotea con todas las ollas del edificio.'),
  ('azotea;nite;N=sonrisa@0.5;pp;kw:¡LLENAS!', 'En una hora, las ollas están llenas.'),
  ('cocina;N=pensando@0.5;pp;nota:Hervir el agua|1 minuto', 'Igual la hierves un minuto en la estufa, por si acaso. Así ya se puede tomar.'),
  ('cocina;G=sorprendido@0.5;pp;et:G=CONFIANZA 35%#d', '@G Muchacho, eso no te lo enseñaron en el colegio.'),
  ('cocina;N=picaro@0.5;pp', '@N No. Me lo enseñó la lluvia. Hace cuatro días.'),
  ('cocina;N=sonrisa@0.42;MQ=normal@0.62;pm;ui:AGUA POTABLE 40 L', 'Cuarenta litros. El agua para tomar, resuelta. Por ahora.'),
], chip=C('4'), mus='tension', amb='noche', seed=3)

# 3 DÍA 9: el agua sube un piso de golpe → Manolo de balsa (gag que vuelve) → la comida se daña
esc('susp', [
  ('escalera;nite;N=asustado@0.5;gp;fx:inunda;kw:¡PISO 2!', 'Día nueve. A medianoche, un ruido como de trueno. El muro del parqueadero se rompe y el agua sube un piso entero en una hora.'),
  ('noche;nite;N=asustado@0.42;G=asustado@0.58;pm', 'Te despiertas con los pies mojados. Don Ramiro grita desde el pasillo. La comida está en la portería. Abajo.'),
  ('conserje;nite;N=decidido@0.5;MQ=normal@0.72;pp;kw:PLAN MANOLO', '@N Ya sé. Manolo flota.'),
  ('escalera;nite;MQ=normal@0.5;gp;fx:inunda;kw:¡REMA, MANOLO!', 'Amarras a Manolo con su salvavidas, le pones encima las bolsas de comida y lo empujas por la escalera como una balsa.'),
  ('escalera;nite;N=riendo@0.5;pp', 'Funciona. Manolo sube flotando hasta el tercer piso con todo el mercado encima. Sin mojar ni una arepa.'),
  ('cuarto;nite;G=sonrisa@0.5;pp;et:G=CONFIANZA 60%#d', '@G Ese maniquí rema mejor que mi cuñado.'),
  ('cocina;N=preocupado@0.5;pm;ui:COMIDA: 2 DÍAS', 'Pero las lentejas se mojaron y se dañaron. Quedan dos días de comida. Y faltan veintiuno.'),
], chip=C('9'), mus='epico', amb='noche', seed=4)

# 4 DÍA 14: la comida → el bote a la panadería de la esquina (con la soga) + Don Ramiro se abre
esc('narr', [
  ('balcon;N=pensando@0.5;gp;obj:plano', 'Día catorce. Desde el balcón ves la panadería de la esquina. El segundo piso sigue seco. Y la vitrina tiene pan.'),
  ('calle;N=decidido@0.5;gp;fx:inunda;kw:30 METROS', 'Treinta metros de agua café. Inflas el bote de la piscina. Te amarras la soga a la cintura. Don Ramiro sostiene la otra punta.'),
  ('calle;G=asustado@0.5;pp;kw:¡TRES TIRONES!', '@G Si tiras tres veces, te jalo. Y no sueltes el remo.'),
  ('calle;N=asustado@0.5;pp;fx:lluvia', 'Pasa flotando un carro. Una nevera. Un sofá con un gato encima, muy ofendido. Remas despacio, lejos de la corriente.'),
  ('calle;N=sonrisa@0.5;pm;ui:COMIDA: 15 DÍAS', 'Vuelves con pan, harina y enlatados. Quince días de comida. Y con el gato, que ahora se llama Capitán.'),
  ('enfermeria;G=preocupado@0.5;pp;et:G=CONFIANZA 90%#v', 'En el botiquín del edificio, Don Ramiro te cura las ampollas de las manos. Despacio. Como un abuelo.'),
  ('enfermeria;G=triste@0.5;pp', '@G Llevo treinta años cuidando este edificio. Nunca había tenido a quién cuidar de verdad.'),
  ('enfermeria;N=sonrojado@0.5;pp;et:N=80%#v', 'Y el portero que te regañaba por cada portazo ahora te guarda la mejor arepa.'),
], chip=C('14'), mus='suave', amb='colegio', seed=5)

# 5 DÍA 18: la radio (meta para el día 30) + dato 2 (Mawsynram)
esc('narr', [
  ('fiesta;nite;N=pensando@0.5;gp;et:N=50%#d', 'Día dieciocho. En el apartamento del quinto piso, el de las luces de colores, Don Ramiro arregla el radio de pilas.'),
  ('fiesta;nite;G=decidido@0.5;pp;kw:¡SEÑAL!', 'Una hora después: crrr… y una voz entre la lluvia.'),
  ('fiesta;nite;N=sorprendido@0.5;pp;nota:Rescate: día 30|S.O.S. en techos', 'Atención. Los botes de rescate llegarán a su barrio el día treinta. Marquen S O S en las azoteas. Repetimos: día treinta.'),
  ('calle;gp;nota:Mawsynram, India|11.870 mm al año', 'Y no es exagerado: en Mawsynram, en la India, el lugar más lluvioso del mundo, caen unos once mil ochocientos milímetros de lluvia al año. Aquí ya van dos semanas seguidas.'),
  ('fiesta;nite;G=sonrisa@0.42;N=riendo@0.58;pm;et:G=CONFIANZA 95%#v', 'Don Ramiro te abraza tan fuerte que se le cae la gorra. Manolo, con su salvavidas, parece que aplaude.'),
  ('balcon;N=decidido@0.5;gp;ui:FALTAN 12 DÍAS', 'Doce días. Solo hay que aguantar doce días más.'),
], chip=C('18'), mus='suave', amb='colegio', seed=6)

# 6 DÍA 24: el agua llega al tercer piso → a la azotea (la peor noche)
esc('susp', [
  ('cuarto;nite;N=asustado@0.5;gp;fx:inunda;kw:¡PISO 3!', 'Día veinticuatro. Una tormenta eléctrica. Y el agua llega a tu piso. Sube por la alfombra, por la cama, por tus pies.'),
  ('escalera;nite;N=decidido@0.42;G=decidido@0.58;pm;obj:linterna', 'Suben todo a la azotea: el agua, la comida, las cobijas. Don Ramiro con la linterna. Tú cargando a Manolo.'),
  ('escalera;nite;G=enojado@0.5;low', '@G Si el agua llega al último piso, te subes al tanque y no miras atrás. ¿Entendido?'),
  ('escalera;nite;N=preocupado@0.5;pp;et:N=30%#r', '@N Solo si usted sube conmigo.'),
  ('azotea;nite;N=asustado@0.5;pm;fx:rayo;kw:¡AGUANTA!', 'Toda la noche bajo un plástico, con los rayos encima. Y el agua subiendo, escalón por escalón.'),
  ('azotea;N=sonrisa@0.5;G=sonrisa@0.62;pm;fx:brillo', 'Hasta que sale el sol. La lluvia para. Y el agua se queda a dos escalones de la azotea. Aguantaron la peor noche.'),
], chip=C('24'), mus='epico', amb='noche', seed=7)

# 7 DÍA 30: el rescate (paga la radio) y el suspenso de serie
esc('susp', [
  ('azotea;N=sorprendido@0.5;gp;fx:reflectores;kw:¡UN BOTE!', 'Día treinta. Al amanecer se oye un motor. Un bote de rescate naranja dobla la esquina. Justo como dijo la radio.'),
  ('azotea;N=decidido@0.5;MQ=normal@0.72;pm;kw:S.O.S.', 'Escribes S O S con cobijas en el piso de la azotea. Manolo agita su salvavidas.'),
  ('azotea;G=sonrisa@0.5;pp;et:G=CONFIANZA 100%#v', '@G Lo logramos, muchacho. Treinta días.'),
  ('calle;N=asustado@0.5;gp;fx:inunda;kw:¿QUIÉN ES?', 'Pero el que maneja el bote no lleva uniforme de rescate. Lleva una gorra de portero. Igualita a la de Don Ramiro.'),
  ('azotea;N=pensando@0.5;pp;kw:¿PARTE 2?', 'Y Don Ramiro, pálido, susurra: es mi hermano gemelo. Hace treinta años que no lo veo.'),
], chip=C('30'), mus='epico', amb='ciudad', seed=8)

# 8 PREGUNTA
esc('narr', [
  ('azotea;N=pensando@0.36;G=sonrisa@0.64;pm;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿te subes a ese bote o esperas el siguiente? ¿Y cuántos días habrías aguantado tú?'),
  ('azotea;N=picaro@0.5;MQ=normal@0.72;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos. Y la parte dos depende de lo que respondan.'),
], chip=C('30'), mus='comedia', amb='ciudad', seed=9)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
