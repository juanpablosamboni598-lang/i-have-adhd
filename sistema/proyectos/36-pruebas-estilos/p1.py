"""Prueba 1 = estilo del video 1 (texto letra a letra sobre blanco + pilas de fotos). Tramo del original: 15.0-25.0 s."""
from est import *
D = Doc(1920, 1080, 10.0); s = D
D.plano(0, 10, [], fondo=(255, 255, 255))
R, N = 'arial', 'arialb'
def teclea(segs, t0, tt, t1, tam=34, x=.5, y=.5, ali=.5):
    """segs [(texto, fuente)]: escribe letra a letra entre t0 y t0+tt; la línea centrada crece desde el centro."""
    full = ''.join(a for a, _ in segs); n = len(full); q = [round((t0 + tt * i / n) * 30) / 30 for i in range(n)] + [t1]
    for i in range(1, n + 1):
        a, b = q[i - 1], q[i] if i < n else t1
        if b - a < 1e-6 or full[i - 1] == ' ' and i < n: q[i] = a if full[i-1] == ' ' and i < n else q[i]; continue
        r = i; sg = []
        for tx, fu in segs:
            if r <= 0: break
            sg.append([tx[:r], fu, NG]); r -= len(tx)
        D.linea(sg, tam, a, b, x, y, ali, tr=-.03, entra=0)
    k = t0
    while k < t0 + tt: D.sfx.append(('tecla', round(k, 3), .22 + .10 * ((int(k * 97)) % 3) / 2)); k += .112
def pila(t0, t1, fotos, cada=.2):
    """fotos [(id, x, y, ancho, asp, fx, fy, h)]: caen una sobre otra, sin borde ni sombra, sin animación de entrada."""
    for i, (n, x, y, w, asp, fx, fy, h) in enumerate(fotos):
        t = t0 + i * cada
        D.C.append({'tipo': 'imagen', 'src': rec(f'foto/{n}.jpg', asp, fx, fy, h, 700), 'ancho': w * 1.2, 'x': x, 'y': y, 't0': round(t, 3), 't1': t1, 'z': 100 + i,
                    'escala': [[0, .96, 'out'], [.1, 1.0, 'lin'], [2, 1.012]]}); D.sfx.append(('papel', t, .16))
teclea([('cada domingo por la noche', R)], 0.05, 1.35, 1.6)
teclea([('alguien promete que ', R), ('MAÑANA.', N)], 1.62, 1.45, 3.4)
teclea([('y mañana encuentra a alguien ', R), ('DORMIDO.', N)], 3.42, 1.55, 5.35)
# pila 1: esperar
teclea([('nadie te va a despertar', R)], 5.4, .95, 7.4, 32.5, .5, .48, 0)
teclea([('para que empieces el lunes.', R)], 6.4, .75, 7.4, 32.5, .5, .545, 0)
pila(5.6, 7.4, [('5522892', .36, .40, .13, .75, .52, .45, .9), ('272675', .20, .36, .16, 1.35, .5, .45, .9), ('3511342', .13, .60, .17, 1.45, .5, .5, 1), ('1246277', .32, .68, .15, 1.2, .4, .6, .8), ('513529', .25, .50, .20, 1.0, .5, .5, 1)])
# pila 2: trabajo
teclea([('nadie va a hacer el trabajo', R)], 7.45, .8, 9.0, 32.5, .5, .48, 0)
teclea([('por ti.', R)], 8.28, .25, 9.0, 32.5, .5, .545, 0)
pila(7.55, 9.0, [('2343558', .16, .36, .16, 1.2, .4, .5, 1), ('1822459', .36, .34, .15, 1.0, .45, .5, .9), ('1514845', .15, .62, .17, 1.5, .55, .5, 1), ('62867', .34, .67, .16, 1.25, .5, .5, 1), ('2604149', .25, .50, .21, 1.05, .5, .5, 1)], .17)
teclea([('nadie va a venir a ', R), ('SALVARTE.', N)], 9.02, .75, 10.0)
D.marca([(0, 10, True)], .03)
open('mudo.txt', 'w').close(); subprocess.run('ffmpeg -v error -y -f lavfi -i anullsrc=r=44100:cl=mono -t 1 mudo.wav', shell=True)
D.guardar('p1', {'voz': {'file': f'{AQ}/mudo.wav'}, 'musica': {'file': f'{AQ}/musica/white3.mp3', 'vol': .5, 'duck': 0, 'fade': .1, 'segs': [[0, 10, 4.0]]}})

subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{AQ}/p1.wav', '-af', 'alimiter=level_in=1.5:limit=0.8:level=false,volume=-0.3dB', f'{AQ}/p1l.wav'], check=True); os.replace(f'{AQ}/p1l.wav', f'{AQ}/p1.wav')
