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
Formato igual que v52/guion.py; quien habla: N, X, S, MT, K, MA. Rehecho el 23 dic con la ficha Blox
(estilo-nuevo/FICHA_BLOX.md): gancho con diálogo, el narrador adelanta 3 cosas, mucho diálogo de los personajes y
extras nuevos sello=, pildora=, piensa=, regla=N:texto. Sin reloj arriba (la referencia no lo usa).
"""
import json, os, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('g52', os.path.join(here, '..', 'v52', 'guion.py')); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
parse = _m.parse

L = [
 # --- 0:00 gancho en presente, con diálogo (ficha Blox §5) ---
 ('K', '¡Atención, familia! Deseo número doce de Sofía: Que Xeno…', 'sala gp | X:asustado@.3!cara S:avergonzado@.5 K:picaro@.72!senala | rot=SALA DE MATEO · 31 DIC · 11:59 P. M.; fx=brillo'),
 ('S', '¡Bruno, devuélveme eso! ¡Es privado!', 'sala pm | S:asustado@.5!arriba | fx=susto'),
 ('K', 'Uy. Se rompió el papel justo aquí. Qué pena.', 'sala pp | K:picaro@.5!senala | etq=EL DESEO… ROTO>K'),
 ('X', '¿Que Xeno qué? ¡Bruno, termina de leer!', 'sala pp | X:asustado@.5!arriba | kw=¿QUE XENO QUÉ?'),
 ('MT', 'Hermano, faltan doce segundos. ¡Agarra tus uvas!', 'sala pm | MT:asustado@.5!senala | pildora=12 UVAS · 12 SEGUNDOS'),
 ('N', 'Y te adelanto algo. Antes de que termine esta noche, vas a robar la lista equivocada, vas a esconder tu secreto en una media, y vas a decir en voz alta lo que llevas un año callando.', 'sala obj | | lista=1:La lista equivocada; lista=2:Un secreto en una media; lista=3:Decirlo en voz alta'),
 ('N', 'Seis horas antes.', 'entrada gp | | rot=CASA DE MATEO · 31 DIC · 6:00 P. M.; fx=brillo'),
 # --- la invitación ---
 ('MT', 'Hermano, emergencia. Mi mamá vio la transmisión de Nochebuena. Y dice que Bruno es un chico muy creativo.', 'entrada pm | MT:asustado@.5!celu | etq=MATEO>MT'),
 ('X', '¿Creativo? Nos grabó a todos sin permiso.', 'entrada pp | X:sorprendido@.5'),
 ('MT', 'Por eso lo invitó a cenar. Y a quedarse hasta las doce.', 'entrada pp | MT:triste@.5!cara | sello=INVITADO'),
 ('K', '¡Feliz Año Nuevo, perdedores! Traje uvas. Y traje a toda mi audiencia.', 'entrada gp | X:asustado@.3 MT:triste@.5 K:feliz@.72!celu | cartel=EN VIVO · 90 VIENDO; etq=BRUNO>K'),
 ('N', 'Y detrás de Bruno llega tu mamá con la ensalada. Y detrás de tu mamá, con una bufanda amarilla, Sofía.', 'entrada gp | MA:feliz@.36 S:sonrisa@.64 | etq=TU CRUSH>S'),
 ('S', 'Hola. Mi mamá dice que el amarillo trae suerte en Año Nuevo.', 'entrada pm | S:avergonzado@.5!saluda'),
 ('X', '¿Suerte para qué?', 'entrada pp | X:nervioso@.5 | piensa=¿PARA EL AMOR?'),
 ('S', 'No preguntes.', 'entrada pp | S:avergonzado@.5!cara | fx=corazones'),
 ('MT', 'Toma. Medias amarillas. Para la suerte en el amor. Son de mi papá, pero están lavadas.', 'sala pm | MT:picaro@.5!senala | kw=¿PARA EL AMOR?'),
 ('X', '¿Por qué las tienes en el bolsillo?', 'sala pp | X:sorprendido@.5'),
 ('MT', 'Porque te conozco.', 'sala pp | MT:picaro@.5 | pildora=MEDIAS DE LA SUERTE'),
 # --- la tradición y la hoja de ruta ---
 ('MA', 'Bueno, muchachos, la tradición de la señora. Cada uno escribe doce deseos. Uno por cada uva.', 'sala gp | MA:feliz@.3!senala X:nervioso@.55 S:feliz@.78 | regla=1:12 DESEOS · 12 UVAS'),
 ('MA', 'A medianoche nos comemos las uvas y guardamos la lista debajo del plato. Nadie la lee.', 'sala pm | MA:feliz@.5!arriba | regla=2:NADIE LEE LAS LISTAS'),
 ('K', 'Bueno. Casi nadie. Este año yo las leo todas en vivo. Es mi deseo número uno.', 'sala pp | K:picaro@.5!celu | cartel=EN VIVO · 140 VIENDO'),
 ('N', 'Seis horas. Una lista. Y en el número doce de la tuya, algo que nadie puede leer.', 'sala obj | | nota=Mis 12 deseos · Xeno; lista=1:6 horas hasta medianoche; lista=2:Que Bruno no lea tu lista'),
 ('N', 'Bueno, no escribiste nada. Llevas veinte minutos mirando el número doce.', 'sala obj | | nota=12. ...'),
 ('MT', '¿Todavía nada? Escribe: que Sofía me mire. Fácil.', 'sala pm | MT:picaro@.5!cadera'),
 ('X', '¡No grites su nombre!', 'sala pp | X:avergonzado@.5!cara | fx=susto'),
 ('N', 'Y entonces la ves. Sofía, en la esquina, escribiendo rapidísimo. Tapando el papel con el brazo. Y mirándote.', 'sala pm | S:pensando@.5 | fx=corazones'),
 ('N', 'Doblado, alcanzas a leer una sola palabra del número doce. Tu nombre.', 'sala obj | | nota=12. Que Xeno...; kw=¿YO?'),
 # --- la uva siete ---
 ('MA', '¡A la cocina! A contar uvas. Doce por persona, ni una más.', 'cocina gp | MA:feliz@.25!senala S:feliz@.5 X:nervioso@.75 | rot=COCINA · 7:00 P. M.'),
 ('S', 'Yo cuento las mías aparte. Siempre me atoro con la séptima. Todos los años.', 'cocina pm | S:avergonzado@.5 | num=7'),
 ('X', '¿Siempre la séptima?', 'cocina pp | X:sorprendido@.5'),
 ('S', 'Es una maldición. El año pasado mi abuelo me daba palmaditas mientras todos se abrazaban.', 'cocina pp | S:triste@.5!cara | pildora=LA MALDICIÓN DE LA UVA 7'),
 ('N', 'Te lo guardas. Uva siete. Por si acaso.', 'cocina obj | | num=7; kw=UVA 7'),
 # --- Bruno entrevista a Xeno (siembra: el ojo que tiembla) ---
 ('K', 'Chat, entrevista exclusiva. Xeno, ¿qué escribiste en el número doce?', 'cocina pm | K:picaro@.5!celu | cartel=EN VIVO · 180 VIENDO'),
 ('X', 'Que… que haya paz mundial.', 'cocina pp | X:nervioso@.5'),
 ('K', 'Mentira. Te tiembla el ojo izquierdo. Siempre te tiembla cuando mientes.', 'cocina pp | K:picaro@.5!senala | sello=MENTIRA'),
 ('MT', 'Es cierto. Le tembló cuando dijo que le gustaba mi corte de pelo.', 'cocina pm | MT:triste@.5!cara'),
 ('X', '¡Tu corte de pelo es precioso!', 'cocina pp | X:nervioso@.5!arriba | etq=EL OJO… TEMBLANDO>X'),
 ('S', 'A mí me gusta cuando le tiembla el ojo. Se ve honesto.', 'cocina pp | S:sonrisa@.5 | fx=corazones'),
 ('N', 'Y en ese momento, tu ojo izquierdo empieza a temblar solo.', 'cocina pp | X:avergonzado@.5!cara | kw=¡EL OJO!'),
 # --- primer intento ---
 ('N', 'Siete y media. Primer intento. Si Sofía escribió tu nombre, tienes que saber qué sigue antes que Bruno.', 'entrada gp | X:decidido@.5 | rot=ENTRADA · 7:30 P. M.'),
 ('X', 'Su lista está en el abrigo. El abrigo está en el perchero. Fácil.', 'entrada pm | X:decidido@.5!cadera | piensa=MISIÓN: EL ABRIGO'),
 ('N', 'Metes la mano. Sacas un papel. Lo abres.', 'entrada obj | | nota=Lista del súper · Leche · Pan · Uvas'),
 ('MA', 'Hijo, ¿qué haces en el abrigo de la señora?', 'entrada pm | MA:enojado@.5!cadera | sello=EQUIVOCADO'),
 ('X', 'Ehh… ¿buscando la suerte?', 'entrada pp | X:avergonzado@.5!cara'),
 ('K', 'Chat, el de la Nochebuena ahora se roba listas del súper.', 'calle pp | K:feliz@.5!celu | cartel=EN VIVO · 210 VIENDO'),
 # --- dato 1 ---
 ('N', 'Pero aquí va algo real. En dos mil catorce, Dai, Milkman y Riis estudiaron el efecto del nuevo comienzo.', 'biblio obj | | lista=1:Dai, Milkman y Riis, 2014; cartel=DATO REAL'),
 ('N', 'Las fechas que se sienten como un inicio, como el Año Nuevo, nos dan más ganas de ir por lo que queremos. Como si el calendario nos diera permiso de ser más valientes.', 'biblio obj | | lista=1:Año Nuevo; lista=2:Cumpleaños; lista=3:Empezar una semana'),
 # --- recuerdo: el lápiz ---
 ('X', 'Más valiente. No como el último día de clases.', 'sala pp | X:pensando@.5'),
 ('N', 'El último día de clases, Sofía te pidió un lápiz. Y tú, en vez de decir toma, dijiste: ¿lápiz?', 'pasillo gp | X:nervioso@.4 S:sonrisa@.62 | rot=COLEGIO · 18 DIC · RECUERDO; fx=gente'),
 ('S', 'Sí. Lápiz. Para escribir.', 'pasillo pp | S:picaro@.5 | pildora=¿LÁPIZ?'),
 # --- la cena y el juego ---
 ('K', 'Nueve de la noche. Verdad o reto, versión Año Nuevo. Sofía. Verdad. ¿Hay alguien en esta mesa en tu lista de deseos?', 'comedor gp | MT:nervioso@.25 K:picaro@.5!arriba S:feliz@.75 | rot=COMEDOR · 9:00 P. M.; cartel=EN VIVO · 300 VIENDO'),
 ('N', 'Silencio. Tu mamá deja de servir. Mateo deja de respirar.', 'comedor gp | MA:sorprendido@.3 MT:asustado@.5 X:asustado@.72 | kw=SILENCIO'),
 ('S', 'Sí. Mateo. Le deseo que apruebe matemáticas.', 'comedor pp | S:picaro@.5 | sello=MATEMÁTICAS'),
 ('MT', '¿Por qué me metes en esto?', 'comedor pp | MT:enojado@.5!arriba'),
 ('N', 'Todos se ríen. Pero cuando la vuelves a mirar, ella ya te estaba mirando. Y se pone roja hasta las orejas.', 'comedor dos | X:enamorado@.38 S:avergonzado@.62 | fx=corazones'),
 ('K', 'Xeno. Reto. Lee tu deseo número doce. En voz alta.', 'comedor pp | K:picaro@.5!senala | kw=¡EL NÚMERO DOCE!'),
 ('X', 'Ehh… ¡Que Mateo apruebe matemáticas!', 'comedor pp | X:nervioso@.5!arriba'),
 ('MT', '¡Ustedes dos son unos traidores!', 'comedor pm | MT:enojado@.5!arriba | pildora=TRAIDORES'),
 # --- segundo intento ---
 ('N', 'Diez de la noche. Segundo intento. Si no puedes leer la de ella, que por lo menos Bruno no lea la tuya.', 'cuarto gp | X:decidido@.5 | rot=CUARTO DE MATEO · 10:00 P. M.'),
 ('X', 'El lugar más seguro de la casa. Adentro de la media de la suerte. Nadie toca una media.', 'cuarto pm | X:decidido@.5!senala | piensa=ESCONDIDA'),
 ('N', 'Y bajas tranquilo. Hasta que ves a Mateo poniéndose las medias amarillas.', 'sala pm | MT:feliz@.5 | kw=¡LAS MEDIAS!'),
 ('MT', '¿Qué? Me dio frío. Y yo también necesito suerte.', 'sala pp | MT:picaro@.5!cadera'),
 ('X', 'Mateo. Mi lista está en tu pie.', 'sala pp | X:asustado@.5!cara | sello=EN SU PIE'),
 ('MT', 'Pues ahora está muy calientita.', 'sala pp | MT:feliz@.5'),
 # --- dato 2 ---
 ('N', 'Otro dato real. En dos mil dos, Norcross, Mrykalo y Blagys siguieron durante seis meses a personas que querían cambiar algo.', 'cafe obj | | lista=1:Norcross, Mrykalo y Blagys, 2002; cartel=DATO REAL'),
 ('N', 'De los que hicieron propósitos de Año Nuevo, cuarenta y seis de cada cien seguían cumpliéndolos. De los que solo lo pensaron, apenas cuatro.', 'cafe obj | | lista=1:Con propósito: 46 %; lista=2:Solo pensándolo: 4 %'),
 ('X', 'O sea que pensarlo no cuenta. Hay que decirlo.', 'sala pp | X:pensando@.5 | pildora=DECIRLO CUENTA'),
 # --- Bruno roba las listas ---
 ('K', '¡Once y media! ¡Todos afuera a ver los fuegos! Y yo me quedo con las listas. Por seguridad.', 'calle gp | K:picaro@.5!celu | rot=AFUERA · 11:30 P. M.; fx=brillo; cartel=EN VIVO · 500 VIENDO'),
 ('N', 'La de Sofía, la de tu mamá, la de la mamá de Mateo. Y la tuya, que Mateo le entregó con media y todo.', 'calle obj | | lista=1:Sofía; lista=2:Tu mamá; lista=3:Xeno (con media)'),
 ('X', '¡Mateo! ¿Le diste mi media?', 'calle pp | X:asustado@.5!arriba'),
 ('MT', '¡Me dijo que era para un concurso de medias!', 'calle pp | MT:avergonzado@.5 | sello=ENGAÑADO'),
 # --- el consejo de la mamá ---
 ('MA', 'Xeno, mijo, ¿y esa cara? Parece que vas a presentar un examen.', 'calle pm | MA:sorprendido@.5'),
 ('X', 'Mamá, ¿cómo le dijiste a papá lo que sentías?', 'calle pp | X:pensando@.5'),
 ('MA', 'En la fila del banco. Temblando. Y el muy tonto me respondió: ¿qué?', 'calle pm | MA:feliz@.5!cadera | pildora=EN LA FILA DEL BANCO'),
 ('MA', 'Así que se lo dije otra vez. Más fuerte. A veces hay que decirlo dos veces.', 'calle pp | MA:sonrisa@.5'),
 # --- tercer intento ---
 ('N', 'Once y cuarenta. Último intento. Bruno deja la bolsa en una silla para servirse sidra. Es ahora o nunca.', 'calle gp | X:decidido@.4 K:normal@.72 | fx=brillo'),
 ('N', 'Corres. Agarras la bolsa. Y te estrellas con Sofía, que venía corriendo exactamente por lo mismo.', 'calle dos | X:sorprendido@.38 S:sorprendido@.62 | fx=susto; kw=¡TÚ TAMBIÉN!'),
 ('S', '¿Tú también querías rescatar tu lista?', 'calle pp | S:sorprendido@.5'),
 ('X', 'Sí. ¿Y tú por qué quieres rescatar la tuya?', 'calle pp | X:nervioso@.5'),
 ('S', 'Porque hay algo ahí que te quería decir yo. No Bruno.', 'calle pp | S:avergonzado@.5!cara | fx=corazones'),
 ('K', '¡Gracias por traerme la bolsa, tortolitos!', 'calle pm | K:feliz@.5!arriba | fx=susto; cartel=EN VIVO · 900 VIENDO'),
 # --- volvemos al gancho ---
 ('N', 'Volvemos a donde empezamos.', 'sala gp | X:asustado@.3 S:avergonzado@.5 K:picaro@.72!senala | fx=brillo; rot=SALA DE MATEO · 11:59 P. M.'),
 ('K', '¡Deseo número doce! ¡Que Xeno…! Uy. Se rompió.', 'sala pp | K:picaro@.5!senala'),
 ('MA', '¡Las campanadas! ¡Una uva por cada una!', 'sala pm | MA:feliz@.5!arriba | num=1; kw=¡DONG!'),
 ('N', 'Cuatro. Cinco. Seis. Y Sofía se queda quieta con la séptima uva en la mano.', 'sala pp | S:asustado@.5 | num=7'),
 ('X', 'Toma. La pelé. Sin semillas.', 'sala pp | X:decidido@.5 | num=7; pildora=UVA 7 PELADA'),
 ('S', 'Ocho. Nueve. ¡Diez! ¡La pasé! ¡Por primera vez en mi vida!', 'sala dos | X:feliz@.38 S:feliz@.62!arriba | num=10; fx=corazones'),
 ('N', 'Once. Y tienes la última uva en la mano. Y el número doce de tu lista, todavía vacío. Así que no lo escribes. Lo dices.', 'sala pp | X:decidido@.5 | num=11; kw=LO DICES'),
 ('X', 'Mi deseo número doce es pasar el próximo Año Nuevo contigo. Y el siguiente. Si quieres.', 'sala dos | X:enamorado@.38 S:sorprendido@.62 | num=12; fx=corazones'),
 ('N', 'Y esta vez, el ojo no te tiembla.', 'sala pp | X:enamorado@.5 | etq=EL OJO… QUIETO>X'),
 ('S', 'Mira lo que decía el pedazo que Bruno no pudo leer.', 'sala pp | S:feliz@.5'),
 ('N', 'Que Xeno se atreva a decirme algo antes de las doce.', 'sala obj | | fx=brillo; nota=12. Que Xeno se atreva a decirme algo antes de las doce'),
 ('S', 'Llegaste justo. En la campanada doce. Pero cuenta.', 'sala pp | S:feliz@.5 | fx=corazones'),
 ('S', 'Y mira. Yo también traje medias amarillas.', 'sala pm | S:picaro@.5!senala | kw=¡AMARILLAS!'),
 # --- Bruno ---
 ('K', 'Chat… ¿por qué dicen todos por fin?', 'sala pp | K:triste@.5!celu | cartel=¡POR FIN! · 1.200 VIENDO'),
 ('MA', 'Bruno, mijo, ya leíste todas. Falta una. La tuya. Deseo número uno: que me vuelvan a invitar.', 'sala pm | MA:picaro@.5!senala | nota=1. Que me vuelvan a invitar'),
 ('K', '¡Eso era privado!', 'sala pp | K:avergonzado@.5!cara | fx=susto; sello=PRIVADO'),
 ('MT', 'Bienvenido al club, hermano.', 'sala pm | MT:feliz@.5!arriba'),
 # --- final y parte 2 ---
 ('N', 'Y así empezó tu año. Con una uva pelada y una frase que tardaste seis horas en decir.', 'plaza gp | X:feliz@.38 S:feliz@.62 | rot=1 DE ENERO · 12:05 A. M.; fx=brillo'),
 ('S', 'Oye. El seis de enero mi familia parte la Rosca de Reyes. Al que le salga el muñequito, le toca hacer los tamales. Y adivina quién va a venir.', 'cuarto pp | S:picaro@.5!celu | kw=¿PARTE 2?'),
 ('N', '¿Tú qué escribirías en tu deseo número doce? ¿Y quién crees que encuentra el muñequito? Te leo en los comentarios.', 'plaza gp | X:feliz@.38 S:feliz@.62 | fx=corazones'),
]

if __name__ == '__main__':
    out = [{'who': w, 'txt': t, **parse(p)} for w, t, p in L]
    json.dump(out, open(os.path.join(here, 'lineas.json'), 'w'), ensure_ascii=False, indent=0)
    pal = sum(len(t.split()) for _, t, _ in L)
    sets = [o['set'] for o in out]
    print(len(out), 'líneas,', pal, 'palabras,', len(set(sets)), 'decorados:', sorted(set(sets)))
