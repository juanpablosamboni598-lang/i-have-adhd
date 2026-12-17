"""Título, descripción y etiquetas de v50 → v50/publicacion.json."""
import json, os
T = '¿Qué pasaría si tu CRUSH sintiera TODO lo que TÚ sientes? 😳'
D = '''😳 Te pegas el dedo chiquito del pie… y la que grita es ella. Desde esta mañana, la chica que te gusta siente todo lo que tú sientes: el dolor, el frío, los nervios. Y el viernes canta sola frente a todo el colegio. Si tú te pones nervioso, ella se congela.

Una historia animada de "¿qué pasaría si…?" con Xeno, Sofía y Mateo. La historia es ficción.

⏱️ Capítulos
0:00 ¡Ay, mi pie!
0:37 Lunes: La Diabla
1:29 Martes: el pelotazo
2:10 Miércoles: Sofía embrujada
3:11 Jueves: primera fila
3:52 Viernes: el festival
5:02 ¿Parte 2?

📚 Datos del video
• Contagio emocional: Elaine Hatfield, John Cacioppo y Richard Rapson (1993, Current Directions in Psychological Science) describieron cómo imitamos sin darnos cuenta la cara, la voz y la postura de otros, y terminamos sintiendo parecido.
• Empatía y dolor: Tania Singer y su equipo (2004, Science) vieron que, cuando una persona sabía que su pareja recibía un pequeño choque doloroso, en su cerebro se activaban zonas ligadas al dolor.

👇 Si tu crush pudiera sentir todo lo que sientes, ¿qué sentirías a propósito? ¿Y qué esconderías? Te leo en los comentarios.

#quepasariasi #crush #historiasanimadas #animacion #jxseng'''
TAGS = ['qué pasaría si', 'crush', 'tu crush siente lo que sientes', 'sentir lo que siente tu crush', 'empatía',
        'historia de amor animada', 'historia animada', 'animación', 'xeno', 'sofía', 'mateo', 'jxseng']
json.dump({'title': T, 'description': D, 'tags': TAGS}, open(os.path.join(os.path.dirname(__file__), 'publicacion.json'), 'w'), ensure_ascii=False, indent=1)
print(len(T), 'caracteres en el título')
