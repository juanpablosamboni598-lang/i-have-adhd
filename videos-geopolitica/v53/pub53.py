"""Título, descripción y etiquetas de v53 → v53/publicacion.json (mismo formato que v52/pub52.py).
Los capítulos se calculan desde plan_audio.json (tiempos reales de la voz)."""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(here, 'lineas.json'))); V = json.load(open(os.path.join(here, 'plan_audio.json')))['voces']
CAP = [('Son las once y cincuenta y nueve', 'Las 11:59 de la Nochebuena'), ('Seis de la tarde. Suena el timbre', '6:00 p. m.: Sofía en tu puerta'),
       ('Y el plan está en la mesa', 'La caja "NO ABRIR"'), ('Seis y media. Cocina', 'Las galletas que siempre se queman'),
       ('Es un suéter navideño', 'El suéter de la abuela'), ('Siete y media. Primer intento', 'Primer intento: debajo de la cama'),
       ('Ocho y media. La cena', 'Bruno transmite en vivo'), ('Nueve en punto', 'Mímica en familia'),
       ('Nueve y media. Segundo intento', 'Segundo intento: enterrarla en la nieve'), ('Diez y media', 'Sofía abre la caja'),
       ('Once y media. Último intento', 'Último intento: 212 personas viendo'), ('Volvemos a donde empezamos', 'Play: el acto del kínder'),
       ('Y así terminó la Nochebuena', '¿Parte 2?')]
def t(pref):
    i = next(j for j, l in enumerate(L) if l['txt'].startswith(pref)); a = 0 if i == 0 else V[i]['a']
    return f'{int(a // 60)}:{int(a % 60):02d}'
caps = '\n'.join(f'{t(p)} {n}' for p, n in CAP)
T = '¿Qué pasaría si tu CRUSH pasara la NOCHEBUENA en TU CASA? 🎄'
D = f'''🎄 Son las 11:59 de la Nochebuena. Tu mamá acaba de darle play al video más vergonzoso de tu vida… y la chica que te gusta está sentada en tu sofá. Tienes 6 horas para esconder una caja que dice NO ABRIR.

Una historia animada de "¿qué pasaría si…?" con Xeno, Sofía, Mateo, Bruno y la mamá de Xeno. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Datos del video
• Elliot Aronson, Ben Willerman y Joanne Floyd (1966, Psychonomic Science): el "efecto del tropiezo". Alguien que hace bien las cosas cae mejor después de un error torpe.
• Robert Zajonc (1968, Journal of Personality and Social Psychology): el efecto de mera exposición. Lo que vemos más seguido nos termina gustando más.

👇 ¿Qué video de tu infancia jamás dejarías que vieran? ¿Y quién sobrevive al Año Nuevo con Bruno? Te leo en los comentarios.

#quepasariasi #crush #historiasanimadas #animacion #navidad #nochebuena #jxseng'''
TAGS = ['qué pasaría si', 'crush', 'nochebuena', 'navidad con tu crush', 'tu crush en tu casa', 'video vergonzoso',
        'navidad', 'historia de amor animada', 'historia animada', 'animación', 'xeno', 'sofía', 'jxseng']
json.dump({'title': T, 'description': D, 'tags': TAGS}, open(os.path.join(here, 'publicacion.json'), 'w'), ensure_ascii=False, indent=1)
print(len(T), 'caracteres en el título'); print(caps)
