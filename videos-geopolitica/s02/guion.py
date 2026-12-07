"""s02 · Short vertical (9:16, ~1:30): 72 horas sin dormir por una apuesta. Motor indexS02 (= index42 en vertical: 2.5D, transición
borrosa, personajes que caminan y gesticulan). Historia de ficción.
Dato real: Randy Gardner, estudiante de San Diego, estuvo unos 11 días (264 h) sin dormir en 1964. Tuvo alucinaciones, problemas de
memoria y de habla, y confundió una señal de tránsito con una persona. Después durmió unas 14 horas seguidas. (Lo siguió el
investigador del sueño William Dement.) Se recomienda no intentarlo."""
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
C = lambda n: ['FALTAN', n, 'DÍAS · FIESTA']

# 0 GANCHO: la lámpara te habla
esc('susp', [
  ('noche;X=asustado@0.5;pp;et:X=72 H#r;sh;kw:72 HORAS', 'Llevas setenta y dos horas sin dormir. Y la lámpara de tu cuarto acaba de decirte hola.'),
  ('noche;X=preocupado@0.5;pm;fx:rebobinar', 'Todo empezó con una apuesta.'),
], mus='tension', amb='noche', seed=1, banner='72 HORAS SIN DORMIR 😵')

# 1 LA APUESTA
esc('narr', [
  ('comedor;MT=picaro@0.5;pp;et:MT=0 H#v', '@MT Te apuesto mi almuerzo de un mes a que no aguantas tres días sin dormir.'),
  ('comedor;X=decidido@0.5;pp;kw:¡HECHO!', '@X Hecho. Y prepara tu billetera.'),
  ('comedor;MT=riendo@0.5;pp', '@MT Nadie aguanta tres días. Ni mi abuela, y ella ve novelas hasta las cuatro.'),
  ('comedor;X=riendo@0.42;MT=riendo@0.58;pm', 'El primer día fue fácil. Videojuegos, café y la sensación de ser invencible.'),
], mus='comedia', amb='colegio', seed=2)

# 2 DÍA DOS
esc('narr', [
  ('salon;X=preocupado@0.5;pm;et:X=36 H#d', 'El segundo día, en clase de química, leíste la misma frase once veces.'),
  ('salon;T=sorprendido@0.5;pp', '@T ¿Xeno? Te hice una pregunta hace un minuto.'),
  ('salon;X=asustado@0.5;pp;th:¿qué minuto?', 'Para ti habían pasado dos segundos.'),
], mus='comedia', amb='colegio', seed=3)

# 3 DÍA TRES
esc('tension', [
  ('cocina;X=triste@0.5;pm;et:X=60 H#r', 'El tercer día metiste el celular en la nevera y el jugo en la mochila.'),
  ('cocina;M=preocupado@0.5;pp', '@M ¿Por qué hay un celular helado al lado de la leche?'),
  ('cuarto;X=sorprendido@0.5;pp;th:¿me sigue?', 'En el espejo, tu reflejo parpadeó un segundo después que tú. Las paredes respiraban. Y el reloj hacía tic, pero nunca tac.'),
  ('noche;X=asustado@0.5;pp;sh', 'Y esa noche, la lámpara te saludó.'),
], mus='tension', amb='noche', seed=4)

# 4 DATO REAL
esc('dato', [
  ('cuarto;X=pensando@0.5;pm;kw:11 DÍAS', 'Y esto es real: en mil novecientos sesenta y cuatro, un estudiante de San Diego llamado Randy Gardner aguantó once días sin dormir.'),
  ('cuarto;X=sorprendido@0.5;pp', 'Tuvo alucinaciones, se le olvidaban las palabras y confundió una señal de tránsito con una persona. Después durmió catorce horas seguidas.'),
], mus='magia', amb='cuarto', seed=5)

# 5 REMATE + PREGUNTA
esc('narr', [
  ('comedor;MT=sorprendido@0.5;pp', 'Ganaste la apuesta. Mateo te pagó con un mes de almuerzos.'),
  ('comedor;X=normal@0.5;pm;kw:ZZZ', 'Y te los perdiste todos, porque te quedabas dormido encima del plato.'),
  ('comedor;X=riendo@0.5;pp;ui:¿Y TÚ?', '¿Y tú? ¿Cuánto has aguantado sin dormir? Y por favor, no lo intentes.'),
], mus='comedia', amb='colegio', seed=6)

json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras')
