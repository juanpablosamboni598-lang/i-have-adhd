# Diseño de personajes

**APROBADOS por el dueño el 28 dic 2026.** Hay dos construcciones, por decisión suya: **Xeno y Sofía, cabeza de bola lisa con cara de trazo; Mateo, Bruno y la mamá, cabeza humana con cara detallada.** No cambiarlo. Se dibujan con código en Blender 5.3 (módulo `bpy`), motor Cycles sin rebotes de luz.
Regenerar las hojas: `python personajes/hoja.py [nombre] [--prueba] [--solo=cuerpo|caras|elenco]` (entorno `blender` de `instalar.sh`).

## Archivos
| Archivo | Qué hace |
|---|---|
| `base.py` | cuerpo con huesos, cinemática inversa, manos, contorno, materiales `toon` y `plano`, `escena`, `sol`, `camara`, `rinde` |
| `humano.py` | clase base: posar, `brazo`, `pierna`, `natural`, uñas, y la **cara detallada** (párpados, boca, dientes, cejas) de Mateo, Bruno y la mamá |
| `ropa.py` | buzo, chaqueta, pantalón, puños, capucha, zapatos, dibujos sobre tela, mechones |
| `xeno.py` | la cabeza lisa de Xeno, que Sofía hereda (`class Sofia(Xeno)`): ojos, cejas, bocas, pestañas, `casco_liso` (pelo de una pieza), `en_cara` (dibujos fijos en la cara), `aro` (aretes) |
| `sofia.py` | lisa: colores, radio de cabeza, pelo y ropa propios |
| `mateo.py` `bruno.py` `mama.py` | `class X(Vestido)`: morphs de cara, colores, pelo y ropa propios |
| `hoja.py` | poses y expresiones de muestra (`CARAS`, `pose_frente`, `pose_tres`), `cuarto`, `piso_de` |
| `datos/humano.npz` | cuerpo base CC0 de MakeHuman; se creó con `datos/extraer.py` |

## Medidas (metros; X = su izquierda, −Y = hacia la cámara, Z = arriba) [medidas con el código actual]
| | Alto total | Sin pelo ni gorra | Cabeza (D) | Alto en cabezas | Contorno `K` |
|---|---|---|---|---|---|
| Xeno | 1,78 | 1,75 | 0,416 | 4,2 | 2,0 |
| Sofía | 1,65 | 1,62 | 0,392 | 4,1 | 1,8 |
| Mateo | 1,62 con gorro | — | 0,266 de alto | 6,1 | 1 |
| Bruno | 1,75 con cresta | — | 0,242 | ~6,6 | 1 |
| Mamá | 1,61 | — | 0,240 | 6,7 | 1 |

Trazo de la cara de los lisos: radio `TR` = 0,013 D (grosor 0,027 D). Ojo: óvalo de medio ancho 0,052–0,056 y medio alto 0,080–0,088 de D, centros a ±0,165 D.

## Dibujo
- Sombra de borde duro: luz si `normal · sol > 0,12`, más sombra proyectada real.
- Contorno `#1C142E`, nunca negro puro, en dos cascos: fino entre partes y grueso en la silueta. `Malla.e` escala el contorno de toda la escena: 1.0 con Xeno o Sofía. Hojas de los detallados: 0,85 primer plano, 0,95 medio, 1,25 cuerpo entero.
- Luz de las hojas: `sol((.72, .80, -.62))`, desde arriba a la izquierda.

## Colores (luz / sombra)
| | Piel | Pelo | Ropa | Ojos |
|---|---|---|---|---|
| Xeno | `#F8E4CF` / `#B593B2` | `#2E2838` / `#17111F` | buzo `#3FAE5C` / `#1F6B52`, gorra `#38323F`, amarillo `#FFC93C` / `#C9822B`, jean `#3B4C86` / `#1F2752`, tenis blancos con suela verde | ámbar `#D08A2E` |
| Sofía | `#F6D3B8` / `#BD8C9C` | `#352C48` / `#17111F` | saco `#AB90E0` / `#6D55A8`, blusa `#FBF7F6` / `#B6AACF`, jean `#4C6EB0` / `#2B3F78`, estrella `#FFD24A` | verde `#3FA873` |
| Mateo | `#C98E66` / `#8A5562` | `#6A3F2A` / `#33191C` | buzo `#74C2EE` / `#3A78B4`, gorro `#7A4FC0` y vuelta `#A57BE4`, caqui `#CDA86C` / `#8A6550`, tenis `#D9402F` | café `#4B2B1C` |
| Bruno | `#F0C4A2` / `#B07F92` | cresta `#9A1B40` / `#521033`, rapado `#A07684` | cuero `#3A3646` / `#17131F`, rayo `#F6BE34`, pantalón `#747C8C` / `#434763`, curita `#E9B27C` | azul `#7F9DB8` |
| Mamá | `#DBA47C` / `#9E6A72` | `#7C482C` / `#40211F`, mechón `#D9D3D8` | saco `#E98DA6` / `#A9527F`, delantal `#3FA07C` / `#22624F`, jean `#4F6C9E`, aros `#F5C443` | verde oliva `#6E8F3E` |

