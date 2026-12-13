"""Título, descripción y etiquetas de v48 → v48/publicacion.json."""
import json, os
T = '¿Qué pasaría si pudieras RETROCEDER 10 SEGUNDOS? ⏪'
D = '''⏪ Imagina que puedes retroceder 10 segundos cada vez que haces el ridículo… pero solo tienes 10 al día. Xeno los gasta en tostadas, chistes malos y jugo derramado, justo el día que quiere decirle algo a Sofía.

Una historia animada de "¿qué pasaría si…?" con Xeno, Sofía y Mateo. La historia es ficción.

⏱️ Capítulos
0:00 ¿Otra vez?
0:25 Esta mañana
1:11 El chiste de la pizza
1:52 El jugo
2:22 Bruno y el charco
2:58 La biblioteca
3:32 La feria
3:59 El comedor vacío
4:46 ¿Parte 2?

📚 Datos del video
• En 2000, Thomas Gilovich, Victoria Medvec y Kenneth Savitsky pidieron a estudiantes entrar a un salón con una camiseta vergonzosa: creían que casi la mitad lo notaría y en realidad lo notó cerca de una cuarta parte. Lo llamaron el "efecto foco" (Journal of Personality and Social Psychology).
• En 1995, Thomas Gilovich y Victoria Medvec mostraron que a corto plazo nos arrepentimos más de lo que hicimos, pero con los años nos arrepentimos más de lo que NO nos atrevimos a hacer (Psychological Review).

👇 ¿Qué momento de tu vida retrocederías? ¿Y cuál no cambiarías nunca? Te leo en los comentarios.

#quepasariasi #retroceder #crush #historiasanimadas #animacion #jxseng'''
TAGS = ['qué pasaría si', 'retroceder el tiempo', 'retroceder 10 segundos', 'poder de retroceder el tiempo', 'crush',
        'historia de amor animada', 'historia animada', 'animación', 'xeno', 'sofía', 'mateo', 'jxseng']
json.dump({'title': T, 'description': D, 'tags': TAGS}, open(os.path.join(os.path.dirname(__file__), 'publicacion.json'), 'w'), ensure_ascii=False, indent=1)
print(len(T), 'caracteres en el título')
