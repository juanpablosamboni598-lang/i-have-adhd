"""Genera publicacion.json de v38 con capítulos sacados de timeline.json. Ejecutar desde v38/."""
import json
tl = json.load(open('timeline.json'))['scenes']
CAP = [(0, 'Llueve dinero'), (1, '¿Qué pasaría si…?'), (2, 'El deseo de cumpleaños'), (3, 'Un examen de una pregunta'),
       (4, 'Famoso en una hora'), (5, 'Los deseos de los demás'), (6, 'El efecto Pigmalión'), (7, 'Un deseo mal dicho'),
       (8, 'La biblioteca'), (9, 'La fiesta'), (10, '¿Cuál pedirías?')]
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
caps = '\n'.join(f"{fmt(0 if i == 0 else tl[i]['start'])} {n}" for i, n in CAP)
desc = f"""✨ Por un día, todo lo que dices en voz alta con "ojalá" se cumple. Dinero, fama, exámenes fáciles… y una sola frase para que tu crush se enamore de ti. ¿La dirías?

Una historia animada de "¿qué pasaría si…?" con Xeno y Sofía. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Dato del video
• Efecto Pigmalión: en 1968, los psicólogos Robert Rosenthal y Lenore Jacobson les dijeron a unos profesores que ciertos alumnos iban a mejorar muchísimo, aunque habían sido elegidos al azar. Al final del año, esos alumnos mejoraron más que sus compañeros, sobre todo los más pequeños.

👇 Si tus deseos se cumplieran por un día, ¿cuál sería el primero? ¿Y cuál nunca dirías? Te leo en los comentarios.

#quepasariasi #crush #historiasanimadas #animacion #jxseng"""
pub = {'title': '¿Qué pasaría si TODOS tus deseos se cumplieran por un día? ✨', 'description': desc,
       'tags': ['qué pasaría si', 'crush', 'mi crush', 'deseos', 'deseos cumplidos', 'historia animada', 'animación',
                'historias de amor', 'efecto pigmalión', 'xeno', 'sofía', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(desc)
