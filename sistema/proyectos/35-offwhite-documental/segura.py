"""Zona segura: x 8-84 %, y 12-76 % para todo texto (escala máxima incluida)."""
import json,sys,os
sys.path.insert(0,'/home/user/tiktok-marcas/engine/motor');import capas as CP
from PIL import ImageFont
n=mal=0
def kv(v): return [k[1] for k in v] if isinstance(v,list) else [v]
def rec(C):
    global n,mal
    for c in C:
        if c['tipo']=='grupo': rec(c['capas'])
        if c['tipo']!='texto': continue
        n+=1; b=ImageFont.truetype(CP.FUENTES[c['fuente']],c['tam']).getbbox(c['texto'],anchor='ls')
        w,h=(b[2]-b[0])/2/1080,(b[3]-b[1])/2/1920; X,Y=kv(c['x']),kv(c['y'])
        if min(X)-w<.08 or max(X)+w>.84 or min(Y)-h<.12 or max(Y)+h>.76: mal+=1; print('FUERA',c['t0'],c['texto'],round(min(X)-w,3),round(max(X)+w,3),round(min(Y)-h,3),round(max(Y)+h,3))
rec(json.load(open('timeline.json'))['capas']); print(n,'textos,',mal,'fuera')
