"""clips.py <historia>: saca de cada clip los cuadros que usa el montaje (1080x1920 salvo ancho propio) y escribe clips.json."""
import json,subprocess,sys,os,shutil
from concurrent.futures import ThreadPoolExecutor as P
h=sys.argv[1]; solo=sys.argv[2:]
# clave:(id, inicio, segundos de salida, foco x 0..1, velocidad, ancho de salida, filtro de color, espejo)
FR='eq=contrast=1.12:saturation=.75:brightness=-.02,colorbalance=rs=-.05:bs=.08:rh=.03'
OC='eq=contrast=1.14:saturation=1.18,unsharp=5:5:.5'
C={'petrov':{
 'hongo':(184061,7.3,3.6,None,1,1920,'eq=contrast=1.1:saturation=1.1'),'hongo2':(184061,.2,2.4,.5,2.6,1080,'eq=contrast=1.12:saturation=1.05'),
 'tv':(88738,0,3.4,None,1,1920,'eq=contrast=1.05'),'hombre':(64628,13,2.2,.5,1,1080,'eq=saturation=0:contrast=1.25'),
 'bandera':(143077,1,2,.42,1,1080,'eq=contrast=1.25:saturation=1.1:brightness=-.06'),'pasillo':(216826,26,1.6,.5,2.4,1080,'eq=contrast=1.1:saturation=.8'),
 'control':(20017,2,2.2,.42,1.5,1500,'eq=saturation=.35:contrast=1.25:brightness=-.16,colorbalance=bs=.08:gs=.03'),
 'cohete':(359279,.9,2.4,.52,1.4,1080,'eq=contrast=1.1:saturation=1.05'),'fuego':(8,5,3.2,.52,1.2,1080,'eq=contrast=1.1'),
 'tel':(257351,0,10.6,.56,1,1080,'eq=contrast=1.12:saturation=1.1'),'luzp':(20837,2,1.4,.55,1,1080,'eq=saturation=.5:contrast=1.15'),
 'moscu':(291430,0,2,.5,1.5,1080,'eq=contrast=1.1:saturation=1.1'),'sat':(37713,2,2.4,.45,2,1080,'eq=contrast=1.1:saturation=.9'),
 'sol':(175489,20,2.6,.72,2,1080,'eq=contrast=1.15:saturation=1.25'),'nubes':(180110,14,2,.5,3,1080,'eq=contrast=1.18:saturation=1.1'),
 'ciudad':(337459,1,2.4,.5,1.2,1080,'eq=contrast=1.12:saturation=1.1'),'tvroja':(29483,10,1.4,.56,1,1080,'eq=contrast=1.08'),'calle':(21118,1,2,.45,1.6,1080,'eq=contrast=1.1')},
 'alvarenga':{
 'lancha':(153509,1,3.2,.5,1,1080,OC),'costa':(155555,3,2.6,.5,1.6,1080,OC),'mar':(13864,3,3,.5,1.4,1080,OC),'amanece':(74888,4,2,.5,2,1080,OC),
 'salida':(26629,1.5,3,.55,2,1500,OC),'dron':(236893,1,2.8,.5,2,1080,OC),'rayos':(16160,14,2,.5,3,1080,'eq=contrast=1.35:saturation=.9:brightness=.05'),
 'olas':(200244,16,2.6,.5,1.9,1080,'eq=contrast=1.2:saturation=.8'),'rompe':(201766,8,1.6,.4,1.6,1080,OC),'calma':(183004,8,2,.35,2,1080,OC),'vacio':(92764,5,3,.5,2,1080,OC),
 'rojo':(206272,12,3.4,.55,2.4,1080,OC),'ave':(107130,11,1,.5,1.3,1080,OC),'aves':(140111,8,3,.5,1,1080,OC),'tortuga':(273312,3,1.2,.5,1.4,1080,OC),'nubes':(107336,5,1.6,.4,8,1080,OC),
 'hondo':(63560,8,4,.5,1.2,1080,OC),'horiz':(31367,1,3,.26,1.3,1080,'eq=contrast=1.2:saturation=1.2'),'barco':(129181,14,4,.55,2.2,1080,'eq=contrast=1.12:saturation=1.05'),
 'carga':(32052,3,2,.5,1.6,1080,OC),'luna':(108302,5,3,.5,1.2,1080,'eq=contrast=1.1'),'luna2':(144543,2,1,None,1,1920,'eq=contrast=1.05'),
 'isla':(74888,31.2,2.6,.8,1.5,1080,OC),'palmas':(135540,3,1.8,.5,2.4,1080,OC),'playa':(42894,8,1.8,.62,2.6,1080,OC),'turq':(91773,2,1.4,.5,1.4,1080,OC),'orilla':(7268,1,2,.7,1.4,1080,OC)},
 'lustig':{
 'sena':(215421,1,2.6,.24,1.2,1080,'eq=saturation=0:contrast=1.35:brightness=.03'),'lluvia':(177807,4,2.4,.5,1,1080,'eq=saturation=0:contrast=1.2'),
 'manos':(46284,.2,2.4,.5,1.6,1080,'eq=saturation=0:contrast=1.3'),'plata':(50622,2,2.2,.45,1.6,1080,'eq=saturation=0:contrast=1.25'),'maquina':(25834,2,2,.45,1.4,1080,'eq=saturation=.25:contrast=1.2'),
 'calle':(373448,0,2.4,.42,1.6,1080,'eq=contrast=1.15:saturation=.5'),'adios':(355828,3,3.2,.40,2.2,1080,'eq=contrast=1.15:saturation=.95'),'noche':(203402,.2,2.2,.52,1.8,1080,'eq=contrast=1.15:saturation=1.1')},
}[h]
def s(k):
    i,ss,d,fx,v,w,g=C[k]; o=f'{h}/cu/{k}'; shutil.rmtree(o,ignore_errors=True); os.makedirs(o)
    esc=f"scale=w='max({w},iw*1920/ih)':h=-2:flags=lanczos,crop={w}:1920:(iw-{w})*{fx}:(ih-1920)/2" if fx is not None else 'scale=1920:1080:flags=lanczos'
    subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d*v+.2),'-i',f'clip/{i}.mp4','-an','-vf',f'setpts=PTS/{v},fps=30,{esc},{g}','-frames:v',str(round(d*30)),'-q:v','2',f'{o}/%04d.jpg'],check=True)
    return k,len(os.listdir(o))
f=f'{h}/clips.json'; J=json.load(open(f)) if os.path.exists(f) else {}
with P(4) as p:
    for k,n in p.map(s,solo or list(C)): J[k]=dict(dir=f'/h/{h}/cu/{k}',n=n,id=C[k][0])
json.dump(J,open(f,'w'),indent=0); print(h,{k:v['n'] for k,v in J.items()})
