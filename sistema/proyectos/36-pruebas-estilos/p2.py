"""Prueba 2 = estilo del video 2 (vertical: corchetes, etiqueta con flecha, titulares marcados, Times cursiva + negrita + azul). Original: 0-10 s."""
from est import *
from PIL import ImageOps
D = Doc(1080, 1920, 10.0); T, N = 'times', 'bold'; V = 9 / 16
i_ = lambda w, t, c=BL: (w, t, T, c); b_ = lambda w, t, c=BL: (w, t, N, c)
def sub(pal, t1, y, tam=52, **k): D.crece(pal, t1, tam, .5, y, recentra=False, **{'sombra': .45, 'entra': .16, 'tr': -.012, **k})
def ss(w, h, f, n):
    """Dibujo a mano (flecha, corchetes) con supermuestreo."""
    out = f'{TMP}/d_{n}.png'; q = 4; m = Image.new('RGBA', (w * q, h * q), (0, 0, 0, 0)); f(ImageDraw.Draw(m), q); m.resize((w * 2, h * 2), Image.LANCZOS).save(out); return out
def _cor(d, q):
    L, g = 62, 7
    for x, y, sx, sy in ((0, 0, 1, 1), (300, 0, -1, 1), (0, 300, 1, -1), (300, 300, -1, -1)):
        for w, h in ((L, g), (g, L)): d.rectangle([q * min(x, x + sx * w), q * min(y, y + sy * h), q * max(x, x + sx * w), q * max(y, y + sy * h)], fill=BL)
def _fle(d, q, inv=False):
    P = [(q * (10 + 118 * (1 - (1 - u) ** 2) ), q * (150 - 128 * u ** 1.7)) for u in np.linspace(0, 1, 60)]
    d.line(P, fill=BL, width=8 * q, joint='curve'); x, y = P[-1]; d.line([(x - 30 * q, y + 26 * q), (x, y), (x + 17 * q, y + 36 * q)], fill=BL, width=8 * q, joint='curve')
COR, FLE = ss(300, 300, _cor, 'cor'), ss(160, 165, _fle, 'fle')
mano = lambda s, w, x, y, d0, **k: {'tipo': 'imagen', 'src': s, 'ancho': w / 1080, 'x': x, 'y': y, 'd0': d0, 'opacidad': [[0, 0, 'lin'], [.08, 1]], **k}
Q = '171044'; cl = lambda c, ini, fx=.5, fy=.5, a=1.0, b=1.06, d=1.0, **k: vid(c, ini, x=fx, y=fy, **{**zoom(d, a, b), **k})
# 1. protagonista, la cámara se acerca de golpe; corchetes al rostro; nombre con flecha
D.plano(0, .7, [cl(Q, 1.3, escala=[[0, 1.0, 'lin'], [.18, 1.03, 'ease'], [.42, 1.14, 'out'], [.7, 1.17]], fy=.5, brillo=.86),
      mano(COR, 640, .58, .315, .34, escala=[[0, 1.35, 'out'], [.15, 1]]), mano(FLE, 125, .76, .60, .42)])
sub([b_('Nadie', 0), b_('va a venir', .34)], .7, .645, 52)
# 2. blanco: tarjeta y frases con marcador
D.plano(.7, 2.02, [{'tipo': 'imagen', 'src': rec('foto/3511342.jpg', 1.7, .5, .5, .95, 640), 'ancho': .80, 'x': .5, 'y': .5, 'escala': [[0, .9, 'out'], [.3, 1, 'lin'], [1.3, 1.03]], 'opacidad': [[0, .2, 'lin'], [.1, 1]], 'sombra': {'blur': 30, 'opacidad': .3, 'dy': 16}}], fondo=(255, 255, 255))
AM = [250, 248, 150]
def titular(segs, tam, x, y, t):
    """segs [(texto, fuente, marcado)]; el marcador amarillo se pinta de izquierda a derecha."""
    W = [ancho(s, f, tam, -.01) for s, f, _ in segs]; x0 = x * 1080 - sum(W) / 2
    for (s, f, m), w in zip(segs, W):
        if m: D.C.append({'tipo': 'color', 'rgb': AM, 'w': (w + 10) / 1080, 'h': tam * 1.15 / 1920, 'x': (x0 - 5) / 1080, 'y': y, 'ancla': [0, .5], 'ex': [[0, .001, 'ease'], [.3, 1]], 't0': t + .08, 't1': 2.02, 'z': 300})
        x0 += w
    D.linea([(s, f, NG) for s, f, _ in segs], tam, t, 2.02, x, y, tr=-.01, z=310, entra=.12)
