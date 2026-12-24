import os,json,subprocess,urllib.parse,time
from concurrent.futures import ThreadPoolExecutor as T
K=os.environ['PIXABAY_KEY']
F='4703925 1000618 3511342 5011953 513529 5522892 272675 1246277 2343558 1822459 2604149 2635038 1514845 62867 10084531 4158123 4568762 9593234 2588620 1867185 4133121 7017231'.split()
V='126557 126558 230707 337459 203719 387872 6387 36510 10822 202987 224421 85428 8943 171044 21222 65656 45457 42408 52101 200657'.split()
def api(i,v): 
    r=subprocess.run(['curl','-s','-A','Mozilla/5.0','https://pixabay.com/api/'+('videos/' if v else '')+'?'+urllib.parse.urlencode({'key':K,'id':i})],capture_output=True).stdout
    try: return json.loads(r)['hits'][0]
    except Exception: return None
C=[]
def b(a):
    i,v=a;h=api(i,v)
    if not h: return i,'FALLA'
    if v: u=(h['videos']['large'] if h['videos']['large']['url'] and h['videos']['large']['width']<=1920 else h['videos']['medium'])['url'];o=f'clip/{i}.mp4'
    else: u=h['largeImageURL'];o=f'foto/{i}.jpg'
    subprocess.run(['curl','-s','-A','Mozilla/5.0','--retry','3','-L','-o',o,u]);C.append(f"{'video' if v else 'foto'} {i} · {h['user']} · {h['pageURL']}");return i,os.path.getsize(o)//1024
print(list(T(4).map(b,[(i,0) for i in F]+[(i,1) for i in V])));open('creditos_pixabay.txt','w').write('\n'.join(sorted(C)))
