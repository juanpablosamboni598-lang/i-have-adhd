"""s01 · Short vertical (9:16, ~1:40): dos hermanos, uno eligió ser el mejor y el otro ser feliz. Motor indexS01 (= index39 en vertical).
Historia de ficción. Leo = H (azul), Tomás = MT (rojo): misma cara, se ven hermanos. Voces distintas (edge-tts de stock, NO clones).
Dato real: Estudio de Desarrollo Adulto de Harvard (desde 1938; Waldinger y Schulz, "The Good Life", 2023): las relaciones cercanas
son lo que más se asocia con una vida feliz y sana, más que el dinero o la fama.
Gancho en los primeros 2 s: premisa + contraste + pregunta abierta (¿quién lloraba a las 2 a. m.?), que se responde en la escena 3.
'prop:helado@x' / 'prop:trofeos@x' = utilería junto a los personajes (solo en planos medios/generales)."""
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

# 0 GANCHO
esc('susp', [
  ('calle;H=decidido@0.42;MT=riendo@0.58;gp;sh;kw:¿GANAR O SER FELIZ?', 'Dos hermanos. Uno eligió ser el mejor en todo. El otro eligió ser feliz.'),
  ('biblio;H=normal@0.44;pm;prop:trofeos@0.6', 'Veinte años después, uno tenía cuarenta premios…'),
  ('calle;MT=riendo@0.44;pm;prop:helado@0.6', '…y el otro vendía helados en una esquina.'),
  ('noche;nite;H=llorando@0.5;ojos', 'Pero solo uno de los dos lloraba a las dos de la mañana.'),
], mus='epico', sfx=[[0.0, 'impacto']], amb='silencio', gancho=True, seed=1, banner='UNO ELIGIÓ GANAR, EL OTRO SER FELIZ')

# 1 INFANCIA
esc('narr', [
  ('cocina;H=pensando@0.42;MT=riendo@0.58;pm', 'De niños, Leo estudiaba hasta medianoche. Tomás inventaba helados en el congelador de su mamá.'),
  ('cocina;M=enojado@0.5;pp', '@M ¡Tomás! ¡Otra vez llenaste el congelador de mango!'),
  ('cocina;MT=picaro@0.5;pp', '@MT Es que este sabor va a hacer feliz a alguien, mamá.'),
  ('cocina;H=decidido@0.5;pp;th:qué pérdida de tiempo', '@H Los helados no te van a llevar a ningún lado.'),
], mus='comedia', amb='cuarto', seed=2)

# 2 CRECEN
esc('narr', [
  ('salon;H=sorprendido@0.5;gente;pm;fx:confeti;kw:¡PRIMER LUGAR!', 'Leo ganó la olimpiada de matemáticas. Después, la de física. Después, una beca al extranjero.'),
  ('salon;MT=riendo@0.44;gente;pm;prop:helado@0.6', 'Tomás perdió química… pero ese mismo día le vendió helado a todo el salón.'),
  ('pasillo;H=enojado@0.42;MT=normal@0.58;pm', '@H Te estás quedando atrás.'),
  ('pasillo;MT=sonrisa@0.5;pp', '@MT ¿Atrás de qué?'),
], mus='tension', amb='colegio', seed=3)

# 3 ADULTOS + DATO REAL + LA LLAMADA
esc('narr', [
  ('biblio;H=preocupado@0.44;pm;prop:trofeos@0.6', 'Leo se volvió el ingeniero más premiado de su empresa. Tenía el sueldo más alto… y la agenda más llena.'),
  ('noche;nite;H=triste@0.5;pp', 'Pero no recordaba la última vez que se había reído.'),
  ('neutro;nota:Estudio de Harvard|Desde 1938|Más que el dinero o la fama…|las relaciones cercanas.', 'Un estudio de Harvard sigue a cientos de personas desde mil novecientos treinta y ocho. Lo que más predice una vida feliz no es el dinero: son las relaciones cercanas.'),
  ('noche;nite;H=llorando@0.5;pm;th:2:00 a. m.', 'Una noche, a las dos de la mañana, Leo llamó a su hermano.'),
  ('noche;nite;H=llorando@0.5;pp', '@H ¿Todavía vendes helados?'),
  ('calle;nite;MT=sonrisa@0.5;pp', '@MT Todos los días. Mañana te guardo uno.'),
], mus='triste', amb='noche', seed=4)

# 4 FINAL + PREGUNTA
esc('narr', [
  ('calle;H=normal@0.4;MT=riendo@0.6;gp;prop:helado@0.5', 'Al otro día, Leo llegó a la esquina. Con traje, con corbata… y sin prisa.'),
  ('calle;MT=sonrisa@0.5;pp', '@MT De mango. El primero que inventé.'),
  ('calle;H=riendo@0.5;pp;fx:brillo', 'Leo se rió. Por primera vez en meses.'),
  ('calle;H=sonrisa@0.42;MT=sonrojado@0.58;pm', '@H Creo que el listo siempre fuiste tú.'),
  ('calle;H=sonrisa@0.42;MT=riendo@0.58;gp;ui:¿CUÁL ELEGIRÍAS?', '¿Y tú? ¿Elegirías ser el mejor… o ser feliz? Te leo en los comentarios.'),
], mus='suave', amb='silencio', seed=0)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras',
      sum(1 for e in E for q in e['planos'] if 'dice' in q), 'líneas de diálogo')