titular([('«Alguien me va a ', 'lora', 0), ('dar la oportunidad', 'lora', 1), ('»', 'lora', 0)], 42, .5, .195, 1.02)
titular([('«', 'gara', 0), ('Cuando tenga tiempo', 'gara', 1), (', empiezo»', 'gara', 0)], 52, .5, .25, 1.12)
titular([('«Mañana ', 'bold', 0), ('sí arranco', 'bold', 1), ('»', 'bold', 0)], 44, .5, .305, 1.22)
titular([('«Estoy esperando ', 'gara', 0), ('el momento perfecto', 'gara', 1), ('»', 'gara', 0)], 50, .5, .66, 1.34)
sub([i_('a', .72, NG), b_('salvarte.', .86, NG)], 1.44, .735, 54, sombra=None); sub([i_('Y si yo', 1.5, NG)], 2.02, .735, 54, sombra=None)
# 3. la foto crece hasta llenar la pantalla y cambia el fondo detrás de la persona
fr = cuadro(Q, 2.0); S0 = silueta(fr, 'prot'); f1 = rec(fr, V, .5, .5, 1.0, 1920)
D.plano(2.02, 2.72, [im(f1, escala=[[0, .52, 'lin'], [.14, .66, 'ease'], [.5, 1.0, 'lin'], [.7, 1.01]], opacidad=[[0, 0, 'lin'], [.12, 1]])], fondo=(255, 255, 255))
D.C.append({**mano(png([('tuviera', N, NG)], 54)[0], png([('tuviera', N, NG)], 54)[1], .5, .74, 0), 't0': 2.02, 't1': 2.26, 'z': 500}); D.C[-1].pop('d0')
sub([i_('que', 2.3), b_('empezar', 2.38)], 2.72, .62, 54)
pf = im(rec(S0, V, .5, .5, 1.0, 1920, 'png'), **zoom(.7, 1.01, 1.03))
D.plano(2.72, 3.4, [im(rec('foto/9593234.jpg', V, .5, .5, .9, 1920), **zoom(.7, 1.0, 1.08)), pf]); sub([i_('de', 2.66), b_('cero hoy,', 2.8)], 3.4, .62, 54)
# 4. dos planos generales a pantalla completa, azul en la clave
D.plano(3.4, 4.2, [cl('337459', 1, .5, .5, 1.0, 1.05)]); sub([i_('haría', 3.44), b_('esto.', 3.66, AZ)], 4.2, .5, 54)
D.plano(4.2, 4.95, [cl('36510v', 2, .5, .5, 1.0, 1.05)]); sub([i_('La', 4.22), b_('mayoría', 4.42)], 4.95, .5, 54)
# 5. persona sentada con cartel negro que se escribe y flecha; después, media pantalla
sen = rec('foto/7017231.jpg', V, .5, .5, 1.0, 1920)
def cartel(t0, t1, y):
    """Cartel negro de dos líneas que se escribe letra a letra."""
    A = 'El lunes'; B = 'empiezo'; n = len(A + B); paso = .02
    for k in range(1, n + 1):
        a = t0 + (k - 1) * paso; b = t0 + k * paso if k < n else t1
        for j, s in enumerate((A[:k], B[:max(0, k - len(A))])):
            if s:
                w = ancho(s, N, 42, -.01) + 26
                D.C.append({'tipo': 'color', 'rgb': [8, 8, 8], 'w': w / 1080, 'h': 56 / 1920, 'x': .15, 'y': y + j * 54 / 1920, 'ancla': [0, .5], 't0': round(a, 4), 't1': round(b, 4), 'z': 400}); D.linea([(s, N, BL)], 42, a, b, .15 + 13 / 1080, y + j * 54 / 1920, 0, tr=-.01, z=410, entra=0)
