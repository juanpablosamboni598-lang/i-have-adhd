"""Genera publicacion.json de v43 con capítulos sacados de timeline.json. Ejecutar desde v43/."""
import json
tl = json.load(open('timeline.json'))['scenes']
CAP = [(0, 'Bruno ya va en 47'), (1, '¿Qué pasaría si…?'), (2, 'La mentira de mamá'), (3, 'Mateo suma una por frase'),
       (4, 'Sofía en cero'), (5, 'El rumor del patio'), (6, '"Estoy bien"'), (7, 'La verdad'),
       (8, 'El secreto de Bruno'), (9, 'Mateo llega a 999')]
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
caps = '\n'.join(f"{fmt(0 if i == 0 else tl[i]['start'])} {n}" for i, n in CAP)
desc = f"""🤥 Un martes despiertas y ves un contador sobre la cabeza de todos: cuántas mentiras han dicho hoy. Bruno ya va en 47 antes de las nueve. Mateo suma una con cada frase. Y Sofía lleva días en cero… hasta que dice su primera mentira.

Una historia animada de "¿qué pasaría si…?" con Xeno y Sofía. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Datos del video
• En 1996, la psicóloga Bella DePaulo y sus colegas pidieron a estudiantes universitarios que anotaran cada mentira durante una semana: dijeron unas dos al día, casi todas pequeñas (Journal of Personality and Social Psychology).
• En 2010, Serota, Levine y Boster encontraron que la gente dice en promedio 1 o 2 mentiras al día, pero casi la mitad de todas las mentiras las dice apenas un 5% de las personas (Human Communication Research).

👇 ¿Cuál fue la última mentira que dijiste? ¿Fue para protegerte a ti, o a alguien más? Te leo en los comentarios.

#quepasariasi #mentiras #psicologia #historiasanimadas #animacion #jxseng"""
pub = {'title': '¿Qué pasaría si pudieras ver CUÁNTAS MENTIRAS dice cada persona? 🤥', 'description': desc,
       'tags': ['qué pasaría si', 'mentiras', 'contador de mentiras', 'ver las mentiras de todos', 'psicología',
                'historia animada', 'animación', 'xeno', 'sofía', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(desc)
