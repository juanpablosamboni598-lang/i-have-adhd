#!/usr/bin/env python3
"""Valida planos.json contra guion.json. Uso: python3 validar_planos.py [planos.json]. Sale con 1 si hay errores."""
import collections, json, os, re, statistics as st, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'planos.json')))
G = json.load(open(os.path.join(AQUI, D['guion'])))['lineas']
LI, P, CAT = {l['id']: l for l in G}, D['planos'], D['catalogo']
CAM = {c['id']: c for c in CAT['camaras']}
err = []
E = lambda p, m: err.append(f"{p['id'] if p else '-'}: {m}")

CAMPOS = {'id': str, 'escena': int, 'desde': dict, 'lineas': list, 't_est': (int, float), 'dur_est': (int, float), 'decorado': str, 'camara': str,
          'lado': (str, type(None)), 'objetivo': (str, type(None)), 'personajes': list, 'objetos': list, 'gestos': list, 'luz': str,
          'movimiento': dict, 'transicion_entrada': str, 'sonido': (str, type(None)), 'subtitulo': str, 'rotulo': (str, type(None)), 'estado': dict,
          'estado_boleto': (dict, type(None)), 'vestuario': dict, 'chiste_mudo': (str, type(None)), 'estrella': bool, 'silencio_marcado': bool, 'no_subrayar': bool,
          'serie': bool, 'montaje': str, 'nota': (str, type(None))}
ANCLA = {'linea', 'en', 'palabra', 'texto', 'frac'}
PERS = {'quien', 'parte', 'marca', 'posicion', 'pose', 'expresion', 'mirada', 'mano', 'habla'}

nz = lambda s: ''.join(c for c in unicodedata.normalize('NFC', s.lower()) if c.isalnum())
palabras = lambda t: [w for w in t.split() if nz(w)]
T, t = {}, 0
for l in G:
    T[l['id']] = t
    t += l['seg'] + l['pausa_despues']
TOTAL = t


def seg(a):
    """Segundo estimado de un ancla: reparte la línea según el largo de cada palabra."""
    l = LI[a['linea']]
    if a['en'] == 'pausa':
        return T[l['id']] + l['seg'] + a['frac'] * l['pausa_despues']
    ws = palabras(l['t'])
    w = [len(nz(x)) + 1.5 + (1.5 if x[-1] in '.,?!:' else 0) for x in ws]
    return T[l['id']] + l['seg'] * sum(w[:a['palabra']]) / sum(w)


def ancla(p, a):
    if set(a) != ANCLA or a['linea'] not in LI:
        E(p, f'ancla mal formada {a}'); return False
    if a['en'] == 'voz':
        ws = palabras(LI[a['linea']]['t'])
        if a['frac'] is not None or not isinstance(a['palabra'], int) or not 0 <= a['palabra'] < len(ws) or nz(ws[a['palabra']]) != nz(a['texto']):
            E(p, f'la palabra no coincide {a}'); return False
    elif a['en'] != 'pausa' or a['palabra'] is not None or not 0 <= a['frac'] < 1:
        E(p, f'pausa mal formada {a}'); return False
    return True


ok = True
for i, p in enumerate(P):
    if set(p) != set(CAMPOS): E(p, f'campos distintos {set(p) ^ set(CAMPOS)}'); ok = False; continue
    for k, ty in CAMPOS.items():
        if not isinstance(p[k], ty) or (ty is int and isinstance(p[k], bool)): E(p, f'tipo de {k}')
    if p['id'] != f'p{i + 1:03d}': E(p, 'id fuera de orden')
    ok &= ancla(p, p['desde'])
if not ok: print('\n'.join(err)); sys.exit(1)

