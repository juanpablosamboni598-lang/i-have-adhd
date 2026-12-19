# HANDOFF: sesión jxseng / Quatoom, estilo nuevo (19 dic 2026)

Rama: `videos-geopolitica`. Todo el trabajo está en `videos-geopolitica/`. Antes de cada push: `git fetch -q origin videos-geopolitica && git merge -q --no-edit FETCH_HEAD`. Cada commit termina con las líneas de coautoría y sesión (sin nombres de modelo).

**Lee primero:** `videos-geopolitica/CLAUDE.md`. Es largo; lee solo las secciones que necesites. Son las reglas del canal y de seguridad, y la lista de publicados.

## 1. Objetivo
- **Proyecto:** videos animados "¿Qué pasaría si…?" con Xeno, Sofía y compañía.
  - Se publican en jxseng (YouTube, cuenta Zernio `6ae95d70993b6de3f0101d16`).
  - Y en la página de Facebook Quatoom (Buffer: canal `6af68dae62b70b94b0146956`, organización `6aebf8952a050bbf040f37de`).
  - Las respuestas al dueño van en español, cortas, y terminan con un resumen 📢 de 50 palabras o menos, sin rutas ni IDs.
- **Objetivo de esta etapa:** cambiar el estilo al 100 %, copiando el video NUEVO de Navidad de MasterBlox. Se rehace todo menos la ropa, los accesorios y el estilo de los personajes.
- Después se hace con ese estilo un video de Navidad nuevo de 8 a 10 minutos y se publica directo.
- **Esta sesión NO sube Shorts.** Los publica otra sesión.

## 2. Dónde quedamos (último paso terminado)
- **Motor:** `remotion/src/nuevo/estiloN4.jsx`, con la escena de prueba `ESCENA-1`.
  - 8 s a 60 fps en la sala navideña: 5 planos con acercamientos, golpe de zoom con el texto "¡¿A MÍ?!", círculo amarillo y destello blanco al final.
  - Los personajes respiran, parpadean, mueven la cabeza, mueven la boca al hablar y cambian de pose suavemente.
- **Último commit (`7501919`):** Sofía delgada, como en las capturas de la referencia.
  - Torso, piernas y cintura al 72 % de ancho. La cintura es alta y marcada, y la cadera se abre bajo la chaqueta.
  - Sin busto (es adolescente). Brazos un poco separados para que se vea la cintura. Manos al 80 %.
- Se le mandó al dueño la comparación y el video de la escena. **Falta su respuesta:** si la cintura está bien y si se hace el video completo.

## 3. Qué falta, en orden
1. **Respuesta del dueño sobre Sofía y la escena.** Si pide cambios, se corrigen en `estiloN4.jsx` y se vuelve a comparar con la referencia.
2. **Guion nuevo de Navidad** (el dueño eligió "una nueva de Navidad").
   - De 8 a 10 minutos. El control de calidad de CLAUDE.md dice 5 a 9 min; apuntar a 8–9.
   - Seguir `ANALISIS-VIRALES.md` y las reglas del 13 dic en CLAUDE.md: frase 1 en presente, peligro antes del segundo 15, pagar la miniatura antes de 0:40, 4 decorados o más en el primer minuto, gag que vuelve, giro y gancho de parte 2.
3. **Video completo con el motor nuevo**, aplicando las dos fichas (estilo y movimiento).
   - Faltan decorados nuevos aparte de la sala: hoy solo existen `SalaFondo`, `Sofa`, `Arbol` y `Regalo`.
   - Hay que conectar voz y boca sincronizada: tomar el pipeline de voz de `pipeline50.sh`/`pipeline51` (Qwen3-TTS con la voz de Marco) y faster-whisper para las palabras.
   - Faltan subtítulos y SFX.
