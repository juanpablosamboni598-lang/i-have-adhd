# Guía de audio: estilo Niko (@NikoIf)

Marcas: **[M]** medido con programa · **[T]** leído de la transcripción (Whisper small, con algún error de palabras) · **[G]** lo dice Gemini · **[E]** estimado por mí al cruzar datos. Claude no oye: ningún «suena a…» sale de escuchar.

Videos: **VIG** = I2k4pmuK2es (20:51) · **MAG** = NYP8P8fESJE (23:00) · **PRINCIPAL** = KucxF6NyP8k (solo Gemini «lite», poco fiable).
Cómo se midió: voz y fondo se separaron con un modelo (Kim_Vocal_2) solo para medir, en 3 minutos de cada video. «dB vs voz» = pico del fondo (RMS de 40 ms) menos el volumen medio de la voz al hablar en ese mismo video. 0 dB = tan fuerte como la voz.

**Hallazgo útil:** el archivo de VIG trae pista de voz en **español** (detección 0,97–0,998) [M]. Es la referencia directa para nuestro ritmo en español. MAG está en inglés.

## 1. Voz

| | VIG (español) | MAG (inglés) |
|---|---|---|
| Palabras/min con pausas, 2 min: inicio · medio · final [M] | 155 · 158 · 120 | 147 · 139 · 100 |
| Palabras/min sin pausas ≥0,15 s [M] | 187 · 217 · 203 | 203 · 200 · 140 |
| Tiempo hablado [M] | 75 % · 70 % · 67 % | 77 % · 77 % · 63 % |
| Tono medio de la pista de voz [M] | 122–129 Hz | 126–205 Hz (muchos personajes) |
| Rango p10–p90 [M] | 91–266 Hz | 80–453 Hz |
| Pausa típica (mediana) [M] | 0,30–0,36 s | 0,43–0,50 s |
| Pausa más larga en 60 s [M] | 2,4 · 4,0 · 3,1 s | 1,4 · 3,0 · 1,6 s |
| Volumen de la voz separada [M] | −14 LUFS | −14,5 LUFS |

**Narrador**
- Hombre adulto [G]. Tono medio por frase de 100–165 Hz [M]. Arranca la frase alto y la cierra bajo: «Nadie contesta» 94 Hz, «pasan de largo» 87 Hz [M].
- Volumen casi plano: las frases quedan en una ventana de unos 3 dB [M]. La emoción va en el tono y en la pausa, no en gritar [E].
- Frases de 2 a 9 palabras, cada una con su pausa [T]. «Cinco cerrojos. / Un juez.»
- Ritmo interno: tramos rápidos de 250–330 ppm y remates lentos de 140–180 ppm [M].
- Seriedad en VIG y MAG; ironía en el PRINCIPAL [G].

**Persona:** todo en **tú y en presente**: «tu máscara es un juguete», «Pierdes los cuatro», «You have the chalk» [T]. Los demás, en él/ella.

**Dónde van las pausas** [M]
- 0,3–0,6 s: entre frases.
- 0,6–0,9 s: antes de una palabra clave («…en voz alta. +1,0 Culpable»).
- 1–2,4 s: cambio de escena (VIG 50,0 s; MAG 5,4 s).
- 3–7 s: la imagen y los efectos cuentan solos (VIG 3,7–7,6; pelea en 9:52; final entre 19:22 y 19:43).

**Gancho y final:** no se grita al empezar; la primera frase va a volumen normal (−17,0 dB frente a −17,1 de media) [M]. El final es **más lento** (120 frente a 155 ppm) y respira más [M].

**Personajes** [M]
| Voz | Tono medio | Rasgo |
|---|---|---|
| Juez («No culpable») | 114 Hz | casi sin variación, 94–136 |
| Padre rico | 145 Hz | 103–219 |
| Madre | 203 Hz | 164–228 |
| Jefe de policía | 194 Hz | burlón [E], 133–300 |
| Hermana pequeña | 343–485 Hz | aguda; **dice la última línea del video** |
| Magnus (alumno) | 197–306 Hz, «What?» 499 | muy expresivo; 1–3 dB más fuerte que el narrador |
| Protagonista en MAG | 146–206 Hz | calmado |

