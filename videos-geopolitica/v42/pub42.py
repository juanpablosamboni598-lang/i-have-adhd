"""Genera publicacion.json de v42 con capítulos sacados de timeline.json. Ejecutar desde v42/."""
import json
tl = json.load(open('timeline.json'))['scenes']
CAP = [(0, 'La fiesta al 3%'), (1, '¿Qué pasaría si…?'), (2, 'La pila en el espejo'), (3, 'Mateo al 200%'),
       (4, 'Sofía al 9%'), (5, 'Ser Bruno por un día'), (6, 'La biblioteca'), (7, 'El secreto de Bruno'),
       (8, 'El balcón'), (9, 'Lo que la pila sí dice'), (10, 'Mateo llega a cero')]
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
caps = '\n'.join(f"{fmt(0 if i == 0 else tl[i]['start'])} {n}" for i, n in CAP)
desc = f"""🔋 Un lunes despiertas y ves una pila flotando sobre la cabeza de todos: su batería social. Mateo está al 200%. Sofía, la que todos creen creída, al 9%. Y en la fiesta de Bruno, tú bajas al 3%.

Una historia animada de "¿qué pasaría si…?" con Xeno y Sofía. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Datos del video
• En 2017, psicólogos de la Universidad de Helsinki siguieron a estudiantes en su día a día: actuar de forma extrovertida los ponía de mejor ánimo en el momento, pero unas tres horas después estaban más cansados (Leikas e Ilmarinen, Journal of Personality).
• En 2018, el investigador Jeffrey Hall calculó que se necesitan unas 50 horas juntos para pasar de conocidos a amigos casuales, unas 90 para ser amigos y más de 200 para ser mejores amigos.

👇 ¿Tu batería social se parece más a la de Mateo o a la de Sofía? ¿Y con quién se te carga? Te leo en los comentarios.

#quepasariasi #bateriasocial #introvertido #historiasanimadas #animacion #jxseng"""
pub = {'title': '¿Qué pasaría si pudieras ver la BATERÍA SOCIAL de todos? 🔋', 'description': desc,
       'tags': ['qué pasaría si', 'batería social', 'introvertido', 'extrovertido', 'ver la batería social de todos',
                'historia animada', 'animación', 'xeno', 'sofía', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(desc)
