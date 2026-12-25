"""Mapas propios (Natural Earth, dominio público, vía world-atlas): mapa.py → tmp/mapa_{mundo,ruta,isla}.mp4 (1080x1920, 24 fps)."""
import json,math,subprocess,sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from concurrent.futures import ProcessPoolExecutor as P
W,H,FPS=1080,1920,24
AZ=(120,200,255);NG=(7,11,17);TI=(196,208,220)
def tierra(r):
    J=json.load(open(f'npm/package/land-{r}.json'));sx,sy=J['transform']['scale'];tx,ty=J['transform']['translate'];A=[]
    for a in J['arcs']: A.append(np.cumsum(np.array(a,float),0)*[sx,sy]+[tx,ty])
    R=[]
    def anillo(ix): return np.concatenate([A[i] if i>=0 else A[~i][::-1] for i in ix])
    for g in J['objects']['land']['geometries']:
        for pol in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]): R.append(anillo(pol[0]))
    return R
def proy(ll,c,k):
    """Ortográfica centrada en c (lon,lat); k = px por radio. Devuelve xy y visibilidad."""
    lo,la=np.radians(ll[:,0]-c[0]),np.radians(ll[:,1]);f=math.radians(c[1])
    x=np.cos(la)*np.sin(lo);y=math.cos(f)*np.sin(la)-math.sin(f)*np.cos(la)*np.cos(lo);z=math.sin(f)*np.sin(la)+math.cos(f)*np.cos(la)*np.cos(lo)
    return np.stack([W/2+k*x,H*.47-k*y],1),z
def lin(a,b,u): return a+(b-a)*u
def ease(u): u=min(1,max(0,u));return u*u*(3-2*u)
def out(u): u=min(1,max(0,u));return 1-(1-u)**3
F=lambda n,s:ImageFont.truetype({'b':'/usr/share/fonts/opentype/inter/Inter-Bold.otf','i':'fuentes/EBGaramond-Italic.ttf'}[n],s)
def base(R,c,k,S=2):
    im=Image.new('RGB',(W*S,H*S),NG);d=ImageDraw.Draw(im)
    if k<H*.9:
        r=k*S;d.ellipse([W*S/2-r,H*.47*S-r,W*S/2+r,H*.47*S+r],fill=(13,22,34),outline=(60,86,112),width=3)
    else: d.rectangle([0,0,W*S,H*S],fill=(13,22,34))
    paso=10 if k<9000 else 2 if k<60000 else .5
    lo0,la0=round(c[0]/paso)*paso,round(c[1]/paso)*paso
    for i in range(-18,19):
        for q in (np.stack([np.full(60,lo0+i*paso),np.linspace(max(-90,la0-9*paso),min(90,la0+9*paso),60)],1),np.stack([np.linspace(lo0-18*paso,lo0+18*paso,120),np.full(120,np.clip(la0+i*paso,-90,90))],1)):
            p,z=proy(q,c,k)
            for a,b,u,v in zip(p[:-1],p[1:],z[:-1],z[1:]):
                if u>0 and v>0: d.line([*(a*S),*(b*S)],fill=(26,40,56),width=2)
    if k<2700 and MU: return mundo_px(im,R,c,k,S)
    for r in R:
        p,z=proy(r,c,k)
        if (z>0).sum()<3: continue
        if k<H*.9 and (z<=0).any():                         # lo que cae detrás se pega al borde del globo
            v=p-[W/2,H*.47];n=np.hypot(*v.T)[:,None]+1e-6;p=np.where((z<=0)[:,None],[W/2,H*.47]+v/n*k,p)
        if k>=H*.9: p=p[z>0]
        if p[:,0].max()<-50 or p[:,0].min()>W+50 or p[:,1].max()<-50 or p[:,1].min()>H+50: continue
        p=np.clip(p,-90000,90000);d.polygon([tuple(q*S) for q in p],fill=TI,outline=(235,243,250))
    return im
MU=False;MK=None;PG=40
def mundo_px(im,R,c,k,S):
    global MK                                                    # máscara equirrectangular + proyección inversa (sin líos de borde)
    from scipy.ndimage import map_coordinates
    if MK is None:
        g=Image.new('L',(360*PG,180*PG),0);d=ImageDraw.Draw(g)
        for r in R: d.polygon([((a+180)*PG,(90-b)*PG) for a,b in r],fill=255)
        MK=np.asarray(g)
    yy,xx=np.mgrid[0:H,0:W];x=(xx-W/2)/k;y=(H*.47-yy)/k;ro=x*x+y*y;z=np.sqrt(np.clip(1-ro,0,1));f=math.radians(c[1])
    la=np.degrees(np.arcsin(np.clip(z*math.sin(f)+y*math.cos(f),-1,1)));lo=c[0]+np.degrees(np.arctan2(x,z*math.cos(f)-y*math.sin(f)))
    m=map_coordinates(MK,[np.clip((90-la)*PG,0,180*PG-1),((lo+180)%360)*PG],order=1,mode='nearest',output=np.uint8);m[la<-81]=255;m[ro>=1]=0
    im.paste(TI,mask=Image.fromarray(m).resize((W*S,H*S),Image.BILINEAR));return im
