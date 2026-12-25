"""Historia 1 · Shackleton (vertical 1080x1920, 24 fps). Fotos: libro «South» (dominio público). Clips: Pixabay. Mapas y música propios."""
import json,os,sys,hashlib,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFilter,ImageOps
import est as E
from est import Doc,im,vid,zoom,ancho,png,silueta,TMP,AQ
E.FU.update(P=f'{AQ}/fuentes/Poppins-ExtraBold.ttf',p=f'{AQ}/fuentes/Poppins-Bold.ttf',S=f'{AQ}/fuentes/EBGaramond-Italic.ttf')
BL,NG,AZ,RO=(255,255,255),(14,17,22),(120,200,255),(255,92,80)
D=Doc(1080,1920,82.6,24); W=json.load(open('words.json')); T=lambda i:W[i][1]; F=lambda i:W[i][2]
JOBS=[]; E.SX=f'{AQ}/sfx'
FL={'tipo':'destello','t':0,'n':5};NEG={'tipo':'negativo','t':0,'n':2};BA={'tipo':'barrido','t':0,'n':5,'px':230};GO={'tipo':'golpe','t':0,'n':6,'fuerza':.2}

def frio(m):
    """Foto antigua: gris frío, contraste, grano y bordes oscuros."""
    a=np.asarray(ImageOps.autocontrast(ImageOps.grayscale(m),cutoff=1),float)/255; a=np.clip(a*.86+.0,0,1)**1.12
    h,w=a.shape;yy,xx=np.mgrid[0:h,0:w];r=np.hypot((xx-w/2)/(w*.62),(yy-h/2)/(h*.62)); a=a*(1-.55*np.clip(r-.45,0,1))+np.random.default_rng(2).normal(0,.022,a.shape)
    return Image.fromarray((np.clip(np.stack([a*.94,a*.99,a*1.05],2),0,1)*255).astype(np.uint8))
def oscura(m): return frio(m).point(lambda v:int(v*.5))
def papel(m): return ImageOps.expand(ImageOps.expand(frio(m).point(lambda v:min(255,int(v*1.12))),16,(244,242,236)),2,(200,198,192))
GM={110:26,52:76,104:75,2:2,39:2,62:73,60:54,74:32,89:19,97:17,29:34,19:46,76:49,53:27,69:62,90:63,101:67,96:25,49:22,64:53,102:52,107:11,75:29,93:38,103:71,84:68,3:2,71:33,65:83,82:15,55:23,41:18,27:40,37:30,38:41,72:35,24:20,77:50,26:57,18:74,1000:3,31:31,56:56,78:77}
PIE={3:.82,73:.81,76:.85,52:.88,54:.87,56:.87,67:.87,29:.89,32:.89,2:.99}
def limpia(k):
    """Foto del libro sin margen ni pie, ampliada x4 y con enfoque suave (sin IA)."""
    n=GM[k];o=f'foto/g{n:03d}.png'
    if not os.path.exists(o):
        m=ImageOps.grayscale(Image.open(f'gut/{n:03d}.jpg'));w,h=m.size;m=m.crop((round(w*.03),round(h*(.004 if n==2 else .035)),round(w*.97),round(h*PIE.get(n,.905))))
        m=m.resize((m.width*4,m.height*4),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6)).filter(ImageFilter.UnsharpMask(5,55,2)).convert('RGB');m.save(o)
    return o
