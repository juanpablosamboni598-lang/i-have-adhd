"""v56 · ¿Qué pasaría si a tu CRUSH le LLEGARA todo lo que ESCRIBES y BORRAS? 📱 (el dueño: "Has el video", 25 dic 2026).
Historia propia. Técnica de los 5 virales vistos con Gemini el 25 dic (MasterBlox, ImaginaX, YsiVerso, Ifverse) y
FICHA_BLOX. Motor `remotion/src/nuevo/videoN4.jsx`, composición V56, elenco propio; pieza nueva `chat=` (celular que
escribe y borra). Reglas: premisa en la primera frase, sin tarjeta de título ni salto atrás, 3 adelantos antes de 1:00,
plazo (viernes a las 12), diálogo la mitad o más, 5 personajes, silencios a propósito (`sil=`).
Rehecho el 25 dic con la crítica del subagente `critico-viral` (.claude/agents/critico-viral.md): caras en el primer cuadro,
regla a los ~0:12, plazo antes de 0:45, «enserio» sembrado en el primer mensaje, sin escena del profesor ni segundo dato,
y Xeno sube al escenario ANTES de que Bruno caiga.
Siembra y pago: «enserio» pegado, «Hola, sopa» y «soy queso», batería 4 %. Escala: tu cuarto → tu salón → 600 personas.
Giro: ella lo sabía desde el domingo. Parte 2: ahora le llega a todos. Buen gusto: adolescentes, nada sexual, sin besos.
Datos (verificados el 25 dic):
- Das y Kramer (2013), "Self-Censorship on Facebook", ICWSM: el 71 % de 3,9 millones de usuarios escribió algo y no lo
  publicó durante los 17 días del estudio.
Formato igual que v54/guion.py; extras nuevos: chat=B:texto (escribe y borra), chat=E:texto (se envía y falla),
chat=W:texto (queda escrito), chat=L:texto (le llega a Sofía) chat=C:bien>mal (el corrector lo cambia), chat=P:texto (batería al 1 %), chat=D:texto (borrador de ella), pizarra=TEXTO:quién, set2= (pantalla dividida),
musica=juego|tension|minimo|climax (cambia la base) y sil=segundos de silencio con la música cortada.
"""
import json, os, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('g52', os.path.join(here, '..', 'v52', 'guion.py')); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
parse = _m.parse

