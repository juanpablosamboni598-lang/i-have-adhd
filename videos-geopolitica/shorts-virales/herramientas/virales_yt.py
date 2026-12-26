"""Shorts de este mes con vistas y antigüedad, despacio y sin descargar nada. Uso: python virales_yt.py <salida.json> "búsqueda 1" "búsqueda 2" ...   Después: python virales_top.py <salida.json> 30 (máximo 14 días)."""
import sys,time,json,os
out=sys.argv[1]; T=json.load(open(out)) if os.path.exists(out) else {}
import re
from yt_busca import *
for q in sys.argv[2:]:
    try: d=pag(q,'EgQIBBAJ')
    except Exception as e: print('!',q,e,flush=True); time.sleep(20); continue
    n=0
    for s in anda(d,'shortsLockupViewModel'):
        u=json.dumps(s,ensure_ascii=False); i=re.search(r'"videoId": "([^"]+)"',u); 
        if i: T[i.group(1)]=dict(a=s.get('accessibilityText'),q=q); n+=1
    print('#',q,n,flush=True); json.dump(T,open(out,'w'),ensure_ascii=False); time.sleep(8)
