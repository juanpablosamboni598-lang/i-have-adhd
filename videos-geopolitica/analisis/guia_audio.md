# Guía de audio: estilo del canal Niko

> **Qué se midió.** Dos videos del canal con su sonido, entregados por el dueño: **n02** (*MAGIC Teacher WITHOUT Magic*, 23:00) y **n03** (*Vigilante the Rich FEARED*, 20:51). El principal (KucxF6NyP8k) **no está en la carpeta**: lo suyo sigue siendo de oído de Gemini y está aparte, en §4.
> - **[M]** = medido en el archivo. **[F]** = visto en el fotograma de ese segundo. **[G]** = nombre puesto por Gemini, una sola escucha: el sonido existe, el nombre puede fallar. **[P]** = propuesta nuestra.
> - Los niveles van en dB **frente a la voz media** de cada video. El valor de un golpe es su máximo en 50 ms. Con esa misma regla, las sílabas fuertes del narrador llegan a +5 (n02) y +3,5 (n03): un golpe a +5 suena **como una sílaba fuerte**, no el doble.
> - **n03 está en español en este archivo** [M], con título en inglés. Parece la pista doblada, así que sus palabras por minuto y pausas cortas son del doblaje, no del narrador original. Música, silencios y golpes sí sirven, con la duda de si el doblaje cambió la mezcla.
> - Transcripción con Whisper `small` local. Error de tiempo por palabra ≈0,1–0,2 s.

## 0. Lo que nos llevamos
1. **La música va muy baja, unos 20 dB bajo la voz**, y casi no se mueve cuando el narrador calla. [M]
2. **Los golpes importantes van en huecos de voz y suenan tan fuertes como ella** (+1 a +7 dB). [M]
3. **Antes del golpe se quita el sonido**: n03 corta la música 2,4 s antes del choque y deja 1,2 s casi mudos antes del golpe de 0:52. [M]
4. La voz respira: pausa típica de **0,5 s**, y una de 2 s o más cada 25–30 s. [M]
5. Voz al centro; música y ambiente abiertos a los lados. [M]
6. El final habla más lento y n02 repite la escena y el sonido del inicio. [M, F]

## 1. Voz (n02 y n03)

| | n02, inglés | n03, español |
|---|---|---|
| Primera voz | ≈1,3–1,7 s; antes suena el fuego | 0,0–0,1 s |
| 0:00–0:30 / 0:30–1:00 | 148 / 166 palabras/min | 140 / 144 |
| Video completo | **134** | **146** |
| Rango por minuto | 90–158 | 93–178 |
| Dos últimos minutos | **100** | **119** |
| Tiempo sin voz | ≈33 % | ≈31 % |
| Pausa típica (de las de 0,3 s o más) | 0,51 s | 0,48 s |
| Pausas ≥1 s / ≥2 s / ≥3 s | 77 / 53 / 21 | 75 / 42 / 31 |

Todo [M]. El tiempo sin voz y las pausas salen de un detector de voz que también cuenta a los personajes.

**Pausas del gancho:** n02 calla en 0:05,3 (1,5 s, pasa la bola de fuego) y 0:25,8 (2,1 s, el rayo). n03 calla en 0:04,4 (3,4 s, radar y ojo), 0:15,7 (3,1 s, choque) y 0:50,0 (2,5 s, silencio y golpe). [M, F]

**Pausas más largas:** n02, 13:54 (7,7 s), 15:58 (6,9 s), 21:29 (8,6 s), 21:58 (8,7 s) y 22:17 (5,7 s). n03, 4:04 (6,0 s), 14:57 (6,5 s), 16:32 (7,4 s), 18:23 (6,8 s), 18:45 (6,7 s) y 19:35 (9,9 s). Se juntan en el último tercio. [M]

**Timbre [G]:** n02, hombre de 20–30 años, dinámico y cercano, inglés. n03, hombre de 25–45, español neutro, solemne y contenido. Gemini los cree humanos; medir no lo confirma. En los dos hay voces de personajes aparte.

## 2. Música y silencio

| | n02 | n03 |
|---|---|---|
| Sonoridad | −14,5 LUFS | −14,0 LUFS |
| Pico real | −0,8 dB | −0,6 dB |
| Variación (LRA) | 4,6 | 4,5 |
| Fondo en los huecos, sin golpes (cuartil bajo) | **−20 dB** | **−23 dB** |
| Cuánto sube el fondo al callar la voz (mediana) | +1,8 dB | +2,2 dB |