def foto(k,x=.5,y=.5,h=1.0,f=frio,z=(1.0,1.08),d=2,a=.84,cy=.43,sub=1,**kw):
    """Pantalla completa: la foto (proporción a) fundida arriba y abajo en su propio desenfoque."""
    o=f'{TMP}/f_{hashlib.md5(json.dumps([GM[k],x,y,h,a,cy,sub,f.__name__,2]).encode()).hexdigest()[:12]}.jpg'
    if not os.path.exists(o):
        m=Image.open(limpia(k));w,hh=m.size;ch=h*hh;cw=ch*a
        if cw>w: cw=w;ch=cw/a
        x0=min(max(x*w-cw/2,0),w-cw);y0=min(max(y*hh-ch/2,0),hh-ch);H=round(1240/a);fg=m.crop((round(x0),round(y0),round(x0+cw),round(y0+ch))).resize((1240,H),Image.LANCZOS)
        W2,H2=1240,2204;bg=E.ajusta(fg,W2,H2).filter(ImageFilter.GaussianBlur(46)).point(lambda v:int(v*.55))
        t=round(H2*cy-H/2);r=np.arange(H);p=min(230,H//4);al=np.clip(np.minimum(r,H-1-r)/p,0,1);al=al*al*(3-2*al);mk=Image.fromarray(np.repeat((al*255).astype(np.uint8)[:,None],W2,1));bg.paste(fg,(0,t),mk);yy=np.linspace(0,1,H2);g=1-.72*np.clip((yy-.52)/.16,0,1)*(sub>0);bg=Image.fromarray((np.asarray(bg,float)*g[:,None,None]).astype(np.uint8));f(bg).save(o,quality=94)
    return im(o,**zoom(d,*z),**kw)
def carta(k,asp,x,y,h,X,Y,anc,rot,d0,tag=''):
    s=E.rec(limpia(k),asp,x,y,h,760,f=papel,tag=f'p{k}{tag}')
    return {'tipo':'imagen','src':s,'ancho':anc,'x':X,'y':Y,'d0':d0,'rot':[[0,rot+5,'out'],[.22,rot]],'escala':[[0,1.35,'out'],[.2,1.0,'lin'],[3,1.05]],'opacidad':[[0,0,'lin'],[.07,1]],'sombra':{'blur':34,'opacidad':.55,'dy':16,'dx':0}}
def clip(c,ini,dur,x=.5,h=1.0,v=1.0,lum=.0,sat=.35,y=.5):
    o=f'{TMP}/g_{hashlib.md5(json.dumps([c,ini,round(dur,2),x,y,h,v,lum,sat]).encode()).hexdigest()[:12]}.mp4'
    if not os.path.exists(o):
        JOBS.append(['ffmpeg','-v','error','-y','-ss',str(ini),'-t',f'{(dur+.4)*v:.2f}','-i',f'clip/{c}.mp4','-vf',
          f"setpts=PTS/{v},fps=24,crop='min(iw,ih*9/16)*{h}':'min(ih,iw*16/9)*{h}':(iw-ow)*{x}:(ih-oh)*{y},scale=1080:1920:flags=lanczos,setsar=1,eq=saturation={sat}:contrast=1.1:brightness={lum-.06},colorbalance=bs=.06:bm=.04:rs=-.03,vignette=a=PI/4.6,noise=alls=7:allf=t",'-an','-t',f'{dur+.3:.2f}','-crf','15','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',o])
    return o
def toma(t0,t1,c,ini,x=.5,h=1.0,v=1.0,z=(1.0,1.06),fx=(),extra=(),lum=0.,sat=.35,y=.5): D.plano(t0,t1,[vid(clip(c,ini,t1-t0,x,h,v,lum,sat,y),0,**zoom(t1-t0,*z)),*extra],fx=fx)
def mapa(t0,t1,m,extra=(),fx=()): D.plano(t0,t1,[vid(f'{AQ}/tmp/mapa_{m}.mp4',0),*extra],fx=fx)
def fo(t0,t1,capas,fx=(),fondo=(0,0,0)): D.plano(t0,t1,capas,fx=fx,fondo=fondo)

def bloque(L,t1,y=.5,sombra=.85,esc=1.0,ali=0,inter=1.14):
    """Letras armadas palabra a palabra. L: líneas [(texto,t,estilo,tam,rgb),…]; ali: desplazamientos por línea en px (escalonado). Encaja siempre en 734 px."""
    al=ali if isinstance(ali,(list,tuple)) else [ali]*len(L); esp=lambda q:q[3]*(.25 if q[2]!='S' else .22)
    f=lambda q:-.035 if q[2] in 'Pp' else -.01
    anc=[sum(ancho(q[0],q[2],q[3],f(q)) for q in l)+sum(esp(q) for q in l[1:]) for l in L]
    k=min(1.0,min((734-2*abs(a)*0)/ (w+2*abs(a)) for w,a in zip(anc,al)))*esc
    alt=[max(q[3]*(.98 if q[2] in 'Pp' else .92) for q in l)*k*inter for l in L]; Y=y*1920-sum(alt)/2
    for l,w,a,h in zip(L,anc,al,alt):
        x=540-w*k/2+a*k; cy=(Y+h/2)/1920
        for q in l:
            t,t0,e,tam,c=q; wq=ancho(t,e,tam*k,f(q))
            if q is not l[0]: x+=esp(q)*k
            D.linea([(t,e,c)],tam*k,t0,t1,(x+wq/2)/1080,cy,tr=f(q),sombra=sombra,entra=.09,escala=[[0,1.16 if e in 'Pp' else 1.05,'out'],[.16,1.0]] if t0>.05 else 1.0); x+=wq
        Y+=h
def marca(t0,t1,claro=False): D.linea([('@juavxf','p',NG if claro else BL)],26,t0,t1,.5,.135,tr=0,z=600,entra=0,opacidad=.55)
def rect(x,y,w,h,rgb,**k):
    o=f'{TMP}/r{rgb[0]}_{rgb[1]}_{rgb[2]}.png'; Image.new('RGB',(16,16),rgb).save(o) if not os.path.exists(o) else 0
    return {'tipo':'imagen','src':o,'ancho':w,'alto':h,'x':x,'y':y,**k}
def capa(n,f):
    """PNG transparente 1080x1920 dibujado por f(draw,img) a 2x."""
    o=f'{TMP}/k_{n}.png'
    if not os.path.exists(o): i=Image.new('RGBA',(2160,3840),(0,0,0,0));i=f(ImageDraw.Draw(i),i) or i;i.resize((1080,1920),Image.LANCZOS).save(o)
    return {'tipo':'imagen','src':o,'ancho':1.0}
def binocular(d,i):
    m=Image.new('L',i.size,255);q=ImageDraw.Draw(m)
    for cx in (690,1470): q.ellipse([cx-700,1700-700,cx+700,1700+700],fill=0)
    m=m.filter(ImageFilter.GaussianBlur(16));r=Image.new('RGBA',i.size,(4,6,9,255));r.putalpha(m);return r
def esquinas(x0,y0,x1,y1,c=BL,l=70,g=9):
    def f(d,i):
        for (x,y,sx,sy) in ((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)): d.line([(2*(x+sx*l),2*y),(2*x,2*y),(2*x,2*(y+sy*l))],fill=c+(255,),width=2*g,joint='curve')
    return f
exec(open('escenas.py').read())
if __name__=='__main__':
    if JOBS:
        with ThreadPoolExecutor(4) as ex: r=list(ex.map(lambda j:subprocess.run(j).returncode,JOBS)); assert not any(r),r
    D.guardar('sh',{'voz':{'file':f'{AQ}/voz.wav','vol':1.0},'musica':MUS}); print('planos',sum(c['tipo']=='grupo' for c in D.C),'textos',len(D.txt),'dur',D.dur)
