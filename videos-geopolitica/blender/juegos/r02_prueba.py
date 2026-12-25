"""r02 "POR QUÉ NO HICE LA TAREA": 3 fotogramas de prueba. Uso: python r02_prueba.py N salida.png [spp] [esc%]"""
import sys, time; from roblox import *
N, OUT = int(sys.argv[1]), sys.argv[2]; SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 48; ESC = int(sys.argv[4]) if len(sys.argv) > 4 else 50
nueva(spp=SPP, esc=ESC); MAD = madera(); BL = mat('blanco', '#F2F2EF', rug=.45); PAPEL = mat('papel', '#F7F4EA', rug=.9)
def logo():
    im = Image.new('RGB', (256, 256), hx('#D8452F')); d = ImageDraw.Draw(im); [d.ellipse(c, fill='#FFFDF5') for c in ([40, 60, 170, 200], [90, 44, 214, 170], [84, 100, 200, 222])]; d.ellipse([92, 92, 166, 166], fill='#FFC530'); d.ellipse([106, 102, 126, 120], fill='#FFE9A8'); return mat('logo', img=imagen('logo', np.asarray(im)), pixel=False, rug=.85)
LEO = dict(piel='#D9A06C', pelo=['#1C1412', '#2A1D18', '#3A2820'], camisa=tela('buzo', '#D8452F'), pant=tela('jean', '#34466B', (60, 180)), zap=mat('zap', '#F0C23C', rug=.6), capucha=True, logo=logo(), sem=4)
def cartel():
    im = Image.new('RGB', (420, 560), hx('#2D2350')); d = ImageDraw.Draw(im); r = random.Random(2)
    [d.ellipse([x, y, x + 4, y + 4], fill='#FFF6D0') for x, y in ((r.randrange(420), r.randrange(560)) for _ in range(70))]
    d.ellipse([-80, 400, 500, 800], fill='#C96F4A'); d.ellipse([60, 450, 130, 480], fill='#A85636'); d.ellipse([270, 480, 370, 520], fill='#A85636')   # un pollo astronauta muy serio
    d.rounded_rectangle([130, 300, 290, 450], 50, fill='#E9ECF2'); d.rectangle([170, 440, 185, 480], fill='#F0A030'); d.rectangle([235, 440, 250, 480], fill='#F0A030'); d.ellipse([90, 110, 330, 340], fill='#DDE6F2'); d.ellipse([112, 132, 308, 318], fill='#23405E'); d.ellipse([140, 150, 280, 312], fill='#FFFFFF'); d.polygon([(190, 236), (232, 236), (211, 272)], fill='#F0A030'); [d.ellipse([x, 200, x + 26, 230], fill='#141414') for x in (166, 228)]; d.line([160, 192, 198, 202], fill='#141414', width=7); d.line([262, 192, 222, 202], fill='#141414', width=7); d.polygon([(190, 156), (200, 128), (212, 152), (224, 126), (232, 158)], fill='#D8372E')
    return mat('cartel', img=imagen('cartel', np.asarray(im)), pixel=False, rug=.5)
def cuarto():
    objeto('piso', [(-3, -4, 0), (3, -4, 0), (3, 2.2, 0), (-3, 2.2, 0)], [(0, 1, 2, 3)], [(0, 0), (5, 0), (5, 5), (0, 5)], mats=[alfombra()]); Q = mat('pared', '#A9DBEE', rug=.9, esp=.1, bump=90)
    caja('w', (6, .1, 3), (0, 2.25, 1.5), Q); [caja('w', (.1, 6.2, 3), (s * 3.05, -.9, 1.5), Q) for s in (-1, 1)]; caja('t', (6, 6.2, .1), (0, -.9, 3.0), mat('techo', '#A9A8A4', rug=1)) if N != 2 else 0; caja('z', (6, .04, .14), (0, 2.18, .07), MAD, bisel=.01)
def silla(p, rz):
    M = Matrix.Translation(p) @ Matrix.Rotation(math.radians(rz), 4, 'Z')
    for a, c in [((.5, .5, .06), (0, 0, .5))] + [((.06, .06, .5), (x, y, .25)) for x in (-.2, .2) for y in (-.2, .2)] + [((.06, .06, .62), (x, .22, .82)) for x in (-.2, .2)] + [((.42, .04, .1), (0, .22, z)) for z in (.8, 1.0)]: o = caja('s', a, (0, 0, 0), MAD, bisel=.012); o.matrix_world = M @ Matrix.Translation(c)
