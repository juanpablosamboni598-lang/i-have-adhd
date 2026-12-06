"""Revisión antes de entregar (desde v42): marca tramos con personajes quietos o fondos vacíos.
Uso: python3 revisar42.py video.mp4 [informe.txt]
- Quieto: en ventanas de 1 s, compara cuadros cada 0,25 s en la franja central (donde están los personajes). Si casi no cambia nada, se marca.
- Fondo vacío: mide el detalle (bordes) en la mitad de arriba del cuadro, que es donde va el fondo. Si hay muy poco detalle, se marca.
Los planos de título y de notas a pantalla completa pueden salir marcados como vacíos: se revisan a mano."""
import sys, subprocess, numpy as np

src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else None
FPS, Wd, Hd = 4, 320, 180
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'fps={FPS},scale={Wd}:{Hd},format=gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, Hd, Wd).astype(np.float32)
centro = F[:, 30:150, 80:240]                                   # franja de los personajes (sin subtítulos ni chip)
mov = np.abs(np.diff(centro, axis=0)).mean(axis=(1, 2))         # cambio entre cuadros seguidos (0,25 s)
arriba = F[:, 10:90, :]
det = (np.abs(np.diff(arriba, axis=1)).mean(axis=(1, 2)) + np.abs(np.diff(arriba, axis=2)).mean(axis=(1, 2))) / 2

UMB_MOV, UMB_DET = 0.6, 2.2
quietos, vacios = [], []
for s in range(0, len(mov) - FPS + 1, FPS // 2):                # ventanas de 1 s, cada 0,5 s
    if mov[s:s + FPS].max() < UMB_MOV: quietos.append(s / FPS)
for s in range(0, len(det) - FPS + 1, FPS):
    if det[s:s + FPS].mean() < UMB_DET: vacios.append(s / FPS)

def tramos(ts, paso):
    r = []
    for t in ts:
        if r and t - r[-1][1] <= paso + 1e-6: r[-1][1] = t
        else: r.append([t, t])
    return [(a, b + 1) for a, b in r]
fmt = lambda s: f'{int(s // 60)}:{s % 60:04.1f}'
L = [f'{src}: {len(F) / FPS:.1f} s analizados',
     f'movimiento en la franja central: mediana {np.median(mov):.2f}, mínimo por segundo {min(mov[s:s + FPS].max() for s in range(0, len(mov) - FPS + 1, FPS)):.2f} (umbral {UMB_MOV})',
     f'detalle del fondo: mediana {np.median(det):.2f} (umbral {UMB_DET})',
     f'tramos con personajes quietos: {len(tramos(quietos, 0.5))} ' + ' '.join(f'[{fmt(a)}–{fmt(b)}]' for a, b in tramos(quietos, 0.5)),
     f'tramos con fondo vacío: {len(tramos(vacios, 1))} ' + ' '.join(f'[{fmt(a)}–{fmt(b)}]' for a, b in tramos(vacios, 1))]
print('\n'.join(L))
if out: open(out, 'w').write('\n'.join(L) + '\n')