D.plano(4.95, 5.35, [im(sen, **zoom(.4, 1.0, 1.02)), mano(FLE, 120, .335, .285, .2, rot=95)]); cartel(4.95, 5.35, .215)
D.plano(5.35, 5.66, [im(sen, y=.40, escala=1.02), mano(FLE, 120, .335, .185, 0, rot=95, opacidad=1), {'tipo': 'imagen', 'src': rec(cuadro('21222', 3), 9 / 8, .72, .5, 1.0, 1000), 'ancho': 1, 'alto': .5, 'x': .5, 'y': [[0, 1.0, 'out'], [.12, .75]]}]); 
D.linea([('El lunes', N, BL)], 42, 5.35, 5.66, .15 + 13 / 1080, .135, 0, tr=-.01, z=410, entra=0); D.linea([('empiezo', N, BL)], 42, 5.35, 5.66, .15 + 13 / 1080, .135 + 54 / 1920, 0, tr=-.01, z=410, entra=0)
for j, s in enumerate(('El lunes', 'empiezo')): D.C.append({'tipo': 'color', 'rgb': [8, 8, 8], 'w': (ancho(s, N, 42, -.01) + 26) / 1080, 'h': 56 / 1920, 'x': .15, 'y': .135 + j * 54 / 1920, 'ancla': [0, .5], 't0': 5.35, 't1': 5.66, 'z': 400})
sub([i_('hace', 4.95), b_('lo mismo.', 5.12)], 5.66, .55, 54)
# 6. plano claro, macro amarillo, protagonista de cerca, carretera
D.plano(5.66, 6.56, [cl('6387v', 1, .5, .5, 1.0, 1.06)]); sub([i_('Espera', 5.68, NG), b_('el lunes.', 6.03, NG)], 6.56, .5, 58, sombra=None)
am = f'{AQ}/clip/45457a.mp4'
if not os.path.exists(am): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '3', '-t', '2.5', '-i', f'{AQ}/clip/45457.mp4', '-vf', "format=gray,format=rgb24,eq=contrast=1.7:brightness=-0.08,format=rgb24,colorchannelmixer=rr=1:gg=.90:bb=.02,format=yuv420p", '-an', '-crf', '16', am], check=True)
D.plano(6.56, 7.62, [cl(am, 0, .5, .5, 1.25, 1.4)], fx=[{'tipo': 'golpe', 't': 0, 'n': 5}]); sub([i_('Espera', 6.59), b_('las ganas.', 6.93)], 7.62, .5, 54)
D.plano(7.62, 8.25, [cl(Q, 0.1, .5, .56, 1.12, 1.15, .6, brillo=.78)]); D.plano(8.25, 8.76, [cl(Q, 1.5, .44, .56, 1.42, 1.47, .6, brillo=.78)]); sub([i_('Espera', 7.66), i_('la', 7.94), b_('motivación.', 8.04, AZ)], 8.76, .715, 54)
D.plano(8.76, 10, [cl('230707', 9, .5, .5, 1.0, 1.08, 1.3)]); sub([i_('Y nunca', 8.82), b_('llega.', 9.22, AZ)], 10, .5, 54)
D.marca([(0, .7, 0), (.7, 2.3, 1), (2.3, 5.66, 0), (5.66, 6.56, 1), (6.56, 10, 0)], .125, 21)
D.C = [c for c in D.C if c['t1'] > c['t0'] + 1e-6]
D.sfx = [('aire', .1, .5), ('timbre', .36, .18), ('golpe', .7, .5), *[('roce', t, .3) for t in (1.02, 1.12, 1.22, 1.34)], ('aire', 2.05, .55), ('golpe', 2.72, .5), ('golpe', 3.4, .5), ('roce', 4.2, .45), ('golpe', 4.95, .4), *[('tecla', 4.95 + k * .056, .5) for k in range(7)],
         ('aire', 5.27, .45), ('golpe', 5.66, .45), ('aire', 6.48, .5), ('golpe', 7.62, .45), ('roce', 8.25, .4), ('golpe', 8.76, .55)]
D.guardar('p2', {'voz': {'file': f'{AQ}/voz10.wav'}, 'musica': {'file': f'{AQ}/musica/power.mp3', 'vol': .15, 'duck': .45, 'fade': .03, 'segs': [[0, 10, 20.0]]}})
