"""Cuadro fijo: la foto de primer grado (personajes propios). Uso: <python de blender> herramientas/muestra.py largos/cinco_mentiras/foto.py f.jpg --planos=0-0 --pct=70 --col=1; se recorta (0,22,1305,756) a foto.jpg"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'produccion', 'escenas'))
import cinco_mentiras as C, largo as G
from base import *
from largo import P_, actua
G.PL.clear()
def f(E,u,t,d):
    actua(E,'B',2.05,6.0,'risa',t=t,u=u,d=d,vuelta=8,cab=(0,0,8),br=dict(R='saluda')); actua(E,'M',2.52,5.85,'risa',t=t,u=u,d=d,cab=(0,0,-6)) ; actua(E,'X',3.0,6.0,'risa',t=t,u=u,d=d,vuelta=-8,cab=(0,0,-8),br=dict(L='saluda'))
C.P_('narrador1',-.15,'patio',f,((2.86,5.9,1.38),2.25,0,-1,60),quien='XBM',foco=3,va=0)
DUR=G.cierra(); ANCHO,ALTO=G.W,G.H; cuadro,acabado,prepara=C.cuadro,C.acabado,C.prepara; plano_dibujo=lambda t:False