**Voces distintas:** al menos 6 en VIG y 4 en MAG, contando 3 minutos de cada uno [E, por tono y texto]. No se pudo probar si varias son del mismo actor.

## 2. Narrador frente a diálogo [T/E]
- VIG: diálogo ≈5 % en los 2 primeros minutos y ≈4 % en el medio; sube al final con la hermana. Es casi todo narrador con golpes de una sola línea.
- MAG: diálogo ≈47 % del primer minuto. Son dos personajes discutiendo y el narrador entra a rematar.
- El narrador nunca explica lo que el personaje acaba de decir.

## 3. Música
**No hay una canción de fondo continua en VIG** [M]. Hay piezas cortas que entran y salen con la escena:

| VIG | Qué se mide | dB vs voz |
|---|---|---|
| 0:00–0:07 | nada de música; solo cerrojos y casi silencio | — |
| 0:07,5–0:14 | notas sueltas de «caja de música» en re mayor (294, 370, 441, 880 Hz) | −15 a −20 |
| 0:25,2–0:28,6 | tarareo, 370–390 Hz con armónicos | −18 a −22 |
| 0:37,1–0:50,5 | nota grave sostenida re+la (73, 110, 147 Hz), crece poco a poco | −22 → −14 |
| 9:26–9:44 | pitido fino fijo de 1000 Hz bajo la voz | ≈−28 |
| 9:44–9:48 | percusión de pelea, ≈120 BPM (pulso claro, 0,58) | −5 a −15 |
| 20:38–20:45 | vuelve la caja de música en re mayor junto con los toques | −8 a −18 |

- **MAG:** fuego 0–7 s; grave en re (73 Hz) de 14,8 a 25,7 s; notas graves sueltas de 30,3 a 34 s; desde 35,8 s música de comedia con notas cortas, a −13/−20 [M]. En 10:31–11:31 casi no hay música: fondo a −38 dB [M].
- **BPM:** solo es fiable el de la pelea (≈120). En MAG sale 126–129 con pulso muy débil (0,15): dudoso.
- Los dos videos usan **re** como nota base [M]. El «ting» del guiño (2349 Hz) también es un re. Afinar efectos y música en la misma nota parece intencional [E].
- **Motivo que vuelve:** los tres toques y la caja de música de la hermana aparecen al principio y cierran el video [T/M]. Copiar esta idea, con melodía propia.
- PRINCIPAL: suspenso con pulso continuo desde 0:00 y cambio a algo más suave hacia 0:21 [G, sin comprobar].

**Fondo frente a la voz** (música + efectos juntos) [M]
| Tramo | Mientras habla | En huecos sin voz |
|---|---|---|
| VIG inicio · medio · final | −18 · −20 · −25 | −16 · −16 · −17 |
| MAG inicio · medio · final | −15 · −32 · −15 | −8 · −23 · −9 |

Es decir: baja debajo de la voz y sube de 2 a 9 dB en los huecos. La voz va al centro y el fondo abierto en estéreo [M].

## 4. Efectos, segundo a segundo
Dato clave: **el efecto va con la acción, no con el corte.** En VIG solo 6 de 35 golpes caen a menos de 0,1 s de un corte, con unos 49 cortes en 60 s; en MAG, 6 de 42 con 26 cortes [M]. No hay un «whoosh» por corte.
El tiempo, la duración y los dB son [M]; la causa sale de cruzar con los cuadros a 2 fps [E].

