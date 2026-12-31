# Planos de «El museo cuenta tres»

380 planos · mediana 1.99 s · media 2.05 s · máximo 4.10 s. Segundos estimados: mandan la voz y el ancla de cada plano.
Datos en `planos.json`; se comprueba con `python3 validar_planos.py`. La clave `leeme` del JSON explica cada campo.

## Cámaras
Tamaños: PG general, PC conjunto, PA americano, PM medio, PP primer plano, PD detalle.

### Vestíbulo
| Id | Nombre | Tamaño | Altura | Ángulo | Qué encuadra | Planos |
|---|---|---|---|---|---|---|
| V1 | General frontal | PG | ojos | frontal | Puerta al centro, letrero encima, contador y reloj a los lados de la puerta; suelo libre delante | 13 |
| V2 | Torniquete y reja | PC | ojos | lateral | Torniquete en el tercio izquierdo, reja SOLO PIEZAS en el derecho, hueco central para personajes | 26 |
| V3 | Contrapicado al letrero | PA | baja | contrapicado | Desde el suelo hacia puerta, letrero, contador, reloj y placa | 11 |
| V4 | Medio frontal | PM | ojos | frontal | Cintura arriba; puerta desenfocada detrás | 27 |
| V5 | Primer plano | PP | ojos | tres_cuartos | Cara; fondo desenfocado. Lado i o d invierte el ángulo | 29 |
| V6 | Picado desde el reloj | PG | alta | picado | El reloj en primer término arriba; figuras pequeñas abajo | 6 |
| V7 | Inserto de números y placas | PD | ojos | frontal | Número, esfera, placa o boletos llenan el cuadro | 26 |
| V8 | Detalle de manos | PD | alta | picado | Mano u objeto sobre fondo muy desenfocado | 25 |

### Retratos
| Id | Nombre | Tamaño | Altura | Ángulo | Qué encuadra | Planos |
|---|---|---|---|---|---|---|
| R1 | General frontal | PG | ojos | frontal | Marco dorado al centro, retratos en fila a ambos lados | 11 |
| R2 | Fila en lateral | PC | ojos | lateral | La fila de retratos en fuga, para travelling; marco y pasillo en los extremos | 7 |
| R3 | Medio de grupo | PM | ojos | frontal | Dos o tres figuras delante del marco | 14 |
| R4 | Contrapicado al marco | PA | baja | contrapicado | Un cuadro entero desde abajo, bordes en fuga | 14 |
| R5 | Primer plano | PP | ojos | tres_cuartos | Cara; retratos desenfocados. Lado i o d | 13 |
| R6 | Placa | PD | ojos | frontal | La placa de latón llena el cuadro | 10 |
| R7 | Desde dentro del marco | PC | ojos | contraplano | Se mira la sala desde el marco: puerta de la sala y pasillo iluminado al fondo | 7 |
| R8 | Detalle de manos y pies | PD | alta | picado | Mano, pie u objeto junto al marco | 13 |

### Dinosaurio
| Id | Nombre | Tamaño | Altura | Ángulo | Qué encuadra | Planos |
|---|---|---|---|---|---|---|
| D1 | General con Gladys | PG | ojos | frontal | Gladys entera, figuras bajo las costillas | 4 |
| D2 | Bajo las costillas | PC | ojos | tres_cuartos | Grupo con costillas en primer término; vitrina a un lado | 10 |
| D3 | Contrapicado al cráneo | PA | baja | contrapicado | Cráneo sonriente encima de la figura | 2 |
| D4 | Primer plano | PP | ojos | tres_cuartos | Cara; huesos desenfocados. Lado i o d | 15 |
| D5 | Vitrina | PD | ojos | frontal | Objeto sobre terciopelo y su etiqueta | 5 |
| D6 | Detalle | PD | alta | picado | Manos, pies y papeles | 11 |
| D7 | Medio de perfil | PM | ojos | lateral | Dos figuras enfrentadas o en marcha; sirve para seguimiento | 8 |

