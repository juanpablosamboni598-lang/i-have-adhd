# Análisis de videos virales: canal jxseng (rama `videos-geopolitica`)

Hecho el 13 dic 2026. **Leer completo antes de hacer cualquier video de jxseng.** El de Sin resolver está en `ANALISIS-VIRALES-SIN-RESOLVER.md`.

Regla de este archivo: solo va lo que se vio o se midió. Lo que no se pudo comprobar dice **sin confirmar**.

## 0. Cómo se hizo
- **Comprobado:** datos y transcripciones de los virales (NexLev), miniaturas (vidIQ, medidas con Pillow), comentarios (NexLev), retención y países de nuestros videos (YouTube Analytics por Zernio), y guiones, `timeline.json`, pipelines y motor de este repo.
- **Sin confirmar:** la imagen y el sonido de los virales. No se pudieron ver ni oír (NexLev gratis bloquea "ver video" y la extracción de cuadros; a vidIQ le quedaban 2 créditos). Por eso su animación, cámara, transiciones, timbre de voz, música, efectos y subtítulos quedan sin confirmar.
- Los segundos de los virales salen de la transcripción automática de YouTube (margen de ±1 s). Los diálogos se resumen con palabras propias (son textos de otros creadores).

## 1. Videos virales analizados
| | Video | Canal | Vistas | Likes | Publicado | Duración |
|---|---|---|---|---|---|---|
| V1 | [¿Qué Pasaría si tu CRUSH Pudiera Ver Todo lo que Haces?](https://www.youtube.com/watch?v=Rrbw5GV3IOE) | YsiVerso | 557.243 (en 5 días) | 7.794 | 8 dic 2026 | 10:36 |
| V2 | [¿Qué Pasaría si Supieras Quién Gusta de ti en Secreto?](https://www.youtube.com/watch?v=hG0ruvLK67s) | Supongamos (5.480 subs, 37 videos) | 269.052 | 4.664 | 4 nov 2026 | 14:15 |
| V3 | [¿Qué pasaría si quedaras atrapado en un búnker con la chica que te gusta?](https://www.youtube.com/watch?v=KYDBFiVajIM) | ImaginaX | 532.444 | 2.975 | 11 nov 2026 | 9:35 |
| V4 | [Zombie Outbreak: 30 Days Trapped inside the Crane Cabin](https://www.youtube.com/watch?v=R31JhAJI15g) | Drawn to Survive (2.120 subs, 9 videos) | 680.346 | 1.853 | 19 oct 2026 | 8:00 |

Puntaje outlier de NexLev: V2 35,16 y V4 132,22 (no se comprobó cómo lo calcula NexLev).

Otros virales del mismo formato, vistos en NexLev pero sin analizar a fondo:
- [¿Qué pasaría si tu CRUSH pudiera SENTIR TODO lo que TÚ SIENTES?](https://www.youtube.com/watch?v=n8gHl8UyLvU) (ImaginaX): 1.140.411 vistas en 2 semanas.
- [¿Qué Pasaría si Pudieras Ver Todo lo Que Hace tu CRUSH?](https://www.youtube.com/watch?v=U4xOYEWF7Z0) (YsiVerso): 321.003 en 3 días.
- [¿Qué pasaría si pudieras ver al amor de tu vida?](https://www.youtube.com/watch?v=fPsaJZbHF5c) (¿Y luego qué?, 5.420 subs): 299.841.
- [¿Y si volvieras al kínder con todos tus recuerdos?](https://www.youtube.com/watch?v=tKaALYfJ6xo) (Versión Extrema, 11.700 subs): 1.387.535.

## 2. Qué hacen los virales (link y segundo)

### V1 · YsiVerso: tu crush ve todo lo que haces
- [0:01](https://www.youtube.com/watch?v=Rrbw5GV3IOE&t=1s)–0:13: arranca en una escena concreta y privada (lunes, 6 a. m., puerta con seguro) y remarca que nadie sabe lo que haces.
- [0:15](https://www.youtube.com/watch?v=Rrbw5GV3IOE&t=15s)–0:23: 8 s sin voz en la transcripción (lo que se ve: sin confirmar).
- [0:23](https://www.youtube.com/watch?v=Rrbw5GV3IOE&t=23s)–0:34: la crush reacciona en diálogo y el narrador corrige que alguien sí lo sabe. Es el pago de la miniatura.
- [0:36](https://www.youtube.com/watch?v=Rrbw5GV3IOE&t=36s)–0:43: dice la regla del poder en una frase.
- [0:43](https://www.youtube.com/watch?v=Rrbw5GV3IOE&t=43s): capítulo con la pregunta del título; [música] en 0:45–0:51.
- [0:51](https://www.youtube.com/watch?v=Rrbw5GV3IOE&t=51s): vuelve atrás, al viernes anterior, pero DESPUÉS de pagar la miniatura.
- Capítulos de la descripción: 0:49 Parte 1, 2:55 Parte 2, 5:17 Parte 3, 6:56 Parte 4, 7:48 Parte 5, 10:07 cierre.
- Siembra y pago: los chilaquiles en [2:40](https://www.youtube.com/watch?v=Rrbw5GV3IOE&t=160s), [6:10](https://www.youtube.com/watch?v=Rrbw5GV3IOE&t=370s) y [9:44](https://www.youtube.com/watch?v=Rrbw5GV3IOE&t=584s); las llaves en 4:00 y 8:44; el "lunes a las 6" en 0:01 y 8:54.
- [4:52](https://www.youtube.com/watch?v=Rrbw5GV3IOE&t=292s)–5:15: chiste rompiendo la cuarta pared para pedir la suscripción.
- Tramos sin voz con [música]: 4:10–4:23 (13 s) y 8:31–8:41 (10 s).
- [9:54](https://www.youtube.com/watch?v=Rrbw5GV3IOE&t=594s)–10:00: giro (ahora el que ve es el protagonista). 10:08: pregunta a los comentarios.
- Comentarios (362 en total; los más votados hablan de la miniatura y del inicio): "Primera vez que el video si muestra lo que la miniatura" (207 likes). Otro con 225 likes señala el doble sentido sexual del inicio.
- **No copiable:** parte del éxito de V1 es ese doble sentido. Va contra las reglas de `CLAUDE.md`, y nuestros personajes son adolescentes.
- Miniatura: texto "ELLA LO VE TODO" (4 palabras, blanco y amarillo); 2 personajes grandes (él en pánico, rojo, con gotas de sudor; ella tapándose la boca con contraluz rosa); cuarto de noche. Medido: brillo 38 %, saturación 52 %, 37 % de píxeles oscuros, contraste 57,3; colores dominantes #42384D, #0D0E1F, #281D2E, #5D1A32.

### V2 · Supongamos: saber quién gusta de ti en secreto
- [0:00](https://www.youtube.com/watch?v=hG0ruvLK67s&t=0s): empieza dentro de la escena, con el poder ya funcionando: "Miras el número, rosado, brillante, flota en la esquina de tu ojo. ¿Tres?".
- [0:06](https://www.youtube.com/watch?v=hG0ruvLK67s&t=6s)–0:15: el problema es social y concreto: el baile del colegio, la canción lenta y la apuesta de los amigos.
- [0:21](https://www.youtube.com/watch?v=hG0ruvLK67s&t=21s)–0:38: usa el poder y gana. A los 0:38 la chica "fuera de su liga" acepta bailar. El pago llega antes de 0:40.
- [0:47](https://www.youtube.com/watch?v=hG0ruvLK67s&t=47s)–1:06: el nombre del protagonista y las reglas del poder.
- [1:06](https://www.youtube.com/watch?v=hG0ruvLK67s&t=66s)–1:16: hoja de ruta. Promete que va a ganar todo, que el número llegará a millones y que una noche tendrá que elegir entre dos personas.
- Descripción: dice que cada escena tiene detrás psicología del amor y ciencia real, y cita 5 fuentes académicas (Boothby 2018, Thorndike 1920, Buss 1989, Dutton y Aron 1974, Eisenberger 2003).
- [13:36](https://www.youtube.com/watch?v=hG0ruvLK67s&t=816s)–14:13: moraleja corta, giro final (un hilo que sube hacia las estrellas), pregunta y pedido de like.
- Miniatura: tres chicas en pupitres con etiquetas "AMIGA / CRUSH / AMIGA" (verde, rosa, verde); la del medio, la crush, es la única dibujada en detalle. Medido: brillo 55 %, saturación 63 %, píxeles muy saturados 30 %, contraste 79,6.

### V3 · ImaginaX: atrapado en un búnker con tu crush
- [0:00](https://www.youtube.com/watch?v=KYDBFiVajIM&t=0s): "El cielo se está volviendo negro." Peligro en la primera frase.
- [0:02](https://www.youtube.com/watch?v=KYDBFiVajIM&t=2s)–0:07: la crush (2 años gustándote).
- [0:07](https://www.youtube.com/watch?v=KYDBFiVajIM&t=7s)–0:19: alarma, volcán y nube tóxica que llega en menos de media hora (plazo con número).
- [0:22](https://www.youtube.com/watch?v=KYDBFiVajIM&t=22s)–0:40: ella quedó sola y tú conoces un refugio secreto.
- [0:42](https://www.youtube.com/watch?v=KYDBFiVajIM&t=42s)–0:49: primer diálogo con chiste.
- [1:12](https://www.youtube.com/watch?v=KYDBFiVajIM&t=72s): ya están adentro del refugio; la premisa quedó armada en 72 s.
- [8:47](https://www.youtube.com/watch?v=KYDBFiVajIM&t=527s)–9:22: final romántico, un chiste que vuelve y pregunta a los comentarios en 9:24.
- [música] en la transcripción desde 2:44 (13 marcas en total).
- Miniatura: etiquetas "TÚ" (neón azul) y "TU CRUSH" (neón rojo) con flechas; él con piel oscura, ojos blancos y sudor; ella sonrojada con un corazón entre los dos; búnker lleno de utilería (latas, botiquín, puerta con símbolo radiactivo, lámparas cálidas). Medido: brillo 53 %, saturación 63 %, píxeles muy saturados 26 %, contraste 66,3.

### V4 · Drawn to Survive: 30 días en una grúa con zombis
- [0:00](https://www.youtube.com/watch?v=R31JhAJI15g&t=0s)–0:05: segunda persona y presente. Estás solo a 60 m del suelo, en la cabina de una grúa.
- [0:07](https://www.youtube.com/watch?v=R31JhAJI15g&t=7s)–0:20: alarma, infección y se cae la red de datos, con un dato real de por qué pasa.
- [0:22](https://www.youtube.com/watch?v=R31JhAJI15g&t=22s)–0:34: la amenaza aparece a escala (las calles se llenan).
- [0:39](https://www.youtube.com/watch?v=R31JhAJI15g&t=39s)–0:45: los recursos en una frase (una escalera, una escotilla y 60 m de acero).
- [0:45](https://www.youtube.com/watch?v=R31JhAJI15g&t=45s): "Día uno". [0:51](https://www.youtube.com/watch?v=R31JhAJI15g&t=51s)–1:03: cuentas de supervivencia: 12 botellas de 1 L; 4.800 calorías ÷ 600 al día = 8 días, para 30.
- Estructura de cada tramo: "Problema: …" y luego la solución (ej. [7:24](https://www.youtube.com/watch?v=R31JhAJI15g&t=444s) y 7:33).
- [7:50](https://www.youtube.com/watch?v=R31JhAJI15g&t=470s)–7:55: termina en suspenso, a mitad de la acción. La descripción cierra con "Next part is coming! Subsribe!".
- Solo 1 marca de [music] en la transcripción (0:32).
- Miniatura: "30 DAYS" (blanco, enorme) + píldora roja "60 METERS ABOVE"; muñeco de palitos con gorra verde, asustado, apoyado en la baranda de la grúa; una horda de zombis trepando el edificio; cielo de atardecer. Medido: brillo 46 %, saturación 31 %, píxeles muy saturados 5 %, contraste 61,3.

### Lo que repiten
1. En la primera frase ya estás dentro de algo grave: peligro (V3, V4), ridículo (V1) o un deseo a punto de cumplirse (V2). Nunca una hipótesis.
2. El pago de la miniatura llega pronto: V1 entre 0:23 y 0:43, V2 a los 0:38.
3. Lo que está en juego tiene número y plazo: media hora (V3), 8 días de comida para 30 (V4), millones de personas (V2).
4. V1 sí vuelve atrás (0:51), pero después del pago.
5. Duración de 8:00 a 14:15.
6. Narración de 154 a 161 palabras por minuto (V3 154, V2 158, V4 161; V1 sin medir). En V2, V3 y V4 la voz empieza en el segundo 0,0 (V1 en el 1,1) y dice entre 40 y 46 palabras en los primeros 15 s.
7. Final con giro (V1, V2) o en suspenso con promesa de parte 2 (V4), más una pregunta a los comentarios.

## 3. Nuestros videos (datos medidos)
- Canal: 61 suscriptores. 20 videos largos del 22 nov al 12 dic: vistas de 9 a 687, mediana 443,5.
- 6 de los últimos 8 títulos son "…ver X de todos" (v41 IQ, v42 batería social, v43 mentiras, v45 celos, v46 cuánto te quieren, v47 leer la mente).
- **Retención de v45** (celos, 5:02, primer video con el "inicio nuevo"; datos al 13 dic): 100 % → 77 % a los 15 s → 58 % a los 30 s → 50 % a los 36 s → 37 % al 1:00 → 28 % a los 1:31 → 18 % a la mitad → 10 % al final. Retención relativa entre 0,17 y 0,30 en la primera mitad (0,5 es la mediana de videos de igual duración).
- Países de v45: México 84, Argentina 43, Venezuela 41, Colombia 32, Ecuador 26, Chile 22, Rep. Dominicana 19, Perú 18, Bolivia 16 (100 % hispanohablantes).
- Dato del `INFORME_VIRAL.md` (10 dic, Zernio; no lo volví a medir): v42 60 % a los 30 s y 39 % al 1:00; v41 58 % y 28 %; público del canal 85 % de 25 años o más; 0 vistas desde Inicio.

| Video | Duración | Palabras | Palabras/min | Voz empieza | Palabras 0–15 s | Decorados (1.er minuto / total) | Planos |
|---|---|---|---|---|---|---|---|
| v45 | 5:02 | 775 | 154 | 0,15 s | 46 | — | — |
| v47 | 5:20 | 908 | 171 | 0,15 s | 53 | 3 / 6 | 59: 46 primeros planos, 12 medios, 0 generales, 0 objetos |
| v48 | 5:20 | 948 | 178 | 0,15 s | 54 | 3 / 6 | 59 |

- Inicio: v45 y v47 empiezan con "Imagina que puedes…". v45 vuelve atrás a los 0:27,5 ("Todo empezó el lunes en el desayuno") y la retención baja de 62 % (0:27) a 50 % (0:36). v48 dice "Para entender esto, hay que volver a esta mañana" a los 0:23,2.
- v47 encadena hasta 13 planos seguidos en el mismo decorado.
- **Voz (configuración real, v47 y v48):** Qwen3-TTS 1.7B Base con la muestra `marco3_narr`, `VOZUNICA=1 TONOS=0 PROSODIA=0 TEMPO=1.0`, `LEAD=0.05 TAIL=0.25`. Personajes con edge-tts. Pausas de más de 1,5 s entre palabras: 1 en v47 y 0 en v48.
- **Mezcla real** (`ensamblar_cartoon.sh`, mezcla 2):
  - Voz: paso alto en 80 Hz, −2 dB en 250 Hz, +3 dB en 3,2 kHz, compresor 3:1 y limitador 0,95.
  - Música: 11 dB por debajo de la voz, medido en LUFS (`MUSDB=11`; el `MUSVOL=0.4` del pipeline queda reemplazado por ese cálculo), con ducking 8:1 bajo la voz.
  - Efectos (`SFXREAL=1`, librería `sfx_lib`): se igualan en sonoridad a la pista sintética anterior y se multiplican por 1,3 (`SFXREL`), por 0,85 (la bajada del 15 % que pidió el dueño) y por 0,5 (`SFXVOL`). Densidad: 1,1 efectos por segundo (`SFXDENS`), con ducking 3:1 bajo la voz. La pista de whoosh aparte queda en 0 (`WVOL=0`).
  - Ambiente: `AMB=1`.
  - QC de v48 (lo midió la sesión diaria, según `CLAUDE.md`): volumen medio −17,4 dB y máximo −0,8 dB.
- **Subtítulos:** ninguno (`NOSUBS=1`, regla de `GUIA_ANIMACION.md`).
- **Tipografía del motor:** `Inter Display, Inter, Arial, sans-serif`, peso 900 (no se confirmó cuál de las tres sale en el render).
- **Colores de las etiquetas de neón (`NEON`):** v #5CFF9A, r #FF4F5E, a #5CE8FF, d #FFD23F, m #FF6FD8.
- Video: 1920×1080 a 60 fps (QC de v47 y v48 en `CLAUDE.md`), estilo 2.5D (motor indexV48).
- **Personajes en el video** (`v44_referencia_personajes.png`, cuadros del video que se usaron de referencia para la miniatura de v44): piel gris clara, contorno grueso, luz plana. En la miniatura de v47 el mismo Xeno tiene piel cálida y acabado anime brillante.
- Miniaturas medidas: v47 (brillo 65 %, saturación 66 %, muy saturados 37 %, contraste 73,1), v48 (60 %, 66 %, 32 %, 74,5), v43 (66 %, 53 %, 20 %, 74,9).

## 4. Diferencias, lado a lado
| Tema | Virales | jxseng | Estado |
|---|---|---|---|
| Gancho, frase 1 | Escena en presente con algo grave (V3 0:00, V2 0:00, V4 0:00) | Hipótesis: "Imagina que puedes…" (v45, v47) | Comprobado |
| Gancho, pago | V2 0:38; V1 0:23–0:43 | Salto atrás en 0:23 (v48) y 0:27 (v45), antes de pagar nada | Comprobado |
| Lo que está en juego | Peligro de muerte, ridículo público o escala de millones | Saber qué piensa o cuánto te quiere alguien | Comprobado (guiones y transcripciones) |
| Ritmo de voz | 154–161 palabras/min | v45 154; v47 171; v48 178 | Comprobado |
| Densidad del gancho | 40–46 palabras en 15 s | 46–54 | Comprobado (parecido) |
| Respiros sin voz | V1: 8 s (0:15–0:23), 13 s y 10 s con música. V2–V4: ningún tramo de más de 2 s sin texto | 0–1 pausas de más de 1,5 s | Comprobado en la transcripción; el audio real, sin confirmar |
| Duración | 8:00–14:15, con partes o capítulos | 5:02–5:25 | Comprobado |
| Siembra y pago | V1: 3 cosas sembradas y pagadas | 1 chiste que vuelve (la pizza) | Comprobado |
| Final | Giro o suspenso con parte 2 | Moraleja + "¿parte 2?" + pregunta | Comprobado (diferencia menor) |
| Animación y cámara | Sin confirmar | 3 decorados en el primer minuto; 78 % primeros planos (v47) | Lo nuestro, comprobado |
| Decorados | Sauna de IMAGINE ~11 en 60 s (medición del repo del 28 nov en `ANALISIS_HYPO_ROOM_V4.md`; no la repetí) | 3 en el primer minuto | Lo nuestro, comprobado |
| Ilustración | Miniaturas: noche con contraluz de neón (V1, V3); protagonista de piel oscura y ojos blancos (V1, V2, V3) | Miniatura anime cálido; en el video, piel gris y luz plana | Comprobado en las miniaturas; el video de los virales, sin confirmar |
| Voz (timbre, emoción) | Sin confirmar | Una muestra, sin tonos ni prosodia | — |
| Música | Marcas de [música]: V3 13, V2 15, V4 1 (volumen sin confirmar) | Música 11 dB bajo la voz, con ducking | Volumen de los virales sin confirmar |
| Efectos de sonido | Sin confirmar | SFX ×0,5 ×0,85, 1,1 por segundo | — |
| Subtítulos | Sin confirmar | Ninguno | — |
| Títulos | 9–14 palabras; el poder apunta a TI ("tu CRUSH…") o el peligro es enorme | 9 palabras + emoji; "…de todos" | Comprobado |
| Texto de miniatura | "ELLA LO VE TODO", "TÚ / TU CRUSH", "AMIGA / CRUSH / AMIGA", "30 DAYS" | "¿ME PIENSA?" (no se entiende); "¿0 MENTIRAS?" (se lee "¿O MENTIRAS?") | Comprobado |
| Color de miniatura | Saturación 31–63 %, contraste 57–80 | Saturación 53–66 %, contraste 73–75 | Comprobado: el color NO es el problema |
| Elementos en la miniatura | V1: 2 personajes + texto. V3: 2 personajes + 2 etiquetas + 1 corazón | v47: 3 personajes + 2 burbujas + corazones + rayos + estrella + texto | Comprobado (contados a ojo) |
| Miniatura contra video | V1: comentario con 207 likes celebra que el video muestra la miniatura | Dibujo distinto entre miniatura y video | Comprobado en lo nuestro |

## 5. Qué cambiar en jxseng, por prioridad
1. **Primera frase = escena en presente con algo grave.** Prohibido "Imagina que…". Modelos: V3 0:00 y V2 0:00. Meta: más de 70 % a los 30 s (v45: 58 %).
2. **Pagar la miniatura antes de 0:40** (V2 0:38) y no volver atrás antes de ese pago (v45 lo hace a los 0:27,5; v48 a los 0:23,2). Si se vuelve atrás, que sea después del pago, como V1 a los 0:51.
3. **Hoja de ruta con número y plazo antes de 1:20**, como V2 entre 1:06 y 1:16: decir a dónde escala la historia.
4. **Subir lo que está en juego:** ridículo público, peligro o escala (el salón → el colegio → la ciudad). Dejar la fórmula "…ver X de todos" (6 de los últimos 8 títulos). El poder apunta a ti: "tu CRUSH…".
5. **Miniatura:**
   - el mismo dibujo del video (misma piel, cara y luz que `v44_referencia_personajes.png`), o render `THUMB` del motor;
   - 2–4 palabras que se entiendan solas;
   - 2 personajes grandes y como mucho 2 etiquetas ("TÚ / TU CRUSH");
   - el color no hace falta cambiarlo (ya mide 53–66 % de saturación).
   - Tipografía de los virales: sin confirmar.
6. **Mundo:**
   - 4 decorados o más en el primer minuto (v47: 3) y 10 o más en el video (el motor tiene 24: cuarto, noche, cocina, calle, entrada, salón, pasillo, comedor, patio, biblio, londres, refugio, bletchley, museo, balcón, fiesta, gimnasio, azotea, lab, enfermería, música, conserje, escalera, neutro);
   - máximo 5 planos seguidos en el mismo decorado (v47 llegó a 13);
   - un plano `gp` por escena (v47: 0);
   - un objeto por minuto (`obj:` pastel, reloj10, reloj1, reloj0, puerta, abierta, reloj, celu, plano, maquina, maquina0, linterna) o una `nota:`.
7. **Siembra y pago:** 3 detalles antes del minuto 3 que se expliquen en el clímax, como V1.
8. **Final:** giro + parte 2 concreta (V4 7:50–7:55; V1 9:54–10:00).
9. **Ritmo de voz** (prioridad baja; el dueño aprobó "velocidad natural" el 11 dic, así que solo con su visto bueno): para bajar a 155–160 palabras/min haría falta `TEMPO` entre 0,87 y 0,90 con un guion como el de v48 (178 ppm), o entre 0,91 y 0,94 con uno como el de v47 (171 ppm), en lugar de 1.0 (`atempo` de `prep.py`). Cómo suena: sin confirmar.
10. **Respiros:** probar 1 chiste visual de 3 a 8 s sin voz, con música, como V1 entre 0:15 y 0:23. Solo V1 lo hace, así que el efecto está sin confirmar.
11. **Duración:** 5–6 min mientras la retención a los 30 s esté por debajo de 70 %. Los virales duran 8–14 min, pero alargar con la retención actual no tiene datos a favor.
12. **Música, efectos y subtítulos:** no cambiar por ahora. No hay datos de los virales para comparar (sin confirmar).
13. **Dónde buscar virales** (para elegir tema cuando no hay guion listo; máx. 5 consultas):
    - **NexLev.** Con el plan gratis funcionan (comprobado el 13 dic): `faceless_outliers_videos`, `youtube_search`, `youtube_video_details`, `youtube_video_comments` y `get_video_transcript` (el plan da 5 al día: usar 2 como mucho, para que le alcancen a la otra sesión). No funcionan "ver video" (`watch_youtube_video_and_ask`) ni la extracción de cuadros.
    - **Qué buscar:** el formato del canal ("qué pasaría si", "what if you could"). Solo videos de 200 mil vistas o más, de los últimos 90 días y de canales con menos de 50 mil suscriptores (como V2 y V4), para que el éxito venga del video y no del tamaño del canal.
    - **Qué anotar** en las secciones 1 y 2 de este archivo: link, vistas, fecha, suscriptores y, con la transcripción, el segundo exacto del gancho, del pago de la miniatura y de la hoja de ruta. La miniatura se ve gratis con `vidiq_get_images`.
    - **Lo que no se puede ver gratis:** la animación, la imagen dentro del video, la música y los efectos de los virales. Eso queda "sin confirmar" y siguen mandando `GUIA_ANIMACION.md` y la mezcla de la sección 3. `vidiq_video_watch` sí ve el video, pero cuesta 25 créditos de vidIQ por video: solo con permiso del dueño. Los cuadros automáticos de YouTube (`hq1`–`hq3.jpg`) pedidos por vidIQ devuelven la misma miniatura (probado el 13 dic).
    - **Copiar solo la mecánica** (gancho, orden, lo que está en juego), nunca personajes, marca, diálogos ni cuadros.

## 6. Cómo saber si funcionó (3 días después de publicar)
Zernio: `analytics_get_you_tube_video_retention` y `analytics_get_you_tube_demographics` con la cuenta `6ae95d70993b6de3f0101d16`.
- % a los 30 s (meta: más de 70 %; v45: 58 %).
- % al 1:00 (meta: más de 50 %; v45: 37 %).
- Retención relativa en el primer minuto (meta: más de 0,5; v45: 0,17–0,30).
- Vistas del día 2 y del día 3.

Anotarlo en `INFORME_VIRAL.md`.
