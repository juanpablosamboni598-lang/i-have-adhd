"""Línea de tiempo de un Short estilo Minecraft: junta las tomas elegidas, corta silencios y mide el volumen a 12 cuadros/s (boca 0–3).
Uso: python3 tiempos_minecraft.py <carpeta_short> <carpeta_tomas> <salida.json>
guion.json necesita "tomas": {id: archivo sin .wav} y "planos": [[plano, id_de_linea o null, antes, después], ...] (segundos)."""
import sys, json, numpy as np, soundfile as sf
F, V, O = sys.argv[1:4]; G = json.load(open(f'{F}/guion.json')); SR = 24000
L = {l['id']: l for l in G['lineas']}; t = 0.0; pis = []; lin = []; pl = {}
for nom, i, a, b in G['planos']:
    pl[nom] = round(t, 3)
    if i is None: t += a + b; continue
    x, sr = sf.read(f"{V}/{G['tomas'][i]}.wav", dtype='float32'); assert sr == SR
    k = np.where(np.abs(x) > 0.025)[0]; x = x[max(0, k[0] - 480):k[-1] + 1200]; mx = L[i].get('max')
    if mx: x = x[:int(mx * SR)]
    x = x / np.sqrt(np.mean(x ** 2)) * 0.12 * 10 ** (L[i].get('db', 0) / 20); n = len(x); r = min(n, 900); x[-r:] *= np.linspace(1, 0, r); x = np.tanh(x * 1.1)
    t += a; q = SR // 12; e = [float(np.sqrt(np.mean(x[j:j + q] ** 2))) for j in range(0, n, q)]; p = np.percentile(e, 92) + 1e-6
    env = [0 if v < p * .16 else 1 if v < p * .5 else 2 if v < p * .85 else 3 for v in e]
    lin.append(dict(id=i, q=L[i]['q'], t=L[i]['t'], grito=L[i].get('grito', False), ini=round(t, 3), fin=round(t + n / SR, 3), env=env)); pis.append((t, x)); t += n / SR + b
dur = round(t, 2); v = np.zeros(int(dur * SR) + SR, np.float32)
for a, x in pis: i = int(a * SR); v[i:i + len(x)] += x
sf.write(f'{V}/../voz_{F.rstrip("/").split("/")[-1]}.wav', v[:int(dur * SR)], SR)
json.dump(dict(dur=dur, planos=pl, lineas=lin), open(O, 'w'), ensure_ascii=False, indent=1); print(dur, 's', len(pl), 'planos', pl)