def punto(d,p,r,col,S=2): d.ellipse([(p[0]-r)*S,(p[1]-r)*S,(p[0]+r)*S,(p[1]+r)*S],fill=col)
def etq(d,p,t,s,col,S=2,anc='lm',f='b'): d.text((p[0]*S,p[1]*S),t,font=F(f,s*S),fill=col,anchor=anc,stroke_width=5*S,stroke_fill=NG)
def cierra(im):
    im=im.resize((W,H),Image.LANCZOS);yy,xx=np.mgrid[0:H,0:W];r=np.hypot((xx-W/2)/(W*.75),(yy-H*.47)/(H*.62))
    a=np.asarray(im,float)*(1-.6*np.clip(r-.35,0,1))[...,None];return Image.fromarray(np.clip(a+np.random.default_rng(1).normal(0,3,(H,W,1)),0,255).astype(np.uint8))
XY=lambda q,c,k:proy(np.array([q],float),c,k)[0][0]
EL,SG=(-55.1,-61.1),(-37.3,-54.15);END=(-52.4,-68.65);ST=(-36.71,-54.16)
R=None
def marco(a):
    global R
    m,i,n=a;u=i/(n-1)
    if R is None: R=tierra('10m' if m=='isla' else '50m')
    global MU
    MU=m=='mundo'
    if m=='mundo':
        e=ease(u*1.35);c=(lin(-35,-50,e),lin(-20,-66,e));k=math.exp(lin(math.log(470),math.log(2600),e));im=base(R,c,k);d=ImageDraw.Draw(im);p=XY(END,c,k)
        if e>.35: q=(u*n/FPS*1.4)%1;rr=16+70*q;d.ellipse([(p[0]-rr)*2,(p[1]-rr)*2,(p[0]+rr)*2,(p[1]+rr)*2],outline=tuple(round(lin(AZ[j],20,q)) for j in range(3)),width=8);punto(d,p,15,AZ)
        if e>.75: etq(d,(p[0],p[1]+62),'Aquí están',52,(255,255,255),anc='mm',f='i')
    elif m=='ruta':
        e=ease(u);c=(lin(-54,-45.5,e),lin(-60.6,-57.6,e));k=lin(4300,2750,ease(u*1.3));im=base(R,c,k);d=ImageDraw.Draw(im);v=out((u-.05)/.85)
        t=np.linspace(0,1,160);ll=np.stack([lin(EL[0],SG[0],t),lin(EL[1],SG[1],t)+1.35*np.sin(np.pi*t)*.55+.22*np.sin(t*19)],1);p,_=proy(ll,c,k)
        for j in range(int(v*158)): 
            if j%6<4: d.line([*(p[j]*2),*(p[j+1]*2)],fill=AZ,width=16)
        a=XY(EL,c,k);b=XY(SG,c,k);punto(d,a,13,(255,255,255));etq(d,(a[0]+18,a[1]+58),'Isla Elefante',46,(255,255,255),anc='mm',f='i')
        punto(d,p[int(v*159)],17,AZ)
        if u>.62: etq(d,(b[0]-20,b[1]-62),'Georgia del Sur',46,(255,255,255),anc='mm',f='i')
    else:
        c=(-36.98,-54.2);k=lin(84000,96000,ease(u));im=base(R,c,k);d=ImageDraw.Draw(im);a=XY(SG,c,k);b=XY(ST,c,k)
        punto(d,a,17,AZ);etq(d,(a[0]-10,a[1]+66),'ellos',58,AZ,anc='mm')
        if u>.6: punto(d,b,17,(255,255,255));etq(d,(b[0]+10,b[1]-66),'la ayuda',58,(255,255,255),anc='mm')
        if u>.68:
            v=out((u-.68)/.3);t=np.linspace(0,1,70);p=np.stack([lin(a[0],b[0],t),lin(a[1],b[1],t)-70*np.sin(np.pi*t)],1)
            for j in range(int(v*69)):
                if j%6<4: d.line([*(p[j]*2),*(p[j+1]*2)],fill=(255,96,84),width=16)
    return cierra(im).tobytes()
if __name__=='__main__':
    for m,s in (('mundo',2.2),('ruta',1.8),('isla',2.5)):
        if len(sys.argv)>1 and m not in sys.argv[1:]: continue
        n=round(s*FPS);ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 14 -pix_fmt yuv420p tmp/mapa_{m}.mp4'.split(),stdin=subprocess.PIPE)
        with P(4) as ex:
            for b in ex.map(marco,[(m,i,n) for i in range(n)],chunksize=4): ff.stdin.write(b)
        ff.stdin.close();ff.wait()
