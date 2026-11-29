"""v35 · ¿Qué pasaría si te quedaras encerrado 7 días en el colegio con tu crush? — motor index35.
Reglas de ANALISIS_HYPO_ROOM_V4.md: una imagen nueva por idea, muchos lugares (SETS nuevos + noche), objetos en grande (obj:),
infografía (info:), calendario (dia:), nota (nota:), gente de fondo (gente), HUD "DÍA n/7" (chip).
Gancho en frío (día 5, la llave) + sting + "Siete días antes". Romance sano: cada uno duerme en su lugar. Historia de ficción.
Dato real aproximado: sin agua se aguantan unos tres días (regla general de supervivencia; se dice "más o menos")."""
import json
E = []
def esc(voz, planos, chip=None, sfx=None):
    words = [len(f.split()) for _, f in planos]; tot = sum(words); acc = 0; fx = [[0.0, 'whoosh']] if sfx is None else sfx
    for (v, f), n in zip(planos, words):
        fr = acc / tot
        if 'kw:' in v or ';sh' in v: fx.append([round(fr + 0.01, 3), 'impacto'])
        elif 'obj:' in v or 'info:' in v or 'dia:' in v or 'nota:' in v: fx.append([round(fr + 0.02, 3), 'pop'])
        elif acc: fx.append([round(fr, 3), 'swish'])
        acc += n
    E.append({'tipo': 'planos', 'titulo': '', 'voz': voz, 'texto': ' '.join(f for _, f in planos),
              'planos': [{'v': a, 'f': f} for a, f in planos],
              'p': {'esc': None, 'med': None, 'flash': False, 'chip': chip}, 'sfx': fx})
DIA = lambda n: ['DÍA', f'{n}/7', 'ENCERRADOS']

