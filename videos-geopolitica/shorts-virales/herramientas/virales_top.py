import json,re,sys
R=[]
for k,v in json.load(open(sys.argv[1])).items():
    a=(v['a'] or '').replace('\xa0',' ')
    m=re.search(r'(\d[\d.,]*) ?(mil|M|millones)?(?: de)? visualizaciones, hace (\d+) (\w+)',a)
    if not m: continue
    x=float(m[1].replace('.','').replace(',','.'))*{'mil':1e3,'M':1e6,'millones':1e6}.get(m[2],1); n=int(m[3]); u=m[4]
    d=n*(7 if u.startswith('sem') else 30 if u.startswith('mes') else 1 if u.startswith('d') else 1/24)
    if d<=14: R.append((x,round(d,1),k,a.split(m[0])[0][:85]))
for r in sorted(R,reverse=True)[:int(sys.argv[2])]: print(f'{r[0]/1e6:.2f}M {r[1]}d',r[2],r[3])
print(len(R))
