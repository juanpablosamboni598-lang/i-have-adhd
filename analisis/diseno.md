# Diseño de personajes

Todo se dibuja con código en Blender 5.3 (módulo `bpy`), motor Cycles, sin rebotes de luz. Hojas: `personajes/hojas/`.
Regenerar: `python personajes/hoja.py [nombre] [--prueba] [--solo=cuerpo|caras|elenco]`. Hace falta `bpy`, `numpy`, `scipy` y `pillow`.

## Archivos
| Archivo | Qué hace |
|---|---|
| `base.py` | cuerpo con morphs y huesos, cinemática inversa, manos, contorno, tintas, materiales, sol y cámara |
| `humano.py` | piel, ojos, párpados, boca, dientes, cejas y expresiones de los secundarios |
| `ropa.py` | buzo, chaqueta, pantalón, puños, capucha, zapatos, parches, pliegues y pelo por mechones |
| `xeno.py` | héroe: cabeza propia de bola y cara dibujada encima |
| `sofia.py`, `mateo.py`, `bruno.py`, `mama.py` | medidas, colores, ropa y pelo de cada uno |
| **Cabezas lisas (cambio del dueño, 27 dic)** | los 5 heredan de `Xeno` (`class Sofia(Xeno)`, etc.): bola lisa, cara de trazo, contorno grueso. Pelo de una pieza con `casco_liso`, dibujos en la cara con `en_cara`. Todas las expresiones usan las claves de Xeno (`ojo`, `ab`, `boca`, `ceja`, `ceja_giro`, `mira`, `rubor`, `gota`), no las de `humano.py`. Bocas: raya, triste, nervioso, sonrisa, picara, dientitos, grunido, abierta, o, risa. Lo que este documento diga de secundarios con cara realista ya no vale |
| `hoja.py` | poses, expresiones y render de las hojas |

## Medidas (metros; X = su izquierda, −Y = hacia la cámara, Z = arriba)
| | Alto total | Cabeza | Notas |
|---|---|---|---|
| Xeno | 1,78 con gorra | bola de 0,416 (D) | 4,3 D con gorra; trazo de la cara 0,027 D |
| Sofía | 1,43 | 0,212 | 6,7 cabezas |
| Mateo | 1,62 con gorro | 0,266 | 6,1 |
| Bruno | 1,75 con cresta | 0,242 | 6,6 sin cresta (aprox.) |
| Mamá | 1,61 | 0,240 | 6,7 |

«Cabeza» de los secundarios = barbilla a coronilla, sin pelo.

## Dibujo
- Sombra dura: luz si `normal · sol > 0,12`; además, sombra proyectada real. En la cara, la normal es 93 % de bola: el borde sale limpio. La nariz y el cráneo sí proyectan sombra.
- Contorno `#1C142E` en dos cascos: fino 1,8 mm (entre partes) y grueso 5,6 mm (solo silueta: se dibuja si no hay personaje a menos de 30 cm detrás). Xeno lleva el doble. `Malla.e` escala todo: 0,85 primer plano, 1 medio, 1,25 cuerpo entero.
- Líneas interiores (arrugas, costuras, párpado): 0,5 a 1,5 mm, puntas afinadas, pegadas a la tela.
- Sol de las hojas: `sol((.72, .80, -.62))`, es decir, luz desde arriba a la izquierda.

## Colores (luz / sombra)
| | Piel | Pelo | Ropa | Ojos |
|---|---|---|---|---|
| Xeno | `#F8E4CF` / `#B593B2` | `#2E2838` / `#17111F` | buzo `#3FAE5C` / `#1F6B52`, gorra `#38323F`, amarillo `#FFC93C` / `#C9822B`, jean `#3B4C86` / `#1F2752` | ámbar `#D08A2E` |
| Sofía | `#E9B794` / `#B97C80` | `#352C48` / `#17111F` | saco `#AB90E0` / `#6D55A8`, blusa `#FBF7F6` / `#B6AACF`, jean `#4C6EB0` / `#2B3F78`, estrella `#FFD24A` | `#3F9A6C` |
| Mateo | `#C98E66` / `#8A5562` | `#6A3F2A` / `#33191C` | buzo `#74C2EE` / `#3A78B4`, gorro `#7A4FC0` y `#A57BE4`, caqui `#CDA86C` / `#8A6550`, tenis `#D9402F` | `#4B2B1C` |
| Bruno | `#F0C4A2` / `#B07F92` | `#9A1B40` / `#521033` | cuero `#3A3646` / `#17131F`, brillo `#77728C`, rayo `#F6BE34`, pantalón `#747C8C` / `#434763` | `#7F9DB8` |
| Mamá | `#DBA47C` / `#9E6A72` | `#7C482C` / `#40211F`, mechón `#D9D3D8` | saco `#E98DA6` / `#A9527F`, delantal `#3FA07C` / `#22624F`, jean `#4F6C9E` | `#6E8F3E` |

## Cómo se posa
```python
from base import *; from sofia import Sofia
escena(); p = Sofia(); sol()
P = p.natural()                                  # de pie, relajada
p.brazo(P, 'L', (.36, .42, -.12), dedos=(.1, .1, 1), palma_=(0, 1, -.1), mano_='abierta')
P['head'] = (0, 6, -10)                          # grados: x asiente, y ladea, z gira
p.posar(P, dict(ab=(.6, .6), mira=(.7, 0)))      # llamar en cada cuadro (unos 0,2 s)
camara((0, 0, .4), 2.2, azim=-20); rinde('/ruta/cuadro.png')
```
- **Pivotes:** los huesos: `root`, `spine01-05`, `neck01-03`, `head`, `jaw`, `clavicle`, `upperarm01`, `lowerarm01-02`, `wrist`, `finger1..5-1..3`, `upperleg01`, `lowerleg01`, `foot`, `toe2-1` (con `.L`/`.R`). Cada uno gira en su articulación.
- **Brazo:** `(afuera, adelante, arriba)` de la muñeca desde el hombro, en largos de brazo; el codo se resuelve solo. **Pierna:** `p.pierna(P, 'L', (x, y, z), giro)`.
- **Manos:** relajada, abierta, puno, senala, garra, cadera, agarra, pulgar.
- **Mover a otro lugar:** pasar el mismo `raiz=(x, y, z)` a `natural`, `brazo`, `pierna` y `posar`.
- **Expresión de secundarios:** `ab` párpados (0 cerrado, 1 normal, 1,3 susto), `arco` (1 ojo cerrado de risa, −1 dormido), `mira`, `tam_iris`, `ceja_y`, `ceja_in` (pena), `ceja_giro` (+ enojo), `mandibula` (grados de abertura, para hablar 0/6/14) y `u` (morphs de boca: `mouth-corner-puller` sonrisa, `mouth-pursing` «o», `mouth-depression` tristeza). Bruno: `media`, sonrisa de un lado.
- **Xeno:** `ojo` = normal, susto, feliz, apretado, cerrado; `boca` = raya, nervioso, sonrisa, triste, abierta, o, risa; `gota`, `rubor`, `ceja`, `ceja_giro`. Al hablar, alternar `raya` y `abierta`.

## Licencias
- Malla humana, morphs, huesos y pesos: **CC0 1.0**, MakeHuman (repo `makehumancommunity/mpfb2`, `LICENSE.ASSETS.md`). Extracto en `personajes/datos/humano.npz`, creado con `datos/extraer.py`. No se usa su código.
- Caras, pelo, ropa, accesorios, colores y poses: código propio. No hay material de la referencia en el repo.
