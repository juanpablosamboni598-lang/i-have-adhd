"""Mide un video local: planos, ritmo, cuadros repetidos y movimiento de camara. Es lo que se uso para las guias.
Uso: python analisis/medidores/medir_video.py VIDEO.mp4 [umbral=0.3]     Requiere opencv-python, numpy y ffmpeg."""
import sys, re, subprocess, cv2, numpy as np
v = sys.argv[1]; u = sys.argv[2] if len(sys.argv) > 2 else '0.3'
e = subprocess.run(['ffmpeg', '-hide_banner', '-i', v, '-vf', f"scale=480:-2,select='gt(scene,{u})',showinfo", '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
c = cv2.VideoCapture(v); fps = c.get(5); D = c.get(7) / fps; m = [0.]
for a in map(float, re.findall(r'pts_time:([\d.]+)', e)):
    if a - m[-1] >= .2: m.append(a)
d = np.diff(m + [D]); print(f'{D:.1f} s a {fps:.0f} fps | planos {len(d)} | media {d.mean():.2f} mediana {np.median(d):.2f} p10 {np.percentile(d, 10):.2f} p90 {np.percentile(d, 90):.2f} max {d.max():.1f} | cortes/min {len(d) / D * 60:.0f}'); print('primeros cortes:', [round(x, 2) for x in m[1:30]])
o = []; an = None; rep = tot = 0
for a, b in list(zip(m, m[1:] + [D])):
    f0 = round(a * fps) + 3; n = min(15, round(b * fps) - f0 - 3)
    if n < 10 or len(o) > 250: continue
    c.set(cv2.CAP_PROP_POS_FRAMES, f0); G = []
    for i in range(n + 1):
        ok, im = c.read()
        if not ok: break
        g = cv2.resize(cv2.cvtColor(im, 6), (640, 360), interpolation=3)
        if i: tot += 1; rep += np.abs(g.astype(int) - an).mean() < .15
        an = g.astype(int); G += [g] if i in (0, n) else []
    if len(G) < 2: continue
    p = cv2.goodFeaturesToTrack(G[0], 300, .01, 8)
    if p is None or len(p) < 15: continue
    q, st, _ = cv2.calcOpticalFlowPyrLK(G[0], G[1], p, None, winSize=(31, 31), maxLevel=4); st = st.ravel() == 1
    if st.sum() < 8: continue
    M, inl = cv2.estimateAffinePartial2D(p[st], q[st], ransacReprojThreshold=2)
    if M is not None and inl.mean() > .45: o.append((np.hypot(M[0, 0], M[1, 0]) - 1) * 100 * fps / n)
print(f'cuadros repetidos dentro de planos: {rep}/{tot} ({100 * rep / max(1, tot):.1f} %)')
if o: o = np.array(o); print(f'camara, {len(o)} planos fiables: mediana {np.median(o):+.1f} %/s | se acercan {(o > 1).mean() * 100:.0f} % | se alejan {(o < -1).mean() * 100:.0f} %')