## Cómo se posa
```python
from base import *; from hoja import cuarto, piso_de; from sofia import Sofia
escena(); p = Sofia(); sol((.72, .80, -.62)); cuarto('sofia', piso_de(p))
P = p.natural()                                  # de pie, relajada
p.brazo(P, 'L', (.36, .42, -.12), dedos=(.1, .1, 1), palma_=(0, 1, -.1), mano_='abierta')
P['head'] = (0, 6, -10)                          # grados: x asiente, y ladea, z gira
p.posar(P, dict(ab=(.6, .6), mira=(.7, 0), boca='picara'))    # llamar en cada cuadro
camara((0, 0, 1.1), 3.2, azim=-20); rinde('/ruta/cuadro.png')
```
- **Crear los personajes después de `escena()`**: `escena()` borra todo.
- **Huesos:** `root`, `spine01-05`, `neck01-03`, `head`, `clavicle`, `upperarm01`, `lowerarm01-02`, `wrist`, `finger1..5-1..3`, `upperleg01`, `lowerleg01`, `foot`, `toe2-1` (con `.L`/`.R`).
- **`brazo(P, lado, d, polo, dedos, palma_, mano_, raiz)`**: `d` = (afuera, adelante, arriba) de la muñeca desde el hombro, en largos de brazo; el codo se resuelve solo. **`pierna(P, lado, (afuera, adelante, arriba), giro, raiz)`**.
- **Manos:** relajada, abierta, puno, senala, garra, cadera, agarra, pulgar.
- **Mover de lugar:** el mismo `raiz=(x, y, z)` en `natural`, `brazo`, `pierna` y `posar`. Para apoyarlo en el piso z=0: `raiz=(x, 0, -piso_de(p))`.

## Expresiones de Xeno y Sofía
| Clave | Valores |
|---|---|
| `ojo` | normal, susto, feliz, apretado, cerrado |
| `ab` | (izq, der) apertura: 1 normal, 0,6 entrecerrado, 0 cerrado |
| `mira` | (−1..1, −1..1) |
| `ceja` / `ceja_giro` | altura −1..1 / giro: + enojo, − pena |
| `boca` | raya, triste, nervioso, sonrisa, picara, dientitos, grunido, abierta, o, risa |
| `tam_boca`, `boca_x` | tamaño (1 normal) y desplazamiento |
| `gota`, `rubor` | 0 o 1 |

Boca al hablar: alternar `raya` (o su boca de reposo) y `abierta` cada 2–4 cuadros (`movimiento.boca`). Combinaciones listas en `hoja.py`, `CARAS`.

## Expresiones de Mateo, Bruno y la mamá
| Clave | Valores |
|---|---|
| `ab`, `abajo` | párpados (izq, der): 0 cerrado, 1 normal, 1,3 susto |
| `arco` | ojo cerrado: 1 de risa, −1 dormido |
| `mira`, `tam_iris`, `tam_pup` | mirada −1..1 y tamaños |
| `ceja_y`, `ceja_in`, `ceja_giro` | altura, pena, enojo |
| `mandibula` | grados de abertura; para hablar, 0 / 6 / 14 (`movimiento.habla`) |
| `u` | formas de boca: `mouth-corner-puller` sonrisa, `mouth-pursing` «o», `mouth-depression` tristeza, `mouth-open` |
| `media` | solo Bruno: sonrisa de un lado |

## Licencias
- Malla humana, huesos y pesos: **CC0 1.0**, MakeHuman (`makehumancommunity/mpfb2`, `LICENSE.ASSETS.md`).
- Cabezas, caras, pelo, ropa, colores y poses: código propio. No hay material de la referencia en el repo.