Todo [M]. El fondo junta música y ambiente: sin pistas separadas no se dividen. Margen real de la música ≈±5 dB.

- **Bajada automática con la voz: pequeña, unos 2 dB.** El sitio para la voz lo da el nivel bajo. [M]
- **Tempo: sin resolver.** Sale 103–136 en n02 y 108–152 en n03 según el minuto, señal de que no hay un pulso claro. [M]
- **Instrumentos [G]:** n02, cuerdas, pizzicato y percusión ligera, misterio cómico. n03, zumbido oscuro de sintetizador, luego cuerdas lentas y piano.

**Dónde se corta o vuelve** (medido en el sonido de los lados, donde no está la voz) [M]:
- **n03, inicio:** se apaga en 0:15,9 y vuelve hacia 0:19,7; otra vez fuera 0:28,7–0:30,7; casi mudo 0:50,5–0:51,6.
- **n03, centro:** entre 8:14 y 9:42 desaparece a ratos; vuelve de golpe en 9:43,5.
- **n03, silencio digital total:** 15:54 (2,95 s), 17:25,5 (2,1 s) y 17:57 (1,45 s).
- **n03, final:** sin lados 19:19–19:39; entra fuerte en 19:40,5; fuera 20:08,5–20:13,8 y 20:16,5–20:21; vuelve en 20:21,8 y 20:37,6.
- **n02:** nunca llega a cero. Baja en 0:25,6, 4:59, 9:41, 13:08, 15:15 y 21:34; sube en 2:57, 14:01, 19:47 y 22:19. Tiene huecos casi mudos de 0,4–1,5 s, los más claros entre 10:12 y 11:55.

## 3. Efectos

n02 tiene unos 7 golpes por minuto en huecos de voz que casi la igualan o la pasan (−3 dB o más); n03, unos 5,7. En el primer minuto, 8 y 3. Contando también los flojos, Gemini nombró 11 y 13. [M los fuertes, G los otros]

### n02, 0:00–1:00

| Segundo | Nivel | Qué se ve [F] | Qué suena [G] |
|---|---|---|---|
| 0:00,0–0:01,3 | **+9** en 0:00,1 | Bola de fuego en clase | Llamarada |
| 0:06,6 | +1 | La bola pasa junto a Niko y sale por la puerta | Estallido seco |
| 0:14,0–0:15,5 | −17 | No comprobado | Siseo de fuego en la botella |
| 0:20,5–0:25 | −15 | Bola de fuego en el patio | Silbido continuo |
| **0:26,2** | **+5** | Rayo sobre el mago | Explosión |
| 0:34,5 | −2 | El alumno, de pie en el pupitre | Golpe de madera |
| 0:39,7 | −5 | La clase | Risas |
| 0:44,6 | −10 | Mano con el corcho | Descorche |
| 0:53,4 | Bajo la voz, no separable | Alumnos asombrados | Papel, asombro |
| 0:55,7–0:56,3 | −15 | El alumno con la mano en alto | Chasquido de dedos |

### n02, último minuto

| Segundo | Nivel | Qué se ve [F] | Qué suena |
|---|---|---|---|
| 22:02,7 | +7 | Hombre helado, escarcha | Sin nombre |
| 22:06,0 | +4 | Le toman la mano al helado | Sin nombre |
| 22:21–22:22 | −1, muy abierto a los lados | Ropa al aire, multitud | Sin nombre |
| 22:42,5 | −6 (solo lados) | Tacha "HUMAN" en la etiqueta | Tiza [G] |
| 22:45,0 | +3 | Manos sobre la etiqueta | Sin nombre |
| 22:50,9 y 22:51,9 | +5 | **Vuelve la bola de fuego del inicio** | Rugido de fuego [G] |
| 22:55,7 | 0 | Niko junto a la ventana, con taza | Tiza, según Gemini: dudoso |

### n03, 0:00–1:00

| Segundo | Nivel | Qué se ve [F] | Qué suena [G] |
|---|---|---|---|
| 0:02,4 / 0:03,5 | −10 / −6 | Mano que cierra el cerrojo | Metal, cerrojo |
| 0:05,3 y 0:05,6 | −8 y −7 | Anillo rojo junto al viejo | Dos pulsos de radar |
| 0:06,5 | +2 | Ojo enorme y corte | Sin nombre |
| **0:18,35** | **+3** | Cristales que vuelan y corte a negro | Choque |
| 0:32,8 | −8 | Mazo del juez | Mazo |
| 0:38,4 | −15 | Sala del juicio | Puntero metálico, sin confirmar |
| 0:42,4 | −18 (solo lados) | Manos esposadas o atadas | Tintineo |
| **0:52,5** | **+2** | Entra la mujer sobre blanco | Golpe grave |