### Oficina
| Id | Nombre | Tamaño | Altura | Ángulo | Qué encuadra | Planos |
|---|---|---|---|---|---|---|
| O1 | General | PG | ojos | tres_cuartos | Escritorio, tres sillas, lámpara, ventana y monitores | 4 |
| O2 | Mesa frontal | PM | ojos | frontal | Dos figuras tras el escritorio | 6 |
| O3 | Primer plano | PP | ojos | tres_cuartos | Cara con luz de lámpara. Lado i o d | 5 |
| O4 | Mesa desde arriba | PD | cenital | cenital | Tazas, boleto, papeles y marcas | 5 |
| O5 | Inserto de aparatos | PD | ojos | frontal | Teléfono, monitor, cable, cafetera o celular | 3 |
| O6 | Puerta y ventana | PC | ojos | lateral | Puerta estrecha del depósito y ventana con reja | 3 |

### Depósito
| Id | Nombre | Tamaño | Altura | Ángulo | Qué encuadra | Planos |
|---|---|---|---|---|---|---|
| B1 | General en fuga | PG | ojos | frontal | Pasillo de estantes hasta el techo | 3 |
| B2 | Fila de abrigos | PC | ojos | lateral | Los doce abrigos en fuga, para travelling | 4 |
| B3 | Entre abrigos | PP | ojos | tres_cuartos | Cara con mangas en primer término. Lado i o d | 1 |
| B4 | Detalle | PD | alta | picado | Objetos perdidos y palma | 3 |
| B5 | Umbral | PM | ojos | contraplano | Desde dentro hacia la puerta estrecha | 1 |

### Calle
| Id | Nombre | Tamaño | Altura | Ángulo | Qué encuadra | Planos |
|---|---|---|---|---|---|---|
| C1 | A través de la puerta | PC | ojos | contraplano | Desde la calle: vidrio de la puerta y vestíbulo detrás | 3 |
| C2 | Los tres de frente | PM | ojos | frontal | Eco del plano del gancho, con la puerta detrás | 4 |
| C3 | Inserto tras el vidrio | PD | ojos | frontal | Contador, letrero o cuadro, con reflejo del vidrio | 5 |
| C4 | Primer plano | PP | ojos | tres_cuartos | Cara; farol desenfocado. Lado i o d | 5 |
| C5 | Detalle tras el vidrio | PD | alta | picado | Sombrero, buril o rendija | 3 |
| C6 | General con farol | PG | alta | picado | Acera, farol y puerta; figuras pequeñas | 2 |

### Papel
| Id | Nombre | Tamaño | Altura | Ángulo | Qué encuadra | Planos |
|---|---|---|---|---|---|---|
| X1 | Hoja entera | PG | ojos | frontal | Dibujo completo en papel | 7 |
| X2 | Detalle del dibujo | PD | ojos | frontal | Una parte del dibujo | 3 |
| X3 | Tarjeta | PM | ojos | frontal | Un rótulo o una figura al centro | 3 |

