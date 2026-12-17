"""sr07 · Niebla mortal: 30 días ATRAPADO en un supermercado 🌫️ — motor index49 (= index48 + decorados `super` y `cajas`,
efecto `fx:niebla` y miniatura THUMBSR07). Escrito el 17 dic 2026 por la tarea diaria (no había guion listo).
Tema elegido con NexLev (17 dic): "Fog Apocalypse: 1 Year in a Grocery Store" (Scenario Based, 264 mil vistas, 18 mil subs) y
"Fog Apocalypse: 1 Year Outside" (359 mil), más "How to Survive When It Rains for 1 Year" (770 mil, 4 mil subs). Solo la mecánica
(amenaza que mata + cuentas de agua/comida/gasolina + problema → solución cada día); historia y personajes propios: Nico (N, eres tú),
Don Ramiro (G, el celador de noche del supermercado) y Manolo (MQ, el maniquí de la sección de ropa).
Reglas del 13 dic: frase 1 = la amenaza en presente; historia lineal con el chip DÍA N DE 30 ("Día uno" hacia el 0:45); 4+ decorados
en el primer minuto; máx. 5 planos seguidos por decorado; un gp por escena; final en suspenso con parte 2 (las huellas y la cinta rota
desde adentro). Siembra → paga: la radio (día 18 → día 30), Manolo con luz (día 7 → lo encuentran el día 12), la cinta de la puerta
(día 1 → rota el día 30), las rejillas (regla del día 1 → día 24).
Decorados nuevos: `super` (pasillo de supermercado con estantes casi vacíos, neveras con luz, letreros colgantes) y `cajas`
(cajas registradoras y la pared de vidrio de la entrada con la niebla afuera y sombras que se mueven). `fx:niebla`: bancos de niebla
que se arrastran por la parte baja del cuadro. Nada de sangre ni monstruos explícitos: solo sombras, ojos y huellas.
Miniatura THUMBSR07: la pared de vidrio del supermercado con la niebla afuera y una sombra gigante con dos ojos pegada al vidrio;
Nico grande en primer plano, asustado, con la etiqueta COMIDA: 2 DÍAS; texto "30 DÍAS" grande y píldora roja "NIEBLA MORTAL".
Datos (verificados; lo incierto va como "estimado"):
- Un congelador lleno y cerrado mantiene la temperatura unas 48 horas sin luz (24 si está a medias); la nevera, unas 4 horas
  (USDA / FoodSafety.gov).
- Gran Niebla de Londres, 5–9 de diciembre de 1952: una niebla de humo de 5 días; unas 4.000 muertes en los días siguientes
  (estimaciones posteriores, hasta 12.000).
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

# 0 GANCHO: la amenaza en presente, el plazo de 30 días, la regla y el peligro inmediato. Sin resumen ni salto atrás.
esc('susp', [
  ('cajas;N=asustado@0.5;gp;fx:niebla;kw:¡NO SALGAS!;sh', 'Las puertas del supermercado se cierran solas. Afuera, una pared de niebla blanca se traga el parqueadero entero. Y un carro con las luces prendidas desaparece adentro.'),
  ('cajas;G=asustado@0.5;low;et:G=CONFIANZA 0%#r', 'Don Ramiro, el celador de la noche, pega cinta en la rendija de la puerta con las manos temblando.'),
  ('cajas;G=enojado@0.5;pp;kw:¡NI UN PASO!', '@G ¡Nadie sale, muchacho! El que entra en esa niebla no vuelve.'),
  ('conserje;N=asustado@0.5;pp;obj:celu', 'Tu celular vibra una sola vez: alerta de emergencia. No salgan de donde estén. La niebla durará unos treinta días. Después, sin señal.'),
  ('mall;N=preocupado@0.5;MQ=normal@0.72;pm;et:N=100%#v', 'Treinta días. Tú, un celador gruñón y Manolo, el maniquí de la sección de ropa. En un supermercado que la gente saqueó esta mañana.'),
  ('super;G=enojado@0.5;pp', '@G Y una regla: puertas cerradas, rejillas tapadas y nadie toca el vidrio.'),
  ('cajas;nite;N=asustado@0.5;pp;fx:niebla;kw:¡TOC, TOC!;sh', 'Y algo, del otro lado del vidrio, acaba de tocar dos veces.'),
], chip=C('1'), mus='epico', amb='silencio', gancho=True, seed=1)

# 1 DÍA 1: inventario con números (agua, comida, gasolina)
esc('narr', [
  ('super;N=pensando@0.5;gp;ui:AGUA 15 L', 'Día uno. Inventario. De los estantes vacíos rescatas treinta botellas de medio litro. Quince litros de agua.'),
  ('super;N=preocupado@0.5;pp;nota:2 litros al día|por persona', 'Para tomar, una persona necesita unos dos litros al día. Ustedes son dos. Menos de cuatro días de agua. Y faltan treinta.'),
  ('cocina;G=sorprendido@0.5;pp;ui:COMIDA: 8 DÍAS', '@G En la panadería quedan cuarenta panes, unos enlatados y una caja de bocadillos. Si comemos poquito, ocho días.'),
  ('conserje;N=decidido@0.5;pm;obj:linterna', 'En la bodega de atrás: una linterna, cinta plateada y un generador con veinte litros de gasolina.'),
  ('conserje;G=pensando@0.5;pp;et:G=CONFIANZA 10%#r', '@G El generador es mío. Y la linterna también.'),
  ('conserje;N=picaro@0.5;MQ=normal@0.72;pp', '@N ¿Y Manolo? Porque ya le puse el delantal de cajero.'),
  ('cajas;nite;N=preocupado@0.5;gp;fx:niebla;ui:FALTAN 29 DÍAS', 'Cuatro días de agua. Ocho de comida. Y veintinueve por delante. Con una niebla que no se mueve.'),
], chip=C('1'), mus='tension', amb='silencio', seed=2)

# 2 DÍA 3: problema el agua → el tanque de la azotea; problema la luz → el congelador (dato 1)
esc('narr', [
  ('escalera;N=preocupado@0.5;gp;ui:AGUA 4 L', 'Día tres. Cuatro litros. Subes por la escalera de la bodega hasta la azotea.'),
  ('azotea;N=asustado@0.5;gp;fx:niebla', 'Y te quedas sin aire.'),
  ('azotea;N=sorprendido@0.5;pp;kw:¡UN MAR BLANCO!', 'La niebla cubre la ciudad como un mar blanco. Solo asoman las puntas de los edificios. Y en el techo, el tanque de agua del supermercado.'),
  ('azotea;N=decidido@0.5;pm;ui:AGUA 500 L', 'Quinientos litros. Pero lleva meses al sol, con hojas y bichos adentro.'),
  ('cocina;N=pensando@0.5;pp;nota:Hervir el agua|1 minuto', 'En la panadería la hierves un minuto en la estufa de gas. Así ya se puede tomar.'),
  ('cocina;G=sorprendido@0.5;pp;et:G=CONFIANZA 30%#d', '@G ¿Y eso dónde lo aprendiste?'),
  ('cocina;N=picaro@0.5;pp', '@N En un video. Usted debería ver más videos.'),
  ('conserje;N=preocupado@0.5;gp;ui:GASOLINA 8 L', 'Pero el generador traga gasolina. Quedan ocho litros. Y sin él se apagan los congeladores.'),
  ('conserje;N=pensando@0.5;pp;nota:Congelador lleno|48 horas', 'Un congelador lleno y cerrado aguanta el frío unas cuarenta y ocho horas sin luz. Así que comen primero lo de la nevera. Y el congelador no se abre.'),
], chip=C('3'), mus='tension', amb='noche', seed=3)

# 3 DÍA 7: la sombra en el vidrio → Manolo de señuelo (gag que vuelve) → la comida se acaba
esc('susp', [
  ('cajas;nite;N=asustado@0.5;gp;fx:niebla;kw:¡ESTÁ AHÍ!', 'Día siete. A medianoche, una sombra enorme se pega al vidrio de la entrada. Alta como dos personas. Y respira.'),
  ('super;nite;N=asustado@0.42;G=asustado@0.58;pm', 'Se esconden detrás del pasillo de enlatados. Sin linterna. Casi sin respirar. La sombra sigue la luz de las neveras.'),
  ('super;nite;N=decidido@0.5;MQ=normal@0.72;pp;kw:PLAN MANOLO', '@N Ya sé. Va detrás de la luz y del ruido.'),
  ('super;nite;MQ=normal@0.5;gp;kw:¡VAMOS, MANOLO!', 'Le pegas a Manolo una linterna prendida y una radio, y lo empujas en un carrito por el pasillo hasta la puerta de atrás.'),
  ('conserje;nite;N=riendo@0.5;pp', 'La sombra se despega del vidrio y se va detrás de la luz de Manolo. Lejos de ustedes. Silencio.'),
  ('conserje;nite;G=sonrisa@0.5;pp;et:G=CONFIANZA 60%#d', '@G Ese maniquí trabaja más que el gerente.'),
  ('cocina;N=preocupado@0.5;pm;ui:COMIDA: 2 DÍAS', 'Pero en la panadería el pan se llenó de moho. Quedan dos días de comida. Y faltan veintitrés.'),
], chip=C('7'), mus='epico', amb='noche', seed=4)

# 4 DÍA 12: problema la comida → el camión del muelle de carga (10 m de niebla con una cuerda) + Don Ramiro se abre
esc('narr', [
  ('conserje;N=pensando@0.5;gp;obj:plano', 'Día doce. En el plano del supermercado encuentras algo: el muelle de carga. Y ahí quedó parqueado el camión de la mañana.'),
  ('calle;N=decidido@0.5;gp;fx:niebla;kw:10 METROS', 'Diez metros de niebla entre la puerta y el camión. Te amarras una cuerda a la cintura. Don Ramiro sostiene la otra punta.'),
  ('calle;G=asustado@0.5;pp;kw:¡TRES TIRONES!', '@G Si tiras tres veces, te jalo. Aunque no vea nada.'),
  ('calle;N=asustado@0.5;pp;fx:niebla', 'Adentro de la niebla no ves tus propias manos. Algo se mueve a tu izquierda. Cuentas los pasos: ocho, nueve, diez.'),
  ('calle;N=sonrisa@0.5;pm;ui:COMIDA: 15 DÍAS', 'El camión está lleno de enlatados y avena. Quince días de comida. Y en el camino de vuelta encuentras a Manolo, tirado pero entero.'),
  ('enfermeria;G=preocupado@0.5;pp;et:G=CONFIANZA 90%#v', 'En la farmacia del supermercado, Don Ramiro te limpia un raspón. Despacio. Como un abuelo.'),
  ('enfermeria;G=triste@0.5;pp', '@G Mi papá me contaba de una niebla así, cuando era niño. Nadie le creía.'),
  ('enfermeria;N=sonrojado@0.5;pp;et:N=80%#v', 'Y el hombre que no te dejaba tocar su linterna ahora te la presta para dormir.'),
], chip=C('12'), mus='suave', amb='colegio', seed=5)

# 5 DÍA 18: la radio (meta para el día 30, se paga en el final) + dato 2 (Londres 1952)
esc('narr', [
  ('super;N=pensando@0.5;gp;et:N=50%#d', 'Día dieciocho. En el pasillo de electrónica, Don Ramiro arma una radio con pilas de juguetes.'),
  ('super;G=decidido@0.5;pp;kw:¡SEÑAL!', 'Una hora después, la radio hace crrr… y una voz entra entre el ruido.'),
  ('super;N=sorprendido@0.5;pp;nota:Se levanta|el día 30', 'Atención. La niebla empezará a levantarse el día treinta. No salgan antes. Repetimos: no salgan antes.'),
  ('londres;nite;gp;fx:niebla;kw:LONDRES, 1952', 'Y lo del papá de Don Ramiro era verdad: en Londres, en diciembre de mil novecientos cincuenta y dos, una niebla de humo duró cinco días. Se calcula que murieron unas cuatro mil personas.'),
  ('super;G=sonrisa@0.42;N=riendo@0.58;pm;et:G=CONFIANZA 95%#v', 'Don Ramiro te abraza tan fuerte que se le cae la gorra. Manolo, con su delantal, parece que sonríe.'),
  ('cajas;N=decidido@0.5;gp;fx:niebla;ui:FALTAN 12 DÍAS', 'Doce días. Solo hay que aguantar doce días más.'),
], chip=C('18'), mus='suave', amb='colegio', seed=6)

# 6 DÍA 24: se apaga el generador y la niebla entra por las rejillas (la peor noche)
esc('susp', [
  ('super;nite;N=asustado@0.5;gp;fx:niebla;kw:¡ESTÁ ENTRANDO!', 'Día veinticuatro. El generador se apaga. Y por las rejillas del techo empieza a bajar un hilo de niebla blanca.'),
  ('conserje;nite;N=decidido@0.42;G=decidido@0.58;pm;obj:linterna', 'Corren a la bodega por cinta y bolsas de basura. Don Ramiro con la linterna. Tú subido en una escalera.'),
  ('conserje;nite;G=enojado@0.5;low', '@G Si te toca, no respires. Cierras los ojos y bajas. ¿Entendido?'),
  ('conserje;nite;N=preocupado@0.5;pp;et:N=30%#r', '@N Solo si usted baja conmigo.'),
  ('super;nite;N=asustado@0.5;pm;kw:¡LA ÚLTIMA!', 'Tapas una rejilla. Y otra. Y otra. La niebla te roza los dedos: está helada. Queda la última.'),
  ('cajas;N=sonrisa@0.5;G=sonrisa@0.62;pm;fx:brillo', 'Hasta que sale el sol y la cinta aguanta. La niebla se queda afuera. Aguantaron la peor noche.'),
], chip=C('24'), mus='epico', amb='noche', seed=7)

# 7 DÍA 30: la niebla baja (paga la radio del día 18) y el suspenso de serie (las huellas, la cinta rota desde adentro)
esc('susp', [
  ('azotea;N=sorprendido@0.5;gp;fx:reflectores;kw:¡SE VA!', 'Día treinta. Al amanecer, la niebla empieza a bajar. Desde la azotea ves aparecer los techos, las calles, los carros. Justo como dijo la radio.'),
  ('azotea;N=decidido@0.5;MQ=normal@0.72;pm;kw:S.O.S.', 'Escribes S O S con carritos de mercado en el parqueadero. Manolo saluda con su delantal.'),
  ('azotea;G=sonrisa@0.5;pp;et:G=CONFIANZA 100%#v', '@G Lo logramos, muchacho. Treinta días.'),
  ('calle;N=asustado@0.5;gp;fx:niebla;kw:¿HUELLAS?', 'Pero cuando bajan al parqueadero, ves algo en el asfalto mojado: huellas. Enormes. Que salen de la niebla y llegan hasta la puerta del supermercado.'),
  ('cajas;N=pensando@0.5;pp;kw:¿PARTE 2?', 'Y la cinta de la puerta está rota. Desde adentro.'),
], chip=C('30'), mus='epico', amb='ciudad', seed=8)

# 8 PREGUNTA
esc('narr', [
  ('azotea;N=pensando@0.36;G=sonrisa@0.64;pm;ui:¿QUÉ HARÍAS TÚ?', 'Ahora dime tú: ¿te quedas en el supermercado o sales a buscar ayuda? ¿Y cuántos días habrías aguantado tú?'),
  ('azotea;N=picaro@0.5;MQ=normal@0.72;pp;kw:COMENTA', 'Déjalo en los comentarios. Manolo los va a leer todos. Y la parte dos depende de lo que respondan.'),
], chip=C('30'), mus='comedia', amb='ciudad', seed=9)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
