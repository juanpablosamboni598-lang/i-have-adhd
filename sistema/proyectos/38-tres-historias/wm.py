"""wm.py hoja.jpg 'q1|q2' : busca en Wikimedia Commons, con licencia y miniatura."""
import sys,json,subprocess,urllib.parse,io,re
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image,ImageDraw
def get(u):
    import time
    for k in range(4):
        b=subprocess.run(['curl','-s','-L','-A','VideoResearch/1.0 (generic)','--max-time','25',u],capture_output=True).stdout
        if b[:1] in (b'{',b'\xff',b'\x89'): return b
        time.sleep(2+3*k)
    print('sin respuesta',b[:120]);return b'{}'
def q(s):
    r=json.loads(get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch=s+' filetype:bitmap',gsrnamespace=6,gsrlimit=8,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=320))));H=sorted(r.get('query',{}).get('pages',{}).values(),key=lambda p:p['index']);return [(p['title'][5:],p['imageinfo'][0]) for p in H]
Q=sys.argv[2].split('|');R=[q(s) for s in Q];I=Image.new('RGB',(8*230,len(Q)*200),(20,20,24));d=ImageDraw.Draw(I)
L=[(i,j,t,f) for i,X in enumerate(R) for j,(t,f) in enumerate(X)]
def g(a):
    try: m=Image.open(io.BytesIO(get(a[3]['thumburl']))).convert('RGB');m.thumbnail((224,166));return a,m
    except Exception: return a,None
for (i,j,t,f),m in map(g,L):
    if m: I.paste(m,(j*230,i*200+16))
    e=f['extmetadata'];d.text((j*230,i*200+2),f'{i}{j} {f["width"]}x{f["height"]}',fill=(255,230,80));print(f'{i}{j}',t,'|',e.get('LicenseShortName',{}).get('value'),'|',re.sub('<[^>]+>','',e.get('Artist',{}).get('value',''))[:50].strip(),'|',e.get('DateTimeOriginal',{}).get('value','')[:24].strip().replace('\n',' '))
I.save(sys.argv[1],quality=86)
