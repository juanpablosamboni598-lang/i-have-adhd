"""Título, descripción y etiquetas de v47 → v47/publicacion.json."""
import json, os
T = '¿Qué pasaría si pudieras LEER LA MENTE de todos? 🧠'
D = '''🧠 Imagina que puedes leer la mente de todos… y la chica que te gusta está pensando en ti ahora mismo. Pero el poder se apaga a medianoche, y cada hora lees algo que no querías saber.

Una historia animada de "¿qué pasaría si…?" con Xeno, Sofía y Mateo. La historia es ficción.

⏱️ Capítulos
0:00 Ella está pensando en ti
0:21 Las burbujas aparecen
1:03 "Xeno… ???"
1:36 Pizza con piña
2:19 Lo que piensa Bruno
2:54 La biblioteca
3:34 La feria
4:06 Medianoche
4:42 ¿Parte 2?

📚 Datos del video
• En 1998, Thomas Gilovich, Kenneth Savitsky y Victoria Medvec mostraron que, cuando mentimos, creemos que se nos nota mucho más de lo que de verdad se nota: los mentirosos pensaban que casi la mitad los descubriría y solo lo hizo cerca de una cuarta parte. Lo llamaron la "ilusión de transparencia" (Journal of Personality and Social Psychology).
• En 1992, Linda Stinson y William Ickes midieron cuánto adivinamos lo que piensa otra persona: entre desconocidos se acierta alrededor del 20 % y entre amigos un poco más del 30 % (Journal of Personality and Social Psychology).

👇 ¿Qué mente querrías leer primero? ¿Y qué pensamiento tuyo no querrías que nadie leyera nunca? Te leo en los comentarios.

#quepasariasi #leerlamente #crush #historiasanimadas #animacion #jxseng'''
TAGS = ['qué pasaría si', 'leer la mente', 'poder de leer la mente', 'crush', 'historia de amor animada',
        'historia animada', 'animación', 'xeno', 'sofía', 'mateo', 'jxseng']
json.dump({'title': T, 'description': D, 'tags': TAGS}, open(os.path.join(os.path.dirname(__file__), 'publicacion.json'), 'w'), ensure_ascii=False, indent=1)
print(len(T), 'caracteres en el título')
