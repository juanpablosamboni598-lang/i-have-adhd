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
