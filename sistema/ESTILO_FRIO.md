# Estilo FRÍO — "Nadie te va a venir a salvar"

Guía aparte para videos de verdades duras. Cuando un video use este estilo, estas reglas
**reemplazan** las del Estándar v3 que choquen: menos movimiento, colores apagados,
voz plana y pausas permitidas. Sensación buscada: alguien que te mira y te dice, sin
gritar: *"deja de ser un fracaso y ve por lo que quieres"*. Frío, pero empuja a actuar.

## 1. Lo que se sacó de las referencias (medido)

| | Ref 1 (procrastinar, ES) | Ref 2 (paradoja de Salomón, ES) | Ref 3 (aprender solo, EN) |
|---|---|---|---|
| Voz | 113 palabras/min, 25 pausas de >1 s (media 1.9 s) | 151 palabras/min, 14 pausas de >1 s | 231 palabras/min, casi sin pausas |
| Imagen | Una persona sola en cuartos oscuros, luz de lámpara, gradación verde-azul, viñeta fuerte | Igual, con lente ojo de pez, plano general → primerísimo plano | Fondo negro, clips de películas, collage |
| Texto | 1-3 palabras blancas, sin mayúsculas forzadas; solo el gancho es grande | Palabras sueltas pequeñas; 1 palabra clave en color frío (azul) | Palabras en minúsculas, centradas y pequeñas, a ritmo de voz |
| Fórmula | Gancho → "¿alguna vez…?" en tú → nombra el patrón → lo explica → salida concreta | Gancho → ejemplo cotidiano → nombre del fenómeno → técnica | Dato fuerte → "no es X, es Y" → método |

**Se copia:** el gancho seco en el segundo 0, el "tú" todo el tiempo, las pausas antes de la
frase clave, la viñeta, la figura sola, el texto mínimo blanco con una sola palabra en azul frío
y la estructura "problema → nombre → salida".
**No se copia:** el ritmo rápido de la Ref 3 ni el tono de "profe que explica" de las Refs 1 y 2. Aquí no se
enseña: se afirma.
**Diferencia honesta:** las referencias se graban con actor en interiores. Nosotros usamos
clips de stock (Pixabay) de ciudad de noche, lluvia, calles vacías y una figura sola, todos en
la misma gradación.

## 2. Tema
- Una sola verdad dura por video: responsabilidad, disciplina, soledad, esfuerzo o decisiones.
- Se dice literal. Sin historias de marcas ni temas generales.

## 3. Guion (30-45 s, ~70-95 palabras)
1. **Gancho (0-2 s):** una frase seca y visible desde el cuadro 0. Ej.: "Nadie va a venir a salvarte."
2. **Espejo (tú):** lo que la persona hace mal, concreto. "Llevas meses diciendo 'el lunes empiezo'."
3. **La verdad:** una frase corta que no se suaviza. "El lunes no existe. Existe hoy."
4. **Salida concreta:** una sola acción que pueda hacer hoy. Es frío, no sin esperanza.
5. **Cierre:** una frase fría que se quede en la cabeza. Sin "sígueme", sin likes y sin "tú puedes".
- Frases de 3-9 palabras. Sin chistes, emojis ni frases de ánimo.

## 4. Voz
- Se mantiene **Will** (bIHbv24MWmeRgasZH58o), flujo/nodo de siempre, `generations_count 1`.
- En este estilo: **speed 0.9** (no 1.2), stability alta (~0.75), style 0. Objetivo: 110-130 palabras/min.
- Pausas de 0.6-1.2 s **antes** de cada frase clave. Se marcan con punto y aparte o con "..." en el guion,
  y se ajustan en la mezcla si hace falta.
- Si Will suena demasiado alegre, se prueba una voz más grave de `creative_list_voices` y
  se avisa al usuario antes de cambiarla de forma fija.

## 5. Visual (motor: player3e/4p con estos valores)
- **Paleta:** negro, grises y azul frío. Gradación: desaturar a ~0.25, tinte azul en sombras
  (`#0b1420`), contraste alto, negros aplastados. Viñeta fuerte. Grano de película siempre visible.
- **Escenas:** ciudad de noche, lluvia en vidrio o en charcos, calles y pasillos vacíos, una
  figura sola de espaldas, una ventana, un reloj. Clips de Pixabay pasados por la gradación.
- **Cámara:** solo movimientos lentos: push-in de 4-6 % por plano o paneo suave. Sin rebotes,
  sin shake, sin punch, sin spin ni glitch.
- **Cortes:** planos de 2.5-5 s. Transición = corte seco o fundido a negro corto (0.3 s).
  Un corte a negro total (0.5-1 s) antes de la frase final.
- **Texto:** una frase a la vez, centrada, blanca, sobria (sans fina, 54-70 px), sombra suave.
  Máximo una palabra clave por frase en **azul frío `#6FA8FF`** o en blanco bold, un poco más
  grande. Aparece con un fundido de 0.25 s más una subida de 8 px. Sin cajas de color.
- **Motor:** `sistema/engine/frio_build.py plan.json` (ejemplo: `frio_plan_ejemplo.json`). Planos con zoom lento, gradación, texto y SFX ya integrados.
- **Zona segura:** se mantiene: x 8-84 %, y 12-76 %, y `check_safe.js` hasta "OK".
- Sin partículas de colores, sin light leaks rosas y sin dotgrid. Solo grano, viñeta y, como máximo,
  lluvia o polvo muy sutil.

## 6. Música y sonido
- **Música:** ambiente oscuro, piano lento o drones graves. Volumen 0.12-0.15 con ducking.
  Primero buscar en ccMixter (CC BY), con crédito en el post. Si no hay nada adecuado de Robbero, se usa
  otro artista CC BY y se avisa.
- **SFX (bajos, nunca encima de la voz):** cama de lluvia o viento a -30 dB constante; un
  golpe grave (sub-boom ~45 Hz) en 2-3 frases clave a 0.35; un "riser" suave antes del
  cierre; silencio casi total en el corte a negro.
- Mezcla: voz loudnorm, música con sidechain, final loudnorm -14 LUFS, crf 23 maxrate 4M.

## 7. Checklist antes de entregar
- [ ] El gancho se lee en el cuadro 0 y suena antes de 1.5 s.
- [ ] No hay ninguna frase de ánimo, emoji ni pedido de likes.
- [ ] Hay al menos 3 pausas intencionales antes de frases clave.
- [ ] Todo es frío: no queda ningún color cálido saturado en pantalla.
- [ ] `check_safe.js` da OK.
- [ ] El final deja una acción concreta, no desesperanza.

## Edición profesional
Ver NOTAS_EDICION.md (notas por segundo y 8 reglas). Motor: engine/editor.py + EDL JSON (ejemplo en edl/28-frio.json).
