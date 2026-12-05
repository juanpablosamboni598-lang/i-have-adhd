"""Genera publicacion.json de v41 con capítulos sacados de timeline.json. Ejecutar desde v41/."""
import json
tl = json.load(open('timeline.json'))['scenes']
CAP = [(0, 'El botón de la final'), (1, '¿Qué pasaría si…?'), (2, 'El número aparece'), (3, 'Mateo y Bruno'),
       (4, 'Sofía te escoge'), (5, 'Hacerse el inteligente'), (6, 'El estudio real'), (7, 'Bruno ataca'),
       (8, 'La final'), (9, 'Lo que el número no dice'), (10, '¿Lo mirarías?')]
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
caps = '\n'.join(f"{fmt(0 if i == 0 else tl[i]['start'])} {n}" for i, n in CAP)
desc = f"""🧠 Un lunes despiertas y ves un número flotando sobre la cabeza de todos: su IQ. El tuyo dice 100. El de la chica más lista del colegio, 151. Y ella te escoge para la final.

Una historia animada de "¿qué pasaría si…?" con Xeno y Sofía. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Datos del video
• En 1998, las psicólogas Claudia Mueller y Carol Dweck felicitaron a niños de quinto de primaria por un examen. Los que oyeron "qué inteligente eres" eligieron después tareas más fáciles, y cuando fallaron les fue peor que a los que oyeron "qué bien te esforzaste".
• El IQ promedio es 100 por diseño, y unas 2 de cada 3 personas están entre 85 y 115.
• En Venus, un día (243 días terrestres) dura más que su año (225 días).

👇 Si pudieras ver el IQ de tu crush antes de la primera cita, ¿lo mirarías? ¿O preferirías no saberlo? Te leo en los comentarios.

#quepasariasi #iq #crush #historiasanimadas #animacion #jxseng"""
pub = {'title': '¿Qué pasaría si pudieras VER EL IQ de todos? 🧠', 'description': desc,
       'tags': ['qué pasaría si', 'iq', 'coeficiente intelectual', 'ver el iq de todos', 'crush', 'historia animada',
                'animación', 'xeno', 'sofía', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(desc)
