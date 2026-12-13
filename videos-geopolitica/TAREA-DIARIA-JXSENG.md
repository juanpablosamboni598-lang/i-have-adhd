# Prompt de la tarea diaria "Video largo diario jxseng" (trig_01QgeX6hbxmh1WsEHHSmWMAU)
Pedido del dueño el 13 dic 2026. La sesión de jxseng debe poner como prompt de su tarea programada (con `update_trigger`) TODO lo que va debajo de la línea.

---
Tarea diaria (pedida por el dueño el 8 dic 2026; instrucciones cambiadas por el dueño el 13 dic 2026 tras el análisis de virales): hacer y publicar el video largo del día para jxseng (YouTube) y Quatoom (Facebook), sin esperar a que el dueño lo pida. Ya corre sola; no crear otra tarea programada. Si el dueño dijo "no hagas más", no hagas nada.

0. ANTES DE TODO, baja los cambios del repo: `git fetch origin videos-geopolitica` y `git merge origin/videos-geopolitica` (si hay cambios locales sin commit, haz commit primero). Si hay conflicto en CLAUDE.md, quédate con las reglas del 13 dic del remoto y vuelve a anotar lo tuyo.

1. Lee completos, en este orden: `videos-geopolitica/ANALISIS-VIRALES.md`, `videos-geopolitica/CLAUDE.md` (sobre todo "Cambios del análisis de virales (13 dic)" y "Pendientes") y `GUIA_ANIMACION.md`. Si algo de este mensaje choca con esos archivos, mandan los archivos. Reglas de siempre: voz de Marco solo en jxseng/Quatoom, sin ElevenLabs, datos reales, QC obligatorio, rama videos-geopolitica, merge antes de push.

2. Tema y guion:
- Si en "Pendientes" hay un "Tema para vNN" con GUION LISTO (hoy: v49, `v49/guion.py`), úsalo tal cual; solo corrige errores técnicos.
- Si no hay, elige el tema con NexLev (máx. 5 consultas) siguiendo la sección 5 de ANALISIS-VIRALES.md: el poder apunta a ti o hay algo grande en juego (ridículo público, peligro, escala salón → colegio → ciudad). Nada de la fórmula "…ver X de todos".
- Escribe el guion con las 10 reglas del 13 dic:
  - frase 1 = escena en presente que ya está pasando, nunca "Imagina que…";
  - no volver atrás antes de pagar lo que promete la miniatura;
  - pago + regla + hoja de ruta con número y plazo antes de 0:40;
  - 4 decorados o más en el primer minuto y 10 o más en total;
  - máximo 5 planos seguidos en el mismo decorado;
  - un `gp` por escena y un `obj:` o `nota:` por minuto;
  - 3 detalles sembrados que se pagan en el clímax;
  - final con giro + parte 2 concreta;
  - 2 datos reales con fuente verificada;
  - 900–950 palabras (5–6 min).

3. Motor y pipeline: copia el último que funcionó (`pipeline48.sh` e `indexV48.jsx` → vNN, con dataNN). Misma voz (Qwen3-TTS `marco3_narr`, `VOZUNICA=1 TONOS=0 PROSODIA=0 TEMPO=1.0`) salvo que el dueño diga otra cosa. Render en lotes de máx. 3 escenas en segundo plano (límite 2 h); si un lote muere al límite, no lo reinicies: avisa.

4. Revisa antes de subir:
- voz sin repeticiones (4-gramas en `audio2/*.words.json`), hoja de cuadros, `qc_video.py` y `revision.txt`;
- cuenta los decorados del primer minuto y los planos seguidos por decorado contra las reglas.
Corrige lo mediocre. Si no pasa QC, no subas y avisa al dueño.

5. Publica:
- YouTube con Zernio: `posts_create_post`, cuenta 6ae95d70993b6de3f0101d16, madeForKids false, containsSyntheticMedia true, categoryId 1, título corto con emoji, descripción con capítulos, fuentes y hashtags, y tags.
- Miniatura: si el dueño mandó una, úsala; si no, render `THUMB` con el concepto del docstring del guion.
- Idioma: apenas quede publicado, `posts_update_post_metadata` con `default_language: es` y `default_audio_language: es`. Si la sesión va a terminar antes de la publicación, programa con send_later un aviso en esta sesión para 10 min después de la hora de publicación que lo haga.
- Hora: 8:00 am Bogotá. Si ya pasó o queda a menos de 5 h de otra publicación programada (revisa Zernio y Buffer), usa la siguiente hora libre que deje 5–6 h.
- Facebook Quatoom con Buffer (canal 6af68dae62b70b94b0146956, tipo post) 5–6 h después.

6. Mide el video de jxseng publicado hace 3 días:
- `analytics_get_you_tube_video_retention`: % a los 30 s, % al 1:00 y retención relativa;
- `analytics_get_you_tube_demographics`: países.
Compáralo con las metas de la sección 6 de ANALISIS-VIRALES.md y anótalo en INFORME_VIRAL.md.

7. Actualiza "Pendientes" en CLAUDE.md, haz commit y push. Avisa al dueño (y manda notificación push) con:
- el link de YouTube y la hora de Facebook;
- la medición del punto 6;
- si no hubo miniatura del dueño, un prompt de miniatura según la regla 9 del 13 dic: el mismo dibujo de los personajes del video (piel gris clara y la misma ropa), 2 personajes grandes, máximo 2 etiquetas (TÚ / TU CRUSH) y 2–4 palabras que se entiendan solas. El color no hace falta subirlo.
