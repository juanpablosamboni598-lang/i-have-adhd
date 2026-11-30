"""Genera publicacion.json de v37 con capítulos sacados de timeline.json (sin sting). Ejecutar desde v37/."""
import json
tl = json.load(open('timeline.json'))['scenes']
CAP = [(0, 'Le tiraste el jugo encima'), (1, '¿Qué pasaría si…?'), (2, 'El reloj del abuelo'), (3, 'La parada del bus'),
       (4, 'La clase'), (5, 'El efecto del error'), (6, 'El comedor'), (7, 'La biblioteca'), (8, 'La azotea'), (9, '¿Lo borrarías?')]
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
caps = '\n'.join(f"{fmt(0 if i == 0 else tl[i]['start'])} {n}" for i, n in CAP)
desc = f"""⏪ El reloj viejo de tu abuelo te deja rebobinar 10 segundos cada vez que la riegas con tu crush. Diez rebobinados. Un día perfecto… ¿o demasiado perfecto?

Una historia animada de "¿qué pasaría si…?" con Xeno y Sofía. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Dato del video
• El "efecto del error" (en inglés, pratfall effect): en 1966, el psicólogo Elliot Aronson y su equipo pusieron a un grupo de personas a escuchar la grabación de un concursante muy capaz. Cuando al final se le oía derramar su café, caía más simpático que el que no cometía ningún error.

👇 Si tuvieras un rebobinado con tu crush, ¿qué momento borrarías? ¿O lo dejarías igual? Te leo en los comentarios.

#quepasariasi #crush #historiasanimadas #animacion #jxseng"""
pub = {'title': '¿Qué pasaría si pudieras REBOBINAR 10 segundos con tu crush? ⏪', 'description': desc,
       'tags': ['qué pasaría si', 'crush', 'mi crush', 'rebobinar', 'viajar en el tiempo', 'historia animada', 'animación',
                'historias de amor', 'efecto pratfall', 'xeno', 'sofía', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(desc)
