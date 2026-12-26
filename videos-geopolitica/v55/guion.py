"""v55 · ¿Qué pasaría si tu PRIMERA CITA con tu CRUSH se REPITIERA 12 VECES? 🎡 — APROBADO por el dueño el 26 dic 2026; voces de sus amigos. Líneas pulidas con critico-viral antes de grabar
(encargo del 25 dic 2026: misma fórmula de las referencias, pero mejor). Análisis: referencias/ANALISIS_BLOX_3.md.
Historia propia: Mateo le compra a Xeno un boleto viejo de feria. La cita se repite cada noche a las diez; a la doce,
lo que pase se queda. Giro: el boleto es VÁLIDO PARA DOS y Sofía se acuerda de todo desde el principio.
Siembra → pago: la letra chiquita del boleto (0:45 → 6:00) · Sofía esquiva el helado antes que él · Sofía se calla justo
antes de las diez · «La verdad es que yo…» · el helado de Mateo · el «¡Perdedor!» de Bruno · la canción de los grillos ·
la mamá en la taquilla.
Mejoras contra las referencias: M1 premisa pagada antes de 0:15 y sin tarjeta de título; M2 planos cortos desde el
segundo 0; M3 cuatro silencios a propósito y música por actos; M4 diálogo primero, narrador corto; M5 cierre con sorpresa.
Con buen gusto: adolescentes en una feria, adultos cerca, nada sexual, sin besos.
Datos (verificados el 25 dic):
- Huang, Yeomans, Brooks, Minson y Gino (2017), J. of Personality and Social Psychology 113(3): en citas rápidas, quienes
  hacían más preguntas de seguimiento conseguían más segundas citas. Hay una crítica publicada (Kluger y Malloy, 2019) y
  respuesta de los autores: se dice «un estudio encontró», no «está demostrado».
Formato igual que v52/guion.py. Decorados nuevos: feria, lluvia, taquilla, dulces, tiro, noria,
espejos, trasera y manana (`remotion/src/nuevo/feria.jsx`). `sil=N` = silencio de N s.
"""
import json, os, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('g52', os.path.join(here, '..', 'v52', 'guion.py')); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
parse = _m.parse