4. **Control de calidad** con `qc_video.py`: 16:9, menos de 100 MB, 0 congelados, audio sin bucles. Si no pasa, no se sube y se avisa al dueño.
5. **Publicar directo** (el dueño lo autorizó):
   - YouTube a las 8:00 am Bogotá con Zernio, con `containsSyntheticMedia: true`, idioma es/es y miniatura (render THUMB del motor).
   - Facebook 5–6 h después con Buffer, tipo post.
6. **Reactivar la tarea diaria** `trig_01QgeX6hbxmh1WsEHHSmWMAU` (hoy en pausa) y actualizar `TAREA-DIARIA-JXSENG.md` y el prompt de la tarea para que usen el motor nuevo.
7. **Pendientes viejos:**
   - Medir v50 (hacia el 20 dic) y v51 (hacia el 21 dic) y anotarlo en `INFORME_VIRAL.md`.
   - Preguntar si Sofía también lleva gorro de Navidad.

## 4. Decisiones ya tomadas
**Estilo visual:** ficha `estilo-nuevo/FICHA_ESTILO_REFERENCIA.md`.
- Contorno café #5A4446 de 3,5–4 px, halo crema (filtro `rim3`), piel #FDFBF9.
- Ojos con iris en degradado y 2 brillos, rubor #FF9DB4.
- Fondos pintados y desenfocados, con luz cálida y viñeta. Personajes grandes en pantalla.
- **Xeno:** robusto, con gorro de Navidad y cabeza redonda.
- **Sofía:** delgada, con cintura marcada.
- Todo dibujado con código. No se usan imágenes de IA, porque el dueño eligió "seguir con código".

**Movimiento:** ficha `estilo-nuevo/FICHA_MOVIMIENTO.md`.
- Planos de 1,9 s en promedio.
- Acercamiento de 4–20 % por plano y golpe de zoom (1→1,12 en 0,15 s) en las reacciones.
- Cortes secos y destello blanco.
- Nadie queda quieto: boca, parpadeo cada 3–4 s, cabeceo, un gesto por frase.
- Detalles vivos: nieve, luces del árbol, bokeh, texto que salta, círculo amarillo y letrero de lugar.
- 60 fps.

**Descartados:**
- N1, N2 y N3 (`estiloN1-3.jsx`).
- `personajes.jsx`, la versión "profesional": el dueño pidió volver a la anterior.

**Voz:**
- Narrador: solo Marco (Qwen3-TTS 1.7B, muestra `marco3_narr`, `VOZUNICA=1 TONOS=0 PROSODIA=0 TEMPO=1.0`) o el dueño.
- Personajes: edge-tts.
- ElevenLabs prohibido. Las grabaciones no se suben.

**SFX:** siempre bajos, nunca encima de la voz. Están en `assets/sfx/`.

**Encuadre:** todo lo importante va centrado. En 9:16, nada cerca de los bordes ni de los botones de TikTok, Reels y Shorts.

**Herramientas:**
- Gratis: Remotion, ffmpeg, Qwen3-TTS, edge-tts, faster-whisper y Pillow.
- Para publicar: Zernio y Buffer.
- De pago, solo diciendo el precio y con un sí: vidIQ, NexLev, fal.

**Contenido:**
- Romance con buen gusto, nada sexualizado (son adolescentes).
- Ganchos honestos.
- No cambiar videos ya publicados sin preguntar.

## 5. Archivos clave
Rutas desde `videos-geopolitica/`:

| Ruta | Qué es |
| --- | --- |
| `remotion/src/nuevo/estiloN4.jsx` | Motor vigente. Composiciones `ESCENA-1`, `PRUEBA-XENO` y `DEMO-N4`. Componentes `Cuerpo`, `Cabeza`, `Brazo`, `Mano`, `POSE`, `TOR`/`TORS` (torso de Xeno y de Sofía), `SalaFondo`, `Sofa`, `Arbol`, `Regalo`, `PLANOS1`, `TextoReac`, `Circulo` y `Rotulo` |
| `estilo-nuevo/FICHA_ESTILO_REFERENCIA.md` | Ficha de estilo (colores, proporciones, sección 5 del cuerpo) |
| `estilo-nuevo/FICHA_MOVIMIENTO.md` | Ficha de movimiento |
| `estilo-nuevo/ESTILO_NUEVO.md` | Historial de versiones N1–N4 |
| `estilo-nuevo/FICHA_COMPETENCIA.md` | Análisis de los 7 videos de la competencia |
| `remotion/public/fonts/` | Lilita One y Fredoka (OFL) |
| `CLAUDE.md` | Reglas del canal y lista de publicados |
| `TAREA-DIARIA-JXSENG.md` | Instrucciones de la tarea diaria (por actualizar) |
| `ANALISIS-VIRALES.md`, `INFORME_VIRAL.md` | Reglas virales y mediciones |
| `pipeline50.sh`, `remotion/src/indexV50.jsx`, `v51/` | Pipeline y motor del estilo viejo, para copiar la parte de voz, palabras y ensamblado |
| `qc_video.py` | Control de calidad |

**Referencias del dueño.** No se suben, porque el repo es público. Están en la carpeta temporal y se pueden perder si el contenedor se reinicia:
- `/tmp/claude-0/s/774991896612/scratchpad/comp/dbx2/nav.mp4`: el video de Navidad de MasterBlox.
- `comp/dbx/v/c1..c7.mp4`: los otros 7 videos.
- Si faltan, pedirle al dueño el link de Dropbox.

## 6. Problemas pendientes y lo ya intentado
- **No se pueden bajar videos de YouTube.** YouTube pide "confirma que no eres un bot" y no se esquiva. NexLev gratis no extrae cuadros, y claudetube y yt-mcp no sirven aquí. **Solución:** el dueño manda los videos por Dropbox (se bajan con `dl=1` y se descomprimen con zipfile de Python).
- **En modo automático no se pueden leer archivos `.mp4` con Read.** Usar ffmpeg para sacar cuadros u hojas de contacto.
- **Renderizar siempre con `--concurrency=1`.** Con más, Chrome mezcla cuadros.
- **Si una tarea en segundo plano muere al límite de 2 h, no reiniciarla sola:** avisar al dueño.
- **Hook "Fact-Forcing Gate":** bloquea crear archivos nuevos y los comandos destructivos. Se resuelve diciendo qué reemplaza el archivo, quién lo usa y la orden del dueño, y repitiendo.
- **Sofía sin revisar en todas las poses:** `cara` se ve bien. Faltan `saluda`, `arriba` y `celu`.
- **Personajes siempre de frente:** la referencia los gira un poco de lado. Pendiente.

## 7. Comandos
```bash
cd videos-geopolitica/remotion
S=/tmp/claude-0/s/774991896612/scratchpad/mov
npx remotion bundle src/nuevo/estiloN4.jsx --out-dir=$S/b
# un cuadro
npx remotion still $S/b ESCENA-1 $S/cuadro.png --frame=60 --browser-executable=/opt/pw-browsers/chromium
# video completo de la escena (60 fps)
npx remotion render $S/b ESCENA-1 $S/escena1.mp4 --concurrency=1 --browser-executable=/opt/pw-browsers/chromium
# hoja de cuadros cada 0,2 s, nuestra y de la referencia (mismo tramo)
ffmpeg -v error -y -i $S/escena1.mp4 -vf "fps=5,scale=384:-1,tile=8x5" -frames:v 1 $S/e1_hoja.jpg
ffmpeg -v error -y -ss 28 -i /tmp/claude-0/s/774991896612/scratchpad/comp/dbx2/nav.mp4 -t 8 -vf "fps=5,scale=384:-1,tile=8x5" -frames:v 1 $S/ref_hoja.jpg
# control de calidad del video final
python3 videos-geopolitica/qc_video.py <video.mp4>
```