## Escenas
| # | Escena | Empieza | Planos | Entra por | Cámaras que mandan | Luz | Un chiste mudo |
|---|---|---|---|---|---|---|---|
| 1 | Gancho | 0:00 | 9 | Gancho | R6 ×3, R3 ×2, R4 ×1 | retratos_fria | los dos giran a la vez y Manolo sigue mirando al frente (p009) |
| 2 | Llegas tarde | 0:15 | 18 | por eso: llega tarde y entra por donde le dicen | V2 ×4, V8 ×3, V5 ×3 | vestibulo_calida | la fecha de entrega ya va por la cuarta (p012) |
| 3 | La puerta pide tres | 0:55 | 22 | pero la puerta pide uno más | V5 ×7, V7 ×4, V4 ×3 | vestibulo_noche | Nico espera que un maniquí le devuelva el saludo (p039) |
| 4 | Cuarenta y una llaves | 1:40 | 14 | por eso Don Ramiro la fuerza | V8 ×3, V5 ×2, D5 ×2 | vestibulo_noche | entre el pulgar y el índice, una llave del tamaño de una uña (p052) |
| 5 | El teléfono de adentro | 2:11 | 15 | pero cuesta diez minutos; por eso piden ayuda | V4 ×3, O5 ×3, V5 ×2 | vestibulo_noche | se saludan por el monitor con el teléfono en la oreja (p070) |
| 6 | Doce retratos y un marco | 2:43 | 18 | pero el teléfono solo llama adentro; por eso buscan otra salida | R3 ×3, R1 ×2, R2 ×2 | retratos_linterna | Don Ramiro saluda a un cuadro con toda educación (p088) |
| 7 | Que parezca persona | 3:21 | 18 | por eso disfrazan a Manolo | D4 ×5, D2 ×3, D6 ×3 | dinosaurio_noche | el periódico está al revés (p100) |
| 8 | Tres pruebas en medio minuto | 3:55 | 20 | pero no cuenta; por eso prueban tres trucos más | D4 ×6, D2 ×3, X3 ×2 | dinosaurio_noche | Nico se estampa y Manolo queda impecable (p117) |
| 9 | Diez minutos | 4:26 | 8 | pero ya no les queda nada | V4 ×2, V1 ×1, V8 ×1 | vestibulo_noche | — |
| 10 | Café corto | 4:44 | 14 | por eso Don Ramiro hace café | O3 ×4, O2 ×4, O4 ×4 | oficina_calida | mide el café con dos dedos, como si fuera un experimento (p145) |
| 11 | Los abrigos | 5:10 | 12 | pero siempre hay un marco vacío; por eso Nico busca | B4 ×3, B2 ×3, B1 ×2 | deposito_azul | la dentadura sonríe en su frasco (p159) |
| 12 | No son retratos | 5:39 | 13 | por eso entiende qué son los retratos | R1 ×2, R6 ×2, R4 ×2 | retratos_fria | el retrato aprieta las rodillas para siempre (p178) |
| 13 | Dos montones | 6:07 | 11 | pero Gladys no cuenta; por eso hace la resta | D6 ×4, D2 ×2, X1 ×2 | dinosaurio_noche | la dinosaurio feroz se llama Gladys y posa sonriente (p183) |
| 14 | Un ratito | 6:30 | 11 | pero Manolo no es una pieza para Don Ramiro | D4 ×3, D7 ×2, D3 ×1 | dinosaurio_noche | Nico y Gladys, de perfil, con la misma postura (p198) |
| 15 | Le queda grande | 6:53 | 10 | por eso prometen que es un ratito | R8 ×3, R4 ×2, R7 ×1 | retratos_silueta | — |
| 16 | Se abre | 7:12 | 21 | por eso se abre, pero el contador baja | V7 ×3, V4 ×3, V1 ×3 | vestibulo_noche | Don Ramiro baila dos pasos y se arregla el abrigo como si nada (p219) |
| 17 | La etiqueta completa | 7:59 | 13 | por eso el que falta es Nico | R6 ×3, V5 ×2, R8 ×2 | retratos_fria | Nico busca detrás de sí al que falta (p237) |
| 18 | Dos tazas | 8:27 | 15 | pero Don Ramiro ya lo sabía | R5 ×4, R3 ×2, V2 ×2 | recuerdo | — |
| 19 | La promesa | 9:04 | 17 | por eso Nico cumple, pero el marco lo atrapa | R8 ×4, R5 ×3, R1 ×3 | retratos_dorada | decisión solemne con la gorra al revés (p267) |
| 20 | Falta uno | 9:40 | 14 | por eso la puerta se abre sin él, pero Don Ramiro se queda | R7 ×3, R2 ×3, R3 ×2 | retratos_fuga | queda la silueta limpia del carrito en el polvo (p291) |
| 21 | El mismo viaje | 10:10 | 17 | por eso lo lleva en el carrito, pero las piezas no salen | V7 ×4, V4 ×3, V1 ×2 | vestibulo_noche | Manolo va de copiloto, brazo al frente (p295) |
| 22 | El boleto | 10:43 | 21 | por eso leen la norma y miran el boleto | V8 ×6, V5 ×5, V2 ×4 | vestibulo_unica | — |
| 23 | Zas | 11:27 | 17 | por eso lo hacen pasar | V8 ×5, V2 ×4, V4 ×3 | vestibulo_unica | se plancha el uniforme con toda formalidad para pedirle el boleto a un cuadro (p335) |
| 24 | Lo que pedía el museo | 12:00 | 10 | por eso son tres | V8 ×3, V5 ×2, V4 ×2 | puerta_luz | — |
| 25 | El museo cuenta | 12:21 | 22 | pero adentro hay alguien más | C4 ×5, C3 ×5, C2 ×4 | calle_noche | abriga a un maniquí para que no se resfríe (p363) |