Gemini puso el choque en 0:16,2–0:17,8. **Falso:** ahí el nivel cae de −14 a −29 dB, a cámara lenta y sin música; el golpe es en 0:18,35. [M, F]

### n03, último minuto

| Segundo | Nivel | Qué se ve [F] | Qué suena [G] |
|---|---|---|---|
| 20:07,9 | +1 | Puerta y hombre de traje | Puerta pesada |
| 20:21,2–20:23,3 | −10 | Sierra y chispas | Sierra |
| 20:24,7 | −7 | Cae el bloque de la puerta | Bloque de metal |
| 20:41,3 · 41,7 · 42,1 · 42,9 | −8 | La niña toca la pared, anillos amarillos | Sin nombre |
| **20:48,0 · 48,3 · 48,5** | **+2 · +4 · +6** | Niko responde en la pared | Sin nombre |

Los toques de Niko son de 10 a 14 dB más fuertes que los de ella: el sonido cierra la historia. [M]

## 4. Principal KucxF6NyP8k: sigue siendo de Gemini
> **Nada de esta sección está medido.** [T] = calculado con la transcripción automática. [G2] = dos respuestas de Gemini. [G1] = una. No es prueba fuerte.

| Lo que decía la guía | Qué dicen n02 y n03 |
|---|---|
| Voz desde el segundo 0 | A medias: n03 sí, n02 deja antes 1,3 s de efecto |
| ≈180 palabras/min en el gancho | **No es norma:** 140–166 |
| Final más lento | Se confirma en los dos últimos minutos |
| Huecos grandes para la acción | Se confirma |
| "En el gancho solo hay un hueco claro" | **No es norma:** 2 y 3 |
| Música desde el inicio, por debajo | Se confirma, y tiene cifra: ≈−20 dB |
| "Nunca hay silencio total" (una respuesta) | **No es norma:** n03 llega a silencio digital |
| La música para antes del golpe (una respuesta) | n03 lo hace: hace creíble esa versión, no la prueba |
| Unos 5 efectos en 22 s | Densidad parecida: 11 y 13 en 60 s |
| Efectos casi siempre más bajos que la voz | **Falso en n02 y n03** para los golpes en hueco |
| El final repite el sonido del inicio | n02 sí (22:50); n03 cierra con los toques |

### Voz

| Rasgo | Qué hay | Respaldo |
|---|---|---|
| Narrador | Hombre, adulto, cercano, habla de "tú" | G2; el "tú", T |
| Edad aparente | 20–25 según una, 30–40 según otra | Sin resolver |
| Acento | Estadounidense neutro | G1 |
| Energía | "Controlada e íntima" según una, "dinámica y teatral" según otra. Coinciden en que es expresiva, no gritada | G2 en lo común |
| Personajes | Teddy lo hace otra voz, joven | G2 |
| "Ow" de Niko | El narrador según una, un tercer actor según otra | Sin resolver |
| ¿Voz sintética? | Las dos dicen que no. De oído no se puede asegurar | G2, poco fiable |
| Final | Más serena, más baja y con más aire | G1; más lenta, T |

#### Velocidad [T]

| Tramo | Palabras por minuto |
|---|---|
| 0:00–0:30 | ≈182 (error de ±14: una línea que cae dentro o fuera) |
| 0:30–1:00 | ≈174 (±14) |
| 3:15–4:15 (gimnasio) | ≈153 (±7) |
| 19:45–20:53 (final) | ≈134 (±6) |
| **Video completo** | **≈153** (3.194 palabras) |

Por minutos va de 133 a 178. Incluye las pausas, así que dentro de cada frase se habla más rápido.

#### Pausas
El tiempo entre líneas es [T]. La pausa es **estimada**, restando lo que se tarda en decir la línea (error ≈±1 s).