def escritorio(x, y):
    caja('e', (1.5, .7, .07), (x, y, .84), MAD, bisel=.012); [caja('e', (.09, .09, .82), (x + s * .68, y + t * .28, .41), MAD, bisel=.012) for s in (-1, 1) for t in (-1, 1)]; caja('e', (.45, .6, .5), (x + .42, y, .56), MAD, bisel=.01)
    for i in range(6): o = caja('h', (.24, .32, .012), (x - .3 + i * .012, y - .05, .885 + i * .013), PAPEL); o.rotation_euler.z = .1 + i * .06
    for i, c in enumerate(('#3E7CB8', '#E2B33C', '#4E9A57')): o = caja('l', (.34, .24, .055), (x + .4, y + .1, .905 + i * .057), mat('l' + c, c, rug=.6), bisel=.008); o.rotation_euler.z = i * .15
    caja('lamp', (.2, .2, .03), (x - .6, y + .2, .89), mat('lam', '#E8E8E4', rug=.3), bisel=.01); caja('lamp', (.03, .03, .42), (x - .6, y + .2, 1.1), mat('lam', '')); giro('pant', [(.17, 0), (.1, .19), (.001, .19)], mat('pantalla', '#FFE7B0', emis='#FFD98A', fuerza=1.3)).location = (x - .6, y + .2, 1.26)
def patineta(M, k=1):
    t = tela('lija', '#2B2B2E'); o = caja('pt', (.27 * k, .78 * k, .035 * k), (0, 0, 0), mat('tab', '#35B6A6', rug=.3, capa=.4), bisel=.015 * k); o.matrix_world = M @ Matrix.Translation((0, 0, .13 * k)); o = caja('pl', (.25 * k, .76 * k, .006 * k), (0, 0, 0), t, bisel=.002); o.matrix_world = M @ Matrix.Translation((0, 0, .151 * k))
    for s in (-1, 1): o = caja('pp', (.265 * k, .2 * k, .034 * k), (0, 0, 0), mat('tab', ''), bisel=.015 * k); o.matrix_world = M @ Matrix.Translation((0, s * .46 * k, .165 * k)) @ Matrix.Rotation(s * .42, 4, 'X')
    for s in (-1, 1):
        o = caja('eje', (.2 * k, .04 * k, .05 * k), (0, 0, 0), mat('acero', '#AEB4BC', rug=.25, metal=.9), bisel=.01 * k); o.matrix_world = M @ Matrix.Translation((0, s * .25 * k, .085 * k))
        for t2 in (-1, 1): o = giro('ru', [(.001, -.025 * k), (.045 * k, -.025 * k), (.055 * k, -.014 * k), (.055 * k, .014 * k), (.045 * k, .025 * k), (.02 * k, .025 * k), (.001, .018 * k)], mat('rueda', '#FFD23E', rug=.35), 32); o.matrix_world = M @ Matrix.Translation((t2 * .115 * k, s * .25 * k, .055 * k)) @ Matrix.Rotation(math.pi / 2, 4, 'Y')
if N == 1:   # se levanta por un lápiz y pisa la patineta
    cuarto(); escritorio(-.95, 1.7); silla((-.72, .72, 0), 200); o = plano('car', .78, 1.04, cartel(), Matrix.Translation((-.52, 2.19, 1.98))); caja('cm', (.8, .01, 1.06), (-.52, 2.196, 1.98), PAPEL)
    avatar(LEO, (.42, .72, .14), (0, -8, -10), e='susto', tronco=(8, 0, 0), manoD=(1.9, -1.75, 3.45), manoI=(-2.0, -1.7, 3.0), pieD=(1.0, -1.1, .9), pieI=(-.5, .2, .3), cabeza=(2, 0, 0))
    patineta(Matrix.Translation((-.12, -1.1, .0)) @ Matrix.Rotation(math.radians(58), 4, 'Z') @ Matrix.Rotation(math.radians(0), 4, 'X'), 1.0); r = random.Random(5)
    for i in range(7): o = caja('hoja', (.2, .27, .003), (r.choice((-1, 1)) * r.uniform(.45, .85), r.uniform(.9, 1.7), r.uniform(.7, 2.1)), PAPEL); o.rotation_euler = [r.uniform(-1.2, 1.2) for _ in range(3)]
    area((-1.4, -2.0, 2.85), (.1, .6, .8), 1.4, 170, '#FFF6EA'); area((1.8, 1, 2.9), (0, 1, .5), 1.2, 55, '#FFF6EA'); mundo('#DDEBF5', .8); camara((-.06, -3.0, .78), (.12, .5, 1.02), 32, 7, (.3, .5, 1))
