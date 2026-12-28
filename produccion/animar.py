"""Rinde una escena cuadro a cuadro, en varios procesos, y arma el mp4. Si se corta, la misma orden sigue donde iba.
Uso: python produccion/animar.py ESCENA.py SALIDA.mp4 [--pct=100] [--muestras=12] [--procesos=4] [--desde=s] [--hasta=s] [--audio=mezcla.wav] [--alto=1920] [--salto=1] [--de-nuevo]
--alto=1920 agranda el mp4 a ese alto (Lanczos): con --pct=67 el render tarda menos de la mitad.
--salto=3 rinde 1 de cada 3 cuadros (10 fps), para revisar todo el video rapido.
Borrador rapido: --pct=30 --muestras=4.  Los cuadros quedan en SALIDA_cuadros/ (borralos al cambiar la escena, o usa --de-nuevo)."""
import sys, os, subprocess, importlib.util, shutil, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 'personajes')]
a = [x for x in sys.argv[1:] if not x.startswith('--')]; o = dict((x[2:].split('=') + [''])[:2] for x in sys.argv[1:] if x.startswith('--'))
esc, sal = os.path.abspath(a[0]), os.path.abspath(a[1]); pct, ms, np_ = int(o.get('pct', 100)), int(o.get('muestras', 12)), int(o.get('procesos', os.cpu_count() or 4)); FPS = 30; SA = int(o.get('salto', 1)); D = sal[:-4] + '_cuadros'
def modulo(): s = importlib.util.spec_from_file_location('escena_', esc); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
if 'parte' in o:                                               # proceso hijo
    import bpy; from base import rinde
    m = modulo(); E = m.prepara(ms); bpy.context.scene.render.threads = max(1, (os.cpu_count() or 4) // np_); n0, n1 = int(o['n0']), int(o['n1'])
    for i in range(n0 + int(o['parte']) * SA, n1, np_ * SA):
        f = f'{D}/{i:05d}.png'
        if os.path.exists(f): continue
        if hasattr(m, 'plano_dibujo') and m.plano_dibujo(i / FPS):  # plano de tiza: no hay nada que rendir en 3D
            from PIL import Image; q = f[:-4] + '.tmp.png'; m.acabado(Image.new('RGBA', (m.ANCHO * pct // 100, m.ALTO * pct // 100)), None, i / FPS).save(q); os.replace(q, f); continue
        m.cuadro(E, i / FPS); q = f[:-4] + '.tmp.png'
        if not hasattr(m, 'acabado'): rinde(q, pct); os.replace(q, f); continue
        from PIL import Image                                  # dos capas: gente con transparencia y fondo con las sombras de la gente
        from base import Malla; F = set(map(id, E['fondo'])); C = []; R = bpy.context.scene.render
        for capa in ('gente', 'fondo'):
            for x in Malla.todas: x.o.visible_camera = (id(x) in F) == (capa == 'fondo')
            R.film_transparent = capa == 'gente'; bpy.context.scene.cycles.samples = ms if capa == 'gente' else max(3, ms // 2); g = f'{f[:-4]}.{capa}.tmp.png'; rinde(g, pct); C.append(Image.open(g).copy()); os.remove(g)
        m.acabado(C[0], C[1], i / FPS).save(q); os.replace(q, f)
    sys.exit()
if 'de-nuevo' in o: shutil.rmtree(D, ignore_errors=True)
os.makedirs(D, exist_ok=True); m = modulo(); n0, n1 = round(float(o.get('desde', 0)) * FPS), round(float(o.get('hasta', m.DUR)) * FPS); t = time.time()
H = [subprocess.Popen([sys.executable, __file__, esc, sal, f'--pct={pct}', f'--muestras={ms}', f'--procesos={np_}', f'--parte={k}', f'--salto={SA}', f'--n0={n0}', f'--n1={n1}'], stdout=subprocess.DEVNULL) for k in range(np_)]
if any([h.wait() for h in H]): sys.exit('Fallo un proceso: mira el error de arriba')
def lista():
    with open(f'{D}/lista.txt', 'w') as f: f.writelines(f"file '{D}/{i:05d}.png'\nduration {SA / FPS}\n" for i in range(n0, n1, SA))
    return f'{D}/lista.txt'
falta = [i for i in range(n0, n1, SA) if not os.path.exists(f'{D}/{i:05d}.png')]; assert not falta, falta
au = ['-i', o['audio'], '-c:a', 'aac', '-b:a', '192k', '-shortest'] if o.get('audio') else []
subprocess.run(['ffmpeg', '-v', 'error', '-y', *(['-framerate', str(FPS), '-start_number', str(n0), '-i', f'{D}/%05d.png'] if SA == 1 else ['-f', 'concat', '-safe', '0', '-i', lista()]), *au[:2], *(['-frames:v', str(n1 - n0)] if SA == 1 else ['-r', '30']), '-vf', f"scale={'-2:' + o['alto'] + ':flags=lanczos' if o.get('alto') else 'trunc(iw/2)*2:trunc(ih/2)*2'}:out_color_matrix=bt709:out_range=tv,format=yuv420p", '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', *au[2:], sal], check=True)
print(f'{sal}: {n1 - n0} cuadros en {time.time() - t:.0f} s')
