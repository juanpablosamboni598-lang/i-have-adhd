import re
s=open('../36-pruebas/baja.py').read()
s=re.sub(r"F='.*?'\.split\(\)","F=[]",s);s=re.sub(r"V='.*?'\.split\(\)","V='200244 201766 213351 147533 112643 150938 345020 222008 85104 27840 30088 53906 260435 213424'.split()",s)
exec(s)
