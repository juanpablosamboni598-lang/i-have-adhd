"""v55 · copia de timeline56 + num -> contador CITA N/12, apagon= (se va la luz al terminar la frase), golpe= y
fotos= (recuerdos rápidos: helado, pato, trompeta). Sin audio/duraciones.json estima la duración por palabras (borrador mudo).
lineas.json + audio/duraciones.json -> remotion/src/nuevo/v55tl.json y plan_audio.json.
"""
import json, os, random
here = os.path.dirname(os.path.abspath(__file__)); raiz = os.path.dirname(here)
L = json.load(open(os.path.join(here, 'lineas.json')))
_d = os.path.join(here, 'audio', 'duraciones.json')
D = {int(k): v for k, v in json.load(open(_d)).items()} if os.path.exists(_d) else {i: round(max(0.5, len(l['txt'].split()) * 0.36), 3) for i, l in enumerate(L)}
FOTOS = [('dulces', 'helado'), ('tiro', 'pato'), ('feria', 'trompeta')]
random.seed(55)
W = 1920
VIEW = {  # escala del personaje, y de los pies, escala y desenfoque del fondo, centro de cámara
    'gp': dict(s=0.6, y=985, bgS=1.0, blur=1.0, cy=560), 'pm': dict(s=1.25, y=1215, bgS=1.15, blur=1.5, cy=500),   # ficha Blox: general con cuerpos al 40 %
    'pp': dict(s=1.75, y=1560, bgS=1.35, blur=2.5, cy=480), 'dos': dict(s=1.12, y=1200, bgS=1.12, blur=1.2, cy=520),
    'split': dict(s=1.45, y=1290, bgS=1.0, blur=0, cy=540), 'obj': dict(s=0, y=0, bgS=1.3, blur=7, cy=540)}
VARIANTES = {'gp': ['gp', 'dos', 'pm', 'pp'], 'pm': ['pm', 'pp', 'pm', 'pp'], 'pp': ['pp', 'pm', 'pp', 'pm'], 'dos': ['dos', 'pp', 'pp', 'dos'], 'split': ['split'] * 4, 'obj': ['obj', 'obj2', 'obj', 'obj2']}
GESTOS = ['senala', 'cadera', 'saluda']

def gap(l):
    t = l['txt'].rstrip()
    if t.endswith(('…', '?')): return 0.42
    return 0.3

