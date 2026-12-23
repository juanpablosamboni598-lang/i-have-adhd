"""v54 · ¿Qué pasaría si tu CRUSH escribiera TU NOMBRE en su LISTA de DESEOS de AÑO NUEVO? 🎆 — tercer video largo con
el estilo nuevo (motor `remotion/src/nuevo/videoN4.jsx`, composición V54). Sigue la parte 2 que anunció v53: la mamá de
Mateo invitó a Bruno al Año Nuevo. Tema elegido por Claude en el mismo nicho (el dueño pidió "haz el siguiente video"
el 23 dic).
Reglas del 13 dic (ANALISIS-VIRALES.md):
- Frase 1 = escena en presente con algo en juego: 11:59 p. m. del 31, Bruno tiene la lista de deseos de Sofía y lee
  en voz alta el deseo número doce: tu nombre. Salto atrás ("seis horas antes") después del pago.
- Hoja de ruta con número y plazo antes de 1:20: 12 deseos, 12 uvas, 6 horas; a medianoche Bruno lee todas las listas
  en su transmisión.
- Escala: la casa de Mateo → la familia y los invitados → la plaza entera viendo la pantalla con los fuegos.
- Siembra y pago (3): las medias amarillas de la suerte que te da Mateo (Sofía también trae algo amarillo); la uva
  número siete con la que Sofía siempre se atora (al final se la come porque Xeno le pasa la suya pelada); la lista de
  Xeno, que él nunca terminó (Bruno lee la equivocada).
- Giro: el deseo doce de Sofía es "Que Xeno se atreva a decirme algo antes de las doce". Parte 2: Rosca de Reyes.
Con buen gusto: son adolescentes; nada sexual, sin besos. Adultos presentes (la mamá de Xeno y la de Mateo).
Datos (verificados):
- Dai, Milkman y Riis (2014), Management Science 60(10): el "efecto del nuevo comienzo"; la gente busca más sus metas
  después de fechas que marcan un inicio, como el Año Nuevo.
- Norcross, Mrykalo y Blagys (2002), Journal of Clinical Psychology 58(4): a los seis meses, el 46 % de quienes
  hicieron propósitos de Año Nuevo seguían cumpliéndolos, frente al 4 % de quienes solo querían cambiar.
Formato igual que v52/guion.py; quien habla: N, X, S, MT, K, MA.
"""
import json, os, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('g52', os.path.join(here, '..', 'v52', 'guion.py')); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
parse = _m.parse

