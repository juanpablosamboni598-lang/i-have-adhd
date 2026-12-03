"""Genera publicacion.json de v40 con capítulos sacados de timeline.json. Ejecutar desde v40/."""
import json
tl = json.load(open('timeline.json'))['scenes']
CAP = [(0, 'Ganas 2.000 millones'), (1, '¿Qué pasaría si…?'), (2, 'Mamá y Mateo se enteran'), (3, 'La pizza anónima'),
       (4, 'La prueba de Sofía'), (5, '40 amigos nuevos'), (6, 'La deuda de la panadería'), (7, 'Lo que dijo la abuela'),
       (8, 'La azotea'), (9, '¿Se lo contarías?')]
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
caps = '\n'.join(f"{fmt(0 if i == 0 else tl[i]['start'])} {n}" for i, n in CAP)
desc = f"""💰 Tu abuela te regala un billete de lotería… y gana 2.000 millones. Solo hay una regla: nadie puede saberlo. Ni siquiera tu crush. ¿Podrías guardar el secreto?

Una historia animada de "¿qué pasaría si…?" con Xeno y Sofía. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Dato del video
• En 1978, los psicólogos Philip Brickman, Dan Coates y Ronnie Janoff-Bulman entrevistaron a ganadores de la lotería de Illinois. Un tiempo después del premio no eran más felices que las personas que no habían ganado, y disfrutaban menos los placeres pequeños del día a día.

👇 Si ganaras la lotería, ¿se lo contarías a tu crush? Te leo en los comentarios.

#quepasariasi #crush #loteria #historiasanimadas #animacion #jxseng"""
pub = {'title': '¿Qué pasaría si GANARAS LA LOTERÍA y tu crush no lo supiera? 💰', 'description': desc,
       'tags': ['qué pasaría si', 'crush', 'mi crush', 'lotería', 'ganar la lotería', 'millonario', 'historia animada',
                'animación', 'historias de amor', 'xeno', 'sofía', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(desc)
