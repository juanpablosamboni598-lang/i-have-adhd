"""Título, descripción y etiquetas de v46 → v46/publicacion.json."""
import json, os
T = '¿Qué pasaría si pudieras ver cuánto te QUIEREN todos? 💗'
D = '''💗 Imagina que puedes ver cuánto te quiere cada persona… y la chica que te gusta está al 99 %. Pero tu mejor amigo, el que te conoce desde los seis años, está al 3 %. Y bajando.

Una historia animada de "¿qué pasaría si…?" con Xeno, Sofía y Mateo. La historia es ficción.

⏱️ Capítulos
0:00 Tu mejor amigo al 3 %
0:21 Los números aparecen
0:56 Sofía al 99 %
1:29 Mateo baja
2:17 Bruno al 50 %
2:56 Las pistas
3:38 El cuaderno
4:10 ¿100 %?
4:45 Desactualizado

📚 Datos del video
• En 2018, Erica Boothby y sus colegas pusieron a desconocidos a conversar: casi todos creyeron que le habían caído peor al otro de lo que de verdad le cayeron. Lo llamaron la "brecha del agrado" (revista Psychological Science).
• En 2019, Jeffrey Hall calculó que se necesitan unas 50 horas juntos para ser amigos casuales, unas 90 para ser amigos y más de 200 para un amigo cercano (Journal of Social and Personal Relationships).

👇 ¿Qué número crees que tienes con tu crush? ¿Y con tu mejor amigo? Te leo en los comentarios.

#quepasariasi #crush #mejoramigo #historiasanimadas #animacion #jxseng'''
TAGS = ['qué pasaría si', 'cuánto te quieren', 'crush', 'mejor amigo', 'historia de amor animada', 'historia animada',
        'animación', 'xeno', 'sofía', 'mateo', 'jxseng']
json.dump({'title': T, 'description': D, 'tags': TAGS}, open(os.path.join(os.path.dirname(__file__), 'publicacion.json'), 'w'), ensure_ascii=False, indent=1)
print(len(T), 'caracteres en el título')