L = [
 # === 1 · GANCHO (0:00–0:35) cita 11: Xeno adivina todo… menos una frase ===
 ('X', 'Cita once. A Mateo se le cae el helado en tres, dos, uno…', 'feria gp | X:decidido@.34 MT:feliz@.6 S:sonrisa@.8 | num=11; rot=FERIA DEL PUEBLO · 5:07 P. M.'),
 ('MT', '¡Mi helado!', 'dulces pm | MT:triste@.5!arriba | fx=susto; obj=helado'),
 ('X', 'Ahora Bruno me grita perdedor.', 'feria pp | X:picaro@.5'),
 ('K', '¡Perdedor! Oye… ¿cómo supiste?', 'tiro pm | K:sorprendido@.5!celu | cartel=EN VIVO · 60 VIENDO'),
 ('X', 'Y Sofía me pregunta si estoy nervioso.', 'feria dos | X:feliz@.35 S:sonrisa@.65'),
 ('S', 'Xeno… hoy no te subas a la rueda.', 'feria pp | S:asustado@.5 | kw=¿QUÉ?; sil=0.9'),
 ('N', 'Ya viviste esta cita diez veces. Y Sofía nunca había dicho eso.', 'feria pp | X:asustado@.5!cara | num=11'),
 ('N', 'Solo te queda una más. Y esa se queda para siempre. Ah, y alguien te está mintiendo.', 'noria gp | X:nervioso@.38 S:pensando@.62 | pildora=QUEDA 1 CITA; num=11'),
 # === 2 · CITA 1 (0:35–1:45) ===
 ('N', 'Diez citas antes.', 'manana gp | X:pensando@.35 | rot=TU CUARTO · 2 DE ENERO · 7:00 A. M.; num=1'),
 ('MT', '¡Hermano! ¡Hoy es tu primera cita con Sofía!', 'manana dos | MT:feliz@.38!arriba X:nervioso@.66 | etq=MATEO>MT'),
 ('MT', 'Te compré el boleto de la feria.', 'manana pm | MT:feliz@.5!senala'),
 ('X', '¿Por qué dice mitad de precio?', 'manana pp | X:pensando@.5!celu'),
 ('MT', 'Venía de la caja de cosas perdidas. Soy buen amigo, pero tacaño.', 'manana pm | MT:picaro@.5!cadera | sello=MITAD DE PRECIO'),
 ('N', 'Doce casillas. Y abajo, una letra chiquita que no lees. Nadie la lee.', 'manana obj | | obj=boleto; etq=¿QUÉ DICE?>obj'),
 ('N', 'Cinco de la tarde. Llega Sofía. Tú solo tienes que decir hola.', 'feria gp | S:sonrisa@.62 X:nervioso@.36 | rot=FERIA DEL PUEBLO · 5:00 P. M.; etq=TU CRUSH>S'),
 ('MA', 'Buenas tardes, joven. Una mitad para ti y otra para ella. ¡Ay! Tu papá y yo tuvimos uno igualito.', 'taquilla pm | MA:sorprendido@.5 | rot=LA TAQUILLA · TU MAMÁ ES VOLUNTARIA'),
 ('X', 'Mamá, haz como que no me conoces.', 'taquilla pp | X:avergonzado@.5!cara'),
 ('MA', '¿Quién dijo eso? ¡Que se divierta, desconocido! ¡Ponte la chaqueta!', 'taquilla pm | MA:feliz@.5!saluda | pildora=DESCONOCIDO CON CHAQUETA'),
 ('X', '¡Feliz cumpleaños!', 'feria pp | X:asustado@.5!saluda | kw=¿CUMPLEAÑOS?'),
 ('S', 'No es mi cumpleaños.', 'feria pp | S:sonrisa@.5'),
 ('X', 'Por si acaso.', 'feria pp | X:avergonzado@.5!cara'),
 ('MT', '¡No se preocupen por mí! Yo solo vine por el hel… ¡No!', 'dulces pm | MT:asustado@.5!arriba | fx=susto; obj=helado'),
 ('N', 'Cinco y siete. El helado le cae encima a Sofía.', 'dulces dos | MT:asustado@.35!arriba S:sorprendido@.65 | sello=5:07'),
 ('K', '¡Chat, la primera cita más triste del año! ¡Perdedor!', 'dulces pm | K:picaro@.5!celu | etq=BRUNO>K; cartel=EN VIVO · 60 VIENDO'),
 ('S', '¿Estás nervioso?', 'dulces pp | S:sonrisa@.5'),
 ('N', 'A las ocho, pierdes contra un pato de plástico.', 'tiro gp | X:enojado@.35!senala S:feliz@.65 | rot=TIRO AL PATO · 8:00 P. M.; pildora=PATO 9 · TÚ 0'),
 ('S', 'Xeno, van nueve. El pato se ve cansado.', 'tiro pp | S:picaro@.5!cadera'),
 ('X', 'Está arreglado. Ese pato entrena.', 'tiro pp | X:enojado@.5!cadera'),
 ('N', 'Y a las diez, arriba de la rueda, ella por fin te mira.', 'noria gp | X:nervioso@.38 S:sonrisa@.62 | rot=LA RUEDA · 9:59 P. M.; fx=corazones'),
 ('S', 'Xeno, la verdad es que yo…', 'noria pp | S:avergonzado@.5 | apagon=1; sil=1.2'),
 ('N', 'Siete de la mañana.', 'manana pp | X:asustado@.5 | num=2; fx=susto'),
 ('MT', '¡Hermano! ¡Hoy es tu primera cita con Sofía!', 'manana pm | MT:feliz@.5!arriba'),
 ('X', '¿Otra vez?', 'manana pp | X:sorprendido@.5'),
 ('MT', '¿Cómo que otra vez? ¿Con quién más saliste?', 'manana pp | MT:sorprendido@.5!cara'),
 # === 3 · REGLAS (1:45–2:15) ===
 ('N', 'El boleto tiene un hueco. Ayer no lo tenía.', 'manana obj | | obj=boleto2'),
 ('N', 'A las diez, el día se repite.', 'noria gp | | regla=1:A LAS 10, TODO SE REPITE'),
 ('N', 'Nadie se acuerda. Solo tú.', 'feria gp | MT:feliz@.3 K:picaro@.5 S:sonrisa@.72 | regla=2:SOLO TÚ TE ACUERDAS'),
 ('N', 'Y la cita doce se queda así para siempre.', 'feria gp | X:decidido@.5 | regla=3:LA 12 ES PARA SIEMPRE'),
 ('X', 'O sea que tengo once borradores. ¡Es el mejor boleto del mundo!', 'feria pm | X:feliz@.5!arriba | pildora=11 BORRADORES'),
 # === 4 · LAS CITAS PERFECTAS (2:15–4:05) ===
 ('N', 'Cita dos. Ya sabes cuándo cae el helado, así que la apartas.', 'dulces dos | X:decidido@.36!senala S:sonrisa@.64 | num=2'),
 ('K', '¡Oye! ¡Me cayó a mí! ¡Este peinado cuesta!', 'dulces pp | K:enojado@.5!arriba | sello=5:07'),
 ('N', 'Raro. Sofía se movió antes que tú.', 'dulces pp | S:pensando@.5 | etq=¿ANTES?>S'),
 ('X', 'Cita tres. ¿Cuál es tu canción favorita?', 'feria pm | X:feliz@.5 | num=3'),
 ('S', 'La de los grillos. La cantaba mi abuela en el patio.', 'feria pp | S:sonrisa@.5'),
 ('N', 'Te lo aprendes todo: la canción, el color favorito, el chiste que le da risa.', 'cuarto gp | X:decidido@.4!cadera | rot=TU CUARTO · 7:05 A. M.'),
 ('N', 'Cita cuatro. Le tocas su canción. Con trompeta.', 'feria gp | X:decidido@.4!celu S:sorprendido@.66 | num=4; obj=trompeta'),
 ('S', '¿Desde cuándo tocas la trompeta?', 'feria pp | S:sorprendido@.5'),
 ('X', 'Desde nunca.', 'feria pp | X:nervioso@.5 | pildora=SE NOTA'),
 ('MA', '¿Quién le está pisando la cola a un gato?', 'taquilla pp | MA:asustado@.5!cara'),
 ('N', 'Cita cinco. Cuarenta y seis intentos después, le ganas al pato.', 'tiro gp | X:feliz@.38!arriba S:feliz@.66 | num=5; kw=¡POR FIN!'),
 ('N', 'Premio: un pato gigante.', 'tiro obj | | obj=pato; pildora=NO CABE EN LA RUEDA'),
 ('N', 'Cita seis. La perfecta. Ni un solo error.', 'feria gp | X:decidido@.4 S:pensando@.62 | num=6; sello=PERFECTA'),
 ('X', 'Algodón azul, porque el rosado te empalaga. Y payasos no, porque te dan miedo.', 'dulces pm | X:picaro@.5!senala | obj=algodon'),
 ('S', 'Vaya. Ya te sabes todas mis respuestas.', 'dulces pp | S:triste@.5'),
 ('X', '¿Eso es bueno?', 'dulces pp | X:sorprendido@.5'),
 ('S', 'Es como salir con un examen.', 'dulces pp | S:triste@.5 | sil=0.8'),
 ('N', 'Un estudio de citas rápidas encontró esto: los que hacían más preguntas conseguían más segundas citas.', 'biblio pm | X:pensando@.5!cadera | lista=1:Huang y otros, 2017; lista=2:Más preguntas; lista=3:Más segundas citas'),
 ('N', 'Tú dejaste de preguntar en la cita cuatro.', 'biblio pp | X:triste@.5'),
 # === 5 · RESUMEN DE MITAD (4:05–4:25) ===
 ('N', 'Seis citas, una trompeta y un pato gigante. Y cada noche, lo mismo: se va la luz.', 'manana obj | | lista=1:6 citas; lista=2:1 trompeta; lista=3:1 pato gigante'),
 ('S', 'La verdad es que yo…', 'noria pp | S:avergonzado@.5 | num=6; apagon=1'),
 ('N', 'Cita siete. Estás desesperado. Le escribes un poema.', 'espejos gp | X:nervioso@.42!celu S:sorprendido@.64 | num=7'),
 ('X', 'Sofía, Sofía, mi alegría… brillas más que una tubería.', 'espejos pm | X:enamorado@.5!saluda | kw=¿TUBERÍA?'),
 ('MT', 'Hermano, me dolió hasta a mí.', 'espejos pp | MT:triste@.5!cara'),
 # === 6 · LA INVESTIGACIÓN (4:25–5:45) ===
 ('N', 'Cita ocho. Esta vez no subes. Vas a buscar quién apaga la luz.', 'trasera gp | X:decidido@.4 | num=8; rot=DETRÁS DE LA RUEDA · 9:58 P. M.'),
 ('K', '¿Quién? ¿Yo? Solo conecté mi aro de luz. Y mi ventilador. Y mi otro aro de luz.', 'trasera pm | K:nervioso@.5!cara | kw=¡FUE BRUNO!; etq=3 ENCHUFES>K'),
 ('X', 'Bruno, hay sesenta personas viéndote. ¿Y viniste solo?', 'trasera pp | X:pensando@.5'),
 ('K', 'En la pantalla son sesenta. Aquí, ninguno. Si no transmito, nadie viene conmigo a la feria.', 'trasera pp | K:triste@.5 | sil=0.8'),
 ('MT', 'Hermano. Yo tengo dos papas. Te doy una y media.', 'trasera dos | MT:sonrisa@.36!saluda K:sorprendido@.64 | pildora=1 PAPA Y MEDIA'),
 ('N', 'Cita nueve. Le pides a Bruno que desconecte todo. Y la luz no se va.', 'noria gp | X:feliz@.38 S:sonrisa@.62 | num=9'),
 ('S', 'La verdad es que yo…', 'noria pp | S:avergonzado@.5'),
 ('N', 'Mira el reloj. Y se calla. Justo antes de las diez.', 'noria pp | S:nervioso@.5 | etq=9:59>S; sil=0.7'),
 ('MA', 'Uy, cuántos huecos, desconocido. Un consejo: el boleto no es para que salga perfecto.', 'taquilla pm | MA:sonrisa@.5!senala | rot=LA TAQUILLA'),
 ('X', '¿Entonces para qué es?', 'taquilla pp | X:pensando@.5'),
 ('MA', 'Lee la letra chiquita, mijo. ¡Siguiente!', 'taquilla pp | MA:picaro@.5 | sil=0.5'),
 ('N', 'Cita diez. Llegas una hora antes. Y Sofía ya está ahí, tirándole al pato. Sin mirar.', 'tiro gp | S:decidido@.6!senala | num=10; rot=TIRO AL PATO · 4:00 P. M.; pildora=SOFÍA 10 · PATO 0'),
 ('X', '¿Desde cuándo juega así?', 'tiro pp | X:sorprendido@.5'),
 ('MT', '¿Y tú cómo sabes cómo juega? ¿No es su primera cita?', 'tiro pp | MT:pensando@.5 | kw=¿PRIMERA?'),
 # === 7 · LA REVELACIÓN (5:45–7:00) vuelve el gancho ===
 ('S', 'Xeno… hoy no te subas a la rueda.', 'feria pp | S:asustado@.5 | num=11'),
 ('X', '¿Por qué?', 'feria pp | X:asustado@.5'),
 ('S', 'Porque es la once.', 'feria pp | S:triste@.5 | golpe=1; sil=1.2'),
 ('N', 'Saca la otra mitad del boleto. La letra chiquita decía: válido para dos.', 'feria obj | | obj=boleto11; kw=VÁLIDO PARA DOS'),
 ('X', '¿Te acuerdas… de todo?', 'espejos pp | X:avergonzado@.5!cara'),
 ('S', 'De todo. Del helado. Del pato. De la trompeta. ¿Por qué crees que me apartaba?', 'espejos pm | S:picaro@.5!cadera | rot=CASA DE LOS ESPEJOS; fotos=1'),
 ('X', '¿Y… del poema?', 'espejos pp | X:asustado@.5'),
 ('S', 'Me comparaste con una tubería.', 'espejos pp | S:feliz@.5 | sello=TUBERÍA'),
 ('X', '¿Por qué no me dijiste nada?', 'trasera dos | X:triste@.36 S:avergonzado@.64'),
 ('S', 'Porque cada día llegabas con una idea peor. Y yo quería ver la siguiente.', 'trasera pp | S:sonrisa@.5 | fx=corazones'),
 ('S', 'Arriba siempre se nos acaba el tiempo. Y mañana es la doce. Esa ya no se borra. ¿Y si sale mal?', 'trasera pp | S:nervioso@.5'),
 ('X', 'Entonces subamos. Y mañana, una cita sin ensayar. Sin trampas. Sin trompeta.', 'noria dos | X:decidido@.38!saluda S:sorprendido@.64 | fx=corazones'),
 ('S', 'Sobre todo sin trompeta.', 'noria pp | S:feliz@.5 | apagon=1; sil=0.8'),
 # === 8 · CITA 12 (7:00–8:15) nada sale como siempre ===
 ('MT', '¡Hermano! ¡Hoy es tu primera cita con Sofía!', 'manana pm | MT:feliz@.5!arriba | num=12; rot=CITA 12 · SIN BORRADORES'),
 ('X', 'Gracias, Mateo. De verdad.', 'manana pp | X:feliz@.5'),
 ('MT', '¿Por qué lloras? Costó la mitad.', 'manana pp | MT:sorprendido@.5'),
 ('N', 'Cinco de la tarde. Y llueve. Nunca había llovido.', 'lluvia gp | X:sorprendido@.38 S:sorprendido@.62 | num=12'),
 ('S', '¿Esto te lo sabías?', 'lluvia pp | S:feliz@.5'),
 ('X', 'No. ¿Y tú?', 'lluvia pp | X:feliz@.5'),
 ('N', 'Cinco y siete. Se resbala el helado. Y por primera vez, lo atrapas. Con la gorra.', 'lluvia dos | X:sorprendido@.38!arriba MT:feliz@.64!arriba | sello=5:07; obj=helado'),
 ('K', '¡Per…! ¿Perdón? ¿Quieren un paraguas? Traje tres. Por si acaso.', 'lluvia pm | K:nervioso@.5!saluda | pildora=0 VIENDO · 3 AMIGOS'),
 ('X', 'Oye. ¿Por qué te gusta la canción de los grillos?', 'espejos dos | X:sonrisa@.36 S:sorprendido@.64'),
 ('S', 'Porque mi abuela desafinaba horrible. Y los grillos nunca se iban.', 'espejos pp | S:sonrisa@.5'),
 ('N', 'Doce citas. Y es la primera vez que preguntas por qué.', 'espejos pp | X:enamorado@.5 | fx=corazones'),
 ('S', 'Xeno, la verdad es que yo…', 'noria dos | S:avergonzado@.62 X:nervioso@.38 | rot=LA RUEDA · 9:59 P. M.; num=12; sil=1.0'),
 ('S', 'Nunca supe cómo terminar esa frase.', 'noria pp | S:feliz@.5!cara'),
 ('S', 'Pero la primera cita fue mi favorita.', 'noria pp | S:sonrisa@.5'),
 ('X', '¡Te tiraron un helado encima! ¡Y te felicité por tu cumpleaños!', 'noria pp | X:avergonzado@.5!arriba'),
 ('S', 'Por eso. No sabíamos qué iba a pasar. Como hoy.', 'noria pp | S:feliz@.5 | fx=corazones'),
 ('N', 'Diez en punto. Se apagan las luces.', 'noria gp | X:asustado@.38 S:asustado@.62 | apagon=1; sil=1.5'),
 ('K', '¡Perdón! ¡Fue mi aro de luz!', 'feria pm | K:nervioso@.5!cara | kw=¡BRUNO!'),
 # === 9 · RESUMEN, GIRO Y PREGUNTA (8:15–8:50) ===
 ('N', 'Siete de la mañana. Fecha nueva. Y un mensaje.', 'manana obj | | nota=3 de enero · Sofía: ¿Cita 13?'),
 ('S', '¿Cita trece?', 'manana pp | S:picaro@.5!celu | fx=corazones'),
 ('MA', '¿Y? ¿Cómo les fue en la doce? En la nuestra también llovió.', 'cocina pm | MA:feliz@.5!cadera | rot=TU COCINA · 7:20 A. M.; kw=¿TÚ TAMBIÉN?'),
 ('N', 'Doce citas. Y la mejor fue la que no ensayaste.', 'noria gp | X:feliz@.4 S:feliz@.6 | fx=corazones'),
 ('MT', 'Hermano, compré otro boleto. Y ya es la cuarta vez que desayuno esto.', 'cocina pm | MT:asustado@.5 | obj=boleto2; sil=0.8'),
 ('X', 'Mateo… ¿y quién tiene la otra mitad?', 'cocina pp | X:asustado@.5'),
 ('K', '¡No! ¡Otra vez Mateo, no!', 'calle pm | K:asustado@.5!arriba | kw=¿PARTE 2?'),
 ('N', '¿Tú repetirías tu primera cita, o la dejarías tal como salió? Te leo en los comentarios.', 'feria gp | X:feliz@.36 S:sonrisa@.64 | cartel=¿REPETIR O DEJARLA ASÍ?'),
]

if __name__ == '__main__':
    out = [{'who': w, 'txt': t, **parse(p)} for w, t, p in L]
    json.dump(out, open(os.path.join(here, 'lineas.json'), 'w'), ensure_ascii=False, indent=0)
    pal = sum(len(t.split()) for _, t, _ in L); sets = [o['set'] for o in out]
    dial = sum(len(t.split()) for w, t, _ in L if w != 'N')
    # duración estimada con el ritmo real de v54 (1194 palabras = 497,7 s) + silencios
    k = 497.7 / 1194; t = 0.3; m = []
    for o in out:
        m.append(t); t += len(o['txt'].split()) * k + float(o.get('sil', 0))
    print(len(out), 'líneas,', pal, 'palabras, diálogo', f'{100*dial/pal:.0f} %,', len(set(sets)), 'decorados; estimado', f'{int(t//60)}:{t%60:04.1f}')
    r = 1; mx = (1, '')
    for a, b in zip(sets, sets[1:]):
        r = r + 1 if a == b else 1; mx = max(mx, (r, b))
    print('máx. líneas seguidas en un decorado:', mx)
    for i, o in enumerate(out):
        pass
