# Prompt de la tarea diaria "Video diario Sin resolver (en esta sesión)" (trig_01LjnjwBdzidZwmeyNC6Bjnk)
Pedido del dueño el 13 dic 2026. La sesión de Sin resolver debe poner como prompt de su tarea programada (con `update_trigger`) TODO lo que va debajo de la línea.

---
Tarea diaria del dueño (instrucciones cambiadas por el dueño el 13 dic 2026 tras el análisis de virales): haz y publica el video del día para "Sin resolver" (@sinresolver-q, Zernio 6aeba0b147b98eddfb330b06), sin pedir permiso (ya está autorizado). Corre en esta sesión porque aquí están las muestras de la voz del dueño (`tts/mivoz/sr_*.wav`) y los venvs. Si el dueño dijo "no hagas más", no hagas nada.

0. ANTES DE TODO, baja los cambios del repo: `git fetch origin videos-geopolitica` y `git merge origin/videos-geopolitica` (si hay cambios locales sin commit, haz commit primero). Si hay conflicto en CLAUDE.md, quédate con las reglas del 13 dic del remoto y vuelve a anotar lo tuyo.

1. Lee completos, en este orden: `videos-geopolitica/ANALISIS-VIRALES-SIN-RESOLVER.md`, `videos-geopolitica/CLAUDE.md` (sobre todo "Cambios del análisis de virales (13 dic)" y "Pendientes") y `GUIA_ANIMACION.md`. Si algo de este mensaje choca con esos archivos, mandan los archivos. Ya NO se sigue el modelo de sr02 para el inicio.

2. Tema y guion:
- Si en "Pendientes" hay un "Tema para srNN" con GUION LISTO (hoy: sr06, `sr06/guion.py`, brote zombi en el colegio), úsalo tal cual; solo corrige errores técnicos.
- Si no hay, elige el tema con NexLev sin repetir temas de `sr*/publicacion.json`, siguiendo la sección 5 del análisis:
  - una amenaza que mata (zombis, desastre, apocalipsis);
  - cuentas de supervivencia con números (agua en litros y comida en días, contra el plazo);
  - cada día, un problema y su solución;
  - título tipo "Amenaza: N días ATRAPADO en lugar".
- Reglas del guion:
  - frase 1 = la amenaza en presente; prohibido "Día treinta. Llevas un mes…";
  - nada de "hay que volver al día uno": historia en orden del día 1 al N, con el chip DÍA N DE 30;
  - "Día uno" hacia el 0:45;
  - 4 decorados o más en el primer minuto y máximo 5 planos seguidos en el mismo decorado;
  - un `gp` por escena;
  - final en suspenso con parte 2;
  - 2 datos reales con fuente verificada.
- Solo personajes aprobados (Nico, Don Ramiro, Manolo), narrador `VOZPRE=dueno`, sin intro ni nombre del canal, 5–9 min.

3. Motor: copia el último motor (`index47.jsx` → `index48.jsx` o el siguiente) y agrega lo que pida el guion. Para sr06:
- token `zombi`: la capa `gente` dibujada como zombis de caricatura (piel verde grisácea, ropa rota, brazos al frente, caminar lento, sin sangre);
- miniatura `THUMBSR06`, como dice el docstring de `sr06/guion.py`.
Revisa lo nuevo en una hoja de cuadros antes del render completo. Render SOLO con `render_limpio.sh` (nunca `--concurrency` mayor que 1), en primer plano y con llamadas de menos de 10 min.

4. QC completo: `qc_video.py`, `revisar42.py`, detector de mosaicos, transcripción de la voz y hoja de contactos. Revisa también los decorados del primer minuto y los planos seguidos contra las reglas. Corrige lo flojo antes de subir.

5. Miniatura con el motor (`THUMBSRNN`), según la regla 9 del 13 dic y la sección 5 del análisis:
- la amenaza a escala (por ejemplo, la horda);
- texto grande con el número ("30 DÍAS") + una píldora roja con la amenaza;
- menos personajes en fila.

6. Publica:
- `posts_create_post` a la 1:00 pm Bogotá (o a la hora de más audiencia según `analytics_get_best_time_to_post`), dejando al menos 5 h desde la última publicación del canal.
- IDIOMA OBLIGATORIO: sin él, YouTube muestra el video en Brasil y EE. UU. (sr02: 79 % de las vistas vinieron de Brasil).
  - Si `posts_create_post` acepta `defaultLanguage`/`defaultAudioLanguage` para YouTube (revísalo con `docs_search` de Zernio), ponlos ahí en `es`.
  - Además, apenas quede publicado, usa `posts_update_post_metadata` con `default_language: es` y `default_audio_language: es`.
  - Si la sesión va a terminar antes de la publicación, programa con send_later un aviso en esta sesión para 10 min después de la hora de publicación que lo haga.

7. Mide el video de Sin resolver publicado hace 3 días:
- `analytics_get_you_tube_video_retention`: % a los 30 s, % al 1:00 y retención relativa;
- `analytics_get_you_tube_demographics`: países.
Compáralo con las metas de la sección 6 del análisis (meta: 90 % o más de países hispanohablantes) y anótalo en INFORME_VIRAL.md.

8. Guarda `srNN/publicacion.json`, anota en CLAUDE.md, haz commit y push, y avísale al dueño con el título, la hora, el link y la medición del punto 7.
