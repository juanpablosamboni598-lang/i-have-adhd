import os,json,subprocess,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor as P
K=os.environ['PIXABAY_KEY']
def b(i):
    o=f'clip/{i}.mp4'
    if os.path.exists(o) and os.path.getsize(o)>1e5: return i,'ya'
    r=subprocess.run(['curl','-s','-A','Mozilla/5.0','https://pixabay.com/api/videos/?'+urllib.parse.urlencode({'key':K,'id':i})],capture_output=True).stdout
    try: h=json.loads(r)['hits'][0]
    except Exception: return i,'FALLA'
    v=h['videos'];L=v['large'] if v['large'].get('url') else v['medium']
    subprocess.run(['curl','-s','-A','Mozilla/5.0','--retry','3','-L','-o',o,L['url']]);open(f'clip/{i}.txt','w').write(f"video {i} · {h['user']} · {h['pageURL']}\n");return i,f"{L['width']}x{L['height']} {os.path.getsize(o)//1048576}MB"
print(list(P(8).map(b,sys.argv[1:])))
