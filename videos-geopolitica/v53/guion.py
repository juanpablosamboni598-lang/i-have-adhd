"""v53 · ¿Qué pasaría si tu CRUSH pasara la NOCHEBUENA en TU CASA? 🎄 — segundo video largo con el estilo nuevo
(motor `remotion/src/nuevo/videoN4.jsx`, composición V53). Tema elegido por Claude en el mismo nicho (el dueño pidió
"haz el tema tú del mismo nicho" el 19 dic y "sigue" el 21 dic). Premisa de convivencia forzada (viral de la semana
"¿Qué pasaría si tu CRUSH se MUDARA a tu CASA?", ver referencias/jxseng.md); historia propia.
Reglas del 13 dic (ANALISIS-VIRALES.md):
- Frase 1 = escena en presente con algo en juego: 11:59 p. m. del 24, tu mamá le da play al video más vergonzoso de tu
  vida y Sofía está en tu sofá. Pago de la miniatura en la misma frase. Salto atrás ("seis horas antes") a los ~0:15,
  después del pago.
- Hoja de ruta con número y plazo antes de 1:20: 6 horas hasta medianoche; a las 12 tu mamá abre la caja "NO ABRIR".
- Escala: tu sala → tu familia entera → Bruno transmite en vivo por la ventana a todo el colegio (ridículo público).
- 10 decorados (sala, calle, entrada, comedor y cocina en el primer minuto; pasillo en el recuerdo de Bruno); objetos y notas; un `gp` por escena.
- Siembra y pago (3): el suéter que tejió la abuela con tu cara (Sofía se lo pone al final), las galletas que Sofía dice
  que "siempre se le queman" (las salva Xeno) y la caja de videos "NO ABRIR" (al final sale que Sofía era la otra
  oveja del acto del kínder: sigue la foto del kínder de v52).
- Giro: Sofía trajo su propia cinta vergonzosa para que estén "a mano". Parte 2: la mamá de Mateo invita a Bruno.
Con buen gusto: son adolescentes; nada sexual. Mamá presente toda la noche.
Datos (verificados):
- Aronson, Willerman y Floyd (1966), Psychonomic Science 4: el "efecto del tropiezo" (pratfall): alguien competente
  cae mejor después de un error torpe.
- Zajonc (1968), Journal of Personality and Social Psychology 9: efecto de mera exposición; lo que vemos más seguido
  nos termina gustando más.
Formato igual que v52/guion.py; quien habla: N, X, S, MT, K, MA (mamá de Xeno). Extra nuevo: reloj=HH:MM (contador
de Nochebuena arriba a la derecha).
"""
import json, os, sys, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('g52', os.path.join(here, '..', 'v52', 'guion.py')); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
parse = _m.parse

