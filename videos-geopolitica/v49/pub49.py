"""Título, descripción y etiquetas de v49 → v49/publicacion.json."""
import json, os
T = '¿Qué pasaría si tu CRUSH pudiera escuchar tu CORAZÓN? 💓'
D = '''💓 Examen de matemáticas, silencio total… y tu corazón suena como un tambor. Desde esta mañana, la chica que te gusta puede escuchar cada latido. Y cada día suena más fuerte: hoy lo oye ella, mañana tu salón, el miércoles todo el colegio… y el viernes es la fiesta, con micrófonos.

Una historia animada de "¿qué pasaría si…?" con Xeno, Sofía y Mateo. La historia es ficción.

⏱️ Capítulos
0:00 ¿Eso es tu corazón?
0:35 Lunes: pizza fría
1:18 Martes: la lista de Bruno
2:04 Miércoles: el corazón misterioso
2:56 Jueves: los micrófonos
3:52 Viernes: la fiesta
4:47 ¿Parte 2?

📚 Datos del video
• Un corazón en reposo late unas 100.000 veces al día (unos 70 latidos por minuto × 1.440 minutos).
• Respirar lento puede bajar un poco el pulso: lo resume la revisión de Marc Russo, Danielle Santarelli y Dean O'Rourke, "The physiological effects of slow breathing in the healthy human" (Breathe, 2017).

👇 Si tu crush pudiera escuchar tu corazón, ¿qué le dirías hoy? ¿Y te gustaría escuchar el suyo? Te leo en los comentarios.

#quepasariasi #crush #corazon #historiasanimadas #animacion #jxseng'''
TAGS = ['qué pasaría si', 'crush', 'escuchar tu corazón', 'tu crush escucha tu corazón', 'latidos',
        'historia de amor animada', 'historia animada', 'animación', 'xeno', 'sofía', 'mateo', 'jxseng']
json.dump({'title': T, 'description': D, 'tags': TAGS}, open(os.path.join(os.path.dirname(__file__), 'publicacion.json'), 'w'), ensure_ascii=False, indent=1)
print(len(T), 'caracteres en el título')
