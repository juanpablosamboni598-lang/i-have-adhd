# Hypo Room V4: v34 contra la referencia (28 nov 2026)

**Material:**
- La sauna de Dropbox ("What If You and Your Crush Got Stuck in a Sauna?").
- Los primeros 60 s de v34 "Medidor de amor".

**Herramientas:**
- `analisis/cuts.py` y `analisis/motion.py`.
- Hojas de 1 fotograma cada 5 s.

## Lo que ya está igual que la referencia (medido)

| Métrica | sauna (V3) | v34 |
|---|---|---|
| Cortes por minuto | 39,4 | 32,0 |
| Plano mediano | 1,6 s | 1,8 s |
| Planos con paneo | 89 % | 72 % (estimado sobre 32 planos) |
| Zoom mediano | 4,7 %/s | 2,3–2,9 %/s |
| Cambio en pantalla | 5,85 | 4,5 |

La cámara y el ritmo de corte **ya no son el problema**.

## Lo que sigue simple (visto en las hojas)

| Qué | sauna | v34 |
|---|---|---|
| Decorados distintos en 60 s | unos 11: sauna, puerta, termómetro, nieve, cabaña, mapa, cabaña con hielo, pueblo, infografía, heladería | **4**: pasillo, cocina, parque, cuarto |
| Tiempo que repite el mismo decorado | 2 o 3 planos seguidos como mucho | el cuarto, igual de 0:20 a 0:35; la cocina, de 0:40 a 0:55 |
| La imagen muestra lo que dice la frase | siempre: "la puerta se hinchó" → primer plano de la puerta con flechas; "hace calor" → termómetro a 98 °C | a menudo no: "el perro flotaba con un número" → Xeno solo en el cuarto; el perro aparece después |
| Planos de detalle (objeto en grande) | 3 en 60 s: puerta, termómetro, mapa | 0 |
| Infografía o mapa | 2: mapa de Finlandia, "1 SAUNA : 2 PEOPLE" con iconos | 0 |
| Detalle del decorado | estantes, reloj de arena, cubo, plantas, letreros, menú, banderines | paredes lisas, 1 o 2 muebles |
| Personajes de fondo | niños haciendo fila, gente en el pueblo | ninguno |
| HUD fijo | "-30 °C" arriba a la derecha | chip "SOFÍA ???" (pequeño) |

**Ojo:** los personajes de Hypo Room son **más simples que los nuestros** (cilindros con cara). Lo rico es **el mundo**, no los personajes.

## Regla para v35

1. **Una imagen nueva por idea.** Cada frase que menciona algo concreto (puerta, perro, celular, número) se muestra en ese mismo momento, en primer plano.
2. **Al menos 10 decorados distintos por minuto.** Ningún decorado más de 3 planos seguidos.
3. **En cada minuto:**
   - 2 o 3 planos de detalle de un objeto (celular, medidor, puerta, reloj).
   - 1 infografía o mapa.
4. **Decorados con 8 objetos o más**, y personajes de fondo en los lugares públicos.
5. **HUD temático grande**, de aprox. 3,5 % del alto.