| Segundo | Última frase | Hasta la siguiente voz | Pausa estimada | Para qué |
|---|---|---|---|---|
| 0:20,9 | "Nothing." | 1,9 s | ≈1–1,3 s | Golpe |
| 2:44,7 | "He has 90 guards." | 5,3 s | ≈3,5 s | Remate |
| 5:56,1 | "One month." | 3,7 s | ≈3 s | Peso del plazo |
| **10:15,5** | "Count how many times Otto bounces the ball." | 7,3 s | **≈7 s** | El público cuenta los botes: el sonido es el juego |
| 13:55,1 | "One arm, straight, open palm." | 6,3 s | ≈4,8 s | Acción sin voz |
| 19:33,3 | "This one was never hard." | 4,3 s | ≈4 s | Canasta final |
| 19:37,7 | "We won." | 5,1 s | ≈4,5 s | Celebración |
| 20:37,1 | "Keep the name, Nico." | 5,0 s | ≈2,5 s | Silencio antes de que vuelva la lata |

**Patrón:** voz apretada y un hueco grande donde la acción manda. En el primer minuto solo hay un hueco claro, el de 0:20,9. [T]

#### Énfasis
- "Don't", "strongest", "hit" y "nothing" suenan marcadas. [G1]
- Lo importante va solo, en frase de una a tres palabras: "Nothing.", "One month.", "We won.", "Don't.". [T]
- Los números van en frase corta y seguidos de aire. [T, en los casos de la tabla]

### Música

| Tiempo | Qué pasa | Respaldo |
|---|---|---|
| 0:00 | Ya suena, con sintetizador | G2 |
| 0:06,6 | Al pararse el tiempo se vuelve apagada, "como bajo el agua", y baja | G1; la otra respuesta no oyó el cambio |
| 0:20,5–0:22 | Se detiene antes del golpe | **Contradicho**: la otra dice que nunca hay silencio total |
| 0:22 | Guitarra acústica suave, ambiente relajado | G1 |
| 0:28 | Pulso más activo con la entrada de Vance | G1 |
| 0:40–1:00 | Se suaviza para dejar sitio a la voz | G1 |
| 1:00–19:40 | No escuchado | — |
| 19:40–19:49 | Festiva, con vientos | G1 |
| 19:50–20:40 | Piano y fondo ambiental, lenta | G1 |
| 20:41–20:44 | Vuelve la música rápida del inicio, con la lata | G1 |
| 20:53 | Termina en fundido suave | G1 |

- **Estilo del inicio: sin resolver.** Una oyó pop/lo-fi rítmico con guitarra a 115–120 pulsos/min (estimado); la otra, fondos de sintetizador de misterio a tempo medio-lento.
- **Volumen frente a la voz:** por debajo. Nadie dio una cifra fiable.

### Efectos

#### 0:00–0:30

| Segundo | Qué suena | Acción | Volumen frente a la voz (estimado) | Respaldo |
|---|---|---|---|---|
| 0:00,0–0:01,5 | Silbido de aire rápido | La lata vuela | Más alto según una, más bajo según otra | G2 el sonido |
| 0:05,5–0:07,5 | Burbujeo de gas | La lata gira cerca de la cabeza | Más bajo | G2 |
| ≈0:06,6 | Silbido grave que frena | Se para el tiempo | Más bajo | G1 |
| 0:11,8–0:13,5 (o hasta 0:17) | Tono de escáner con pulso | Líneas de mirada y contador 43 | Más bajo | G2 |
| 0:17,8–0:19,5 | Aire suave | Mano que se mueve | Más bajo | G1 |
| ≈0:21–0:22 | **Golpe seco** | Llega la lata (ver abajo) | Más alto | G2 |
| 0:22 en adelante | Murmullo de pasillo y risas lejanas | Vuelve el mundo | Mucho más bajo | G2 |

Entre 0:24 y 0:30 no citaron ningún efecto suelto, solo voz, música y ambiente. No oyeron un silbido en cada corte.

#### 0:30–1:00 (todo G1)
0:41,5 rotulador que tacha · 0:49,8 estuche de gafas · 0:54,8 clic al encajar las gafas · 0:57,8 lata que rueda y tintinea.

#### Final, 19:40–20:53 (todo G1)