planos, voces, sfx, silencios, actos = [], [], [], [], []
cur = 0.05; prev_set = None; prev_num = None; prev_reloj = None
for i, l in enumerate(L):
    d = D[i]; g = gap(l) + float(l.get('sil', 0)) + (0.12 if i > 7 else 0)   # las grabaciones reales van recortadas al ras: aire natural, menos en el gancho
    if l.get('sil'): silencios.append([round(cur + d, 3), round(cur + d + g, 3)])
    if l.get('musica'): actos.append([round(cur, 3), l['musica']])
    a0 = cur; voces.append({'i': i, 'who': l['who'], 'a': round(a0, 3), 'dur': d}); cur += d + g
    b0 = cur
    largo = b0 - a0
    fijo = 'lista' in l or 'nota' in l
    n = (2 if largo > 4.5 else 1) if fijo else max(1, min(4, round(largo / 1.95)))
    if l['tipo'] == 'split': n = 1
    if l.get('chat') and l['tipo'] == 'pp': n = min(n, 2)   # ficha Blox: plano medio 2,1 s
    if l.get('fotos'): n = 5
    cortes = [a0 + largo * k / n for k in range(n + 1)]
    if n == 2: cortes[1] = a0 + largo * 0.55
    hablante = l['who'] if l['who'] != 'N' else None
    for k in range(n):
        a, b = cortes[k], cortes[k + 1]
        v = VARIANTES[l['tipo']][k % 4]
        pj = l['pj']; st = l['set']; foto = None
        if l.get('fotos') and 1 <= k <= 3: st, foto = FOTOS[k - 1]; v = 'obj'; pj = []
        if v == 'dos' and len(pj) < 2: v = 'pm'
        if fijo and k == 1:   # listas y notas largas: el segundo plano es Xeno reaccionando (QC: nada quieto)
            v = 'pp'; pj = [{'who': 'X', 'exp': 'nervioso' if 'nota' in l else 'pensando', 'x': 0.5, 'pose': 'cara' if 'nota' in l else 'cadera'}]
        if v in ('pm', 'pp') and len(pj) > 1:   # en un plano cerrado sale quien habla, o el primero / el otro
            idx = next((j for j, c in enumerate(pj) if c['who'] == hablante), 0)
            if l['tipo'] == 'dos' and k == 2: idx = 1 - idx if len(pj) == 2 else idx
            pj = [pj[idx]]
        if l['tipo'] == 'gp' and not pj and v != 'gp': v = 'gp'
        base = 'obj' if v.startswith('obj') else v
        cfg = VIEW[base]
        P = {'a': round(a, 3), 'b': round(b, 3), 'set': st, 'view': base, 'bgS': cfg['bgS'], 'blur': cfg['blur'], 'cx': 960, 'cy': cfg['cy'],
             'z0': 1.0, 'z1': 1.05 if base != 'obj' else 1.08, 'fx': [x for x in l.get('fx', '').split(',') if x and x != 'susto'], 'pj': []}
        if base == 'gp' and not l['pj']: P['z0'], P['z1'] = (1.0, 1.06) if k == 0 else (1.12, 1.18)
        if base == 'obj':
            P['obj'] = foto or l.get('obj'); P['objS'] = 1.25 if v == 'obj' else 1.55
            if l.get('nota') or l.get('lista'): P['obj'] = l.get('obj')
        for j, c in enumerate(pj):
            x = c['x'] * W if base in ('gp', 'split') or (l.get('chat') and base != 'obj') else (960 + (c['x'] - 0.5) * W * 0.85 if base == 'dos' else 960)
            ch = {'who': c['who'], 'exp': c['exp'], 'x': round(x), 'y': cfg['y'], 's': cfg['s'], 'pose': c['pose'],
                  'look': (0.8 if j == 0 else -0.8) if len(pj) == 2 else 0.2}
            if hablante == c['who']: ch['habla'] = [[round(a0, 3), round(a0 + d, 3)]]
            if c['pose'] == 'abajo' and (hablante == c['who'] or random.random() < 0.35) and base != 'pp':
                ch['gesto'] = [round(a + 0.25, 3), random.choice(GESTOS)]
            if base == 'gp' and k == 0 and l['set'] != prev_set: ch['entra'] = -1 if c['x'] < 0.5 else 1
            P['pj'].append(ch)
        if l.get('set2'): P['set2'] = l['set2']
        if l.get('pizarra'): P['pizarra'] = l['pizarra'].split(':') + [round(a0, 3)]
        if l.get('chat'): m, tx = l['chat'].split(':', 1); P['chat'] = [m, tx, round(a0 + (0.0 if m != 'L' else 0.05), 3), round(b0 - a0, 3)]
        # textos
        if k == 0 and l.get('rot'): P['rot'] = l['rot']
        if l.get('num'):
            P['cita'] = l['num']
            if k == 0 and l['num'] != prev_num: P['citaPop'] = True
        if l.get('apagon'): P['apagon'] = round(a0 + d + 0.05, 3)
        if l.get('golpe') and k == n - 1: P['golpe'] = round(a + 0.12, 3)
        if k == n - 1 and l.get('kw'):
            ta = round(a + 0.12, 3)
            corto = len(l['kw']) <= 7
            P['kw'] = [l['kw'], 560 if base in ('pp', 'pm') and corto else 960, 250 if base in ('pp', 'pm') and corto else 190, ta]; P['golpe'] = ta
        if k == 0 and l.get('etq'):
            txt, quien = l['etq']
            if quien == 'obj' or not P['pj']: tx, ty = 960, 420
            else:
                c = next((c for c in P['pj'] if c['who'] == quien), P['pj'][0]); tx, ty = c['x'], c['y'] - c['s'] * 640
            lx, ly = (tx - 420, max(130, ty - 200)) if tx > 760 or l.get('chat') else (tx + 420, max(130, ty - 200))
            P['etq'] = [txt, round(lx), round(ly), round(a + 0.3, 3), round((tx - lx) / 1.45), round((ty - ly) / 1.45)]
        if k == 0 and l.get('cartel'): P['cartel'] = l['cartel']
        if l.get('nota') and k == 0: P['nota'] = l['nota']
        if l.get('lista'): P['lista'] = l['lista']; P['listaA'] = round(a0, 3)
        if k == 0 and 'susto' in l.get('fx', ''): P['susto'] = round(a + 0.1, 3)
        if k == 0 and l['set'] != prev_set and i > 0 and base != 'gp': P['barrido'] = True
        if base == 'gp' and l['pj']: P['pan'] = random.choice([-60, 60])
        for ch in P['pj']:
            if ch['pose'] == 'arriba' or (k == 0 and 'susto' in l.get('fx', '') and ch['exp'] in ('asustado', 'sorprendido')): ch['mov'] = [-760, 330]
        if k == n - 1 and l.get('sello'): P['sello'] = [l['sello'], round(a + 0.15, 3)]
        if k == n - 1 and l.get('pildora'): P['pildora'] = [l['pildora'], round(a + 0.1, 3), '#E0408A']
        if l.get('regla'): nn, tt = l['regla'].split(':', 1); P['regla'] = [nn, tt]
        if k == 0 and l.get('piensa') and P['pj']:
            c = P['pj'][0]; P['piensa'] = [l['piensa'], min(1640, c['x'] + 300), max(140, round(c['y'] - c['s'] * 760)), round(a + 0.2, 3)]
        if l.get('obj') == 'cartel': P['carteles'] = True
        planos.append(P)
        prev_set = l['set']
    if l.get('num'): prev_num = l['num']
    if l.get('reloj'): prev_reloj = l['reloj']