### VIG, 0–60 s
| s | Sonido | Qué lo provoca | Dura | dB vs voz |
|---|---|---|---|---|
| 0,05 | golpe metálico grave | primer cerrojo + vapor | 0,4 | **+3** |
| 1,43 | clic seco | corte a la mano en el pasador | 0,1 | −22 |
| 1,94 | clac metálico | corte al cerrojo | 0,15 | −12 |
| 2,32 | roce agudo | cerrojo | 0,4 | −17 |
| 2,88 | arrastre que sube | empuja el último cerrojo | 0,4 | −10 |
| 3,27 | golpe grave con cola corta | el cerrojo encaja, destello | 0,25 | **+3** |
| 3,5–5,2 | casi silencio | el juez respira aliviado | 1,7 | −35 a −50 |
| 5,25 y 5,55 | dos toques secos, el 2.º con cola de 700 Hz | punto rojo y aro rojo | 0,1 / 0,5 | −6 |
| 6,67 | tono metálico (355 + 2527 Hz) | se enciende la ranura roja | 0,4 | −11 |
| 7,1–7,4 | silencio | negro antes del recuerdo | 0,3 | −45 |
| 7,5–14 | caja de música | hermana dormida | 6,5 | −15 a −20 |
| 15,8–18,1 | bocina con caída de tono (≈830 Hz) | faros llenan la ventana | 2,3 | −13 |
| 16,9 | cristal | estalla la ventana en cámara lenta | 0,4 | −12 |
| 18,11 | choque de banda ancha | impacto y corte a negro (18,3) | 0,4 | **+4** |
| 18,6 | pitido de oído, 2660 Hz | negro, aturdido | 0,3 | −20 |
| 19,5 · 19,75 | toques leves | puerta del auto | 0,1 | −22 |
| 20,9–21,4 | roces y pasos | camina, traje | 0,5 | −23 |
| 22,65 · 22,9 | golpecitos | manga / paso | 0,1 | −18 |
| 24,6 · 25,1 | toques | mano en el parachoques | 0,15 | −17 |
| 25,2–28,6 | tarareo | silueta en el humo | 3,4 | −18 a −22 |
| 28,53 | corte seco del tarareo | corte a los párpados | 0,1 | −15 |
| 29–30 | zumbido de 100 Hz | lámpara de hospital | 1 | −28 |
| 30,7 | aire | cementerio | 0,5 | −24 |
| 32,56 · 32,8 | dos golpes de madera | mazo del juez | 0,1 | −12 |
| 34,3 | nota grave (95 % bajo 150 Hz) | juez pequeño, plano abierto | 0,6 | −17 |
| 36,6–37 | hueco | antes de «el mismo juez» | 0,4 | −50 |
| 37,1–50,5 | nota grave sostenida | sala del tribunal | 13,4 | −22 → −14 |
| 43,1 | subida breve | corte a la familia rica | 0,4 | −11 |
| **50,5–51,6** | **silencio total** | foco sobre el rico | 1,1 | −60 a −45 |
| 51,65 | «ting» brillante, 2349 Hz | guiño | 0,3 | −13 |
| 52,0–52,35 | silencio | cara roja del protagonista | 0,4 | −45 |
| 52,4–59 | aire libre: chillidos agudos de aves (5,5 kHz), aleteo o cámaras | palomas, prensa | 6,5 | −17 a −21 |

### MAG, 0–60 s
| s | Sonido | Qué lo provoca | Dura | dB vs voz |
|---|---|---|---|---|
| 0,04 | golpe subgrave (84 % bajo 150 Hz) | nace la bola de fuego | 0,1 | **+9** |
| 0–1,3 | grito «¡KALAHRA!», ≈390 Hz | alumno | 1,2 | 0 |
| 0,78 | llamarada | la bola crece | 0,9 | +1 |
| 1,3–3,3 | fuego continuo | se acerca a cámara | 2 | −5 a −12 |
| 3,3–6 | fuego apagado, solo graves | reflejo en el ojo, tiempo lento | 2,7 | −19 |
| 5,62 · 5,87 | dos toques | la bola casi lo roza | 0,08 | −7 |
| 6,58 | paso de fuego y viento | sale por la ventana | 0,4 | **+5** |
| 7,65 | roce | apaga la corbata con los dedos | 0,15 | −16 |
| 8,0–8,55 | soplo | corte a la clase | 0,5 | −11 |
| 10,84 | tic de tiza + escritura | cartel HUMAN / MAGIC: 0 | 2,7 | −20, luego −30 |
| 14,79 | golpe grave que abre la música | botella HUMAN | 0,25 | −8 |
| 23,8–25 | golpes y chispas | el mago prepara el rayo | 1,2 | −10 |
| 25,66 | rayo, banda ancha | destruye la bola | 1,2 | **+1 a +3** |
| 27,0–27,6 | subida y golpe | columna y polvo | 0,6 | 0 |
| 27,9–30,2 | hueco | «La última clase duró 11 segundos» | 2,3 | −28 |
| 30,3–33,9 | notas o pasos graves (114–137 Hz) | plano de la clase | 3,6 | −7 a −11 |
| 34,03 | golpe de madera | Magnus salta al pupitre | 0,1 | −5 |
| 34,3–35,5 | tiza | cartel MAGNUS | 1,2 | −15 |
| 35,8–60 | notas cortas de comedia | discusión | 24 | −13 a −20 |
| 44,10 | toque de vidrio y madera | pone la botella | 0,07 | −8 |
| 44,59 | chasquido | tapa del vaso | 0,2 | −9 |
| 52,07 | brillo agudo (1480 Hz) | ojos con estrellas | 0,8 | −13 |
| 57,54 | golpe suave | corte al plano general | 0,4 | −13 |
| 59,64 | golpe suave | Magnus se sienta erguido | 0,4 | −12 |