| Segundo | Qué suena | Acción | Volumen (estimado) |
|---|---|---|---|
| 19:40–19:48 | Vítores, aplausos, confeti | Celebración | Alto |
| ≈19:50 | Campanada | Las 8:00 (la voz lo dice hacia 19:46–19:48) | Medio |
| 19:56,5 | Roce de tela | Gorro | Bajo |
| 19:57,8 | Clic fino | Audífono | Medio-alto |
| 20:01,2 | Asa metálica | Fiambrera | Medio |
| 20:06,5 | Toque digital | Borra el video | Medio |
| 20:10,5 | Puerta suave | Teddy en la puerta | Bajo |
| 20:13,5 | Bolsa de papel | Saca el sándwich | Medio |
| 20:17,2 | Eco de golpe y "Ow" | Recuerdo | Medio |
| 20:40,2 | Mordisco crujiente | Justo en el hueco de voz | Alto |
| **20:41,5** | Silbido grave | Vuelve la lata | Alto |
| **20:43,1** | Agarre seco con destello; **sin golpe metálico** | La atrapa | Alto |
| 20:47,3 | Toque suave | Gafas | Medio |
| 20:48,5–20:52 | Pasos | Caminan | Bajo |

La diferencia importa: al inicio la lata suena a **golpe** y al final a **agarre**. El oído también cuenta que el resultado cambió.

### ¿La lata golpea a Niko?
**Probable, sin confirmar.**
- A favor: dos respuestas oyen un golpe seco [G2], hay un hueco de voz donde cabe y luego se oye "You okay?" (0:22,8) y "Ow" (0:24,2) [T].
- **No aclara contra qué da:** una dice "cabeza o gafas", la otra "cabeza". Ninguna oyó un segundo choque contra las taquillas.
- En contra: en la guía de estilo, dos respuestas *vieron* que ladea la cabeza y la lata no toca.
- Su segundo, 0:20,8, no cuadra: "Nothing" empieza hacia 0:20,9. El golpe sería después, ≈0:21,5–0:22,5. [T + estimado]
- "You said ow, then the ball hit you" (20:15) habla de una **pelota**, no de la lata: no sirve como prueba.

Para resolverlo hace falta la grabación con sonido de 0:20,5–0:23.

## Apéndice: **no es Niko**
Otros canales de la carpeta, solo 0:00–1:00. **No son guía de estilo.** Fondo = nivel medio en los huecos frente a la voz, efectos incluidos. [M] Idioma detectado por Whisper; nadie puso nombre a sus sonidos.

| Video | Voz | Sonido |
|---|---|---|
| n01 | Inglés, desde 0,2 s, 142 palabras/min; pausa de 4,7 s en 0:41,5 | −14,2 LUFS; fondo −12 dB |
| n04 | Inglés, desde 0,7 s, 139 palabras/min; pausa de 2,1 s en 0:53,4 | −14,2 LUFS; fondo −12 dB |
| n05 | Inglés, desde 0,6 s, 170 palabras/min; casi sin pausas (máxima 1,0 s) | −14,0 LUFS; fondo −12 dB, muy abierto a los lados |
| n06 | **Italiano**, desde 0,0 s; velocidad no medida; pausa de 2,3 s en 0:15,9 | −16,5 LUFS; pico +0,1, satura; casi mono |
| n07 | **Portugués**; velocidad no medida; pausas ≤0,4 s | −15,3 LUFS; fondo −9 dB |
| n08 | Español, entra tarde (2,8 s), 133 palabras/min; pausas de 3 s | −17,5 LUFS; fondo −9 dB |
| n09 | Español, 71 palabras/min; calla 10 s en 0:13,7 y 0:42,3 | −19,7 LUFS; manda el sonido, no la voz |
| n10 | **Portugués**, desde 0,1 s, 173 palabras/min; pausas ≤0,5 s | −16,1 LUFS; mono |

## Lo que no se pudo saber
- Todo el sonido del principal, incluido si la lata golpea a Niko.
- La voz inglesa original de n03, y si el doblaje cambió su mezcla.
- El tempo, y la música separada del ambiente.
- El nombre de los sonidos marcados "sin nombre" y de los efectos entre el minuto 1 y el último: ahí solo se contaron.
- Si las voces son humanas o sintéticas.

## 5. Receta de mezcla para nuestra prueba (5–10 s)
Todo **[P]**, apoyado en lo medido arriba. **El dueño es el narrador**; no se imita timbre, acento ni actuación del canal.