L = [
 # === 1 · GANCHO (0:00–0:45) ===
 ('N', 'Escribes: me gustas. Enserio. Y lo borras.', 'cuarto pp | X:nervioso@.36!celu | chat=B:me gustas. enserio; musica=juego'),
 ('X', '¡Uf! Nadie lo va a leer.', 'cuarto pp | X:feliz@.5!celu | sil=0.2'),
 ('S', '¿Me gustas? ¿Enserio?', 'cuartos pp | S:avergonzado@.36!celu | chat=L:me gustas. enserio; fx=corazones; etq=TU CRUSH>S'),
 ('N', 'Todo lo que borras le llega a tu crush. Sin tu nombre.', 'cuarto split | X:asustado@.25!celu S:sorprendido@.75!celu | set2=cuartos; pildora=LO QUE BORRAS, LLEGA'),
 ('X', 'Hola, Sofí… ¿Sopa? ¡Maldito corrector! ¡Borrar!', 'cuarto pp | X:asustado@.36!celu | chat=C:Hola, Sofí>Hola, sopa'),
 ('S', '¿Sopa?', 'cuartos pp | S:pensando@.5!celu | kw=¿SOPA?; sil=0.5'),
 ('MT', '¡Hermano! ¡A Sofía le escribe un admirador secreto! ¡Anoche le dijo sopa!', 'cafe dos | MT:feliz@.36!arriba X:sorprendido@.66 | rot=CAFETERÍA · LUNES · 7:05 A. M.; fx=gente'),
 ('X', '¿Sopa?', 'cafe pp | X:asustado@.5!cara | sil=0.6'),
 ('S', 'Que me lo diga el viernes. En el festival.', 'pasillof gp | S:decidido@.5!senala | fx=gente; kw=VIERNES 12:00'),
 ('S', 'Delante de todos.', 'pasillof pp | X:asustado@.5!cara | fx=susto'),
 ('N', 'Seiscientas personas. Cuatro días.', 'festival gp | X:nervioso@.5 | fx=gente; kw=4 DÍAS'),
 ('N', 'Y el miércoles, alguien va a jurar que fue él.', 'festival pm | K:picaro@.5!cadera | fx=silueta; sello=¿QUIÉN?'),
 # === 2 · LUNES: la prueba y las reglas ===
 ('X', 'Mateo… creo que la sopa es mía.', 'salon dos | X:avergonzado@.36 MT:sorprendido@.66 | rot=TU SALÓN · 7:20 A. M.'),
 ('X', 'Mira a Sofía. Voy a escribir: si te llega esto, tócate la nariz. Y lo borro.', 'salon obj | | chat=B:si te llega esto, tócate la nariz'),
 ('S', 'Ay. Qué raro.', 'salon pp | S:pensando@.5!nariz | sil=0.3'),
 ('MT', '¡Se tocó la nariz! ¡Se la tocó! ¡Es brujería!', 'salon pm | MT:asustado@.5!senala | kw=¡LA NARIZ!; fx=susto'),
 ('X', 'Entonces le escribo la verdad, le doy enviar, y listo.', 'biblio pm | X:feliz@.5!celu | rot=BIBLIOTECA · RECREO'),
 ('N', 'No le llega. Lo envías nueve veces. Nada.', 'biblio obj | | chat=E:Sofía, fui yo'),
 ('MT', 'O sea que solo puedes decirle la verdad… cuando te arrepientes de decirla.', 'biblio pp | MT:pensando@.5!cadera | regla=2:LO QUE ENVÍAS, NO LLEGA'),
 ('X', '¡Pues borro mi nombre! Soy Xeno. ¿Qué? ¿Soy queso?', 'biblio obj | | chat=B:soy queso'),
 ('S', '¿Soy… queso?', 'patio pp | S:feliz@.5!celu | sil=0.5'),
 ('MT', 'Regla tres: el corrector te odia.', 'biblio pp | MT:picaro@.5 | regla=3:EL CORRECTOR TE ODIA'),
 # === 3 · MARTES: funciona ===
 ('N', 'En Facebook, siete de cada diez escribieron algo y no lo publicaron.', 'cafe gp | X:pensando@.36!celu MT:pensando@.64!celu | cartel=7 DE CADA 10 · Das y Kramer, 2013; fx=gente'),
 ('X', 'Me gusta que guardas la última papa para quien llega tarde. Enserio.', 'cafe obj | | rot=CAFETERÍA · MARTES · 1:00 P. M.; chat=B:me gusta que guardas la última papa. enserio'),
 ('MT', 'Hermano, en serio va separado. Te lo tachan en todas las tareas.', 'cafe pp | MT:picaro@.5!senala'),
 ('X', '¡Nadie se fija en eso, Mateo!', 'cafe pp | X:enojado@.5'),
 ('S', 'Nadie se había fijado nunca en eso.', 'cafe pp | S:enamorado@.5!celu | fx=corazones; sil=0.5'),
 ('N', 'Tres mesas más allá, sin mirar a nadie, deja una papa en la orilla del plato.', 'cafe obj | | obj=papa; etq=LA ÚLTIMA>obj'),
 ('X', 'La papa.', 'cafe pp | X:enamorado@.5!cara | fx=corazones'),
 ('N', 'Pero el poder no distingue. También le llega lo de tu mamá.', 'cocina gp | MA:feliz@.36 X:nervioso@.64!celu | rot=TU COCINA · 7:00 P. M.'),
 ('MA', '¡Hijo! ¿Le preguntas a tu tía si le sirvió la crema para los hongos?', 'cocina pm | MA:feliz@.5!senala'),
 ('X', '¡Ya lo escribí! ¿Lo borro? ¡No, no lo borro! ¡Se me borró!', 'cocina pp | X:asustado@.5!cara | fx=susto; kw=¡NOOO!'),
 ('S', '¿Te sirvió la crema… para los hongos?', 'cuartos pp | S:asustado@.36!celu | chat=L:¿te sirvió la crema para los hongos?; sil=0.7'),
 ('MA', '¿Y esa cara? ¿A quién le escribes tanto?', 'cocina pm | MA:picaro@.5!cadera'),
 ('X', 'A la tía.', 'cocina pp | X:avergonzado@.5 | sello=MENTIRA'),
 # === 4 · MIÉRCOLES: Bruno te roba ===
 ('N', 'Miércoles. Por fin te decides. Caminas hacia ella. Tomas aire.', 'pasillof gp | X:decidido@.34 S:sonrisa@.64 | rot=PASILLO · MIÉRCOLES · 7:10 A. M.; fx=gente'),
 ('K', '¡Fui yo!', 'pasillof pp | K:feliz@.5!arriba | kw=¡¿QUÉ?!; fx=susto; sil=0.8; musica=tension'),
 ('X', 'No… fui…', 'pasillof pp | X:asustado@.5'),
 ('N', 'Abres la boca. No sale nada. Y suena el timbre.', 'pasillof pp | X:triste@.5 | sello=0 PALABRAS'),
 ('K', 'Sí, Sofía. Yo escribí todo. Lo de la papa. Lo de la nariz. Lo de… la sopa.', 'salon dos | K:picaro@.36!cadera S:sorprendido@.66 | etq=BRUNO, EL LADRÓN>K'),
 ('S', '¿Tú? ¿Y lo de los hongos?', 'salon pp | S:pensando@.5'),
 ('K', 'Eso… también. Por amor, uno cuenta todo.', 'salon pp | K:nervioso@.5 | sello=MENTIRA'),
 ('S', 'Entonces el viernes subes al escenario y me lo dices delante de todos.', 'salon pm | S:picaro@.5!senala'),
 ('K', '¡Con gusto! ¡Y en vivo!', 'salon pm | K:feliz@.5!arriba | cartel=EN VIVO EL VIERNES · 600 PERSONAS'),
 ('MT', 'Lo de la papa se lo conté yo, hermano. Los hongos se los robó solito.', 'pasillof dos | MT:avergonzado@.36 X:enojado@.66'),
 # === 5 · JUEVES: todo falla ===
 ('N', 'Jueves. Plan de emergencia: borrar la verdad.', 'patio gp | X:decidido@.4!celu MT:feliz@.64 | rot=PATIO · JUEVES · 10:00 A. M.; pildora=FALTA 1 DÍA'),
 ('X', '¡Bruno miente! ¡Borrar!', 'patio obj | | chat=B:Bruno miente. no es él'),
 ('S', 'Bruno, ahora dice que tú mientes. ¿Te estás insultando solo?', 'patio dos | S:pensando@.36!celu K:nervioso@.66'),
 ('K', 'Es que… soy muy autocrítico.', 'patio pp | K:nervioso@.5!cadera | pildora=AUTOCRÍTICO'),
 ('X', 'Le doy una pista: mi nombre empieza con equis. ¡No! ¡Corrector, no!', 'patio obj | | chat=B:mi hambre empieza con pizza'),
 ('S', '¿Mi hambre empieza con pizza? Mateo, ¿esto es tuyo?', 'patio dos | S:picaro@.36!celu MT:sorprendido@.66'),
 ('MT', '¡Yo no fui! Pero respeto el mensaje.', 'patio pp | MT:asustado@.5!arriba | sello=CORRECTOR 3 · TÚ 0'),
 ('MA', 'Hijo, carga ese celular, que no te va a durar.', 'cuarto dos | MA:sonrisa@.36 X:triste@.66!celu | rot=TU CUARTO · JUEVES · 11:40 P. M.; pildora=BATERÍA 4 %; musica=minimo'),
 ('X', 'Ahorita, mamá.', 'cuarto pp | X:triste@.5!celu'),
 ('X', 'Me da miedo que si te lo digo, ya no te rías conmigo. Enserio.', 'cuarto obj | | chat=B:me da miedo que ya no te rías conmigo. enserio; sil=0.8'),
 ('MA', 'Tu papá me escribió una carta y la rompió. Yo la encontré en la basura.', 'cuarto dos | MA:sonrisa@.36 X:sorprendido@.66'),
 ('X', '¿Y qué hiciste?', 'cuarto pp | X:pensando@.5'),
 ('MA', 'La pegué con cinta. Pero me hubiera gustado más escucharla.', 'cuarto pp | MA:sonrisa@.5 | fx=corazones; sil=0.7'),
 # === 6 · VIERNES: clímax (Xeno arriesga ANTES de que Bruno caiga) ===
 ('N', 'Viernes. Once y cincuenta y ocho. Seiscientas personas. Y Bruno con un micrófono.', 'festival gp | K:feliz@.42!arriba S:nervioso@.64 | rot=FESTIVAL DEL COLEGIO · VIERNES · 11:58 A. M.; fx=gente; musica=climax'),
 ('K', '¡Buenas tardes, colegio! Sofía, tú eres mi sopa. Tú eres mi queso.', 'festival pp | K:feliz@.5!senala | cartel=EN VIVO · 600 PERSONAS'),
 ('MT', '¡Haz algo! ¡Escribe! ¡Borra!', 'patio dos | MT:asustado@.36!arriba X:asustado@.66 | rot=PATIO · TÚ TODAVÍA ESTÁS AFUERA; fx=susto'),
 ('N', 'Corres. Escribes: no es él, soy yo. Vas a borrarlo…', 'pasillof obj | | chat=P:no es él, soy yo'),
 ('N', 'Batería: cero.', 'pasillof pp | X:asustado@.5!cara | kw=0 %; sil=1.0'),
 ('N', 'Sin celular. Sin corrector. Sin botón de borrar. Subes.', 'festival gp | X:decidido@.2 K:sorprendido@.46 S:sorprendido@.72 | fx=gente'),
 ('X', '¡Para! Fui yo.', 'festival pp | X:decidido@.5!senala | sil=1.0'),
 ('K', '¡Mentira! ¡Lo dice por envidia!', 'festival pm | K:enojado@.5!senala | fx=gente'),
 ('S', 'Uno de los dos miente. Escriban aquí: en serio.', 'festival pp | S:decidido@.5!senala | kw=LA PRUEBA'),
 ('K', '¿En serio? Fácil. En, espacio, serio.', 'festival obj | | pizarra=EN SERIO:BRUNO'),
 ('N', 'Y tú escribes lo de siempre.', 'festival obj | | pizarra=ENSERIO:XENO; sil=1.0'),
 ('S', 'Pegado. Como en todos mis mensajes.', 'festival pp | S:picaro@.5!celu | kw=ENSERIO'),
 ('K', '¿Perdí… por escribir bien?', 'festival pp | K:triste@.5!cara | sello=NO FUE ÉL; sil=0.4'),
 ('X', 'Me gustas, Sofía. Y esto no lo voy a borrar.', 'festival pp | X:enamorado@.5 | fx=corazones; sil=0.9'),
 # --- giro ---
 ('S', 'Ya lo sabía. Desde el domingo.', 'festival pp | S:sonrisa@.5 | kw=¡¿QUÉ?!'),
 ('S', 'Todo el año me tocó corregir tus tareas. Nadie más escribe enserio pegado.', 'salon obj | | pizarra=enserio:TAREA DE XENO; rot=TU SALÓN · TODO EL AÑO'),
 ('X', '¿Y por qué no me dijiste nada?', 'festival dos | X:sorprendido@.36 S:avergonzado@.64'),
 ('S', 'Porque quería oírlo. No leerlo.', 'festival pp | S:enamorado@.5 | fx=corazones; sil=0.6'),
 ('S', 'Y porque yo también te escribía… y lo borraba. Este es mi borrador cuarenta y tres.', 'patio obj | | chat=D:hola, sopa. me gustas; rot=PATIO · 12:30 P. M.; musica=juego'),
 ('X', 'Hola, queso.', 'patio gp | X:enamorado@.38!saluda S:feliz@.62!saluda | fx=corazones'),
 # === 7 · PARTE 2 ===
 ('N', 'Nueve de la noche. Seiscientos celulares suenan a la vez.', 'calle gp | X:asustado@.36!celu S:asustado@.62!celu | rot=TU CALLE · VIERNES · 9:00 P. M.; fx=susto; musica=tension'),
 ('K', '¿Quién me debe una pizza… y me admira un poco?', 'calle pp | K:sorprendido@.36!celu | chat=L:te debo una pizza. te admiro un poco, Bruno'),
 ('MT', 'Eso… yo lo borré.', 'cocina pp | MT:asustado@.5!celu | kw=¿PARTE 2?; sil=0.5'),
 ('N', 'Ahora lo que borras le llega a todos.', 'calle gp | X:asustado@.36!cara S:asustado@.62!celu | fx=gente'),
 ('N', 'Y a Sofía le quedan cuarenta y dos borradores.', 'cuartos pp | S:asustado@.5!cara | kw=¡42!; fx=susto'),
 ('N', '¿Qué mensaje escribiste y nunca enviaste? Escríbelo. Y no lo borres.', 'cuarto dos | X:sonrisa@.36!senala MT:feliz@.66!saluda | pildora=NO LO BORRES'),
]

if __name__ == '__main__':
    out = [{'who': w, 'txt': t, **parse(p)} for w, t, p in L]
    json.dump(out, open(os.path.join(here, 'lineas.json'), 'w'), ensure_ascii=False, indent=0)
    pal = sum(len(t.split()) for _, t, _ in L); sets = [o['set'] for o in out]
    dial = sum(len(t.split()) for w, t, _ in L if w != 'N')
    seg = pal * 497.7 / 1194 + sum(float(o.get('sil', 0)) for o in out)
    r = 1; mx = 1
    for a, b in zip(sets, sets[1:]): r = r + 1 if a == b else 1; mx = max(mx, r)
    print(len(out), 'líneas,', pal, 'palabras, diálogo', f'{100*dial/pal:.0f} %,', len(set(sets)), 'decorados, máx. seguidas', mx, f'; estimado {seg/60:.1f} min')
