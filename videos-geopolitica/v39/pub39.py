"""Genera publicacion.json de v39 con capítulos sacados de timeline.json. Ejecutar desde v39/."""
import json
tl = json.load(open('timeline.json'))['scenes']
CAP = [(0, 'Despiertas en su cuerpo'), (1, '¿Qué pasaría si…?'), (2, 'Las reglas'), (3, 'Un día en su colegio'),
       (4, 'Voleibol y fiesta'), (5, 'El efecto foco'), (6, 'El chat de 40 mensajes'), (7, 'Cena con su mamá'),
       (8, 'La azotea a medianoche'), (9, '¿Con quién cambiarías?')]
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
caps = '\n'.join(f"{fmt(0 if i == 0 else tl[i]['start'])} {n}" for i, n in CAP)
desc = f"""🔄 Te despiertas, te miras al espejo… y eres tu crush. Tienes 24 horas en su cuerpo, su celular en la mano y un chat de 40 mensajes que no deberías leer. ¿Lo abrirías?

Una historia animada de "¿qué pasaría si…?" con Xeno y Sofía. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Dato del video
• Efecto foco (spotlight effect): en el año 2000, los psicólogos Thomas Gilovich, Victoria Medvec y Kenneth Savitsky pidieron a unos estudiantes que entraran a un salón con una camiseta vergonzosa. Ellos creían que cerca de la mitad de sus compañeros lo había notado; en realidad, lo notó más o menos uno de cada cuatro. Creemos que todos nos miran mucho más de lo que realmente lo hacen.

👇 Si pudieras cambiar de cuerpo por un día, ¿con quién sería? Te leo en los comentarios.

#quepasariasi #crush #historiasanimadas #animacion #jxseng"""
pub = {'title': '¿Qué pasaría si CAMBIARAS DE CUERPO con tu crush por 24 horas? 🔄', 'description': desc,
       'tags': ['qué pasaría si', 'crush', 'mi crush', 'cambio de cuerpo', 'cambiar de cuerpo', 'historia animada', 'animación',
                'historias de amor', 'efecto foco', 'xeno', 'sofía', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(desc)