# 0 GANCHO (día 5)
esc('susp', [
  ('escalera;nite;X=sorprendido@0.35;S=normal@0.68;sh', 'Llevas cinco días encerrado en tu colegio. Solo. Bueno… casi solo.'),
  ('pasillo;nite;S=riendo@0.5;cu', 'Con la chica que te gusta desde primero.'),
  ('neutro;info:galleta*4|4 PAQUETES', 'Sin señal, sin adultos y con cuatro paquetes de galletas.'),
  ('enfermeria;nite;S=normal@0.5;cu;kw:¿UNA LLAVE?', 'Y hace un minuto viste algo en su bolsillo. Una llave. Y esto apenas está empezando.'),
], chip=DIA(5), sfx=[[0.0, 'impacto']])
# 1 SIETE DÍAS ANTES
esc('narr', [
  ('salon;T=normal@0.68;X=pensando@0.3;gente', 'Siete días antes. Último día de clases antes de vacaciones. El profe explicaba fracciones y tú pensabas en ella.'),
  ('salon;S=riendo@0.5;cu', 'Sofía. Primera fila. La que se ríe con los ojos cerrados.'),
  ('biblio;X=normal@0.35;D=normal@0.72', 'En la última hora fuiste a la biblioteca a devolver un libro. Y te sentaste un segundo. Solo un segundo.'),
  ('biblio;X=pensando@0.5;cu;th:zzz…', 'Ese segundo duró cuatro horas.'),
  ('neutro;obj:reloj', 'Cuando abriste los ojos eran las seis y media de la tarde. Silencio total.'),
  ('patio;nite;X=sorprendido@0.5', 'Saliste al patio. Ni un carro afuera. Ni una luz en las aulas.'),
])
# 2 ENCERRADOS
esc('narr', [
  ('pasillo;nite;X=sorprendido@0.5;sh', 'El pasillo estaba oscuro. Ni un ruido. Ni un profe. Ni Mateo robándote el jugo.'),
  ('neutro;obj:puerta', 'Corriste a la puerta principal. Candado. Cadena. Y un letrero: cerrado por vacaciones, volvemos en siete días.'),
  ('neutro;obj:celu', 'Sacaste el celular. Sin señal. Batería: tres por ciento. Perfecto.'),
  ('escalera;nite;X=preocupado@0.5', 'Subiste y bajaste las escaleras tres veces buscando otra salida. Todas las puertas con candado. Hasta la del baño de profes.'),
  ('cuarto;X=preocupado@0.5;cu;th:la finca de Mateo…', 'Y lo peor: nadie te iba a buscar. Le habías dicho a tu mamá que pasabas la semana en la finca de Mateo.'),
  ('enfermeria;S=sorprendido@0.65;X=sorprendido@0.3;sh;kw:¡¿SOFÍA?!', 'Entonces escuchaste un grito en la enfermería. Y ahí estaba ella. Sofía. Se había quedado dormida con dolor de cabeza.'),
  ('enfermeria;S=preocupado@0.5;cu', '¿Qué haces aquí?, te dijo. Lo mismo que tú: dormir donde no debía. Y su familia la creía donde la abuela.'),
], chip=DIA(1))
# 3 DÍA 1: TODO EL COLEGIO PARA USTEDES
esc('narr', [
  ('gimnasio;X=riendo@0.3;S=riendo@0.7', 'La primera noche fue increíble. Todo el colegio para ustedes dos.'),
  ('gimnasio;S=riendo@0.5;cu;fx:pelota', 'Jugaron baloncesto. Ella encestó once. Tú, uno. Y fue de rebote en tu cabeza.'),
  ('comedor;X=riendo@0.5;cu', 'Cenaron en el comedor como reyes. El menú: lo que había en la nevera. O sea, tres yogures y una papa.'),
  ('salon;nite;X=riendo@0.5;cu', 'Te sentaste en el escritorio del profe y te pusiste un diez en matemáticas. Ella se puso un once. Sobre diez.'),
  ('azotea;X=riendo@0.3;S=riendo@0.7', 'Subieron a la azotea a ver la ciudad. Todas las luces encendidas. Y ustedes adentro, como en una película.'),
  ('neutro;obj:plano', 'Y con el plano del colegio repartieron el territorio.'),
  ('biblio;X=normal@0.5;cu', 'Tú dormirías en la biblioteca. Ella, en la enfermería. Lejos. Muy lejos. Porque eres un caballero. Y porque roncas.'),
], chip=DIA(1))
# 4 DÍA 2: LA COMIDA
esc('narr', [
  ('neutro;dia:2', 'El día dos empezaron los problemas.'),
  ('neutro;obj:maquina', 'La comida. Solo quedaba la máquina de snacks. Y ninguno tenía monedas.'),
  ('conserje;X=pensando@0.3;S=normal@0.72', 'Buscaron en el cuarto del conserje. Escobas, baldes y un tablero con catorce llaves. Ninguna de la puerta principal.'),
  ('conserje;S=pensando@0.5;cu', 'Sofía se quedó mirando ese tablero un rato largo. Tú pensaste que era por las escobas.'),
  ('neutro;obj:maquina0;sh;kw:¡CLONK!', 'Al final le diste un golpe a la máquina. Y cayeron cuatro paquetes de galletas.'),
  ('neutro;info:galleta*4|4 PAQUETES · 6 DÍAS', 'Cuatro paquetes para seis días. Hiciste la cuenta: un tercio de galleta por comida. Para cada uno.'),
  ('conserje;S=normal@0.5;cu', 'Sofía no protestó. Ni un poquito. Raro, para alguien que se come dos almuerzos.'),
], chip=DIA(2))
# 5 DÍA 3: EL AGUA (dato real aproximado)
esc('narr', [
  ('lab;X=pensando@0.3;S=normal@0.7', 'El día tres, Sofía dijo algo inteligente. Como siempre.'),
  ('neutro;info:botella*8|PRIMERO EL AGUA', 'Sin comida una persona aguanta semanas. Sin agua, más o menos tres días. Así que lo primero era el agua.'),
  ('lab;S=riendo@0.5;cu', 'El laboratorio tenía un grifo y cuarenta tubos de ensayo. Bebieron agua en tubos de ensayo, como científicos locos.'),
  ('musica;X=riendo@0.3;S=riendo@0.7', 'Por la tarde fueron al salón de música. Tú tocaste el piano. Mal. Ella cantó. Peor.'),
  ('musica;S=riendo@0.5;cu', 'Y se rieron tanto que se les olvidó el hambre por media hora.'),
  ('azotea;S=sonrojado@0.62;X=sonrojado@0.3', 'Esa noche vieron el atardecer desde la azotea. Ella apoyó la cabeza en tu hombro tres segundos. Contaste cada uno.'),
  ('azotea;X=sonrojado@0.5;cu;th:1… 2… 3…', 'Después dijo que fue sin querer. Tú dijiste que claro. Ninguno de los dos se lo creyó.'),
], chip=DIA(3))
# 6 DÍA 4: LA TORMENTA
esc('narr', [
  ('azotea;fx:lluvia;X=preocupado@0.5', 'El día cuatro llegó la tormenta. Truenos, lluvia, y se fue la luz del todo.'),
  ('neutro;obj:linterna', 'Solo tenían una linterna. Así que se acabaron los territorios.'),
  ('neutro;obj:celu', 'Tu celular se murió del todo. Ahora sí, ni un tres por ciento de esperanza.'),
  ('biblio;nite;X=sonrojado@0.3;S=sonrojado@0.7', 'Se sentaron en la biblioteca, cada uno con su manta, a un metro de distancia. Un metro exacto. Lo mediste.'),
  ('biblio;nite;S=normal@0.5;cu', 'Y por primera vez hablaron de verdad. De su perro. De que le da miedo hablar en público. De que su comida favorita es la arepa con queso.'),
  ('biblio;nite;S=sorprendido@0.5;cu;sh', 'Un trueno sonó tan fuerte que ella te agarró la mano. Y no la soltó en un buen rato.'),
  ('biblio;nite;X=sonrojado@0.5;cu;th:no lo digas…', 'Tú casi le dices que te gusta. Casi. Pero solo dijiste: a mí también me gusta la arepa.'),
], chip=DIA(4))
# 7 DÍA 5: LA LLAVE
esc('narr', [
  ('neutro;dia:5', 'Día cinco.'),
  ('enfermeria;nite;S=normal@0.65;X=sorprendido@0.3;sh', 'Fuiste a llevarle su tercio de galleta. Y viste algo brillar en su bolsillo.'),
  ('conserje;nite;X=sorprendido@0.5;cu;kw:FALTA UNA', 'Corriste al cuarto del conserje. En el tablero ya no había catorce llaves. Había trece.'),
  ('pasillo;nite;X=pensando@0.5;cu;th:¿desde el día dos?', 'Hiciste memoria. El día dos. El tablero. Sofía mirándolo un rato largo. No eran las escobas.'),
  ('neutro;obj:abierta', 'Bajaste a la puerta del gimnasio. Probaste la llave que le faltaba al tablero. Clic. Se abrió.'),
  ('gimnasio;X=enojado@0.5;cu', 'La salida estaba abierta desde el día dos.'),
], chip=DIA(5))
# 8 LA VERDAD
esc('narr', [
  ('enfermeria;S=preocupado@0.5;cu', 'Volviste y le preguntaste por qué. Ella se puso roja hasta las orejas.'),
  ('enfermeria;S=sonrojado@0.5;cu;kw:¿POR QUÉ?', 'Porque en tres años nunca me habías hablado más de cinco minutos. Y aquí hablamos días enteros.'),
  ('enfermeria;S=llorando@0.5;cu', 'Pensé que si salíamos, el lunes todo volvía a ser normal. Tú en tu puesto. Yo en el mío. Y ni un hola.'),
  ('enfermeria;X=sorprendido@0.5;cu;th:¿tres años?', 'Tres años. Y tú creías que ella ni sabía tu nombre.'),
  ('neutro;nota:Perdón por la llave.|No quería que se acabara.|— Sofía', 'Te dio una nota que había escrito el día dos y nunca se atrevió a entregarte.'),
  ('enfermeria;X=sonrojado@0.3;S=sonrojado@0.7;fx:brillo', 'Y ahí, con una linterna y media galleta, por fin lo dijiste. Me gustas. Desde primero.'),
  ('enfermeria;S=riendo@0.5;cu;fx:brillo', 'Ella se rió con los ojos cerrados. Ya lo sé, dijo. Roncas mi nombre.'),
], chip=DIA(5))
# 9 CIERRE
esc('narr', [
  ('entrada;X=riendo@0.3;S=riendo@0.7;gente', 'Salieron por la puerta del gimnasio, directo a la panadería más cercana.'),
  ('cocina;M=enojado@0.62;X=preocupado@0.3', 'Tu mamá te abrazó y te castigó en la misma frase. Un mes sin celular. Valió totalmente la pena.'),
  ('pasillo;MT=sorprendido@0.5;cu;gente', 'Mateo se enteró y casi se desmaya. ¿Siete días? ¿Con Sofía? ¿Y te comiste mi yogur de la nevera?'),
  ('salon;S=riendo@0.68;X=sonrojado@0.32;gente', 'Y el lunes, en clase, Sofía ya no se sentó en primera fila. Se sentó al lado tuyo.'),
  ('neutro;X=pensando@0.5;ui:¿QUÉ HARÍAS TÚ?', 'Y tú, si te quedaras encerrado siete días con tu crush, ¿usarías la llave… o te quedarías? Te leo en los comentarios.'),
])
json.dump(E, open(__file__.replace('guion.py', 'escenas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(E), 'escenas', sum(len(e['planos']) for e in E), 'planos', sum(len(e['texto'].split()) for e in E), 'palabras')
