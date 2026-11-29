"""Genera publicacion.json de v35 con capítulos sacados de timeline.json (+1,6 s del sting tras el gancho). Ejecutar desde v35/."""
import json
tl = json.load(open('timeline.json'))['scenes']; STING = 1.6
CAP = [(0, 'Día 5: la llave'), (1, 'Siete días antes'), (2, 'Encerrados'), (3, 'Día 1: el colegio es nuestro'), (4, 'Día 2: la comida'),
       (5, 'Día 3: el agua'), (6, 'Día 4: la tormenta'), (7, 'Día 5: falta una llave'), (8, 'La verdad'), (9, 'La salida')]
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
caps = '\n'.join(f"{fmt(0 if i == 0 else tl[i]['start'] + STING)} {n}" for i, n in CAP)
desc = f"""🔒 Te quedas dormido en la biblioteca el último día antes de vacaciones… y despiertas con el colegio cerrado por 7 días. Sin señal, con cuatro paquetes de galletas y con la chica que te gusta desde primero. Hasta que ves algo en su bolsillo: una llave.

Una historia animada de "¿qué pasaría si…?" con Xeno y Sofía. La historia es ficción.

⏱️ Capítulos
{caps}

📚 Dato del video
• Como regla general, una persona aguanta semanas sin comer pero solo unos tres días sin agua (es un valor aproximado: depende del calor y de la persona).

👇 Si te quedaras encerrado siete días con tu crush, ¿usarías la llave o te quedarías? Te leo en los comentarios.

#quepasariasi #crush #historiasanimadas #animacion #jxseng"""
pub = {'title': '¿Qué pasaría si te quedaras ENCERRADO 7 días en el colegio con tu crush? 🔒', 'description': desc,
       'tags': ['qué pasaría si', 'crush', 'mi crush', 'encerrado con mi crush', 'encerrado en el colegio', 'historia animada', 'animación', 'historias de amor', 'xeno', 'sofía', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(desc)