### Para que 17–20 no se vean iguales
| Escena | Eje | Luz | Cámara |
|---|---|---|---|
| 17 | De frente, vertical, placa y medida de la altura | Azul acero | Recta |
| 18 | Caras y recuerdos sepia; casi no se ve el marco | Lámpara cálida baja | Casi quieta |
| 19 | Marco desde abajo y manos en el barniz | Oro del barniz | Inclinada 5–7° |
| 20 | Desde dentro del marco hacia el pasillo | Nico frío, salida cálida | Mira siempre a la salida |

## Planos estrella
| Plano | Línea | Cámara | Qué pasa |
|---|---|---|---|
| p001 · 0:00 | 01_001 | R6 | el buril talla sin mano; ya saltan chispas en el cuadro 0 |
| p003 · 0:02 | 01_002 | R3 | aprieta el boleto |
| p008 · 0:10 | 01_005 | R6 | el buril se detiene; el polvo cae y deja ver la M |
| p020 · 0:36 | 02_014 | V2 | cruza la reja a empujones |
| p041 · 1:18 | 03_030 | V7 | 3 y 2, iguales de grandes |
| p086 · 2:58 | 06_069 | R4 | el haz se detiene en su sombrero |
| p150 · 5:00 | 10_115 | O4 | una mano aparta los papeles y quedan dos marcas viejas |
| p173 · 5:44 | 12_130 | R2 | los ojos pintados siguen la cámara |
| p212 · 7:08 | 15_162 | R4 | un brillo baja como una persiana |
| p218 · 7:23 | 16_167 | V1 | la puerta cede una mano de ancho |
| p226 · 7:40 | 16_173 | V7 | el 2 cae y queda un 1 |
| p244 · 8:19 | 17_185 | R8 | pone la mano sobre la cabeza y toca el borde justo |
| p259 · 8:54 | 18_197 | V2 | lo lleva del brazo hacia el torniquete |
| p262 · 9:00 | 18_199 | O2 | sube vapor de las dos tazas |
| p275 · 9:28 | 19_208 | R1 | Manolo sale despedido sobre Don Ramiro |
| p279 · 9:39 | 19_211 | R8 | los cordones se vuelven pinceladas |
| p292 · 10:07 | 20_221 | R7 | Manolo ya está junto al carrito, con una mano en la manija; nadie lo vio llegar |
| p295 · 10:13 | 21_224 | D1 | pasan bajo las costillas |
| p301 · 10:21 | 21_227 | V1 | la puerta se cierra de golpe |
| p312 · 10:46 | 22_233 | V2 | la cámara va del torniquete a la reja |
| p323 · 11:06 | 22_240 | V8 | la luz recorre polvo, huella, café y resta |
| p328 · 11:17 | 22_242 | V7 | medio, medio, entero |
| p342 · 11:48 | 23_254 | V8 | ¡ZAS! y medio boleto cae muy lento en la urna |
| p347 · 11:56 | 23_256 | V1 | las dos hojas se abren enteras |
| p376 · 12:51 | 25_275 | C2 | misma composición de los tres que en p003, vista desde afuera |