L = [
 # --- 0:00 gancho en presente (patio de Mateo, 11:59 p. m.) ---
 ('N', 'Son las once y cincuenta y nueve del treinta y uno. Bruno tiene en la mano la lista de deseos de la chica que te gusta. Y acaba de leer en voz alta el deseo número doce. Tu nombre.', 'pationo gp | X:asustado@.3!cara S:avergonzado@.5 K:picaro@.72!senala | rot=CASA DE MATEO · 31 DIC · 11:59 P. M.; reloj=11:59; fx=brillo'),
 ('K', '¡Deseo número doce! ¡Que Xeno…! Uy, se rompió el papel justo aquí.', 'pationo pp | K:picaro@.5!senala | kw=¿QUE XENO QUÉ?'),
 ('X', '¿Que Xeno qué? ¡Termina de leer!', 'pationo pp | X:asustado@.5!cara | fx=susto'),
 ('N', 'Y frente a ti, en un plato, te esperan doce uvas. Una por cada campanada. Te quedan doce segundos.', 'comedor obj | | num=12; nota=12 uvas · 12 deseos · 12 segundos'),
 ('N', 'Seis horas antes, solo querías sobrevivir a un Año Nuevo con Bruno.', 'calle gp | | rot=CASA DE MATEO · 31 DIC · 6:00 P. M.; reloj=6:00; fx=brillo'),
 # --- pago: la invitación ---
 ('N', 'Seis de la tarde. ¿Te acuerdas de la transmisión de Nochebuena? La mamá de Mateo la vio entera. Y le encantó Bruno.', 'entrada pm | MT:asustado@.5!celu | etq=MATEO>MT'),
 ('MT', 'Hermano, mi mamá dice que Bruno es un chico muy creativo. ¡Creativo! Lo invitó a cenar. Y a quedarse hasta las doce.', 'entrada pp | MT:asustado@.5!cara | kw=¡CREATIVO!'),
 ('N', 'Suena el timbre. Y en la puerta está Bruno. Con una bolsa de uvas, un gorro de fiesta y el celular ya grabando.', 'entrada pm | K:feliz@.5!celu | etq=BRUNO>K; cartel=EN VIVO · 90 VIENDO'),
 ('K', '¡Feliz Año Nuevo, familia! Traje uvas. Y traje a toda mi audiencia.', 'entrada pp | K:feliz@.5!arriba'),
 ('N', 'Detrás de él viene tu mamá con la ensalada. Y detrás de tu mamá, con una bufanda amarilla, Sofía.', 'entrada gp | MA:feliz@.36 S:sonrisa@.64 | etq=TU CRUSH>S'),
 ('S', 'Hola. Mi mamá dice que el amarillo trae suerte en Año Nuevo. No me pregunten para qué.', 'entrada pp | S:avergonzado@.5'),
 ('MT', 'Toma. Medias amarillas. Para la suerte en el amor. Son de mi papá, pero están lavadas.', 'sala pm | MT:picaro@.5!senala | kw=¿PARA EL AMOR?'),
 ('X', '¿Por qué las tienes en el bolsillo?', 'sala pp | X:sorprendido@.5'),
 ('MT', 'Porque te conozco.', 'sala pp | MT:picaro@.5'),
 # --- el plan y la hoja de ruta ---
 ('N', 'Y en la mesa de la sala, la mamá de Mateo dejó papelitos y lápices. Su tradición de cada año.', 'sala obj | | nota=Mis 12 deseos para el año nuevo'),
 ('N', 'Cada uno escribe doce deseos. Uno por cada uva. A medianoche, se comen las uvas y se guardan las listas debajo del plato.', 'sala obj | | lista=1:Escribir 12 deseos; lista=2:12 uvas a medianoche; lista=3:La lista va debajo del plato'),
 ('K', 'Y este año, yo leo todas las listas en vivo. Para mis seguidores. Es mi deseo número uno.', 'sala pp | K:picaro@.5!celu | cartel=EN VIVO · 140 VIENDO'),
 ('N', 'Así que el plan es simple. Seis horas. Una lista. La tuya, donde en el número doce escribiste algo que nadie puede leer.', 'sala gp | X:nervioso@.5!celu | lista=1:6 horas hasta medianoche; lista=2:Que Bruno no lea tu lista'),
 ('N', 'Bueno, no escribiste nada. Llevas veinte minutos mirando el número doce. Y la línea sigue vacía.', 'sala obj | | nota=12. ...'),
 ('N', 'Y entonces la ves. Sofía, en la esquina, escribiendo rapidísimo. Tapando el papel con el brazo. Y mirándote.', 'sala pm | S:pensando@.5 | fx=corazones'),
 ('N', 'Doblado, en la parte de arriba, alcanzas a leer una sola palabra del final. Xeno.', 'sala obj | | nota=12. Que Xeno...; kw=¿YO?'),
 # --- la uva siete ---
 ('N', 'Siete de la noche. La mamá de Mateo pone a todos a contar uvas en la cocina. Doce por persona.', 'cocina gp | MT:normal@.3 S:feliz@.55 X:nervioso@.78 | rot=COCINA · 7:00 P. M.; reloj=7:00'),
 ('S', 'Yo cuento las mías aparte. Siempre me atoro con la séptima. Todos los años. No sé por qué.', 'cocina pp | S:avergonzado@.5 | num=7'),
 ('X', '¿La séptima? ¿Siempre la séptima?', 'cocina pp | X:sorprendido@.5'),
 ('S', 'Es una maldición. El año pasado mi abuelo tuvo que darme palmaditas en la espalda mientras todos se abrazaban.', 'cocina pp | S:triste@.5 | kw=¡LA MALDICIÓN!'),
 ('N', 'Te lo guardas. Uva siete. Por si acaso.', 'cocina obj | | num=7; kw=UVA 7'),
 # --- primer intento ---
 ('N', 'Siete y media. Primer intento. Si Sofía escribió tu nombre, tienes que saber qué dice el resto antes que Bruno.', 'sala gp | X:decidido@.5 | rot=SALA · 7:30 P. M.; reloj=7:30'),
 ('N', 'Su lista está en el bolsillo de su abrigo. El abrigo está en el perchero. Y el perchero está junto a Bruno.', 'entrada pm | K:pensando@.5!celu'),
 ('N', 'Te acercas despacio. Metes la mano. Sacas un papel. Lo abres.', 'entrada obj | | nota=Lista del súper · Leche · Pan · Uvas'),
 ('N', 'Es la lista del súper de la mamá de Mateo. Y ella está parada justo detrás de ti.', 'entrada pp | X:asustado@.5!cara | fx=susto; kw=¡LA LISTA DEL SÚPER!'),
 ('MA', 'Hijo, ¿qué haces en el abrigo de la señora?', 'entrada pm | MA:enojado@.5!cadera'),
 ('X', 'Ehh… ¿buscando la suerte?', 'entrada pp | X:avergonzado@.5'),
 ('N', 'Y en el celular de Bruno, alguien comenta: este se roba listas del súper.', 'calle obj | | obj=celu; cartel=EN VIVO · 210 VIENDO'),
 # --- dato 1 ---
 ('N', 'Pero aquí va algo real. En dos mil catorce, Dai, Milkman y Riis estudiaron el efecto del nuevo comienzo.', 'biblio obj | | lista=1:Dai, Milkman y Riis, 2014; cartel=DATO REAL'),
 ('N', 'Las fechas que se sienten como un inicio, como el Año Nuevo o un cumpleaños, nos dan más ganas de ir por lo que queremos.', 'biblio obj | | lista=1:Año Nuevo; lista=2:Cumpleaños; lista=3:Empezar una semana'),
 ('N', 'Como si el calendario nos diera permiso de ser otra persona. Una más valiente.', 'sala pp | X:pensando@.5 | kw=MÁS VALIENTE'),
 # --- la cena y el juego ---
 ('N', 'Nueve de la noche. La cena. Y Bruno propone un juego: verdad o reto, versión Año Nuevo.', 'comedor gp | MT:nervioso@.3 K:picaro@.5!arriba S:feliz@.72 | rot=COMEDOR · 9:00 P. M.; reloj=9:00'),
 ('K', 'Sofía. Verdad. ¿Hay alguien en esta mesa que esté en tu lista de deseos?', 'comedor pp | K:picaro@.5!senala | cartel=EN VIVO · 300 VIENDO'),
 ('N', 'Silencio. Tu mamá deja de servir. La mamá de Mateo deja de masticar. Mateo deja de respirar.', 'comedor gp | MA:sorprendido@.3 MT:asustado@.5 X:asustado@.72 | kw=SILENCIO'),
 ('S', 'Sí. Mateo. Le deseo que apruebe matemáticas.', 'comedor pp | S:picaro@.5 | kw=¡MATEMÁTICAS!'),
 ('MT', '¿Por qué me metes en esto?', 'comedor pp | MT:enojado@.5!cara'),
 ('N', 'Todos se ríen. Pero cuando vuelves a mirarla, ella ya te estaba mirando a ti. Y se pone roja hasta las orejas.', 'comedor dos | X:enamorado@.38 S:avergonzado@.62 | fx=corazones'),
 ('K', 'Xeno. Reto. Lee tu deseo número doce. En voz alta.', 'comedor pp | K:picaro@.5!senala | kw=¡EL NÚMERO DOCE!'),
 ('X', 'Ehh… ¡Que Mateo apruebe matemáticas!', 'comedor pp | X:nervioso@.5'),
 ('MT', '¡Ustedes dos son unos traidores!', 'comedor pm | MT:enojado@.5!arriba'),
 # --- segundo intento ---
 ('N', 'Diez de la noche. Segundo intento. Si no puedes leer la lista de Sofía, por lo menos que Bruno no lea la tuya.', 'cuarto gp | X:decidido@.5 | rot=CUARTO DE MATEO · 10:00 P. M.; reloj=10:00'),
 ('N', 'La escondes en el lugar más seguro de la casa. Adentro de una de las medias amarillas de la suerte.', 'cuarto obj | | nota=Mis 12 deseos · Xeno; kw=ESCONDIDA'),
 ('N', 'Y bajas tranquilo. Hasta que ves a Mateo, en la sala, poniéndose las medias amarillas.', 'sala pm | MT:feliz@.5 | kw=¡LAS MEDIAS!'),
 ('MT', '¿Qué? Me dio frío. Y yo también necesito suerte.', 'sala pp | MT:picaro@.5'),
 ('N', 'Tu lista está ahora en el pie de Mateo. Y Mateo no se quita las medias ni para dormir.', 'sala obj | | lista=1:Lista de Xeno: en el pie de Mateo; kw=¡EN EL PIE!'),
 # --- dato 2 ---
 ('N', 'Otro dato real. En dos mil dos, Norcross, Mrykalo y Blagys siguieron durante seis meses a personas que querían cambiar algo.', 'cafe obj | | lista=1:Norcross, Mrykalo y Blagys, 2002; cartel=DATO REAL'),
 ('N', 'De los que hicieron propósitos de Año Nuevo, cuarenta y seis de cada cien seguían cumpliéndolos. De los que solo lo pensaron, apenas cuatro.', 'cafe obj | | lista=1:Con propósito: 46 %; lista=2:Solo pensándolo: 4 %'),
 ('N', 'Escribirlo cuenta. Decirlo cuenta todavía más. Y tú llevas seis horas sin escribir el número doce.', 'sala pp | X:pensando@.5 | kw=DECIRLO CUENTA'),
 # --- Bruno roba las listas ---
 ('N', 'Once y media. Todos salen al patio para ver los fuegos. Y Bruno pasa recogiendo las listas en una bolsa.', 'pationo gp | K:picaro@.5!celu | rot=PATIO · 11:30 P. M.; reloj=11:30; fx=brillo'),
 ('K', '¡Doscientas listas! Bueno, siete. Pero mis seguidores quieren drama.', 'pationo pp | K:feliz@.5!celu | cartel=EN VIVO · 500 VIENDO'),
 ('N', 'La de Sofía, la de tu mamá, la de la mamá de Mateo. Y la tuya, que Mateo le entregó con media y todo.', 'pationo obj | | lista=1:Sofía; lista=2:Tu mamá; lista=3:Xeno (con media)'),
 ('X', '¡Mateo! ¿Le diste mi media?', 'pationo pp | X:asustado@.5!cara'),
 ('MT', '¡Me dijo que era para un concurso de medias!', 'pationo pp | MT:avergonzado@.5'),
 # --- tercer intento ---
 ('N', 'Once y cuarenta. Último intento. Bruno deja la bolsa en una silla para servirse sidra de manzana. Es ahora o nunca.', 'pationo gp | X:decidido@.4 K:normal@.72 | reloj=11:40; fx=brillo'),
 ('N', 'Corres. Agarras la bolsa. Y te estrellas con Sofía, que venía corriendo exactamente por lo mismo.', 'pationo dos | X:sorprendido@.38 S:sorprendido@.62 | fx=susto; kw=¡TÚ TAMBIÉN!'),
 ('S', '¿Tú también querías rescatar tu lista?', 'pationo pp | S:sorprendido@.5'),
 ('X', 'Yo… sí. ¿Y tú por qué quieres rescatar la tuya?', 'pationo pp | X:nervioso@.5'),
 ('S', 'Porque hay algo escrito que te quería decir yo. No Bruno.', 'pationo pp | S:avergonzado@.5 | fx=corazones'),
 ('N', 'Y en ese momento, la bolsa se rompe. Siete listas vuelan por todo el patio. Y caen en la mano de Bruno.', 'pationo pm | K:feliz@.5!arriba | fx=susto; cartel=EN VIVO · 900 VIENDO'),
 # --- volvemos al gancho ---
 ('N', 'Volvemos a donde empezamos. Once y cincuenta y nueve.', 'pationo gp | X:asustado@.3 S:avergonzado@.5 K:picaro@.72!senala | reloj=11:59; fx=brillo'),
 ('K', '¡Deseo número doce! ¡Que Xeno…! Uy, se rompió el papel justo aquí.', 'pationo pp | K:picaro@.5!senala'),
 ('N', 'Arranca la primera campanada. Una uva. Dos. Tres. Y Bruno no puede leer lo que sigue.', 'comedor obj | | num=3; kw=¡DONG!'),
 ('N', 'Cuatro. Cinco. Seis. Y Sofía se queda quieta con la séptima uva en la mano. La maldición.', 'pationo pp | S:asustado@.5 | num=7'),
 ('N', 'Pero tú ya lo sabías. Te guardaste la séptima. Pelada. Y sin semillas. Se la cambias.', 'pationo obj | | num=7; kw=UVA 7'),
 ('N', 'Siete. Ocho. Nueve. Por primera vez en su vida, Sofía pasa la séptima uva.', 'pationo dos | X:feliz@.38 S:feliz@.62 | num=9; fx=corazones'),
 ('N', 'Diez. Once. Y tú tienes la última uva en la mano. Y el número doce de tu lista, todavía vacío.', 'pationo pp | X:decidido@.5 | num=11'),
 ('N', 'Así que no lo escribes. Lo dices.', 'pationo pp | X:decidido@.5 | kw=LO DICES'),
 ('X', 'Mi deseo número doce es pasar el próximo Año Nuevo contigo. Y el siguiente. Si quieres.', 'pationo dos | X:enamorado@.38 S:sorprendido@.62 | num=12; fx=corazones'),
 ('N', 'Doce. Los fuegos explotan. Y Sofía te enseña el pedazo que Bruno no pudo leer.', 'pationo obj | | fx=brillo; nota=12. Que Xeno se atreva a decirme algo antes de las doce'),
 ('S', 'Llegaste justo a tiempo. Bueno, en la campanada doce. Pero cuenta.', 'pationo pp | S:feliz@.5 | fx=corazones'),
 ('N', 'Y se baja la bufanda amarilla para que veas que trae puestas, igual que tú, unas medias amarillas.', 'pationo pp | S:picaro@.5 | kw=¡AMARILLAS!'),
 # --- Bruno ---
 ('N', 'En la transmisión de Bruno, los comentarios ya no dicen jajaja. Dicen: por fin.', 'pationo pm | K:triste@.5!celu | cartel=¡POR FIN! · 1.200 VIENDO'),
 ('MA', 'Bruno, mijo, ya leíste todas. Falta una. La tuya.', 'pationo pm | MA:picaro@.5!senala'),
 ('N', 'Y la mamá de Mateo la lee en voz alta. Deseo número uno de Bruno: que me vuelvan a invitar.', 'pationo obj | | nota=1. Que me vuelvan a invitar; kw=¡AWW!'),
 ('K', '¡Eso era privado!', 'pationo pp | K:avergonzado@.5!cara | fx=susto'),
 ('MT', 'Bienvenido al club, hermano.', 'pationo pm | MT:feliz@.5!arriba'),
 # --- final y parte 2 ---
 ('N', 'Y así empezó tu año. Con una uva pelada y una frase que tardaste seis horas en decir.', 'plaza gp | X:feliz@.38 S:feliz@.62 | rot=1 DE ENERO · 12:05 A. M.; fx=brillo'),
 ('N', 'Pero el seis de enero, Sofía te manda un mensaje.', 'cuarto pm | X:sorprendido@.5!celu'),
 ('S', 'Mi familia parte la Rosca de Reyes el sábado. Al que le salga el muñequito, le toca hacer los tamales. Y adivina quién va a venir.', 'cuarto pp | S:picaro@.5!celu | kw=¿PARTE 2?'),
 ('N', '¿Tú qué escribirías en tu deseo número doce? ¿Y quién crees que encuentra el muñequito en la rosca? Te leo en los comentarios.', 'plaza gp | X:feliz@.38 S:feliz@.62 | fx=corazones'),
]

if __name__ == '__main__':
    out = [{'who': w, 'txt': t, **parse(p)} for w, t, p in L]
    json.dump(out, open(os.path.join(here, 'lineas.json'), 'w'), ensure_ascii=False, indent=0)
    pal = sum(len(t.split()) for _, t, _ in L)
    sets = [o['set'] for o in out]
    print(len(out), 'líneas,', pal, 'palabras,', len(set(sets)), 'decorados:', sorted(set(sets)))
