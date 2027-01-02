# Shorts virales de Xeno (rama `shorts-virales`)

Rama hecha desde cero el 27 dic 2026 por encargo del dueño. No reutiliza estilo, código ni plantillas de otras ramas, y no las cambia. Respuestas al dueño: en español, cortas, primero el resultado.

## Decisiones del dueño (27 dic 2026)
- **Personaje:** Xeno, el de jxseng, siempre protagonista. No se crean otros protagonistas. Conserva quién es y su ropa; se rediseñó desde cero en el estilo de las referencias.
- **Canales:** YouTube `jxseng` y Facebook `Quatoom`.
- **Diarios anteriores:** detenidos (Roblox, Minecraft y Reels). Lo que ya estaba programado para el 27 y 28 sale igual.
- **Voz:** la de Marco, con su permiso para jxseng y Quatoom. Sus grabaciones nunca van al repo.
- **Hora de creación:** 7:43 pm, hora Colombia. La tarea diaria nueva se crea solo cuando el dueño apruebe el Short de prueba.
- **Publicación:** los Shorts diarios de Xeno se programan sin preguntar (28 dic), solo si pasan el control de calidad. Cualquier otra cosa necesita su aprobación.

## Xeno: rasgos fijos
Gorra negra con visera y botón amarillos y un "?" amarillo; pelo negro que sale por los lados; piel blanca; ojos ámbar; mejillas rosadas; una rayita blanca en la ceja; buzo verde con cuello alto, cordones blancos, "?" verde oscuro y bolsillo con costura; jean azul oscuro; tenis blancos con suela verde.

## Formato
`fichas/FORMATO.md` es la guía; el detalle está en `fichas/ref01.md` a `ref08.md`. Referencias: solo los 8 videos que el dueño envió en la sesión. Ni los videos ni sus enlaces o cuadros van al repo.

## Reglas
- Se copia el formato; el guion, los secundarios, los decorados y los sonidos son propios. Sin clips, audio ni voces de otros.
- Vertical 1080x1920, todo lo importante centrado, efectos bajos, -14 LUFS.
- Herramientas gratis. Si algo cobra, se dice cuánto antes. NexLev solo de respaldo. No se esquivan bloqueos.
- Repo público: nada de claves, datos personales, medios ni material de terceros.

## Agentes (`.claude/agents/`) y orden de trabajo
trend-researcher → storytelling-director → scriptwriter → voice-producer → character-designer (y visual-researcher si hace falta) → animator → sound-designer → video-editor → shorts-optimizer → quality-controller (puede vetar) → aprobación del dueño → publisher → performance-analyst a las 48 horas. `viral-analyzer` entra cuando el dueño envía una referencia. Si la sesión no los reconoce, se lanzan agentes generales que lean esos archivos.

## Herramientas
- Imagen: Blender como módulo de Python (`bpy`), Cycles por CPU. Código en `motor/`.
- Ver y oír referencias: `vk` y Gemini. La clave va por el proxy: `GEMINI_API_KEY=puesta-por-el-proxy`. Cupo gratis de 20 consultas al día por modelo; si da 429, `KIT_GEMINI_MODEL=gemini-3.5-flash-lite`, que también acepta video.