## Montajes que se repiten
340 montajes distintos para 380 planos; 68 planos comparten montaje exacto (encuadre, luz, personajes y poses). Los fondos se reutilizan mucho más: 136 encuadres de fondo en total.

| Montaje | Cámara | Planos |
|---|---|---|
| m027 | V7 reloj | p028, p049, p058, p118, p199, p263, p296, p306 |
| m003 | R3 | p003, p009, p091 |
| m045 | V5 | p046, p232, p235 |
| m046 | V5 | p047, p138, p236 |
| m202 | V7 letrero | p214, p304, p354 |
| m232 | R5 | p250, p255, p261 |
| m328 | C3 contador | p365, p368, p379 |
| m001 | R6 placa_marco | p001, p090 |
| m008 | R6 letra_m | p008, p245 |
| m012 | V2 | p013, p315 |
| m013 | V8 ranura | p014, p316 |
| m015 | V5 | p016, p313 |
| m032 | V5 | p033, p331 |
| m040 | V7 ambos | p041, p216 |
| m097 | D4 | p102, p113 |
| m098 | D4 | p103, p202 |
| m099 | D4 | p104, p201 |
| m144 | O3 | p152, p154 |
| m158 | R4 | p167, p373 |
| m210 | V4 | p223, p227 |
| m213 | V7 contador | p226, p276 |
| m230 | R3 | p248, p254 |
| m239 | V2 | p259, p357 |
| m244 | R5 | p266, p278 |
| m272 | V1 | p297, p301 |
| m283 | V5 | p311, p330 |
| m285 | V4 | p314, p320 |
| m315 | V5 | p349, p352 |

## Objetos
Entre paréntesis, en cuántos planos sale.

