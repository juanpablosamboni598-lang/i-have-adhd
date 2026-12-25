"""Título, descripción y etiquetas de v56 → v56/publicacion.json. Capítulos desde plan_audio.json (tiempos reales de la voz)."""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(here, 'lineas.json'))); V = json.load(open(os.path.join(here, 'plan_audio.json')))['voces']
CAP = [('Escribes: me gustas', 'Lo borras… y le llega'), ('¡Hermano! ¡Noticia!', 'Lunes: el admirador secreto'), ('Y ahí entiendes', 'Las dos reglas'),
       ('Martes.', 'Martes: la última papa'), ('Miércoles.', 'Miércoles: Bruno se roba tus palabras'), ('Jueves. Plan', 'Jueves: corrector 2, tú 0'),
       ('Viernes. Once', 'Viernes: sin botón de borrar'), ('Y así se apaga', '¿Parte 2?')]
def t(pref):
    i = next(j for j, l in enumerate(L) if l['txt'].startswith(pref)); a = 0 if i == 0 else V[i]['a']
    return f'{int(a // 60)}:{int(a % 60):02d}'
caps = '\n'.join(f'{t(p)} {n}' for p, n in CAP)
T = '¿Qué pasaría si a tu CRUSH le LLEGARA todo lo que ESCRIBES y BORRAS? 📱'
D = f'''📱 Escribes "me gustas". Te da pánico. Lo borras. Y al otro lado de la ciudad suena el celular de ella. Todo lo que borras le llega… sin tu nombre. Y Bruno acaba de decir que fue él.

Una historia animada de "¿qué pasaría si…?" con Xeno, Sofía, Mateo, Bruno y la mamá de Xeno. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Datos del video
• Sauvik Das y Adam Kramer (2013, "Self-Censorship on Facebook", ICWSM): en 17 días, el 71 % de 3,9 millones de usuarios escribió algo y no lo publicó.
• Kruger, Epley, Parker y Ng (2005, Journal of Personality and Social Psychology): en un experimento con 30 parejas, el tono se acertó cerca del 75 % de las veces con la voz y el 56 % por correo.

👇 ¿Cuál es el mensaje que escribiste y nunca enviaste? Escríbelo en los comentarios. Y no lo borres.

#quepasariasi #crush #historiasanimadas #animacion #jxseng'''
TAGS = ['qué pasaría si', 'crush', 'tu crush', 'mensajes borrados', 'historia de amor animada', 'historia animada', 'animación', 'qué pasaría si tu crush', 'xeno', 'sofía', 'jxseng']
json.dump({'title': T, 'description': D, 'tags': TAGS}, open(os.path.join(here, 'publicacion.json'), 'w'), ensure_ascii=False, indent=1)
print(len(T), 'caracteres en el título'); print(caps)