## Estado
- 27 dic: rama, agentes y 8 fichas hechos. El dueño aprobó el estilo 3D ("ese estilo está bien") y pidió copiar mejor a los personajes de las referencias.
- 27 dic: Xeno v2 con medidas de las referencias: cabeza cilíndrica, torso de 1,85 cabezas de ancho, brazos y manos de bloque, juntas negras, tela pintada y sol duro. Vecinos propios: Tila (abuela), Toño (panadero) y Nina (niña). Código en `motor/`; prueba con `personaje/reparto.py`; imagen `personaje/xeno_v2.jpg`. Falta el visto bueno.
- 28 dic: el dueño envió dos audios de Marco (uno es el permiso grabado para jxseng y Quatoom) y APROBÓ el Short 001 "La lluvia de los mentirosos". Programado: YouTube 28 dic 8:00 pm, Facebook 29 dic 10:00 am.
- Tarea diaria activa a las 7:43 pm (Bogotá): hace 1 Short de Xeno y lo programa sin preguntar (autorizado por el dueño el 28 dic: "Publica sin preguntar"). Condición: `quality-controller` da APROBADO a la versión final. Después se le envía el video con título y horas. Vale solo para los Shorts diarios de Xeno en jxseng y Quatoom.
- Horarios por defecto: YouTube 8:00 pm, Facebook 10:00 am. Se ajustan con los números de las 48 horas.
- Los .mp4 dentro del proyecto no se pueden adjuntar ni copiar (regla de permisos). Los videos para el dueño se montan en la carpeta temporal, con su permiso del 28 dic.
- 1 ene: Short 002 "Las canicas del olvido" con APROBADO. YouTube 1 ene 8:00 pm; Facebook necesita que el dueño acepte un permiso en pantalla (Buffer): pedirlo cuando esté presente, porque si nadie responde la sesión se queda quieta.
- 1 ene: Short 003 "Era yo" con APROBADO en la segunda revisión (la primera lo vetó por brazos cruzados). YouTube 2 ene 8:00 pm; Facebook pendiente del mismo permiso.
- Otra sesión del dueño ("Viral Shorts y Reels strategy") hace otra prueba, x01, en `videos-geopolitica`. El dueño elige.

## Cómo se hace un Short (motor propio)
1. `videos/<id>/historia.md` y `guion.json`.
2. Voz: `motor/voz_marco.py` (Qwen3-TTS Base con muestra de 13 s de un cuento leído) y `motor/voz_inventada.py` con `voces.json`. Unos 17 s por frase. Las muestras no van al repo.
3. Tiempos: `motor/tiempos.py` con `ajustes.json` (velocidad 1,16 para el narrador). Avisa si se oye otra cosa.
4. Planos: `videos/<id>/planos.py` sobre `motor/rodaje.py` (actores, poses, cámara, luces), `motor/lugares.py` (calle, plaza, cuarto, nubes, utilería) y `motor/muneco.py`. Siempre mirar primero una hoja: modo `hoja:60`, ancho 270.
5. Render: modo `tramo:i/n`, ancho 576, 5 muestras, tres procesos a la vez; cerca de 2,3 s por imagen y unos 80 minutos por video. Solo unos planos: `tramo:0/3:6,9`.
6. Sonido: `videos/<id>/sonidos.py` (música y nube propias, efectos CC0, licencias en `licencias.csv`).
7. `motor/subtitulos.py` y `motor/montar.py` → 1080x1920, -14 LUFS.
8. Lanzar `quality-controller` dos veces: con la hoja antes del render (en el 002 corrigió 17 puntos sin repetir render) y sobre el video final.
9. Arreglar solo unos planos: renderizarlos a otra carpeta con `tramo:0/4:<planos>`, copiar encima y volver a montar.

## Lecciones del motor
- Cada proceso de render con su carpeta `XENO_TMP`: si la comparten, se mezclan texturas.
- Personajes con falda: no usar `anda`, las piernas atraviesan la tela.
- Objeto que cae y llega a la mano: seguir su recorrido completo, nunca saltar de un sitio a otro.
- Puertas: el plano empieza ya abierta si hay alguien en el hueco.
- El golpe se pone en el contacto: `.10 + sqrt(2*(altura)/11)` después de soltar.
- Subtítulos: la palabra que nombra un color sale en ese color. `alturas.json` sube los que tapan algo.
- `motor/canicas.py`: canicas sueltas o en masa, frascos, esfera de recuerdo, casas, sala y colección.
- `motor/dobles.py`: varios Xenos a la vez (curita, quemado, pato, cama, viejito), Nico, panes, canastos.
- Dos personajes juntos con brazos extendidos: 2,5 unidades entre centros si están sentados y 2,75 de pie; con menos, los brazos se atraviesan. Mirarlo al 10, 50 y 90 % del plano.
- Objeto en la mano: posición con `mano_()`, no a ojo. De pie sobre un escalón: comprobar que la sombra toca los pies.
- Personaje caído cerca de la cámara: el subtítulo va a 0,81 en `alturas.json` para no tapar la boca.
- `mezcla()` normaliza al final: bajar una voz secundaria en `sonidos.py` apenas se nota; habría que igualarla después.
