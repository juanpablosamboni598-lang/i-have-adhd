"""v56 · ¿Qué pasaría si a tu CRUSH le LLEGARA todo lo que ESCRIBES y BORRAS? 📱 (el dueño: "Has el video", 25 dic 2026).
Historia propia. Técnica de los 5 virales vistos con Gemini el 25 dic (MasterBlox, ImaginaX, YsiVerso, Ifverse) y
FICHA_BLOX. Motor `remotion/src/nuevo/videoN4.jsx`, composición V56, elenco propio; pieza nueva `chat=` (celular que
escribe y borra). Reglas: premisa en la primera frase, sin tarjeta de título ni salto atrás, 3 adelantos antes de 1:00,
plazo (viernes a las 12), diálogo la mitad o más, 5 personajes, silencios a propósito (`sil=`).
Siembra y pago: «enserio» pegado (así lo reconoce Sofía), «Hola, sopa» (gag que vuelve) y los 43 borradores de ella.
Escala: tu cuarto → tu salón → el colegio entero. Giro: ella lo sabía desde el domingo. Parte 2: a Bruno le llega
lo que borra Mateo. Buen gusto: adolescentes, nada sexual, sin besos.
Datos (verificados el 25 dic):
- Das y Kramer (2013), "Self-Censorship on Facebook", ICWSM: el 71 % de 3,9 millones de usuarios escribió algo y no lo
  publicó durante los 17 días del estudio.
- Kruger, Epley, Parker y Ng (2005), JPSP 89: en un experimento con 30 parejas, el otro acertó el tono (sarcasmo o en
  serio) cerca del 75 % de las veces oyendo la voz y el 56 % leyendo el correo (cifras de APA Monitor, feb 2006).
Formato igual que v54/guion.py; extras nuevos: chat=B:texto (escribe y borra), chat=E:texto (se envía y falla),
chat=W:texto (queda escrito), chat=L:texto (le llega a Sofía) y sil=segundos de silencio con la música cortada.
"""
import json, os, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('g52', os.path.join(here, '..', 'v52', 'guion.py')); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
parse = _m.parse

