# Lee HANDOFF.md antes de todo

Rama `videos-niko`: videos largos (16:9) con la técnica del canal Niko y los personajes de jxseng (Xeno, Sofía, Mateo, Bruno y la mamá).
Al dueño se le responde en español, corto y directo: resultado y un siguiente paso.

> **CAMBIO DEL DUEÑO (28 dic 2026): «no hagas Shorts, haz los videos largos de jxseng».** Los Shorts quedan parados: no rendir, programar ni publicar ninguno, y el plan de 3 diarios queda anulado. Cada video largo vive en `largos/<nombre>/` (`guion.json`, `GUION.md`). Los tiempos por fase de los videos largos están en `analisis/plantilla_niko.md` (tabla «Cuánto dura cada fase»).

## Reglas del dueño
1. **Personajes:** solo esos cinco, los de `personajes/`. **Aprobados el 28 dic 2026:** Xeno y Sofía lisos; Mateo, Bruno y la mamá con cara detallada. No crear otros ni rediseñarlos sin que lo pida. No son copias de los de Niko.
2. **Guion y fondos propios.** Sin clips, audio ni voces de otros. No clonar voces de terceros. ElevenLabs prohibido.
3. **Encuadre:** todo lo importante centrado (x 130–950, y 260–1460 en 1080x1920). Nada en los bordes.
4. **Efectos de sonido bajos.** La voz manda.
5. **Estilo aprobado el 28 dic 2026: el de `produccion/escenas/prueba1.py`.** Animación 2D fluida con sensación 3D, nada mediocre: comparar con la referencia y corregir antes de mostrar.
6. **Aprobaciones:** mostrar y esperar su sí en cada paso (personajes → prueba de 5 a 10 s → video). **No publicar en redes sin permiso.**
7. **Gratis primero.** Si algo cobra (fal, vidIQ, NexLev), decir el precio y esperar el sí. NexLev solo de respaldo.
8. **Repo público:** nada de claves, videos o fotogramas ajenos, grabaciones de voz, enlaces privados ni datos personales.
9. **No esquivar bloqueos** (YouTube, permisos): explicarlos y pedir permiso.
10. Lo que no se pudo ver u oír, se dice. No inventar.
11. Son adolescentes (la mamá, adulta): nada sexualizado.
12. No cambiar otras ramas desde aquí. No abrir pull requests sin que lo pida.

## Cómo se hace un Short (PARADO)
1. Leer `analisis/plantilla_niko.md` (estructura, tiempos, moldes y 15 comprobaciones). Se copia la estructura, el ritmo y la forma de narrar; **historias, frases y personajes son propios**. Nunca clips, audio ni voz de Niko, ni imitar su voz.
2. Cada Short vive en `shorts/<nombre>/`: `guion.json`, `GUION.md`, `tiempos.json`, `plan.json`, `publicacion.json`. La animación, en `produccion/escenas/<nombre>.py`.
3. La regla de la historia no se contradice y es la que hace caer al villano. La última frase, seguida de la primera, tiene que tener sentido.
4. Equipo y orden de los agentes: HANDOFF, sección 7.
5. Canal: YouTube jxseng. Tema: poderes e injusticia en el colegio. Narrador: voz de Marco (con su permiso, solo jxseng y Quatoom).

## Ahorro de tokens
- Leer solo la sección necesaria. No releer ni repetir búsquedas. Agrupar comandos y filtrar salidas largas.
- Subagentes solo cuando el dueño los pida o para los pasos que los usan (HANDOFF, sección 7).
- Órdenes largas en segundo plano y por partes; `produccion/animar.py` reanuda solo.
