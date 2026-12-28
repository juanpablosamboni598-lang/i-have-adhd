"""Animatica 2D con las fichas (sin Blender ni voces). Uso: python pendientes/short_firma/hacer.py CARPETA_TEMPORAL"""
import sys, os, json, subprocess, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(AQUI + '/../..'); T = sys.argv[1]; os.makedirs(T, exist_ok=True)
W, H, FPS = 1080, 1920, 30
J = json.load(open(AQUI + '/guion.json'))['lineas']
NOMBRE = dict(bruno=('BRUNO', (255, 92, 120)), xeno=('XENO', (110, 225, 130)), sofia=('SOFÍA', (195, 160, 255)), mateo=('MATEO', (120, 205, 255)), mama=('MAMÁ', (255, 150, 200)), papel=('', (0, 0, 0)))
FUENTE = '/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf'
F = lambda s: ImageFont.truetype(FUENTE, s)
TINTA = (28, 20, 46)
SUBE = dict(bruno=280, mateo=250, mama=310, xeno=300, sofia=120)   # px para dejar la cara en la zona segura

def base(l):
    """Panel de la ficha llevado a 1080x1920: el dibujo abajo, la pared se estira arriba."""
    if l['q'] == 'papel':
        im = Image.new('RGB', (W, H), (217, 163, 95)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((190, 660, 890, 1420), 24, fill=(247, 241, 229), outline=TINTA, width=10)
        for i, s in enumerate(['YO ME QUEDO CON:', 'LIMPIAR', 'TODO EL', 'COLEGIO']):
            d.text((540, 750 + (0 if i == 0 else 60 + i * 115)), s, font=F(52 if i == 0 else 112), fill=TINTA, anchor='mm')
        d.line((300, 1320, 780, 1320), fill=TINTA, width=6); d.text((540, 1365), 'firma', font=F(40), fill=TINTA, anchor='mm')
        return np.array(im)
    hoja = Image.open(f"{R}/personajes/hojas/{l['q']}_caras.png").convert('RGB')
    x = 8 + 728 * l['cara']; p = np.array(hoja.crop((x, 8, x + 720, 908)))
    p = cv2.resize(p, (W, 1350), interpolation=cv2.INTER_LANCZOS4)
    im = np.concatenate([np.repeat(p[:1], H - 1350, 0), p])
    sube, esc, dx = SUBE[l['q']], (.86 if l['q'] in ('xeno', 'mama') else 1), 0
    if l['q'] == 'xeno': dx = (-55, 20, -70, 35)[l['cara']]
    M = np.float32([[esc, 0, 540 * (1 - esc) + dx], [0, esc, H * (1 - esc) - sube]])
    im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    return pupitre(im)

def pupitre(im):
    """Primer plano propio: un pupitre tapa el borde de abajo del panel."""
    d = Image.fromarray(im); g = ImageDraw.Draw(d)
    g.rectangle((-20, 1610, W + 20, H + 20), fill=(150, 92, 76), outline=TINTA, width=12)
    g.rectangle((0, 1622, W, 1668), fill=(188, 122, 88)); g.line((0, 1674, W, 1674), fill=TINTA, width=6)
    return np.array(d)

def rotulo(l):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); nom, col = NOMBRE[l['q']]
    if l['q'] == 'papel': return np.array(im)
    pal, filas = l['t'].upper().split(), ['']
    for w in pal:
        s = (filas[-1] + ' ' + w).strip()
        if d.textlength(s, font=F(70)) > 780 and filas[-1]: filas.append(w)
        else: filas[-1] = s
    d.text((540, 288), nom, font=F(52), fill=col, anchor='mm', stroke_width=8, stroke_fill=TINTA)
    for i, s in enumerate(filas): d.text((540, 370 + i * 84), s, font=F(70), fill='white', anchor='mm', stroke_width=11, stroke_fill=TINTA)
    return np.array(im)

def sobre(f, o, esc):
    M = cv2.getRotationMatrix2D((540, 370), 0, esc); o = cv2.warpAffine(o, M, (W, H))
    a = o[..., 3:].astype(np.uint16)
    return ((o[..., :3] * a + f * (255 - a)) // 255).astype(np.uint8)

v = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', T + '/mudo.mp4'], stdin=subprocess.PIPE)
t0, inicios = 0.0, []
for n, l in enumerate(J):
    b, o, N = base(l), rotulo(l), round(l['d'] * FPS); inicios.append(t0); t0 += N / FPS
    for k in range(N):
        t = k / FPS; z = 1 + .04 * min(t, l['d'] - .25)              # camara que se acerca y para antes del corte
        golpe = max(0, 1 - k / 6); z += .06 * golpe ** 2
        dy = 4 * math.sin(2 * math.pi * t / 2.4)                      # respiracion
        dx = 10 * golpe * math.sin(k * 2.6) if l['id'] in ('2', '12') else 0
        M = cv2.getRotationMatrix2D((540, 960), 0, z); M[0, 2] += dx; M[1, 2] += dy
        f = cv2.warpAffine(b, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        f = sobre(f, o, 1 + .08 * max(0, 1 - k / 5))
        if l['id'] == '12' and k < 8: f = cv2.addWeighted(f, k / 8, np.full_like(f, 255), 1 - k / 8, 0)
        v.stdin.write(f.tobytes())
v.stdin.close(); v.wait()

subprocess.run([sys.executable, R + '/sonido/efectos.py', T + '/ef'], check=True, stdout=subprocess.DEVNULL)
import soundfile as sf
SR = 48000; mel = np.zeros(int(4.8 * SR))                              # melodia propia en re menor
sys.path.insert(0, R + '/sonido'); from efectos import nota
for i, hz in enumerate([293.7, 349.2, 440, 349.2, 329.6, 440, 523.3, 440]):
    x = nota(hz, 1.0); a = int(i * .6 * SR); b = min(len(mel), a + len(x)); mel[a:b] += x[:b - a] * .3
sf.write(T + '/ef/melodia.wav', mel, SR)
ef = lambda i, nom, niv='leve', s=0.0: dict(f=f'ef/{nom}.wav', t=round(inicios[i] + s + .03, 2), nivel=niv)
plan = dict(dur=round(t0, 2), voz=[],
    efectos=[ef(0, 'golpe', 'medio'), ef(1, 'clic'), ef(2, 'whoosh'), ef(3, 'clic'), ef(4, 'whoosh'), ef(5, 'golpe'), ef(6, 'nota'), ef(7, 'golpe'), ef(8, 'clic'), ef(9, 'nota'), ef(10, 'golpe', 'medio'), ef(11, 'cristal', 'medio'), ef(13, 'nota'), ef(14, 'golpe')],
    musica=[dict(f='ef/melodia.wav', t=0, hasta=round(t0, 2))], silencios=[[round(inicios[10] - .6, 2), round(inicios[10], 2)]])
# Sin voces: la mezcla se baja 10 dB al unir, para que efectos y musica queden bajos
json.dump(plan, open(T + '/plan.json', 'w'))
subprocess.run([sys.executable, R + '/sonido/mezclar.py', T + '/plan.json', T + '/mezcla.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', T + '/mudo.mp4', '-i', T + '/mezcla.wav', '-c:v', 'copy', '-af', 'volume=-10dB', '-c:a', 'aac', '-b:a', '160k', '-shortest', T + '/short_firma.mp4'], check=True)
print('dur', t0)
