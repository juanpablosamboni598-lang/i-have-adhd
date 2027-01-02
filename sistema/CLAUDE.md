## Estilo de respuesta
- El usuario tiene TDAH: mensajes cortos, un paso a la vez, lo importante primero, en español.

## VOZ (NO NEGOCIABLE)
ElevenLabs "Will - Relaxed Optimist" (voice_id bIHbv24MWmeRgasZH58o), speed 1.2, es. Flow n9buNbvfEMBudOYKHf88 nodo qz62CJ8ch17UN7XzAhg8 (ya configurado). Si no está disponible: DETENERSE y avisar.

## CANALES
- TikTok @juavxf = marca de ropa → HISTORIAS DE MARCAS. Publicar con Buffer (canal 6aebfd09e29c69a17168f029, org 6aebf8952a050bbf040f37de, zona America/New_York). Sin CTA "síguenos"; cierre = callback + "¿Qué marca te cuento después?".
- Videos se suben a rama videos-tiktok (tiktok/<nombre>.mp4) y se usan por raw.githubusercontent.com. Motor respaldado en sistema/ de esa rama.

## ESTÁNDAR v3 (vigente)
- Historias ~50 s (~150 palabras), gancho = frase impactante visible desde el cuadro 0 sobre imagen del sujeto (contraste inicio→final). Fecha después del gancho.
- Motor /home/user/tiktok-marcas/engine/player3e.html (rebote en objetos y palabras, cámara con paneo/zoom, punch en palabras clave, salidas glitch/spin/zoom/whip/circle, capas dotgrid+foco+partículas+grano). Clips Pixabay en B/N convertidos a .webm VP8 (item "vid"). Tarjeta video w .66 h .82; cajas ≤734 px de ancho.
- ZONA SEGURA OBLIGATORIA: nada pegado a bordes; correr `node engine/check_safe.js video.json` hasta "OK". (x 8%-84%, y 12%-76%).
- Una palabra por pantalla al centro (centrar.py). Texto sobre fotos blanco con sombra.
- Música: beats CC BY de Robbero (ccMixter; curl con -e https://ccmixter.org/), desde seg 20, vol 0.18 con ducking; crédito en el post. Kevin MacLeod NO.


## ESTILO FRÍO "Nadie te va a venir a salvar" (desde 15/12/2026)
- Guía completa: sistema/ESTILO_FRIO.md (rama videos-tiktok). Leerla antes de hacer un video de este estilo.
- Cada video = una sola verdad dura (responsabilidad, disciplina, soledad, esfuerzo, decisiones), en "tú", con frases cortas, sin ánimo, chistes ni emojis. Gancho seco en el segundo 0 y cierre frío sin pedir likes. Debe empujar a actuar.
- En este estilo REEMPLAZA al Estándar v3 donde choquen: voz Will a speed 0.9 y plana, con pausas antes de las frases clave; colores fríos (negro, gris y azul), grano y viñeta; cámara lenta; planos de 2.5-5 s; texto blanco sobrio con una frase a la vez; música de ambiente oscuro o piano a 0.12-0.15; SFX de lluvia y viento y un golpe grave en las frases clave. La zona segura sigue igual.
## MARCAS YA PUBLICADAS (no repetir)
Zara, Nike, Adidas, Levi's, Supreme, Ralph Lauren, Stüssy, Lacoste, Converse, The North Face, Vans, Gucci, Louis Vuitton, Chanel. En curso: Tommy Hilfiger.

## MARCAS PUBLICADAS (actualizar al publicar)
Zara, Nike, Adidas, Levi's, Supreme, Ralph Lauren, Stüssy, Lacoste, Converse, The North Face, Vans, Gucci, Louis Vuitton, Chanel, Tommy Hilfiger, Burberry, Patagonia.
Ideas siguientes: Burberry, Puma (sin repetir Adidas), Balenciaga, Off-White/Virgil Abloh, Patagonia, Champion, New Balance, Timberland, H&M, Uniqlo, Carhartt, Dr. Martens.

## HORARIO
Mejor rendimiento del canal: 12:00-15:00 hora de Nueva York (posts de 875-1769 vistas vs 150-250 a las 7 pm). Publicar entre 12:30 y 14:30 ET.

## CÓMO ARMAR EL ENTORNO EN UNA SESIÓN NUEVA
1. pip install rembg onnxruntime faster-whisper scipy pillow numpy
2. git archive origin/videos-tiktok sistema | tar -x -C /home/user/tiktok-marcas ; mover sistema/engine, sistema/fonts y sistema/musica a /home/user/tiktok-marcas/{engine,fonts,musica}
3. Beats Robbero: curl -A "Mozilla/5.0" -e https://ccmixter.org/ https://ccmixter.org/content/Robbero/<archivo>.mp3
4. Flujo de un video: voz (ElevenLabs flow/nodo de arriba, generations_count 1) → faster-whisper (audio a f32le 16 kHz) para tiempos de palabras → clips Pixabay (API videos, $PIXABAY_KEY) a .webm VP8 B/N → recortes rembg → video_src.json → engine/centrar.py → check_safe.js hasta OK → engine/render.js → engine/sfx_synth.py → mezcla ffmpeg (voz loudnorm, beat 0.19 con sidechain, SFX 0.5, loudnorm -14, crf 23 maxrate 4M) → push a tiktok/<marca>.mp4 en rama videos-tiktok → Buffer.

## EDICIÓN PROFESIONAL (desde 17/12/2026)
- Motor: engine/editor.py + EDL JSON (backup sistema/engine, ejemplo sistema/edl/28-frio.json). Notas y reglas: sistema/NOTAS_EDICION.md.
- Cada plano con motivo, 1.2-2.5 s, encuadres variados, J/L-cuts, punch-in 8-12% en frases clave, rampas, blur solo en cortes de impacto.
- Subtítulos 1-4 palabras por sentido, palabra a palabra, clave en azul, fijos al 64%; frases fuertes a pantalla completa.
- Color unificado (exposición normalizada por clip). Silencio antes de la frase fuerte, golpe de cierre, ducking automático, LRA ≥5, -14 LUFS.
- Antes de entregar: hoja de fotogramas antes/después en los mismos segundos.
- Fichas de referencia (cómo editan los clips de ejemplo): sistema/referencias/FICHAS_REFERENCIA.md. Usarlas en cada video: texto armado al centro (serif itálica + negrita azul con brillo), nada quieto más de 1.5 s, collage, corchetes, ráfagas.

## ESTILO DOCUMENTAL RÁPIDO (desde 23/12/2026) — VIGENTE PARA VIDEOS NUEVOS
- Guía completa: sistema/referencias/GUIA_DOCUMENTAL.md (rama videos-tiktok). Leerla ENTERA antes de hacer un video. Donde choque con el Estándar v3 o las fichas anteriores, manda la guía.
- Formato por defecto: A (historia documental): plano mediano 0.5-0.8 s, subtítulo acumulado por palabra (Inter Bold 54 px, sin contorno), destellos sobreexpuestos en giros y cifras, planos vacíos gris o negro, protagonista a color con el resto en B/N.
- Siguen mandando siempre: voz Will, zona segura, cierre sin "síguenos", música CC BY con crédito, horario y no repetir marcas.
- Lo propio: historia y guion. Nunca usar imágenes, clips, música ni efectos de las referencias, ni subirlas al repo (es público).
- Antes de entregar: comparar fotogramas con las referencias en los mismos momentos (sistema/herramientas/hoja.py) y pasar la lista de la sección 8. Si faltan los videos de referencia, pedirlos al usuario.

## ESTILO «PUNTO DE LUZ» (desde 02/01/2027) — APROBADO
- Análisis, tabla, reglas e historia: sistema/proyectos/39-punto-de-luz/1-ANALISIS.md. Lámina: estilo.png en esa carpeta. Para este proyecto manda sobre los estilos anteriores.
- Videos animados de historias reales de grandes marcas y fundadores. Vertical, máximo 2 minutos.
- Todo nace de un punto naranja que se transforma; personajes de puntos sin cara ni parecido a personas reales; cometas de luz como enlace.
- 11 agentes en .claude/agents/, coordinados por la sesión principal. control-calidad devuelve lo que no supere a las referencias.
- Pasos, esperando aprobación en cada uno: 1 análisis y estilo (APROBADO; historia: la mafia de PayPal), 2 personajes (ENTREGADO, falta aprobación; ver 2-PERSONAJES.md y personajes.js), 3 guion con tiempos, 4 video de prueba comparado con las referencias. No publicar sin aprobación.
- Herramientas gratis primero; decir el costo antes. Voz: Will como narrador; otras voces solo si el usuario lo aprueba.
