import json, os, sys, urllib.request, urllib.parse, subprocess
"""uso: pix.py destino tipo(foto|video) nombre "consulta" [n]  -> descarga los n mejores y guarda créditos"""
dest, tipo, nombre, q = sys.argv[1:5]; n = int(sys.argv[5]) if len(sys.argv) > 5 else 1
K = os.environ['PIXABAY_KEY']; os.makedirs(dest, exist_ok=True)
base = 'https://pixabay.com/api/' + ('videos/' if tipo == 'video' else '')
p = {'key': K, 'q': q, 'per_page': 20, 'safesearch': 'true'}
if tipo == 'foto': p.update(image_type='photo', orientation='vertical')
r = json.loads(subprocess.run(['curl', '-s', '-A', 'Mozilla/5.0', base + '?' + urllib.parse.urlencode(p)], capture_output=True, check=True).stdout)
cred = open(os.path.join(dest, 'creditos.txt'), 'a')
for i, h in enumerate(r['hits'][:n]):
    if tipo == 'video':
        v = h['videos']; u = (v.get('large') or {}).get('url') or v['medium']['url']; ext = 'mp4'
    else: u = h['largeImageURL']; ext = 'jpg'
    f = os.path.join(dest, f'{nombre}{i if n > 1 else ""}.{ext}')
    import time; time.sleep(6); subprocess.run(['curl', '-s', '-A', 'Mozilla/5.0', '-o', f, u], check=True); cred.write(f'{os.path.basename(f)}\tPixabay {h["id"]}\t{h["user"]}\n'); print(f)
