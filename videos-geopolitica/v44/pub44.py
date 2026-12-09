"""Genera publicacion.json de v44 con capítulos sacados de timeline.json. Ejecutar desde v44/."""
import json
tl = json.load(open('timeline.json'))['scenes']
CAP = [(0, 'Hora 23'), (1, '¿Qué pasaría si…?'), (2, 'Hora 1: la puerta se traba'), (3, 'Hora 4: la tuba'),
       (4, 'Hora 7: el chocolate y las preguntas'), (5, 'Hora 12: el apagón'), (6, 'Hora 18: "desde primero"'),
       (7, 'Hora 23: Bruno abre la puerta'), (8, 'El secreto de Sofía'), (9, 'Mateo sigue en la ventana')]
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
caps = '\n'.join(f"{fmt(0 if i == 0 else tl[i]['start'])} {n}" for i, n in CAP)
desc = f"""😳 Un sábado, la puerta de la sala de música se traba… y quedas encerrado 24 horas con la chica que te gusta desde primero. Sin celular, con una sola barra de chocolate y un amigo que no ayuda nada.

Una historia animada de "¿qué pasaría si…?" con Xeno y Sofía. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Datos del video
• En 1997, el psicólogo Arthur Aron y sus colegas pusieron a desconocidos a hacerse 36 preguntas cada vez más personales: en unos 45 minutos terminaron sintiéndose mucho más cercanos que quienes solo charlaron de temas ligeros (Personality and Social Psychology Bulletin).
• En 1974, Dutton y Aron encontraron que los hombres que cruzaban un puente colgante que daba miedo se sentían más atraídos por la entrevistadora que los que cruzaban un puente firme: el cerebro confunde el susto con atracción (Journal of Personality and Social Psychology).

👇 ¿Aguantarías 24 horas encerrado con tu crush? ¿Y qué es lo primero que le preguntarías? Te leo en los comentarios.

#quepasariasi #crush #encerrados #historiasanimadas #animacion #jxseng"""
pub = {'title': '¿Qué pasaría si quedaras ENCERRADO 24 HORAS con tu crush? 😳', 'description': desc,
       'tags': ['qué pasaría si', 'encerrado con tu crush', '24 horas', 'crush', 'historia de amor animada',
                'historia animada', 'animación', 'xeno', 'sofía', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(desc)