| Pista | Nivel | Por qué |
|---|---|---|
| Voz | Referencia, al centro. 140–165 palabras/min | n02 y n03 van a 140–166 en el gancho |
| Pausas | 0,3–0,5 s entre frases clave | Pausa típica, 0,5 s |
| Música | **−20 dB** bajo la voz; en los huecos, −17 | Referencia −20 y −23, sube ≈2 dB |
| Ambiente | −24 a −26 dB | Que no tape la música |
| Música y ambiente | Abiertos a los lados | La referencia no es mono |
| **Efectos, grupo** | **×0,425** | = 0,5 × 0,85: el 15 % menos que la mezcla anterior (v56) |
| Golpe principal | −5 dB. **El efecto más fuerte de todos** | La referencia llega a +7; aquí manda la regla del dueño |
| Resto de efectos | −8 a −15 dB | Igual que los secundarios de la referencia |
| Silencio previo | 0,9–1,2 s mudo de verdad, y golpe | n03: 1,2 s mudo, golpe en 0:52,5 |
| Final | −14,5 LUFS (±0,5), pico ≤ −1,5 dB | Referencia −14,5 y −14,0 |

- El 15 % se aplica **una sola vez**, en el grupo. Ya está en `audio.py` (`efe *= 0.425`): **no volver a restarlo**. Los arreglos de §6 cambian efectos sueltos y solo hacia abajo.
- Voz: corte de graves en 80 Hz, −2 dB en 250 Hz, +3 dB en 3,2 kHz, compresor 3:1.
- Ganancia fija y limitador, sin `loudnorm` dinámico, para que el silencio siga mudo.
- Un solo efecto importante a la vez, y solo si explica algo que se ve. El golpe cae en hueco y en el cuadro del corte (±1).

### No copiar
Ni clonar ni usar voz, música o efectos del canal. Música propia y efectos CC0 de `assets/sfx/`.

## 6. Nuestra mezcla contra la referencia
Medida la mezcla de `prueba-estilo/` con el mismo método. [M]

| | Nuestra | Referencia | Juicio |
|---|---|---|---|
| Duración | 10,47 s | — | **Pasa de los 10 s pedidos** |
| Sonoridad / pico | −15,0 LUFS / −1,8 dB | −14,5 y −14,0 / −0,8 y −0,6 | Bien |
| Variación (LRA) | 2,5 | 4,6 y 4,5 | Plana (en 10 s la cifra es orientativa) |
| Velocidad del narrador | 21 palabras en 6,9 s: **≈182/min** | 140–166 | Rápida |
| Pausas entre frases | **Ninguna de 0,15 s o más** en 6,9 s | 0,5 s típica | **Fallo principal** |
| Música con voz | −17 dB | −20 y −23 (fondo) | Unos 3 dB alta |
| Silencio antes del golpe | ≈0,9 s, mudo total | 1,2 s y 2,4 s | Bien |
| Golpe principal (7,97 s) | −5 dB | +2 a +5 | Bajo a propósito |
| Golpe grave de P5 (5,09 s) | **0 dB** | — | **Más fuerte que el principal** |
| Efectos | 14 sonidos en 10,5 s | 11 y 13 en 60 s | **Demasiados** |
| Lados | Mono | Abierta | Falta espacio |

### Arreglos, por orden
1. **Meter aire:** 0,3 s antes de "Parpadeaste", de "Está a uno" y del silencio. `TEMPO` de 1,06 a 1,0 si cabe.
2. **Bajar de 10 s:** quitar una frase. "Y te arden los ojos" libera 1,2 s; con 0,3 s menos de cola y 0,9 s de pausas queda en ≈9,8 s con `TEMPO` 1,06. Es cambio de guion: lo decide el dueño.
3. **Golpe grave de P5:** de 0,42 a 0,17 (−8 dB). Además está en ≈65 Hz y en un celular casi no se oye.
4. **Quitar 4 o 5 efectos:** un zumbido de lámpara, un parpadeo, el crujido de puerta, el chasquido previo al silencio y el toque suave tras el silbido. Quedan unos 9, con el golpe por delante.
5. **Contador:** pops de 0,16 a 0,10 y el último de 0,28 a 0,18; hoy suena a −6 dB encima de "diez metros".
6. **Nota final (9,86 s):** de 0,25 a 0,17; hoy iguala al golpe.
7. **Música:** `db(-11.5)` a `db(-14.5)`, para quedar en ≈−20 dB con voz.
8. **Abrir a los lados** música y ambiente; voz y golpe al centro. Revisar que en mono no se pierda nada.
9. **Sonoridad:** objetivo de −15 a −14,5 LUFS, sin pasar de −1,5 dB de pico.

Al rehacerla, medir otra vez: tres pausas de 0,3 s, golpe principal por encima de todos los efectos, silencio mudo y menos de 10 s. **Falta oírla en un celular**: medir no dice si gusta.
