"""sr11 · Tormenta solar: 30 días ATRAPADO en un hospital ⚡ — motor index53 (= index52 + efecto `fx:aurora` (cielo verde y
morado con cortinas de luz) y miniatura THUMBSR11).
Escrito el 24 dic 2026 por la tarea diaria (no había guion listo). Tema sin gastar NexLev: apagón total por tormenta solar,
otra amenaza de escala mundial como las que funcionan en la sección 5 del análisis. Historia propia.
Lugar: un hospital evacuado y sin luz. Nico (N, eres tú), Don Ramiro (G, el vigilante del hospital) y Manolo (MQ, el muñeco
de práctica de primeros auxilios). Decorados que ya existen: calle, entrada, pasillo, enfermería, conserje (cuarto de
máquinas), cocina, comedor, lab, escalera, azotea, cajas (bodega).
Reglas del 13 dic: frase 1 = la amenaza en presente; lineal con el chip DÍA N DE 30; "Día uno" hacia el 0:45; 4+ decorados en
el primer minuto; máx. 5 planos seguidos por decorado; un gp por escena; final en suspenso. Números: GENERADOR en días,
AGUA en litros, COMIDA en días, CONFIANZA de Don Ramiro.
Siembra → paga: el pitido del sótano (día 1 → día 30), la radio de manivela (día 1 → día 18 → día 30), el cielo verde
(día 1 → segunda tormenta del día 30), Manolo (vigía falso el día 22).
`fx:aurora`: cielo verde y morado. Nada de heridos graves, sangre ni cuerpos.
Miniatura THUMBSR11: fachada del hospital a oscuras bajo un cielo verde enorme, Nico y Don Ramiro asustados, píldora roja
"TORMENTA SOLAR" y "30 DÍAS".
Datos (verificados; lo incierto va como "estimado"):
- Evento Carrington, septiembre de 1859: la tormenta solar más fuerte registrada; hubo auroras hasta en el Caribe y los
  cables del telégrafo soltaron chispas (NASA / NOAA).
- Quebec, 13 de marzo de 1989: una tormenta solar tumbó la red eléctrica de Hydro-Québec en unos 90 segundos y dejó a
  6 millones de personas sin luz durante unas 9 horas (NASA).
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
  ('calle;nite;N=asustado@0.5;gp;fx:aurora;gente;kw:¡EL CIELO ESTÁ VERDE!', 'El cielo de la ciudad se acaba de poner verde. Cortinas de luz bailan sobre los edificios. Y todas las luces se apagan al mismo tiempo.'),
  ('entrada;nite;N=asustado@0.5;pm;gente', 'Los semáforos, los celulares, las ambulancias. Todo muere en un segundo. Y tú estás en la puerta del hospital, con la muñeca vendada.'),
  ('entrada;nite;G=enojado@0.5;low;et:G=CONFIANZA 0%#r', 'Don Ramiro, el vigilante que no te dejaba entrar sin turno, cierra la puerta de vidrio con cadena.'),
  ('entrada;nite;G=enojado@0.5;pp;kw:¡NADIE SALE!', '@G ¡Nadie sale, muchacho! Allá afuera no hay luz, ni agua, ni nada.'),
  ('cajas;nite;N=preocupado@0.5;pp;ui:TORMENTA SOLAR', 'En la radio de pilas, una sola frase: tormenta solar. La red eléctrica, destruida. Treinta días para repararla.'),
  ('pasillo;nite;N=preocupado@0.5;MQ=normal@0.72;pm;et:N=100%#v', 'Treinta días. Tú, un vigilante gruñón y Manolo, el muñeco de práctica de primeros auxilios. El hospital ya fue evacuado.'),
  ('pasillo;nite;G=enojado@0.5;pp', '@G Y una regla: nadie baja al sótano. Nunca.'),
  ('pasillo;nite;N=asustado@0.5;gp;kw:¿QUÉ ES ESE PITIDO?;sh', 'Pero desde el sótano, algo empieza a pitar. Bip. Bip. Bip.'),
], chip=C('1'), mus='epico', amb='silencio', gancho=True, seed=1)

# 1 DÍA 1: inventario con números
esc('narr', [
  ('conserje;nite;N=pensando@0.5;gp;ui:GENERADOR: 3 DÍAS', 'Día uno. En el cuarto de máquinas, el generador de emergencia ruge. Tiene diésel para tres días. Tres.'),
  ('cocina;nite;N=pensando@0.5;pp;ui:AGUA 60 L', 'En la cafetería: un tanque con sesenta litros de agua. Unos tres litros al día por persona, estimado. Diez días para los dos.'),
  ('cocina;nite;G=sorprendido@0.5;pp;ui:COMIDA: 12 DÍAS', '@G Gelatinas, arroz, sopas de sobre y doscientos flanes del menú de pacientes. Doce días, si no te los comes todos.'),
  ('conserje;nite;N=decidido@0.5;pm;obj:linterna', 'En el escritorio del vigilante: linternas, cinta, un mapa del hospital y una radio vieja de manivela.'),
  ('conserje;nite;G=pensando@0.5;pp;et:G=CONFIANZA 10%#r', '@G Esa radio no tiene pilas. Se le da vueltas a la manivela. Era de mi papá.'),
  ('conserje;nite;N=picaro@0.5;MQ=normal@0.72;pp', '@N ¿Y Manolo? Porque él ya se acostó en la camilla buena.'),
  ('calle;nite;N=preocupado@0.5;gp;fx:aurora;ui:CIELO: VERDE', 'Tres días de luz. Diez de agua. Doce de comida. Y afuera, el cielo sigue verde.'),
], chip=C('1'), mus='tension', amb='silencio', seed=2)

# 2 DÍA 3: el generador se acaba → guardar diésel y luz solo de noche
esc('narr', [
  ('conserje;nite;N=asustado@0.5;gp;ui:GENERADOR: 4 HORAS', 'Día tres. El generador tose. Quedan cuatro horas de diésel. Y la noche es larga.'),
  ('conserje;nite;G=asustado@0.5;pp;kw:¡SE APAGA!', '@G Si se apaga, no hay bomba de agua, no hay nevera, no hay nada.'),
  ('conserje;nite;N=pensando@0.5;pp;kw:UNA SOLA COSA', 'Entonces piensas: no hay que prender todo. Hay que prender una sola cosa.'),
  ('cocina;N=decidido@0.5;pm;ui:BALDES: 40', 'Usan las cuatro horas para llenar todos los baldes y botellas del hospital con la bomba. Y apagan el generador.'),
  ('cocina;N=sonrisa@0.42;G=sonrisa@0.58;pm;ui:AGUA 140 L', 'Ciento cuarenta litros guardados. El agua, resuelta. Por ahora.'),
  ('cocina;G=sorprendido@0.5;pp;et:G=CONFIANZA 30%#d', '@G Muchacho, eres más listo que el director de este hospital.'),
  ('cocina;N=picaro@0.5;pp', '@N Eso no es difícil, Don Ramiro.'),
], chip=C('3'), mus='tension', amb='noche', seed=3)

# 3 DÍA 7: la noche de la aurora (dato 1: Carrington) y el pitido otra vez
esc('narr', [
  ('azotea;nite;N=sorprendido@0.5;gp;fx:aurora;kw:¡AURORAS!', 'Día siete. Suben a la azotea. El cielo es verde y morado, como si se estuviera quemando en silencio.'),
  ('azotea;nite;G=pensando@0.5;pp', '@G Mi papá decía que esto ya pasó una vez. Hace muchísimo.'),
  ('lab;gp;nota:1859: auroras|hasta en el Caribe', 'Y tiene razón. En mil ochocientos cincuenta y nueve, una tormenta solar pintó de auroras el cielo hasta en el Caribe. Y los cables del telégrafo soltaron chispas.'),
  ('azotea;nite;N=asustado@0.5;pm;fx:aurora', 'Esa vez no había casi nada eléctrico. Hoy, todo es eléctrico.'),
  ('escalera;nite;N=asustado@0.5;pm;kw:BIP. BIP. BIP.', 'Al bajar por la escalera, otra vez: bip, bip, bip. Desde el sótano. Más fuerte.'),
  ('escalera;nite;G=enojado@0.5;pp;et:G=CONFIANZA 25%#r', '@G Te dije que nadie baja. Ese pitido no es asunto tuyo.'),
  ('escalera;nite;N=pensando@0.5;pp', 'Pero Don Ramiro no te mira a los ojos. Él sabe algo.'),
], chip=C('7'), mus='suave', amb='noche', seed=4)

# 4 DÍA 12: la comida se daña → comer primero lo que se pudre y el cuarto frío
esc('narr', [
  ('comedor;N=preocupado@0.5;gp;ui:COMIDA: 4 DÍAS', 'Día doce. Sin nevera, la comida fresca se daña. Las gelatinas huelen raro. Quedan cuatro días de comida buena.'),
  ('comedor;G=triste@0.5;pp', '@G Y los doscientos flanes ya no son flanes. Son un experimento.'),
  ('comedor;N=pensando@0.5;pp;kw:PRIMERO LO QUE SE PUDRE', 'La regla nueva: primero se come lo que se pudre. Lo seco, el arroz y las sopas de sobre, se guarda.'),
  ('lab;N=decidido@0.5;gp;obj:plano', 'Y en el mapa del hospital hay algo más: el laboratorio del segundo piso tiene una bodega con despensa de emergencia.'),
  ('lab;N=sorprendido@0.5;pp;ui:COMIDA: 15 DÍAS', 'Cajas de galletas, atún y frijoles en lata. Quince días más.'),
  ('lab;G=sonrisa@0.5;pp;et:G=CONFIANZA 50%#d', '@G Mi hijo trabajaba aquí, en este laboratorio. Hace años que no me habla.'),
  ('lab;N=triste@0.5;pp', 'Y por primera vez, Don Ramiro se sienta a hablar. Con la linterna apagada.'),
], chip=C('12'), mus='suave', amb='colegio', seed=5)

# 5 DÍA 18: la radio de manivela (meta para el día 30) + dato 2 (Quebec 1989)
esc('narr', [
  ('conserje;nite;N=decidido@0.5;gp;ui:MANIVELA: 1 HORA', 'Día dieciocho. Le das vueltas a la manivela de la radio vieja durante una hora. Te arden los brazos.'),
  ('conserje;nite;N=sorprendido@0.5;pp;kw:¡SEÑAL!', 'Y de pronto: crrr… y una voz.'),
  ('conserje;nite;G=sorprendido@0.5;pm', '@G Atención: la red vuelve en doce días. Día treinta. Quédense donde están.'),
  ('lab;gp;nota:Quebec 1989:|90 s sin luz', 'Ya pasó antes, en pequeño. En Quebec, en mil novecientos ochenta y nueve, una tormenta solar tumbó la red eléctrica en unos noventa segundos. Seis millones de personas sin luz por nueve horas.'),
  ('conserje;nite;N=pensando@0.5;pp', 'Nueve horas. Ustedes ya llevan dieciocho días.'),
  ('conserje;nite;G=sonrisa@0.5;pp;et:G=CONFIANZA 70%#d', '@G Doce días más, muchacho. Doce. Los aguantamos.'),
  ('conserje;nite;N=preocupado@0.5;pm', 'Pero la radio dice algo más, muy bajito, antes de cortarse: y no bajen a los sótanos.'),
], chip=C('18'), mus='suave', amb='noche', seed=6)

# 6 DÍA 22: saqueadores en la calle → Manolo de vigía falso (paga el gag)
esc('susp', [
  ('calle;nite;N=asustado@0.5;gp;gente;kw:¡LINTERNAS AFUERA!', 'Día veintidós. De noche, linternas en el estacionamiento. Un grupo busca diésel en las ambulancias.'),
  ('entrada;nite;G=asustado@0.5;pp;kw:¡VIENEN!', '@G Si ven que somos dos, entran. Y se llevan la comida.'),
  ('entrada;nite;N=decidido@0.5;MQ=normal@0.72;pp;kw:PLAN MANOLO', '@N Entonces que vean que somos tres.'),
  ('pasillo;nite;MQ=normal@0.5;pm;obj:linterna', 'Le ponen a Manolo la gorra y la chaqueta de vigilante y lo paran en la ventana, con una linterna prendida en la mano.'),
  ('pasillo;nite;N=asustado@0.42;G=asustado@0.58;pm', 'Las linternas de afuera se quedan quietas. Miran. Miran. Y se van.'),
  ('pasillo;nite;G=sonrisa@0.5;pp;et:G=CONFIANZA 85%#d', '@G Ese muñeco es mejor vigilante que yo.'),
  ('cocina;N=preocupado@0.5;pm;ui:AGUA 12 L', 'Pero el agua guardada baja. Quedan doce litros. Y faltan ocho días.'),
], chip=C('22'), mus='epico', amb='noche', seed=7)

# 7 DÍA 30: lluvia en la azotea, la luz vuelve, y el suspenso de serie
esc('susp', [
  ('azotea;N=sorprendido@0.5;gp;kw:¡LLUVIA!', 'Día veintiséis, llueve. Extienden plásticos en la azotea y llenan todo lo que tienen. Se hierve un minuto y se toma.'),
  ('entrada;N=sonrisa@0.42;G=sonrisa@0.58;gp;gente;kw:DÍA 30', 'Y el día treinta, a las seis de la mañana, los focos del hospital parpadean. Y se prenden. Justo como dijo la radio.'),
  ('entrada;G=sonrisa@0.5;pp;et:G=CONFIANZA 100%#v', '@G Lo logramos, muchacho. Treinta días.'),
  ('pasillo;N=pensando@0.5;pm;kw:EL ASCENSOR', 'Pero entonces, el ascensor del pasillo se prende solo. Las puertas se abren. Y la pantalla dice: sótano menos tres.'),
  ('pasillo;G=asustado@0.5;pp', '@G Este hospital no tiene sótano menos tres.'),
  ('calle;nite;N=asustado@0.5;gp;fx:aurora;kw:¡OTRA VEZ!;sh', 'Afuera, el cielo se vuelve a poner verde. Más verde que nunca. Y desde el ascensor: bip. Bip. Bip.'),
], chip=C('30'), mus='epico', amb='ciudad', seed=8)

# 8 PREGUNTA
esc('narr', [
  ('azotea;N=pensando@0.36;G=sonrisa@0.64;gp;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿te subes al ascensor o sales corriendo del hospital? ¿Y cuántos días habrías aguantado tú?'),
  ('azotea;N=picaro@0.5;MQ=normal@0.72;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos. Y la parte dos depende de lo que respondan.'),
], chip=C('30'), mus='comedia', amb='ciudad', seed=9)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
