# Convierte timeline a "una palabra por pantalla en el centro" (zona segura). Uso: python3 centrar.py src.json dst.json
import json,sys
j=json.load(open(sys.argv[1])); allw=[]
for si,s in enumerate(j["scenes"]):
    hasbox=any(it["type"]=="box" for it in s.get("items",[]))
    for L in s.get("lines",[]):
        for w in L["words"]:
            if not hasbox: allw.append((max(w["t"],s["start"] if w["t"]>=0 else w["t"]),si,w))
allw.sort(key=lambda x:x[0])
for s in j["scenes"]: s["lines"]=[]
for k,(t,si,w) in enumerate(allw):
    s=j["scenes"][si]; nxt=allw[k+1][0] if k+1<len(allw) else j["duration"]
    out=min(nxt,s["end"])
    if out-t<0.12 and k+1<len(allw): continue
    d=dict(w); d["t"]=t; d["out"]=round(out,2); d["size"]=170 if d.get("r")=="big" else 92
    if any(it["type"] in ("card","vid") for it in s.get("items",[])): d["onimg"]=True
    s["lines"].append({"y":0.47,"words":[d]})
json.dump(j,open(sys.argv[2],"w"),ensure_ascii=False,indent=1); print(len(allw),"palabras")