### PRINCIPAL [G, dos consultas; los tiempos no coinciden del todo entre sí]
0:00 lata que vuela (viento) · ≈0:06 golpe metálico contra el casillero · ≈0:12 tono eléctrico (miradas) · ≈0:20 golpe o chasquido · 0:35 obturador · 0:42 marcador · 1:04 anilla · 1:06 chorro de espuma. Úsese solo como orientación.

Segunda pasada (27 dic, modelo flash 3.5) [G2]: 0:00 silbido de la lata · 0:12 pulsos eléctricos, uno por línea de mirada · 0:20 micropausa · 0:21 golpe metálico hueco · 0:35 pitido de grabación · 0:43 marcador. Coincide con la primera en lata, miradas (0:12), grabación (0:35) y marcador (0:42–0:43). Música: tensión grave 0:00–0:21, cambia a ambiente relajado tras el golpe, vientos festivos al entrar el matón (0:28) y suspenso desde 0:40.

### V7LOl7Q1atI y l_QqNhLzw7k [G2, una sola pasada, sin comprobar]
- V7LO: 0:03 crujido de hueso · 0:27 el fondo casi desaparece antes de la orden del maestro · 0:30 golpe grave con el «10» · 0:32 entra piano · 0:39 chisporroteo de piel · 0:47 tiza.
- l_Qq: 0:00 disparo · 0:22 chispazo · 0:26 risas del estadio, la música baja · 0:28 pulso tipo latido · 0:40 el pulso se corta con el «No» · 0:44 carga del cañón y percusión rápida.
- Idea común a los tres: la música cambia con la escena y se aparta justo antes de la frase o el golpe clave.

**Patrón del primer minuto** [M]: VIG, 3 golpes de más de −6 dB, 7 medianos (−6 a −14) y 25 leves. MAG, 8, 27 y 7: la acción y la música de comedia lo llenan más. Los fuertes caen casi siempre **sin voz encima**.

## 5. Silencios a propósito
- VIG tiene 16 huecos de menos de −42 dB en todo el video (11,8 s). El mayor dura 2,95 s, en 15:54 [M].
- Regla vista: **silencio de 0,3 a 1,1 s y luego un sonido único** (7,1 → caja de música; 50,5 → «ting»).
- El segundo tras un golpe fuerte queda casi vacío (3,5–5,2).
- MAG no tiene silencio total: siempre queda aire de sala [M].

## 6. Receta para un vertical de 30–60 s en español
**Guion:** 75–85 palabras para 30 s; 145–160 para 60 s. Segunda persona, presente, frases de 2–9 palabras. Diálogo: 2–4 líneas cortas de personaje (10–30 %).

| Tiempo (45 s) | Voz | Sonido |
|---|---|---|
| 0–3 | frase de peligro ya empezado, ≤8 palabras | golpe en el **primer fotograma**, 2–3 toques de acción |
| 3–5 | pausa de 1–1,5 s | casi silencio + un sonido raro |
| 5–14 | situación, 160–170 ppm | motivo musical propio, suave |
| 14–16 | pausa | subida, golpe grande, corte a negro 0,3 s |
| 16–32 | conflicto + 1–2 líneas de personaje | nota grave que crece; efectos solo por acción |
| 32–34 | pausa | **silencio total de 0,5–1 s** + «ting» |
| 34–42 | giro, más lento (≈130 ppm) | vuelve el motivo del principio |
| 42–45 | última línea la dice un **personaje**, no el narrador | cola corta; que enlace con el inicio |

