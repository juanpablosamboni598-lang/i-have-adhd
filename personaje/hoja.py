import sys, os, time; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motor'))
from muneco import *
OUT, ESC, MU = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); QUE = sys.argv[4].split(',')
s = escena(int(900*ESC), int(1200*ESC), MU, '#C9D8F4', .55); X = xeno()
fondo = mat('#8FA9DC', .9); bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(fondo); bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 9, 0), rotation=(pi/2, 0, 0)); bpy.context.object.data.materials.append(fondo)
luz('sol', 'SUN', (-4, -8, 5.6), (0, 0, 1), 3.0, '#FFE6C4', .2); luz('borde', 'AREA', (3.5, 3, 4.5), (0, 0, 2), 260, '#CFE0FF', 2.5); luz('relleno', 'AREA', (3.5, -8, 1.2), (0, 0, 2.2), 230, '#E6E8FF', 5)
cam = camara((0, -12, 2.3), (0, 0, 1.68), 105)
R = X.J['raiz']; quieto = dict(hombroI=(0, 5, 0), hombroD=(0, -5, 0))
T = dict(
 frente=lambda: (X.pose(**quieto), X.cara()),
 tres=lambda: (X.pose(raiz=(0, 0, 32), **quieto), X.cara(mira=(-.3, 0))),
 lado=lambda: (X.pose(raiz=(0, 0, 90), **quieto), X.cara()),
 espalda=lambda: (X.pose(raiz=(0, 0, 200), **quieto), X.cara()),
 saluda=lambda: (X.pose(raiz=(0, 0, 14), torso=(0, 3, 0), cabeza=(0, -7, 0), hombroD=(0, -118, 0), codoD=(0, -48, 0), hombroI=(-10, 8, 0), codoI=(-20, 0, 0)), X.cara(ojos='feliz', boca='risa', cejas='arriba')),
 susto=lambda: (X.pose(raiz=(0, 0, 0), torso=(4, 0, 0), cabeza=(4, 0, 0), hombroI=(-62, 14, 0), codoI=(-88, 0, 24), hombroD=(-62, -14, 0), codoD=(-88, 0, -24)), X.cara(ojos='chico', boca='grito', cejas='arriba')),
)
for q in QUE: t = time.time(); X.pose(**{k: (0, 0, 0) for k in X.J}); T[q](); foto(f'{OUT}/x_{q}.png'); print(q, round(time.time() - t, 1), flush=True)
