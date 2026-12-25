"""bajaf.py id… : fotos de Pixabay (1280 px) → foto/<id>.jpg|png + crédito."""
import os,json,subprocess,urllib.parse,sys,time
K=os.environ['PIXABAY_KEY'];os.makedirs('foto',exist_ok=True)
for i in sys.argv[1:]:
    r=subprocess.run(['curl','-s','-A','Mozilla/5.0','https://pixabay.com/api/?'+urllib.parse.urlencode({'key':K,'id':i})],capture_output=True).stdout
    try: h=json.loads(r)['hits'][0]
    except Exception: print(i,'FALLA');continue
    u=h['largeImageURL'];o=f"foto/{i}{os.path.splitext(u)[1]}";subprocess.run(['curl','-s','-A','Mozilla/5.0','-L','--retry','3','--retry-delay','4','-o',o,u]);open(f'foto/{i}.txt','w').write(f"foto {i} · {h['user']} · {h['pageURL']}\n");print(i,os.path.getsize(o)//1024,'K',subprocess.run(['file','-b',o],capture_output=True,text=True).stdout[:60].strip());time.sleep(1.2)