L = [
 # --- 0:00 gancho en presente (sala, 11:59 p. m.) ---
 ('N', 'Son las once y cincuenta y nueve de la Nochebuena. Tu mamá acaba de darle play al video más vergonzoso de tu vida. Y la chica que te gusta está sentada en tu sofá.', 'sala gp | X:asustado@.36!cara S:sonrisa@.64 | rot=TU SALA · 24 DIC · 11:59 P. M.; reloj=11:59'),
 ('MA', '¡Miren! ¡Aquí tenía cinco años!', 'sala pm | MA:feliz@.5!senala | etq=TU MAMÁ>MA'),
 ('X', '¡Mamá, no! ¡Ese no!', 'sala pp | X:asustado@.5!cara | kw=¡ESE NO!; fx=susto'),
 ('N', 'Y afuera, pegado a la ventana, Bruno está transmitiendo todo en vivo. Para todo el colegio.', 'calle pm | K:picaro@.5!celu | cartel=EN VIVO · 212 VIENDO; fx=nieve'),
 ('N', 'Seis horas antes, todo parecía una Nochebuena normal.', 'entrada gp | | rot=TU CASA · 24 DIC · 6:00 P. M.; reloj=6:00; fx=nieve'),
 # --- pago: Sofía en tu puerta ---
 ('N', 'Seis de la tarde. Suena el timbre. Abres la puerta. Y es Sofía. Con una maleta y la nariz roja del frío.', 'entrada pm | S:nervioso@.5 | etq=TU CRUSH>S; fx=nieve; reloj=6:00'),
 ('S', 'Se fue la luz en todo mi edificio. Y mis papás quedaron atrapados en el aeropuerto por la nieve.', 'entrada pp | S:triste@.5'),
 ('MA', '¡Pues te quedas aquí! ¡En esta casa nadie pasa la Nochebuena solo!', 'entrada pm | MA:feliz@.5!arriba'),
 ('N', 'Tu mamá dijo eso mirándote a ti. Con esa sonrisa. La sonrisa de quien ya tiene un plan.', 'entrada pp | MA:picaro@.5'),
 # --- regla y hoja de ruta ---
 ('N', 'Y el plan está en la mesa del comedor: una caja de cartón que dice, en letras rojas, NO ABRIR.', 'comedor obj | | obj=caja; nota=NO ABRIR · Videos de Xeno'),
 ('MA', 'A medianoche, como cada año, vemos los videos de cuando eras chiquito. ¡Le va a encantar a Sofía!', 'comedor pm | MA:feliz@.5!senala'),
 ('N', 'Seis horas. Una caja. Y adentro, todo lo que juraste que nadie vería jamás.', 'comedor obj | | lista=1:6 horas hasta medianoche; lista=2:Esconder la caja'),
 ('N', 'Tu misión es simple: esconder esa caja antes de las doce. Sin que nadie se dé cuenta.', 'sala pp | X:decidido@.5 | kw=MISIÓN; reloj=6:20'),
 # --- 6:30 cocina: siembra galletas ---
 ('N', 'Seis y media. Cocina. Tu mamá pone a Sofía a hacer galletas contigo.', 'cocina gp | X:nervioso@.38 S:sonrisa@.62 | rot=COCINA · 6:30 P. M.; reloj=6:30'),
 ('S', 'Te advierto: a mí las galletas siempre se me queman. Siempre.', 'cocina pp | S:avergonzado@.5'),
 ('X', 'Tranquila. Yo me sé la receta de mi abuela. Nunca falla.', 'cocina pm | X:decidido@.5!senala'),
 ('N', 'Falló. En dos minutos hay harina en el techo, en tu pelo y, por alguna razón, en el perro.', 'cocina gp | X:sorprendido@.38 S:feliz@.62 | fx=brillo; kw=¡HARINA!'),
 ('N', 'Y Sofía se ríe. No de ti. Contigo. Y por un segundo se te olvida la caja.', 'cocina pp | S:feliz@.5 | fx=corazones'),
 ('MA', 'Hijo, ¡te llegó un paquete de la abuela!', 'cocina pm | MA:feliz@.5'),
 # --- siembra suéter ---
 ('N', 'Es un suéter navideño. Tejido a mano. Con tu cara en el centro. Tu cara de bebé.', 'cocina obj | | obj=sueter; kw=¿MI CARA?'),
 ('S', 'Ay, no. Es lo más bonito que he visto en mi vida.', 'cocina pp | S:enamorado@.5 | fx=corazones'),
 ('X', 'Es lo más horrible que he visto en mi vida.', 'cocina pp | X:asustado@.5'),
 ('N', 'Guárdalo. Ese suéter va a volver.', 'cocina pm | X:pensando@.5 | etq=GUÁRDALO>X'),
 # --- 7:30 primer intento: esconder la caja ---
 ('N', 'Siete y media. Primer intento. Mientras todos ponen la mesa, agarras la caja y subes a tu cuarto.', 'comedor gp | X:decidido@.4!celu | rot=COMEDOR · 7:30 P. M.; reloj=7:30'),
 ('N', 'La metes debajo de la cama. Detrás de los zapatos. Debajo de tres cobijas.', 'cuarto gp | X:decidido@.5 | rot=TU CUARTO · 7:34 P. M.'),
 ('MA', '¡Hijo! ¡Encontré la caja debajo de tu cama! ¡Qué raro, la bajo otra vez!', 'cuarto pm | MA:feliz@.5!arriba | kw=¡NOOO!'),
 ('N', 'Tu mamá tiene un radar para tus secretos. Desde que naciste.', 'cuarto pp | X:triste@.5'),
 # --- dato 1 ---
 ('N', 'Pero aquí va algo real. En mil novecientos sesenta y seis, Aronson, Willerman y Floyd descubrieron el efecto del tropiezo.', 'sala obj | | lista=1:Aronson, Willerman y Floyd, 1966; cartel=DATO REAL'),
 ('N', 'Alguien que hace bien las cosas cae mejor después de un error torpe. O sea: la vergüenza, a veces, te hace más querible.', 'sala pp | X:pensando@.5 | kw=MÁS QUERIBLE'),
 ('X', 'Eso dice la ciencia. Yo digo que me muero.', 'sala pp | X:avergonzado@.5'),
 # --- 8:30 cena y Mateo ---
 ('N', 'Ocho en punto. Cena. Y tu mamá, con toda la calma del mundo, hace la pregunta prohibida.', 'comedor gp | MA:picaro@.36 S:sonrisa@.64 | rot=COMEDOR · 8:00 P. M.; reloj=8:00'),
 ('MA', 'Sofía, ¿y a ti te gusta algún muchacho del colegio?', 'comedor pm | MA:picaro@.5!senala | kw=¿¡MAMÁ!?'),
 ('N', 'Te atragantas con el arroz. Toses tan fuerte que el perro sale corriendo.', 'comedor pp | X:asustado@.5!cara | fx=susto'),
 ('S', 'Hay uno. Pero es medio despistado. Todavía no se da cuenta.', 'comedor pp | S:picaro@.5 | fx=corazones'),
 ('MA', 'Ay, qué pena por ese muchacho. ¿Verdad, hijo?', 'comedor pm | MA:picaro@.5'),
 ('N', 'Tu mamá te mira. Sofía te mira. Y tú miras el arroz como si fuera lo más interesante del universo.', 'comedor pp | X:avergonzado@.5 | kw=EL ARROZ'),
 ('N', 'Ocho y media. La cena. Y suena tu celular. Es Mateo.', 'comedor gp | X:nervioso@.36 S:sonrisa@.64 | rot=COMEDOR · 8:30 P. M.; reloj=8:30'),
 ('MT', 'Hermano, Bruno está afuera de tu casa. Con una cámara. Dice que va a transmitir tu Nochebuena con tu crush.', 'calle pm | MT:asustado@.5!celu | etq=MATEO>MT; fx=nieve'),
 ('N', 'Y entiendes por qué. El viernes, en el colegio, Bruno perdió su apuesta de los doce regalos frente a todos.', 'pasillo gp | K:enojado@.5 | rot=PASILLO · 18 DIC · 7:05 A. M.; fx=gente'),
 ('K', 'Esto no se queda así, casillero siete. En Navidad me las cobro.', 'pasillo pp | K:enojado@.5!senala | kw=¡ME LAS COBRO!'),
 ('N', 'Lo dijo con la boca llena de galleta. Pero lo dijo en serio.', 'pasillo pm | K:picaro@.5'),
 ('N', 'Te asomas. Bruno está en la acera, con un gorro de Santa y un aro de luz.', 'calle gp | K:picaro@.5!celu | fx=nieve; rot=TU CALLE · 8:34 P. M.'),
 ('K', '¡Buenas noches, colegio! Hoy, en exclusiva: el del casillero siete y su Nochebuena romántica.', 'calle pp | K:feliz@.5!senala | cartel=EN VIVO · 38 VIENDO'),
 ('N', 'Treinta y ocho personas viendo. Ahora cincuenta. Ahora ochenta.', 'calle obj | | obj=celu; kw=80 VIENDO'),
 ('N', 'Ahora no es solo tu mamá. Si esa caja se abre, la va a ver todo el colegio.', 'sala pp | X:asustado@.5 | kw=TODO EL COLEGIO'),
 # --- 9:00 mímica en familia ---
 ('N', 'Nueve en punto. Tu mamá saca el juego de mímica. Tradición familiar. Nadie puede negarse.', 'sala gp | MA:feliz@.38!arriba S:sonrisa@.64 | rot=TU SALA · 9:00 P. M.; reloj=9:00'),
 ('MA', 'Hijo, te toca. ¡Tienes que actuar una película romántica!', 'sala pm | MA:picaro@.5!senala | kw=¿ROMÁNTICA?'),
 ('N', 'Actúas la única que se te ocurre. Mueves los brazos como un barco que se hunde.', 'sala pp | X:avergonzado@.5!arriba'),
 ('S', '¡El barco que se hunde! ¿La del barco? ¡La del barco que se hunde y él no cabe en la puerta!', 'sala pm | S:feliz@.5!senala | fx=corazones'),
 ('N', 'Adivinó en cuatro segundos. Récord familiar. Tu mamá aplaude. Y tú te pones rojo hasta las orejas.', 'sala pp | X:enamorado@.5 | kw=RÉCORD'),
 ('MA', 'Ustedes dos hacen buen equipo, ¿eh?', 'sala pm | MA:picaro@.5'),
 ('N', 'Y por la ventana, el contador de Bruno sube a ciento veinte personas viendo.', 'calle pp | K:feliz@.5!celu | cartel=EN VIVO · 120 VIENDO'),
 # --- 9:30 segundo intento: el patio ---
 ('N', 'Nueve y media. Segundo intento. Plan nuevo: enterrar la caja en la nieve del patio.', 'patio gp | X:decidido@.5 | rot=PATIO DE TU CASA · 9:30 P. M.; reloj=9:30; fx=nieve'),
 ('N', 'Cavas con una cuchara de la cena. Porque las palas estaban en el garaje y el garaje lo vigila tu mamá.', 'patio pm | X:decidido@.5!celu | fx=nieve'),
 ('S', '¿Qué haces cavando en la nieve con una cuchara?', 'patio pm | S:sorprendido@.5 | fx=nieve'),
 ('X', 'Yo… busco… lombrices. Navideñas.', 'patio pp | X:nervioso@.5 | kw=¿LOMBRICES?'),
 ('N', 'Lombrices navideñas. Brillante. Ella te mira raro. Y luego te tira una bola de nieve en la cara.', 'patio gp | X:sorprendido@.38 S:feliz@.62 | fx=nieve; kw=¡PUM!'),
 ('N', 'Guerra de nieve. Cinco minutos. Y cuando vuelves a mirar, la caja ya no está.', 'patio pp | X:asustado@.5 | fx=susto'),
 ('MA', '¡Hijo! ¡La caja estaba en la nieve! ¡Se iba a mojar! ¡Ya la entré!', 'entrada pm | MA:feliz@.5!arriba | fx=nieve'),
 # --- dato 2 ---
 ('N', 'Otro dato real. En mil novecientos sesenta y ocho, Robert Zajonc describió el efecto de mera exposición.', 'sala obj | | lista=1:Zajonc, 1968; cartel=DATO REAL'),
 ('N', 'Lo que vemos más seguido nos termina gustando más. Seis horas en la misma casa cuentan. Mucho.', 'sala pm | S:sonrisa@.5 | fx=corazones'),
 # --- 10:30 Sofía y la caja ---
 ('N', 'Diez y media. Encuentras a Sofía sola en la sala. Con la caja abierta en las piernas.', 'sala gp | S:pensando@.5 | rot=TU SALA · 10:30 P. M.; reloj=10:30'),
 ('X', '¡No! ¡No mires eso!', 'sala pp | X:asustado@.5!cara | kw=¡NO MIRES!'),
 ('S', 'Tranquilo. No vi nada. Solo estaba leyendo los nombres de las cintas.', 'sala pp | S:sonrisa@.5'),
 ('N', 'Hay una que dice: Acto del kínder. Las ovejas. Y Sofía la está mirando con una sonrisa que no entiendes.', 'sala obj | | obj=cinta; nota=Acto del kínder · Las ovejas'),
 ('N', 'Luego cierra la caja. Y la pone otra vez en la mesa. Como si nada.', 'sala pm | S:picaro@.5'),
 # --- 11:30 último intento ---
 ('N', 'Once y media. Último intento. Esperas a que todos estén en la cocina, agarras la caja y corres a la calle.', 'calle gp | X:decidido@.5!celu | rot=TU CALLE · 11:30 P. M.; reloj=11:30; fx=nieve'),
 ('N', 'Y chocas con Bruno. La caja vuela. Las cintas caen en la nieve. Y la cámara lo graba todo.', 'calle pm | K:feliz@.5!celu | fx=susto; cartel=EN VIVO · 212 VIENDO'),
 ('K', '¡Doscientas doce personas! ¡Gracias, colegio!', 'calle pp | K:feliz@.5!arriba'),
 ('MA', '¡Ay, qué bien! ¡Las trajiste justo a tiempo! ¡Ya casi es medianoche!', 'entrada pm | MA:feliz@.5!senala | fx=nieve'),
 ('N', 'Doscientas doce personas mirando. Tu mamá con la cinta del kínder en la mano. Y el reloj marcando las once y cincuenta y nueve.', 'sala gp | X:asustado@.36 MA:feliz@.64 | reloj=11:59; kw=11:59'),
 # --- clímax: el video ---
 ('N', 'Volvemos a donde empezamos. Play.', 'sala obj | | obj=tele; fx=flash'),
 ('N', 'En la pantalla: un escenario de kínder. Tú, a los cinco años, disfrazado de oveja. Llorando. Porque se te olvidó la canción.', 'escenario gp | X:triste@.5 | rot=ACTO DEL KÍNDER · 2017'),
 ('N', 'Y a tu lado, otra oveja. Más chiquita. Que te agarra la mano y canta por los dos.', 'escenario pm | S:feliz@.5 | fx=corazones'),
 ('N', 'Esa oveja tiene un broche de estrella.', 'escenario pp | S:feliz@.5 | kw=¡EL BROCHE!'),
 ('X', 'Esa… ¿eres tú?', 'sala pp | X:sorprendido@.5 | kw=¿ERES TÚ?'),
 ('S', 'Por eso me sonreí con la caja. Yo también tengo esa cinta. Y la traje. Para que estemos a mano.', 'sala pm | S:sonrisa@.5!celu | fx=corazones'),
 ('N', 'Y saca de su maleta otra cinta. Su versión. Donde la oveja que llora eres tú, pero la que se cae del escenario es ella.', 'sala obj | | obj=cinta; nota=Sofía · Kínder · No abrir'),
 # --- pagos de las siembras ---
 ('N', 'En la transmisión de Bruno, los comentarios cambian. Ya no dicen jajaja. Dicen: qué tiernos.', 'calle pp | K:triste@.5!celu | cartel=QUÉ TIERNOS · 412 VIENDO'),
 ('N', 'Y Sofía se pone el suéter de la abuela. El de tu cara de bebé.', 'sala pp | S:enamorado@.5 | obj=sueter; fx=corazones'),
 ('S', '¿Qué? Te dije que era lo más bonito que he visto.', 'sala pm | S:feliz@.5'),
 ('N', 'Doce campanadas. Afuera estallan los fuegos artificiales sobre la plaza.', 'plaza gp | | rot=PLAZA DEL PUEBLO · 25 DIC · 12:00 A. M.; reloj=12:00; fx=nieve'),
 ('N', 'Y tu mamá trae la última bandeja de galletas. Las que hicieron ustedes. Ni una quemada.', 'comedor obj | | obj=galletas; kw=¡NI UNA QUEMADA!'),
 ('S', 'Es la primera vez que no se me queman.', 'comedor pp | S:feliz@.5 | fx=corazones'),
 ('X', 'Es que esta vez no las hiciste sola.', 'comedor pp | X:enamorado@.5 | fx=corazones'),
 ('MA', 'Bueno, ¿y ahora vemos el video de cuando te hiciste pipí en la piscina?', 'comedor pm | MA:feliz@.5!senala | kw=¡MAMÁ!'),
 # --- final y parte 2 ---
 ('N', 'Y así terminó la Nochebuena. O eso crees.', 'entrada gp | X:feliz@.38 S:feliz@.62 | rot=TU CASA · 25 DIC · 9:00 A. M.; fx=nieve'),
 ('N', 'Porque a la mañana siguiente, Mateo te manda un mensaje.', 'cuarto pm | X:sorprendido@.5!celu'),
 ('MT', 'Hermano, emergencia. Mi mamá vio la transmisión. Y acaba de invitar a Bruno a pasar el Año Nuevo en mi casa.', 'calle pp | MT:asustado@.5!celu | kw=¿PARTE 2?'),
 ('N', '¿Tú qué video de tu infancia jamás dejarías que vieran? ¿Y quién crees que sobrevive al Año Nuevo con Bruno? Te leo en los comentarios.', 'sala gp | X:feliz@.38 S:feliz@.62 | fx=corazones'),
]

if __name__ == '__main__':
    out = [{'who': w, 'txt': t, **parse(p)} for w, t, p in L]
    json.dump(out, open(os.path.join(here, 'lineas.json'), 'w'), ensure_ascii=False, indent=0)
    pal = sum(len(t.split()) for _, t, _ in L)
    sets = [o['set'] for o in out]
    print(len(out), 'líneas,', pal, 'palabras,', len(set(sets)), 'decorados:', sorted(set(sets)))
