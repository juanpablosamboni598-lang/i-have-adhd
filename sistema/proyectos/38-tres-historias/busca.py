import os,json,subprocess,urllib.parse,sys,io
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image,ImageDraw
K=os.environ['PIXABAY_KEY']
def get(u): return subprocess.run(['curl','-s','-A','Mozilla/5.0','-L','--max-time','20',u],capture_output=True).stdout
def q(a):
    s,v,n=a;r=get('https://pixabay.com/api/'+('videos/' if v else '')+'?'+urllib.parse.urlencode({'key':K,'q':s,'per_page':max(n,3),'safesearch':'true','order':'popular'}))
    try: H=json.loads(r)['hits'][:n]
    except Exception: return s,[]
    R=[]
    for h in H:
        if v:
            L=h['videos']['large'];M=h['videos']['medium'];L=L if L['url'] else M;R.append((h['id'],M['thumbnail'],f"{L['width']}x{L['height']} {h['duration']}s"))
        else: R.append((h['id'],h['previewURL'],f"{h['imageWidth']}x{h['imageHeight']}"))
    return s,R
def hoja(Q,out,v,n=8,cw=210,ch=150):
    with P(3) as ex: res=list(ex.map(q,[(s,v,n) for s in Q]))
    L=[(i,j,r) for i,(s,R) in enumerate(res) for j,r in enumerate(R)]
    I=Image.new('RGB',(n*cw,len(Q)*(ch+18)),(20,20,24));d=ImageDraw.Draw(I)
    def t(a):
        i,j,r=a
        try: m=Image.open(io.BytesIO(get(r[1]))).convert('RGB');m=m.resize((int(m.width*(ch-14)/m.height),ch-14)) if m.width*(ch-14)/m.height<=cw-4 else m.resize((cw-4,int(m.height*(cw-4)/m.width)));return i,j,r,m
        except Exception: return i,j,r,None
    with P(3) as ex:
        for i,j,r,m in ex.map(t,L):
            if m: I.paste(m,(j*cw,i*(ch+18)+18))
            d.text((j*cw+2,i*(ch+18)+18+ch-13),f'{r[0]} {r[2]}',fill=(255,230,90))
    for i,(s,_) in enumerate(res): d.text((2,i*(ch+18)+3),s,fill=(120,220,255))
    I.save(out,quality=88)
if __name__=='__main__': hoja(sys.argv[3].split('|'),sys.argv[1],sys.argv[2]=='v')