- **Decorado:** `puerta` puerta enorme de dos hojas, sin cerradura (20); `puerta_abierta` la misma, abierta entera (5); `puerta_rendija` la misma, una mano de abierta (4); `letrero` «SE ABRE CON n», luminoso, sobre la puerta (13); `contador` contador de latón con un número que cae (21); `reloj` reloj de pared con aguja que salta (16); `torniquete` dos postes, barra, ranura y urna (16); `reja_piezas` reja lateral de carga (7); `letrero_solo_piezas` letrero «SOLO PIEZAS» (3); `placa_regla` placa de la regla; última línea «No sale quien no ha entrado» (4); `perchero` perchero de pie (4); `planta` maceta grande (1); `columna` columna de la sala (1); `gladys` esqueleto de dinosaurio, sonriente (16); `vitrina` vitrina con terciopelo (7); `marco_vacio` marco dorado vacío, alto interior igual a la altura de Nico (16); `marco_con_manolo` el marco con Manolo dentro (11); `marco_con_nico` el marco con Nico dentro, sobre el carrito en 21–23 (24); `retratos_doce` fila de doce retratos (11); `retrato_mujer` mujer de sombrero verde (8); `retrato_mujer_vacio` el mismo marco con fondo dorado liso (1); `retrato_senor` señor de cara apretada (2); `placas_doce` doce placas de latón (2); `escritorio` mesa de la oficina (9); `monitores` monitores de seguridad (3); `telefono_disco` teléfono de disco (1); `telefono_pared` teléfono del vestíbulo (1); `ventana_reja` ventana con reja (1); `ventana_nieve` ventana con inviernos que pasan (1); `extintor` extintor de la oficina (1); `lampara` lámpara cálida (2); `estantes` estantes hasta el techo (2); `abrigos_doce` doce abrigos con polvo (5); `abrigo_verde` abrigo verde y largo (3); `percha` percha vacía (1); `puerta_estrecha` puerta del depósito (2); `farol` farol de la calle (7); `vidrio` vidrio de la puerta visto desde fuera (9); `interior_vestibulo` vestíbulo a través del vidrio (1).
- **Mano:** `boleto` boleto entero de Nico; ver estado_boleto (34); `medio_boleto_gorra` medio boleto de Don Ramiro (5); `medio_boleto_manolo` el «pañuelo» desplegado (2); `medio_boleto_nico` mitad que conserva Nico (2); `boleto_senora` boleto de la señora de la fila (4); `boleto_mujer` boleto entero pintado en el retrato (5); `boleto_manolo` boleto entero de Manolo en el recuerdo (1); `cuaderno` cuaderno de la tarea con fechas tachadas (1); `celular` celular que se apaga (3); `llavero` aro de llaves (3); `llave` llave grande, recta y doblada (5); `llave_bici` llave diminuta (1); `auricular` auricular de teléfono (6); `linterna` linterna roja, ya existe en objetos.jsx (5); `taza_uno` taza gastada de Don Ramiro (8); `taza_dos` taza gastada de Manolo (9); `cafetera` cafetera (2); `moneda` moneda (20); `caramelos` tres caramelos grises (1); `lapiz` lápiz (4); `papeles` papeles ordenados (2); `gorra` gorra suelta: puesta, en la mano, al revés, torcida (10); `reloj_bolsillo` reloj de Don Ramiro (1).
- **Montaje:** `carrito` carrito de carga (17); `carrito_viejo` el carrito hace cuarenta años (1); `carrito_hueco` silueta limpia del carrito en el polvo (1); `baul_ropa` baúl con prendas (1); `bufanda` bufanda (4); `lentes` lentes (3); `periodico` periódico al revés (1); `cuerda` cuerda que ata los pies (2); `taburete` taburete para llegar a la placa y al oído de Manolo (2); `tenis` zapatillas de Nico, detalle (1); `tenis_pintados` zapatillas con pinceladas (1); `zapato_manolo` zapato de Manolo, detalle (3); `sombrero_verde` sombrero de la mujer (1); `frasco_dentadura` dentadura en frasco (1); `frasco_voz` «Voz de ventrílocuo. Mala» (1); `etiqueta_laton` etiqueta de la vitrina, texto variable (3); `perro` perro común a contraluz (1); `mosca` mosca (1).
- **Inserto:** `placa_marco` placa del marco: vacía, M, MU, completa (12); `letras_much` letras M U C H (1); `buril` buril sin mano (5); `ranura` ranura del torniquete con cuchilla (5); `barra` barra del torniquete, detalle (4); `urna` urna de medios boletos (1); `linea_punteada` línea de corte sin cortar (3); `resta` «3 − 1 = 2» a lápiz (3); `huella_zapato` huella en el boleto (2); `mancha_cafe` círculo de café en el boleto (3); `marcas_taza_dos` dos marcas viejas en la mesa (2); `rendija` rendija de la puerta (1); `cable_circulo` cable que vuelve al mismo teléfono (1); `numero_pata` número pintado en la pata de Gladys (1); `placa_gladys` placa «Gladys» (1); `panuelo_boleto` pañuelo amarillo de borde recto (4); `manga_manolo` manga de Manolo (1); `mano_madera` mano de madera (4); `mano_ramiro` mano de Don Ramiro (1); `mano_nico` mano de Nico (1); `mandibula` mandíbula de madera, detalle (1); `oido_manolo` oído de madera de Manolo (1); `dedo_pintado` dedo pintado que señala (1); `bolsillo_nico` bolsillo de la chaqueta (1); `bigote_ramiro` bigote tras un hombro (1); `rizo` rizo «?» de Nico (2); `marco_canto` canto del marco (2).
- **Efecto:** `chispas` chispas del buril (5); `polvo_laton` polvo dorado (3); `polvo` polvo gris (2); `haz_linterna` haz de linterna (2); `barniz` lámina de barniz (11); `ondas` ondas doradas en el barniz (2); `gota` gota de barniz (1); `pinceladas` textura de pincel sobre el personaje (4); `pintura_cascara` pintura que se cuartea (2); `vaho` vaho sobre vidrio o barniz (4); `vapor` vapor de taza (1); `luz_calle` línea o plano de luz de la calle (12); `luz_pasillo` luz al fondo del pasillo (7); `sombra_marco` sombra que tapa la placa (1); `sombras_dentro` sombras tras la puerta (1); `reflejo_laton` reflejo de los tres (1); `pelo_viento` pelo de Manolo con viento (1).
- **Papel:** `papel_puerta` puerta dibujada (3); `papel_marco` marco dibujado (1); `papel_numeros` dos números y un igual (3); `papel_cajas` caja de visitantes y caja de piezas (3); `muneco_nico` muñequito de Nico, entero y punteado (5); `muneco_ramiro` muñequito de Don Ramiro (4); `muneco_manolo` muñequito de Manolo (4); `muneco_punteado` muñequito en puntos (1); `munecos_doce` doce muñequitos punteados (1); `marcos_doce` doce marcos dibujados (1); `titulo_papel` rótulos CAMINA, HABLA, SE RÍE (2).