if N == 2:   # cae en el puf; el mando le aterriza en las manos (vista desde arriba)
    cuarto(); P = tela('puf', '#4C6FB8', manchas=10); o = giro('puf', [(.001, .0), (.72, .0), (.92, .16), (.95, .34), (.82, .5), (.52, .5), (.3, .4), (.001, .37)], P, 64); o.location = (0, -.42, .02); x = o.modifiers.new('s', 'SUBSURF'); x.render_levels = 1; q = bpy.data.textures.new('n', 'CLOUDS'); q.noise_scale = .42; y = o.modifiers.new('d', 'DISPLACE'); y.texture = q; y.strength = .16
    avatar(LEO, (0, -1.12, .5), (-68, 0, 0), e='feliz', manoD=(.62, -1.35, 2.75), manoI=(-.62, -1.35, 2.75), pieD=(.85, -.7, .35), pieI=(-.85, -.7, .35), cabeza=(24, 0, 0), dedos=1.2)
    M = Matrix.Translation((0, -.47, 1.28)) @ Matrix.Rotation(math.radians(14), 4, 'X') @ Matrix.Scale(1.15, 4); W = mat('mando', '#F5F5F3', rug=.3)
    for a, c in (((.36, .17, .07), (0, 0, 0)), ((.1, .2, .075), (-.15, -.07, -.004)), ((.1, .2, .075), (.15, -.07, -.004))): o = caja('ma', a, (0, 0, 0), W, bisel=.034, seg=5); o.matrix_world = M @ Matrix.Translation(c)
    for c, k, z in ((-.07, '#2A2A2E', .025), (.07, '#2A2A2E', .025)): o = giro('st', [(.026, .03), (.026, .05), (.02, .055), (.001, .052)], mat('st', k, rug=.5), 24); o.matrix_world = M @ Matrix.Translation((c, -.03, 0))
    for (x, y), k in zip(((.13, .055), (.155, .03), (.105, .03), (.13, .005)), ('#F2C230', '#E0453A', '#3E7CD8', '#46B05A')): o = giro('bt', [(.012, .03), (.012, .042), (.001, .043)], mat('bt' + k, k, rug=.3), 16); o.matrix_world = M @ Matrix.Translation((x, y, 0))
    for a, k in (((.05, .017, .012), 1), ((.017, .05, .012), 2)): o = caja('cr', a, (0, 0, 0), mat('st', '')); o.matrix_world = M @ Matrix.Translation((-.13, .03, .037))
    r = random.Random(9)
    for i in range(6): o = caja('hoja', (.22, .3, .004), (r.choice((-1, 1)) * r.uniform(.72, .95), r.uniform(-.9, .9), .03 + (.5 if i == 9 else 0)), PAPEL); o.rotation_euler = (0, 0, r.uniform(0, 3))
    area((-1.2, 1.4, 2.9), (0, 0, .4), 1.2, 90, '#FFF1DC'); l = area((0, -2.6, 1.0), (0, 0, .7), 1.4, 42, '#6FA8FF'); mundo('#B9CFF0', .4); camara((0, -.95, 3.42), (0, .02, .5), 33, 8, (0, 0, 1))
