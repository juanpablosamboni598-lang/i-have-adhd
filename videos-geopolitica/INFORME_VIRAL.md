# Por qué jxseng no se viraliza (informe del 10 dic 2026)

Fuentes: YouTube Analytics por Zernio (retención, vistas diarias, demografía), vidIQ (tráfico 20 nov–9 dic), NexLev (virales comparados).

## Datos clave
| Video | Duración | Vistas día 1 | Vistas días 2+ | Quedan a los 30 s | Quedan al 1:00 | Al final | Retención vs. videos de igual largo |
|---|---|---|---|---|---|---|---|
| v42 batería social | 7:00 | 602 | 0 (hasta el día 3) | 60 % | 39 % | 8 % | peor que el 80 % (0,18–0,20) |
| v41 IQ | 6:43 | 486 | 20 | 58 % | 28 % | 6 % | peor que el 85 % (0,13–0,15) |
| v34 medidor de amor | 6:13 | 340 | 191 en 6 días | 43 % | 30 % | 5 % | peor que el 87 % (0,11–0,19) |
| Short s02 (3 días sin dormir) | 1:30 | 1329 | — | 52 % visto en promedio | | 20 % | cerca de la media (0,44–0,79) |
| Short E-6X (ganar o ser feliz) | 1:44 | — | — | | | 12 % | cerca de la media (0,33–0,57) |

- Tráfico de los largos: sugeridos 5453 vistas (64 s, 17 %), búsqueda 372, suscriptores 426, Inicio 0.
- Público (30 días): 25–34 años 35 %, 35–44 26 %, 45+ 24 %, 18–24 11 %, 13–17 4 %. 55 % hombres. México, Perú, España, Argentina, Chile, Colombia.
- v43 y v44 todavía no tienen curva (YouTube tarda 2–3 días).

## Las 3 causas (con pruebas)
1. **La gente se va en los primeros 30–50 s y YouTube deja de mostrar el video al día 2.** Cada largo saca casi todas sus vistas el primer día (v42: 602 el día 1 y nada después; v41: 486 y luego 20). Es la prueba que hace YouTube con un grupo pequeño: como la retención queda entre el 13 % y el 20 % peor de los videos de igual duración, no lo empuja a más gente ni a Inicio (0 vistas de Inicio).
2. **Las caídas más fuertes coinciden con la tarjeta de título y el arranque lento.** v42 pierde 5 puntos de golpe a los 42–46 s, justo cuando entraba la tarjeta de título (39–51 s). v41 baja de 56 % a 35 % entre los 32 y 48 s (tarjeta y teasers). v34 baja de 57 % a 43 % entre los 22 y 30 s. Los virales comparados dicen la premisa en el segundo 1–2 y no paran la historia.
3. **El público que llega no es el del tema.** El 85 % de quienes ven son adultos de 25 años o más, que llegan desde videos sugeridos muy dispersos (teoría de Peppa Pig, Roblox, vlogs) y no buscaban historias de colegio y crush. Los Shorts sí funcionan (retención en la media, 1300+ vistas): el formato y la animación no son el problema; el problema es el arranque y a quién le llega el video largo.

Lo que NO es la causa (revisado): no está marcado "para niños", sin reclamos de música ni restricciones, el idioma ya está en español en los 19 videos, el ritmo de narración (148–150 palabras por minuto) es igual al de los virales.

## Qué cambiar, por prioridad
1. Inicio nuevo (ya aplicado desde v45): premisa + consecuencia en la frase 1, problema antes del segundo 15, sin tarjeta de título ni teasers. Meta: más de 70 % a los 30 s.
2. Títulos y miniaturas más claros para quien no conoce a los personajes: la situación en 5–7 palabras y un número grande en la miniatura.
3. Usar los Shorts como puerta: un Short por video largo con el mejor momento del inicio y el enlace al largo.
4. Bajar la duración a 5–6 min mientras la retención sea baja; subirla solo cuando más del 35 % llegue a la mitad.

## Plan de prueba (3 videos, cambiar una cosa a la vez)
| Video | Cambio | Qué medir a los 3 días |
|---|---|---|
| v45 celos | Solo el inicio nuevo | % a los 30 s y al 1:00, vistas del día 2 y 3, retención relativa (meta > 0,30) |
| v46 | Inicio nuevo + Short del mismo tema el mismo día | Vistas al largo desde Shorts, vistas del día 2 y 3 |
| v47 | Lo anterior + título/miniatura con número grande y menos personajes | Clics (CTR), vistas de Inicio (meta > 0) |

Si v45 sube a más de 70 % a los 30 s y sigue sacando vistas el día 2, el inicio era la causa principal.

