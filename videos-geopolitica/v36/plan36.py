"""Genera PLAN_V36.md (plan de escenas y planos) desde escenas.json. Ejecutar desde v36/."""
import json
E = json.load(open('escenas.json'))
NOM = ['Gancho', 'Intro', 'Cómo empezó', 'La calle', 'El examen', 'El oso blanco', 'El comedor', 'La biblioteca', 'La azotea', 'Cierre']
TIP = {'gp': 'general', 'pm': 'medio', 'pp': 'primer plano', 'ojos': 'detalle de ojos', 'low': 'contrapicado', 'ots0': 'sobre el hombro', 'ots1': 'sobre el hombro', 'sil': 'silueta', 'tit': 'título'}
L = ['# Plan del v36: ¿Qué pasaría si tu crush pudiera LEER TU MENTE por 24 horas?', '',
     'Historia de ficción, unos 6 minutos. Motor `index36` (luz de cine por lugar, personajes v3 y planos variados). Voz: marco3. Miniatura: `miniatura.jpg` (THUMB6).', '',
     '## Objetivos de calidad', '',
     '- **Gancho (0–3 s):** detalle de los ojos asustados de Xeno, flash, golpe grave y la frase "Ella acaba de escuchar lo que pensaste". Después, primer plano de Sofía pícara con las ondas de la mente.',
     '- **Intro:** el título "¿QUÉ PASARÍA SI / TU CRUSH PUDIERA / LEER TU MENTE?" entra línea por línea con un barrido de luz. Le siguen 3 adelantos con flash: comedor, biblioteca y silueta en la azotea.',
     '- **Planos:** cada plano del guion fija el primer tipo. Los subplanos (cada ~2,3 s) rotan entre general, medio, primer plano, sobre el hombro, contrapicado, detalle de ojos y silueta, sin repetir el anterior.',
     '- **Cámara por tipo:** el general se abre despacio, el primer plano se acerca, el contrapicado sube, el plano sobre el hombro se mueve de lado con el primer término desenfocado y el detalle de ojos lleva barras de cine.',
     '- **Luz:** cada lugar tiene su luz principal y su dirección, sombra propia en los personajes, borde de luz, neblina de fondo, rayos, viñeta y grano. La noche es azul. El público de fondo son personajes reales desenfocados.',
     '- **Transiciones:** corte limpio casi siempre. Latigazo solo en golpes (palabra clave o temblor), flash en los ojos y en las siluetas, y fundido a negro al empezar cada escena.',
     '- **Sonido:** voz, música con compresión lateral, efectos reales en los golpes (densidad baja: sin golpecitos de relleno) y un ambiente por escena (colegio, ciudad, viento, cuarto). El gancho lleva golpe grave y un riser hasta el sting.',
     '- **Dato real:** el experimento del oso blanco de Daniel Wegner (1987). Intentar no pensar en algo lo hace volver. Se cuenta sin cifras.', '',
     '## Escenas y planos', '']
for i, (e, n) in enumerate(zip(E, NOM)):
    ch = e['p'].get('chip'); L.append(f"### {i}. {n}" + (f" ({ch[1]}, quedan {ch[2].split()[-2]} h)" if ch else '') + f" · ambiente: {e['amb']}"); L.append('')
    L.append('| # | Lugar | Plano inicial | Efecto | Texto |'); L.append('|---|---|---|---|---|')
    for k, p in enumerate(e['planos']):
        tok = p['v'].split(';'); lug = tok[0]; tipo = next((t for t in tok if t in TIP), 'auto')
        fx = ', '.join(t for t in tok[1:] if t.startswith(('kw:', 'fx:', 'th:', 'nota:', 'ui:', 'tr:')) or t in ('sh', 'nite', 'gente'))
        L.append(f"| {k+1} | {lug} | {TIP.get(tipo, 'automático')} | {fx.replace('|', ' / ')} | {p['f']} |")
    L.append('')
L += ['## Revisión antes de entregar', '', '1. Hoja de cuadros cada 4 s del video final: busco planos repetidos, personajes cortados mal, textos ilegibles y escenas planas.',
      '2. Corrijo, vuelvo a renderizar solo las escenas afectadas y repito la revisión.', '3. QC automático: 16:9, entre 5 y 9 min, menos de 100 MB, 0 tramos congelados.']
open('PLAN_V36.md', 'w').write('\n'.join(L) + '\n')