if N == 3:   # detalle: la bola del mundo gira tras el golpe y va a empujar el control
    cuarto(); [caja('rep', a, c, MAD, bisel=.01) for a, c in (((2.4, .6, .07), (.3, 1.75, .8)), ((2.4, .5, .06), (.9, 1.95, 1.75)), ((.07, .5, 1.9), (.36 - .62, 1.95, 1.7)), ((2.4, .04, 1.9), (.95, 2.17, 1.7)))]
    n = 1024; r = np.random.default_rng(12); g = sum(np.asarray(Image.fromarray(r.integers(0, 255, (s, 2 * s), dtype=np.uint8)).resize((n, n // 2), Image.LANCZOS), float) / 255 * w for s, w in ((4, .42), (9, .3), (22, .2), (64, .1))); a = np.where((g > .55)[..., None], np.array(hx('#5FA84F')), np.array(hx('#2F86C9'))).astype(float); a[(g > .53) & (g <= .55)] = hx('#E9DDAE'); a[(g > .66)] = hx('#C9A45A'); a[::64] = a[::64] * .8 + 40; a[:, ::85] = a[:, ::85] * .8 + 40; a[:26] = a[-26:] = 240
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=.36, location=(-.02, 1.38, 1.42)); o = bpy.context.object; [setattr(p, 'use_smooth', True) for p in o.data.polygons]; o.data.materials.append(mat('globo', img=imagen('globo', np.clip(a, 0, 255).astype(np.uint8)), pixel=False, rug=.25, capa=.5)); o.rotation_euler = (.2, .4, 1.9); o.keyframe_insert('rotation_euler', frame=0); o.rotation_euler.z = 2.35; o.keyframe_insert('rotation_euler', frame=2); bpy.context.scene.frame_set(1); bpy.context.scene.render.use_motion_blur = True; bpy.context.scene.render.motion_blur_shutter = .5
    A = mat('laton', '#D9A441', rug=.22, metal=1); bpy.ops.mesh.primitive_torus_add(major_radius=.42, minor_radius=.018, major_segments=64, location=(-.02, 1.38, 1.42), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(A); [setattr(p, 'use_smooth', True) for p in bpy.context.object.data.polygons]; q = giro('pie', [(.001, .84), (.2, .84), (.2, .87), (.05, .9), (.028, .94), (.028, 1.0), (.001, 1.0)], A); q.location = (-.02, 1.38, 0)
    K = mat('ctrl', '#26272B', rug=.4); o = caja('ct', (.13, .4, .05), (.36, 1.3, .86), K, bisel=.015); o.rotation_euler.z = -.5; M = o.matrix_basis.copy(); [None for _ in ()]
    for i in range(3):
        for j in range(5): b = caja('bb', (.022, .026, .012), (0, 0, 0), mat('bot%d' % (j == 0), '#E0453A' if j == 0 else '#D9DBDF', rug=.5), bisel=.004); b.matrix_world = Matrix.Translation((.36, 1.3, .86)) @ Matrix.Rotation(-.5, 4, 'Z') @ Matrix.Translation(((i - 1) * .034, .15 - j * .05, .028))
    [caja('li', (.07, .3, h), (.42 + i * .085, 1.95, 1.78 + h / 2), mat('li' + c, c, rug=.6), bisel=.008) for i, (h, c) in enumerate(((.42, '#C9473A'), (.48, '#3E7CB8'), (.38, '#E2B33C'), (.45, '#4E9A57')))]
    area((-1.6, -.9, 2.8), (0, 1.4, 1.3), 1.0, 120, '#FFF6EA'); mundo('#DDEBF5', .85); camara((-.12, -.32, 1.28), (.03, 1.4, 1.31), 36, 5, (0, 1.1, 1.4))
t = time.time(); render(OUT); print('RENDER', round(time.time() - t, 1), 's')
im = Image.open(OUT).convert('RGB'); w, h = im.size   # título fijo, como en la referencia
from PIL import ImageFont; import io
from fontTools.ttLib import TTFont
F = f'{TMP}/lilita.ttf'; ft = TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../remotion/public/fonts/lilita400.woff2')); ft.flavor = None; ft.save(F)
d = ImageDraw.Draw(im); d.text((w / 2, h * .108), 'POR QUÉ NO HICE LA TAREA', font=ImageFont.truetype(F, int(w * .072)), fill='white', stroke_width=max(2, int(w * .0085)), stroke_fill='black', anchor='mm'); im.save(OUT)
