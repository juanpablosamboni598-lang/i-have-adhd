"""Genera publicacion.json de v36 con capítulos sacados de timeline.json (+1,6 s del sting tras el gancho). Ejecutar desde v36/."""
import json
tl = json.load(open('timeline.json'))['scenes']; STING = 1.6
CAP = [(0, 'Ella escuchó lo que pensaste'), (1, '¿Qué pasaría si…?'), (2, 'El deseo'), (3, 'La parada del bus'), (4, 'El examen'),
       (5, 'El oso blanco'), (6, 'El comedor'), (7, 'La biblioteca'), (8, 'La azotea'), (9, 'Al día siguiente')]
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
caps = '\n'.join(f"{fmt(0 if i == 0 else tl[i]['start'] + STING)} {n}" for i, n in CAP)
desc = f"""🧠 Una lluvia de estrellas, un deseo… y desde las siete de la mañana Sofía puede leer mentes. Todas. Incluida la tuya. Y tú llevas tres años pensando en ella sin decirle nada.

Una historia animada de "¿qué pasaría si…?" con Xeno y Sofía. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Dato del video
• El "experimento del oso blanco": en 1987, el psicólogo Daniel Wegner y su equipo pidieron a un grupo de personas que NO pensaran en un oso blanco. Les costaba evitarlo, y al dejar de intentarlo pensaban en él todavía más (lo que hoy se llama efecto rebote).

👇 Si tu crush pudiera leer tu mente durante 24 horas, ¿qué sería lo primero que escucharía? Te leo en los comentarios.

#quepasariasi #crush #historiasanimadas #animacion #jxseng"""
pub = {'title': '¿Qué pasaría si tu crush pudiera LEER TU MENTE por 24 horas? 🧠', 'description': desc,
       'tags': ['qué pasaría si', 'crush', 'mi crush', 'leer la mente', 'leer mentes', 'historia animada', 'animación', 'historias de amor', 'xeno', 'sofía', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(desc)
