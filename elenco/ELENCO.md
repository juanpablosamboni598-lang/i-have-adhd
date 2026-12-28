# Elenco de «Sin resolver»
Diseño propio, vectorial y animable. **Pendiente de la aprobación del dueño.** Hojas en `hojas/`, código en `src/`.

| | Quién es | Qué lo identifica (también en silueta) | Colores clave | Proporción y escala |
|---|---|---|---|---|
| **Nico** | 14 años, curioso | Rizos altos con el mechón «?», lados rapados, cuello grande abierto, bolso cruzado, chapa «?» | Mostaza `#E0A336`, puños ciruela `#7A3E54`, pantalón petróleo `#4E6A72`, zapatillas `#C5503C` | 4,2 cabezas; `esc` 0.93 |
| **Don Ramiro** | Unos 60, vigilante mandón y tierno | Gorra ancha, bigote de morsa, abrigo de doble botonadura en barril, aro de llaves | Verde `#4A7566` / `#345549`, corbata `#8E3442`, latón `#E3B34F` | 4,3 cabezas, muy ancho; `esc` 1.06 |
| **Manolo** | Maniquí de sastrería, lo imposible | Muy alto y estrecho, cuello de madera, mandíbula de muñeco, manos articuladas, cinta métrica, pajarita | Ciruela `#74496E`, madera `#E9D3AE`, plata `#C4C8D6`, coral `#E2694A` | 5,2 cabezas; `esc` 1.1 |

**Regla de contraste:** Nico es el simple (ojos de una pieza, trazo 6,2). Ramiro y Manolo llevan más detalle y trazo 5,6. Línea `#1F1733`, nunca negra. Una sola sombra violeta de borde duro por volumen. Sin degradados.

## Uso
```jsx
<Luz.Provider value={crearLuz('noche')}>   {/* dia | tarde | noche | {dir, sombra, tinte, borde, fuerzaBorde, linea} */}
  <Nico x={960} y={1000} esc={0.93} giro={30}
    cabeza={{ giro: 45, ladeo: 5, cabeceo: 0 }}
    pose={{ torso: 3, sube: 0, der: { hombro: 40, codo: 100, mano: 0, tipo: 'abierta' }, piernaIzq: { cadera: 6, rodilla: -3 } }}
    expresion="curioso" mirada={[0.5, 0]} boca="A" parpadeo={1} />
</Luz.Provider>
```
- `x, y` = suelo entre los pies. `izq` / `der` = lado de la **pantalla**.
- `giro` de −180 a 180 (0 frente, 45, 90 perfil, 180 espalda); se interpola. La cabeza gira aparte.
- **Brazos:** `hombro` 0 cuelga, + se abre. `codo` + sube hacia fuera, − hacia dentro. En perfil, + es hacia delante en los dos lados. `delante: true` pasa la mano por encima de la cara. `voltea` invierte el pulgar. `esc: [1, 0.8]` acorta en perspectiva.
- **Piernas:** `cadera`, `rodilla` (− dobla hacia atrás en perfil), `giroPie`.
- **Manos:** relajada, abierta, punno, senalar, agarrar, sostener, pulgar, cadera. Objetos con `objetoIzq` / `objetoDer` (`objetos.jsx`), solo en agarrar y sostener.
- **Expresión:** nombre, u `{ de, a, t }` para mezclar. **Boca:** M A E I O U F L S sonrisaHabla, o `{ de, a, t }`; sin `boca`, usa la de la expresión.
- **Manolo:** expresiones propias (neutra, curioso, tierno, inquietante, asustado, apagado). La cara no se deforma: `boca` baja la mandíbula en 4 escalones (0–3) y debe cambiar **de golpe**, sin mezclar. `base` le pone su soporte.
- Poses listas: `POSES_NICO`, `POSES_RAMIRO`, `POSES_MANOLO`.

## Dibujar
`node_modules` es un enlace a `../videos-geopolitica/remotion/node_modules` (ignorado por git).
- Hoja: `node foto.mjs nico hojas/nico.png` (también ramiro, manolo, elenco, siluetas).
- Clip de prueba: `node clip.mjs salida.mp4` (114 cuadros en unos 18 s).

## Límites
- Un codo a más de 160° se ve apretado. El brazo de Manolo no llega a su cara: el cuello es largo.
- Sin pose sentado. De espaldas entre 100° y 150° es la vista menos cuidada.
