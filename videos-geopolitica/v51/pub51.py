"""Título, descripción y etiquetas de v51 → v51/publicacion.json."""
import json, os
T = '¿Qué pasaría si tu CRUSH pudiera ESCUCHAR todo lo que PIENSAS? 😳'
D = '''😳 Examen de matemáticas. Silencio total. Piensas "qué bonita es"… y ella voltea. Desde hoy, todo lo que piensas a menos de diez metros de la chica que te gusta, ella lo escucha en su cabeza. Y el viernes es el amigo secreto de Navidad… y te tocó ella.

Una historia animada de "¿qué pasaría si…?" con Xeno, Sofía, Mateo y Bruno. La historia es ficción.

⏱️ Capítulos
0:00 ¿Quién dijo eso?
0:43 Lunes: los peces en el río
1:30 Martes: la voz de Sofía
2:10 Miércoles: el plan de Bruno
3:00 Jueves: la bufanda roja
3:28 Viernes: el amigo secreto
4:47 ¿Parte 2?

📚 Datos del video
• Unos 6.200 pensamientos al día (estimado): Julie Tseng y Jordan Poppenk (2020, Nature Communications, Queen's University) contaron los "gusanos de pensamiento" con resonancia magnética.
• La mente divaga casi la mitad del día: Matthew Killingsworth y Daniel Gilbert (2010, Science) vieron que pasamos un 46,9 % del tiempo despiertos pensando en otra cosa.

👇 Si tu crush oyera todo lo que piensas, ¿qué pensarías a propósito? ¿Y qué esconderías? Te leo en los comentarios.

#quepasariasi #crush #historiasanimadas #animacion #navidad #jxseng'''
TAGS = ['qué pasaría si', 'crush', 'tu crush escucha lo que piensas', 'escuchar tus pensamientos', 'leer la mente',
        'amigo secreto', 'navidad', 'historia de amor animada', 'historia animada', 'animación', 'xeno', 'sofía', 'jxseng']
json.dump({'title': T, 'description': D, 'tags': TAGS}, open(os.path.join(os.path.dirname(__file__), 'publicacion.json'), 'w'), ensure_ascii=False, indent=1)
print(len(T), 'caracteres en el título')