**Mezcla**
- Final: **−14 LUFS**, pico real ≤ −1 dB. (VIG −14,0 / −0,6; MAG −14,5 / −0,8; variación 4,5 LU [M]. Otros 8 archivos del dueño, primeros 3 min: −13,9 a −19,6 LUFS.)
- Voz: −14 LUFS, centro, frases dentro de ±1,5 dB.
- Música: −20 dB vs voz al hablar; −15 en huecos (bajar en 0,15 s, subir en 0,4 s).
- Efectos: el dueño los quiere **bajos**, así que van por debajo de Niko: fuertes −6 (Niko llega a +3/+9), medianos −14, leves −20. Un fuerte nunca encima de una palabra.
- Colas de efecto cortas: 0,1–0,4 s.

## 7. Cómo conseguirlo gratis y sin copiar a nadie
**Voz del narrador (dos caminos)**
1. **Grabada por el dueño**, con su permiso: la más viva. Celular a 15 cm, cuarto con ropa o cobijas; leer por frases sueltas. Después: quitar ruido, cortar pausas a la tabla de arriba y nivelar a −14 LUFS.
2. **Voz inventada por descripción**: Qwen3-TTS-12Hz-1.7B-VoiceDesign, local, licencia Apache 2.0, ≈4,5 GB, admite español. Comprobé que el modelo y el paquete `qwen-tts` se pueden bajar desde aquí; **no generé voz** (en CPU será lento). No se le da ningún audio de referencia, así que no clona. Descripción propuesta:
   > «Hombre latino de unos 30 años, voz media-grave y cercana, seria con un punto de ironía. Habla rápido en frases cortas y baja el tono al final de cada una. Intenso pero sin gritar, como quien cuenta un secreto peligroso.»

   Generar **frase por frase**, 3 tomas de cada una; elegir por tono (100–165 Hz) y velocidad (190–215 ppm sin pausas). Fijar la primera toma buena como voz propia del canal para que no cambie entre frases. Las pausas se ponen en el montaje, no se le piden al modelo.
- Personajes: una descripción por personaje con ≥40 Hz de diferencia frente al narrador (grave seco ≈110, joven altivo ≈200–300, niña ≈350–480).
- Prohibido: ElevenLabs, y usar audio de Niko como referencia de voz.

**Música:** hecha con código (caja de música, nota grave re+la, percusión a 120 BPM). Así no hay licencia que pagar ni reclamos. Si se usa una biblioteca: solo CC0 y guardando el enlace.

**Efectos con código** (probado aquí: los 7 sonidos se generan sin error; falta que el dueño los oiga). Requiere numpy, scipy y soundfile:

```python
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR=48000; R=np.random.default_rng(7)
t=lambda d:np.arange(int(d*SR))/SR
def filt(x,a,b=None):
    s=butter(2,[a,b],"band",fs=SR,output="sos") if b else butter(2,a,"low",fs=SR,output="sos")
    return sosfilt(s,x)
def cola(x,d=.5,mix=.2):                      # sala corta
    n=t(d); ir=R.standard_normal(len(n))*np.exp(-n*7/d); w=np.convolve(x,ir)[:len(x)+len(n)]
    y=np.pad(x,(0,len(w)-len(x))); return y+mix*w*np.abs(x).max()/np.abs(w).max()
def golpe(f=95,d=.22,brillo=900):             # cerrojo, choque, mazo
    n=t(d); return np.sin(2*np.pi*(f*n+f*.06*(1-np.exp(-n*30))))*np.exp(-n*18)+.5*filt(R.standard_normal(len(n)),brillo)*np.exp(-n*35)
def clic(d=.06): n=t(d); return filt(R.standard_normal(len(n)),1800,6000)*np.exp(-n*90)
def whoosh(d=.35,a=300,b=4000):               # sube y baja en bloques de 10 ms
    n=t(d); x=R.standard_normal(len(n)); y=np.zeros(len(n)); h=480
    for i in range(0,len(n),h):
        f=a+(b-a)*np.sin(np.pi*i/len(n)); y[i:i+h]=filt(x[max(0,i-960):i+h],f*.6,min(f*1.5,20000))[-len(x[i:i+h]):]
    return y*np.sin(np.pi*n/d)**2
def nota(f,d=1.2):                            # caja de musica
    n=t(d); return sum(a*np.sin(2*np.pi*f*k*n)*np.exp(-n*q) for k,a,q in((1,1,3),(2,.35,5),(4.1,.12,12)))*np.minimum(n/.004,1)
def dron(f=73.4,d=10):                        # tension: re + la, sin tercera
    n=t(d); x=sum(a*np.sin(2*np.pi*f*k*n+p) for k,a,p in((1,1,0),(1.004,.6,1),(1.5,.45,2),(2,.35,3)))
    return x*np.minimum(n/.6,1)*np.minimum((d-n)/.05,1)
def cristal(d=.8):
    n=t(d); return sum(np.sin(2*np.pi*f*n)*np.exp(-n*R.uniform(8,30)) for f in R.uniform(2200,9000,14))/6+filt(R.standard_normal(len(n)),3000,12000)*np.exp(-n*14)
def subida(d=1.2): n=t(d); return filt(R.standard_normal(len(n)),300,5000)*(n/d)**3
def a_nivel(x,voz_rms_db=-17,rel=-12):        # pico RMS de 40 ms, relativo a la voz
    e=np.sqrt(np.convolve(x**2,np.ones(1920)/1920,"same").max()); return x*10**((voz_rms_db+rel)/20)/e
```
Uso: `a_nivel(cola(golpe()), rel=-6)` para un cerrojo fuerte; `a_nivel(clic(), rel=-20)` para un detalle; `nota(294), nota(370), nota(441), nota(587)` para la caja de música, con melodía propia; tiza = varios `clic(.03)` seguidos al ritmo del trazo; fuego = ruido filtrado a 200–1500 Hz con temblor lento. Cambiar tono ±5 % y semilla en cada uso para que no suene repetido. Colocar el pico en el fotograma del contacto (±1 cuadro).

## 8. Diez reglas comprobables
1. Hay un golpe en los primeros 0,2 s y la voz entra antes de 1 s.
2. 145–170 palabras por minuto con pausas; 185–215 sin ellas.
3. La voz ocupa entre el 67 y el 78 % del tiempo.
4. Mediana de pausas entre 0,3 y 0,45 s; al menos una de 1–2,5 s cada 20 s.
5. Todo en tú y en presente; ninguna frase del narrador pasa de 14 palabras.
6. Mezcla final −14 ±0,5 LUFS y pico real ≤ −1 dB.
7. Fondo ≥18 dB por debajo de la voz mientras se habla.
8. Ningún efecto a más de −6 dB vs voz, y ninguno de los fuertes sobre una palabra.
9. Al menos un silencio de 0,5–1 s seguido de un solo sonido, justo antes del giro.
10. Menos del 25 % de los efectos cae en un corte: cada uno responde a algo que se ve moverse. El motivo sonoro del inicio vuelve al final.

## 9. Lo que no se pudo comprobar
- **PRINCIPAL:** no hay medidas (ni volumen, ni tono, ni tiempos exactos). Solo respuestas de modelos Gemini «lite», que se contradicen: una dice música continua, otra la cambia a los 21 s (la pasada del 27 dic, con mejor modelo, también la cambia a los 21 s).
- V7LOl7Q1atI y l_QqNhLzw7k: solo una pasada de Gemini, sin medidas.
- El timbre real, el acento exacto y si la voz es humana, sintética o doblaje automático. Gemini dice «humana», pero no es prueba. Por eso el ritmo en español de VIG puede ser el de un doblaje.
- Los instrumentos exactos: el espectro da notas, no nombres. «Caja de música» y «bocina» son inferencias a partir de notas, forma e imagen.
- Solo se separó voz y fondo en 3 minutos por video; música y efectos del resto quedan sin tabla. La separación puede mandar algún grito o risa al lado equivocado.
- Palabras/min: margen de ±5 % por errores de Whisper.
- La calidad y la velocidad de Qwen3-TTS en esta máquina.
