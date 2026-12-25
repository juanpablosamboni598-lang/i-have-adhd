"""wml.py 'q1|q2' : lista de Wikimedia Commons con licencia, autor y dirección del original."""
import sys,json,subprocess,urllib.parse,re,time
for s in sys.argv[1].split('|'):
    b=subprocess.run(['curl','-s','-L','-A','VideoResearch/1.0 (generic)','--max-time','20','https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch=s+' filetype:bitmap',gsrnamespace=6,gsrlimit=12,prop='imageinfo',iiprop='url|size|extmetadata'))],capture_output=True).stdout
    print('##',s)
    try: H=sorted(json.loads(b).get('query',{}).get('pages',{}).values(),key=lambda p:p['index'])
    except Exception: print(b[:80]);time.sleep(6);continue
    for p in H:
        f=p['imageinfo'][0];e=f['extmetadata'];g=lambda k:re.sub('<[^>]+>|\n',' ',e.get(k,{}).get('value',''))[:40].strip();print(f"{f['width']}x{f['height']} {f['size']//1024}K",p['title'][5:][:80],'|',g('LicenseShortName'),'|',g('Artist'),'|',g('DateTimeOriginal'),'|',f['url'].split('/')[2])
    time.sleep(3)
