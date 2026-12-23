"""Título, descripción y etiquetas de v54 → v54/publicacion.json (mismo formato que v53/pub53.py).
Los capítulos se calculan desde plan_audio.json (tiempos reales de la voz)."""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(here, 'lineas.json'))); V = json.load(open(os.path.join(here, 'plan_audio.json')))['voces']
CAP = [('Son las once y cincuenta y nueve', 'Las 11:59 del 31: el deseo número 12'), ('Seis de la tarde', '6:00 p. m.: Bruno llega a la fiesta'),
       ('Y en la mesa de la sala', 'Los 12 deseos y las 12 uvas'), ('Siete de la noche', 'La maldición de la uva 7'),
       ('Siete y media. Primer intento', 'Primer intento: el abrigo equivocado'), ('Nueve de la noche', 'Verdad o reto en la cena'),
       ('Diez de la noche', 'Segundo intento: las medias de la suerte'), ('Once y media', 'Bruno recoge las listas'),
       ('Once y cuarenta', 'Último intento'), ('Volvemos a donde empezamos', 'Las 12 campanadas'),
       ('Y así empezó tu año', '¿Parte 2?')]
def t(pref):
    i = next(j for j, l in enumerate(L) if l['txt'].startswith(pref)); a = 0 if i == 0 else V[i]['a']
    return f'{int(a // 60)}:{int(a % 60):02d}'
caps = '\n'.join(f'{t(p)} {n}' for p, n in CAP)
T = '¿Qué pasaría si tu CRUSH escribiera TU NOMBRE en su LISTA de DESEOS de AÑO NUEVO? 🎆'
D = f'''🎆 Son las 11:59 del 31 de diciembre. Bruno tiene en la mano la lista de deseos de la chica que te gusta… y acaba de leer en voz alta el deseo número 12: tu nombre. Tienes 12 uvas y 12 segundos.

Una historia animada de "¿qué pasaría si…?" con Xeno, Sofía, Mateo, Bruno y la mamá de Xeno. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Datos del video
• Hengchen Dai, Katherine Milkman y Jason Riis (2014, Management Science): el "efecto del nuevo comienzo". Las fechas que se sienten como un inicio, como el Año Nuevo, nos animan a ir por nuestras metas.
• John Norcross, Marci Mrykalo y Matthew Blagys (2002, Journal of Clinical Psychology): a los seis meses, el 46 % de quienes hicieron propósitos de Año Nuevo seguían cumpliéndolos, frente al 4 % de quienes solo querían cambiar.

👇 ¿Tú qué escribirías en tu deseo número 12? ¿Y a quién le sale el muñequito de la rosca? Te leo en los comentarios.

#quepasariasi #crush #historiasanimadas #animacion #añonuevo #12uvas #jxseng'''
TAGS = ['qué pasaría si', 'crush', 'año nuevo', '12 uvas', 'deseos de año nuevo', 'tu crush en año nuevo', 'lista de deseos',
        'año nuevo con tu crush', 'historia de amor animada', 'historia animada', 'animación', 'xeno', 'sofía', 'jxseng']
json.dump({'title': T, 'description': D, 'tags': TAGS}, open(os.path.join(here, 'publicacion.json'), 'w'), ensure_ascii=False, indent=1)
print(len(T), 'caracteres en el título'); print(caps)