dur = round(cur + 1.2, 3)
# efectos de sonido (STYLE_GUIDE §10): pop en cada texto, tecleo en el rótulo, golpe en las palabras de impacto,
# boing en los sustos, whoosh suave en los objetos, campanita en los corazones, ding en notas y regalos.
for P in planos:
    if P.get('rot'): sfx.append(['tecleo', P['a'] + 0.05])
    if P.get('kw'): sfx.append(['golpe', P['kw'][3]])
    if P.get('etq'): sfx.append(['pop', P['etq'][3]])
    if P.get('cartel'): sfx.append(['pop', P['a'] + 0.2])
    if P.get('citaPop'): sfx.append(['ding', P['a'] + 0.05])
    if P.get('apagon') and P['a'] <= P['apagon'] < P['b']: sfx.append(['golpe', P['apagon']])
    if P.get('sello'): sfx.append(['golpe', P['sello'][1]])
    if P.get('pildora'): sfx.append(['pop', P['pildora'][1]])
    if P.get('piensa'): sfx.append(['brillo', P['piensa'][3]])
    if P.get('barrido'): sfx.append(['whoosh', P['a']])
    if P.get('susto') is not None: sfx.append(['boing', P['susto']])
    if P['view'] == 'obj' and P.get('objS') == 1.25: sfx.append(['whoosh', P['a']])
    if P.get('chat') and P['a'] == P['chat'][2]: sfx += [['teclas', P['a'] + 0.1]] + ([['borrar', P['chat'][2] + P['chat'][3] - min(1, len(P['chat'][1]) * 0.035) - 0.15]] if P['chat'][0] == 'B' else [])
    if P.get('chat') and P['chat'][0] == 'L': sfx.append(['aviso', P['a'] + 0.05])
    if P.get('pizarra') and P['a'] == P['pizarra'][2]: sfx.append(['tiza', P['a'] + 0.25])
    if P.get('nota'): sfx.append(['papel', P['a'] + 0.1])
    for j, it in enumerate(P.get('lista') or []): sfx.append(['pop', P['a'] + 0.15 + j * 0.9])
    if 'corazones' in P['fx'] and P['a'] > 0: sfx.append(['brillo', P['a'] + 0.1])
    for c in P['pj']:
        if c.get('entra'): sfx.append(['pasos', P['a']])
# no repetir el mismo efecto dentro de 0,35 s
sfx.sort(key=lambda x: x[1]); lim = []
for s in sfx:
    if not any(o[0] == s[0] and abs(o[1] - s[1]) < 0.35 for o in lim): lim.append([s[0], round(s[1], 3)])
tl = {'dur': dur, 'planos': planos}
json.dump(tl, open(os.path.join(raiz, 'remotion', 'src', 'nuevo', 'v55tl.json'), 'w'), ensure_ascii=False)
json.dump({'dur': dur, 'voces': voces, 'sfx': lim, 'silencios': silencios, 'actos': actos}, open(os.path.join(here, 'plan_audio.json'), 'w'), ensure_ascii=False, indent=0)
ds = sorted(p['b'] - p['a'] for p in planos)
print(f'{len(planos)} planos, {dur:.1f} s ({dur/60:.2f} min); plano medio {sum(ds)/len(ds):.2f} s, mediana {ds[len(ds)//2]:.2f} s; {len(lim)} efectos')
print('mayor de 4 s:', [round(p['a'], 1) for p in planos if p['b'] - p['a'] > 4.0], '· en los primeros 30 s:', sum(p['a'] < 30 for p in planos))
