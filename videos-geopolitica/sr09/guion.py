"""sr09 · Volcán: 30 días ATRAPADO bajo la ceniza 🌋 — motor index51 (= index50 + efecto `fx:ceniza` y miniatura THUMBSR09).
Escrito el 22 dic 2026 por la tarea diaria (no había guion listo; el 21 no salió video). Tema sin gastar NexLev: virales de
desastres de la búsqueda del 17 dic ("Boiling Point: 5 Days Survival" 1 M, "How to Survive When It Rains for 1 Year" 770 mil,
"Fog Apocalypse" 264–359 mil) + un desastre cercano al público hispano (Nevado del Ruiz). Solo la mecánica; historia propia.
Lugar: un hotel de montaña. Nico (N, eres tú), Don Ramiro (G, el vigilante del hotel) y Manolo (MQ, el maniquí de la tienda de
regalos, con sombrero de turista).
Reglas del 13 dic: frase 1 = la amenaza en presente; lineal con el chip DÍA N DE 30; "Día uno" hacia el 0:45; 4+ decorados en el
primer minuto; máx. 5 planos seguidos por decorado; un gp por escena; final en suspenso (una luz en la ladera del volcán donde
no hay casas). Números: AGUA en litros, COMIDA en días, CENIZA en cm, CONFIANZA de Don Ramiro.
Siembra → paga: las 3 máscaras (día 1 → día 14 y 24), Manolo de columna (día 9), la radio (día 18 → día 30),
el papá de Don Ramiro y 1985 (día 14 → dato de Armero el día 18).
`fx:ceniza`: copos grises que caen y neblina gris. Nada de heridos ni cuerpos.
Miniatura THUMBSR09: el volcán en erupción detrás del hotel con la columna de ceniza, Nico grande con máscara y etiqueta
MÁSCARAS: 1; "30 DÍAS" grande y píldora roja "VOLCÁN".
Datos (verificados; lo incierto va como "estimado"):
- La ceniza volcánica mojada pesa mucho: con unos 10 cm, un techo débil o plano puede colapsar (USGS, Volcanic Ash Impacts).
- Armero, 13 de noviembre de 1985: la erupción del Nevado del Ruiz derritió hielo, un lahar (avalancha de lodo) sepultó el
  pueblo y murieron unas 23.000 personas (USGS / Servicio Geológico Colombiano).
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
  ('azotea;N=asustado@0.5;gp;fx:ceniza;kw:¡EXPLOTÓ!;sh', 'El volcán de la montaña acaba de explotar. Una columna negra sube hasta las nubes. Y empieza a llover ceniza sobre el hotel.'),
  ('entrada;G=asustado@0.5;low;et:G=CONFIANZA 0%#r', 'Don Ramiro, el vigilante del hotel que te regaña por correr en los pasillos, cierra las puertas de vidrio y apaga el aire.'),
  ('entrada;G=enojado@0.5;pp;kw:¡ADENTRO, YA!', '@G ¡Adentro, muchacho! Esa ceniza es como vidrio molido. Te raspa los pulmones.'),
  ('escalera;N=asustado@0.5;pp;obj:celu', 'Tu celular vibra una sola vez: alerta volcánica. Carreteras cerradas. La ceniza puede caer durante treinta días. Después, sin señal.'),
  ('comedor;N=preocupado@0.5;MQ=normal@0.72;pm;et:N=100%#v', 'Treinta días. Tú, un vigilante gruñón y Manolo, el maniquí de la tienda de regalos, con su sombrero de turista.'),
  ('comedor;G=enojado@0.5;pp', '@G Y una regla: ventanas cerradas, nadie sale sin máscara y nadie toma agua de la llave.'),
  ('azotea;N=asustado@0.5;pp;fx:ceniza;kw:¡CRAC!;sh', 'Y en el techo, algo acaba de crujir.'),
], chip=C('1'), mus='epico', amb='silencio', gancho=True, seed=1)

# 1 DÍA 1: inventario con números
esc('narr', [
  ('cocina;N=pensando@0.5;gp;ui:AGUA 18 L', 'Día uno. En la cocina del hotel: treinta y seis botellas de medio litro. Dieciocho litros de agua.'),
  ('cocina;N=preocupado@0.5;pp;nota:2 litros al día|por persona', 'Una persona necesita unos dos litros al día para tomar. Ustedes son dos. Nueve días de agua. Y faltan treinta.'),
  ('cocina;G=sorprendido@0.5;pp;ui:COMIDA: 10 DÍAS', '@G Pasta, frijoles, avena y una torta de cumpleaños de un huésped que se fue corriendo. Diez días, si comemos poquito.'),
  ('conserje;N=decidido@0.5;pm;obj:linterna', 'En la bodega: una linterna, cinta, dos palas y una caja de máscaras de polvo. Solo tres.'),
  ('conserje;G=pensando@0.5;pp;et:G=CONFIANZA 10%#r', '@G Las máscaras se cuidan como oro. Una por semana.'),
  ('conserje;N=picaro@0.5;MQ=normal@0.72;pp', '@N ¿Y Manolo? Porque ya le puse la suya.'),
  ('azotea;N=preocupado@0.5;gp;fx:ceniza;ui:CENIZA: 5 CM', 'Nueve días de agua. Diez de comida. Tres máscaras. Y cinco centímetros de ceniza en el techo, que sigue cayendo.'),
], chip=C('1'), mus='tension', amb='silencio', seed=2)

# 2 DÍA 4: el peso de la ceniza (dato 1) → palear; el agua → filtro y hervir
esc('narr', [
  ('azotea;N=asustado@0.5;gp;ui:CENIZA: 12 CM', 'Día cuatro. Doce centímetros de ceniza. Y el techo del comedor ya se dobla como una hamaca.'),
  ('comedor;gp;nota:Ceniza mojada|tumba techos', 'La ceniza mojada pesa muchísimo. Con unos diez centímetros encima, un techo débil puede venirse abajo.'),
  ('azotea;N=decidido@0.5;pm;kw:¡A PALEAR!', 'Suben con palas y máscaras. Tres horas tirando ceniza por el borde, como si fuera nieve gris.'),
  ('azotea;G=sorprendido@0.5;pp;et:G=CONFIANZA 35%#d', '@G Muchacho, tú paleas como si te pagaran.'),
  ('azotea;N=picaro@0.5;pp', '@N Usted me paga en torta. Ya me debe tres pedazos.'),
  ('cocina;N=pensando@0.5;pp;ui:AGUA 9 L', 'Pero el agua baja. Nueve litros. Y el tanque del techo está lleno de ceniza.'),
  ('cocina;N=decidido@0.5;pp;nota:Filtrar y hervir|1 minuto', 'Con tela, arena y carbón haces un filtro. Después la hierves un minuto. Así ya se puede tomar.'),
  ('cocina;N=sonrisa@0.42;MQ=normal@0.62;pm;ui:AGUA 60 L', 'Sesenta litros. El agua, resuelta. Por ahora.'),
], chip=C('4'), mus='tension', amb='noche', seed=3)

# 3 DÍA 9: mediodía negro, el tragaluz se raja → Manolo de columna (gag que vuelve) → la comida se daña
esc('susp', [
  ('biblio;nite;N=asustado@0.5;gp;fx:ceniza;kw:¡MEDIODÍA NEGRO!', 'Día nueve. Al mediodía está oscuro como de noche. La nube tapó el sol. Y en la sala de lectura, el tragaluz empieza a rajarse.'),
  ('biblio;nite;N=asustado@0.42;G=asustado@0.58;pm', 'Debajo están las cajas de comida. Si el techo cae, se pierde todo.'),
  ('biblio;nite;N=decidido@0.5;MQ=normal@0.72;pp;kw:PLAN MANOLO', '@N Ya sé. Manolo es de fibra de vidrio. Aguanta.'),
  ('biblio;nite;MQ=normal@0.5;gp;kw:¡AGUANTA, MANOLO!', 'Paran a Manolo debajo de la viga, con los brazos arriba, como una columna. Y sacan las cajas una por una.'),
  ('conserje;nite;N=riendo@0.5;pp', 'Un minuto después, el tragaluz cae. Y Manolo sigue de pie. Con ceniza en el sombrero, pero de pie.'),
  ('conserje;nite;G=sonrisa@0.5;pp;et:G=CONFIANZA 60%#d', '@G Ese maniquí trabaja más que todo el personal del hotel.'),
  ('cocina;N=preocupado@0.5;pm;ui:COMIDA: 2 DÍAS', 'Pero la mitad de las cajas se llenaron de ceniza. Quedan dos días de comida. Y faltan veintiuno.'),
], chip=C('9'), mus='epico', amb='noche', seed=4)

# 4 DÍA 14: la comida → el invernadero del jardín (con cuerda) + Don Ramiro se abre (siembra 1985)
esc('narr', [
  ('balcon;N=pensando@0.5;gp;obj:plano', 'Día catorce. Desde el balcón ves el invernadero del hotel, al otro lado del jardín. El techo de plástico aguantó. Y adentro hay verde.'),
  ('patio;N=decidido@0.5;gp;fx:ceniza;kw:50 METROS', 'Cincuenta metros de ceniza hasta las rodillas. Te pones la última máscara buena, gafas de piscina y una cuerda a la cintura.'),
  ('patio;G=asustado@0.5;pp;kw:¡TRES TIRONES!', '@G Si tiras tres veces, te jalo. Y no te quites las gafas.'),
  ('patio;N=asustado@0.5;pp;fx:ceniza', 'Cada paso levanta una nube gris. No ves el hotel detrás de ti. Solo sientes la cuerda. Y cuentas: cuarenta, cuarenta y cinco, cincuenta.'),
  ('patio;N=sonrisa@0.5;pm;ui:COMIDA: 14 DÍAS', 'Tomates, lechugas, papas y fresas. Catorce días de comida. Y una gallina que se escondió ahí desde el primer día.'),
  ('enfermeria;G=preocupado@0.5;pp;et:G=CONFIANZA 90%#v', 'En la enfermería del hotel, Don Ramiro te lava los ojos rojos. Despacio. Como un abuelo.'),
  ('enfermeria;G=triste@0.5;pp', '@G Mi papá vivió lo del ochenta y cinco. Siempre decía: al volcán se le respeta.'),
  ('enfermeria;N=sonrojado@0.5;pp;et:N=80%#v', 'Y el vigilante que te regañaba por correr en los pasillos ahora te guarda las fresas.'),
], chip=C('14'), mus='suave', amb='colegio', seed=5)

# 5 DÍA 18: la radio (meta para el día 30) + dato 2 (Armero, 1985)
esc('narr', [
  ('musica;nite;N=pensando@0.5;gp;et:N=50%#d', 'Día dieciocho. En el salón de eventos, entre sillas doradas y un piano, Don Ramiro arregla la radio de la recepción.'),
  ('musica;nite;G=decidido@0.5;pp;kw:¡SEÑAL!', 'Una hora después: crrr… y una voz entre el ruido.'),
  ('musica;nite;N=sorprendido@0.5;pp;nota:Rescate: día 30|S.O.S. en techos', 'Atención, sobrevivientes. Los helicópteros llegarán el día treinta, cuando baje la ceniza. Marquen S O S en los techos.'),
  ('calle;gp;nota:Armero, 1985|unas 23.000 víctimas', 'Y el papá de Don Ramiro tenía razón: en mil novecientos ochenta y cinco, el volcán Nevado del Ruiz, en Colombia, derritió su hielo y una avalancha de lodo sepultó el pueblo de Armero. Murieron unas veintitrés mil personas.'),
  ('musica;nite;G=sonrisa@0.42;N=riendo@0.58;pm;et:G=CONFIANZA 95%#v', 'Don Ramiro te abraza tan fuerte que se le cae la gorra. Manolo, con su sombrero de turista, parece que aplaude.'),
  ('balcon;N=decidido@0.5;gp;ui:FALTAN 12 DÍAS', 'Doce días. Solo hay que aguantar doce días más.'),
], chip=C('18'), mus='suave', amb='colegio', seed=6)

# 6 DÍA 24: la segunda explosión (la peor noche)
esc('susp', [
  ('comedor;nite;N=asustado@0.5;gp;fx:rayo;kw:¡OTRA VEZ!', 'Día veinticuatro. Una segunda explosión sacude el hotel. Los vidrios tiemblan. Y empieza a caer ceniza más gruesa, como granizo gris.'),
  ('escalera;nite;N=decidido@0.42;G=decidido@0.58;pm;obj:linterna', 'Suben con las palas a la azotea. Don Ramiro con la linterna. Tú con la última máscara.'),
  ('escalera;nite;G=enojado@0.5;low', '@G Si el techo cruje, te bajas corriendo y no miras atrás. ¿Entendido?'),
  ('escalera;nite;N=preocupado@0.5;pp;et:N=30%#r', '@N Solo si usted baja conmigo.'),
  ('azotea;nite;N=asustado@0.5;pm;fx:ceniza;kw:¡PALEA!', 'Toda la noche paleando. La ceniza cae más rápido de lo que la tiran. El techo cruje. Y cruje.'),
  ('azotea;N=sonrisa@0.5;G=sonrisa@0.62;pm;fx:brillo', 'Hasta que amanece. La ceniza para. Y por primera vez en tres semanas, sale el sol. Aguantaron la peor noche.'),
], chip=C('24'), mus='epico', amb='noche', seed=7)

# 7 DÍA 30: el rescate (paga la radio) y el suspenso de serie
esc('susp', [
  ('azotea;N=sorprendido@0.5;gp;fx:reflectores;kw:¡AQUÍ!', 'Día treinta. Al amanecer se oye un motor. Un helicóptero de rescate da vueltas sobre el hotel. Justo como dijo la radio.'),
  ('azotea;N=decidido@0.5;MQ=normal@0.72;pm;kw:S.O.S.', 'Escribes S O S con sábanas del hotel sobre la ceniza del techo. Manolo agita su sombrero.'),
  ('azotea;G=sonrisa@0.5;pp;et:G=CONFIANZA 100%#v', '@G Lo logramos, muchacho. Treinta días.'),
  ('calle;N=asustado@0.5;gp;fx:ceniza;kw:¿UNA LUZ?', 'Pero mientras el helicóptero baja, ves algo en la ladera del volcán: una luz encendida. Una ventana. Alguien vive allá arriba.'),
  ('azotea;N=pensando@0.5;pp;kw:¿PARTE 2?', 'Y el piloto dice por la radio: en esa montaña no hay ninguna casa.'),
], chip=C('30'), mus='epico', amb='ciudad', seed=8)

# 8 PREGUNTA
esc('narr', [
  ('azotea;N=pensando@0.36;G=sonrisa@0.64;pm;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿te subes al helicóptero o vas a ver quién vive en el volcán? ¿Y cuántos días habrías aguantado tú?'),
  ('azotea;N=picaro@0.5;MQ=normal@0.72;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos. Y la parte dos depende de lo que respondan.'),
], chip=C('30'), mus='comedia', amb='ciudad', seed=9)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
