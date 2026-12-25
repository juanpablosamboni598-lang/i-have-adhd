"""v56 · mezcla: plan_audio.json + audio/lNNN.wav -> v56/mezcla.wav (44,1 kHz estéreo).
- Voz: misma cadena que ensamblar_cartoon.sh (paso alto 80 Hz, -2 dB en 250 Hz, +3 dB en 3,2 kHz, compresor 3:1, limitador).
- Música: original, hecha aquí con numpy (sin derechos): campanitas, celesta y pizzicato navideño, suave y constante,
  como el fondo de la referencia (STYLE_GUIDE §10). Va 11 dB por debajo de la voz (MUSDB) con ducking bajo la voz.
- Efectos: assets/sfx (CC0, ver MANIFEST.csv), bajos y con ducking: nunca tapan la voz.
- Final: loudnorm a -15,5 LUFS (lo medido en la referencia), pico -1,5 dB.
Uso: python3 mezcla56.py
"""
import json, os, subprocess
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); raiz = os.path.dirname(os.path.dirname(here))
SR = 44100
plan = json.load(open(os.path.join(here, 'plan_audio.json')))
N = int(plan['dur'] * SR)

def lee(f, sr=SR):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def escribe(f, a):
    a = np.asarray(a, np.float32)
    if a.ndim == 1: a = np.stack([a, a], 1)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', f], input=a.tobytes(), check=True)

# ---------- voz ----------
voz = np.zeros(N, np.float32)
for v in plan['voces']:
    a = lee(os.path.join(here, 'audio', f"l{v['i']:03d}.wav"))
    i0 = int(v['a'] * SR); voz[i0:i0 + len(a)] += a[:max(0, N - i0)]
escribe(os.path.join(here, 'voz_cruda.wav'), voz)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(here, 'voz_cruda.wav'), '-af',
                'highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,acompressor=threshold=0.08:ratio=3:attack=5:release=90:makeup=2,alimiter=limit=0.95',
                os.path.join(here, 'voz.wav')], check=True)

# ---------- música original (alegre, sin campanas navideñas; se corta en los silencios del guion) ----------
rng = np.random.default_rng(56); t = np.arange(N) / SR
bpm = 112; beat = 60 / bpm
def hz(m): return 440 * 2 ** ((m - 69) / 12)
PROG = [[62, 66, 69], [57, 61, 64], [59, 62, 66], [55, 59, 62]]   # Re - La - sim - Sol (progresión común, melodía propia)
MEL = [78, 81, 78, 74, 76, 73, 76, 69, 74, 78, 74, 71, 71, 74, 79, 78]   # 16 corcheas por compás x 4 compases, propia
mus = np.zeros(N, np.float32)
def nota(f0, dur, timbre):
    n = int(dur * SR); tt = np.arange(n) / SR
    if timbre == 'piz':  e = np.exp(-tt * 9); w = np.sin(2 * np.pi * f0 * tt) + 0.35 * np.sin(4 * np.pi * f0 * tt)
    elif timbre == 'cel': e = np.exp(-tt * 3.5); w = np.sin(2 * np.pi * f0 * tt) + 0.25 * np.sin(2 * np.pi * 4 * f0 * tt) * np.exp(-tt * 8)
    else: e = np.minimum(1, tt / 0.3) * np.exp(-tt * 0.6); w = np.sin(2 * np.pi * f0 * tt) + 0.2 * np.sin(2 * np.pi * 2.01 * f0 * tt)
    return (w * e).astype(np.float32)
def pon(a, s):
    i0 = int(s * SR)
    if i0 < N: mus[i0:i0 + len(a)] += a[:N - i0]