## Lo que falta en `elenco`
### Poses
«Cuerpo» pide torso, piernas o cambio de volumen nuevos. «Brazos» sale con el esqueleto actual.

| Personaje | Ya existe | Falta, cuerpo | Falta, brazos | Solo detalle de mano o pie |
|---|---|---|---|---|
| nico | `corre` (6), `reposo` (53), `senala` (1), `saludo` (1), `jarras` (2), `piensa` (1) | `empuja` (4), `agachado` (2), `carga` (3), `choca` (1), `sentado_suelo` (3), `sentado_silla` (1), `encorvado` (1), `empuja_suave` (1), `medirse` (2), `jala` (2), `marco_rodillas` (4), `marco_cintura` (9), `marco_pecho` (6), `marco_espalda` (1), `marco_brazo_estira` (4), `marco_cuello` (2), `rompe_pintura` (2), `abraza` (1), `pega_nariz_vidrio` (1) | `sostiene_boleto` (8), `mira_arriba` (2), `brazos_mira` (1), `rizo_toca` (1), `espalda` (2), `brazos_cruzados` (2), `telefono` (3), `muestra_boleto` (3), `limpia_placa` (2), `tapa_oido_puntillas` (1), `manos_abiertas` (3), `senala_reloj` (1), `taza` (4), `camina` (4), `huele` (1), `cuenta_dedo` (2), `guarda_mano` (1), `escribe` (3), `toma_manga` (2), `senala_arriba` (1), `mira_atras` (4), `vaho` (2), `arremanga` (1), `senala_pecho` (1) | `sostiene`, `foto`, `cuna`, `recoge`, `amarrado`, `deja_taza`, `palma_abierta`, `muestra_resta`, `aparta`, `atrapado`, `abre_mano` |
| ramiro | `reposo` (42), `ordena` (4), `jarras` (2), `camina` (6), `duda` (2) | `palanca` (2), `pega_nariz` (2), `sujeta_taburete` (1), `carga` (3), `risa_doblado` (1), `sentado_silla` (1), `empuja_suave` (1), `abraza` (1), `empuja` (6), `empuja_hombro` (2), `del_brazo` (1) | `mira_arriba` (2), `asoma` (3), `gorra_ajusta` (3), `cierra_reja` (1), `mira_muneca` (1), `gorra_mano` (13), `llaves_alto` (2), `llave_en_alto` (1), `palpa_planta` (1), `limpia` (1), `telefono` (2), `telefono_saluda` (1), `muestra_medio` (3), `linterna` (3), `tapa_oido` (2), `da_moneda` (2), `ventrilocuo` (2), `garganta` (1), `tapa_boca` (1), `palpa_cinturon` (1), `quita_pelusa` (1), `sirve_cafe` (3), `da_taza` (1), `ordena_papeles` (1), `sopla` (1), `protege` (3), `senala_atras` (1), `arregla_cuello` (2), `baila` (1), `huele` (1), `gorra_reves` (1), `mira_atras` (2), `golpea_gorra` (2), `saca_panuelo` (2), `cuadrado` (1), `manos_aire` (1), `gorra_torcida` (4), `cierra_saco` (1) | `llaves`, `manos_vacias`, `senala_numero`, `toma_moneda`, `toca` |
| manolo | `quieto` (34) | `tumbado` (4), `sentado_silla` (5), `en_marco` (3), `en_marco_pintado` (4), `del_brazo` (3), `en_marco_senala` (2), `cae` (1), `sentado_carrito` (7) | `palma` (18), `carrito_mano` (2), `barra_mano` (4) | — |
| visitantes | — | — | `reposo` (1), `camina` (1) | — |
| senora_fila | — | — | `camina` (2) | `mete_boleto` |
| mujer_sombrero | — | `retrato_quieta` (5), `retrato_ojos_bajos` (1) | — | — |
| senor_retrato | — | `retrato_quieta` (1) | — | — |
| ramiro_joven | `reposo` (2) | `sentado_silla` (3), `del_brazo` (2) | `levanta` (1) | `mete_boleto` |

