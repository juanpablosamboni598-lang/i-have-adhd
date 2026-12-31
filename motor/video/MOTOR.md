# Motor de video
Convierte `planos.json` + `tiempos.json` en video (React/SVG con Remotion). Cada cuadro sale solo de su número: se puede dibujar por partes y en cualquier orden.

## Órdenes
```bash
V=largos/museo_tres
node motor/video/tiempos.mjs $V [voces.json]          # sin voces.json, tiempos estimados; con él, los reales. Mismo formato
node motor/video/hoja.mjs $V hoja.jpg p010 p016:0,8,40 --cada 3 --cols 6 --ancho 480   # revisar cuadros
node motor/video/render.mjs $V borrador.mp4 --escenas 1-3 --borrador                    # mitad de tamaño, 1 de cada 2 cuadros
node motor/video/render.mjs $V final.mp4 --escenas 1-25                                 # 1920×1080, 4 procesos
```
- Si se corta, repite la misma orden: sigue donde iba. Solo se rehacen los tramos de la escena que cambió; si cambia el motor, el elenco o un decorado, todos.
- Otras opciones: `--cuadros a-b`, `--escala`, `--salto`, `--procesos`, `--crf`. Los temporales van a `$VIDEO_TMP`. El mp4 se escribe siempre **fuera del repo**.
- Tras volver a hornear un decorado: `python motor/video/borrosos.py [CAMARA]` (fondos ya desenfocados y haces de luz).

## Archivos
| Archivo | Qué hace |
|---|---|
| `tiempos.mjs` | `tiempos.json`: `lineas[id] = { q, t0, t1, fin, palabras: [[texto, t0, t1]], bocas: [[boca, t0, t1]] }`, en segundos del video |
| `linea.js` | Anclas → cuadros; grupos de subtítulos de 1 a 5 palabras |
| `plano.jsx` | Lo automático de cada plano: estado, mirada, pose, gesto en su palabra, luz, cámara |
| `actor.jsx`, `curvas.js` | Actuación por claves: ojos 4 cuadros antes, cabeza 2 antes, brazos 1 después; la cara cambia en un cuadro |
| `camara.js` | Empuje, travelling, paneo, temblor, deriva, insertos y desenfoque |
| `fx.jsx` | Subtítulos, motas, polvareda, rayas, destello y transiciones |
| `objetos.jsx`, `ayudas.jsx` | Objetos en la mano, planos de detalle, `andar` sin patinar, marco en carrito, foto |

## Añadir una escena
1. Crea `escenas/04.jsx` con `export default {}` e impórtala en `video.jsx`. Ya se ve: el motor interpreta todos sus planos.
2. Saca la hoja y retoca solo lo flojo. Cada plano es una función del cuadro que pisa lo automático:
```jsx
export default {
  subs: { p051: 'arriba' }, centros: { p051: [0.5, 0.4] },         // subtítulo e iris
  p051: (x) => ({                                                     // x: f, n, t, u, g (cuadros de los gestos), palabra(i), punto('ancla')
    camara: 'V5', encuadre: { zoom: 1.1, cx: 960, cy: 540 }, mov: { tipo: 'empuje', cantidad: 5 }, centro: [960, 480],
    estado: { reja: 0.8 }, desenfoque: 4,
    actores: { nico: { plano: { x: 700 }, claves: [{ f: -99, ...dePie('nico', 20) }, { f: x.g[0], ...pose('nico', 'senala', 1), expresion: 'feliz' }] }, ramiro: null },
    dentro: <En …/>, delante: (q) => <g/>, tapa: <Flash f={x.f - 9} />,  // en el decorado · encima (SVG) · encima de todo
  }),
};
```
- Una clave trae solo lo que cambia. `anti`, `dur`, `pasa` = anticipación, golpe y rebote; `lento: 12` = giro tranquilo. `null` quita a un personaje; `todo` reemplaza el plano.
- **Manolo** no admite más de una pose por plano: el motor solo lee su primera clave.
- En los planos de papel se devuelve `{ dibujo }`.

## Reglas de esta historia
- V2: la calle queda a la derecha y las salas a la izquierda.
- Escena 21: la puerta se abre una mano cuando el marco se aleja y se cierra cuando se acerca. Con 0 y 0, el letrero está apagado (automático).
- Máximo 3 destellos por segundo: no lo comprueba nadie, hay que contarlos.

## Rendimiento
Lo que cuesta son las capas a pantalla completa con `filter` o `mixBlendMode`: evitarlas. No cambiar la estructura del árbol a mitad de plano.
