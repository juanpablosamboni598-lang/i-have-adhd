"""vt01 · PRUEBA vertical (9:16) de 5–10 s con la fórmula de la referencia (poder oculto + una regla + testigos).
Rama verticales-sin-resolver. Personajes: Nico (N), Don Ramiro (G) y Manolo (MQ), sin cambiar su diseño. Voz: la del dueño.
Gancho tipo referencia: orden en presente en el segundo 0, el poder, el número de testigos y la regla. Guion propio."""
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
C = lambda n: None

esc('susp', [
  ('salon;N=decidido@0.5;pp;kw:¡NO LO ATRAPES!', 'No lo atrapes. Una lata viene directo a tu cabeza.'),
  ('salon;gente;N=asustado@0.5;MQ=normal@0.72;gp;et:N=TESTIGOS 43#r', 'Eres el más fuerte del colegio, y hay cuarenta y tres testigos.'),
  ('salon;N=pensando@0.5;pm;kw:NADIE PUEDE VERLO;sh', 'Regla uno: nadie puede verlo.'),
], chip=None, mus='epico', amb='silencio', gancho=True, seed=1)

json.dump(E, open(__file__.rsplit('/', 1)[0] + '/escenas.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas ·', sum(len(e['planos']) for e in E), 'planos ·', sum(len(e['texto'].split()) for e in E), 'palabras')
