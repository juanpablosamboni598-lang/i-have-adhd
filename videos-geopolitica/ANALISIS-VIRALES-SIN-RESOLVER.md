# Análisis de videos virales: canal Sin resolver (sesión "Sin resolver: canal nuevo con el estilo jxseng"; carpetas `srNN` de la rama `videos-geopolitica`)

Hecho el 13 dic 2026. **Leer completo antes de hacer cualquier video de Sin resolver.** No hay una rama propia de Sin resolver: los dos canales viven en `videos-geopolitica`. El de jxseng está en `ANALISIS-VIRALES.md`.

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

Otros virales del formato "N días atrapado", vistos en NexLev pero sin analizar a fondo:
- [Zombie Outbreak: 365 Days Trapped In A Gas Station](https://www.youtube.com/watch?v=l6p_Np_-GxQ) (Outlast365, 4.200 subs, 22 videos): 379.397 vistas.
- [Zombie Apartment Survival 1 Year](https://www.youtube.com/watch?v=TsADgaT6ucE) (Beanie Survives, 9.940 subs, 11 videos): 559.799.
- [Billionaire Bunker Survival: 1 Year](https://www.youtube.com/watch?v=SK1yUh93iUU) (Survival Scenarios, 1.130 subs, 13 videos): 213.606.
- [How I'd Survive All Of Us Are Dead](https://www.youtube.com/watch?v=GHihFHLSPlU) (Spo0ky, 50.500 subs): 587.028.
- [¿Qué pasaría si te quedaras atrapado con tu crush… y solo hubiera una cama?](https://www.youtube.com/watch?v=W6jvCgGamLE) (¿Y luego qué?): 278.576 en 2 semanas.
- En `sr05/guion.py` la sesión de Sin resolver anotó otros dos virales: "1 Year Trapped in a Billionaire's Underwater Bunker" (410 mil) y "Trapped In Walmart After Closing 1 Year" (5,2 M). Sin confirmar (no los revisé).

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

## 3. Nuestros videos de Sin resolver (datos medidos)
- Canal [@Sinresolver-q](https://www.youtube.com/@Sinresolver-q): 192 suscriptores. 4 videos públicos (13 dic): sr01 261 vistas, sr02 315, sr03 180, sr04 74 (sr05 sale el 13 dic a la 1:00 pm). Descripción del canal: "El mejor canal de ia".
- **Idioma.** Visto desde Estados Unidos (NexLev), sr01, sr02 y sr03 aparecen con el título en inglés (por ejemplo, "What would happen if you were TRAPPED in an airport for 30 days? ✈️"); sr04 aparece en español. En el repo no hay ningún paso que ponga `default_language` en los videos de Sin resolver.
- **Países de sr02** (13 dic): Brasil 129, México 13, Argentina 11, Venezuela 11. O sea, 129 de 164 vistas (79 %) vinieron de Brasil. Edad de los que tienen sesión iniciada: 13–17 años, 100 %.
- Para comparar, el canal en los últimos 90 días: México 1.181, Perú 841, Chile 733, Argentina 613… y Brasil solo 171. Edad: 25–34 35,7 %, 35–44 28,9 %, 45–54 13,2 %, 18–24 10,1 %, 13–17 5,9 %.
- jxseng sí pone idioma `es` al publicar, y su v45 tuvo 100 % de países hispanohablantes.
- **Retención de sr02** (6:30, datos al 13 dic): 85 % a los 8 s → 65 % a los 12 s → 50 % a los 16 s → 44 % a los 20 s → 29 % a los 31 s → 22,5 % a los 39 s → 16 % a los 59 s → 12 % al 1:18 → 6 % a la mitad → 3 % al final. Retención relativa: 0,54 al empezar, 0,13 a los 16 s y entre 0,04 y 0,07 del segundo 39 al 1:18 (de los peores videos de su duración; 0,5 es la mediana).

| Video | Duración | Palabras | Palabras/min | Voz empieza | Palabras 0–15 s | Pausas de más de 1,5 s | Decorados (1.er minuto / total) | Planos |
|---|---|---|---|---|---|---|---|---|
| sr02 | 6:30 | 982 | 151 | 0,15 s | 44 | 8 | — | — |
| sr04 | 6:16 | 955 | 152 | 0,15 s | 39 | 7 | 2 / 8 | 56: 24 primeros planos, 14 medios, 10 generales, 3 contrapicados, 2 siluetas; 3 objetos |
| sr05 | 5:53 | 886 | 151 | 0,15 s | 41 | 6 | 3 / 7 | 54: 24 primeros planos, 12 medios, 10 generales, 3 contrapicados, 2 siluetas; 3 objetos |

- **Inicio** (sr02, sr04, sr05): los tres empiezan igual, "Día treinta. Llevas un mes entero…", con un resumen de cómo vives. Después el guardia te encuentra y el video vuelve atrás con "Para entender cómo llegaste aquí, hay que volver al día uno":
  - sr02: lo dice en el 0:35,1 y la escena del día 1 empieza en el 0:39,5;
  - sr04: 0:37,9 y 0:42,3;
  - sr05: 0:39,2 y 0:43,6.
- Planos seguidos en el mismo decorado: hasta 9 en sr04 y 10 en sr05.
- **Lo que está en juego:** que el guardia te encuentre (etiqueta "SOSPECHA 100%") y tu energía como pila (9 % en sr04, 7 % en sr05). Ninguna amenaza de muerte.
- **Datos del video:** 2 por video, en la descripción y en una `nota:` de 1 s (sr04: robo de la Mona Lisa en 1911 y visitantes del Louvre).
- **Final:** sr04 termina con una placa en honor a Manolo y una pregunta; sr05, con la llave del búnker y una pregunta. No hay suspenso de serie.
- **Voz (configuración real):** la del dueño con Qwen3-TTS (`VOZPRE=dueno`, muestras en `tts/mivoz/sr_*.wav`, fuera del repo). `TEMPO = min(1.1, max(0.88, 150 / palabras por minuto originales))`, es decir, apunta a 150 palabras por minuto. `LEAD=0.05`, `TAIL=0.25`, énfasis con `multivoz.py enfasis` y personajes con edge-tts.
- **Mezcla real** (`pipelinesr04.sh` → `ensamblar_cartoon.sh`, mezcla 2):
  - Voz: paso alto en 80 Hz, −2 dB en 250 Hz, +3 dB en 3,2 kHz, compresor 3:1 y limitador 0,95.
  - Música: 11 dB por debajo de la voz, medido en LUFS (el `MUSVOL=0.4` queda reemplazado por ese cálculo), con ducking 8:1.
  - Efectos reales (`SFXREAL=1`): igualados en sonoridad y multiplicados por 1,3 (`SFXREL`), por 0,85 y por 0,5 (`SFXVOL`); 1,1 efectos por segundo, con ducking 3:1. Whoosh aparte en 0.
  - Ambiente `AMB=1` y video a 1400 kb/s (`VBITRATE`).
- **Subtítulos:** ninguno (`NOSUBS=1`).
- **Tipografía del motor:** `Inter Display, Inter, Arial, sans-serif`, peso 900 (no se confirmó cuál sale en el render).
- **Colores de las etiquetas de neón:** v #5CFF9A, r #FF4F5E, a #5CE8FF, d #FFD23F, m #FF6FD8.
- **Miniaturas** (hechas con el motor, `THUMBSR04` y `THUMBSR05`):
  - Composición: Nico, Manolo y Don Ramiro en fila y centrados; fondo desenfocado; arriba, la pila roja ("9%" / "7%") y "SOSPECHA 100%" en rojo; abajo, "30 DÍAS" en amarillo.
  - sr04 medida: brillo 62 %, saturación 34 %, píxeles muy saturados 7 %, contraste 60,6; colores dominantes #3A2631, #D0B8A7, #BEA38E, #7E6B61.
  - sr05 medida: brillo 55 %, saturación 32 %, muy saturados 11 %, contraste 56,2; colores dominantes #2D2A3D, #A9ABB6, #7E626B, #948A89.

## 4. Diferencias, lado a lado
| Tema | Virales | Sin resolver | Estado |
|---|---|---|---|
| Público por idioma | — | sr02: 79 % de Brasil; títulos en inglés fuera de Latinoamérica | Comprobado |
| Gancho, frase 1 | Escena en presente con la amenaza (V3 0:00, V4 0:00) | Resumen: "Día treinta. Llevas un mes…" | Comprobado |
| Gancho, pago y salto atrás | V4: "Día uno" a los 0:45, sin volver atrás. V3: adentro del refugio a los 1:12, sin volver atrás | Vuelve al día uno a los 0:35–0:39, después de 35–39 s de resumen | Comprobado |
| Retención | — | sr02: 50 % a los 16 s y 22,5 % a los 39 s | Comprobado |
| Lo que está en juego | Muerte (zombis a 60 m, ceniza tóxica en media hora) | Que el guardia te encuentre; pila de energía | Comprobado |
| Cuentas de supervivencia | V4: 12 L de agua; 4.800 calorías ÷ 600 = 8 días, para 30 | Pila de energía en % | Comprobado |
| Estructura por día | V4: problema → solución | Día N con una anécdota | Comprobado |
| Ritmo de voz | 154–161 palabras/min | 151–152 | Comprobado (casi igual) |
| Densidad del gancho | 40–46 palabras en 15 s | 39–44 | Comprobado (igual) |
| Respiros sin voz | V2–V4: ningún tramo de más de 2 s sin texto | 6–8 pausas de más de 1,5 s | Comprobado en la transcripción |
| Duración | 8:00–14:15 (V4 8:00) | 5:53–6:30 | Comprobado |
| Final | V4: suspenso a mitad de la acción + "Next part is coming" | Cierre redondo + pregunta | Comprobado |
| Animación y cámara | Sin confirmar | 2–3 decorados en el primer minuto; hasta 9–10 planos seguidos en el mismo lugar; buena variedad de planos (10 generales) | Lo nuestro, comprobado |
| Ilustración | Miniaturas: V4 con horda a escala y atardecer; V3 con utilería y luz cálida | Fondo desenfocado y 3 personajes en fila | Comprobado en las miniaturas; el video de los virales, sin confirmar |
| Voz (timbre, emoción) | Sin confirmar | Voz del dueño, apuntando a 150 ppm | — |
| Música | Marcas de [música]: V3 13, V4 1 (volumen sin confirmar) | Música 11 dB bajo la voz, con ducking | Volumen de los virales sin confirmar |
| Efectos de sonido | Sin confirmar | Efectos reales, 1,1 por segundo | — |
| Subtítulos | Sin confirmar | Ninguno | — |
| Títulos | V4: "Amenaza: N días atrapado en lugar" (9 palabras). V3: atrapado con la crush (14) | "¿Qué pasaría si quedaras ATRAPADO N días en…?" (10–13 palabras + emoji) | Comprobado |
| Texto de miniatura | V4: "30 DAYS" + píldora roja "60 METERS ABOVE". V3: "TÚ / TU CRUSH" | "30 DÍAS" + pila + "SOSPECHA 100%" | Comprobado |
| Color de miniatura | V4: saturación 31 %; V3: 63 % | 32–34 % | Comprobado: V4 es igual de apagada y funcionó. Falta la amenaza, no el color |
| Identidad del canal | — | Nombre "Sin resolver" y descripción "El mejor canal de ia" no dicen que hay historias de supervivencia | Comprobado |

## 5. Qué cambiar en Sin resolver, por prioridad
1. **Idioma en cada video nuevo.** Justo al publicar: `posts_update_post_metadata` con `platform: youtube`, `default_language: es` y `default_audio_language: es`, igual que jxseng. Meta: 90 % o más de países hispanohablantes (sr02: 21 %). sr01–sr05 ya lo tienen (el dueño lo aprobó; puesto el 13 dic).
2. **Primera frase = la amenaza, en presente.** Prohibido empezar con "Día treinta. Llevas un mes…". Modelos: V3 0:00 y V4 0:00.
3. **No volver al día uno.** Contar en orden del día 1 al día N, con el contador `DÍA N DE 30` (el `chip`). Llegar al "Día uno" hacia el 0:45, como V4. Hoy se vuelve atrás en 0:35–0:39 (sr02, sr04, sr05).
4. **Amenaza que mata y cuentas con números**, como V4:
   - agua en litros y comida en días, comparadas con el plazo (8 días de comida para 30);
   - cada día, un problema y su solución;
   - el guardia puede quedarse como aliado.
5. **Final en suspenso con parte 2**, como V4 (7:50–7:55): termina a mitad de la acción y anuncia la siguiente parte.
6. **Miniatura:**
   - la amenaza a escala, como la horda de V4;
   - un texto grande con el número ("30 DÍAS") + una píldora roja con la amenaza;
   - menos personajes en fila (V4 tiene 1 personaje + la horda; V3, 2 personajes + 2 etiquetas);
   - el color puede seguir como está (V4 mide 31 % de saturación).
   - Tipografía de los virales: sin confirmar.
7. **Mundo:** 4 decorados o más en el primer minuto (sr04: 2; sr05: 3) y máximo 5 planos seguidos en el mismo decorado (sr04: 9; sr05: 10). Mantener la variedad de planos que ya hay (10 generales por video). El motor tiene 28 decorados (los 24 de jxseng + aero, mall, bunker, museo2).
8. **Título:** probar el formato de V4, "Amenaza: N días ATRAPADO en lugar" (9 palabras), en lugar de "¿Qué pasaría si quedaras ATRAPADO…?" (10–13 palabras + emoji).
9. **Canal:** cambiar la descripción "El mejor canal de ia" por una que diga de qué trata el canal (lo hace el dueño en YouTube Studio).
10. **No cambiar:**
    - la velocidad de voz (151–152 ppm, ya como los virales);
    - la densidad del gancho (39–44 palabras en 15 s, igual);
    - la música, los efectos y los subtítulos (no hay datos de los virales para comparar).
11. **Duración:** alrededor de 6 min mientras la retención a los 30 s esté por debajo de 70 % (sr02: 29 % a los 31 s).
12. **Dónde buscar virales** (para elegir tema cuando no hay guion listo):
    - **NexLev.** Con el plan gratis funcionan (comprobado el 13 dic): `faceless_outliers_videos`, `youtube_search`, `youtube_video_details`, `youtube_video_comments` y `get_video_transcript` (el plan da 5 al día: usar 2 como mucho, para que le alcancen a la otra sesión). No funcionan "ver video" (`watch_youtube_video_and_ask`) ni la extracción de cuadros.
    - **Qué buscar:** el formato del canal ("días atrapado", "days trapped", "qué pasaría si quedaras atrapado"). Solo videos de 200 mil vistas o más, de los últimos 90 días y de canales con menos de 50 mil suscriptores (como V4), para que el éxito venga del video y no del tamaño del canal. Sin repetir temas de `sr*/publicacion.json`.
    - **Qué anotar** en las secciones 1 y 2 de este archivo: link, vistas, fecha, suscriptores y, con la transcripción, el segundo exacto de la amenaza, del "Día uno" y del final en suspenso. La miniatura se ve gratis con `vidiq_get_images`.
    - **Lo que no se puede ver gratis:** la animación, la imagen dentro del video, la música y los efectos de los virales. Eso queda "sin confirmar" y siguen mandando `GUIA_ANIMACION.md` y la mezcla de la sección 3. `vidiq_video_watch` sí ve el video, pero cuesta 25 créditos de vidIQ por video: solo con permiso del dueño. Los cuadros automáticos de YouTube (`hq1`–`hq3.jpg`) pedidos por vidIQ devuelven la misma miniatura (probado el 13 dic).
    - **Copiar solo la mecánica** (amenaza, orden, cuentas con números), nunca personajes, marca, diálogos ni cuadros.

Aplicado el 13 dic: `sr06/guion.py` (brote zombi, 30 días atrapado en el colegio) sigue los puntos 2 a 5. Falta que esta sesión dibuje los zombis (token `zombi`, descrito en el docstring del guion) y que se ponga el idioma al publicar.

## 6. Cómo saber si funcionó (3 días después de publicar)
Zernio: `analytics_get_you_tube_video_retention` y `analytics_get_you_tube_demographics` con la cuenta `6aeba0b147b98eddfb330b06`.
- Países: 90 % o más hispanohablantes (sr02: 21 %).
- % a los 30 s: más de 70 % (sr02: 29 %).
- % al 1:00: más de 50 % (sr02: 16 %).
- Retención relativa en el primer minuto: más de 0,5 (sr02: 0,04–0,13).

Anotarlo en `INFORME_VIRAL.md`.