Poses que `elenco/src/poses.js` ya tiene a medio hacer con otro nombre (campo `equivale`): nico `empuja` = `empuja`, `agachado` = `agachado`, `sentado_suelo` = `sentadoSuelo`, `sentado_silla` = `sentadoSilla`; ramiro `gorra_mano` = `gorraPecho`, `risa_doblado` = `carcajada`, `sentado_silla` = `sentadoSilla`, `empuja` = `empuja`; manolo `palma` = `palma`, `sentado_silla` = `sentadoSilla`, `en_marco` = `marco`, `en_marco_senala` = `senala`.

### Expresiones
- `conmovido`: ojos brillantes, cejas en tejado, boca firme.
- `culpable`: mirada baja y lateral, cejas caídas, boca cerrada.
- `esfuerzo`: ojos apretados y dientes.
- `orgulloso`: barbilla arriba, párpado a media asta, bigote inflado.
- `sonrisa_valiente`: boca sonríe y las cejas no.

Manolo usa solo `neutra`, siempre: nunca se mueve en cuadro ni mueve la mandíbula.

## Continuidad
- **Marco:** su alto interior es la altura de Nico; Manolo solo cabe agachado.
- **Boleto de Nico:** polvo (6) → huella (7) → café (10) → resta (13). Campo `estado_boleto`.
- **Moneda:** queda en la palma de Manolo de la escena 7 a la 15; por eso ahí su reposo es `palma`.
- **Gorra, llavero, pañuelo, bufanda y lentes:** campo `vestuario`.
- **Letrero, contador y reloj:** campo `estado`, al entrar y al salir del plano.

## Dudas de lógica del guion (sin cambiarlo)
1. **23_254–23_255:** con Nico hecho pieza, la puerta pedía 2. Si solo sube el contador, quedan 3 y 2. En imagen, el letrero pasa también a 3 en p344.
2. **21_227–21_229:** la puerta pide 2 y el contador marca 2, pero sigue cerrada. La regla escrita es «abre cuando son iguales»; solo lo salva «las piezas no salen». Don Ramiro y Manolo sí podrían salir.
3. **25_268:** con todos afuera quedaría 0 y 0, y la puerta tendría que abrirse. En imagen, el letrero está apagado hasta que pide 1.
4. **06_063 y 21_231:** la placa está sobre la puerta. Nico la limpia subido a un taburete, y después la ve «al frente» porque el marco va recostado en el carrito.
5. **06_074:** Nico no llega al oído de Manolo; se sube al taburete.
