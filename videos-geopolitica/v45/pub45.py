"""Genera publicacion.json de v45 con capítulos sacados de timeline.json. Ejecutar desde v45/."""
import json
tl = json.load(open('timeline.json'))['scenes']
CAP = [(0, 'Celos al 97 %'), (1, 'Los números aparecen'), (2, 'Llega Valeria'), (3, 'El misterio de Bruno'),
       (4, 'La biblioteca'), (5, 'Tu propio número'), (6, 'Noventa y siete'), (7, 'Por qué Bruno estaba en 100'),
       (8, 'La verdad con Sofía')]
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
caps = '\n'.join(f"{fmt(0 if i == 0 else tl[i]['start'])} {n}" for i, n in CAP)
desc = f"""😤 Imagina que puedes ver los celos de todos encima de su cabeza… y la chica que te gusta llega al 97 %. Por tu culpa. Y encima, el chico más popular del colegio tiene celos de ti al 100 % y no sabes por qué.

Una historia animada de "¿qué pasaría si…?" con Xeno y Sofía. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Datos del video
• En 2002, Sybil Hart y sus colegas vieron que bebés de 6 meses se alteraban más cuando su mamá le prestaba atención a un muñeco con forma de bebé que cuando leía un libro: los celos aparecen muy temprano (revista Infancy).
• En 2014, Christine Harris y Caroline Prouvost encontraron que los perros empujaban y se metían en medio cuando su dueño acariciaba un perro de peluche que se movía, mucho más que con otros objetos (revista PLOS ONE).

👇 ¿Qué número tendrías encima ahora mismo? ¿Y de quién te daría más celos? Te leo en los comentarios.

#quepasariasi #celos #crush #historiasanimadas #animacion #jxseng"""
pub = {'title': '¿Qué pasaría si pudieras ver los CELOS de todos? 😤', 'description': desc,
       'tags': ['qué pasaría si', 'ver los celos', 'celos', 'crush', 'celosa', 'historia de amor animada',
                'historia animada', 'animación', 'xeno', 'sofía', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(desc)
