import re,json,urllib.request,urllib.parse
def pag(q,sp=''):
    u='https://www.youtube.com/results?hl=es&search_query='+urllib.parse.quote(q)+('&sp='+sp if sp else '')
    h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept-Language':'es'}),timeout=40).read().decode()
    m=re.search(r'ytInitialData = (\{.*?\});</script>',h,re.S); return json.loads(m.group(1))
def anda(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: yield b
            else: yield from anda(b,k)
    elif isinstance(o,list):
        for b in o: yield from anda(b,k)
