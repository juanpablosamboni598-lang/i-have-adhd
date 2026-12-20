"""Título, descripción y etiquetas de v52 → v52/publicacion.json (mismo formato que v51/pub51.py)."""
import json, os
T = '¿Qué pasaría si tu CRUSH te diera 12 REGALOS SECRETOS antes de Navidad? 🎁'
D = '''🎁 Son las 11:58 de la noche del 24. Tienes en las manos el regalo número 12… y todo el pueblo te está mirando. Once días antes, una caja roja apareció en tu casillero: "Regalo 1 de 12. Adivina quién soy ♥". ¿Es ella?

Una historia animada de "¿qué pasaría si…?" con Xeno, Sofía, Mateo y Bruno. La historia es ficción.

⏱️ Capítulos
0:00 El regalo número 12
0:22 Lunes: la caja roja del casillero 7
1:15 Martes: el gorro verde
1:44 Miércoles: la punta de estrella
2:15 Jueves: todo el colegio lo sabe
3:19 Bruno: "¡Caíste!"
4:09 Las tres pistas
5:10 El globo de nieve
6:06 El broche de estrella
6:56 Regalo 11: ven solo
7:32 Medianoche en la plaza
8:40 ¿Parte 2?

📚 Datos del video
• Francesca Gino y Francis Flynn (2011, Journal of Experimental Social Psychology): quien recibe un regalo valora más el que pidió de lo que imagina quien lo da.
• Elizabeth Dunn, Lara Aknin y Michael Norton (2008, Science): gastar dinero en otros nos hace más felices que gastarlo en nosotros mismos.

👇 ¿Tú qué regalo le harías a tu crush? ¿Y quién crees que le escribe a Mateo? Te leo en los comentarios.

#quepasariasi #crush #historiasanimadas #animacion #navidad #jxseng'''
TAGS = ['qué pasaría si', 'crush', 'regalos secretos', 'regalo de navidad', 'tu crush te da regalos', 'admiradora secreta',
        'navidad', 'historia de amor animada', 'historia animada', 'animación', 'xeno', 'sofía', 'jxseng']
json.dump({'title': T, 'description': D, 'tags': TAGS}, open(os.path.join(os.path.dirname(__file__), 'publicacion.json'), 'w'), ensure_ascii=False, indent=1)
print(len(T), 'caracteres en el título')