L = [
 # === 1 · GANCHO (0:00) ===
 ('N', 'Escribes: me gustas. Te da pánico. Lo borras.', 'cuarto obj | | chat=B:me gustas; rot=TU CUARTO · DOMINGO · 11:58 P. M.'),
 ('N', 'Y al otro lado de la ciudad… suena el celular de ella.', 'cuartos gp | S:sorprendido@.5!celu | sil=0.7; etq=TU CRUSH>S'),
 ('S', '¿Me gustas? ¿Quién escribió esto?', 'cuartos pp | S:avergonzado@.5!celu | chat=L:me gustas; fx=corazones'),
 ('N', 'Tú no sabes nada. Tú sigues escribiendo. Y borrando.', 'cuarto gp | X:nervioso@.5!celu'),
 ('X', 'Hola, Sofía. No, muy serio. Hola, Sofi. No, muy confianzudo.', 'cuarto pm | X:pensando@.5!celu'),
 ('X', '¿Hola, sopa? ¡Maldito corrector! ¡Borrar, borrar, borrar!', 'cuarto obj | | chat=B:Hola, sopa'),
 ('S', '¿Hola… sopa?', 'cuartos pp | S:pensando@.5!celu | kw=¿SOPA?; sil=0.5'),
 ('N', 'Todo lo que escribes y borras le llega a tu crush. Y esta semana vas a hacer llorar a un profesor, vas a perder contra un corrector, y Bruno se va a robar tus palabras.', 'pasillof gp | X:asustado@.32!cara S:sonrisa@.55 K:picaro@.76!cadera | fx=gente'),
 # === 2 · LUNES: el descubrimiento ===
 ('MT', '¡Hermano! ¡Noticia! ¡Sofía tiene un admirador secreto!', 'pasillof dos | MT:feliz@.36!arriba X:sorprendido@.66 | rot=COLEGIO · LUNES · 7:05 A. M.; etq=MATEO>MT; fx=gente'),
 ('X', '¿Qué? ¿Quién? ¿Es alto?', 'pasillof pp | X:asustado@.5 | fx=susto'),
 ('MT', 'Nadie sabe. Le llegan mensajes sin nombre. Anoche uno le dijo sopa.', 'pasillof pm | MT:picaro@.5!celu | pildora=REMITENTE: NADIE'),
 ('X', '¿Sopa?', 'pasillof pp | X:asustado@.5!cara | sil=0.8'),
 ('N', 'Hay noventa mil palabras en el diccionario. Y tú escribiste justo esa.', 'salon pp | X:nervioso@.5 | rot=TU SALÓN · 7:20 A. M.'),
 ('X', 'Mateo, tengo que probar algo. Mira a Sofía. Voy a escribir y a borrar.', 'salon dos | X:decidido@.36!celu MT:pensando@.66'),
 ('N', 'Escribes: si te llega esto, tócate la nariz. Y lo borras.', 'salon obj | | chat=B:si te llega esto, tócate la nariz'),
 ('S', 'Ay. Qué raro.', 'salon pm | S:sorprendido@.5!celu'),
 ('MT', '¡Se tocó la nariz! ¡Se la tocó! ¡Es brujería!', 'salon pm | MT:asustado@.5!senala | kw=¡LA NARIZ!; fx=susto'),
 # --- reglas ---
 ('X', 'Entonces le mando un mensaje normal y le explico todo. Listo.', 'salon pm | X:feliz@.5!celu'),
 ('N', 'Escribes: Sofía, fui yo. Y esta vez le das enviar.', 'salon obj | | chat=E:Sofía, fui yo'),
 ('N', 'No le llega. Lo envías otra vez. Tampoco. Lo envías nueve veces.', 'salon pp | X:enojado@.5!celu | sello=NO ENTREGADO'),
 ('N', 'Y ahí entiendes las reglas.', 'biblio gp | X:pensando@.36 MT:pensando@.64 | rot=BIBLIOTECA · RECREO'),
 ('N', 'Lo que borras, le llega. Sin tu nombre.', 'biblio pm | X:sorprendido@.5!celu | regla=1:LO QUE BORRAS, LLEGA'),
 ('N', 'Lo que envías, no le llega jamás.', 'biblio pm | MT:triste@.5 | regla=2:LO QUE ENVÍAS, NO LLEGA'),
 ('MT', 'O sea que solo puedes decirle la verdad… cuando te arrepientes de decirla.', 'biblio pp | MT:pensando@.5!cadera'),
 ('X', 'Eso fue profundo.', 'biblio pp | X:sorprendido@.5'),
 ('MT', 'Sí. No sé qué me pasó. Tengo hambre.', 'biblio pm | MT:normal@.5 | sello=PERDIDO'),
 # --- dato 1 ---
 ('N', 'Y no eres el único. En dos mil trece, dos investigadores miraron a casi cuatro millones de personas en Facebook.', 'biblio obj | | obj=celu; cartel=DATO REAL · Das y Kramer, 2013'),
 ('N', 'El setenta y uno por ciento escribió algo… y no lo publicó. En solo diecisiete días.', 'cafe gp | X:pensando@.5!celu | kw=71 %'),
 # === 3 · MARTES: funciona ===
 ('N', 'Martes. Descubres que borrar se te da muy bien.', 'cafe pm | X:decidido@.5!celu | rot=CAFETERÍA · MARTES · 1:00 P. M.'),
 ('X', 'Me gusta que siempre guardas la última papa para quien llega tarde. Enserio.', 'cafe obj | | chat=B:me gusta que guardas la última papa. enserio'),
 ('MT', 'Hermano, en serio se escribe separado.', 'cafe pp | MT:picaro@.5!senala | etq=GUARDA ESTO>MT'),
 ('X', '¡Nadie se fija en eso, Mateo!', 'cafe pp | X:enojado@.5'),
 ('S', 'Nadie se había fijado nunca en eso.', 'cafe pp | S:enamorado@.5!celu | fx=corazones; sil=0.5'),
 ('N', 'Tres mesas más allá, Sofía sonríe. Y sin mirar a nadie, deja una papa en la orilla del plato.', 'cafe gp | S:sonrisa@.6 X:enamorado@.28 | fx=gente,corazones'),
 ('N', 'Pero el poder no distingue. También le llega lo de tu mamá.', 'cocina gp | MA:feliz@.36 X:nervioso@.64!celu | rot=TU COCINA · 7:00 P. M.'),
 ('MA', '¡Hijo! ¿Le preguntas a tu tía si le sirvió la crema para los hongos?', 'cocina pm | MA:feliz@.5!senala'),
 ('X', '¡Mamá, no! ¡Ya lo escribí! ¿Lo borro? ¡No, no lo borro! ¡Se me borró!', 'cocina pp | X:asustado@.5!cara | fx=susto; kw=¡NOOO!'),
 ('S', '¿Te sirvió la crema… para los hongos?', 'cuartos pp | S:asustado@.5!celu | chat=L:¿te sirvió la crema para los hongos?; sil=0.7'),
 ('MA', '¿Y esa cara? ¿A quién le escribes tanto?', 'cocina pm | MA:picaro@.5!cadera'),
 ('X', 'A la tía.', 'cocina pp | X:avergonzado@.5 | sello=MENTIRA'),
 # === 4 · MIÉRCOLES: Bruno ===
 ('N', 'Miércoles. Sofía pega un cartel en el pasillo.', 'pasillof obj | | rot=PASILLO · MIÉRCOLES · 7:10 A. M.; nota=¿Quién me escribe? · Te espero el viernes'),
 ('S', 'Si eres tú, dímelo el viernes. En el festival. A las doce.', 'pasillof pp | S:nervioso@.5 | kw=VIERNES 12:00'),
 ('N', 'Es tu momento. Caminas hacia ella. Tomas aire. Abres la boca.', 'pasillof pm | X:decidido@.5'),
 ('K', '¡Fui yo!', 'pasillof pp | K:feliz@.5!arriba | kw=¡¿QUÉ?!; fx=susto; sil=0.8'),
 ('K', 'Sí, Sofía. Yo escribí todo. Lo de la papa. Lo de la nariz. Lo de… la sopa.', 'pasillof dos | K:picaro@.36!cadera S:sorprendido@.66 | etq=BRUNO, EL LADRÓN>K'),
 ('S', '¿Tú? ¿Y lo de los hongos?', 'pasillof pp | S:pensando@.5'),
 ('K', 'Eso… también. Por amor, uno cuenta todo.', 'pasillof pp | K:nervioso@.5 | sello=MENTIRA'),
 ('S', 'Entonces el viernes subes al escenario y me lo dices delante de todos.', 'pasillof pm | S:picaro@.5!senala'),
 ('K', '¡Con gusto! ¡Delante de todo el colegio!', 'pasillof pm | K:feliz@.5!arriba | cartel=EN VIVO EL VIERNES · 600 PERSONAS'),
 ('MT', 'Te robó hasta los hongos, hermano.', 'pasillof pp | MT:triste@.5'),
 # === 5 · JUEVES: el plan falla ===
 ('N', 'Jueves. Plan de emergencia: escribir y borrar la verdad.', 'patio gp | X:decidido@.4!celu MT:feliz@.64 | rot=PATIO · JUEVES · 10:00 A. M.'),
 ('X', 'Bruno miente. Borrar. ¡Bruno no es! ¡Borrar!', 'patio obj | | chat=B:Bruno miente. no es él'),
 ('N', 'Pero recuerda la regla uno. Le llega sin tu nombre.', 'patio pm | X:pensando@.5'),
 ('S', 'Bruno, ahora dice que tú mientes. ¿Te estás insultando solo?', 'patio dos | S:pensando@.36!celu K:nervioso@.66'),
 ('K', 'Es que… soy muy autocrítico.', 'patio pp | K:nervioso@.5!cadera | pildora=AUTOCRÍTICO'),
 ('X', '¡Pues pongo mi nombre! Soy Xeno. Borrar. ¿Qué? ¿Por qué dice Soy queso?', 'patio obj | | chat=B:soy queso'),
 ('MT', 'El corrector te odia.', 'patio pp | MT:picaro@.5 | sello=CORRECTOR 2 · TÚ 0'),
 ('S', '¿Soy… queso?', 'patio pp | S:feliz@.5!celu | sil=0.5'),
 ('N', 'Y en clase, el profesor confisca tu celular justo cuando estabas borrando otra cosa.', 'salon gp | X:asustado@.4!arriba | rot=TU SALÓN · 11:30 A. M.; fx=susto,gente'),
 ('N', 'Lee: gracias por no rendirte conmigo. Era para Mateo. El profesor cree que es para él. Y llora.', 'salon obj | | nota=Gracias por no rendirte conmigo'),
 ('MT', 'Nos subió un punto a todos.', 'salon pp | MT:feliz@.5!arriba | pildora=+1 PUNTO PARA TODOS'),
 # --- dato 2 ---
 ('N', 'Otro dato real. En dos mil cinco, un estudio comparó decir algo en voz alta con mandarlo por correo.', 'biblio obj | | obj=celu; cartel=DATO REAL · Kruger, Epley y otros, 2005'),
 ('N', 'Con la voz, el otro acertaba el tono tres de cada cuatro veces. Leyendo, solo el cincuenta y seis por ciento.', 'biblio pm | X:sorprendido@.5 | kw=75 % VS 56 %'),
 ('N', 'Lo que en tu cabeza suena clarísimo, en una pantalla se pierde.', 'biblio pp | X:triste@.5'),
 # --- noche del jueves ---
 ('N', 'Jueves en la noche. Escribes el mensaje más largo de tu vida.', 'cuarto gp | X:triste@.5!celu | rot=TU CUARTO · JUEVES · 11:40 P. M.'),
 ('X', 'Me da miedo que si te lo digo, ya no te rías conmigo. Enserio.', 'cuarto obj | | chat=B:me da miedo que ya no te rías conmigo. enserio; sil=0.8'),
 ('MA', 'Hijo, ¿puedo pasar? Oye. Tu papá me escribió una carta y la rompió. Yo la encontré en la basura.', 'cuarto dos | MA:sonrisa@.36 X:sorprendido@.66'),
 ('X', '¿Y qué hiciste?', 'cuarto pp | X:pensando@.5'),
 ('MA', 'La pegué con cinta. Pero me hubiera gustado más escucharla.', 'cuarto pp | MA:sonrisa@.5 | fx=corazones; sil=0.6'),
 # === 6 · VIERNES: clímax ===
 ('N', 'Viernes. Once y cincuenta y ocho. Seiscientas personas. Y Bruno con un micrófono.', 'festival gp | K:feliz@.42!arriba S:nervioso@.64 | rot=FESTIVAL DEL COLEGIO · VIERNES · 11:58 A. M.; fx=gente'),
 ('K', '¡Buenas tardes, colegio! Sofía, tú eres mi sopa. Tú eres mi queso.', 'festival pp | K:feliz@.5!senala | cartel=EN VIVO · 600 PERSONAS'),
 ('MT', '¡Haz algo! ¡Escribe! ¡Borra!', 'patio dos | MT:asustado@.36!arriba X:asustado@.66 | rot=PATIO · TÚ TODAVÍA ESTÁS AFUERA; fx=susto'),
 ('N', 'Corres. Sacas el celular. Escribes: no es él, soy yo. Y cuando vas a borrarlo…', 'pasillof obj | | chat=W:no es él, soy yo'),
 ('N', 'Batería: cero.', 'pasillof pp | X:asustado@.5!cara | kw=0 %; sil=1.0'),
 ('S', 'Bruno, una última prueba. Escribe aquí, en la pizarra: en serio.', 'festival dos | S:picaro@.64!senala K:nervioso@.38'),
 ('K', '¿En serio? Fácil. En, espacio, serio.', 'festival obj | | nota=en serio'),
 ('S', 'Separado. Qué lástima. Quien me escribe siempre lo pone junto.', 'festival pp | S:picaro@.5!cadera | sello=NO ERES TÚ'),
 ('MT', '¡Te lo dije, hermano! ¡Te lo dije!', 'festival pp | MT:feliz@.5!senala'),
 ('N', 'Subes al escenario. Seiscientas personas en silencio. Sin celular. Sin corrector. Y sin botón de borrar.', 'festival gp | S:nervioso@.62 X:decidido@.34 | sil=1.0; fx=gente'),
 ('X', 'Fui yo. Lo de la papa. Lo de la sopa. Lo de los hongos era de mi tía.', 'festival pm | X:avergonzado@.5!saluda'),
 ('X', 'Me gustas, Sofía. Y esta vez no lo voy a borrar. Enserio.', 'festival pp | X:enamorado@.5 | fx=corazones; pildora=ENSERIO · TODO JUNTO; sil=0.9'),
 # --- giro ---
 ('S', 'Ya lo sabía. Desde el domingo.', 'festival pp | S:sonrisa@.5 | kw=¡¿QUÉ?!'),
 ('X', '¿Desde el domingo? ¿Y por qué no me dijiste nada?', 'festival dos | X:sorprendido@.36 S:avergonzado@.64'),
 ('S', 'Llevo un año leyendo tus trabajos del colegio. Eres el único que escribe enserio pegado.', 'salon gp | S:feliz@.5!cadera | rot=TU SALÓN · TODO EL AÑO PASADO'),
 ('S', 'Y porque quería oírlo. No leerlo.', 'festival pp | S:enamorado@.5 | fx=corazones; sil=0.6'),
 ('N', 'Entonces te muestra su celular. Cuarenta y tres mensajes para ti. Todos sin enviar.', 'festival obj | | nota=43 borradores · Para: Xeno; fx=corazones'),
 ('S', 'A mí nadie me los entregó por accidente. Así que… hola, sopa.', 'patio gp | S:avergonzado@.62!saluda X:feliz@.36 | rot=PATIO · 12:30 P. M.; fx=corazones'),
 ('X', 'Hola, queso.', 'patio pp | X:enamorado@.5!saluda | fx=corazones'),
 # === 7 · PARTE 2 ===
 ('N', 'Y así se apaga el poder. O eso crees.', 'calle gp | X:feliz@.36 S:feliz@.62 | rot=TU CALLE · VIERNES · 9:00 P. M.'),
 ('K', '¿Quién me está escribiendo que me debe una pizza… y que me admira?', 'calle pp | K:asustado@.5!celu | chat=L:te admiro un poco, Bruno'),
 ('MT', 'Yo eso lo borré.', 'cocina pp | MT:asustado@.5!celu | kw=¿PARTE 2?; sil=0.6'),
 ('N', '¿Cuál es el mensaje que escribiste y nunca enviaste? ¿Y a quién le habría cambiado el día? Escríbelo en los comentarios. Y no lo borres.', 'calle gp | X:sonrisa@.38!saluda S:feliz@.62!saluda | fx=corazones; pildora=NO LO BORRES'),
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