## Mediciones a los 3 días
- **v46** (cuánto te quieren, 5:25, inicio "Imagina que…"; medido el 14 dic con Zernio, rango que devolvió la API: 11 dic): 30 s **65 %** (meta > 70 %), 1:00 **46 %** (meta > 50 %), mitad 14 %, final 7 %. Retención relativa en el primer minuto 0,15–0,31 (meta > 0,5). Países: MX 90, CO 53, VE 53, AR 50, BO 20, EC 17, CL 15, PE 15, DO 14, ES 12, US 12 (≈97 % hispanohablantes). Comparado con v45 (58 % / 37 %): mejor a los 30 s y al 1:00, pero sin llegar a las metas. Vistas del día 2: no las da este endpoint.
- **sr03 (Sin resolver, 4yEmuW7S0VQ, publicado 11 dic; medido 14 dic, datos del 12 al 14 provisionales):** 6:02 min, unas 89 vistas en la curva. A los 30 s: 39 % (meta >70 %, no). Al 1:00: 17 % (meta >50 %, no). Retención relativa en el primer minuto: 0,04–0,10 (meta >0,5; muy abajo de videos de su largo); sube a 0,44–0,48 a mitad y al final entre los pocos que siguen. La mitad se va antes de los 18 s (5 % del video). Países (solo usuarios con sesión): México 21 vistas, 100 % hispanohablante (meta ≥90 %, sí; ya con idioma `es` desde el 13 dic). Lectura: el problema de sr03 es el inicio, no el país. sr06 ya trae las reglas del 13 dic (frase 1 en presente, pago antes de 0:40, 4+ decorados en el primer minuto).
- **v47** (leer la mente, 5:20, inicio "Imagina que…", primera voz Qwen de Marco; medido el 15 dic, rango de la API: 12 dic): 30 s **48 %** (meta > 70 %), 1:00 **35 %** (meta > 50 %), mitad 13 %, final 5 %. Retención relativa en el primer minuto 0,16–0,29 (meta > 0,5). Países: MX 77, AR 55, VE 44, CO 32, DO 27, EC 25, US 19, PE 16, CL 14, BO 13, ES 13 (≈95 % hispanohablantes). Peor que v46 (65 % / 46 %) y que v45 (58 % / 37 %): pierde la mitad antes de los 30 s. Posibles causas (sin confirmar): la miniatura "¿ME PIENSA?" no se entendía y el gancho tardaba en mostrar el peligro.
- **v48** (retroceder 10 s, 5:21, ya con reglas del 13 dic; medido el 17 dic, rango de la API 13–14 dic, 112 vistas en la curva): 30 s **≈54 %** (meta > 70 %), 1:00 **≈28 %** (meta > 50 %), mitad 13 %, final 7 %. Retención relativa en el primer minuto 0,14–0,20 (meta > 0,5). Mejor a los 30 s que v47, pero cae fuerte entre 0:30 y 1:00.
- **v49** (corazón, 5:16; medido el 17 dic, rango de la API 14 dic, 199 vistas en la curva): 30 s **≈41 %**, 1:00 **≈24 %**, mitad 11 %, final 8 %. Retención relativa en el primer minuto 0,12–0,22. Más vistas que v48 pero se van antes: la mitad se pierde antes de los 16 s (5 % del video). Posible causa (sin confirmar): el inicio no muestra rápido lo que promete la miniatura.
- **sr06 (Sin resolver, s9GeurPsFfg, brote zombi, primer video con las reglas del 13 dic; medido 17 dic, datos desde el 15 provisionales):** 5:47, unas 110 vistas en la curva. A los 30 s: **31 %** (meta >70 %). Al 1:00: **19 %** (meta >50 %). Retención relativa en el primer minuto: **0,14–0,34** (meta >0,5; mejor que sr03, sr04 y sr05, que van en 0,04–0,12, pero lejos de la meta). La mitad se va antes de los 17 s. Países: México 29, Argentina 14, Perú 12 (100 % hispanohablante, sí). Lectura: con la frase 1 en presente y la amenaza grande el primer minuto rinde algo mejor contra videos de su largo, pero la caída fuerte sigue en los primeros 15 s: hay que probar el gancho de los 3 primeros segundos (imagen de la amenaza ya en pantalla + pregunta directa) y miniatura/título que prometan exactamente lo que se ve al abrir.
- **sr04 (museo, cCOmMANuAN0; medido tarde, 17 dic):** 6:17, unas 131 vistas. 30 s: 40 %. 1:00: 22 %. Relativa primer minuto: 0,09–0,12. Países: México 29, Argentina 12 (100 % hispanohablante).
- **sr05 (búnker, wcDCKTfozYk; medido tarde, 17 dic):** 5:53, unas 48 vistas. 30 s: 24 %. 1:00: 10 %. Relativa primer minuto: 0,04–0,10. Países: YouTube no los da (pocas vistas con sesión).
- **sr07 (Sin resolver, 0dwblEJ_EnA, niebla en el supermercado; medido 20 dic, datos desde el 18 provisionales):** 6:22, unas 97 vistas en la curva. A los 30 s: **32 %** (meta >70 %). Al 1:00: **23 %** (meta >50 %). Retención relativa en el primer minuto: **0,12–0,27** (meta >0,5); el final sí rinde (0,6–0,79 desde el 85 %: el que se queda, termina). Países: **Indonesia 27, México 22 (45 % hispanohablante; meta ≥90 %, NO)**, aunque tiene idioma `es`/`es` desde la 1:11 pm del día de publicación. Lectura: la caída sigue en los primeros 10 s (28 % se va en el primer 2 %) y aparece tráfico de Indonesia; revisar si el título con emoji y "ATRAPADO" se está mostrando traducido.
- **sr08 (Sin resolver, pWMIs22KITY, diluvio en el edificio, miniatura del dueño; medido 23 dic, datos desde el 21 provisionales):** 6:15, solo **22 vistas** en la curva (muy pocas). A los 30 s: **36 %** (meta >70 %). Al 1:00: **27 %** (meta >50 %). La mitad se va hacia los 15–17 s. Retención relativa en el primer minuto: **0,04–0,05** (la más baja desde sr05; con 22 vistas es poco fiable). Países: YouTube no los da (pocas vistas con sesión). Conclusión: el problema sigue en los primeros 15 s y además casi no hay impresiones.
- **v52** (12 regalos secretos, 9:03, primer video con el estilo nuevo; medido el 25 dic, rango 20–24 dic con datos desde el 23 provisionales, unas 800 vistas en la curva): 30 s **≈52 %** (meta > 70 %), 1:00 **≈26 %** (meta > 50 %), mitad 6 %, final 4 %. Retención relativa en el primer minuto 0,12–0,27; sube a 0,6 entre el 73 % y el 83 % del video. La mitad se va antes de los 32 s: el gancho lo contaba el narrador y el plano medio era de 2,5 s. v53 todavía sin curva (medir hacia el 26–27 dic).
- **sr09 (Sin resolver, nyYXHsmN9zs, volcán bajo la ceniza; medido 25 dic, la API solo devolvió el 22 dic):** 6:19, unas 114 vistas en la curva. A los 30 s: **≈31 %** (meta >70 %). Al 1:00: **≈19 %** (meta >50 %). La mitad se va antes de los 15 s (4 % del video). Retención relativa en el primer minuto: **0,07–0,11** (meta >0,5); el final rinde (0,5 desde el 89 %). Países: **Indonesia 66, Brasil 20 (0 % hispanohablante; meta ≥90 %, NO)**, aunque tiene idioma `es`/`es` desde la 1:10 pm. Lectura: el tráfico de Indonesia crece (sr07 27 % → sr09 77 %); el idioma no basta. Posible causa: el título con "ATRAPADO" y emoji se muestra traducido a quien no habla español. Propuesta para el dueño: probar un título sin emoji y con más palabras en español, o revisar en YouTube Studio la fuente de tráfico de Indonesia.
- **sr10 (Sin resolver, F8z8gNViM64, ola de calor en el metro; medido 26 dic, la API solo devolvió el 23 dic):** 6:35, unas 73 vistas en la curva. A los 30 s: **≈40 %** (meta >70 %). Al 1:00: **≈28 %** (meta >50 %). La mitad se va hacia los 20 s (5 % del video). Retención relativa en el primer minuto: **0,09–0,13** (meta >0,5). Países: **México 26, Argentina 19, Chile 12 (100 % hispanohablante; meta ≥90 %, SÍ)**. Lectura: el mejor 30 s desde sr04 y vuelve el público hispano (sr09 había sido 0 %), pero el primer minuto sigue muy por debajo de videos parecidos.
- **v53** (Nochebuena en tu casa, 8:12; medido el 26 dic, rango 23–26 dic, todo provisional, unas 1.100 vistas en la curva): 30 s **≈50 %** (meta > 70 %), 1:00 **≈24 %** (meta > 50 %), mitad 6 %, final 4 %. Retención relativa en el primer minuto 0,16–0,29; pasa de 0,5 desde el 73 % del video. Casi igual que v52 (52 % / 26 %). v54 todavía sin curva (medir hacia el 28 dic).

- **sr11 (Sin resolver, IFCdCENu7XU, tormenta solar; intento del 27 dic):** la API de YouTube todavía no devuelve curva ni países (solo cubre hasta el 24 dic). Repetir el 28 dic.