# Cuatro bases (musica= del guion): juego, tension, minimo y climax
MENOR = [[59, 62, 66], [55, 59, 62], [52, 55, 59], [54, 58, 61]]   # sim - Sol - mim - Fa#
actos = plan.get('actos') or [[0, 'juego']]
def acto(s): return [n for a, n in actos if a <= s + 0.6][-1] if actos[0][0] <= s + 0.6 else actos[0][1]
compas = beat * 4; k = 0; s = 0.0
while s < plan['dur']:
    ac = acto(s); ch = (MENOR if ac == 'tension' else PROG)[k % 4]
    if ac == 'tension':      # pulso grave y nota alta suelta
        for b in range(8): pon((0.2 if b % 2 == 0 else 0.11) * nota(hz(ch[0] - 12), beat * 0.45, 'piz'), s + b * beat / 2)
        for m in ch: pon(0.06 * nota(hz(m), compas * 1.1, 'pad'), s)
        pon(0.05 * nota(hz(ch[2] + 24), beat * 2, 'cel'), s + beat * 3)
    elif ac == 'minimo':     # casi nada: acorde largo y una nota
        for m in ch: pon(0.075 * nota(hz(m), compas * 1.2, 'pad'), s)
        pon(0.07 * nota(hz(ch[k % 3] + 12), beat * 3, 'cel'), s + beat)
    else:
        for b in range(4): pon(0.22 * nota(hz(ch[0] - 12 if b % 2 == 0 else ch[2] - 12), beat * 0.9, 'piz'), s + b * beat)
        for m in ch: pon((0.09 if ac == 'climax' else 0.05) * nota(hz(m), compas * 1.1, 'pad'), s)
        if ac == 'climax':   # arpegio en semicorcheas que empuja
            for j in range(16): pon(0.05 * nota(hz(ch[j % 3] + 12 + 12 * ((j // 3) % 2)), beat * 0.5, 'cel'), s + j * beat / 4)
        elif (k // 4) % 2 == 1:
            for j in range(4): pon(0.09 * nota(hz(MEL[(k % 4) * 4 + j]), beat * 1.2, 'cel'), s + j * beat)
        else:
            for j in range(8): pon(0.05 * nota(hz(ch[j % 3] + 12), beat * 0.6, 'cel'), s + j * beat / 2)
    k += 1; s += compas
# palmadas suaves en los tiempos 2 y 4
for i in range(1, int(plan['dur'] / beat), 2):
    i0 = int(i * beat * SR); n = min(int(0.07 * SR), N - i0)
    if n > 0 and acto(i * beat) in ('juego', 'climax'): mus[i0:i0 + n] += 0.035 * rng.standard_normal(n).astype(np.float32) * np.exp(-np.arange(n) / SR * 60)
mus = np.convolve(mus, np.ones(3) / 3, 'same').astype(np.float32)
cortes = np.ones(N, np.float32)   # silencios a propósito (M3): la música cae en 60 ms y vuelve en 250 ms
for a, b in plan.get('silencios', []):
    i0, i1 = int(a * SR), int(b * SR); k0, k1 = int(0.06 * SR), int(0.25 * SR)
    cortes[i0:i0 + k0] = np.minimum(cortes[i0:i0 + k0], np.linspace(1, 0, k0)); cortes[i0 + k0:i1] = 0
    fin = min(N, i1 + k1); cortes[i1:fin] = np.minimum(cortes[i1:fin], np.linspace(0, 1, k1)[:fin - i1])
mus *= cortes
escribe(os.path.join(here, 'musica.wav'), mus)

# ---------- efectos ----------
SFX = {'aviso': ('ui-pops-clicks/ui-toast-08.mp3', 0.45), 'borrar': ('ui-pops-clicks/ui-drag-04.mp3', 0.35), 'tiza': ('oficina-tech/marker-writing-01.mp3', 0.45), 'teclas': ('TECLAS', 0.35),
       'pop': ('cartoon-comedia/cartoon-pop-01.mp3', 0.5), 'golpe': ('cartoon-comedia/cartoon-bonk-01.mp3', 0.45),
       'boing': ('cartoon-comedia/cartoon-boing-01.mp3', 0.5), 'whoosh': ('transiciones-whoosh/short-video-whoosh-01.mp3', 0.35),
       'brillo': ('magia-scifi/owner-2026-09-22-short-magic-sparkle.mp3', 0.3), 'ding': ('instrumentos/instrument-chime-bar-36.mp3', 0.35),
       'papel': ('papel-tela/paper-fabric-card-flip-06.mp3', 0.45), 'pasos': ('pasos/footsteps-concrete-03.mp3', 0.25)}
cache = {}; fx = np.zeros(N, np.float32)
for nom, ts in plan['sfx']:
    if nom not in SFX: continue
    f, g = SFX[nom]
    if nom not in cache:
        if f == 'TECLAS':   # tecleo suave de celular, hecho aquí: 9 toques cortos en ~1 s
            a = np.zeros(int(1.2 * SR), np.float32)
            for q in range(9):
                i1 = int((0.03 + q * 0.115 + 0.02 * rng.random()) * SR); n1 = int(0.03 * SR); tt = np.arange(n1) / SR
                a[i1:i1 + n1] += (np.sin(2 * np.pi * (1500 + 250 * rng.random()) * tt) * np.exp(-tt * 190)).astype(np.float32)
        else: a = lee(os.path.join(raiz, 'assets', 'sfx', f))
        a = a[:int(1.2 * SR)]; a = a / (np.abs(a).max() + 1e-6)
        a[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR)); cache[nom] = a
    a = cache[nom] * g; i0 = int(ts * SR)
    if i0 < N: fx[i0:i0 + len(a)] += a[:N - i0]
escribe(os.path.join(here, 'sfx.wav'), fx * 0.5)

# ---------- mezcla final: música 11 dB bajo la voz (en LUFS) con ducking; efectos con ducking suave ----------
def lufs(f):
    o = subprocess.run(['ffmpeg', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float([l for l in o.splitlines() if l.strip().startswith('I:')][-1].split()[1])
gm = 10 ** (((lufs(os.path.join(here, 'voz.wav')) - float(os.environ.get('MUSDB', 11))) - lufs(os.path.join(here, 'musica.wav'))) / 20)
fc = (f"[0:a]asplit=3[v][sc][sc2];[1:a]volume={gm:.4f}[m];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=450[md];"
      f"[2:a][sc2]sidechaincompress=threshold=0.05:ratio=3:attack=10:release=300[fxd];[v][md][fxd]amix=inputs=3:normalize=0:duration=first,"
      f"loudnorm=I=-15.5:TP=-1.5:LRA=11[a]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(here, 'voz.wav'), '-i', os.path.join(here, 'musica.wav'), '-i', os.path.join(here, 'sfx.wav'),
                '-filter_complex', fc, '-map', '[a]', '-ar', str(SR), os.path.join(here, 'mezcla.wav')], check=True)
print('mezcla lista:', round(N / SR, 1), 's; música x', round(gm, 3), '; efectos', len(plan['sfx']))
