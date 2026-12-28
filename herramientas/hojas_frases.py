"""Hojas PDF para grabar voces reales, una por personaje. Uso: python herramientas/hojas_frases.py lineas.json CARPETA "Titulo del video"
lineas.json: {"lineas": [{"id", "q": personaje, "t": texto, "e": como decirla}]}. Sin datos personales: el repo es publico."""
import sys, os, json, html, subprocess, glob
L = json.load(open(sys.argv[1]))['lineas']; O = os.path.abspath(sys.argv[2]); tit = sys.argv[3] if len(sys.argv) > 3 else ''; os.makedirs(O, exist_ok=True)
css = '@page{size:A5;margin:12mm}body{font:15px/1.4 Arial;color:#222}h1{font-size:25px;margin:0;color:#5b3fae}h2{font-size:16px;margin:14px 0 5px;color:#5b3fae}.l{break-inside:avoid;border-left:4px solid #7c5bd6;padding:4px 0 4px 10px;margin:9px 0}.a{color:#777;font-size:12px}.t{font-size:18px}'
chrome = next((c for c in ['/opt/pw-browsers/chromium'] + glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') if os.path.isfile(c)), 'chromium')
for w in dict.fromkeys(l['q'] for l in L):
    b = ''; k = 0
    for i, l in enumerate(L):
        if l['q'] != w: continue
        k += 1; a = f"Antes dice {L[i - 1]['q']}: «{L[i - 1]['t'][:75]}»" if i else 'Es la primera frase'
        b += f"<div class=l><div class=a>{html.escape(a)}</div><div class=t>{k}. {html.escape(l['t'])}</div><div class=a>→ {html.escape(l.get('e') or 'natural')}</div></div>"
    f = f'{O}/{w}.html'; open(f, 'w').write(f"""<meta charset=utf8><style>{css}</style><h1>{w.upper()}</h1><p><b>{k} frases</b> · {html.escape(tit)}</p><h2>Cómo grabar</h2><ul><li>Cuarto callado, sin eco, música ni ventilador.</li><li>Celular a un palmo de la boca, un poco de lado. App de grabadora, no nota de voz.</li><li>Di cada frase 2 veces, con 2 segundos de silencio entre una y otra.</li></ul><h2>1 · Primero, tu permiso (audio aparte)</h2><p>«Hola, tengo [edad] años, hoy es [fecha]. Doy permiso para usar mi voz en los videos del canal [nombre del canal].» Si eres menor de edad, también tiene que dar permiso tu acudiente.</p><h2>2 · Tus frases</h2>{b}""")
    subprocess.run([chrome, '--headless', '--no-sandbox', '--no-pdf-header-footer', f'--print-to-pdf={O}/Voz_{w}.pdf', 'file://' + f], check=True, capture_output=True); os.remove(f); print(f'{O}/Voz_{w}.pdf', k, 'frases')
