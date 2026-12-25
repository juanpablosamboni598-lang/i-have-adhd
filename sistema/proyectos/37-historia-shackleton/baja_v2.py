import re
s=open('../36-pruebas/baja.py').read()
s=re.sub(r"F='.*?'\.split\(\)","F=[]",s);s=re.sub(r"V='.*?'\.split\(\)","V='71122 173689 34608 335053 220944 234081 343319 88207'.split()",s)
exec(s)