ini = [seg(p['desde']) for p in P]
dur = [(ini[i + 1] if i + 1 < len(P) else TOTAL) - ini[i] for i in range(len(P))]
clave = lambda p: (CAM[p['camara']]['tamano'], CAM[p['camara']]['altura'], CAM[p['camara']]['angulo'], p['lado'])
usos_m = {}
for i, p in enumerate(P):
    c = CAM.get(p['camara'])
    if not c: E(p, 'cámara desconocida'); continue
    if abs(ini[i] - p['t_est']) > .02 or abs(dur[i] - p['dur_est']) > .02: E(p, 'tiempo estimado desfasado')
    if dur[i] <= 0: E(p, 'duración nula o negativa')
    if dur[i] > 4.5 and not p['silencio_marcado']: E(p, f'{dur[i]:.2f} s, más de 4,5')
    if p['escena'] != int(p['desde']['linea'][:2]): E(p, 'escena')
    tocan = [l['id'] for l in G if T[l['id']] < ini[i] + dur[i] - 1e-4 and T[l['id']] + l['seg'] + l['pausa_despues'] > ini[i] + 1e-4]
    if tocan != p['lineas']: E(p, f'lineas {p["lineas"]} != {tocan}')
    if c['decorado'] != p['decorado']: E(p, 'cámara de otro decorado')
    if (c['tamano'] == 'PP') != (p['lado'] in ('izq', 'der')): E(p, 'lado: obligatorio en PP y solo ahí')
    if p['objetivo'] and p['objetivo'] not in c['objetivos']: E(p, 'objetivo fuera de catálogo')
    if p['luz'] not in CAT['luces']: E(p, 'luz')
    if p['transicion_entrada'] not in CAT['transiciones']: E(p, 'transición')
    if p['sonido'] and p['sonido'] not in CAT['sonidos']: E(p, 'sonido')
    if p['subtitulo'] not in ('abajo', 'arriba', 'no'): E(p, 'subtítulo')
    voz = any(T[l['id']] < ini[i] + dur[i] - 1e-4 and T[l['id']] + l['seg'] > ini[i] + 1e-4 for l in G)
    if voz != (p['subtitulo'] != 'no'): E(p, 'subtítulo sin voz, o voz sin subtítulo')
    m = p['movimiento']
    if set(m) != {'tipo', 'cantidad', 'unidad', 'inclinacion_grados'} or m['tipo'] not in ('fija', 'empuje', 'retroceso', 'paneo', 'travelling', 'temblor') or (m['tipo'] == 'fija') != (m['cantidad'] == 0): E(p, 'movimiento')
    for o in p['objetos']:
        if o not in CAT['objetos']: E(p, f'objeto {o}')
    if not p['personajes'] and not p['objetos']: E(p, 'plano vacío')
    for q in p['personajes']:
        if set(q) != PERS or set(q['mano']) != {'izq', 'der', 'boca'}: E(p, 'personaje mal formado'); continue
        if q['pose'] not in CAT['poses'].get(q['quien'], {}): E(p, f'pose {q["pose"]}')
        if q['expresion'] and q['expresion'] not in CAT['expresiones']: E(p, f'expresión {q["expresion"]}')
        if (q['parte'] == 'cuerpo') != (q['posicion'] is not None): E(p, 'posición')
        for o in q['mano'].values():
            if o and o not in p['objetos']: E(p, f'{o} en la mano y no en objetos')
        if q['quien'] == 'manolo' and (q['expresion'] not in (None, 'neutra') or q['habla']): E(p, 'Manolo actúa')
        s = q['posicion']
        if s and not (D['zona_segura']['x'][0] <= s['x'] <= D['zona_segura']['x'][1] and D['zona_segura']['y'][0] <= s['cara_y'] <= D['zona_segura']['y'][1]): E(p, f'cara de {q["quien"]} fuera de zona {s}')
    v, qs = p['vestuario'], {q['quien'] for q in p['personajes']}
    if set(v) != {'ramiro', 'manolo'} or (v['ramiro'] is not None) != ('ramiro' in qs) or (v['ramiro'] and v['ramiro']['gorra'] not in ('puesta', 'mano', 'reves', 'torcida')): E(p, 'vestuario')
    xs = [q['posicion']['x'] for q in p['personajes'] if q['posicion']]
    if len(xs) != len(set(xs)): E(p, 'dos personajes en la misma marca')
    for g in p['gestos']:
        if set(g) != {'quien', 'texto', 'ancla'}: E(p, 'gesto mal formado'); continue
        if ancla(p, g['ancla']) and not ini[i] - .02 <= seg(g['ancla']) <= ini[i] + dur[i] + .02: E(p, f'gesto fuera del plano: {g["texto"]}')
        if g['quien'] == 'manolo': E(p, 'Manolo no se mueve en cuadro')
        if g['quien'] != 'objeto' and g['quien'] not in {q['quien'] for q in p['personajes']}: E(p, f'gesto de {g["quien"]}, que no está')
    if i and clave(P[i - 1]) == clave(p) and not p['serie']: E(p, f'mismo tamaño y ángulo que {P[i - 1]["id"]}')
    if p['no_subrayar'] and (m['tipo'] != 'fija' or p['sonido'] or p['estrella'] or p['transicion_entrada'] != 'corte'): E(p, 'no_subrayar, pero se subraya')
    k = (p['camara'], p['lado'], p['objetivo'], p['luz'], tuple(sorted((q['quien'], q['marca'] or '', q['pose']) for q in p['personajes'])) or tuple(sorted(p['objetos'])))
    if usos_m.setdefault(p['montaje'], k) != k: E(p, 'montaje con encuadre distinto')

if [x for p in P for x in p['lineas'][:1]] != sorted(x for p in P for x in p['lineas'][:1]): E(None, 'orden de líneas')
if {x for p in P for x in p['lineas']} != set(LI): E(None, 'líneas sin plano')
if not 300 <= len(P) <= 380: E(None, f'{len(P)} planos')
med = st.median(dur)
if not 1.5 <= med <= 2.0: E(None, f'mediana {med:.2f}')
if sum(p['estrella'] for p in P) != 25: E(None, f"{sum(p['estrella'] for p in P)} estrellas")
ch = collections.Counter(int(ini[i] // 60) for i, p in enumerate(P) if p['chiste_mudo'])
for m in range(int(TOTAL // 60)):
    if not ch[m]: E(None, f'minuto {m} sin chiste mudo')
det = [ini[i] for i, p in enumerate(P) if CAM[p['camara']]['tamano'] == 'PD']
hue = sorted(((b - a, a) for a, b in zip(det, det[1:])), reverse=True)
n = len(P)
print(f'{n} planos · {TOTAL:.0f} s · mediana {med:.2f} · media {sum(dur) / n:.2f} · máx {max(dur):.2f} · mín {min(dur):.2f}')
print(f"corte seco {sum(p['transicion_entrada'] == 'corte' for p in P) / n:.0%} · cámara en movimiento {sum(p['movimiento']['tipo'] != 'fija' for p in P) / n:.0%} · montajes {len(usos_m)} · chistes {sum(ch.values())}")
print('tamaños', dict(collections.Counter(CAM[p['camara']]['tamano'] for p in P)), '· cambia el tamaño en', f"{sum(CAM[a['camara']]['tamano'] != CAM[b['camara']]['tamano'] for a, b in zip(P, P[1:])) / (n - 1):.0%} de los cortes")
print('detalles', len(det), '· uno cada', f'{TOTAL / len(det):.1f} s · huecos mayores', [f'{a:.1f} s en {b:.0f}' for a, b in hue[:6]])
print('\n'.join(err) if err else 'SIN ERRORES')
sys.exit(bool(err))
